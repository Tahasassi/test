# METWAHECH: clip senza parole. scene agganciate agli attacchi della voce
import sys,os,glob,json,subprocess,numpy as np,cv2
sys.path.insert(0,'/tmp/claude-0/s/216845335802/scratchpad');import emp_st as st
from multiprocessing import Pool
B='/tmp/claude-0/s/216845335802/scratchpad/';E=B+'emp/';SV=E+'sv/';FR=E+'fr/';W,H,FPS=1080,1920,30;A0=17.45;N=555
CUT=[0,2.95,5.90,8.80,11.75,14.70,18.5]
Y,X=np.mgrid[:H,:W].astype(np.float32);VX,VY,F=st.VX,st.VY,st.F
f3=lambda *a:np.float32(a)
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def bl(m,s):
    k=4 if s>=16 else 2 if s>=6 else 1
    if k==1:return cv2.GaussianBlur(m,(0,0),s)
    q=cv2.GaussianBlur(cv2.resize(m,(m.shape[1]//k,m.shape[0]//k),interpolation=cv2.INTER_AREA),(0,0),s/k);return cv2.resize(q,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_LINEAR)
def fbm(n,seed,oc=5): # rumore ripetibile
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32)
    for i in range(oc):
        k=4*2**i;g=r.random((k,k)).astype(np.float32);g=np.pad(g,2,mode='wrap');q=cv2.resize(g,None,fx=n/k,fy=n/k,interpolation=cv2.INTER_CUBIC);p=int(2*n/k);o+=q[p:p+n,p:p+n]*.55**i
    return (o-o.min())/(o.max()-o.min())
N1,N2=fbm(1024,1),fbm(1024,2,6);GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,11,(H,W)).astype(np.float32),(0,0),.8) for i in range(3)]
def smp(T,sx,sy,dx,dy):return cv2.remap(T,(X*sx+dx)%1024,(Y*sy+dy)%1024,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def sabbia(t,q): # densita 0..1 della tempesta
    a=smp(N1,.55,.95,-t*330,t*40);b=smp(N2,1.1,1.9,-t*720+a.mean()*50,-t*60);m=np.clip((a*.62+b*.5)-(.80-.72*q),0,1)*1.7;return np.clip(m,0,1)
def grani(c,t,q,seed=5):
    r=np.random.default_rng(seed);n=int(420*q);px=r.random(n)*1500;py=r.random(n)*H;v=700+900*r.random(n);z=r.random(n)
    m=np.zeros((H,W),np.float32)
    for i in range(n):
        x=(px[i]-v[i]*t)%1500-200;y=(py[i]+60*np.sin(t*3+i)+t*70)%H;L=4+15*z[i];cv2.line(m,(int(x),int(y)),(int(x+L),int(y-L*.12)),float(.2+.5*z[i]),1 if z[i]<.7 else 2,cv2.LINE_AA)
    return c+m[...,None]*f3(60,120,190)*.8
PL=cv2.imread(B+'rap/strada/m/2969398.jpg',0).astype(np.float32);PL=cv2.resize(PL,(1024,1024));PL=PL/bl(PL,40);PL=np.vstack([np.hstack([PL,PL[:,::-1]]),np.hstack([PL,PL[:,::-1]])[::-1]]);PL=cv2.resize(PL,(1024,1024),interpolation=cv2.INTER_AREA)
# camera per le scene di strada: (cz,cx,vento,accese[6],ambiente)
def cam(t):
    if t<CUT[1]:
        u=t;return .1+u*.62,.10*np.sin(u*2.1)*.4,1.,np.array([1+.05*np.sin(t*23+i*2)*(np.sin(t*7+i)>.5) for i in range(6)]),1.
    if CUT[2]<=t<CUT[3]:
        u=t-CUT[2];off=[.35,.75,1.1,1.45,1.85,2.2];l=[]
        for i,a in enumerate(off):l.append(1. if u<a else (.75 if int((u-a)*30)%4==1 else 0.) if u<a+.22 else 0.)
        return 1.6-u*.22,.12,1.2,np.array(l),1-.8*ss(.3,2.4,u)
    if CUT[3]<=t<CUT[4]:u=t-CUT[3];return .4+u*.30,-.05,2.6,np.zeros(6),.2
    if t>=CUT[5]:
        u=t-CUT[5];on=[.95,.8,.6,.42,.2,.05];return .2+u*.10,0,.9,np.array([min(1.12,ss(a,a+.06,u)*(1.12 if u<a+.25 else 1.)) for a in on]),.2+.8*ss(.05,1.0,u)
    return None
def via(n,t):
    cz,cx,v,on,amb=cam(t);BU=json.load(open(SV+f'{n:04d}.json'));m=cv2.imread(SV+f'{n:04d}.png',-1).astype(np.float32);al=m[...,3:]/255
    gr=np.clip((Y-300)/900,0,1);L=f3(.31,.215,.15)*(1-.25*gr)[...,None]*(.72+.28*amb);g=np.zeros((H,W),np.float32);hot=np.zeros((H,W),np.float32)
    for (a,b,z),k in zip(BU,on):
        if k<=0:continue
        R0=F*2.5/z;g=1-(1-g)*(1-.72*k*np.exp(-(np.hypot(X-a,(Y-b)*.85)/R0)**1.25));cv2.circle(hot,(int(a*8),int(b*8)),int(max(3,78/z)*8),float(k),-1,cv2.LINE_AA,3)
    g=1-(1-g)*(1-.35*amb*np.exp(-(np.hypot(X-VX,(Y-VY)*1.1)/170)**1.6));g=g**1.25;L=L+g[...,None]*f3(.27,.66,1.1)
    sky=f3(58,34,22)*(1-.55*(Y/1000).clip(0,1))[...,None]*.75+np.exp(-((Y-960)/260)**2)[...,None]*f3(30,55,110)*(.4+.6*amb)
    # intonaco e pavimento ancorati alla prospettiva
    dx=np.abs(X-VX)+1;zw=F*3.5/dx;zf=np.where(Y>VY,F*1.65/np.maximum(Y-VY,1),1e6);z=np.minimum(zw,zf);yy=1.65-(Y-VY)*z/F;xx=(X-VX)*z/F;u=np.where(zw<zf,yy,xx)*150;w=(z+cz)*150
    tx=cv2.remap(PL,(w%1024).astype(np.float32),((u+400)%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);k=np.clip(1.4-z/16,.15,1)
    c=m[...,:3]*L*al*(1+(tx-1)*1.9*k*al[...,0]).clip(.4,1.35)[...,None]+sky*(1-al);c*=(1-.5*np.exp(-((Y-VY-dx*.47)/(14+dx*.10))**2)*(dx>60)*al[...,0])[...,None]
    return c+bl(hot,28)[...,None]*f3(90,190,300)*1.1+bl(hot,90)[...,None]*f3(30,90,190)+hot[...,None]*f3(190,240,255)
def carica(k):
    i=cv2.imread(E+f'ill_{k}.png',-1).astype(np.float32);return i[...,:3]*(i[...,3:]/255),i[...,3]/255
IL={k:carica(k) for k in('den','fr')}
def put(c,k,h,x,y,tint,rim=None,op=1,rot=0):
    f,a=IL[k];s=h/a.shape[0];M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]),rot,s);M[0,2]+=x-a.shape[1]/2;M[1,2]+=y+h-a.shape[0]
    fl=cv2.INTER_AREA;q=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR);b=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR);q=q*f3(*tint)
    if rim is not None:e=np.clip(b-np.roll(bl(b,h*.008),-int(h*.012),1),0,1)*b;q=q+e[...,None]*f3(*rim)
    return c*(1-b*op)[...,None]+q*op
