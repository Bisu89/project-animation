# Dung Mina Jump Rope EP04 (~14,6 s tu 1 clip 10 s): hook nang goi 130-175 -> 24-175 -> lap 24-175. Bo tu 7,4 s: vung mot tay, day dut manh, mat can.
import os, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); D = [(130, 176), (24, 176), (24, 176)]; T = round(sum(b - a for a, b in D) / 24, 3)
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=5:bordercolor=black@0.55:x=(w-text_w)/2"
def chu(t, size, y, a, b): return f"drawtext={F}:text='{t}':fontsize={size}:y={y}:enable='between(t,{a},{b})'"
v = "[0:v]split=3[s0][s1][s2];" + "".join(f"[s{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(D))
v += ("[p0][p1][p2]concat=n=3:v=1:a=0,fps=24,crop=648:1152:30:108,scale=1080:1920:flags=lanczos," + chu("WAIT FOR", 92, 60, 0, 2.6) + "," + chu("THE FOOTWORK", 92, 162, 0, 2.6) + ","
      + chu("SAVE THIS FLOW", 84, 100, T - 2.6, T) + ",format=yuv420p[v]")
a = f"[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.8}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "ep04-night-gym-flow/video/d1.mp4", "-i", "nhac/nhac-goc-04.m4a", "-filter_complex", v + ";" + a, "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(T), "ep04-night-gym-flow/video/ep04-thu.mp4"], check=True)
