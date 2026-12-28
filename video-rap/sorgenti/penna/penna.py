# disegno a biro: migliaia di tratti sottili seguono luce e forma
import cv2,numpy as np,sys,time
import importlib.util as iu
sp=iu.spec_from_file_location('c','penna/corpo.py');C=iu.module_from_spec(sp);sp.loader.exec_module(C)
rg=np.random.default_rng(4);cv2.setNumThreads(4);S=2;W,H=1080,1920 # lavoro a 1080, tratti a 2160
b=np.load('penna/corpo.npz');up=lambda a,i=cv2.INTER_CUBIC:cv2.resize(a,(W,H),interpolation=i)
T=np.clip(up(b['ton']),0,1);I=cv2.resize(b['I'].astype('uint8'),(W,H),interpolation=0);so=up(b['so']);dep=up(b['t'],0);nor=up(b['nor'])
t=np.load('penna/testa.npz');hs=.262;ct=C.cam((0,1.455,.03))[:2]*2;Mh=np.float32([[hs,0,ct[0]-850*hs-2],[0,hs,ct[1]-1960*hs+12]]);a=cv2.warpAffine(cv2.resize(t['a'],None,fx=1,fy=1),Mh,(W,H),flags=cv2.INTER_AREA)/255.
gh=cv2.warpAffine(cv2.GaussianBlur(t['G'],(0,0),1.5),Mh,(W,H),flags=cv2.INTER_LINEAR,borderValue=1.)
corpo=I>0;
for v,(lo,hi,a0,a1) in{1:(5,92,.20,.86),2:(5,85,.30,1.05),3:(5,70,.5,1.1)}.items():
    q=I==v;l_,h_=np.percentile(T[q],[lo,hi]);T[q]=a0+(a1-a0)*np.clip((T[q]-l_)/(h_-l_),0,1)**1.15
T0=T.copy();fg=np.where(corpo,T,.6).astype(np.float32);cre=np.clip(cv2.GaussianBlur(fg,(0,0),9)-cv2.GaussianBlur(fg,(0,0),2.5),0,1)*corpo
P3=lambda P:np.int32([np.array(C.cam(p)[:2])*2*8 for p in P])
def forma(P,v):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P3(P)],255,cv2.LINE_AA,3);m=m/255.;return m,v
colli=[[(q*.02,1.475,.09),(q*.12,1.475,.05),(q*.165,1.41,.1),(q*.105,1.3,.135),(q*.03,1.385,.145)] for q in(-1,1)];scollo=[(-.075,1.49,.07),(.075,1.49,.07),(.04,1.39,.14),(.003,1.31,.145),(-.04,1.39,.14)]
for P_,v_ in[(scollo,.86)]+[(c,.40) for c in colli]:
    m_,v_=forma(P_,v_);T=T*(1-m_)+v_*m_
L=np.where(corpo,.04+.94*T-.95*cre,1.);L=np.where((~corpo)&(so<1),.42+.58*so,L);L=L*(1-a)+a*np.clip(.06+.98*gh,0,1);L=L.astype(np.float32)
# ombra della barba sul collo
yy,xx=np.mgrid[:H,:W].astype(np.float32);L*=1-(1-a)*corpo*.45*np.exp(-(((xx-ct[0]-14)/95)**2+((yy-ct[1]-20)/48)**2))
# direzione: per il viso segue i tratti, per i vestiti avvolge la forma
B=cv2.GaussianBlur(L,(0,0),2);gx=cv2.Sobel(B,5,1,0);gy=cv2.Sobel(B,5,0,1);w=9;jx=cv2.GaussianBlur(gx*gx-gy*gy,(0,0),w);jy=cv2.GaussianBlur(2*gx*gy,(0,0),w);th=.5*np.arctan2(jy,jx)+np.pi/2;co=np.hypot(jx,jy)/(cv2.GaussianBlur(gx*gx+gy*gy,(0,0),w)+1e-6)
nb=cv2.GaussianBlur(nor,(0,0),5);tc=np.arctan2(nb[...,1],nb[...,0])+np.pi/2
can=np.ones((H*S,W*S),np.float32);INK=0
def tratto(px,py,an,l,w,al,cu=0,wob=.6):
    n=max(5,int(l/5));s=np.linspace(-.5,.5,n);aa=an+cu*s;dx=np.cumsum(np.cos(aa))*l/n;dy=np.cumsum(np.sin(aa))*l/n;dx-=dx.mean();dy-=dy.mean();r=rg.normal(0,wob,2);x=px+dx+r[0]*np.sin(s*5+rg.random()*6);y=py+dy+r[1]*np.sin(s*4+rg.random()*6);return np.stack([x,y],1),w,al
