# Dung EP02 23,5 s: hook d1 -> d2 (3 bai) -> d3 (3 bai, lien khung) -> ket d1. Diem cat roi vao nhip nhac (102 BPM); nhac noi 14,18 -> 7,13 s (12 nhip).
import os, subprocess
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,".."); V=os.path.join(R,"ep02-running-drills","video"); F=24
seg=[(0,0,72),(1,20,71),(1,92,57),(1,181,56),(2,1,212),(0,140,96)]  # (clip, khung dau, so khung)
o=[0]
for _,_,n in seg: o.append(o[-1]+n)
T=o[-1]/F; t=[x/F for x in o]; d3=t[4]
chu=[("6 RUNNING DRILLS",0,2.4),("A-B SKIP",t[1],t[2]),("STRAIGHT-LEG KICKS",t[2],t[3]),("ANKLING",t[3],d3),("BUTT KICKS",d3,d3+2.95),("HIGH KNEES",d3+2.95,d3+5.95),("HEEL TAPS",d3+5.95,t[5]),("NOW GO RUN",t[5]+.3,T)]
tx=",".join(f"drawtext=fontfile='C\\:/Windows/Fonts/seguibl.ttf':text='{s}':fontsize=70:fontcolor=white:borderw=7:bordercolor=black@0.75:x=(w-text_w)/2:y={48 if s in ('6 RUNNING DRILLS','NOW GO RUN') else 505}:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'" for s,a,b in chu)
fc="".join(f"[{c}:v]trim=start_frame={a}:end_frame={a+n},setpts=PTS-STARTPTS[v{i}];" for i,(c,a,n) in enumerate(seg))
fc+="".join(f"[v{i}]" for i in range(len(seg)))+f"concat=n={len(seg)},scale=1080:1920:flags=lanczos,{tx},format=yuv420p[v];"
fc+=(f"[3:a]asplit[m][n];[m]atrim=0:14.19,asetpts=PTS-STARTPTS[p];[n]atrim=7.12,asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.02,apad,atrim=0:{T},"
     f"afade=t=out:st={T-1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[s]")
subprocess.run(["ffmpeg","-y","-v","error",*sum([["-i",os.path.join(V,f"d{i}.mp4")] for i in (1,2,3)],[]),"-i",os.path.join(R,"nhac","nhac-goc-02.m4a"),"-filter_complex",fc,"-map","[v]","-map","[s]",
 "-r","24","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart",os.path.join(V,"ep02-thu.mp4")],check=True)
print("ok",T,[round(x,2) for x in t])
