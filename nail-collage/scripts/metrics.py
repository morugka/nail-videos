import sys, subprocess, numpy as np, cv2
src=sys.argv[1]; W,H=540,960; fps=5
p=subprocess.Popen(["ffmpeg","-v","error","-i",src,"-vf",f"fps={fps},scale={W}:{H},format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
prev=None;i=0;out=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,np.uint8).reshape(H,W)
    c=f[H//5:H*4//5, W//8:W*7//8]
    sharp=cv2.Laplacian(c,cv2.CV_32F).var()
    sm=cv2.GaussianBlur(f,(0,0),3).astype(np.float32)
    mot=0 if prev is None else float(np.abs(sm-prev).mean())
    prev=sm
    # skin/nail presence: pinkish pixels
    out.append((i/fps,sharp,mot)); i+=1
np.save(sys.argv[2],np.array(out)); print(i)