def stendi(tr,cl=None):
    global can
    # due strati per peso cosi i tratti si sommano come inchiostro
    for al in(.42,.62,.85):
        q=[z for z in tr if z[2]==al]
        for i in range(0,len(q),350):
            m=np.zeros((H*S,W*S),np.uint8)
            for p,w,_ in q[i:i+350]:cv2.polylines(m,[np.int32(p*S*16)],False,255,w,cv2.LINE_AA,4)
            can*=1-al*(m.astype(np.float32)/255)*(1 if cl is None else cl)
def zona(mask,ang,passi,n,l,w,al,peso=1.,cu=.25,gam=1.):
    ys,xs=np.nonzero(mask);cl=cv2.resize(cv2.GaussianBlur(cv2.dilate(mask.astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),1),(W*S,H*S))
    for it in range(passi):
        cur=cv2.GaussianBlur(cv2.resize(can,(W,H),interpolation=cv2.INTER_AREA),(0,0),3.2);de=np.clip(cur-L,0,1)[ys,xs]**gam*peso;de[de<.035]=0;s=de.sum()
        if s<=0:break
        k=min(n,int(s/ (l[0]*.55))+1);id=np.searchsorted(np.cumsum(de)/s,rg.random(k));id=np.clip(id,0,len(ys)-1);tr=[]
        for i in id:
            y,x=ys[i],xs[i];an=ang(y,x)+rg.normal(0,.07);tr.append(tratto(x+rg.random(),y+rg.random(),an,rg.uniform(*l),w,al,rg.normal(0,cu)))
        stendi(tr,cl)
t0=time.time();hd=a>.5;bo=corpo&~hd;te=(~corpo)&(so<.98)&~hd
F=lambda o:lambda y,x:th[y,x]+o if co[y,x]>.35 else -.85+o
zona(te,lambda y,x:-.38,5,2600,(46,90),2,.42)
zona(te&(so<.5),lambda y,x:.25,2,1500,(30,60),2,.42)
gia=bo&(I==1);pan=bo&(I==2);sca=bo&(I>=3)
zona(gia,lambda y,x:-.95,7,7000,(26,60),1,.62,cu=.08)
zona(gia&(L<.62),lambda y,x:-.55,6,7000,(22,48),1,.62,cu=.08)
zona(gia&(L<.42),lambda y,x:.6,6,7000,(18,36),1,.85,cu=.08)
zona(gia&(L<.25),lambda y,x:-1.35,5,6000,(16,30),2,.62,cu=.08)
zona(pan,lambda y,x:-.75,7,7000,(20,46),1,.62,cu=.1)
zona(pan&(L<.6),lambda y,x:-.25,5,6000,(18,38),1,.62,cu=.15)
zona(pan&(L<.38),lambda y,x:.7,5,5000,(16,30),1,.85,cu=.1)
zona(sca,lambda y,x:-.6,5,2000,(10,24),1,.62)
# pieghe: segni secchi nelle valli
ys,xs=np.nonzero((cre>.05)&bo);pz=cre[ys,xs];ii=rg.choice(len(ys),min(1500,len(ys)),replace=False,p=pz/pz.sum());stendi([tratto(xs[i],ys[i],th[ys[i],xs[i]],rg.uniform(14,34),2,.62,rg.normal(0,.3)) for i in ii],cv2.resize(bo.astype(np.float32),(W*S,H*S)))
zona(hd,F(0),9,6000,(8,17),1,.62,cu=.5)
zona(hd,F(0),9,6000,(5,11),1,.85,cu=.4)
zona(hd&(L<.5),lambda y,x:-.8,5,5000,(6,13),1,.62)
zona(hd&(L<.35),F(0),5,5000,(5,10),2,.62,cu=.6)
print('tratti',time.time()-t0)
# contorni ripassati a mano libera
def linea(p,n=2,w=2,al=.62,wob=1.1,cl=None):
    p=np.asarray(p,float)
    if len(p)<4:return
    out=[]
    for _ in range(n):
        q=p.copy();m=len(q);k=np.arange(m);o=rg.normal(0,wob*.5,2);
        for j in range(2):q[:,j]+=o[j]+wob*.7*np.sin(k/rg.uniform(9,22)+rg.random()*6)
        i=0
        while i<m-3:
            e=min(m,i+int(rg.uniform(30,85)));out.append((q[max(0,i-5):e],w,al));i=e
    stendi(out,cl)