def fine(c,n,v=.75):
    r=((X/W-.5)**2+(Y/H-.5)**2)*2;c=c*(1-v*r)[...,None];return c+.22*bl(np.clip(c-140,0,255),22)+np.roll(GR[n%3],(n*37%200,n*61%300),(0,1))[...,None]
# --- la madre con la 9offa, di spalle
def poly(c,p,col,al=1.,sh=0):
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.int32(np.array(p)*8)],1.,cv2.LINE_AA,3)
    if sh:m=bl(m,sh)
    m=(m*al)[...,None];c[:]=c*(1-m)+f3(*col)*m
def curva(p,n=14):
    p=np.array(p,float);q=[];K=len(p)
    for i in range(K):
        a,b,d,e=p[i-1],p[i],p[(i+1)%K],p[(i+2)%K]
        for t in np.linspace(0,1,n,endpoint=False):q.append(.5*((2*b)+(d-a)*t+(2*a-5*b+4*d-e)*t*t+(3*b-a-3*d+e)*t**3))
    return np.array(q)
def madre(c,x,y,s,t):
    poly(c,[(x-150*s,y+845*s),(x+160*s,y+845*s),(x+230*s,y+900*s),(x-210*s,y+900*s)],(8,8,10),.7,14);a=c.copy();madre_(a,x,y,s,t);m=(np.abs(a-c).sum(2)>1.5).astype(np.float32);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));sm=bl(m,1.2);tx=(1+(smp(N2,2.6,2.2,-x,-y)-.5)*.5)
    ce=np.clip((X-x-150*s)/(60*s),0,1)*np.clip((Y-y-470*s)/(70*s),0,1);k=(.15+.33*ce)*tx*(1.08-.35*np.clip((Y-y)/(850*s),0,1));f=a*k[...,None]*f3(1.05,.98,.95)
    d=bl(m,7*s);e=np.clip(1-d,0,1)*m;lato=np.clip(.35+.65*(X-x)/(150*s),.25,1);f+=(np.clip(e*2.1,0,1)*lato*np.clip(1.25-(Y-y)/(900*s),.2,1))[...,None]*f3(45,125,235)
    c[:]=c*(1-sm)[...,None]+f*sm[...,None]
