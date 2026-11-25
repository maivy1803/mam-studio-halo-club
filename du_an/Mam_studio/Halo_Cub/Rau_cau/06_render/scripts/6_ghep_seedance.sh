#!/usr/bin/env bash
# 6_ghep_seedance.sh  (#6_render, ban xem thu v002)
# Cat cac luot render Seedance thanh 10 shot dung so frame (1.2 v5), chinh toc do tung doan cho khop giong 4.1,
# ghep voi giong 4.1, phu de 1.3 va end card tam. Ra 1280x720, 24 fps, 431 frame.
# Dung:  bash 06_render/scripts/6_ghep_seedance.sh <file_bang_cat.txt> <ten_file_ra.mp4> [thu_muc_tam]
# Bang cat: moi dong "nhan|clip|giay_dau|giay_cuoi|so_frame_ra" (dong bat dau bang # bi bo qua).
set -euo pipefail
cd "$(dirname "$0")/../.."                      # goc tap Rau_cau
EDL="${1:?thieu bang cat}"; OUTFILE="${2:?thieu ten file ra}"; TMP="${3:-06_render/seedance_v001/build}"
WAV="${WAV:-04_sound/4.1_voice_rau_cau_f001-395_48k.wav}"
FONT='C\:/Windows/Fonts/arial.ttf'; FONTB='C\:/Windows/Fonts/arialbd.ttf'
mkdir -p "$TMP" "$(dirname "$OUTFILE")"

