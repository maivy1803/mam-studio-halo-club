#!/usr/bin/env bash
# 6_hoan_thien_1080p.sh  (#6_render, 6.2)
# Tu phan hinh f1-395 da nang cap (bat ky co nao) -> ban 1920x1080, 24 fps, 431 frame:
#   phu de 1.3 co dinh phia duoi (chi dao nguoi dung), end card f396-431 ve truc tiep o 1080p, khong chu ghi chu noi bo.
# Tieng: ghep sau bang 6_ghep_am_thanh.sh (script nay xuat hinh khong tieng).
# Dung: bash 06_render/scripts/6_hoan_thien_1080p.sh <hinh_f001-395.mp4> <ra_khong_tieng.mp4>
set -euo pipefail
cd "$(dirname "$0")/../.."
VIN="${1:?thieu hinh vao}"; VOUT="${2:?thieu file ra}"
FONT='C\:/Windows/Fonts/arial.ttf'; FONTB='C\:/Windows/Fonts/arialbd.ttf'
NF=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$VIN")
[[ "$NF" -eq 395 ]] || { echo "LOI: hinh vao co $NF frame, can 395"; exit 1; }

# phu de: cung noi dung, moc frame, vi tri nhu ban 720p, nhan 1,5 cho 1080p (co 57, chan chu y=996)
sub() { printf "drawtext=fontfile='%s':text='%s':fontsize=57:fontcolor=white:borderw=3:bordercolor=black@0.75:shadowx=3:shadowy=3:shadowcolor=black@0.6:x=960-text_w/2:y=996:y_align=baseline:enable='between(n,%s,%s)'" "$FONT" "$1" "$(($2-1))" "$(($3-1))"; }
SUBS="$(sub 'duma' 1 15),$(sub 'biết làm rau câu luôn' 16 49),$(sub 'khi dễ tao mạy' 53 80),$(sub 'làm nhiều dữ he' 88 106),\
$(sub 'ừ' 113 124),$(sub 'bác sĩ kêu tao' 129 143),$(sub 'phải ăn rau nhiều vô' 145 168),$(sub 'rau gì cũng được' 184 206),\
$(sub 'phải ăn nhiều vô' 209 228),$(sub 'cái mày chọn rau câu?' 237 260),$(sub 'uhuh' 268 280),$(sub 'lát cho miếng nha' 365 383),$(sub 'ok' 384 395)"
ENDCARD="color=c=0x101010:s=1920x1080:r=24,trim=end_frame=36,setpts=PTS-STARTPTS,\
drawtext=fontfile='$FONTB':text='Halo_Cub':fontsize=126:fontcolor=white:x=(w-text_w)/2:y=375,\
drawtext=fontfile='$FONT':text='Tập 1\: Rau câu':fontsize=66:fontcolor=white:x=(w-text_w)/2:y=555,format=yuv420p"
FC="[0:v]scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps=24,format=yuv420p,$SUBS[pic];$ENDCARD[ec];[pic][ec]concat=n=2:v=1:a=0,format=yuv420p[v]"
mkdir -p "$(dirname "$VOUT")"
ffmpeg -hide_banner -loglevel warning -y -i "$VIN" -filter_complex "$FC" -map "[v]" -an \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 24 -movflags +faststart "$VOUT"
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames:format=duration -of csv=p=0 "$VOUT" | tr '\n' ' '; echo
