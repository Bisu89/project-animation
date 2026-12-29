# Do khung giat (>1,6x lan can) / dung hinh (<0,4x). Dung: python do_giat.py <clip.mp4>
import subprocess,sys,numpy as np
r=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","scale=90:160,format=gray","-f","rawvideo","-"],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,160,90).astype(float); d=abs(F[1:]-F[:-1]).mean((1,2)); med=np.array([np.median(d[max(0,i-4):i+5]) for i in range(len(d))])
print(len(F),"tb",d.mean().round(2)); print("giat:",[(round((i+1)/24,2),round(d[i]/med[i],2)) for i in np.where(d>1.6*med)[0]]); print("dung:",[(round((i+1)/24,2),round(d[i]/med[i],2)) for i in np.where(d<.4*med)[0]])
