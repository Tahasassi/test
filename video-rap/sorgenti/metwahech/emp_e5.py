import cv2,numpy as np,subprocess
from multiprocessing import Pool
B='/tmp/claude-0/s/216845335802/scratchpad/';E=B+'emp/';P=E+'px/'
rg=np.random.default_rng(4)
def cover(p,W,H,cx=.5,cy=.5,z=1):
    m=cv2.imread(P+p+'.jpg');h,w=m.shape[:2];s=max(W/w,H/h)*z;m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else 3);h,w=m.shape[:2];x=int((w-W)*cx);y=int((h-H)*cy);return m[y:y+H,x:x+W].astype(np.float32)
def ill(I):
    C=I.clip(0,255).astype('uint8')
    for _ in range(5):C=cv2.bilateralFilter(C,9,34,7)
    L=cv2.cvtColor(C,cv2.COLOR_BGR2LAB).astype(np.float32);L[...,0]=np.round(L[...,0]/20)*20;L=cv2.GaussianBlur(L,(0,0),.8);o=cv2.cvtColor(L.clip(0,255).astype('uint8'),cv2.COLOR_LAB2BGR).astype(np.float32)
    g=I.mean(2)/255;d=cv2.GaussianBlur(g,(0,0),1.3)-.985*cv2.GaussianBlur(g,(0,0),2.8);return o*(.25+.75*np.clip(1+np.tanh((d+.012)*60),0,1))[...,None]
def put(c,k,h,x,y,tint=(1,1,1),rim=None):
    i=cv2.imread(E+f'ill_{k}.png',-1).astype(np.float32);s=h/i.shape[0];i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);a=i[...,3]/255;f=i[...,:3]*np.float32(tint)
    if rim is not None:
        e=np.clip(a-np.roll(cv2.GaussianBlur(a,(0,0),h*.008),-int(h*.012),1),0,1)*a;f=f+e[...,None]*np.float32(rim)
    H,W=c.shape[:2];hh,ww=a.shape;X0,Y0=max(x,0),max(y,0);X1,Y1=min(x+ww,W),min(y+hh,H);q=(slice(Y0-y,Y1-y),slice(X0-x,X1-x));al=a[q][...,None];c[Y0:Y1,X0:X1]=c[Y0:Y1,X0:X1]*(1-al)+f[q]*al
def fine(c,v=.55,g=5):
    H,W=c.shape[:2];Y,X=np.mgrid[:H,:W];r=((X/W-.5)**2+(Y/H-.5)**2)*2;c=c*(1-v*r)[...,None];c=c+.22*cv2.GaussianBlur(np.clip(c-140,0,255),(0,0),W*.02)
    return c+cv2.GaussianBlur(rg.normal(0,g*1.6,(H,W)).astype(np.float32),(0,0),.8)[...,None]
def stanza(col,W=1080,H=608,tenda=True):
    Y,X=np.mgrid[:H,:W].astype(np.float32);x=X/W
    f=.5+.5*np.sin(x*75+1.6*np.sin(x*9)+.5*np.sin(Y/H*3+x*20)) if tenda else .72+.1*cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),22)*22
    l=np.exp(-((x-.62)/.42)**2)*(1.05-.55*Y/H)*(.35+.65*f);c=l[...,None]*np.float32(col)
    if not tenda:
        cy=[(int(.18*W),0),(int(.86*W),0),(int(.70*W),int(.15*H)),(int(.30*W),int(.15*H))];m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.int32(cy)],1);m=cv2.GaussianBlur(m,(0,0),2);c=c*(1-m[...,None])+m[...,None]*np.float32([205,240,235]);c+=cv2.GaussianBlur(m,(0,0),70)[...,None]*np.float32(col)*.7
        cv2.line(c,(int(.30*W),int(.15*H)),(int(.27*W),H),tuple(float(v*.18) for v in col),3,cv2.LINE_AA)
    return c
def banda(c):
    o=np.zeros((1920,1080,3),np.float32);o[656:656+608]=c;return o
def e1():
    c=stanza((38,22,200));put(c,'den',600,215,8,(.72,.7,1.05),(40,30,150));return banda(fine(c)),[('sub','Bab El Fella',1216,40)]
def e2():
    c=stanza((92,150,18),tenda=False);put(c,'fr',760,150,-14,(.88,.95,.80),(80,110,20));return banda(fine(c)),[('sub','Bab El Fella',1216,40)]
def e3():
    c=ill(cover('9726771',1080,1920,.5,.6,1.05));c=c*np.float32([.95,.9,.95])*1.15;return c,[('cal','باب الفلة',330,330)],lambda o:(put(o,'den',1180,-60,740,(.62,.78,1.05),(20,90,200)),fine(o))[1]
def e5():
    c=np.load(E+'via.npy');return c,[('cal','باب الفلة',300,290)],lambda o:(put(o,'den',960,50,962,(.62,.80,1.05),(20,90,200)),fine(o,.75,7))[1]
def testo(n,t):
    k,s,y,z=t[0];f={'sub':'anton/package/files/anton-latin-400-normal.woff2','cal':'aref-ruqaa/package/files/aref-ruqaa-arabic-700-normal.woff2'}[k]
    open(E+f'{n}.html','w').write(f'<meta charset=utf-8><style>@font-face{{font-family:F;src:url(font/{f})}}body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden}}div{{position:absolute;width:1080px;text-align:center;top:{y}px;transform:translateY(-50%);font:{z}px F;color:#fff;white-space:nowrap}}</style><div dir={"rtl" if k=="cal" else "ltr"}>{s}</div>')
if __name__=='__main__':
    R={n:f() for n,f in(('e5',e5),)}
    for n,r in R.items():testo(n,r[1])
    open(E+'../emp_t.js','w').write("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(['e5'].map(async n=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://"+E+"'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'"+E+"t_'+n+'.png',omitBackground:true})}));await b.close()})()")
    subprocess.run(['node',B+'emp_t.js'],check=True);S=[]
    for i,(n,r) in enumerate(R.items(),5):
        t=cv2.imread(E+f't_{n}.png',-1).astype(np.float32);a=t[...,3:]/255;o=r[0]
        if n=='e5':o=o+cv2.GaussianBlur(a[...,0],(0,0),30)[...,None]*np.float32([20,80,150])*.6;o=o*(1-a)+a*np.float32([205,235,250]);o=r[2](o)
        else:o=o*(1-cv2.GaussianBlur(a[...,0],(0,0),5)[...,None]*.5);o=o*(1-a)+a*245
        o=o.clip(0,255).astype('uint8');cv2.imwrite(E+f'stile_{i}.jpg',o,[1,94]);S.append(cv2.resize(o,(900,1600),interpolation=cv2.INTER_AREA))
    cv2.imwrite(B+'r/es5.jpg',np.hstack(S))
