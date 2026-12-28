import cv2,numpy as np,onnxruntime as ort,sys
from multiprocessing import Pool
U='/root/.claude/uploads/54720ab9-11e0-5d85-9d1a-a30c3dd756f2/'
# nome: file, taglio y0,y1, occhi (coordinate su larghezza 921), rotazione ammessa
F={'w1':('f7719f72',442,1790,(318,1015),(545,1015)),'w2':('6055137b',442,1790,(305,997),(533,1000)),'w3':('f44777c9',472,1822,(262,1043),(490,1048)),
'k1':('f6bce53b',246,1580,(385,798),(573,768)),'h1':('7ac3bff0',540,1800,(395,1113),(632,1103)),'n1':('f76a8956',350,1620,(280,925),(478,918)),'n2':('59340263',350,1620,(243,884),(456,886))}
OW,OH=2100,2850;hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
def go(k):
    cv2.setNumThreads(1);f,y0,y1,L,R=F[k];im=cv2.imread(U+f+'-image.png');g=im.shape[1]/921;im=im[int(y0*g):int(y1*g)];H,W=im.shape[:2]
    if k[0]=='n': # via il marchio dal cappello
        m=np.zeros((H,W),'uint8');x=[(258,735),(395,728),(402,765),(300,805),(255,800)] if k=='n1' else [(228,690),(380,672),(390,712),(270,750),(225,746)]
        cv2.fillPoly(m,[np.int32([((a)*g,(b-y0)*g) for a,b in x])],255);im=cv2.inpaint(im,cv2.dilate(m,np.ones((9,9))),7,cv2.INPAINT_TELEA)
    so=ort.SessionOptions();so.intra_op_num_threads=1;rgb=cv2.cvtColor(im,4).astype(np.float32)/255
    s=ort.InferenceSession('model/isnet.onnx',so);a=s.run(None,{s.get_inputs()[0].name:(cv2.resize(rgb,(1024,1024))-.5).transpose(2,0,1)[None]})[0][0,0]
    s=ort.InferenceSession('model/hs.onnx',so);b=s.run(None,{s.get_inputs()[0].name:((cv2.resize(rgb,(320,320))-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]})[0][0,0]
    n=lambda a:cv2.resize((a-a.min())/(a.max()-a.min()),(W,H));a,b=n(a),n(b);r=np.clip((np.arange(H)/H-.5)/.1,0,1)[:,None];a=np.maximum(a,b*r)
    # allineo tutti i volti sugli occhi
    d=np.hypot(R[0]-L[0],R[1]-L[1])*g;sc=495/d;an=0 if k=='k1' else np.degrees(np.arctan2(R[1]-L[1],R[0]-L[0]));c=((L[0]+R[0])/2*g,((L[1]+R[1])/2-y0)*g)
    M=cv2.getRotationMatrix2D(c,an,sc);M[0,2]+=OW/2-c[0];M[1,2]+=1180-c[1]
    I=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=cv2.warpAffine(a,M,(OW,OH),flags=cv2.INTER_LINEAR)
    A=cv2.GaussianBlur(A,(0,0),2);A=np.clip((A-.45)*8+.5,0,1)
    S=cv2.resize(I,(OW//2,OH//2),interpolation=3)
    for _ in range(5):S=cv2.bilateralFilter(S,9,24,6)
    G=cv2.cvtColor(cv2.resize(S,(OW,OH),interpolation=2),6).astype(np.float32)/255
    # luce normalizzata sul viso: guance e fronte
    cx,cy=OW//2,1180;fz=G[cy-330:cy+330,cx-330:cx+330];lo,hi=np.percentile(fz,[3,93]);G=np.clip((G-lo)/(hi-lo),0,1.15)
    G=G+.45*(G-cv2.resize(cv2.GaussianBlur(cv2.resize(G,(OW//4,OH//4)),(0,0),26),(OW,OH)))
    raw=cv2.GaussianBlur(cv2.cvtColor(I,6).astype(np.float32)/255,(0,0),3)
    for sx in(-1,1):
        ex=cx+sx*248;ey=1180-(39*sx if k=='k1' else 0);Y,X=np.mgrid[:OH,:OW].astype(np.float32);d=((X-ex)/165)**2+((Y-ey)/72)**2;m=np.clip((1.25-d)/.5,0,1);b=raw[ey-55:ey+55,ex-130:ex+130];l,h=np.percentile(b,[4,95]);G=G*(1-m)+m*np.clip((raw-l)/(h-l),0,1)*.95
    if k[0]=='n': # berretto a tinta piatta
        Y,X=np.mgrid[:OH,:OW].astype(np.float32);t=np.clip((890+((X-cx)/430)**2*130-Y)/12,0,1);G=G*(1-t)+t*np.clip(G,.33,.42)
    q=cv2.cvtColor(cv2.bilateralFilter(I,7,20,4),6).astype(np.float32)/255/(hi-lo+.15)
    D=cv2.GaussianBlur(q,(0,0),2.4)-.98*cv2.GaussianBlur(q,(0,0),4.3);ln=np.clip((.004-D)*70,0,1);ln=cv2.GaussianBlur(ln,(0,0),1.2);ln=np.clip((ln-.45)*6,0,1)
    G=cv2.GaussianBlur(G,(0,0),2.6);yy,xx=np.mgrid[:OH,:OW].astype(np.float32);p=15.;u=(xx+yy)*.7071*2*np.pi/p;v=(xx-yy)*.7071*2*np.pi/p;T=(np.cos(u)+np.cos(v))/4+.5
    e=lambda th,z=40:np.clip((G-th)*z+.5,0,1)[...,None]
    um,md,sk,pa=hx('#3a2216'),hx('#7d533c'),hx('#c99a78'),hx('#f3e8d8')
    # 1: carta e retino; 2: toni di terra d'ombra
    dots=np.clip((G-.30-(T-.5)*.46)*14+.5,0,1)[...,None]
    o1=um*(1-dots)+pa*dots;o1=o1*(1-e(.62))+pa*e(.62);o1=o1*e(.2)+um*(1-e(.2))
    d2=np.clip((G-.80-(T-.5)*.26)*16+.5,0,1)[...,None]
    o2=um*(1-e(.27))+md*e(.27);o2=o2*(1-e(.47))+sk*e(.47);o2=o2*(1-d2)+pa*d2
    for j,o in((1,o1),(2,o2)):
        o=o*(1-ln[...,None])+um*ln[...,None]
        al=(A*255).astype('uint8');el=lambda n:cv2.getStructuringElement(2,(n,n));gb=lambda z,w:cv2.GaussianBlur(z,(0,0),w).astype(np.float32)[...,None]/255
        inn=gb(cv2.erode(al,el(11)),1.5);mid=gb(cv2.dilate(al,el(5)),1.5);out=gb(cv2.dilate(al,el(27)),1.5)
        o=o*inn+um*(1-inn);o=o*mid+pa*(1-mid);A2=out[...,0];cv2.imwrite(f'volti/{k}_{j}.png',np.dstack([o.clip(0,255),A2*255]).astype('uint8'))
if __name__=='__main__':
    with Pool(4) as p:p.map(go,sys.argv[1:] or list(F))
    for j in(1,2):
        R=[]
        for k in F:
            i=cv2.resize(cv2.imread(f'volti/{k}_{j}.png',-1),(300,407),interpolation=3);a=i[...,3:]/255.;R.append((i[...,:3]*a+np.array([27,39,211])*(1-a)).astype('uint8'))
        cv2.imwrite(f'volti/t{j}.png',np.hstack(R))
    cv2.imwrite('../r/oc.png',np.vstack([np.hstack([cv2.imread(f'volti/{k}_2.png')[y:y+h,550:1550] for k in('w1','w2')]) for y,h in((950,420),)]+[np.hstack([cv2.imread(f'volti/{k}_2.png')[950:1370,550:1550] for k in('n1','h1')]),np.hstack([cv2.imread(f'volti/{k}_2.png')[500:1370,550:1550] for k in('k1','n2')])]));cv2.imwrite('../r/vo.png',np.vstack([cv2.imread('volti/t1.png'),cv2.imread('volti/t2.png')]))
