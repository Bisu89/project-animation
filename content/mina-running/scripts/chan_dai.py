# Keo dai chan tren anh mau do (nen tron): chi gian doan gau quan -> co chan, giu nguyen mat/than/giay.
# python chan_dai.py <vao> <ra> <y_gau_quan> <y_co_chan> <he_so>   (y tinh theo ti le 0..1 chieu cao)
import sys, cv2, numpy as np
src,out,a,b,k=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]); I=cv2.imread(src); H,W=I.shape[:2]; a,b=a*H,b*H; r=.06*H
y=np.arange(H,dtype=float); g=1+(k-1)*np.clip(np.minimum((y-a)/r,(b-y)/r),0,1)          # he so gian muot o hai dau
Y=np.concatenate([[0],np.cumsum(g)[:-1]]); H2=int(Y[-1]); inv=np.interp(np.arange(H2),Y,y).astype(np.float32)
J=cv2.remap(I,np.tile(np.arange(W,dtype=np.float32),(H2,1)),np.tile(inv[:,None],(1,W)),cv2.INTER_CUBIC)
s=H/H2; J=cv2.resize(J,(int(W*s),H),interpolation=cv2.INTER_AREA); p=W-J.shape[1]
cv2.imwrite(out,cv2.copyMakeBorder(J,0,0,p//2,p-p//2,cv2.BORDER_REPLICATE)); print(out,H2-H,"px")
