import cv2,numpy as np,re
from multiprocessing import Pool
s=open('m/track.py').read();exec(s[s.index('def green'):s.index('Qd=[]')])
def run(rg):
    prev=None;out=[]
    for i in range(*rg):
        f=cv2.resize(cv2.imread(f'm/f/{i:04d}.jpg'),(2048,1080),interpolation=cv2.INTER_AREA);g=green(f);n,L,st,_=cv2.connectedComponentsWithStats(g);k=1+np.argmax(st[1:,4]);m=(L==k).astype('uint8')
        if prev is None: ax=np.array([-.5,.87])
        for it in range(2):
            down=ax;right=np.array([down[1],-down[0]]);e=m-cv2.erode(m,np.ones((3,3),'uint8'));ys,xs=np.nonzero(e);P=np.stack([xs,ys],1).astype(float);u=P@right;v=P@down;u0,u1,v0,v1=u.min(),u.max(),v.min(),v.max();w=u1-u0;hh=v1-v0
            def ext(a,b,lo,hi,sg):
                o=[]
                for q in np.linspace(lo,hi,90):
                    z=np.nonzero(abs(a-q)<1.5)[0]
                    if len(z):o.append(P[z[np.argmax(b[z]*sg)]])
                return np.array(o)
            Lf=fit(ext(v,u,v0+.12*hh,v0+.88*hh,-1));Rt=fit(ext(v,u,v0+.12*hh,v0+.55*hh,1));TL=ext(v,u,v0+.12*hh,v0+.13*hh,-1)@right;TR=ext(v,u,v0+.12*hh,v0+.13*hh,1)@right;l_,r_=np.median(TL),np.median(TR);ww=r_-l_;Tp=fit(np.vstack([ext(u,v,l_+.10*ww,l_+.20*ww,-1),ext(u,v,r_-.20*ww,r_-.10*ww,-1)]));Bt=fit(ext(u,v,u0+.1*w,u0+.62*w,1))
            X=lambda A,B:np.linalg.solve(np.array([A[1],B[1]]),np.array([A[0]@A[1],B[0]@B[1]]));q=np.array([X(Lf,Tp),X(Rt,Tp),X(Rt,Bt),X(Lf,Bt)]);d=q[3]-q[0];ax=d/np.hypot(*d)
        prev=q
        # pollice in coordinate schermo 390x844
        M=cv2.getPerspectiveTransform(q.astype(np.float32),np.float32([[0,0],[390,0],[390,844],[0,844]]));z=cv2.warpPerspective(m,M,(390,844));no=(z==0).astype('uint8');no[:300]=0;no[:, :14]=0;no[830:]=0;no=cv2.morphologyEx(no,cv2.MORPH_OPEN,np.ones((9,9)));n,L,st,_=cv2.connectedComponentsWithStats(no)
        t=[-1,-1]
        if n>1:
            k=1+np.argmax(st[1:,4]);ys,xs=np.nonzero(L==k);j=ys<ys.min()+14;t=[xs[j].mean(),ys.min()]
        out.append([i,*q.ravel(),*t])
    return out
if __name__=='__main__':
    with Pool(4) as p:R=p.map(run,[(0,86),(86,170),(170,255),(386,558)])
    A=np.array(sum(R,[]));np.save('m/q2.npy',A);q=A[:,1:9].reshape(-1,4,2)
    for lo,hi in((0,255),(386,558)):
        s=(A[:,0]>=lo)&(A[:,0]<hi);Q=q[s];print(lo,'jit',np.abs(np.diff(Q,2,axis=0)).max((1,2)).max().round(1),[np.round([np.hypot(*(Q[:,a]-Q[:,b]).T).min(),np.hypot(*(Q[:,a]-Q[:,b]).T).max()]).tolist() for a,b in((0,1),(1,2),(2,3),(3,0))])
        print([(int(r[0]),int(r[9]),int(r[10])) for r in A[s][::4]])
