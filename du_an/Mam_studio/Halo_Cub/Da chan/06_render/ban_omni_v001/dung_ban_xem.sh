#!/usr/bin/env bash
# Ghép 3 đoạn Omni (đã bỏ tiếng Flow) thành bản xem nhanh 10,2s + bản so cạnh gốc, chỉ dùng tiếng gốc.
# Dùng: bash dung_ban_xem.sh <E1.mp4> <E2b.mp4> <E3.mp4> <hau_to>
# Mỗi đoạn được kéo/co cho khớp đúng độ dài khung gốc (E1 f0–f106, E2 f107–f170, E3 f171–f305).
set -euo pipefail
cd "$(dirname "$0")"
E1="$1"; E2="$2"; E3="$3"; TAG="$4"
GOC="../../1795526099833_2277497963049064376_7880804814397513853.mp4"
WAV="../../00_nghien_cuu_v2_bo_ga_vit/am_thanh_goc_0-10.200s.wav"
dur() { ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$1"; }
D1=$(dur "$E1"); D2=$(dur "$E2"); D3=$(dur "$E3")
# E2b nguồn dài 3,1s (f107–f199): chỉ giữ phần ứng với 2,1333s đầu (tới f170).
K2=$(node -e "console.log(($D2/3.1)*2.133333)")
ffmpeg -v error -y -i "$E1" -i "$E2" -i "$E3" -i "$WAV" -filter_complex "
[0:v]setpts=PTS*(3.566667/$D1),fps=30,trim=end_frame=107,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[a];
[1:v]trim=end=$K2,setpts=PTS-STARTPTS,setpts=PTS*(2.133333/$K2),fps=30,trim=end_frame=64,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[b];
[2:v]setpts=PTS*(4.5/$D3),fps=30,trim=end_frame=135,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[c];
[a][b][c]concat=n=3:v=1:a=0[v]" -map "[v]" -map 3:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest "da_chan_omni_v001_${TAG}_xem.mp4"
ffmpeg -v error -y -i "$GOC" -i "da_chan_omni_v001_${TAG}_xem.mp4" -i "$WAV" -filter_complex "
[0:v]trim=end_frame=306,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[g];
[1:v]setsar=1[m];[g][m]hstack=2[v]" -map "[v]" -map 2:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest "da_chan_omni_v001_${TAG}_so_canh_goc.mp4"
for f in "da_chan_omni_v001_${TAG}_xem.mp4" "da_chan_omni_v001_${TAG}_so_canh_goc.mp4"; do
  echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")s $(ffprobe -v error -select_streams v -count_frames -show_entries stream=nb_read_frames,width,height -of csv=p=0 "$f")"
done
