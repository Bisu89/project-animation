# Keo chan ngay tren khung dau (ca hang ngang, cat bot mep tren) - khong bop hep nguoi.
import cv2,numpy as np
d="ep05-red-varsity/anh/"; I=cv2.imread(d+"d1-khung-a.png");H,W=I.shape[:2];s=H/1484
a,b,r=872*s,1180*s,50*s;y=np.arange(H,dtype=float);g=1+.17*np.clip(np.minimum((y-a)/r,(b-y)/r),0,1)
Y=np.concatenate([[0],np.cumsum(g)[:-1]]);n=int(Y[-1])+1;x=n-H;inv=np.interp(np.arange(n),Y,y).astype(np.float32)
J=cv2.remap(I,np.tile(np.arange(W,dtype=np.float32),(n,1)),np.tile(inv[:,None],(1,W)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(d+"d1-khung-dau.png",J[x:]);print(W,H,x,"chan/cao %.3f"%((500*s+x)/(957*s+x)))
