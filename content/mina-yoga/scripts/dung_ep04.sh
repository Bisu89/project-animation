#!/bin/sh
# Dung EP04 Forearm Stand Split (ban sua bung, khung d1 v3): d1 0-9,9 + d2 0,04-10 noi cung (khung khop 100 %, da do), nhac fb-22, chu seguibl.
# Soi mat 0-2 s ca 2 clip: khong doi mat -> khong cat dau.
# Chay: sh scripts/dung_ep04.sh
cd "$(dirname "$0")/../ep04-forearm-split" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { # T "chu" size y tu den
  echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"
}
L=19.86
TXT="$(T 'FOREARM STAND' 66 70 0 2.5),$(T 'TO SPLIT?' 66 146 0 2.5),\
$(T '01 · FOREARM STAND' 46 1120 2.5 4.19),$(T '02 · OPEN TO SPLIT' 46 1120 4.2 9.89),\
$(T '03 · HOLD & BREATHE' 46 1120 9.9 14.29),$(T '04 · CONTROLLED EXIT' 46 1120 14.3 17.89),\
$(T 'advanced level' 30 1180 2.5 17.89),\
$(T 'STRENGTH +' 64 70 17.9 $L),$(T 'FLEXIBILITY' 64 144 17.9 $L)"
V="[0:v]trim=0:9.9,setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24[a];[1:v]trim=0.04:10,setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24[b];\
[a][b]concat=n=2:v=1,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.3,afade=t=out:st=18.56:d=1.3,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i ../../mina-gym/nhac/thu-vien/fb-22.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep04-thu.mp4
