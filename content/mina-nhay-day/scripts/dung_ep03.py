# Dung Mina Jump Rope EP03 (~14,1 s tu 1 clip 10 s): hook bat cheo tay 187-214 -> 33-158 -> lap 35-218. Bo cu da chan (tu 9,2 s): vay toc, quan trong co ngan.
import os, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); D = [(187, 215), (33, 159), (35, 219)]; T = round(sum(b - a for a, b in D) / 24, 3)
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2"
def chu(t, size, y, a, b): return f"drawtext={F}:text='{t}':fontsize={size}:y={y}:enable='between(t,{a},{b})'"
v = "[0:v]split=3[s0][s1][s2];" + "".join(f"[s{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(D))
v += ("[p0][p1][p2]concat=n=3:v=1:a=0,fps=24,crop=600:1066:0:180,scale=1080:1920:flags=lanczos," + chu("CAN YOU DO THIS", 82, 70, 0, 2.8) + "," + chu("FOR 30 SECONDS?", 82, 165, 0, 2.8) + ","
      + chu("TRY IT TOMORROW MORNING", 62, 90, 11.2, T) + ",format=yuv420p[v]")
a = f"[1:a]asplit[m][n];[m][n]acrossfade=d=0.4,atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.8}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "ep03-seaside/video/d1.mp4", "-i", "nhac/nhac-goc-03.m4a", "-filter_complex", v + ";" + a, "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(T), "ep03-seaside/video/ep03-thu.mp4"], check=True)
