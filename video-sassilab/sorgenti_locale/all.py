import sys,os,glob,cv2,math,numpy as np;sys.path.insert(0,'loc')
import paint as P
from paint import load,paint,words
from scipy.interpolate import PchipInterpolator as PI
from multiprocessing import Pool
FPS=24;TOT=15.5;N=372
CY,CZ=7.32,1.12;PY=CY-.02;SW=.0780;SH=SW*16/9;pz=CZ+.006+SH/2;TF=math.tan(math.radians(31));dend=SH/2/TF
K=[(0,-10.4,2.15),(1.6,-7.3,2.1),(3.1,-1.7,1.85),(4.1,.6,1.55),(5.8,2.35,1.36),(7.6,4.3,1.36),(9.1,6.0,1.40),(10.2,PY-.60,1.34),(13.2,PY-.44,pz+.052),(15.5,PY-dend,pz)]
py=PI([k[0] for k in K],[k[1] for k in K]);pzz=PI([k[0] for k in K],[k[2] for k in K])
def cam(t):
    y=float(py(t));z=float(pzz(t))
    if t>13.2:u=(t-13.2)/(TOT-13.2);q=.75*u*u*(3-2*u)+.25*u;d=.44*(dend/.44)**q;y=PY-d;z=pz+.052*(d-dend)/(.44-dend)
    return .05*math.sin(t*.9)*max(0,min(1,(9-t)/3))*min(1,t),y,z
B=lambda i:(i//3)%124
def hr(i):
    p=f'loc/w/{i:04d}.exr';return words(p) if os.path.exists(p) else None
def frame(i):
    m=paint(*load(f'loc/r/{i:04d}.exr'),B(i),hr=hr(i),show=float(np.clip((15.27-i/FPS)/.27,0,1)));t=i/FPS
    if t>3.9:
        x,y,z=cam(t);s=960/TF/(PY-y);w,h=SW*s,SH*s;cx=540-x*s;cy=960-(pz-z)*s
        if w>14:
            q=paint(*load('loc/r/0000.exr'),B(i),hr=hr(0));k=w/1080
            if k<.6:q=cv2.GaussianBlur(q,(0,0),.42/k)
            A=np.float32([[k,0,cx-w/2+k/2-.5],[0,k,cy-h/2+k/2-.5]]);W=cv2.warpAffine(q,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            X=np.clip(np.minimum(np.arange(1080)+.5-(cx-w/2),(cx+w/2)-np.arange(1080)-.5)+.5,0,1);Y=np.clip(np.minimum(np.arange(1920)+.5-(cy-h/2),(cy+h/2)-np.arange(1920)-.5)+.5,0,1);a=(Y[:,None]*X[None])[...,None].astype(np.float32);m=m*(1-a)+W*a
    return m
def one(i):
    o=f'loc/p/{i:04d}.jpg'
    if os.path.exists(o):return
    m=frame(i)+np.random.default_rng(i).normal(0,.004,(1920,1080,1));cv2.imwrite(o,(np.clip(m,0,1)*255+.5).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
    cv2.setNumThreads(1);os.makedirs('loc/p',exist_ok=True)
    if len(sys.argv)>1:
        L=[int(x) for x in sys.argv[2].split(',')];o=[cv2.resize(frame(i),(648,1152),interpolation=cv2.INTER_AREA) for i in L];cv2.imwrite(sys.argv[1],(np.clip(np.hstack(o),0,1)*255).astype(np.uint8)[...,::-1])
    else:
        L=[i for i in range(N) if os.path.exists(f'loc/r/{i:04d}.exr')]
        with Pool(4) as p:p.map(one,L,chunksize=4)
        print(len(glob.glob('loc/p/*.jpg')))
