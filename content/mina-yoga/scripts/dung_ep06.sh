#!/bin/sh
# Dung EP06 Up Dog <-> Down Dog: d1 1,5-9,9 (cat dau: Muse anh->video dung yen + nhoe chong doi 0-1,4 s)
# + d2 0,04-9,2 (d2 gen lai lan 2; ket luc dung chap tay mat nghieng, bo 9,3-10 s quay mat ra may vi mat tron/khac mat chuan, soi_mat 0,26-0,32).
# Nhac fb-19 (thu vien), chu seguibl.
cd "$(dirname "$0")/../ep06-up-down-dog" || exit 1
F="fontfile='C\:/Windows/Fonts/seguibl.ttf'"
T() { echo "drawtext=$F:text='$1':fontsize=$2:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y=$3:enable='between(t,$4,$5)'"; }
L=17.56
TXT="$(T 'MORNING FLOW' 66 70 0 2.5),$(T 'WAKE UP YOUR SPINE' 54 146 0 2.5),\
$(T '01 · UPWARD DOG' 44 1120 0.3 2.49),$(T '02 · DOWNWARD DOG' 44 1120 2.5 8.39),$(T '03 · FLOW THROUGH' 44 1120 8.4 13.39),$(T '04 · ROLL UP TO STAND' 44 1120 13.4 $L),\
$(T 'try this flow' 30 1180 0.3 $L),$(T 'SAVE FOR' 56 36 15.4 $L),$(T 'YOUR MORNING' 56 100 15.4 $L)"
N="setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=24"
V="[0:v]trim=1.5:9.9,$N[a];[1:v]trim=0.04:9.2,$N[b];[a][b]concat=n=2:v=1,$TXT[v];\
[2:a]atrim=0:$L,afade=t=in:d=0.2,afade=t=out:st=16.3:d=1.26,loudnorm=I=-16:TP=-1.5:LRA=11[m]"
ffmpeg -v error -i video/d1.mp4 -i video/d2.mp4 -i ../../mina-gym/nhac/thu-vien/fb-19.m4a -filter_complex "$V" -map "[v]" -map "[m]" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $L -y video/ep06-thu.mp4
