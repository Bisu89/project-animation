"""Dung EP04 Kick Harder in 3 Moves: 4 clip, cat theo phach phonk 145 BPM."""
import subprocess
from pathlib import Path
G = Path(__file__).resolve().parent.parent; V = G / "ep04-harder-kicks/video"
P = 60 / 145
CLIP = [("d1", 0.0, 12), ("d2", 0.3, 14), ("d3", 0.25, 12), ("d4", 0.5, 21)]     # ten, cat_tu, so phach
CHU = [("KICK HARDER", "IN 3 MOVES", 0, 2.7)]
t, moc = 0, []
for i, (_, _, n) in enumerate(CLIP):
    moc.append(t); t += n * P
TONG = t
for i, s in enumerate(("10×3", "15×3", "18×3"), 1):
    CHU.append((f"MOVE {i}", s, moc[i], (moc[i + 1] if i < 3 else TONG - 1.7)))
CHU.append(("SAVE THIS", "FOR TRAINING", TONG - 1.6, TONG))
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=6:bordercolor=black@0.55:x=(w-tw)/2"
d = []
for a, b, x, y in CHU:
    d += [f"drawtext=text='{a}':{F}:fontsize=84:y=195:enable='between(t,{x:.3f},{y - 0.01:.3f})'",
          f"drawtext=text='{b}':{F}:fontsize=66:y=290:enable='between(t,{x:.3f},{y - 0.01:.3f})'"]
f = ""
for i, (_, c, n) in enumerate(CLIP):
    L = n * P
    f += (f"[{i}:v]trim={c}:{c + L},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{i}];"
          f"[{i}:a]atrim={c}:{c + L},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={L - 0.05}:d=0.05[a{i}];")
f += "".join(f"[v{i}][a{i}]" for i in range(4)) + "concat=n=4:v=1:a=1[vc][ac];[vc]" + ",".join(d) + ",format=yuv420p[v];"
f += f"[ac]volume=0.75[ac2];[4:a]atrim=0:{TONG},aresample=48000,aformat=channel_layouts=stereo,volume=0.45,afade=t=out:st={TONG - 0.6}:d=0.6[b];[ac2][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
ra = V / "ep04-thu.mp4"
cmd = ["ffmpeg", "-v", "error", "-y"]
for n, _, _ in CLIP: cmd += ["-i", str(V / f"{n}.mp4")]
subprocess.run(cmd + ["-i", str(G / "nhac/goc-tu-lam-phonk-ep04.wav"), "-filter_complex", f, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18",
  "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-t", f"{TONG:.3f}", "-movflags", "+faststart", str(ra)], check=True)
print(ra, round(TONG, 2), [round(m, 2) for m in moc])