lab=np.where(hd,9,I).astype('uint8')
for v in(1,2,3):
    cs,_=cv2.findContours((lab==v).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        if len(c)<60:continue
        c=c[:,0].astype(float);k=np.ones(9)/9;c=np.stack([np.convolve(np.r_[c[-4:,j],c[:,j],c[:4,j]],k,'valid') for j in(0,1)],1)[::2];linea(np.vstack([c,c[:4]]),3)
# salti di profondita: braccia davanti al busto, pieghe forti
e=(cv2.morphologyEx(np.where(corpo,dep,9).astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>.035)&cv2.erode(bo.astype('uint8'),np.ones((9,9))).astype(bool)
ys,xs=np.nonzero(e);0 and stendi([tratto(xs[i],ys[i],np.arctan2(nb[ys[i],xs[i],1],nb[ys[i],xs[i],0])+np.pi/2,18,2,.62) for i in rg.integers(0,max(1,len(ys)),min(700,len(ys)))])
cs,_=cv2.findContours((a>.5).astype('uint8'),0,cv2.CHAIN_APPROX_NONE);c=max(cs,key=len)[:,0].astype(float);c=c[(c[:,1]<ct[1]-330)];
c=c[np.argsort(np.arctan2(c[:,1]-(ct[1]-330),c[:,0]-ct[0]))][::2];linea(c,3,2,.62,.8)
# cuciture e dettagli disegnati
pj=lambda P,n=12:np.concatenate([np.linspace(C.cam(p)[:2]*2,C.cam(q)[:2]*2,n,endpoint=False) for p,q in zip(P,P[1:])]);sm=lambda p:np.stack([np.convolve(np.pad(p[:,j],5,'edge'),np.ones(11)/11,'valid') for j in(0,1)],1)
zf=lambda x,y:.148-1.0*x*x
def D(P,n=2,w=2,al=.85):linea(sm(pj([(x,y,zf(x,y)) for x,y in P])),n,w,al,.7)
D([(-.018,1.3),(-.02,1.15),(-.016,.86)]);D([(.02,1.3),(.022,1.15),(.022,.86)]);D([(-.19,.885),(0,.875),(.19,.885)],2)
for q in(-1,1):D([(q*.055,1.24),(q*.16,1.245),(q*.158,1.215),(q*.106,1.185),(q*.056,1.21),(q*.055,1.24)],2);D([(q*.06,1.21),(q*.064,1.1),(q*.15,1.105),(q*.155,1.21)],2);0
bt=[(0.002,y) for y in(1.25,1.17,1.09,.99,.905)]+[(-.106,1.2),(.106,1.2)]
NT=cv2.resize(1-np.clip(a,0,1).astype(np.float32),(W*S,H*S))
for P_ in colli+[scollo]:
    q=np.array([C.cam(p)[:2]*2 for p in P_+[P_[0]]]);linea(np.concatenate([np.linspace(u,v,24,endpoint=False) for u,v in zip(q,q[1:])]),3,2,.85,.8,NT)
# cucitura spalle e tasche dei jeans
for q in(-1,1):linea(sm(pj([(q*.2,1.42,.03),(q*.215,1.33,.08),(q*.19,1.24,.1)])),2,2,.62,.7)
# orecchie complete e visiera cucita
for q,dx in((-1,-143),(1,139)):
    g=np.linspace(-1.75,1.7,44);X0=ct[0]+dx;Y0=ct[1]-116;linea(np.stack([X0+q*15*np.cos(g)-q*2,Y0+36*np.sin(g)],1),2,2,.62,.6,NT);linea(np.stack([X0-q*4+q*9*np.cos(g),Y0-2+20*np.sin(g)],1),2,1,.85,.4,NT)
# scarpe: suola, punta, lacci
for A_,B_ in(((-.155,-.05),(-.185,.15)),((.24,.02),(.3,.2))):
    A_=np.array(A_);B_=np.array(B_);d_=(B_-A_)/np.linalg.norm(B_-A_);n_=np.array([d_[1],-d_[0]]);W3=lambda l,o,y:C.cam((*(lambda v:(v[0],y,v[1]))(A_+d_*l+n_*o),))[:2]*2
    g=np.linspace(-.2,3.35,40);bl=[W3(.2+.052*np.sin(t_),.052*np.cos(t_),.018) for t_ in g];linea(bl,3,2,.62,.6)
    linea([W3(.165+.02*np.sin(t_),.042*np.cos(t_),.082) for t_ in np.linspace(0,np.pi,24)],2,2,.62,.5)
    for l_ in(.075,.1,.125):linea(np.linspace(W3(l_,-.026,.1),W3(l_+.008,.026,.1),12),2,2,.85,.6)
for x_,y_ in bt:
    c=C.cam((x_,y_,zf(x_,y_)))[:2]*2;g=np.linspace(0,12.5,30);can_=(np.stack([c[0]+4.6*np.cos(g),c[1]+4.6*np.sin(g)],1),2,.85);stendi([can_])

u8=(can*255).clip(0,255).astype('uint8');cv2.imwrite('penna/disegno.png',u8)
# testa davanti a tutto e maschera figura, per comporre il foglio
mk=np.maximum((corpo|hd).astype(np.uint8)*255,0);cv2.imwrite('penna/figura.png',cv2.resize(cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((7,7))),(W*S,H*S)))
cv2.imwrite('../r/pe.jpg',cv2.resize(u8,(900,1600),interpolation=3));cx,cy=int(ct[0]*2),int(ct[1]*2);cv2.imwrite('../r/pf.jpg',u8[cy-1080:cy+520,cx-640:cx+640]);print(time.time()-t0)
