# Mau net EP02: reel 1,0-11,0 s NGUYEN toc do, 1 mach, khong lap; mat bi lam mo truoc khi lay net (tam mat noi suy theo giay).
import os, subprocess, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(D,"..","goc","running-goc-02.mp4"); OUT=os.path.join(D,"..","ep02-lakeside-run","anh","mau-d1-net.mp4")
W,H=720,1280; Q=2.795
T=[1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,11]
X=[140,132,123,115,109,114,112,117,145,152,145,122,105,87,59,55,44,32,30]; Y=[148,158,150,158,150,150,133,105,115,95,107,97,92,102,89,92,92,90,90]
r=subprocess.run(["ffmpeg","-v","error","-ss","1.0","-t","10","-i",SRC,"-vf","fps=24,scale=720:1280","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,H,W)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s","720x1280","-r","24","-i","-","-an","-c:v","libx264","-vf","scale=540:960","-crf","30","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    t=1+i/24; c=(int(np.interp(t,T,X)*Q),int(np.interp(t,T,Y)*Q)); m=np.zeros((H,W),np.float32); cv2.ellipse(m,c,(62,72),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),12)
    g=cv2.GaussianBlur(f,(0,0),3.2).astype(np.float32); g=(g*(1-m)+cv2.GaussianBlur(f,(0,0),26)*m).astype(np.uint8)
    e=cv2.dilate(cv2.Canny(g,14,34),np.ones((3,3),np.uint8)); p.stdin.write((255-e).tobytes())
p.stdin.close(); p.wait(); print(len(F),os.path.getsize(OUT)//1024,"KB")
