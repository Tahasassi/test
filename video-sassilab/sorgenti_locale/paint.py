import cv2,numpy as np,OpenEXR,sys,os
cv2.setNumThreads(1)
def load(p):
    ch=OpenEXR.File(p,separate_channels=True).channels();k=list(ch);g=lambda s:next(np.asarray(ch[c].pixels,np.float32) for c in k if c.endswith(s))
    rgb=np.dstack([g('Combined.R'),g('Combined.G'),g('Combined.B')]);tx=next((np.asarray(ch[c].pixels,np.float32) for c in k if 'txt' in c),np.zeros(rgb.shape[:2],np.float32));return rgb,np.clip(tx,0,1)
srgb=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.maximum(x,1e-8)**(1/2.4)-.055)
def tone(x,ex=1.0):
    x=np.maximum(x*ex,0);l=x.max(2,keepdims=True);k=np.where(l>.6,.6+.4*(1-np.exp(-(l-.6)/.55)),l)/np.maximum(l,1e-6);return np.clip(srgb(x*k),0,1).astype(np.float32)
def flow(img,s):
    g=cv2.cvtColor(img,cv2.COLOR_RGB2GRAY);a=cv2.Sobel(g,5,1,0);b=cv2.Sobel(g,5,0,1);B=lambda q:cv2.GaussianBlur(q,(0,0),s);E,G,FF=B(a*a),B(b*b),B(a*b);th=.5*np.arctan2(2*FF,E-G)+np.pi/2;return np.cos(th),np.sin(th),np.sqrt((E-G)**2+4*FF**2)/(E+G+1e-5)
KN={}
def kuwa(img,r):
    # eight soft sectors; the calmest one wins
    if r not in KN:
        y,x=np.mgrid[-r:r+1,-r:r+1].astype(np.float32);d=np.hypot(x,y);an=np.arctan2(y,x);K=[]
        for i in range(8):
            q=np.abs((an-i*np.pi/4+np.pi)%(2*np.pi)-np.pi);k=np.clip(1-q/(np.pi/4.2),0,1)*(d<=r+.3)*np.exp(-(d/r)**2*1.1);k[r,r]=.35;K.append((k/k.sum()).astype(np.float32))
        KN[r]=K
    num=0;den=0;sq=img*img
    for k in KN[r]:
        m=cv2.filter2D(img,-1,k,borderType=cv2.BORDER_REFLECT);v=np.maximum(cv2.filter2D(sq,-1,k,borderType=cv2.BORDER_REFLECT)-m*m,0).sum(2);w=(1/(1+(v*900)**2))[...,None]+1e-6;num=num+m*w;den=den+w
    return num/den
