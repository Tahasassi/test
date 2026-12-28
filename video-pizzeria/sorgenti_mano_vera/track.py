import cv2,numpy as np,subprocess
W,H=2048,1080
p=subprocess.Popen(['ffmpeg','-v','error','-i','cl/5075217.mp4','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
def green(f):
    f=f.astype(np.int16);return ((f[...,1]-np.maximum(f[...,0],f[...,2]))>28).astype('uint8')
def fit(P):
    # retta robusta: RANSAC + minimi quadrati
    r=np.random.default_rng(0);best=None;bn=-1
    for _ in range(150):
        a,b=P[r.integers(len(P),size=2)];d=b-a;n=np.hypot(*d)
        if n<25: continue
        nn=np.array([-d[1],d[0]])/n;q=abs((P-a)@nn)<1.6;s=q.sum()
        if s>bn:bn=s;best=q
    Q=P[best];c=Q.mean(0);u=np.linalg.svd(Q-c)[2];return c,u[1],best.sum()
Qd=[];i=0;prev=None
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    f=np.frombuffer(b,'uint8').reshape(H,W,3);g=green(f);n,L,st,_=cv2.connectedComponentsWithStats(g);k=1+np.argmax(st[1:,4]);m=(L==k).astype('uint8')
    if prev is None:
        # orientamento iniziale dal bordo sinistro (lungo)
        ys,xs=np.nonzero(m);h=cv2.convexHull(np.stack([xs,ys],1).astype(np.int32));bx=cv2.boxPoints(cv2.minAreaRect(h));e=[bx[(j+1)%4]-bx[j] for j in range(4)];l=max(e,key=lambda v:np.hypot(*v));l=l/np.hypot(*l);l=l if l[1]>0 else -l;ax=l
    down=ax;right=np.array([down[1],-down[0]])
    ys,xs=np.nonzero(m-cv2.erode(m,np.ones((3,3),'uint8')));P=np.stack([xs,ys],1).astype(float);u=P@right;v=P@down;u0,u1,v0,v1=u.min(),u.max(),v.min(),v.max();w=u1-u0;hh=v1-v0
    def ext(a,b,lo,hi,sg,N=90):
        o=[]
        for q in np.linspace(lo,hi,N):
            s=abs(a-q)<1.5
            if s.any(): j=np.argmax(b[s]*sg);o.append(P[s][j])
        return np.array(o)
    Lf=fit(ext(v,u,v0+.12*hh,v0+.88*hh,-1));Rt=fit(ext(v,u,v0+.12*hh,v0+.55*hh,1));Tp=fit(ext(u,v,u0+.08*w,u1-.08*w,-1));Bt=fit(ext(u,v,u0+.10*w,u0+.62*w,1))
    X=lambda A,B:np.linalg.solve(np.array([A[1],B[1]]),np.array([A[0]@A[1],B[0]@B[1]]))
    q=np.array([X(Lf,Tp),X(Rt,Tp),X(Rt,Bt),X(Lf,Bt)]);Qd.append(np.r_[q.ravel(),Lf[2],Rt[2],Tp[2],Bt[2]]);d=q[3]-q[0];ax=d/np.hypot(*d);prev=q;i+=1
Qd=np.array(Qd);np.save('m/quad_raw.npy',Qd);print(len(Qd));print(Qd[::60].round(1))
q=Qd[:,:8].reshape(-1,4,2)
print('jitter',np.abs(np.diff(q,2,axis=0)).max((1,2)).round(1).tolist()[:558:6]);l=lambda a,b:np.hypot(*(q[:,a]-q[:,b]).T)
for a,b in((0,1),(1,2),(2,3),(3,0)):x=l(a,b);print(a,b,x.min().round(1),np.median(x).round(1),x.max().round(1))
