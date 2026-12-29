# Dung Mina Jump Rope EP01: d1 lan 2, cat 0-9,1 s (sau 9,45 s dau day trai lo lung khong co tay cam); khung cuoi day tren dau -> lap lai muot.
import os, subprocess
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); os.chdir(R); T = 9.1
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2"
def chu(t, size, y, a, b): return f"drawtext={F}:text='{t}':fontsize={size}:y={y}:enable='between(t,{a},{b})'"
v = (f"[0:v]trim=0:{T},setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos," + ",".join([
     chu("JUMP ROPE FLOW", 84, 90, 0, 2.4), chu("10 minutes a day", 50, 195, 0, 2.4),
     chu("HOW MANY CAN YOU DO?", 70, 90, 6.7, T)]) + ",format=yuv420p[v]")
a = f"[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.5}:d=0.5,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "ep01-court-jump-rope/video/d1.mp4", "-i", "nhac/nhac-goc-01.m4a", "-filter_complex", v + ";" + a,
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(T),
    "ep01-court-jump-rope/video/ep01-thu.mp4"], check=True)
