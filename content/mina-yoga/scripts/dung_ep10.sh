#!/bin/sh
# Dung EP10 Front Split in 3 Steps: d1 0,3-10 + d2 0,04-10 + d3 0,04-9,5 (chuoi @cuoi lien canh, khong cat giua de khoi nhay).
# Khung rong nhu reel (xoac doc chan trai het ngang khung -> khong crop). Nhac fb-08 (thu vien), chu seguibl.
cd "$(dirname "$0")/../ep10-front-split" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=29.12
TXT="$(T 'FRONT SPLIT' 72 70 0 2.8),$(T 'IN 3 STEPS' 72 150 0 2.8),\
$(T '01 · LOW LUNGE' 44 1120 0.3 9.69),$(T '02 · LUNGE QUAD STRETCH' 44 1120 9.7 19.65),$(T '03 · FRONT SPLIT' 44 1120 19.66 $L),\
$(T 'hold each 30 sec' 30 1180 0.3 $L),$(T 'SAVE & TRY TODAY' 60 70 26.4 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=0.3:10,$N[a];[1:v]trim=0.04:10,$N[b];[2:v]trim=0.04:9.5,$N[c];[a][b][c]concat=n=3:v=1,$TXT[v];\
[3:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=27.6:d=1.52,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i video/d3.mp4 -i ../../mina-gym/nhac/thu-vien/fb-08.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep10-thu.mp4
