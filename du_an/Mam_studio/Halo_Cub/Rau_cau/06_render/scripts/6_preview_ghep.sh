#!/usr/bin/env bash
# 6_preview_ghep.sh  (#6_render, ban xem thu v001)
# Ghep 2 clip xem thu 16:9, 1280x720, 24 fps, 431 frame (f1-395 + end card tam f396-431):
#   A: khung previs Blender cua #5 (hinh nom) + giong 4.1
#   B: 10 khung storyboard v2 cua #3 giu dung do dai tung shot (1.2 v5) + giong 4.1 + phu de 1.3
# Dung:  bash 06_render/scripts/6_preview_ghep.sh <thu_muc_frame_previs> [thu_muc_tam] [A|B|AB]
# Chi doc file cua #1-#5; chi ghi vao 06_render/preview_v001/ va thu muc tam.
set -euo pipefail
cd "$(dirname "$0")/../.."                      # goc tap Rau_cau

PV_FRAMES="${1:?thieu thu muc frame previs}"
TMP="${2:-06_render/preview_v001/build}"
WHAT="${3:-AB}"
OUT=06_render/preview_v001
SB=03_moi_truong/storyboard/flow_v2_bep_that
WAV=04_sound/4.1_voice_rau_cau_f001-395_48k.wav
FONT='C\:/Windows/Fonts/arial.ttf'
FONTB='C\:/Windows/Fonts/arialbd.ttf'
ENC=(-c:v libx264 -preset veryfast -crf 28 -pix_fmt yuv420p -r 24 -c:a aac -b:a 128k -ar 48000 -movflags +faststart)
mkdir -p "$OUT" "$TMP"

# --- End card tam: f396-431 = 36 frame. Chu theo khoa 1.3; logo chua co file. ---
ENDCARD="color=c=0x101010:s=1280x720:r=24,trim=end_frame=36,setpts=PTS-STARTPTS,\
drawtext=fontfile='$FONTB':text='Halo_Cub':fontsize=84:fontcolor=white:x=(w-text_w)/2:y=250,\
drawtext=fontfile='$FONT':text='Tập 1\: Rau câu':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=370,\
drawtext=fontfile='$FONT':text='(end card tạm - chờ logo Halo_Cub)':fontsize=20:fontcolor=white@0.55:x=(w-text_w)/2:y=660"

# --- Phu de theo 1.3: chu trang viet thuong, dat canh nguoi noi, dung frame tung cau ---
# sub "chu" f_dau f_cuoi X Y   (frame danh so tu 1, khoang dong; X,Y = tam chu tren khung 1280x720)
sub() {
  printf "drawtext=fontfile='%s':text='%s':fontsize=36:fontcolor=white:borderw=1:bordercolor=black@0.5:shadowx=2:shadowy=2:shadowcolor=black@0.6:x=%s-text_w/2:y=%s-text_h/2:enable='between(n,%s,%s)'" \
    "$FONT" "$1" "$4" "$5" "$(($2-1))" "$(($3-1))"
}
# nhan shot goc duoi trai:  lab "chu" f_dau f_cuoi
lab() {
  printf "drawtext=fontfile='%s':text='%s  f%%{eif\\:n+1\\:d}':fontsize=16:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=4:x=8:y=h-text_h-8:enable='between(n,%s,%s)'" \
    "$FONT" "$1" "$(($2-1))" "$(($3-1))"
}

SUBS="$(sub 'duma'                  1  15  806  52),\
$(sub 'biết làm rau câu luôn'       16  49  806  52),\
$(sub 'khi dễ tao mạy'              53  80  170 250),\
$(sub 'làm nhiều dữ he'             88 106 1090 215),\
$(sub 'ừ'                          113 124  960 280),\
$(sub 'bác sĩ kêu tao'             129 143  960 280),\
$(sub 'phải ăn rau nhiều vô'       145 168  960 280),\
$(sub 'rau gì cũng được'           184 206  175 375),\
$(sub 'phải ăn nhiều vô'           209 228  420 215),\
$(sub 'cái mày chọn rau câu?'      237 260 1060  95),\
$(sub 'uhuh'                       268 280  900 215),\
$(sub 'lát cho miếng nha'          365 383 1100 318),\
$(sub 'ok'                         384 395  200 360)"

LABS="$(lab 'S01 Setup'        1  51),$(lab 'S02 Setup'       52  86),$(lab 'S03 Build'    87 109),\
$(lab 'S04 Build'      110 169),$(lab 'S05 Build'      170 206),$(lab 'S06 Build'   207 230),\
$(lab 'S07 Punch 1'    231 260),$(lab 'S08 Punch 1'    261 286),$(lab 'S09 Khoảng lặng' 287 331),\
$(lab 'S10 Khoảng lặng' 332 360),$(lab 'S10 Punch 2'   361 395),$(lab 'End card'    396 431)"

TOPLAB() { printf "drawtext=fontfile='%s':text='%s':fontsize=16:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=4:x=8:y=8" "$FONT" "$1"; }

# ================= B: storyboard v2 + giong + phu de =================
if [[ "$WHAT" == *B* ]]; then
  N=(51 35 23 60 37 24 30 26 45 64)             # do dai tung shot theo 1.2 v5, tong 395
  IN=(); FC=""; CAT=""
  for i in $(seq 0 9); do
    IN+=(-loop 1 -framerate 24 -i "$SB/SB_S$(printf %02d $((i+1))).jpg")
    FC+="[$i:v]scale=-2:720,crop=1280:720,setsar=1,trim=end_frame=${N[$i]},setpts=PTS-STARTPTS[v$i];"
    CAT+="[v$i]"
  done
  FC+="${CAT}concat=n=10:v=1:a=0,$SUBS[sb];"
  FC+="$ENDCARD[ec];"
  FC+="[sb][ec]concat=n=2:v=1:a=0,$LABS,$(TOPLAB 'PREVIEW #6 v001 B | storyboard v2 (#3) + giọng 4.1 + phụ đề 1.3'),format=yuv420p[vout];"
  FC+="[10:a]apad=pad_dur=1.5[aout]"
  printf '%s' "$FC" > "$TMP/fc_B.txt"
  ffmpeg -hide_banner -loglevel warning -y "${IN[@]}" -i "$WAV" -/filter_complex "$TMP/fc_B.txt" \
    -map "[vout]" -map "[aout]" "${ENC[@]}" "$OUT/rau_cau_preview_v001_B_storyboard.mp4"
  echo "B xong"
fi

# ================= A: previs Blender (hinh nom) + giong =================
if [[ "$WHAT" == *A* ]]; then
  EXT=jpg; [[ -f "$PV_FRAMES/pv6_0001.png" ]] && EXT=png
  FC="[0:v]scale=1280:720,setsar=1[pv];$ENDCARD[ec];[pv][ec]concat=n=2:v=1:a=0,format=yuv420p[vout];[1:a]apad=pad_dur=1.5[aout]"
  printf '%s' "$FC" > "$TMP/fc_A.txt"
  ffmpeg -hide_banner -loglevel warning -y -framerate 24 -start_number 1 -i "$PV_FRAMES/pv6_%04d.$EXT" -i "$WAV" \
    -/filter_complex "$TMP/fc_A.txt" -map "[vout]" -map "[aout]" "${ENC[@]}" "$OUT/rau_cau_preview_v001_A_previs_blender.mp4"
  echo "A xong"
fi
