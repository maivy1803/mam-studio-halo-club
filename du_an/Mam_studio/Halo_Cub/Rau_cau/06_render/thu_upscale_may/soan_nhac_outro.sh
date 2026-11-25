#!/usr/bin/env bash
# Soan doan nhac ngan 3 giay cho outro (tu tong hop, khong dung nhac co ban quyen).
# Do Truong C, 150 BPM (moi not moc = 0,2 s): arpeggio di len, ket bang hop am Do + chuong lap lanh.
set -euo pipefail
OUT="$1"
PL='min(1,t/0.004)*exp(-5*t)*(sin(2*PI*F*t)+0.35*sin(4*PI*F*t)*exp(-10*t)+0.12*sin(6*PI*F*t)*exp(-16*t))'
GL='min(1,t/0.002)*(sin(2*PI*F*t)*exp(-2.5*t)+0.25*sin(2*PI*2.756*F*t)*exp(-7*t))'
BS='min(1,t/0.006)*exp(-2.2*t)*(sin(2*PI*F*t)+0.25*sin(4*PI*F*t))'
SH='(2*random(0)-1)*min(1,t/0.002)*exp(-55*t)'
IN=(); FC=""; i=0
add() { # kieu tan_so bat_dau(s) do_dai(s) am_luong
  local tpl; case $1 in pl) tpl=$PL;; gl) tpl=$GL;; bs) tpl=$BS;; sh) tpl=$SH;; esac
  local e="${tpl//F/$2}"
  IN+=(-f lavfi -i "aevalsrc=exprs='$e':s=48000:d=$4")
  local ms; ms=$(awk -v s="$3" 'BEGIN{printf "%d", s*1000}')
  local hp=""; [[ $1 == sh ]] && hp="highpass=f=6500,highpass=f=6500,"
  FC+="[$i:a]${hp}volume=$5,adelay=$ms[n$i];"; i=$((i+1))
}
# giai dieu
add pl 392.00 0.00 0.8 0.32; add pl 523.25 0.20 0.8 0.32; add pl 659.25 0.40 0.8 0.32; add pl 783.99 0.60 0.8 0.34
add pl 659.25 0.80 0.8 0.30; add pl 783.99 1.00 0.8 0.32; add pl 880.00 1.20 0.8 0.32
# hop am ket + not cao
add pl 1046.50 1.40 1.6 0.36; add pl 523.25 1.40 1.6 0.18; add pl 659.25 1.40 1.6 0.16; add pl 783.99 1.40 1.6 0.16
add gl 1046.50 1.40 1.6 0.20; add gl 1318.51 1.55 1.45 0.15; add gl 1567.98 1.70 1.3 0.13; add gl 2093.00 1.85 1.15 0.12
# bass
add bs 130.81 0.00 0.8 0.42; add bs 87.31 0.80 0.4 0.42; add bs 98.00 1.20 0.2 0.40; add bs 130.81 1.40 1.6 0.46
# shaker moc
for k in 0 1 2 3 4 5 6; do v=0.10; (( k % 2 == 0 )) && v=0.16; add sh 0 "$(awk -v k=$k 'BEGIN{print k*0.2}')" 0.12 $v; done
MIX=""; for ((j=0;j<i;j++)); do MIX+="[n$j]"; done
FC+="${MIX}amix=inputs=$i:normalize=0:duration=longest,aecho=0.8:0.55:55|110:0.22|0.11,lowpass=f=12000,"
FC+="apad=whole_dur=3.0,atrim=0:3.0,afade=t=out:st=2.3:d=0.7,pan=stereo|c0=c0|c1=c0,alimiter=limit=0.8[o]"
ffmpeg -hide_banner -loglevel error -y "${IN[@]}" -filter_complex "$FC" -map "[o]" -ar 48000 -c:a pcm_s24le "$OUT"
