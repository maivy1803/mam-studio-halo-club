#!/usr/bin/env bash
# 6_soat_clip.sh  (#6_render) — soat nhanh 1 clip AI: thong so, bang khung hinh, moc tieng, muc cu dong vung mieng.
# Dung: bash 6_soat_clip.sh <clip.mp4> <thu_muc_ra> [crop vung mieng "w:h:x:y" theo ti le 0-1, vd "0.30:0.22:0.35:0.42"]
set -euo pipefail
CLIP="${1:?thieu clip}"; OUT="${2:?thieu thu muc ra}"; MOUTH="${3:-0.30:0.22:0.35:0.42}"
mkdir -p "$OUT"; B="$(basename "${CLIP%.*}")"
FONT='C\:/Windows/Fonts/arial.ttf'

echo "== THONG SO"
ffprobe -v error -count_frames -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels:format=duration,size -of default=nw=1 "$CLIP" | tr '\n' ' '; echo

# bang khung hinh: 3 khung moi giay, co ghi giay
ffmpeg -hide_banner -loglevel error -y -i "$CLIP" -vf "fps=3,scale=480:-2,drawtext=fontfile='$FONT':text='%{pts\:hms}':fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6:x=6:y=6,tile=4x4:padding=4" -frames:v 1 "$OUT/${B}_sheet.jpg"
echo "== BANG KHUNG: $OUT/${B}_sheet.jpg"

# khung dau va khung cuoi nguyen co
ffmpeg -hide_banner -loglevel error -y -i "$CLIP" -frames:v 1 -q:v 2 "$OUT/${B}_f001.jpg"
ffmpeg -hide_banner -loglevel error -y -sseof -0.08 -i "$CLIP" -frames:v 1 -q:v 2 "$OUT/${B}_fcuoi.jpg" || true

# tieng: cac doan co tieng (nguoc voi im lang)
if ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$CLIP" | grep -q .; then
  echo "== TIENG trong clip (silencedetect -38dB, >=0.12s):"
  ffmpeg -hide_banner -nostats -i "$CLIP" -af "highpass=200,lowpass=3800,silencedetect=noise=-38dB:d=0.12" -vn -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+" | tr '\n' ' '; echo
  ffmpeg -hide_banner -loglevel error -y -i "$CLIP" -vn -ar 48000 -ac 2 -c:a pcm_s16le "$OUT/${B}_tieng.wav"
else
  echo "== Clip KHONG co tieng"
fi

# cu dong vung mieng: trung binh sai khac giua 2 khung lien tiep trong vung crop, theo tung khung
IFS=: read -r MW MH MX MY <<< "$MOUTH"
echo "== CU DONG VUNG MIENG (crop $MOUTH): thoi_gian  muc_sai_khac"
ffmpeg -hide_banner -nostats -i "$CLIP" -vf "crop=iw*${MW}:ih*${MH}:iw*${MX}:ih*${MY},format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -an -f null - 2>/dev/null \
  | grep -E "pts_time|YAVG" | paste - - | awk '{t=$0; sub(/.*pts_time:/,"",t); sub(/ .*/,"",t); v=$0; sub(/.*YAVG=/,"",v); printf "%.3f %.2f\n", t, v}' > "$OUT/${B}_mieng.txt"
awk '{ b=int($1*6); s[b]+=$2; n[b]++ } END { for (i=0;i<200;i++) if (n[i]) printf "%.2f-%.2fs  %.2f\n", i/6, (i+1)/6, s[i]/n[i] }' "$OUT/${B}_mieng.txt"
