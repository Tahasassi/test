import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rg=np.random.default_rng(8);W,H=2160,3840
hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
# foglio a quadretti
P=np.ones((H,W,3),np.float32)*hx('#f7f3e8');n=cv2.resize(rg.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H));n2=cv2.resize(rg.normal(0,1,(24,14)).astype(np.float32),(W,H),interpolation=2);P+=(n*2.2+n2*2.6)[...,None]
g=np.zeros((H,W),np.float32)
for x in range(20,W,82):cv2.line(g,(x,0),(x+3,H),1,2,cv2.LINE_AA)
for y in range(30,H,82):cv2.line(g,(0,y),(W,y+2),1,2,cv2.LINE_AA)
P=P*(1-.34*g[...,None])+hx('#8fb0cf')*.34*g[...,None];r=np.zeros((H,W),np.float32);cv2.line(r,(226,0),(230,H),1,4,cv2.LINE_AA);P=P*(1-.45*r[...,None])+hx('#d8483a')*.45*r[...,None]
k=.88;ox,oy=W-round(W*k),378
def metti(f,bg):
    a=cv2.resize(cv2.imread(f,0),None,fx=k,fy=k,interpolation=3).astype(np.float32)/255;o=np.full((H,W),bg,np.float32);h=min(H-oy,a.shape[0]);o[oy:oy+h,ox:ox+a.shape[1]]=a[:h];return o
ink=1-metti('penna/disegno.png',1.);fig=metti('penna/figura.png',0.)
# sole scarabocchiato in biro rossa, dietro di lui
so=np.zeros((H,W),np.float32);cx,cy,R=1130,1420,800
def pen(m,p,w,al):
    t=np.zeros((H,W),np.uint8);cv2.polylines(t,[np.int32(np.array(p)*16)],False,255,w,cv2.LINE_AA,4);m[:]=1-(1-m)*(1-al*t/255.)
for j in range(5):
    t=np.linspace(0,6.6,260)+rg.random()*6;q=R+rg.normal(0,9)+7*np.sin(t*2+rg.random()*6)+5*np.sin(t*5);pen(so,np.stack([cx+rg.normal(0,6)+q*np.cos(t),cy+q*np.sin(t)],1),5,.6)
for ps in range(2):
    p=[];s=1;an=-.62+ps*.16
    for d in np.arange(-R+12,R-8,17+ps*9):
        L=np.sqrt(max(0,R*R-d*d))-12+rg.normal(0,9);e=[(-L,d+rg.normal(0,3)),(L,d+rg.normal(0,3)+9)];e=e if s>0 else e[::-1];s=-s
        for u in np.linspace(0,1,24):
            x=e[0][0]+(e[1][0]-e[0][0])*u;y=e[0][1]+(e[1][1]-e[0][1])*u+5*np.sin(u*3.1);p.append((cx+x*np.cos(an)-y*np.sin(an),cy+x*np.sin(an)+y*np.cos(an)))
    pen(so,p,4,.55)
so*=1-cv2.GaussianBlur(fig,(0,0),1.5)
# parole scritte a mano
im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);F=lambda s,n='rock-salt':ImageFont.truetype(f'penna/{n}.ttf',s)
def scrivi(t,x,y,s,rot=0,n='rock-salt'):
    f=F(s,n);b=f.getbbox(t);z=Image.new('L',(b[2]+80,b[3]+80),0);ImageDraw.Draw(z).text((40,20),t,255,font=f);z=z.rotate(rot,expand=True,resample=3);im.paste(Image.new('L',z.size,255),(int(x),int(y)),z)
scrivi('Wallit',290,90,250,3);scrivi('Lgass, CHERRIR',290,3560,86,2);tx=np.array(im,np.float32)/255
tx*=.86+.14*cv2.resize(rg.random((H//6,W//6)).astype(np.float32),(W,H))
sl=np.zeros((H,W),np.float32)
for j in range(3):x=np.linspace(330,1290,60);pen(sl,np.stack([x,575-(x-330)*.052+rg.normal(0,5)+6*np.sin(x/140+j)],1),6,.7)
mu=lambda P,m,c:P*(1-m[...,None]*(1-hx(c)/255))
P=mu(P,so*.9,'#d3271b');P=mu(P,sl,'#d3271b');P=mu(P,np.clip(ink,0,1),'#141c4e');P=mu(P,tx*.95,'#141c4e')
o=P.clip(0,255).astype('uint8');cv2.imwrite('out/penna_in_piedi.jpg',cv2.resize(o,(1620,2880),interpolation=3),[1,93]);cv2.imwrite('../r/po.jpg',cv2.resize(o,(900,1600),interpolation=3));cv2.imwrite('../r/pv.jpg',cv2.resize(o[700:2300,500:1900],None,fx=.72,fy=.72,interpolation=3))
