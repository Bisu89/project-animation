"""Dung EP05 Wait for the Last Kick: 3 clip, cat theo phach phonk 145 BPM; beat tat luc giu chan (phach 4-8) va luc bay nguoi (29-30)."""
import subprocess
from pathlib import Path
G = Path(__file__).resolve().parent.parent; V = G / "ep05-last-kick/video"
P = 60 / 145
CLIP = [("d1", 0.10, 12), ("d2", 0.45, 14), ("d3", 0.35, 14)]     # ten, cat_tu, so phach
TONG = sum(n for *_, n in CLIP) * P
F = "fontfile='C\\:/Windows/Fonts/seguibl.ttf':fontcolor=white:borderw=6:bordercolor=black@0.55:x=(w-tw)/2"
f = ""
for i, (_, c, n) in enumerate(CLIP):
    L = n * P
    f += (f"[{i}:v]trim={c}:{c + L},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{i}];"
          f"[{i}:a]atrim={c}:{c + L},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={L - 0.05}:d=0.05[a{i}];")
f += "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[vc][ac];"
f += f"[vc]drawtext=text='WAIT FOR THE LAST KICK':{F}:fontsize=66:y=95:enable='lt(t,2.6)',fade=t=out:st={TONG - 1.1}:d=1.1,format=yuv420p[v];"
tat = f"between(t,{4 * P:.3f},{8 * P - 0.01:.3f})+between(t,{29 * P:.3f},{30 * P - 0.01:.3f})"
f += (f"[ac]volume=0.9[ac2];[3:a]atrim=0:{TONG},aresample=48000,aformat=channel_layouts=stereo,volume='if({tat},0,0.42)':eval=frame,afade=t=out:st={TONG - 1.2}:d=1.2[b];"
      "[ac2][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]")
ra = V / "ep05-thu.mp4"
cmd = ["ffmpeg", "-v", "error", "-y"]
for n, _, _ in CLIP: cmd += ["-i", str(V / f"{n}.mp4")]
subprocess.run(cmd + ["-i", str(G / "nhac/goc-tu-lam-phonk-ep04.wav"), "-filter_complex", f, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17",
  "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-t", f"{TONG:.3f}", "-movflags", "+faststart", str(ra)], check=True)
print(ra, round(TONG, 2))