def madre_(c,x,y,s,t):
    ph=t*2*np.pi*.95;sw=np.sin(ph);y=y-abs(np.sin(ph))*9*s;x=x+sw*6*s;T=lambda p:[(x+a*s+(b/800)*sw*10*s,y+b*s) for a,b in p]
    body=T([(0,-2),(40,12),(58,58),(56,104),(76,138),(128,164),(150,250),(146,400),(140,520),(152,680),(160+12*sw,850),(118,872),(60,858),(0,874),(-60,860),(-132+12*sw,866),(-130,680),(-122,520),(-134,390),(-136,250),(-116,166),(-66,138),(-48,104),(-50,58),(-36,14)]);b=curva(body)
    poly(c,b,(118,150,172));m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(b)],255)
    lay=c.copy();poly(lay,curva(T([(20,-10),(70,60),(80,130),(170,190),(190,860),(90,890),(96,420),(50,170)])),(84,104,128));poly(lay,curva(T([(-140,190),(-96,160),(-92,420),(-90,880),(-170,880),(-170,420)])),(160,196,214))
    for a in([(-20,170),(-56,330),(-40,560),(-66,850)],[(30,180),(14,380),(34,600),(22,860)],[(-58,128),(4,176),(70,140)],[(80,250),(84,480),(112,850)],[(-104,260),(-92,520),(-112,850)],[(110,300),(20,420),(-90,450)]):
        p=np.array(T(a));z=np.linspace(0,1,40);cf=np.polyfit(np.linspace(0,1,len(p)),p,min(3,len(p)-1));q=np.array([[np.polyval(cf[:,0],k),np.polyval(cf[:,1],k)] for k in z]);cv2.polylines(lay,[np.int32(q*8)],False,(40,48,62),max(2,int(6*s)),cv2.LINE_AA,3)
    mm=(m>0)[...,None];c[:]=np.where(mm,lay,c);cv2.polylines(c,[np.int32(b*8)],True,(10,9,8),max(2,int(8*s)),cv2.LINE_AA,3)
    # luce calda sul bordo
    e=np.clip(bl((m/255.).astype(np.float32),1.2)-np.roll(bl((m/255.).astype(np.float32),9),-10,1),0,1)*(m/255.);c+=e[...,None]*f3(20,80,170)*.9
    # 9offa: cesta intrecciata
    bx,by=x+214*s+sw*12*s,y+470*s;an=np.sin(ph-.5)*.07;R=lambda p:[(bx+(a*np.cos(an)-b*np.sin(an))*s,by+(a*np.sin(an)+b*np.cos(an))*s) for a,b in p]
    for d in(0,26):cv2.polylines(c,[np.int32(np.array(R([(-78+d,110),(-52+d*.6,20),(-22,-14),(14,-14),(50+d*.6,20),(74+d*.5,110)]))*8)],False,(20,42,62),max(3,int(12*s)),cv2.LINE_AA,3)
    hand=curva(R([(-34,-30),(24,-30),(34,2),(12,20),(-28,16)]));poly(c,hand,(70,100,140));cv2.polylines(c,[np.int32(hand*8)],True,(10,9,8),max(2,int(5*s)),cv2.LINE_AA,3)
    arm=curva(R([(-130,-250),(-70,-250),(-22,-140),(20,-34),(-22,-8),(-70,-110)]));poly(c,arm,(104,132,154));cv2.polylines(c,[np.int32(arm*8)],True,(10,9,8),max(2,int(6*s)),cv2.LINE_AA,3)
    # pane e verdure che spuntano
    for a,b,rx,ry,g,col in((-50,92,46,18,-62,(70,130,190)),(-14,84,52,18,-75,(80,142,200)),(30,100,34,34,0,(28,40,176)),(66,106,28,28,0,(30,44,160)),(-84,108,26,26,0,(40,110,70))):
        q=R([(a,b)])[0];cv2.ellipse(c,(int(q[0]),int(q[1])),(int(rx*s),int(ry*s)),g+np.degrees(an),0,360,col,-1,cv2.LINE_AA);cv2.ellipse(c,(int(q[0]),int(q[1])),(int(rx*s),int(ry*s)),g+np.degrees(an),0,360,(10,9,8),max(2,int(4*s)),cv2.LINE_AA)
    top=[(-118,112),(118,112),(98,268),(52,300),(-52,300),(-98,268)];poly(c,R(top),(62,112,150))
    for j in range(8):
        for i in range(12):
            y0=112+j*23;hw=118-16*max(0,(j-2))/3;xa=-hw+2*hw*i/12;xb=xa+2*hw/12
            col=[(74,132,172),(50,94,130)][(i+j)%2] if j not in(2,5) else [(44,52,150),(96,86,34)][i%2]
            if y0+20<292:poly_f(c,R([(xa+1,y0+2),(xb-1,y0+2),(xb-1,y0+20),(xa+1,y0+20)]),col)
    cv2.polylines(c,[np.int32(np.array(R(top))*8)],True,(10,9,8),max(2,int(8*s)),cv2.LINE_AA,3)
