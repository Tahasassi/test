import cv2,numpy as np,sys
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
def rgn(s):return np.random.default_rng(s)
def noise(r,sc,n=1):
    o=0
    for i in range(n):o=o+cv2.resize(r.normal(0,1,(max(2,int(H/sc*2**i)),max(2,int(W/sc*2**i)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/2**i
    return o
def muro(i,cx=.5,cy=.5,z=1.):
    m=cv2.imread(f'strada/m/{i}.jpg');h,w=m.shape[:2];s=max(W/w,H/h)*z;m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA);h,w=m.shape[:2];x=int((w-W)*cx);y=int((h-H)*cy);return m[y:y+H,x:x+W].astype(np.float32)
def rilievo(m,s=30,k=1.):g=cv2.cvtColor(m.clip(0,255).astype(np.uint8),6).astype(np.float32)+12;return np.clip((g/cv2.GaussianBlur(g,(0,0),s))**k,.25,1.7)[...,None]
def volto(k,sc,ex,ey,rot=0,fine=2850,sf=260,seed=1):
    i=cv2.imread(f'strada/{k}.png',-1).astype(np.float32);a=i[...,3];a=cv2.erode(a,np.ones((9,9)));yy=np.arange(a.shape[0])/.8;r=rgn(seed);n=cv2.resize(r.normal(0,1,(4,6)).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=2)*.5+cv2.resize(r.normal(0,1,(60,300)).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=2)*.22
    a=a*np.clip((fine-yy[:,None]+n*150)/sf,0,1);i[...,:3]*=(a/255.)[...,None];M=cv2.getRotationMatrix2D((840,944),rot,sc/.8);M[0,2]+=ex-840;M[1,2]+=ey-944
    q=cv2.warpAffine(i[...,:3],M,(W,H),flags=cv2.INTER_AREA);b=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA)/255.;return q/np.maximum(b,1e-3)[...,None],np.clip(b,0,1)
def grigio(p,sc,lc):
    g=np.clip(cv2.cvtColor(p.clip(0,255).astype(np.uint8),6).astype(np.float32)/255,0,1)[...,None];return hx(sc)+(hx(lc)-hx(sc))*g
def dipingi(m,col,a,op=.94,tex=1.,buchi=None):
    # la vernice prende il rilievo del muro
    a=np.clip(a,0,1)*op
    if buchi is not None:a=a*buchi
    return m*(1-a[...,None])+np.clip(col*rilievo(m,30,tex),0,255)*a[...,None]
def testo(t,font,x,y,larg,rot=0,sp=0,alt=None):
    s=200;f=ImageFont.truetype(f'strada/f/{font}.ttf',s);w=f.getlength(t);s=int(s*larg/w);
    if alt:s=min(s,alt)
    f=ImageFont.truetype(f'strada/f/{font}.ttf',s);b=f.getbbox(t,stroke_width=sp);z=Image.new('L',(b[2]-b[0]+60,b[3]-b[1]+60),0);ImageDraw.Draw(z).text((30-b[0],30-b[1]),t,255,font=f,stroke_width=sp);z=z.rotate(rot,expand=True,resample=3);o=Image.new('L',(W,H),0);o.paste(z,(int(x-z.width/2),int(y-z.height/2)),z);return np.array(o,np.float32)/255
def spray(m,mask,c,r,al=.62,schizzi=1.,gocce=0,sfuma=1.8,tex=.8,buchi=None):
    c=hx(c);al_=cv2.GaussianBlur(mask,(0,0),16)*al*(.65+.5*r.random((H,W)));p=(r.random((H,W))<np.clip(cv2.GaussianBlur(mask,(0,0),30)*.028*schizzi,0,.05)).astype(np.float32);p=np.maximum(cv2.GaussianBlur(p,(0,0),.7)*2.6,cv2.GaussianBlur(cv2.dilate(p*(r.random((H,W))<.12),cv2.getStructuringElement(2,(5,5))),(0,0),.7));a=np.maximum(cv2.GaussianBlur(mask,(0,0),sfuma),al_*.6);a=np.maximum(a,p)
    if gocce:
        ys,xs=np.nonzero(cv2.erode(mask,np.ones((9,9)))-cv2.erode(cv2.warpAffine(mask,np.float32([[1,0,0],[0,1,-6]]),(W,H)),np.ones((9,9)))>.5)
        g=np.zeros((H,W),np.uint8)
        if len(ys):
            for i in r.integers(0,len(ys),gocce):
                L=int(r.gamma(2.,60))+30;w=int(r.integers(3,7));x,y=int(xs[i]),int(ys[i]);cv2.line(g,(x,y-6),(x+int(r.integers(-2,3)),y+L),255,w,cv2.LINE_AA);cv2.ellipse(g,(x,y+L),(w-1,w+4),0,0,360,255,-1,cv2.LINE_AA)
        a=np.maximum(a,cv2.GaussianBlur(g.astype(np.float32)/255,(0,0),.8))
    return dipingi(m,np.ones((H,W,3),np.float32)*c,a*(.93+.07*np.clip(noise(r,60),-1,1)),.96,tex,buchi)
def tratti(p,w,r,j=3):
    m=np.zeros((H,W),np.uint8);p=np.array(p,float);t=np.linspace(0,len(p)-1,80);q=np.stack([np.interp(t,range(len(p)),p[:,i]) for i in(0,1)],1);k=np.hanning(13);k/=k.sum();q=np.stack([np.convolve(np.pad(q[:,i],6,'edge'),k,'valid') for i in(0,1)],1);cv2.polylines(m,[np.int32(q*8)],False,255,w,cv2.LINE_AA,3);return m.astype(np.float32)/255
def luce(o,cx,cy,rx,ry,mi=.45,c='#fff2dc',g=1.):
    y,x=np.mgrid[:H,:W];d=np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2));return o*(mi+(1.12-mi)*d)[...,None]*(1+(hx(c)/255-1)*.8)
