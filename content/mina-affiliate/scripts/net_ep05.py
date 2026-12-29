# Mau net ve EP05: canny sau khi lam mo, xoa vung mat + chu tren ao, 24 fps. python net_ep05.py
import cv2, numpy as np, os, subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); T=os.path.join(R,"..","..","..","muse-auto","models","yunet.onnx")
det=cv2.FaceDetectorYN.create(T,"",(360,640),0.5,0.3,5)
for n,a,b in (("d1",0,6.0),("d2",6.0,11.6)):
    c=cv2.VideoCapture(os.path.join(R,"goc","affiliate-goc-05.mp4")); i=0; box=None; o=os.path.join(R,"ep05-red-varsity","anh",f"mau-{n}-tho.mp4")
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s","720x1280","-r","30","-i","-","-r","24","-pix_fmt","yuv420p","-crf","18",o],stdin=subprocess.PIPE); m=k=0
    while True:
        ok,f=c.read()
        if not ok: break
        t=i/30; i+=1
        if t<a or t>=b: continue
        k+=1; _,d=det.detect(cv2.resize(f,(360,640)))
        if d is not None: box=max(d,key=lambda q:q[2]*q[3])[:4]*2; m+=1
        g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),2.6)
        e=cv2.dilate(cv2.Canny(g,18,45),np.ones((2,2),np.uint8))
        if box is not None:
            x,y,w,h=box; cx,cy=int(x+w/2),int(y+h/2); cv2.ellipse(e,(cx,cy),(int(w*.62),int(h*.62)),0,0,360,0,-1)
        p.stdin.write(e.tobytes())
    p.stdin.close(); p.wait(); print(n,k,"khung, thay mat",m)
