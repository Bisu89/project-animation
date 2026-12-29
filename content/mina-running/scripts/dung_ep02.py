# Dung EP02 Lakeside Run: 1 clip lien, 2 chu, nhac goc reel. Dung: python dung_ep02.py [tu] [den]
import os, subprocess, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,".."); V=os.path.join(R,"ep02-lakeside-run","video")
a=float(sys.argv[1]) if len(sys.argv)>1 else 0.042; b=float(sys.argv[2]) if len(sys.argv)>2 else 9.46; T=round(b-a,2)
txt=lambda s,t0,t1,y=170:(f"drawtext=fontfile='C\\:/Windows/Fonts/seguibl.ttf':text='{s}':fontsize=70:fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2:y={y}:enable='between(t,{t0},{t1})'")
fc=(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos,setsar=1,{txt('LAKESIDE RUN',0,2.6)},{txt('ONE MORE KM',T-2.6,T,56)},format=yuv420p[v];"
    f"[1:a]atrim=0:{T},afade=t=out:st={T-1}:d=1,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[s]")
subprocess.run(["ffmpeg","-y","-v","error","-i",os.path.join(V,"d1.mp4"),"-i",os.path.join(R,"nhac","nhac-goc-02.m4a"),"-filter_complex",fc,"-map","[v]","-map","[s]","-t",str(T),
 "-c:v","libx264","-crf","17","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",os.path.join(V,"ep02-thu.mp4")],check=True); print("ok",T)
