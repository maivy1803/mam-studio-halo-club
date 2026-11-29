#!/bin/sh
# usage: make_review.sh <master.mp4> <out_dir>
set -e
IN="$1"; OUT="$2"
mkdir -p "$OUT"
F="drawbox=x=0:y=0:w=420:h=1080:color=black@0.5:t=fill,drawbox=x=1500:y=0:w=420:h=1080:color=black@0.5:t=fill,drawbox=x=420:y=0:w=1080:h=1080:color=yellow@0.9:t=3"
F="$F,drawtext=fontfile=arialbd.ttf:textfile=sq.txt:fontsize=22:fontcolor=yellow:x=432:y=12"
F="$F,drawtext=fontfile=arial.ttf:textfile=out.txt:fontsize=20:fontcolor=white@0.7:line_spacing=6:x=1520:y=1010"
i=0
for rng in "0 131" "132 239" "240 299" "300 395" "396 503" "504 575" "576 659" "660 863"; do
  i=$((i+1)); a=${rng% *}; b=${rng#* }
  F="$F,drawtext=fontfile=arialbd.ttf:textfile=l$i.txt:fontsize=26:fontcolor=white:line_spacing=10:x=24:y=24:enable='between(n\,$a\,$b)'"
done
F="$F,drawtext=fontfile=arial.ttf:text='%{pts\:hms}   f%{eif\:n+1\:d}':fontsize=22:fontcolor=white:x=1520:y=24"
ffmpeg -v error -y -i "$IN" -vf "$F" -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -an "$OUT/veloz_v7_duyet_khung_1x1.mp4"
ffmpeg -v error -y -i "$IN" -vf "crop=1080:1080:420:0" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -an "$OUT/veloz_v7_cat_1x1.mp4"
R="$OUT/veloz_v7_duyet_khung_1x1.mp4"
ffmpeg -v error -y -i "$R" -ss 0    -t 5.5 -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S1_toan_flycam.mp4"
ffmpeg -v error -y -i "$R" -ss 5.5  -t 4.5 -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S2_trung_vong_cung_3-4_truoc.mp4"
ffmpeg -v error -y -i "$R" -ss 10   -t 2.5 -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S3_truc_dien_tele_85mm.mp4"
ffmpeg -v error -y -i "$R" -ss 12.5 -t 4   -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S3B_rolling_shot_ngang_hong.mp4"
ffmpeg -v error -y -i "$R" -ss 16.5 -t 4.5 -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S4_noi_that_hang_ghe_sau.mp4"
ffmpeg -v error -y -i "$R" -ss 21   -t 3   -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S4B_noi_that_buong_lai.mp4"
ffmpeg -v error -y -i "$R" -ss 24   -t 3.5 -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S5_bam_duoi_vong_cung_thap.mp4"
ffmpeg -v error -y -i "$R" -ss 27.5        -c:v libx264 -crf 19 -pix_fmt yuv420p -an "$OUT/S6_outro_cau_may_len_poster.mp4"
# contact sheet (v7, 36 s): start / middle / end of the moving shots, 16:9 tiles with the 1:1 guide
ffmpeg -v error -y -i "$R" -vf "select='eq(n\,10)+eq(n\,66)+eq(n\,125)+eq(n\,134)+eq(n\,186)+eq(n\,238)+eq(n\,242)+eq(n\,298)+eq(n\,340)+eq(n\,398)+eq(n\,450)+eq(n\,502)+eq(n\,506)+eq(n\,540)+eq(n\,574)+eq(n\,579)+eq(n\,618)+eq(n\,658)+eq(n\,662)+eq(n\,722)+eq(n\,863)',scale=640:360,tile=3x7" -frames:v 1 -fps_mode vfr "$OUT/bang_khung_hinh_v7.jpg"
for f in "$OUT"/*.mp4; do echo "$(basename "$f"): $(ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,nb_read_frames -show_entries format=duration -of csv=p=0 "$f" | tr '\n' ' ')"; done