def poly_f(c,p,col):cv2.fillPoly(c,[np.int32(np.array(p)*8)],col,cv2.LINE_AA,3)
def lettera(c,x,yy,s,an,fl,i,sh):
    Rm=np.float32([[np.cos(an),-np.sin(an)],[np.sin(an),np.cos(an)]]);q=np.float32([(-1,-.66*fl),(1,-.66*fl),(1,.66*fl),(-1,.66*fl)])*s@Rm.T+[x,yy];poly_f(c,q,tuple(float(v*sh) for v in(78,122,150)));k=np.arange(61)
    for j in range(4):
        u=-.8+(1.5-.5*(j==3))*k/60;v=-.42+j*.27+.045*np.sin(k*1.3+j*2)*(.4+abs(np.sin(k*.37+j)));p=np.stack([u*s,v*s*fl],1)@Rm.T+[x,yy];cv2.polylines(c,[np.int32(p*8)],False,(34,26,24),max(1,int(s*.03)),cv2.LINE_AA,3)
    cv2.polylines(c,[np.int32(q*8)],True,(10,9,8),max(2,int(s*.05)),cv2.LINE_AA,3)
def lettere(c,t):
    r=np.random.default_rng(8)
    for i in range(6):
        a=t*.30+r.random()*.35;z=2.3-a*1.1;sx=[-1,.95,-.55,1.3,-1.45,.45][i];x=VX+sx*420/z+36*np.sin(t*1.7+i*2);yy=[640,520,420,760,470,330][i]+60*(1-z/2)+40*np.sin(t*2.3+i);an=np.sin(t*1.9+i)*.6+i;fl=.35+.65*abs(np.cos(t*2.2+i*1.7));s=100/z
        lettera(c,x,yy,s,an,fl,i,.55+.45*fl)
