#!/bin/sh
# usage: make_poster.sh <frame_1x1.jpg> <out.jpg>
set -e
IN="$1"; OUT="$2"
RED=0x8E1C1C; DARK=0x2A2A2A
# icon circle (radius 38) and soft white fades like the poster (top for the title block, bottom for the contact line)
ffmpeg -v error -y -f lavfi -i "color=c=$RED:s=78x78,format=rgba,geq=r='142':g='28':b='28':a='if(lte(hypot(X-38.5,Y-38.5),38),255,0)'" -frames:v 1 circle.png
ffmpeg -v error -y -f lavfi -i "color=c=white:s=1080x340,format=rgba,geq=r='255':g='255':b='255':a='255*0.96*min(1,pow(Y/230,1.5))'" -frames:v 1 fade_bottom.png
ffmpeg -v error -y -f lavfi -i "color=c=white:s=1080x560,format=rgba,geq=r='255':g='255':b='255':a='255*0.45*pow(1-Y/559,1.4)'" -frames:v 1 fade_top.png
CX="206 375 547 717 886"
F="[0][1]overlay=0:760[a];[a][2]overlay=0:0[b]"
i=0; prev=b
for x in $CX; do
  i=$((i+1)); F="$F;[$prev][3]overlay=$((x-39)):362[c$i]"; prev=c$i
done
T="drawtext=expansion=none:fontfile=arialbd.ttf:textfile=t_dealer.txt:fontsize=40:fontcolor=$DARK:x=(w-text_w)/2:y=88"
T="$T,drawtext=expansion=none:fontfile=timesbd.ttf:textfile=t_model.txt:fontsize=112:fontcolor=$RED:x=(w-text_w)/2:y=152"
T="$T,drawbox=x=226:y=274:w=628:h=2:color=$RED@0.8:t=fill"
T="$T,drawtext=expansion=none:fontfile=arialbd.ttf:textfile=t_tag.txt:fontsize=36:fontcolor=$DARK:x=(w-text_w)/2:y=294"
for sx in 287 461 633 804; do T="$T,drawbox=x=$sx:y=368:w=2:h=118:color=$DARK@0.35:t=fill"; done
i=0
for x in $CX; do
  i=$((i+1))
  GF=arialbd.ttf; [ $i -eq 2 ] && GF=seguisym.ttf; [ $i -eq 4 ] && GF=seguisym.ttf
  T="$T,drawtext=expansion=none:fontfile=$GF:textfile=g$i.txt:fontsize=40:fontcolor=white:x=$x-text_w/2:y=401-text_h/2-4"
  T="$T,drawtext=expansion=none:fontfile=arialbd.ttf:textfile=i$i.txt:fontsize=21:fontcolor=$DARK:line_spacing=4:text_align=C:x=$x-text_w/2:y=452"
done
T="$T,drawtext=expansion=none:fontfile=arialbd.ttf:textfile=t_name.txt:fontsize=40:fontcolor=$DARK:x=(w-text_w)/2:y=928"
T="$T,drawtext=expansion=none:fontfile=timesbd.ttf:textfile=t_phone.txt:fontsize=76:fontcolor=$RED:x=(w-text_w)/2:y=972"
T="$T,drawbox=x=214:y=1010:w=70:h=2:color=$RED:t=fill,drawbox=x=214:y=1016:w=70:h=2:color=$RED:t=fill"
T="$T,drawbox=x=796:y=1010:w=70:h=2:color=$RED:t=fill,drawbox=x=796:y=1016:w=70:h=2:color=$RED:t=fill"
ffmpeg -v error -y -i "$IN" -i fade_bottom.png -i fade_top.png -i circle.png -filter_complex "$F;[$prev]$T" -q:v 2 "$OUT"
