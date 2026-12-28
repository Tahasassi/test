# ritratto realistico dipinto: pennellate dalla piu grande alla piu piccola
import cv2,numpy as np,sys
from multiprocessing import Pool
src=open('estrai.py').read();exec(src[:src.index('def go(k)')].replace('import cv2,numpy as np,onnxruntime as ort,sys','import cv2,numpy as np'))
S=.8
def allinea(k):
    f,y0,y1,L,R=F[k];im=cv2.imread(U+f+'-image.png');g=im.shape[1]/921;im=im[int(y0*g):int(y1*g)];H,W=im.shape[:2]
    if k[0]=='n':
        m=np.zeros((H,W),'uint8');x=[(258,735),(395,728),(402,765),(300,805),(255,800)] if k=='n1' else [(228,690),(380,672),(390,712),(270,750),(225,746)]
        cv2.fillPoly(m,[np.int32([((a)*g,(b-y0)*g) for a,b in x])],255);im=cv2.inpaint(im,cv2.dilate(m,np.ones((13,13))),9,cv2.INPAINT_TELEA)
    d=np.hypot(R[0]-L[0],R[1]-L[1])*g;an=0 if k=='k1' else np.degrees(np.arctan2(R[1]-L[1],R[0]-L[0]));c=((L[0]+R[0])/2*g,((L[1]+R[1])/2-y0)*g)
    M=cv2.getRotationMatrix2D(c,an,495/d);M[0,2]+=OW/2-c[0];M[1,2]+=1180-c[1]
    return cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def go(k):
    cv2.setNumThreads(1);rg=np.random.default_rng(3);I=cv2.resize(allinea(k),None,fx=S,fy=S,interpolation=3);A=cv2.resize(cv2.erode(cv2.imread(f'volti/{k}_2.png',-1)[...,3],np.ones((19,19))),(I.shape[1],I.shape[0]),interpolation=3)
    H,W=A.shape;m=A>127
    # luce: contrasto piu drammatico, dettagli netti
    lab=cv2.cvtColor(I,cv2.COLOR_BGR2LAB).astype(np.float32);l=lab[...,0];cy,cx=int(1180*S),W//2;fz=l[cy-260:cy+260,cx-260:cx+260];lo,hi=np.percentile(fz,[2,97]);l=np.clip((l-lo)/(hi-lo),0,1.15)
    l=l+.45*(l-cv2.GaussianBlur(l,(0,0),45))+.7*(cv2.GaussianBlur(l,(0,0),1.6)-cv2.GaussianBlur(l,(0,0),6));l=np.clip(l,0,1);l=l*l*(3-2*l)*.45+l*.55
    lab[...,0]=l*255;lab[...,1:]=128+(lab[...,1:]-128)*1.15;T=cv2.cvtColor(lab.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR);T=cv2.bilateralFilter(T,9,28,7)
    can=cv2.GaussianBlur(T,(0,0),16);g=cv2.GaussianBlur(cv2.cvtColor(T,6),(0,0),2.5).astype(np.float32);gx=cv2.Sobel(g,5,1,0);gy=cv2.Sobel(g,5,0,1)
    w=7;jx=cv2.GaussianBlur(gx*gx-gy*gy,(0,0),w);jy=cv2.GaussianBlur(2*gx*gy,(0,0),w);th=.5*np.arctan2(jy,jx)+np.pi/2
    cd=np.hypot(((np.arange(W)-cx)/(560*S))[None],((np.arange(H)-1230*S)/(760*S))[:,None])<1 # piu dettaglio sul viso
    for r,tol in((22,9),(12,8),(7,7),(4,6),(2,7),(1,8)):
        ref=cv2.GaussianBlur(T,(0,0),r*.45+.01);df=np.abs(ref.astype(np.float32)-can).sum(2);df=cv2.blur(df,(r+1,r+1));st=max(2,int(r*.75));ys,xs=np.mgrid[r:H-r:st,r:W-r:st];ys=(ys+rg.integers(-st//2,st//2+1,ys.shape)).ravel();xs=(xs+rg.integers(-st//2,st//2+1,xs.shape)).ravel()
        ok=(df[ys,xs]>tol*3)&m[ys,xs]&((r>2)|cd[ys,xs]);ys,xs=ys[ok],xs[ok];o=rg.permutation(len(ys))
        for i in o:
            y,x=int(ys[i]),int(xs[i]);c=ref[y,x].astype(float)+rg.normal(0,2.2 if r>2 else .8);p=[(x,y)];X,Y=float(x),float(y);pa=None
            for _ in range(5 if r>2 else 4):
                a=th[int(Y),int(X)];
                if pa is not None and np.cos(a-pa)<0:a+=np.pi
                pa=a;X+=np.cos(a)*r*1.5;Y+=np.sin(a)*r*1.5
                if not(1<X<W-2 and 1<Y<H-2) or np.abs(ref[int(Y),int(X)].astype(float)-c).sum()>df[y,x]+18:break
                p.append((X,Y))
            cv2.polylines(can,[np.int32(np.array(p)*8)],False,c.clip(0,255).tolist(),max(1,r*2 if r>1 else 1),cv2.LINE_AA,3)
    # piccole luci e scuri finali, come ritocchi a mano
    o=can.astype(np.float32);d=T.astype(np.float32);o=np.where(cd[...,None],o*.72+d*.28,o);cv2.imwrite(f'strada/{k}.png',np.dstack([o.clip(0,255).astype('uint8'),A]))
if __name__=='__main__':
    ks=sys.argv[1:] or['w2','n2','h1','w1']
    with Pool(4) as p:p.map(go,ks)
    cv2.imwrite('../r/ri.jpg',np.hstack([cv2.resize(cv2.imread(f'strada/{k}.png'),(500,679),interpolation=3) for k in ks]))