# --- vetro
def mano(cx,cy,s,g=0):
    m=np.zeros((H,W),np.float32);T=lambda a,b:(int(cx+(a*np.cos(g)-b*np.sin(g))*s),int(cy+(a*np.sin(g)+b*np.cos(g))*s))
    cv2.fillPoly(m,[np.int32([T(*p) for p in curva([(-78,0),(-40,-22),(40,-20),(78,4),(74,80),(40,128),(-30,130),(-70,86)])])],1.,cv2.LINE_AA)
    for a0,b0,a1,b1,w in((-60,-14,-92,-150,33),(-20,-30,-30,-196,35),(22,-28,34,-186,34),(62,-8,92,-138,30),(-70,70,-158,-6,36)):
        d=np.hypot(a1-a0,b1-b0)
        for k,(u,v) in enumerate(((0,.42),(.50,.74),(.82,1.))):cv2.line(m,T(a0+(a1-a0)*u,b0+(b1-b0)*u),T(a0+(a1-a0)*v,b0+(b1-b0)*v),1.,int(w*1.28*s),cv2.LINE_AA)
    return bl(m,3.5)
def vetro(n,t):
    u=t-CUT[1];r=np.random.default_rng(6);c=np.zeros((H,W,3),np.float32)+f3(30,24,14)
    l=np.exp(-(((X-760)/420)**2+((Y-560)/620)**2));c+=l[...,None]*f3(70,62,22)
    for i in range(16):
        x,y,q=r.random()*W,250+r.random()*800,30+50*r.random();k=np.zeros((H,W),np.float32);cv2.circle(k,(int(x+u*8*(q-55)/20),int(y)),int(q),1.,-1,cv2.LINE_AA);c+=k[...,None]*f3(20,70,130)*(.16+.12*r.random())
    s=1500+u*34;c=put(c,'fr',s,560,470-u*10,(.66,.62,.52),(110,120,40));c*=(1-.25*np.clip((Y-1400)/500,0,1))[...,None]
    nit=c;sf=bl(c,26)*.72+f3(58,52,40)*.62+(smp(N2,1.3,1.3,0,0)-.5)[...,None]*34
    M=mano(800,1640,1.45,-.16)*ss(.35,.55,u);op=bl(mano(800,1640,1.45,-.16),26)*ss(.30,.5,u)*.35
    # una passata che apre il vetro sugli occhi
    k=ss(.95,1.75,u);wi=np.zeros((H,W),np.float32);p=[(1040-960*v,1000+22*np.sin(v*5)) for v in np.linspace(0,max(k,.001),40)]
    if k>0:cv2.polylines(wi,[np.int32(p)],False,1.,250,cv2.LINE_AA)
    wi=bl(wi,9);dr=np.zeros((H,W),np.float32)
    for i in range(34):
        x=r.random()*W;y0=r.random()*1500;v=30+190*r.random();a=.2+1.6*r.random();y1=y0+max(0,u-a*.5)*v+8;q=int(3+6*r.random());cv2.line(dr,(int(x),int(y0)),(int(x+3*np.sin(y1*.03)),int(y1)),.85,q,cv2.LINE_AA);cv2.circle(dr,(int(x+3*np.sin(y1*.03)),int(y1)),int(q*1.3),1.,-1,cv2.LINE_AA)
    a=np.clip(np.maximum.reduce([M*.55,wi*.97,dr*.7]),0,1)[...,None];c=sf*(1-a)+nit*a
    e=bl(a[...,0],1.5);c+=np.clip(e-np.roll(e,(3,3),(0,1)),-1,1)[...,None]*f3(120,125,95)
    pal=op[...,None];c=c*(1-pal*.5)
    ri=np.exp(-((X*.55+Y*.42-900-u*70)/60)**2)+.5*np.exp(-((X*.55+Y*.42-1060-u*70)/18)**2);c+=ri[...,None]*f3(34,34,26);return c
