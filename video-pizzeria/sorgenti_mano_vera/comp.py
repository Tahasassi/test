import cv2,numpy as np,json,sys,os
from multiprocessing import Pool
cv2.setNumThreads(1)
A=np.load('m/q2.npy');P=json.load(open('m/plan.json'));fr=A[:,0].astype(int);Q=A[:,1:9].copy()
def gs(x,s):
    r=int(4*s);k=np.exp(-.5*(np.arange(-r,r+1)/s)**2);k/=k.sum();return np.stack([np.convolve(np.pad(c,r,mode='reflect',reflect_type='odd'),k,'valid') for c in x.T],1)
QS={};CT={}
for lo,hi in((0,255),(386,558)):
    s=(fr>=lo)&(fr<hi);q=Q[s]
    med=np.array([np.median(q[max(0,i-3):i+4],0) for i in range(len(q))]);bad=abs(q-med).max(1)>4;q[bad]=med[bad]
    q=gs(q,1.1)*2;c=gs(q.reshape(-1,4,2).mean(1),14)
    for f,a,b in zip(fr[s],q,c):QS[f]=a.reshape(4,2);CT[f]=b
W,H=1080,1920
def cam(f):
    a=f<300;t=(f/254) if a else (f-455)/103
    w=(1030-40*t) if a else (985-45*t)          # larghezza inquadrata nella sorgente 4K
    k=W/w;th=np.deg2rad(15);c=CT[f];cy=(1000 if a else 1040)
    R=np.array([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]])*k   # raddrizza il telefono (inclinato a destra)
    return np.c_[R,np.array([540,cy])-R@c]
def big(x,s):
    y=cv2.GaussianBlur(cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s/4);return cv2.resize(y,(W,H))
def one(f):
    s=cv2.imread(f'm/f/{f:04d}.jpg');M=cam(f);o=cv2.warpAffine(s,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);v=cv2.warpAffine(np.ones(s.shape[:2],np.float32),M,(W,H));v=np.clip(cv2.GaussianBlur(cv2.erode(v,np.ones((3,3)),borderValue=1),(0,0),16)*2-1,0,1)[...,None]
    if v[::8,::8].min()<.99:B=cv2.resize(cv2.GaussianBlur(cv2.resize(o,(270,480),interpolation=3),(0,0),9),(W,H));o=o*v+B*(1-v)
    q=(QS[f]@M[:,:2].T+M[:,2]).astype(np.float32);ui=cv2.imread(f'm/ui/{f:04d}.jpg');h,w=ui.shape[:2]
    # il disegno sborda di 2 px sotto la cornice, cosi' non resta mai un filo verde
    c=q.mean(0);q2=q+(q-c)/np.linalg.norm(q-c,axis=1)[:,None]*3
    ui=cv2.GaussianBlur(ui,(0,0),.7);G=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q2);u=cv2.warpPerspective(ui,G,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    poly=np.zeros((H,W),'uint8');cv2.fillConvexPoly(poly,np.int32(np.round(q2+(q2-c)*.012)),1)
    g=o[...,1]-np.maximum(o[...,0],o[...,2]);g=cv2.GaussianBlur(g,(0,0),.8);a=np.clip((g-4)/22,0,1)*poly
    # luce vera sul vetro: la variazione del verde resta visibile sul sito
    lum=big((o[...,1]*a).astype(np.float32),25)/(big(a.astype(np.float32),25)+1e-3);ref=np.median(lum[a>.9]);sh=np.clip(lum/ref,.8,1.2)[...,None]
    near=cv2.dilate(poly,np.ones((41,41),'uint8'))>0
    d=o.copy();mx=np.maximum(d[...,0],d[...,2]);d[...,1]=np.where(near,np.minimum(d[...,1],mx),d[...,1]);ring=cv2.GaussianBlur(cv2.dilate((a>.35).astype(np.float32),cv2.getStructuringElement(2,(17,17))),(0,0),2);d[...,1]=d[...,1]*(1-ring)+np.minimum(d[...,1],(d[...,0]+d[...,2])/2)*ring
    # colore di base (toni della ripresa un filo piu' caldi e contrastati)
    def grade(x): x=x/255;x=np.clip(x,0,1);x=x+.10*(x-.5)*(1-abs(2*x-1));return x*np.array([.965,1.0,1.035])*255
    u=np.clip(u*.90+9,0,240)*(.55+.45*sh);A3=a[...,None];spill=big((u*A3).astype(np.float32),22)*near[...,None]*(1-A3)*.10
    r=grade(d)*(1-A3)+u*A3+spill
    n=np.random.default_rng(f).normal(0,2.0,(H//2,W//2)).astype(np.float32);r+=cv2.resize(n,(W,H))[...,None]
    return np.clip(r,0,255).astype('uint8'),q
def save(f):r,q=one(f);cv2.imwrite(f'm/o/{f:04d}.png',r,[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    os.makedirs('m/o',exist_ok=True);F=P['F'] if len(sys.argv)<2 else [int(x) for x in sys.argv[1:]]
    with Pool(4) as p:p.map(save,F,chunksize=4)
