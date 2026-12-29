# Mina Affiliate EP04: d1 0-9,92 noi cung d2 (khung lien nhau) | cat 2 doan lap cua d2 (4 va 3 nhip nhac)
# Cho cat lap: nan hinh theo optical flow trong N khung thay cho xfade -> khong bong ma. Nhac goc keo cham 4 %.
import cv2, numpy as np, subprocess, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep04-black-ruffle"); os.chdir(E)
W, H, N = 720, 1280, 5
def rd(f):
    b = subprocess.run(["ffmpeg","-v","error","-i",f,"-f","rawvideo","-pix_fmt","bgr24","-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, H, W, 3)
a, b = rd("video/d1.mp4"), rd("video/d2.mp4")
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def nan(p, q, t):
    g = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (p, q)]
    f, r = dis.calc(g[0], g[1], None), dis.calc(g[1], g[0], None)
    P = cv2.remap(p, gx - t*f[..., 0], gy - t*f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Q = cv2.remap(q, gx - (1-t)*r[..., 0], gy - (1-t)*r[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = float(np.clip((t - .5)*4 + .5, 0, 1))          # doi anh nhanh o giua, hinh da khop nen khong thay
    return cv2.addWeighted(P, 1-m, Q, m, 0)
def noi(i, k):  # i -> i+k, nan trong N khung quanh cho cat
    return [nan(b[j], b[j+k], (n+1)/(N+1)) for n, j in enumerate(range(i-N//2, i-N//2+N))]
i1, k1, i2, k2, end = 31, 41, 153, 31, 217
out = list(a[:238]) + list(b[0:i1-N//2]) + noi(i1, k1) + list(b[i1+k1-N//2+N: i2-N//2]) + noi(i2, k2) + list(b[i2+k2-N//2+N: end])
s1 = 238 + i1; s2 = 238 + i2 - k1; dai = len(out)/24
print("khung", len(out), "dai", round(dai, 2), "| noi o giay", [round(x/24, 2) for x in (238, s1, s2)])
p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","24","-i","-","-i","../nhac/nhac-goc-04.m4a","-filter_complex",
  f"[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v];[1:a]atempo=0.96,apad,atrim=0:{dai},afade=t=out:st={dai-1.1}:d=1,loudnorm=I=-16:TP=-1.5:LRA=11[m]",
  "-map","[v]","-map","[m]","-c:v","libx264","-crf","17","-preset","medium","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","video/ep04-thu.mp4"], stdin=subprocess.PIPE)
for f in out: p.stdin.write(f.tobytes())
p.stdin.close(); assert p.wait() == 0
