#!/bin/sh
# Dung EP07 3 Moves Against Gravity: 3 canh cat (nhu reel goc), noi xfade 0,3 s.
# d1 1,5-8,5 (bo khung net ve Muse chen o dau + doan dung thang; ket truoc khi tay roi ghe xuong san),
# d2 1,8-6,5 (bo doan quy yen dau, bo giu thua cuoi), d3 0,5-6,5 (chan len tuong chu L, giu ~2 s).
# Nhac fb-21 (thu vien), chu seguibl.
cd "$(dirname "$0")/../ep07-against-gravity" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=17.1
TXT="$(T '3 MOVES' 72 70 0 2.8),$(T 'AGAINST GRAVITY' 60 152 0 2.8),\
$(T '01 · SHOULDER OPENER' 44 1120 0.3 6.84),$(T '02 · DOLPHIN POSE' 44 1120 6.85 11.24),$(T '03 · WALL L-HOLD' 44 1120 11.25 $L),\
$(T 'hold each 1 min' 30 1180 0.3 $L),$(T 'SAVE FOR' 56 36 14.6 $L),$(T 'LATER' 56 100 14.6 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24,settb=1/24"
V="[0:v]trim=1.5:8.5,$N[a];[1:v]trim=1.8:6.5,$N[b];[2:v]trim=0.5:6.5,$N[c];\
[a][b]xfade=transition=fade:duration=0.3:offset=6.7[ab];[ab][c]xfade=transition=fade:duration=0.3:offset=11.1,$TXT[v];\
[3:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=15.8:d=1.3,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i video/d3.mp4 -i ../../mina-gym/nhac/thu-vien/fb-21.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep07-thu.mp4