# --- doc bang cat, gom danh sach clip (moi clip 1 input) ---
declare -a CLIPS=(); declare -A IDX=(); FC=""; CAT=""; N=0; TOTAL=0
while IFS='|' read -r LAB CLIP A B NF; do
  [[ -z "${LAB// }" || "$LAB" == \#* ]] && continue
  CLIP="${CLIP// /}"; A="${A// /}"; B="${B// /}"; NF="${NF// /}"
  if [[ -z "${IDX[$CLIP]+x}" ]]; then IDX[$CLIP]=${#CLIPS[@]}; CLIPS+=("$CLIP"); fi
  I=${IDX[$CLIP]}
  F=$(awk -v n="$NF" -v a="$A" -v b="$B" 'BEGIN{printf "%.6f", (n/24)/(b-a)}')
  FC+="[$I:v]trim=start=$A:end=$B,setpts=(PTS-STARTPTS)*$F,fps=24,tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame=$NF,setpts=PTS-STARTPTS,scale=${OUT_W:-1280}:${OUT_H:-720}:flags=lanczos,setsar=1,format=yuv420p[s$N];"
  CAT+="[s$N]"; N=$((N+1)); TOTAL=$((TOTAL+NF))
  printf "%-6s %-48s %7s-%-7s -> %3s frame (toc do x%.2f)\n" "$LAB" "$(basename "$CLIP")" "$A" "$B" "$NF" "$(awk -v f="$F" 'BEGIN{print 1/f}')"
done < "$EDL"
echo "Tong frame hinh: $TOTAL (can 395)"
[[ "$TOTAL" -eq 395 ]] || { echo "LOI: tong frame khac 395"; exit 1; }

# CHI_HINH=1: chi xuat phan hinh f1-395 (khong phu de, khong end card, khong tieng), nen gan nhu khong mat (de dua di nang cap do phan giai)
if [[ "${CHI_HINH:-0}" == "1" ]]; then
  FC+="${CAT}concat=n=$N:v=1:a=0,format=yuv420p[vout]"
  printf '%s' "$FC" > "$TMP/fc_chi_hinh.txt"
  IN=(); for c in "${CLIPS[@]}"; do IN+=(-i "$c"); done
  ffmpeg -hide_banner -loglevel warning -y "${IN[@]}" -/filter_complex "$TMP/fc_chi_hinh.txt" -map "[vout]" -an \
    -c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 24 -movflags +faststart "$OUTFILE"
  ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames:format=duration,size -of csv=p=0 "$OUTFILE" | tr '\n' ' '; echo
  exit 0
fi

sub() { printf "drawtext=fontfile='%s':text='%s':fontsize=38:fontcolor=white:borderw=2:bordercolor=black@0.75:shadowx=2:shadowy=2:shadowcolor=black@0.6:x=%s-text_w/2:y=%s:y_align=baseline:enable='between(n,%s,%s)'" "$FONT" "$1" "$4" "$5" "$(($2-1))" "$(($3-1))"; }
lab() { printf "drawtext=fontfile='%s':text='%s  f%%{eif\\:n+1\\:d}':fontsize=16:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=4:x=8:y=h-text_h-8:enable='between(n,%s,%s)'" "$FONT" "$1" "$(($2-1))" "$(($3-1))"; }

# Phu de: noi dung va moc frame theo 1.3. Vi tri: mot cho co dinh, giua khung, phia duoi (nguoi dung chi dao 2026-11-17, thay cho "canh nguoi noi")
SUBS="$(sub 'duma'                  1  15  640 664),\
$(sub 'biết làm rau câu luôn'       16  49  640 664),\
$(sub 'khi dễ tao mạy'              53  80  640 664),\
$(sub 'làm nhiều dữ he'             88 106  640 664),\
$(sub 'ừ'                          113 124  640 664),\
$(sub 'bác sĩ kêu tao'             129 143  640 664),\
$(sub 'phải ăn rau nhiều vô'       145 168  640 664),\
$(sub 'rau gì cũng được'           184 206  640 664),\
$(sub 'phải ăn nhiều vô'           209 228  640 664),\
$(sub 'cái mày chọn rau câu?'      237 260  640 664),\
$(sub 'uhuh'                       268 280  640 664),\
$(sub 'lát cho miếng nha'          365 383  640 664),\
$(sub 'ok'                         384 395  640 664)"
LABS="$(lab 'S01 Setup'        1  51),$(lab 'S02 Setup'       52  86),$(lab 'S03 Build'    87 109),\
$(lab 'S04 Build'      110 169),$(lab 'S05 Build'      170 206),$(lab 'S06 Build'   207 230),\
$(lab 'S07 Punch 1'    231 260),$(lab 'S08 Punch 1'    261 286),$(lab 'S09 Khoảng lặng' 287 331),\
$(lab 'S10 Khoảng lặng' 332 360),$(lab 'S10 Punch 2'   361 395),$(lab 'End card'    396 431)"
TOP="drawtext=fontfile='$FONT':text='PREVIEW #6 ${VER:-v003} | Seedance 2.5 Flash 480p + ${NHAN_TIENG:-giọng 4.1} + phụ đề phía dưới':fontsize=16:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=4:x=8:y=8"
ENDCARD="color=c=0x101010:s=1280x720:r=24,trim=end_frame=36,setpts=PTS-STARTPTS,\
drawtext=fontfile='$FONTB':text='Halo_Cub':fontsize=84:fontcolor=white:x=(w-text_w)/2:y=250,\
drawtext=fontfile='$FONT':text='Tập 1\: Rau câu':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=370,format=yuv420p"
# Chu ghi chu noi bo (nhan ban dung, nhan shot + so frame): mac dinh TAT tu v006 theo yeu cau nguoi dung.
# Bat lai de soat noi bo: NHAN_NOI_BO=1
OVL=""; [[ "${NHAN_NOI_BO:-0}" == "1" ]] && OVL=",$LABS,$TOP"

AI=${#CLIPS[@]}                                  # chi so input cua file giong
FC+="${CAT}concat=n=$N:v=1:a=0,$SUBS[pic];$ENDCARD[ec];[pic][ec]concat=n=2:v=1:a=0${OVL},format=yuv420p[vout];[$AI:a]apad=pad_dur=1.5[aout]"
printf '%s' "$FC" > "$TMP/fc_seedance.txt"
IN=(); for c in "${CLIPS[@]}"; do IN+=(-i "$c"); done
ffmpeg -hide_banner -loglevel warning -y "${IN[@]}" -i "$WAV" -/filter_complex "$TMP/fc_seedance.txt" -map "[vout]" -map "[aout]" \
  -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -r 24 -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$OUTFILE"
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames:format=duration -of csv=p=0 "$OUTFILE" | tr '\n' ' '; echo
