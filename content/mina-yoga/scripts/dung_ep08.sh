#!/bin/sh
# Dung EP08 Feel-Good Stretch: d1 0,3-10 (mau reel 0-8) + d2 0,04-9,6 (@cuoi, gen lai lan 2 giu nguoi nghieng: ban 1 quay chinh dien frog -> mat tron, soi_mat 0,23-0,39).
# Nhac fb-22 (thu vien), chu seguibl.
cd "$(dirname "$0")/../ep08-feel-good-stretch" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=19.26
TXT="$(T 'FEEL-GOOD' 72 70 0 2.8),$(T 'STRETCH' 72 150 0 2.8),\
$(T '01 · KNEELING COBRA' 44 1120 0.3 4.19),$(T '02 · SEATED TWIST' 44 1120 4.2 10.69),$(T '03 · HIP OPENER' 44 1120 10.7 14.49),$(T '04 · SIDE REACH' 44 1120 14.5 $L),\
$(T 'your body will thank you' 30 1180 0.3 $L),$(T 'SAVE FOR LATER' 60 70 16.8 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=0.3:10,$N[a];[1:v]trim=0.04:9.6,$N[b];[a][b]concat=n=2:v=1,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=17.9:d=1.36,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i ../../mina-gym/nhac/thu-vien/fb-22.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep08-thu.mp4
