# disegni spray animati: ognuno restituisce [(colore, punti, spessore|0=pieno, progresso)]
import numpy as np,re
AR,VI,BI,NE='#ff5a2c','#7a2be0','#f4efe4','#111216'
c01=lambda v:float(np.clip(v,0,1));ez=lambda u:1-(1-c01(u))**3
def back(u):u=c01(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
def arco(cx,cy,rx,ry,a=0,b=360,n=48,w=0,seed=0):
    t=np.radians(np.linspace(a,b,n));k=1+w*np.sin(t*3+seed)+w*.6*np.sin(t*5+seed*2);return np.stack([cx+rx*k*np.cos(t),cy+ry*k*np.sin(t)],1)
def giro(p,a,c=(0,0),s=1):
    p=np.asarray(p,float)-c;a=np.radians(a);return p@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])*s+c
A=lambda p,x,y,s=1:np.asarray(p,float)*s+(x,y)
def bez(d):
    v=re.findall(r'[MC]|-?\d+\.?\d*',d);o=[];i=0;cur=None
    while i<len(v):
        if v[i] in'MC':i+=1;continue
        if cur is None:cur=np.array([float(v[0+i]),float(v[1+i])]);o.append(cur);i+=2;continue
        q=np.array(list(map(float,v[i:i+6]))).reshape(3,2);u=np.linspace(0,1,14)[1:,None];o+=list((1-u)**3*cur+3*(1-u)**2*u*q[0]+3*(1-u)*u*u*q[1]+u**3*q[2]);cur=q[2];i+=6
    return np.array(o)
def jinn(lato,t,p,ap,urlo):
    # spirito di fumo: nasce dietro la testa (540,1130) e si alza
    if p<=0:return[]
    f=1 if lato>0 else 1.7;P0,P1,P2,P3=map(np.array,((212.,405.),(150.,800.),(210.,1120.),(540.,1130.)));u=np.linspace(0,1,70)[:,None];S=(1-u)**3*P0+3*(1-u)**2*u*P1+3*(1-u)*u*u*P2+u**3*P3;u=u[:,0]
    S[:,0]+=16*np.sin(u*8-t*8+f)*np.clip(u*3,.35,1);d=np.gradient(S,axis=0);d/=np.hypot(*d.T)[:,None];n=np.stack([d[:,1],-d[:,0]],1)
    w=np.interp(u,[0,.015,.04,.08,.14,.22,.30,.40,.55,.75,1],[0,48,82,112,126,116,108,128,104,66,26])+7*np.sin(u*26-t*10+f)*np.clip((u-.3)*4,0,1)
    M=lambda q:(lambda z:np.stack([540+(z[:,0]-540)*lato,z[:,1]],1))((np.asarray(q,float)-(540,1130))*back(p)*(.89,.94)+(540,1130))
    at=lambda v:np.array([np.interp(v,u,S[:,0]),np.interp(v,u,S[:,1])]);o=[(BI,M(np.concatenate([S+n*w[:,None],(S-n*w[:,None])[::-1]])),0,1)]
    q=8*np.sin(t*9+f)
    for a,c in(([(108,745),(48,690),(38,600+q)],[(-30,-48),(2,-66),(34,-50)]),([(300,735),(372,712),(404,632-q)],[(-26,-54),(8,-66),(40,-44)])):
        o.append((BI,M(bez('M%f %fC%f %f %f %f %f %f'%(*a[0],*a[1],*a[1],*a[2]))),38,1));e=np.array(a[2]);o+=[(BI,M([e,e+np.array(k)*.55,e+np.array(k)*1.35]),12,1) for k in c]
    e=at(.17)
    for k in(-1,1):o.append((NE,M(giro(arco(e[0]+k*50,e[1],30,54*max(.1,ap),0,360,30),k*24,(e[0]+k*50,e[1]))),0,1))
    for k,L in((-1,95),(-1,60),(1,120),(1,70)):x=e[0]+k*50+(14 if L<80 else -8);o.append((NE,M([(x,e[1]+20),(x,e[1]+30+L*urlo)]),11 if L>80 else 8,1 if ap>.5 else 0))
    b=at(.30);o.append((NE,M(arco(b[0],b[1]+16*urlo,30+12*urlo,10+60*urlo,0,360,36)),0,1));return o
def forbici(t,t0):
    p=ez((t-t0)/.25);a=9+13*abs(np.sin((t-t0)*9));o=[]
    for q in(1,-1):
        o.append((NE,A(giro([(30,-13*q),(-120,-20*q),(-265,0),(-120,9*q),(30,13*q)],a*q),540,250,1.05),0,p));o.append((NE,A(giro([(20,0),(95,-22*q),(130,-34*q)],a*q),540,250,1.05),22,p));o.append((VI,A(giro(arco(190,-52*q,68,50),a*q),540,250,1.05),20,p))
    return o+[(VI,arco(540,250,11,11),0,p)] if p>0 else []
