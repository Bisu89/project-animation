#!/bin/sh
# Dung EP05 Strength & Surrender Flow: d1 0-9,9 + d2 0,04-10 noi cung (khung khop), nhac goc reel (nhac-goc-05), chu seguibl.
# Soi mat 0-2 s ca 2 clip: khong doi mat -> khong cat dau.
cd "$(dirname "$0")/../ep05-strength-surrender" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=19.86
TXT="$(T 'STRONG + SOFT' 66 70 0 2.6),$(T 'IN ONE FLOW' 66 146 0 2.6),\
$(T '01 · THREE-LEGGED DOG' 44 1120 0.3 2.89),$(T '02 · KNEE TO CHEST' 44 1120 2.9 6.39),$(T '03 · HEART OPENER' 44 1120 6.4 11.89),\
$(T '04 · SURRENDER' 44 1120 11.9 14.79),$(T '05 · PLANK LEG LIFT' 44 1120 14.8 17.19),$(T '06 · DOG SPLIT' 44 1120 17.2 $L),\
$(T 'try this flow' 30 1180 0.3 $L),$(T 'SAVE THIS FLOW' 64 70 17.2 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=0:9.9,$N[a];[1:v]trim=0.04:10,$N[b];[a][b]concat=n=2:v=1,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=18.56:d=1.3,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i ../nhac/nhac-goc-05.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep05-thu.mp4
