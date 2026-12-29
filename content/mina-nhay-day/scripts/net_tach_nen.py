# Ban net ve cho reel nen roi: tach nguoi + day khoi nen tinh (trung vi), bo watermark, to day hong.
# python net_tach_nen.py <reel> <tu_giay> <dai_giay> <x> <y> <rong> <cao> <out.mp4>
import sys, subprocess, numpy as np, cv2
src, t0, dai, X, Y, W, H, out = sys.argv[1], *map(float, sys.argv[2:4]), *map(int, sys.argv[4:8]), sys.argv[8]
raw = subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(dai),"-i",src,"-vf",f"fps=24,crop={W}:{H}:{X}:{Y}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
F = np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
k = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# vi tri dau: khoi da phia tren cap quan, lam muot theo thoi gian; ve bau duc nen khong lo mat nguoi mau
dau = []
for f in F:
    h,s,v = cv2.split(cv2.cvtColor(f,cv2.COLOR_BGR2HSV))
    xanh = ((h>=105)&(h<=128)&(s>150)&(v>110)); ys,xs = np.where(xanh)
    if len(ys)<200: dau.append((np.nan,np.nan)); continue
    y0 = np.percentile(ys,1); cx = np.median(xs[ys<y0+30]); a0,a1 = int(max(0,y0-175)),int(y0-105); b0,b1 = int(max(0,cx-60)),int(cx+60)
    da = ((h<20)&(s>45)&(s<190)&(v>90))[a0:a1,b0:b1].astype(np.uint8); da = cv2.morphologyEx(da,cv2.MORPH_OPEN,k(5)); n,_,st,c = cv2.connectedComponentsWithStats(da)
    if n>1 and st[1:,4].max()>120: j = 1+np.argmax(st[1:,4]); dau.append((b0+c[j][0],a0+c[j][1]))
    else: dau.append((np.nan,np.nan))
dau = np.array(dau); i = np.arange(len(dau)); print("khung thieu dau", int(np.isnan(dau[:,0]).sum()))
for c in (0,1):
    ok = ~np.isnan(dau[:,c]); d = np.interp(i,i[ok],dau[ok,c]); d = np.array([np.median(d[max(0,t-3):t+4]) for t in i]); dau[:,c] = np.convolve(np.pad(d,1,mode="edge"),[.25,.5,.25],"valid")
for t,f in enumerate(F):
    hsv = cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v = cv2.split(hsv)
    day = ((h>=158)&(h<=178)&(s>110)&(v>55)).astype(np.uint8)*255
    # nguoi: quan xanh, ao/giay trang gan than, da; ghep thanh khoi lon nhat
    xanh = ((h>=105)&(h<=128)&(s>150)&(v>110)).astype(np.uint8)
    x = np.where(xanh.any(0))[0]; m = np.zeros((H,W),np.uint8)
    if len(x):
        cx = int(np.median(np.where(xanh)[1])); ys = np.where(xanh)[0]; y0, y1 = np.percentile(ys,[2,98]).astype(int)
        gc = np.full((H,W),cv2.GC_BGD,np.uint8); gc[max(0,y0-190):min(H,y1+90), max(0,cx-130):min(W,cx+130)] = cv2.GC_PR_BGD
        sang = (((s<60)&(v>150)) | ((h<22)&(s>40)&(s<190)&(v>110))).astype(np.uint8)
        vung = np.zeros_like(sang); vung[max(0,y0-190):min(H,y1+80), max(0,cx-105):min(W,cx+105)] = 1
        gc[(sang&vung)>0] = cv2.GC_PR_FGD; gc[cv2.erode(xanh,k(3))>0] = cv2.GC_FGD
        cv2.grabCut(f,gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
        m = np.isin(gc,[cv2.GC_FGD,cv2.GC_PR_FGD]).astype(np.uint8)
        m[:max(0,int(dau[t][1])+8)] = 0; m = cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(5)); m = cv2.morphologyEx(m,cv2.MORPH_OPEN,k(9)); n,lab,st,_ = cv2.connectedComponentsWithStats(m)
        if n>1: m = (lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    big = lambda a: cv2.resize(a,(720,1280),interpolation=cv2.INTER_CUBIC)
    cv2.ellipse(m,(int(dau[t][0])+3,int(dau[t][1])-4),(17,24),0,0,360,1,-1); cv2.rectangle(m,(int(dau[t][0])-6,int(dau[t][1])+10),(int(dau[t][0])+10,int(dau[t][1])+38),1,-1)
    M = (cv2.GaussianBlur(big(m*255),(0,0),2)>127).astype(np.uint8)
    vien = cv2.morphologyEx(M,cv2.MORPH_GRADIENT,k(4))*255
    trong = cv2.Canny(cv2.GaussianBlur(big(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)),(0,0),2.2),18,45); trong[cv2.erode(M,k(9))==0] = 0
    yy = np.where(M)[0]
    if len(yy): trong[:yy.min()+130] = 0   # khong ve net mat nguoi mau
    D = (big(day)>127).astype(np.uint8); D = cv2.morphologyEx(D,cv2.MORPH_OPEN,k(3))
    o = np.maximum(vien,(trong*0.6).astype(np.uint8)); o = np.maximum(o,D*150)
    cv2.line(o,(0,1190),(719,1190),50,2)
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); print(len(F),"khung")