# --- la porta che si apre
def porta0():
    m=cv2.imread(E+'px/35701969.jpg');s=1920/m.shape[0];s=max(s,1080/m.shape[1]);m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);y=int((m.shape[0]-H)*.5);x=int((m.shape[1]-W)*.5);d=m[y:y+H,x:x+W];h=cv2.cvtColor(d,cv2.COLOR_BGR2HSV);k=((h[...,0]>80)&(h[...,0]<112)&(h[...,1]>90)).astype('uint8')*255
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((61,61)));cs,_=cv2.findContours(k,0,2);g=np.zeros_like(k);cv2.drawContours(g,[cv2.convexHull(max(cs,key=cv2.contourArea))],-1,255,-1);C=d
    for _ in range(4):C=cv2.bilateralFilter(C,9,30,7)
    L=cv2.cvtColor(C,cv2.COLOR_BGR2LAB).astype(np.float32);L[...,0]=np.round(L[...,0]/16)*16;o=cv2.cvtColor(cv2.GaussianBlur(L,(0,0),.9).clip(0,255).astype('uint8'),cv2.COLOR_LAB2BGR).astype(np.float32);q=d.astype(np.float32).mean(2)/255;e=cv2.GaussianBlur(q,(0,0),1.6)-.985*cv2.GaussianBlur(q,(0,0),3.4)
    return o*(.2+.8*np.clip(1+np.tanh((e+.010)*60),0,1))[...,None],g.astype(np.float32)/255
PO=None
def porta(n,t):
    global PO
    if PO is None:PO=porta0()
    d,g=PO;u=t-CUT[4];op=ss(.55,2.75,u);th=op*1.28;xs=np.where(g[1100]>.5)[0];xl,xr=xs[0],xs[-1];xm=548;yc=1000.
    bz=.5+.5*op;G=np.exp(-(((X-xm)/(120+480*op))**2+((Y-820)/900)**2));luce=f3(70,150,235)*(.35+.65*G)[...,None]*1.15+(smp(N1,.7,.7,-u*60,u*90)-.45)[...,None]*f3(50,90,120)
    ra=np.arctan2(X-xm,-(Y-1050)*.9+1e-3);rd=np.hypot(X-xm,Y-1050);luce+=((np.sin(ra*5+u*.5)+.7*np.sin(ra*9-u*.7+1))*.5*np.clip((rd-120)/500,0,1))[...,None]*f3(8,24,34)+(np.exp(-(rd/300)**2))[...,None]*f3(60,70,40);dentro=luce
    for hx,sg in((xl,1),(xr,-1)):
        ww=abs(xm-hx);co,si=np.cos(th),np.sin(th);D=2.2*ww
        # sx: posizione schermo -> coordinata sull'anta (cerniera hx)
        q=(X-hx)*sg;uu=q*D/(D*co-q*si*1.0+1e-3);sc=1+uu*si/D;yy=yc+(Y-yc)*sc;xx=hx+sg*uu
        ok=(uu>=0)&(uu<=ww)&(q>=0);L=cv2.remap(d,xx.astype(np.float32),yy.astype(np.float32),cv2.INTER_LINEAR);a=cv2.remap(g,xx.astype(np.float32),yy.astype(np.float32),cv2.INTER_LINEAR)*ok
        L=L*f3(.62,.60,.66)*(.75-.45*op)+f3(20,60,105)*(np.clip(uu/ww,0,1)**3*op*1.3)[...,None];dentro=dentro*(1-a[...,None])+L*a[...,None]
    wall=d*f3(.50,.46,.50)*(.30+.7*np.exp(-(((X-880)/520)**2+((Y-620)/900)**2)))[...,None]+d*f3(.12,.3,.5)*op*.5;gg=bl(g,1.2)[...,None];c=wall*(1-gg)+dentro*gg
    # fessura prima dell'apertura
    v=np.clip((Y-240)/200,0,1);c+=((np.exp(-np.abs(X-xm)/2.4)*.8+np.exp(-np.abs(X-xm)/30)*.35)*v*(1-ss(.5,.9,u))*(.45+.55*ss(0,.5,u)))[...,None]*f3(110,190,250)
    sp=op*np.exp(-(((X-xm)/(220+500*op))**2))*np.clip((Y-1300)/500,0,1);c+=sp[...,None]*f3(30,90,160)
    z=1+.05*u+.55*ss(2.0,2.95,u)**2;M=cv2.getRotationMatrix2D((xm,900),0,z);c=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    s=sabbia(t,.12+.30*op)*np.clip(op*1.4,0,1);c=c*(1-.55*s[...,None])+f3(70,140,205)*(.55*s)[...,None];return grani(c,t,.7*op)
