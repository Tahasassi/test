# ritagli -> illustrazione a campiture piatte + inchiostro
import cv2,numpy as np,onnxruntime as ort
from multiprocessing import Pool
B='/tmp/claude-0/s/216845335802/scratchpad/';E=B+'emp/'
J={'den':('m_fephzCUJ7VM_maxres3.jpg',(140,0,920,720),1),'fr':('m_1DXs771fzQY_maxres1.jpg',(330,0,1280,720),1)}
def go(k):
    cv2.setNumThreads(1);f,(x0,y0,x1,y1),lu=J[k];im=cv2.imread(E+f);H,W=im.shape[:2];so=ort.SessionOptions();so.intra_op_num_threads=1
    rgb=cv2.cvtColor(np.clip(im*lu,0,255).astype('uint8'),4).astype(np.float32)/255
    s=ort.InferenceSession(B+'rap/model/isnet.onnx',so);a=s.run(None,{s.get_inputs()[0].name:(cv2.resize(rgb,(1024,1024))-.5).transpose(2,0,1)[None]})[0][0,0]
    s=ort.InferenceSession(B+'rap/model/hs.onnx',so);b=s.run(None,{s.get_inputs()[0].name:((cv2.resize(rgb,(320,320))-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]})[0][0,0]
    n=lambda a:cv2.resize((a-a.min())/(a.max()-a.min()),(W,H));A=np.maximum(n(a),n(b)*.9)[y0:y1,x0:x1];I=im[y0:y1,x0:x1]
    S=1500/I.shape[0];sz=(int(I.shape[1]*S),1500);I=cv2.resize(I,sz,interpolation=4);A=cv2.GaussianBlur(cv2.resize(A,sz,interpolation=2),(0,0),3);A=np.clip((A-.5)*7+.5,0,1)
    lab=cv2.cvtColor(I,cv2.COLOR_BGR2LAB).astype(np.float32);l=lab[...,0]/255;m=A>.8;lo,hi=np.percentile(l[m],[1,99]);l=np.clip((l-lo)/(hi-lo),0,1)**(.8 if k=='st' else .95);l=np.clip(l+.5*(l-cv2.GaussianBlur(l,(0,0),40)),0,1);lab[...,0]=l*255;lab[...,1:]=128+(lab[...,1:]-128)*1.25
    T=cv2.cvtColor(lab.clip(0,255).astype('uint8'),cv2.COLOR_LAB2BGR);C=T
    for _ in range(6):C=cv2.bilateralFilter(C,9,32,7)
    L=cv2.cvtColor(C,cv2.COLOR_BGR2LAB).astype(np.float32);p=L[m];p=p[np.random.default_rng(1).choice(len(p),40000)]
    cv2.setRNGSeed(2);_,_,c=cv2.kmeans(p,18,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS)
    best=np.full(l.shape,-1,np.float32);out=np.zeros_like(L);lb=np.argmin(((L[...,None,:]-c)**2).sum(-1),-1) 
    for i in range(18):
        w=cv2.GaussianBlur((lb==i).astype(np.float32),(0,0),2.6);u=w>best;best=np.where(u,w,best);out[u]=c[i]
    out=cv2.cvtColor(out.clip(0,255).astype('uint8'),cv2.COLOR_LAB2BGR).astype(np.float32)
    g=cv2.cvtColor(T,6).astype(np.float32)/255;d=cv2.GaussianBlur(g,(0,0),2.2)-.985*cv2.GaussianBlur(g,(0,0),4.6);ink=np.clip(1+np.tanh((d+.004)*70),0,1);ink=cv2.GaussianBlur(ink,(0,0),1)[...,None]
    out=out*(.18+.82*ink);cv2.imwrite(E+f'ill_{k}.png',np.dstack([out.clip(0,255).astype('uint8'),(A*255).astype('uint8')]))
if __name__=='__main__':
    with Pool(3) as p:p.map(go,J)
    R=[]
    for k in J:
        i=cv2.imread(E+f'ill_{k}.png',-1).astype(np.float32);a=i[...,3:]/255;R.append(cv2.resize((i[...,:3]*a+np.array([60,70,60])*(1-a)).astype('uint8'),None,fx=.5,fy=.5,interpolation=3))
    cv2.imwrite(B+'r/ill.jpg',np.hstack(R))