def panino(t,t0):
    y=250;p=lambda d:c01((t-t0-d)/.16);z=np.linspace(-190,190,50);o=[(NE,A(arco(0,-30,190,120,180,360),540,y),15,p(0)),(NE,[(350,y-30),(730,y-30)],15,p(.06)),(VI,np.stack([540+z*1.08,y+8+13*np.sin(z/17)],1),18,p(.12)),(NE,[(362,y+48),(718,y+48)],34,p(.2)),(NE,np.concatenate([[(350,y+88)],A(arco(150,95,40,36,0,90,10),540,y),A(arco(-150,95,40,36,90,180,10),540,y),[(350,y+88),(730,y+88)]]),15,p(.28))]
    return o+[(NE,[(540+x-9,y+h),(540+x+9,y+h-5)],11,p(.34)) for x,h in((-90,-75),(-20,-105),(55,-80),(105,-65),(-45,-62))]
def orologio(t,t0,x):
    y=1420;p=c01((t-t0)/.25);o=[(BI,arco(x,y,168,168,-90,275,70,.01),17,p)]
    for j in range(12):
        a=j/12*6.283;r=132 if j%3 else 118;o.append((BI,[(x+r*np.sin(a),y-r*np.cos(a)),(x+146*np.sin(a),y-146*np.cos(a))],12 if j%3 else 17,c01((t-t0-.1-j*.012)/.05)))
    for L,v,w in((78,2.2,20),(112,13,14)):a=(t-t0)*v+1;o.append((AR,[(x-18*np.sin(a),y+18*np.cos(a)),(x+L*np.sin(a),y-L*np.cos(a))],w,c01((t-t0-.18)/.08)))
    return o
def batteria(t,t0,t1):
    p=c01((t-t0)/.2);o=[(NE,[(330,170),(720,170),(720,340),(330,340),(330,162)],18,p),(NE,[(752,225),(752,285)],26,c01((t-t0-.15)/.06))]
    n=3 if t<t1-.1 else 2 if t<t1 else 1 if t<t1+.14 else 0
    if n==0 and int((t-t1)*11)%2:n=1
    return o+[(VI,[(385+j*92,212),(385+j*92,298)],58,p) for j in range(n)]
def passi(t,t0,x):
    o=[]
    for j in range(6):
        if t<t0+j*.1:break
        q=1 if j%2 else -1;s=np.concatenate([arco(0,-40,36,56,0,360,30)*(1,1)]);h=arco(0,50,27,25,0,360,24);c=(x+q*62,1640-j*124)
        for m in(s,h):o.append((BI if j<5 else AR,A(giro(m,10*q),*c),0,1))
    return o
def sole(t,t0,t1):
    x,y=540,280;p=c01((t-t0)/.25);r=np.linspace(0,1,150);sp=np.stack([x+92*r*np.cos(r*38),y+92*r*np.sin(r*38)],1);o=[(AR,sp,17,p)];f=1+.55*c01((t-t1)/.15)
    for j in range(13):
        a=j/13*6.283+.1;L=f*(40+15*np.sin(t*17+j*2.4));D=lambda d,b:(x+d*np.cos(a+b),y+d*np.sin(a+b));o.append((AR,[D(114,-.13),D(126+L*.5,-.02),D(122+L,.12),D(124+L*.45,.11),D(114,.13)],0,c01((t-t0-.15-j*.008)/.03)))
    return o
def tattica(t,t0,x):
    p=lambda d:c01((t-t0-d)/.07);o=[]
    for i,(a,b) in enumerate(((-140,1290),(95,1330))):o+=[(BI,[(x+a-32,b-32),(x+a+32,b+32)],17,p(i*.07)),(BI,[(x+a+32,b-32),(x+a-32,b+32)],17,p(.03+i*.07))]
    o.append((BI,arco(x-95,1590,42,42),17,p(.14)));u=np.linspace(0,1,30);c=np.stack([x-40+190*np.sin(u*2.2),1575-185*u],1);q=c01((t-t0-.18)/.18);o.append((AR,c,17,q))
    if q>=1:e=c[-1];o.append((AR,[(e[0]-52,e[1]+22),(e[0]-3,e[1]-8),(e[0]+30,e[1]+48)],17,1))
    return o
