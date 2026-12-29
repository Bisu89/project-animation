# Video mau EP02: tach nguoi (do sang, tren nen toi) thanh bong net trang nen den, khong mat; moi bai lap lai tai cap khung trung tu the.
import sys, os, subprocess, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(D,"..","goc","running-goc-02.mp4"); OUT=sys.argv[1]
W,H=576,1024; k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def doc(a,b):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",SRC,"-vf","fps=24","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def tach(f):
    h,s,v=cv2.split(cv2.cvtColor(f,cv2.COLOR_BGR2HSV)); b,g,r=[c.astype(int) for c in cv2.split(f)]
    ng=((v>135)&(r>=g+4)&(r-b<95)&((h<16)|(h>150)|(s<70))).astype(np.uint8); vang=((h>=12)&(h<=24)&(s>88)&(np.arange(H)[:,None]>620)); ng[vang]=0; ng[:,:100]=0; ng[:180]=0; ng[960:]=0
    ng=cv2.morphologyEx(ng,cv2.MORPH_OPEN,k(5)); n,lab,st,c=cv2.connectedComponentsWithStats(cv2.dilate(ng,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,81))))
    j=max(range(1,n),key=lambda i:st[i,4]*(st[i,3]>250)*(abs(c[i][0]-300)<190)); x,y,w,hh=st[j,:4]
    gc=np.full((H,W),cv2.GC_BGD,np.uint8); gc[max(0,y-10):y+hh+12,max(0,x-14):x+w+14]=cv2.GC_PR_BGD
    gc[vang]=cv2.GC_BGD; gc[:,:100]=cv2.GC_BGD
    gc[(ng>0)&(lab==j)]=cv2.GC_PR_FGD; gc[(cv2.erode(ng,k(9))>0)&(lab==j)]=cv2.GC_FGD
    X0,Y0,X1,Y1=max(0,x-40),max(0,y-40),min(W,x+w+40),min(H,y+hh+40); g=gc[Y0:Y1,X0:X1].copy()
    cv2.grabCut(f[Y0:Y1,X0:X1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK); gc[:]=0; gc[Y0:Y1,X0:X1]=g
    m=np.isin(gc,[1,3]).astype(np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(11)),cv2.MORPH_OPEN,k(5))
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,91))))
    m=m*(lab==1+np.argmax(st[1:,4])) if n>1 else m; return cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,k(21))
def lap(a,b,dai):
    F=doc(a,b); M=POOL.map(tach,F); S=np.array([cv2.resize(m*255,(72,128),interpolation=cv2.INTER_AREA).astype(float) for m in M]); n=len(M)
    d=lambda i,j:abs(S[i]-S[j]).mean()
    best=min(((d(i,j+1)+d(i-1,j))/2,i,j) for i in range(1,n//2) for j in range(max(i+12,n*3//5),n-1)); _,i,j=best
    print(a,b,"lap",i,j,"chenh %.1f / lien ke %.1f"%(best[0],np.mean([d(t,t+1) for t in range(n-1)])))
    idx=list(range(0,j+1))
    while len(idx)<dai*24: idx+=range(i,j+1)
    return [(F[t],M[t]) for t in idx[:int(dai*24)]]
def ve(ds,out):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","20","-pix_fmt","yuv420p",os.path.join(OUT,out)],stdin=subprocess.PIPE)
    big=lambda a:cv2.resize(a,(720,1280),interpolation=cv2.INTER_CUBIC)
    for f,m in ds:
        B=(cv2.GaussianBlur(big(m*255),(0,0),2)>127).astype(np.uint8); o=cv2.morphologyEx(B,cv2.MORPH_GRADIENT,k(4))*255
        t=cv2.Canny(cv2.GaussianBlur(big(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)),(0,0),2),18,45); t[cv2.erode(B,k(9))==0]=0
        y=np.where(B)[0]; t[:(y.min() if len(y) else 0)+125]=0
        p.stdin.write(np.maximum(o,(t*.7).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print(out,len(ds))
if __name__=='__main__':
    from multiprocessing import Pool
    POOL=Pool(6)
    ve(lap(1.88,4.1,3.8)+lap(4.62,5.66,3.1)+lap(5.9,6.92,3.1),"mau-d2-net.mp4")
    ve(lap(7.25,8.6,3.2)+lap(8.9,10.0,3.0)+lap(10.28,12.3,3.8),"mau-d3-net.mp4")