TI=None
def frame(n):
    global TI
    t=n/FPS
    if t<CUT[1]:
        c=via(n,t);lettere(c,t);madre(c,470+t*8,770+t*4,1.06-t*.028,t);a=1.;c*=ss(-.05,.28,t)
    elif t<CUT[2]:c=vetro(n,t)
    elif t<CUT[3]:
        u=t-CUT[2];on=cam(t)[3].sum()/6;c=via(n,t);k=.28+.72*on;c=put(c,'den',1010+u*14,360,925-u*8,(.62*k+.05,.80*k+.02,1.05*k),(30+60*(1-on),90*on+30,200*on+16),rot=np.sin(u*1.3)*.5)
    elif t<CUT[4]:
        u=t-CUT[3];c=via(n,t);q=.12+.74*ss(0,2.4,u);s=sabbia(t,q);warm=f3(62,128,198)*(.38+.50*smp(N1,.4,.7,-t*200,0))[...,None]*(1.15-.35*Y/H)[...,None];c=c*1.6*(1-.96*s)[...,None]+warm*s[...,None];c=grani(c,t,.4+.6*q)
        # una lettera trascinata dal vento
        x=1180-u*470;yy=880+120*np.sin(u*3.2);an=u*3.4;fl=.3+.7*abs(np.cos(u*5));lettera(c,x,yy,92,an,fl,2,.8+.2*fl)
    elif t<CUT[5]:c=porta(n,t)
    else:
        u=t-CUT[5];on=cam(t)[4];c=via(n,t)
        if TI is None:TI=cv2.imread(E+'t_e5.png',-1)[...,3].astype(np.float32)/255
        # la scritta si accende da destra a sinistra
        xw=1080-1250*ss(.35,1.35,u);rv=1/(1+np.exp(np.clip(-(X-xw)/16,-40,40)));fk=1. if u>1.6 else (.55 if int(u*30)%5==2 else 1.);a=TI*rv*fk;c=c+bl(a,30)[...,None]*f3(20,80,150)*.9;c=c*(1-a[...,None])+a[...,None]*f3(205,235,250)
        fr=np.exp(-((X-xw)/26)**2)*TI*(u<1.5);c+=bl(fr.astype(np.float32),8)[...,None]*f3(120,200,255)*1.6
        k=.35+.65*on;c=put(c,'den',960+u*13,540,962-u*9,(.62*k,.80*k,1.05*k),(20,90*k,200*k),rot=np.sin(u*1.1)*.4)
        s=sabbia(t,.55*(1-ss(0,1.3,u))+.04);c=c*(1-.8*s)[...,None]+f3(48,100,158)*(.8*s)[...,None];c=grani(c,t,.5*(1-ss(0,1.8,u))+.12);c*=1-ss(3.62,3.8,u)
    # colpo di luce breve sui tagli
    d=min((t-q for q in CUT[1:-1] if t>=q),default=9);c=c*(1+.45*np.exp(-d*16))
    c=fine(c,n);cv2.imwrite(FR+f'{n:04d}.jpg',c.clip(0,255).astype('uint8'),[1,95]);return n
def svg(n):
    t=n/FPS;k=cam(t)
    if k is None:return
    s,b=st.disegna(k[0],k[1],t,k[2],not(CUT[3]<=t<CUT[4]));open(SV+f'{n:04d}.svg','w').write(s);json.dump(b,open(SV+f'{n:04d}.json','w'))
if __name__=='__main__':
    cv2.setNumThreads(1);a=sys.argv[1]
    if a=='prova':L=[int(float(x)*30) for x in sys.argv[2:]]
    else:i,j=map(int,a.split('-'));L=list(range(i,j))
    for f in glob.glob(SV+'*'):os.remove(f)
    with Pool(4) as p:
        p.map(svg,L)
        if glob.glob(SV+'*.svg'):subprocess.run(['node',B+'emp_shot.js',SV[:-1]],check=True)
        for _ in p.imap_unordered(frame,L,chunksize=2):pass
    if a=='prova':cv2.imwrite(B+'r/pv.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(FR+f'{n:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA) for n in L[k:k+5]]) for k in range(0,len(L),5)]))
