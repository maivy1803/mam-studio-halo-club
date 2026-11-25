#!/usr/bin/env bash
# 6_ghep_am_thanh.sh  (#6_render, 6.2)
# Thay tieng cua mot ban dung bang ban mix tu cac file am thanh cua #4. Hinh giu nguyen (copy, khong nen lai).
# Dung:
#   bash 06_render/scripts/6_ghep_am_thanh.sh <video_vao.mp4> <video_ra.mp4> giong=<wav> [nhac=<wav>] [moitruong=<wav>] [sfx=<wav>] [mix=<wav>]
#   - "mix=" : #4 da tron san mot file hoan chinh -> dung nguyen, chi chuan hoa do to.
#   - con lai: tron giong + nhac + moi truong + sfx. Nhac va moi truong tu ha xuong khi co giong (sidechain).
# Moi file bat dau tai f1 (mau dau = dau f1). Tong do dai lay theo video (431 frame = 17,958 giay).
# Do to cuoi: -14 LUFS tich hop, dinh thuc -1.5 dBTP (muc YouTube va TikTok tu chuan hoa ve).
set -euo pipefail
cd "$(dirname "$0")/../.."
VIN="${1:?thieu video vao}"; VOUT="${2:?thieu video ra}"; shift 2
declare -A F=()
for kv in "$@"; do F["${kv%%=*}"]="${kv#*=}"; done
for k in "${!F[@]}"; do [[ -f "${F[$k]}" ]] || { echo "Khong thay file $k: ${F[$k]}"; exit 1; }; done
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIN")
NORM="anull"
TMPW="$(mktemp -u).wav"
FIT="aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=0:$DUR"

IN=(-i "$VIN"); FC=""; n=1
if [[ -n "${F[mix]:-}" ]]; then
  IN+=(-i "${F[mix]}")
  FC="[1:a]$FIT,$NORM,aresample=48000[aout]"
else
  [[ -n "${F[giong]:-}" ]] || { echo "Can giong= hoac mix="; exit 1; }
  # fade 5 ms o cuoi file giong (giong dung o f395, tranh tieng tach khi ve 0 o f396; #4 de nghi 2026-11-17)
  GD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "${F[giong]}")
  GFADE="afade=t=out:st=$(awk -v d="$GD" 'BEGIN{printf "%.6f", d-0.005}'):d=0.005"
  IN+=(-i "${F[giong]}"); FC+="[1:a]$GFADE,$FIT,asplit=2[g][gsc];"; n=2
  BEDS=()
  for k in nhac moitruong; do
    if [[ -n "${F[$k]:-}" ]]; then IN+=(-i "${F[$k]}"); FC+="[$n:a]$FIT[$k];"; BEDS+=("[$k]"); n=$((n+1)); fi
  done
  MIXIN="[g]"; CNT=1
  if (( ${#BEDS[@]} )); then
    FC+="$(printf '%s' "${BEDS[@]}")amix=inputs=${#BEDS[@]}:normalize=0[beds];"
    FC+="[beds][gsc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[bedsd];"
    MIXIN+="[bedsd]"; CNT=$((CNT+1))
  else
    FC+="[gsc]anullsink;"
  fi
  if [[ -n "${F[sfx]:-}" ]]; then IN+=(-i "${F[sfx]}"); FC+="[$n:a]$FIT[sfx];"; MIXIN+="[sfx]"; CNT=$((CNT+1)); fi
  FC+="${MIXIN}amix=inputs=$CNT:normalize=0,$NORM,aresample=48000[aout]"
fi
mkdir -p "$(dirname "$VOUT")"
# luot 1: tron ra WAV tam
ffmpeg -hide_banner -loglevel warning -y "${IN[@]}" -filter_complex "$FC" -map "[aout]" -c:a pcm_s24le -t "$DUR" "$TMPW"
# luot 2: do do to, roi chuan hoa tuyen tinh ve -14 LUFS, dinh -1.5 dBTP
J=$(ffmpeg -hide_banner -nostats -i "$TMPW" -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { printf '%s\n' "$J" | grep "\"$1\"" | sed -E 's/.*: "([^"]+)".*/\1/'; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
ffmpeg -hide_banner -loglevel warning -y -i "$VIN" -i "$TMPW" -filter_complex "[1:a]$LN,aresample=48000[a]" -map 0:v -map "[a]" \
  -c:v copy -c:a aac -b:a 192k -ar 48000 -t "$DUR" -movflags +faststart "$VOUT"
rm -f "$TMPW"
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames:format=duration -of csv=p=0 "$VOUT" | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i "$VOUT" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|LRA:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo
