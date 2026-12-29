# Mau net d2: nhay chan sao 1,88-4,1 s + nang cao dui 8,9-10,0 s cua reel, cham 1,5x, khong lap; tach nguoi khoi nen dem (dung lai tach() cua bo-drills), khong mat.
import os, sys, subprocess, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,"bo-drills")); sys.argv=["x",os.path.join(D,"..","ep03-run-like-you-fly","anh")]
import net_ep02 as N
def doc(a,b):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",os.path.join(D,"..","goc","running-goc-03.mp4"),"-vf","setpts=1.5*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,N.H,N.W,3)
if __name__=="__main__":
    from multiprocessing import Pool
    F=np.concatenate([doc(1.88,4.1),doc(8.9,10.0)])
    with Pool(6) as p: M=p.map(N.tach,F)
    N.ve(list(zip(F,M)),"mau-d2-net.mp4")