def lic(n,vx,vy,L):
    h,w=n.shape;gy,gx=np.mgrid[0:h,0:w].astype(np.float32);o=n.copy()
    for s in(-1,1):
        x,y=gx.copy(),gy.copy()
        for i in range(L):
            u=cv2.remap(vx,x,y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT);v=cv2.remap(vy,x,y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT);x+=s*1.6*u;y+=s*1.6*v;o+=cv2.remap(n,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return o/(2*L+1)
_c=np.random.default_rng(1).normal(size=(1920,1080)).astype(np.float32);yy,xx=np.mgrid[0:1920,0:1080];CANV=(np.sin(xx*2*np.pi/5)+np.sin(yy*2*np.pi/5))*.5+cv2.GaussianBlur(_c,(0,0),1)*.8
def drag(m,vx,vy,L):
    # pull the colour along the edges, as a brush would: smooths the pixel steps
    h,w=m.shape[:2];gy,gx=np.mgrid[0:h,0:w].astype(np.float32);o=m.copy()
    for s in(-1,1):
        x,y=gx.copy(),gy.copy();px,py_=vx*s,vy*s
        for i in range(L):
            u=cv2.remap(vx,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);v=cv2.remap(vy,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);g=np.where(u*px+v*py_<0,-1,1).astype(np.float32);u*=g;v*=g;px,py_=u,v;x+=1.6*u;y+=1.6*v;o+=cv2.remap(m,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return o/(2*L+1)
def words(p):
    # coverage and colour of the lettering from the full-size pass
    a,_=load(p);R,G=a[...,0],a[...,1];red=(G<R*.6)
    cov=np.where(red,R/max(1e-3,REDC[0]),R/1.1504);return np.clip(cov,0,1).astype(np.float32),np.where(red[...,None],np.array(REDC,np.float32),np.array([1.1504,1.0928,.9888],np.float32))
REDC=(1.0137,.039,.0325)
def paint(rgb,tx,boil,ex=1.0,strength=1.0,hr=None,show=1.0):
    if hr is not None:
        # take the words out of the render, paint the wall behind them, then lay the sharp ones on top
        cv,col=hr;hh,ww=rgb.shape[:2];tx=cv2.resize(cv,(ww,hh),interpolation=cv2.INTER_AREA);fd=float(cv.max());C=cv2.resize(col*(cv[...,None]>.01),(ww,hh),interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize((cv>.01).astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA),1e-3)[...,None]
        un=np.maximum(rgb-tx[...,None]*C,0)/np.maximum(1-tx,.25)[...,None];im=tone(un,ex);M=(cv2.dilate(tx/max(fd,1e-3),np.ones((5,5)))>.03).astype(np.uint8);ip=cv2.inpaint((im*255).astype(np.uint8),M,4,cv2.INPAINT_TELEA).astype(np.float32)/255;a=np.clip((fd-.2)/.5,0,1)*cv2.GaussianBlur(M.astype(np.float32),(0,0),1)[...,None];im=im*(1-a)+ip*a
    else:im=tone(rgb,ex)
    im=im.astype(np.float32);h,w=im.shape[:2];r=max(3,round(w/540*5*strength));m=kuwa(im,r);m=kuwa(m,max(2,r//2))
    m=cv2.GaussianBlur(cv2.resize(m,(1080,1920),interpolation=cv2.INTER_CUBIC),(0,0),1.5);vx,vy,an=flow(m,7);vx,vy=vx.astype(np.float32),vy.astype(np.float32)
    m=drag(m,vx,vy,5);m=np.clip(m+.9*(m-cv2.GaussianBlur(m,(0,0),2.4)),0,1)
    # calm areas get a slow hand-made direction instead of noise
    cal=np.clip(an*1.6-.25,0,1);a0=.55+.5*np.sin(xx/310+boil*.0)+.45*np.cos(yy/260);vx=(vx*np.sign(vx+1e-6)*cal+np.cos(a0)*(1-cal)).astype(np.float32);vy=(vy*np.sign(vy*1.0+1e-6)*cal*np.where(True,1,1)+np.sin(a0)*(1-cal)).astype(np.float32);nn=np.hypot(vx,vy)+1e-6;vx/=nn;vy/=nn
    R=np.random.default_rng(100+boil);n=cv2.resize(R.normal(size=(960,540)).astype(np.float32),(1080,1920),interpolation=cv2.INTER_LINEAR);s=lic(n,vx,vy,13);s/=s.std()+1e-6
    n2=cv2.resize(R.normal(size=(240,135)).astype(np.float32),(1080,1920),interpolation=cv2.INTER_CUBIC);s2=lic(n2,vx,vy,14);s2/=s2.std()+1e-6
    H=s*.7+s2*.5+CANV*.22;rel=cv2.GaussianBlur(H,(0,0),.8);lit=(np.roll(rel,1,0)-np.roll(rel,-1,0)+np.roll(rel,1,1)-np.roll(rel,-1,1))
    lum=m.mean(2,keepdims=True);o=m*(1+.045*s2[...,None])+(.030*lit[...,None])*(.35+lum)+.012*s[...,None]*(.4+lum)
    # colour variation between strokes
    o[...,0]+=.012*s2*lum[...,0];o[...,2]-=.012*s2*lum[...,0]
    # the words stay sharp, with a hint of the same paint
    if hr is not None:
        cv,col=hr;cv=cv*show;o=o*(1-.42*np.clip(cv2.GaussianBlur(cv,(0,0),9)*1.3,0,1)[...,None]);T=cv[...,None];A=tone(col);o=o*(1-T)+(A*(1+.03*s2[...,None])+.014*lit[...,None])*T
    elif tx.max()>.02:
        fade=float(tx.max());S=cv2.GaussianBlur(cv2.resize(tx/fade,(1080,1920),interpolation=cv2.INTER_CUBIC),(0,0),2.0);S=np.clip((S-.5)*3.2+.5,0,1);T=(S*fade)[...,None]
        w=np.clip(tx/fade,0,1)**3;A=cv2.GaussianBlur(im*w[...,None],(0,0),1.5)/(cv2.GaussianBlur(w,(0,0),1.5)[...,None]+1e-3);A=cv2.resize(np.clip(A,0,1),(1080,1920),interpolation=cv2.INTER_LINEAR);o=o*(1-T)+(A*(1+.018*s2[...,None])+.012*lit[...,None])*T
    return np.clip(o,0,1)
if __name__=='__main__':
    ims=[]
    for p in sys.argv[2:]:
        rgb,tx=load(p);ims.append((paint(rgb,tx,1)*255).astype(np.uint8))
    n=len(ims);c=min(5,n);w,h=(1980//c//2*2,0);h=w*16//9;o=np.zeros((h*-(-n//c),w*c,3),np.uint8)
    for i,m in enumerate(ims):o[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[1],o[...,::-1])