def calendario(t,t0,t1):
    p=c01((t-t0)/.22);o=[(NE,[(410,130),(670,130),(670,370),(410,370),(410,122)],16,p),(NE,[(414,160),(666,160)],52,p),(VI,[(470,95),(470,150)],15,p),(VI,[(610,95),(610,150)],15,p)]
    o+=[(NE,[(450+j%4*60-6,232+j//4*52),(450+j%4*60+6,232+j//4*52)],15,p) for j in range(12) if j!=6]
    return o+[(VI,arco(570,284,46,40,-120,270,40,.03),14,c01((t-t1)/.14))]
def lacrime(t,t0,occhi,seed=4):
    r=np.random.default_rng(seed);o=[]
    for x,y in occhi:
        for j in range(5):
            dx=(j-2)*27+r.normal(0,6);L=(60+r.random()*150)*(1.5 if j in(1,3) else .8);q=ez((t-t0-r.random()*.07)/.5);w=int(r.integers(7,20))
            if q>0:o+=[(NE,[(x+dx,y-abs(j-2)*7),(x+dx+2,y+L*q)],w,1),(NE,arco(x+dx+2,y+L*q,w*.72,w*.95,0,360,16),0,1)]
    return o
def tunnel(t,t0):
    p=ez((t-t0)/.15);F=lambda k:A(np.concatenate([[(-215,150)],arco(0,0,215,190,180,360,40),[(215,150)]])*k*.84,540,262);f=((t-t0)*2.4)%1;o=[(NE,F(1.02*p),0,1)]
    for j in range(4):k=((j+f)/4)**1.7;o.append((VI,F(.2+.74*k),max(3,13*k),p))
    c=.17+.05*c01((t-t0)/.7);o.append((BI,F(c),0,p));B=lambda u,k:(540,262+126*k)
    return o+[(BI,[B(0,k*1.0),B(0,k*1.13)],max(3,14*k),p) for k in((q+f)/4*.8+.2 for q in range(4)) if k<.86]
def cervello(t,t0):
    p=c01((t-t0)/.3);s=1+.05*np.sin(t*20);u=np.radians(np.linspace(0,362,120));k=1+.075*np.abs(np.sin(u*5));o=[(NE,np.stack([540+185*s*k*np.cos(u),240+125*s*k*np.sin(u)],1),17,p),(NE,[(540,112),(532,170),(548,235),(534,300),(540,362)],13,c01((t-t0-.15)/.12))]
    for q in(1,-1):
        for i,(x,y,w,h) in enumerate(((95,195,52,24),(105,262,58,22),(75,316,38,16))):z=np.linspace(0,1,30);o.append((VI,np.stack([540+q*(x-w+2*w*z),y+h*np.sin(z*9.4+i)],1),14,c01((t-t0-.2-i*.05)/.1)))
    return o
def monete(t,t0):
    o=[]
    for j,(x,y,s) in enumerate(((370,265,.95),(540,215,1.2),(715,262,1.))):
        d=t-t0-j*.09
        if d<0:continue
        y=y-420*(1-back(d/.2));sq=abs(np.cos(max(0,.35-d)*9))*.9+.1;o+=[(AR,A(arco(0,0,82*sq,82),x,y,s),0,1),(NE,A(arco(0,0,64*sq,64),x,y,s),7,1)]
        z=np.linspace(0,1,40);S=np.stack([30*np.sin(-1.2-z*2.6*2)*sq*(1),-36+72*z],1);S=np.array([(26,-26),(8,-40),(-20,-34),(-26,-16),(-8,-2),(12,6),(26,20),(16,36),(-10,40),(-28,26)],float)*(sq,1);o+=[(NE,A(S,x,y,s),12,1),(NE,A([(0,-54),(0,54)],x,y,s),8,1)]
    return o
def barca(t,t0):
    z=t-t0
    if z<0:return[]
    x=-260+ez(z/.55)*760+z*40;b=1590+11*np.sin(z*6);a=4*np.sin(z*6+.9);T=lambda p:A(giro(p,a),x,b);o=[]
    for j,u in enumerate((-125,-75,-25,27,80,130)):o+=[(NE,T([(u-27,8),(u-24,-30),(u,-44),(u+24,-30),(u+27,8)]),0,1),(NE,T(arco(u,-66-(j%2)*9,20,22,0,360,20)),0,1)]
    o+=[(NE,T([(-205,-22),(-150,-8),(130,-8),(228,-50),(170,56),(-140,58)]),0,1),(BI,T([(-172,14),(172,10)]),9,1)];w=np.linspace(-40,1120,120)
    return o+[(VI,np.stack([w,y+h*np.sin(w/62+v*z+f)],1),22,c01((z+.12)/.25)) for y,h,v,f in((1652,17,5,0),(1700,20,-6,1.3),(1750,20,5,2.6))]
def osso(t,t0,x):
    p=back((t-t0)/.18)
    if t<t0:return[]
    L=150;o=[]
    f=lambda m:A(giro(m,-24+3*np.sin(t*9)),x,1370,max(.05,p));o.append((BI,f([(-L,-24),(L,-24),(L,24),(-L,24)]),0,1))
    for q in(1,-1):
        for h in(1,-1):o.append((BI,f(arco(q*(L+16),h*33,44,40,0,360,30)),0,1))
    return o+[(NE,f([(-20,-24),(6,-6),(-10,4),(14,24)]),7,c01((t-t0-.18)/.06))]
