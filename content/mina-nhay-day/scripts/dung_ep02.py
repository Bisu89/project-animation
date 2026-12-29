# Dung Mina Jump Rope EP02 (~14,3 s tu 1 clip 10 s): khung 0-140 roi quay lai khung 31 phat toi 233 (cap tu the trung nhat, do bang chenh khung).
import os, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); A, B, C = 31, 141, 234; T = round((B + C - A) / 24, 3)
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2"
def chu(t, size, y, a, b): return f"drawtext={F}:text='{t}':fontsize={size}:y={y}:enable='between(t,{a},{b})'"
v = (f"[0:v]split[x][y];[x]trim=start_frame=0:end_frame={B},setpts=PTS-STARTPTS[p];[y]trim=start_frame={A}:end_frame={C},setpts=PTS-STARTPTS[q];[p][q]concat=n=2:v=1:a=0,"
     "fps=24,scale=1080:1920:flags=lanczos," + chu("JUMP ROPE CARDIO", 84, 90, 0, 2.4) + "," + chu("SAVE THIS FOR TODAY", 70, 90, 11.3, T) + ",format=yuv420p[v]")
a = f"[1:a]asplit[m][n];[m][n]acrossfade=d=0.4,atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.8}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "ep02-coral-court/video/d1.mp4", "-i", "nhac/nhac-goc-02.m4a", "-filter_complex", v + ";" + a, "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(T), "ep02-coral-court/video/ep02-thu.mp4"], check=True)
