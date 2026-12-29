"""Dung EP03 Bottle Kick: ngam -> da trung tu -> chieu lai cham (che nhat nhay 6,37 s) -> nhay lo co."""
import subprocess, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
V = G / "ep03-bottle-kick/video"
CHU = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=6:bordercolor=black@0.55:x=(w-tw)/2"
A0, A1, R0, R1, B0, B1 = 0.7, 6.36, 4.6, 5.5, 6.42, 10.0
DA, DR, DB = A1 - A0, (R1 - R0) * 2, B1 - B0
VA = 4.77 - A0                      # cu va trong ban dung
TONG = DA + DR + DB
f = f"""
[0:v]trim={A0}:{A1},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[a];
[0:v]trim={R0}:{R1},setpts=2*(PTS-STARTPTS),fps=30,crop=594:1056:36:170,scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=0:{DR},drawtext=text='REPLAY':{CHU}:fontsize=70:y=90[r];
[0:v]trim={B0}:{B1},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[b];
[a][r][b]concat=n=3:v=1:a=0,drawtext=text='WATCH THIS KICK':{CHU}:fontsize=78:y=150:enable='lt(t,2.6)',format=yuv420p[v];
[0:a]atrim={A0}:{A1},asetpts=PTS-STARTPTS,aresample=48000,afade=t=out:st={DA-0.05}:d=0.05[aa];
[0:a]atrim={R0}:{R1},asetpts=PTS-STARTPTS,atempo=0.5,aresample=48000,volume=0.7,afade=t=in:d=0.03,apad,atrim=0:{DR}[ar];
[0:a]atrim={B0}:{B1},asetpts=PTS-STARTPTS,aresample=48000,afade=t=out:st={DB-0.4}:d=0.4[ab];
[aa][ar][ab]concat=n=3:v=0:a=1,aformat=channel_layouts=stereo[tieng];
[1:a]atrim=0:{TONG},aresample=48000,volume='if(lt(t,{VA-0.05}),0.30,if(lt(t,{DA+DR}),0,0.30))':eval=frame[beat];
[tieng][beat]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[au]"""
ra = V / "ep03-thu.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(V / "d1.mp4"), "-i", str(G / "nhac/goc-tu-lam-house.wav"),
  "-filter_complex", f.replace("\n", ""), "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
  "-c:a", "aac", "-b:a", "192k", "-t", str(TONG), "-movflags", "+faststart", str(ra)], check=True)
print(ra, round(TONG, 2))