def fine(o,r,n):
    o=o+(r.normal(0,1,(H,W)).astype(np.float32)*4)[...,None];cv2.imwrite(f'out/strada_{n}.jpg',o.clip(0,255).astype(np.uint8),[1,94]);cv2.imwrite(f'strada/s_{n}.png',cv2.resize(o.clip(0,255).astype(np.uint8),(540,960),interpolation=3))
def lettera(o,n):return o
def A(): # murale su mattoni
    r=rgn(1);m=muro(15084333,.5,.4,1.08);g=cv2.cvtColor(m.astype(np.uint8),6).astype(np.float32);bu=np.clip((cv2.GaussianBlur(g,(0,0),1.2)-22)/45,.25,1)
    y,x=np.mgrid[:H,:W];n=noise(r,240,3);al=np.clip(1.25-np.hypot((x-540)/500,(y-1130)/660)+n*.13,0,1);al=np.clip(al*1.8,0,1);m=dipingi(m,np.ones((H,W,3),np.float32)*(hx('#0f9c9a')*(1-np.clip((y-700)/900,0,1))[...,None]+hx('#f2a71b')*np.clip((y-700)/900,0,1)[...,None]),al,.86,.9,bu)
    p,a=volto('w2',.50,540,1120,0,2520,240);ed=np.clip(cv2.GaussianBlur(cv2.dilate(a,np.ones((25,25))),(0,0),5),0,1);m=dipingi(m,np.ones((H,W,3),np.float32)*hx('#f4efe4'),ed*.9*(a.max(1)[:,None]>.02),.9,.9,bu);m=dipingi(m,grigio(p,'#0d1114','#f6f1e6'),a,.97,.8,np.clip(bu+.35,0,1))
    t=testo('Wallit','sedgwick-ave-display',540,300,860,5,16);m=spray(m,t,'#0b0d10',r,.5,1,16);m=spray(m,testo('Wallit','sedgwick-ave-display',532,290,860*.965,5,2),'#ffe14a',r,.1,.4,0,1.2)
    m=spray(m,testo('Lgass','sedgwick-ave-display',850,1770,300,4,3),'#0b0d10',r,.3,.5,3,1.2);fine(luce(m,540,950,900,1300,.55),r,1)
def B(): # saracinesca, a colori
    r=rgn(2);m=muro(3031749,.42,.5,1.0)*.82;y,x=np.mgrid[:H,:W]
    p,a=volto('n2',.60,540,900,0,2350,300,4);ed=cv2.GaussianBlur(cv2.dilate(a,np.ones((31,31))),(0,0),12);m=dipingi(m,np.ones((H,W,3),np.float32)*hx('#101418'),ed*.95,.96,.8);l=grigio(p,'#07090c','#fff6e8')*.35+p*.65;m=dipingi(m,l*1.12,a,.97,.62)
    m=spray(m,testo('te5ouni','rubik-wet-paint',540,1480,920,-3,14),'#0a0a0c',r,.6,1,0);m=spray(m,testo('te5ouni','rubik-wet-paint',534,1470,900,-3),'#ffffff',r,.15,.6,8,1.2,.4)
    m=spray(m,testo('3ini','rubik-wet-paint',540,1715,560,-3,14),'#0a0a0c',r,.6,1,0);m=spray(m,testo('3ini','rubik-wet-paint',534,1705,545,-3),'#35e0d0',r,.2,.6,10,1.2,.4);fine(luce(m,540,900,800,1150,.36),r,2)
