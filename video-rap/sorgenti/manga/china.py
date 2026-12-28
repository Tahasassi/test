import cv2,numpy as np,onnxruntime as ort,sys,re
from multiprocessing import Pool
def PI(a,b,extrapolate=True):
    t=np.arange(-200,1500,1.);m0=(b[1]-b[0])/(a[1]-a[0]);m1=(b[-1]-b[-2])/(a[-1]-a[-2]);v=np.interp(t,a,b);v=np.where(t<a[0],b[0]+(t-a[0])*m0,np.where(t>a[-1],b[-1]+(t-a[-1])*m1,v));w=np.hanning(27);w/=w.sum();z=np.convolve(v,w,'same');z[:20]=v[:20];z[-20:]=v[-20:]
    return lambda y:np.interp(y,t,z)
src=open('estrai.py').read();exec(src[:src.index('def go(k)')])
S=2;TW,TH=1000*S,1100*S
KS=[380,520,665,900,1060,1180,1300,1420,1505,1620,1715,1790,1960,2150,2400]
KT=[392,452,522,570,600,655,725,797,820,846,874,902,962,1022,1075]
def go(k):
    cv2.setNumThreads(1);f,y0,y1,L,R=F[k];im=cv2.imread(U+f+'-image.png');g=im.shape[1]/921;im=im[int(y0*g):int(y1*g)];H,W=im.shape[:2]
    d=np.hypot(R[0]-L[0],R[1]-L[1])*g;sc=495/d;an=np.degrees(np.arctan2(R[1]-L[1],R[0]-L[0]));c=((L[0]+R[0])/2*g,((L[1]+R[1])/2-y0)*g)
    M=cv2.getRotationMatrix2D(c,an,sc);M[0,2]+=OW/2-c[0];M[1,2]+=1180-c[1]
    I=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A=cv2.imread(f'volti/{k}_2.png',-1)[...,3]
    # prospettiva dall'alto: fronte larga, mento piccolo, linee curve verso il basso
    Y,X=np.mgrid[:TH,:TW].astype(np.float32)/S;u=(X-500)/215
    inv=PI(KT,KS,extrapolate=True);yc=Y+u*u*np.interp(Y,[400,560,655,800,1000],[6,8,13,24,40]).astype(np.float32)
    ys=inv(yc).astype(np.float32);hs=np.interp(yc,[400,520,655,800,900,1020],[.475,.455,.425,.40,.385,.345]).astype(np.float32);xs=1050+(X-500)/hs
    J=cv2.remap(I,xs,ys,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);AA=cv2.remap(A,xs,ys,cv2.INTER_LINEAR)/255.
    B=cv2.resize(J,(TW//2,TH//2),interpolation=3)
    for _ in range(6):B=cv2.bilateralFilter(B,9,22,6)
    G=cv2.cvtColor(cv2.resize(B,(TW,TH),interpolation=2),6).astype(np.float32)/255
    p=G[600*S:800*S,330*S:670*S];lo,hi=np.percentile(p,[3,92]);G=np.clip((G-lo)/(hi-lo),0,1.2)
    G=G+.55*(G-cv2.resize(cv2.GaussianBlur(cv2.resize(G,(TW//4,TH//4)),(0,0),20),(TW,TH)))
    G=cv2.GaussianBlur(G,(0,0),3.2)
    q=cv2.cvtColor(cv2.bilateralFilter(J,7,20,4),6).astype(np.float32)/255/(hi-lo+.15)
    D=cv2.GaussianBlur(q,(0,0),2.6)-.985*cv2.GaussianBlur(q,(0,0),4.8);ln=cv2.GaussianBlur(np.clip((.002-D)*70,0,1),(0,0),1.5);ln=np.clip((ln-.42)*5,0,1)
    # tratteggio a pennino: spessore secondo il tono
    def hat(a,gap):
        t=np.radians(a);v=((X-500)*np.sin(t)+Y*np.cos(t)+2.2*np.sin(X/37+Y/53))/gap;return np.abs((v%1)-.5)*2
    e=lambda th,z=30:np.clip((th-G)*z+.5,0,1)
    blk=e(.30);h1=np.clip((np.clip((.60-G)/.30,0,1)*.62-hat(38,8.5)*1.0+.02)*9,0,1)*(G<.6);h2=np.clip((np.clip((.44-G)/.2,0,1)*.6-hat(-42,8.5)+.02)*9,0,1)*(G<.44)
    K=np.maximum.reduce([blk,h1,h2,ln]);K=cv2.GaussianBlur(K.astype(np.float32),(0,0),.9)
    hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
    o=hx('#f3e8d8')*(1-K[...,None])+hx('#1d110b')*K[...,None]
    np.save(f'manga/{k}_K.npy',K);cv2.imwrite(f'manga/{k}.png',np.dstack([o,AA*255]).clip(0,255).astype('uint8'))
if __name__=='__main__':
    ks=sys.argv[1:] or['w1','w2','n1','n2']
    with Pool(4) as p:p.map(go,ks)
    cv2.imwrite('../r/ch.jpg',np.hstack([cv2.resize(cv2.imread(f'manga/{k}.png'),(700,770),interpolation=3) for k in ks[:3]]))
