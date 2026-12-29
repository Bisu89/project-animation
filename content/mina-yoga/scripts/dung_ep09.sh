#!/bin/sh
# Dung EP09 Seated Split to Reverse Balance: d1 0,3-10 (mau reel) + d2 0,04-8,0 (@cuoi: vuon tay, ha xuong, len lai, bo giu thua cuoi).
# Nhac fb-28 (thu vien), chu seguibl.
cd "$(dirname "$0")/../ep09-reverse-balance" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=17.66
TXT="$(T 'CAN YOU' 72 70 0 2.8),$(T 'DO THIS?' 72 150 0 2.8),\
$(T '01 · SEATED SPLIT' 44 1120 0.3 4.39),$(T '02 · LEAN BACK' 44 1120 4.4 6.19),$(T '03 · REVERSE TABLE LIFT' 44 1120 6.2 13.69),$(T '04 · AGAIN + HOLD' 44 1120 13.7 $L),\
$(T 'flexibility challenge' 30 1180 0.3 $L),$(T 'SAVE TO TRY' 60 70 15.2 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=0.3:10,$N[a];[1:v]trim=0.04:8.0,$N[b];[a][b]concat=n=2:v=1,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=16.3:d=1.36,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i ../../mina-gym/nhac/thu-vien/fb-28.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep09-thu.mp4