def carta(r,poly,bordo=26):
    m=np.zeros((H,W),np.uint8);p=[];P=np.array(poly,float)
    for u,v in zip(P,np.roll(P,-1,0)):
        L=int(np.hypot(*(v-u))/7);d=(v-u)/np.hypot(*(v-u));n=np.array([-d[1],d[0]]);w=np.cumsum(r.normal(0,1.9,L));w-=np.linspace(0,w[-1],L)
        for t,z in zip(np.linspace(0,1,L,endpoint=False),w):p.append(u+(v-u)*t+n*(z+r.normal(0,1.3)))
    cv2.fillPoly(m,[np.int32(np.array(p)*8)],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
def C(): # manifesto strappato a matita
    r=rgn(5);m=muro(3122779,.6,.5,1.05)*1.5;y,x=np.mgrid[:H,:W].astype(np.float32)
    def foglio(m,ma,img,seed):
        q=rgn(seed);sh=np.ones((H,W),np.float32)
        for _ in range(9):
            an=q.uniform(0,np.pi);dd=(x-q.uniform(150,950))*np.cos(an)+(y-q.uniform(560,1700))*np.sin(an)+noise(q,260)*9;sh+=np.tanh(dd/5)*np.exp(-np.abs(dd)/45)*q.uniform(.03,.075)
        sh+=noise(q,420,2)*.018;om=cv2.GaussianBlur(cv2.warpAffine(ma,np.float32([[1,0,10],[0,1,14]]),(W,H)),(0,0),12);m=m*(1-.75*om*(1-ma))[...,None];inn=cv2.erode(ma,cv2.getStructuringElement(2,(15,15)));inn=cv2.GaussianBlur(inn*(1),(0,0),1.)
        nn=np.clip(inn+noise(q,40,2)*.0,0,1);c=hx('#f3efe6')*(1-nn[...,None])+img*nn[...,None];return m*(1-ma[...,None])+c*sh[...,None]*ma[...,None]
    fo=carta(r,[(95,560),(985,520),(1010,1690),(80,1740)])
    p,a=volto('h1',.56,560,1010,-1.5,2330,200,3);g=cv2.cvtColor(p.clip(0,255).astype(np.uint8),6).astype(np.float32)/255;g=np.clip(g*1.05,0,1)
    # grana di matita: due direzioni di tratteggio, piu scuro dove serve
    pn=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.8);k=np.zeros((25,25),np.float32);cv2.line(k,(3,21),(21,3),1,1);k/=k.sum();h1=cv2.filter2D(r.normal(0,1,(H,W)).astype(np.float32),-1,k)*4.2;d=1-g;d=np.clip(d*1.12+h1*.10*np.sin(np.pi*np.clip(d,0,1))+pn*.12*(d>.04),0,1)*a
    base=np.ones((H,W,3),np.float32)*hx('#e9e2d2');img=base*(1-d[...,None])+hx('#17171b')*d[...,None];m=foglio(m,fo,img,7)
    st=carta(r,[(700,1500),(1030,1440),(1040,1720),(640,1760)]);m=m*(1-st[...,None])+(muro(14070660,.3,.3)*.62)*st[...,None]*1.
    nb=np.clip((1.05-np.hypot((x-540)/640,(y-290)/255)+noise(r,120,3)*.10)*5,0,1);m=dipingi(m,np.ones((H,W,3),np.float32)*hx('#0c0c0e'),nb,.97,.25)
    m=spray(m,testo('zouz jnoun','sedgwick-ave-display',540,300,960,3,5),'#c8ff2e',r,.4,1,12,1.3,.25)
    # corna e scarabocchi spray sul ritratto
    for q in([(430,640),(372,560),(300,545),(262,600)],[(745,628),(800,545),(872,528),(915,585)]):m=spray(m,tratti(q,17,r),'#c8ff2e',r,.4,.8,2,1.6)
    m=spray(m,tratti([(150,1590),(400,1560),(660,1600),(930,1555)],13,r),'#c8ff2e',r,.4,.6,3,1.5);fine(luce(m,560,900,900,1250,.5),r,3)
def Dd(): # meta lui, meta parole
    r=rgn(9);m=muro(2969398,.6,.5,1.05)*1.05;y,x=np.mgrid[:H,:W].astype(np.float32)
    p,a=volto('h1',.98,60,900,0,2300,240,3);m=dipingi(m,np.ones((H,W,3),np.float32)*hx('#16150f'),np.clip((x-480+noise(r,160,3)*30)/60,0,1),.72,.8);tag=np.clip((560+noise(r,120,3)*22-x)/6,0,1);z=np.clip((575+noise(r,120,3)*22-x)/6,0,1)*np.clip((y-60)/40,0,1)
    m=dipingi(m,np.ones((H,W,3),np.float32)*hx('#e8421e'),z*np.clip((1840+noise(r,90,3)*30-y)/30,0,1),.93,.8);m=dipingi(m,grigio(p,'#0b0a0c','#ffe9d2'),a*tag,.97,.7)
    for i,(t,c) in enumerate([('enna9em','#f4efe4'),('psycho','#f4efe4'),('logue','#f4efe4'),('3la','#ff5a2c'),('bouh','#ff5a2c')]):m=spray(m,testo(t,'sedgwick-ave-display',818,330+i*300,470,-4,5,300),c,r,.3,.7,6,1.2,.35)
    fine(luce(m,540,900,1000,1300,.55),r,4)
def go(f):cv2.setNumThreads(1);f()
if __name__=='__main__':
    fs={'1':A,'2':B,'3':C,'4':Dd};ks=sys.argv[1:] or list(fs)
    with Pool(4) as p:p.map(go,[fs[k] for k in ks])
    cv2.imwrite('../r/st.jpg',np.hstack([cv2.imread(f'strada/s_{i}.png') for i in(1,2,3,4)]))
