"""EP02 Bag Work: giu nguyen hinh da chot (ep02-thu.mp4), thay nhac reel bang tieng danh bao cua Muse + beat house tu lam."""
import subprocess
from pathlib import Path
G = Path(__file__).resolve().parent.parent; V = G / "ep02-bag-work/video"
N = ["d1.mp4", "giu-d1-matsong.mp4", "d2.mp4", "giu-d2-matsong.mp4"]
DOAN = [(0, 0, 3.0), (1, 1.2, 3.0), (2, 0, 3.0), (3, 4.3, 6.2), (0, 7.3, 8.8), (2, 6.0, 7.2), (3, 8.0, 9.4)]
f = "".join(f"[{k+1}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={b-a-0.04:.2f}:d=0.04[s{i}];" for i, (k, a, b) in enumerate(DOAN))
f += "".join(f"[s{i}]" for i in range(7)) + "concat=n=7:v=0:a=1,volume=0.7[t];[5:a]atrim=0:13.79,aresample=48000,aformat=channel_layouts=stereo,volume=0.45,afade=t=out:st=12.8:d=0.95[b];"
f += "[t][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
ra = V / "ep02-thu.mp4"   # hinh lay tu ban dang (da chot); xem xong moi chep de len ban dang
cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(G / "dang-mina-action/mina-action-ep02-bag-work.mp4")]
for n in N: cmd += ["-i", str(V / n)]
subprocess.run(cmd + ["-i", str(G / "nhac/goc-tu-lam-house.wav"), "-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", "13.79", "-movflags", "+faststart", str(ra)], check=True)
print(ra)
