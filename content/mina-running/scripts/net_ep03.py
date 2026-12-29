# Mau net EP03 d1: reel 0,125-1,55 s (sai buoc bay, may di theo), lam cham 2,6 lan bang noi suy khung, 1 mach khong lap; che mat.
import os, subprocess, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(D,"..","goc","running-goc-03.mp4"); OUT=os.path.join(D,"..","ep03-run-like-you-fly","anh","mau-d1-net.mp4")
W,H,K,A,B=576,1024,2.6,.125,1.55; Q=W/250
X=[130,127,125,125,122,122,117,120,117,120,122,128,128]; Y=[195,195,197,207,200,197,195,208,202,202,206,216,214]; T=[i/8 for i in range(13)]
r=subprocess.run(["ffmpeg","-v","error","-ss",str(A),"-t",str(B-A),"-i",SRC,"-vf",f"setpts={K}*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,H,W)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s",f"{W}x{H}","-r","24","-i","-","-an","-vf","scale=720:1280","-c:v","libx264","-crf","24","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    t=A+i/24/K; c=(int(np.interp(t,T,X)*Q),int((np.interp(t,T,Y)-1)*Q)); m=np.zeros((H,W),np.float32); cv2.ellipse(m,c,(26,22),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),5)
    g=cv2.GaussianBlur(f,(0,0),1.8).astype(np.float32); g=(g*(1-m)+cv2.GaussianBlur(f,(0,0),14)*m).astype(np.uint8)
    p.stdin.write((255-cv2.dilate(cv2.Canny(g,30,80),np.ones((2,2),np.uint8))).tobytes())
p.stdin.close(); p.wait(); print(len(F),os.path.getsize(OUT)//1024,"KB")
