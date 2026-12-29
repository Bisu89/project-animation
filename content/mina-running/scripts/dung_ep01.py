# Dung EP01: d1 0-9,9 + d2 0,04-het; cu nhay khung Muse o d2 3,583 s phong 1,12 khop mat roi thu dan 0,7 s + mo chuyen 3 khung; nhac noi tron 24 nhip (0,22 -> 14,34 s).
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, ".."); V = os.path.join(R, "ep01-night-track", "video")
X = 0.125; CUT = 3.583; A = 9.9; B1 = CUT - 0.04; T = round(A + B1 + (9.9 - CUT) - X, 2)
Z = "(1+0.12*pow(1-min(t/0.7\\,1)\\,2))"
txt = lambda s, z, t0, t1: (f"drawtext=fontfile='C\\:/Windows/Fonts/seguibl.ttf':text='{s}':fontsize={z}:fontcolor=white:borderw=5:bordercolor=black@0.55:"
                            f"x=(w-text_w)/2:y=48:enable='between(t,{t0},{t1})'")
fc = (f"[0:v]trim=0:{A},setpts=PTS-STARTPTS,fps=24,settb=1/24[a];[1:v]trim=0.04:{CUT-0.01},setpts=PTS-STARTPTS,fps=24,settb=1/24[b];"
      f"[1:v]trim={CUT-0.01}:9.9,setpts=PTS-STARTPTS,fps=24,scale=w='2*trunc(360*{Z})':h='2*trunc(640*{Z})':eval=frame:flags=lanczos,crop=720:1280:x='(iw-720)*0.444':y='(ih-1280)*0.324',setsar=1,settb=1/24[c];[b][c]xfade=transition=fade:duration={X}:offset={B1-X-0.03:.3f}[d];"
      f"[a][d]concat=n=2,scale=1080:1920:flags=lanczos,{txt('NIGHT TRACK RUN',70,0,2.4)},{txt('5 KM · EASY PACE',70,T-2.6,T)},format=yuv420p[v];"
      f"[2:a]asplit[m][n];[m]atrim=0:14.36,asetpts=PTS-STARTPTS[p];[n]atrim=0.22,asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.02,"
      f"apad,atrim=0:{T},afade=t=out:st={T-1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[s]")
subprocess.run(["ffmpeg","-y","-v","error","-i",os.path.join(V,"d1.mp4"),"-i",os.path.join(V,"d2.mp4"),"-i",os.path.join(R,"nhac","nhac-goc-01.m4a"),
  "-filter_complex",fc,"-map","[v]","-map","[s]","-t",str(T),"-c:v","libx264","-crf","17","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",
  os.path.join(V,"ep01-thu.mp4")],check=True)
print("ok", T)
