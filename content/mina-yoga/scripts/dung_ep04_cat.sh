#!/bin/sh
# EP04 ban CAT (chu du an 2026-12-25 "cat bot doan hop bung"): dung clip v2, bo cac doan chan chum thang dung (bung phong):
# d1-v2 5,0-9,9 (dang mo chan) + d2-v2 0,04-3,6 (giu xoac) --xfade 0,3--> d2-v2 5,9-10 (ha chan, child's pose, ngoi quy cuoi).
cd "$(dirname "$0")/../ep04-forearm-split" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=12.26
TXT="$(T 'FOREARM STAND' 66 70 0 2.2),$(T 'TO SPLIT?' 66 146 0 2.2),\
$(T '01 · OPEN TO SPLIT' 46 1120 2.2 4.89),$(T '02 · HOLD & BREATHE' 46 1120 4.9 8.15),$(T '03 · CONTROLLED EXIT' 46 1120 8.16 10.59),\
$(T 'advanced level' 30 1180 2.2 10.59),$(T 'STRENGTH +' 64 70 10.6 $L),$(T 'FLEXIBILITY' 64 144 10.6 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=5.0:9.9,$N[a];[1:v]trim=0.04:3.6,$N[b];[1:v]trim=5.9:10,$N[c];\
[a][b]concat=n=2:v=1,settb=1/24[ab];[c]settb=1/24[c2];[ab][c2]xfade=transition=fade:duration=0.3:offset=8.16,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.3,afade=t=out:st=11.0:d=1.26,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1-v2.mp4 -i video/d2-v2.mp4 -i ../../mina-gym/nhac/thu-vien/fb-22.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep04-thu-cat.mp4
