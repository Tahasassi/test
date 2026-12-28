# strada di Bab El Fella disegnata: prospettiva, facciate, mercato -> SVG; luce in numpy
import numpy as np,random,subprocess,cv2
B='/tmp/claude-0/s/216845335802/scratchpad/';E=B+'emp/';R=random.Random(11)
VX,VY,F=560,985,1000
CZ=CX=0.;TT=0.;VENTO=1.;GENTE=True
def D(z):return max(z-CZ,.75)
def P(x,y,z):z=D(z);return VX+F*(x-CX)/z,VY-F*(y-1.65)/z
o=[];BU=[]
def pg(p,c,s='#0b0908',w=3,op=1,x=''):o.append(f'<path d="M'+'L'.join(f'{a:.1f},{b:.1f}' for a,b in p)+f'Z" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" opacity="{op}" {x}/>')
def ln(p,c='#0b0908',w=3):o.append('<path d="M'+'L'.join(f'{a:.1f},{b:.1f}' for a,b in p)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
def W(s,z0,z1,y0,y1,c,x=3.5,**k):pg([P(s*x,y0,z0),P(s*x,y1,z0),P(s*x,y1,z1),P(s*x,y0,z1)],c,**k) # rettangolo sul muro
def lw(z,k=26):return max(1,k/D(z))
def finestra(s,z,y,w=1.0,h=1.4,c='#2f7f9b'):
    if z-CZ<.3:return
    a=lw(z);W(s,z-.08,z+w+.08,y-.1,y+h+.12,'#cfc5ae',w=a);W(s,z,z+w,y,y+h,'#15202a',w=a);m=w/2
    if R.random()<.6:
        for q in(z,z+m):
            W(s,q,q+m,y,y+h,c,w=a)
            for i in range(1,8):ln([P(s*3.5,y+h*i/8,q+.06),P(s*3.5,y+h*i/8,q+m-.06)],'#12303c',a*.6)
    else:
        for i in range(1,5):ln([P(s*3.45,y,z+w*i/5),P(s*3.45,y+h,z+w*i/5)],w=a*.7)
        for i in range(1,5):ln([P(s*3.45,y+h*i/5,z),P(s*3.45,y+h*i/5,z+w)],w=a*.7)
def balcone(s,z,y,w=2.0,d=.85):
    if z-CZ<.6:return
    a=lw(z);finestra(s,z+.5,y,1.0,2.0);x=3.5;q=x-d
    pg([P(s*x,y-.15,z),P(s*q,y-.15,z),P(s*q,y-.15,z+w),P(s*x,y-.15,z+w)],'#8c8371',w=a);pg([P(s*q,y-.15,z),P(s*q,y,z),P(s*q,y,z+w),P(s*q,y-.15,z+w)],'#d9cfb8',w=a);pg([P(s*x,y-.15,z),P(s*q,y-.15,z),P(s*q,y,z),P(s*x,y,z)],'#b9ae97',w=a)
    for i in range(13):ln([P(s*q,y,z+w*i/12),P(s*q,y+.9,z+w*i/12)],w=a*.6)
    for i in range(6):ln([P(s*(q+d*i/5),y,z),P(s*(q+d*i/5),y+.9,z)],w=a*.6)
    ln([P(s*x,y+.9,z),P(s*q,y+.9,z),P(s*q,y+.9,z+w)],w=a*1.3)
def serranda(s,z,w=2.2,h=2.5,c='#4aa3b5'):
    if z-CZ<.3:return
    a=lw(z);n=5 # cornice di piastrelle
    for (z0,z1) in((z-.55,z),(z+w,z+w+.55)):
        W(s,z0,z1,0,h+.3,'#dfe4dc',w=a)
        for i in range(10):
            for j in range(2):
                zz=z0+.275*j;yy=.28*i;W(s,zz+.05,zz+.225,yy+.05,yy+.23,R.choice(['#2c5f93','#2c5f93','#d2a02f','#3b8a6a']),w=0)
    W(s,z,z+w,0,h,c,w=a)
    for i in range(1,15):ln([P(s*3.5,h*i/15,z),P(s*3.5,h*i/15,z+w)],'#1c5562',a*.8)
def porta(s,z,c='#1f6f9e'):
    if z-CZ<.3:return
    a=lw(z);W(s,z-.2,z+1.5,0,2.75,'#d8c9a4',w=a);W(s,z,z+1.3,0,2.5,c,w=a);ln([P(s*3.5,0,z+.65),P(s*3.5,2.5,z+.65)],w=a)
    for i in range(1,6):
        for q in(.15,.4,.9,1.15):X,Y=P(s*3.49,i*.42,z+q);o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{lw(z,24):.1f}" fill="#0c1c26"/>')
def macchie(s,z0,z1,h):
    for _ in range(int((z1-z0)*9)):
        z=R.uniform(z0+.3,z1-.3);y=R.choice([R.uniform(0,1),R.uniform(1,h-.4)]);r=R.uniform(.12,.5);n=17
        p=[P(s*3.5,min(max(y+r*.8*np.sin(t)*R.uniform(.6,1.3),0),h),min(max(z+r*np.cos(t)*R.uniform(.6,1.3),z0),z1)) for t in np.linspace(0,6.28,n)[:-1]];pg(p,R.choice(['#a98f6b','#b7a585','#8f8069','#c2b394']),s='#6d6250',w=lw(z,10),op=.8)
def casa(s,z0,z1,h,c):
    if z1-CZ<1:return
    pg([P(s*3.5,0,z0),P(s*3.5,h,z0),P(s*9,h,z0),P(s*9,0,z0)],'#6f675a',w=lw(z0));W(s,z0,z1,0,h,c,w=lw(z0));macchie(s,z0,z1,h);W(s,z0,z1,h-.25,h,'#e9e0ca',w=lw(z0),x=3.42)
def persone(x,z,c,h=1.72):
    X,Y=P(x,0,z);u=F/D(z);t=Y-h*u;o.append(f'<path d="M{X-.2*u:.1f},{Y:.1f}L{X-.27*u:.1f},{t+.38*u:.1f}Q{X:.1f},{t+.2*u:.1f} {X+.27*u:.1f},{t+.38*u:.1f}L{X+.2*u:.1f},{Y:.1f}Z" fill="{c}" stroke="#0b0908" stroke-width="{lw(z):.1f}"/><circle cx="{X:.1f}" cy="{t+.14*u:.1f}" r="{.13*u:.1f}" fill="#1a1412" stroke="#0b0908" stroke-width="1"/>')
def banco(s,z,L,tc,merce):
    a=lw(z);xi=3.4;xo=1.75;B0,B1=3.0,2.62
    for zz in(z+L-.1,z+.1):ln([P(s*xo,0,zz),P(s*xo,B1,zz)],'#2a2420',lw(zz,60))
    # piano e cassette
    pg([P(s*xi,.85,z),P(s*xo,.85,z),P(s*xo,.85,z+L),P(s*xi,.85,z+L)],'#5b4630',w=a);pg([P(s*xo,0,z),P(s*xo,.85,z),P(s*xo,.85,z+L),P(s*xo,0,z+L)],'#7a5c3a',w=a);pg([P(s*xi,0,z),P(s*xi,.85,z),P(s*xo,.85,z),P(s*xo,0,z)],'#694d30',w=a)
    k=int(L/.8)
    for i in reversed(range(k)):
        zc=z+.4+i*.8;col=merce[i%len(merce)]
        if col=='v':
            for _ in range(26):
                X,Y=P(s*R.uniform(xo+.1,xi-.2),.9+R.uniform(0,.35),zc+R.uniform(-.35,.35));r=lw(zc,210);an=R.uniform(0,180);o.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{r:.1f}" ry="{r*.4:.1f}" transform="rotate({an:.0f} {X:.1f} {Y:.1f})" fill="{R.choice(["#c9414b","#3c6fa8","#e6dccb","#d9a63a","#5a4a86","#2f8f7a"])}" stroke="#0b0908" stroke-width="{lw(zc,16):.1f}"/>')
        else:
            pts=sorted([(R.uniform(xo+.05,xi-.3),R.uniform(-.36,.36)) for _ in range(75)],key=lambda q:-q[1])
            for x,dz in pts:X,Y=P(s*x,.93+.32*(1-abs((x-2.5)/.9)),zc+dz);r=lw(zc,72);o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{col}" stroke="#1a0d08" stroke-width="{lw(zc,11):.1f}"/><circle cx="{X-r*.3:.1f}" cy="{Y-r*.35:.1f}" r="{r*.25:.1f}" fill="#fff" opacity=".45"/>')
    # tendone a strisce
    n=int(L/.45)
    for i in range(n):
        z0=z+L*i/n;z1=z+L*(i+1)/n;c=tc[i%2];pg([P(s*xi,B0,z0),P(s*xo,B1,z0),P(s*xo,B1,z1),P(s*xi,B0,z1)],c,w=a*.5);pg([P(s*xo,B1,z0),P(s*xo,B1-.24,z0+(z1-z0)*.1),P(s*xo,B1-.24,z1-(z1-z0)*.1),P(s*xo,B1,z1)],c,w=a*.6)
    ln([P(s*xi,B0,z),P(s*xo,B1,z)],w=a);BU.append((s*2.25,2.12,z+L*.45));ln([P(s*2.25,2.45,z+L*.45),P(s*2.25,2.2,z+L*.45)],w=a*.6)
def vestiti(y,z,x0,x1,n):
    pt=[(x0+(x1-x0)*i/20,y-.5*np.sin(np.pi*i/20)) for i in range(21)];ln([P(a,b,z) for a,b in pt],w=lw(z,18))
    for i in range(n):
        t=(i+.7)/(n+.4);x=x0+(x1-x0)*t+VENTO*.09*np.sin(TT*3.1+i*1.3);sk=VENTO*.13*np.sin(TT*3.1+i*1.3+.8);yy=y-.5*np.sin(np.pi*t);w=.3;h=R.uniform(.65,.85);c=R.choice(['#b9382f','#ddd3bf','#27507e','#cf9d33','#2f7a68','#4b4152'])
        pg([P(x-w*.6,yy,z),P(x-w*1.25,yy-.2,z),P(x-w*1.05,yy-.36,z),P(x-w*.72,yy-.26,z),P(x-w*.75+sk,yy-h,z),P(x+w*.75+sk,yy-h,z),P(x+w*.72,yy-.26,z),P(x+w*1.05,yy-.36,z),P(x+w*1.25,yy-.2,z),P(x+w*.6,yy,z),P(x,yy-.1,z)],c,w=lw(z,18))
def scena():
    # fondo: minareto quadrato, palma, case lontane
    o.append('<g id="fondo">');mx,my=600,985
    pg([(mx-38,my),(mx-38,560),(mx+38,560),(mx+38,my)],'#b99d74');pg([(mx-24,600),(mx+24,600),(mx+24,760),(mx-24,760)],'#8f7650',w=2)
    for i in range(6):
        for j in range(3):pg([(mx-16+j*16,608+i*25),(mx-8+j*16,620+i*25),(mx-16+j*16,632+i*25),(mx-24+j*16,620+i*25)],'#caa978',w=1.5)
    pg([(mx-46,560),(mx-46,546),(mx+46,546),(mx+46,560)],'#d3b98f',w=2);pg([(mx-20,546),(mx-20,488),(mx+20,488),(mx+20,546)],'#c3a77c',w=2);pg([(mx-24,488),(mx,448),(mx+24,488)],'#3f7a5a',w=2);ln([(mx,448),(mx,428)],w=3)
    px,py=478,800;ln([(px,985),(px+5,py)],'#3a2c1e',9)
    for a in np.linspace(-200,20,11):
        t=np.radians(a);ln([(px+5,py),(px+5+38*np.cos(t),py+34*np.sin(t)-14),(px+5+74*np.cos(t),py+44*np.sin(t)+16)],'#234a35',6)
    o.append('</g>');pg([(0,VY+2),(1080,VY+2),(1080,1920),(0,1920)],'#b8ab94',w=0)
    for z in np.geomspace(3,45,34):ln([P(-3.5,0,z),P(3.5,0,z)],'#80745f',lw(z,16))
    zz=np.geomspace(3,45,34)
    for i in range(33):
        for x in np.arange(-3.5,3.5,.6)+(.3 if i%2 else 0):ln([P(x,0,zz[i]),P(x,0,zz[i+1])],'#80745f',lw(zz[i],14))
    case=[(-1,24,40,6.5,'#d8ceb6'),(1,26,40,7.6,'#cfc2a6'),(-1,16.5,24,8.3,'#cdbf9f'),(1,18,26,6.6,'#ddd5c2'),(1,11,18,8.6,'#d6cab0'),(-1,10,16.5,7.0,'#ddd6c6'),(-1,4,10,9.2,'#d2c5a8'),(1,4,11,7.7,'#dcd3bf')]
    for s,a,b,h,c in case:
        casa(s,a,b,h,c);n=max(1,int((b-a)/3.1))
        for i in reversed(range(n)):
            z=a+.5+i*(b-a)/n
            if (i+int(a))%2:balcone(s,z,3.9)
            else:finestra(s,z+.5,4.1)
            if h>8:finestra(s,z+.4,6.4,.9,1.2)
            if a<11:(serranda if (i+int(a))%2==0 else porta)(s,z+.3)
        X,Y=P(s*3.8,h+.5,a+1.2);r=lw(a+1.2,420);o.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{r:.1f}" ry="{r*1.15:.1f}" transform="rotate({-25*s} {X:.1f} {Y:.1f})" fill="#b9bcb8" stroke="#0b0908" stroke-width="{lw(a+1):.1f}"/>');ln([(X,Y+r*.9),P(s*3.8,h,a+1.2)],w=lw(a,60))
    for x,z,c in((.7,24,'#3b3542'),(-.6,21,'#6d2f33'),(.1,30,'#2d3c48'),(-1.0,16.5,'#3a4a3f'),(1.05,14.5,'#4a3b33')):
        if GENTE:persone(x+.05*np.sin(TT*5+z),z+(TT*.5 if z>20 else -TT*.45),c)
    T=[('#b5342c','#e8dcc4'),('#2f7f6d','#e8dcc4'),('#d8c7a0','#c9b488'),('#2e5f92','#e8dcc4')]
    to,ve,ar='#c8301f','#4f8a35','#e08a24'
    for s,z,L,t,m in((1,17,4,T[2],[ar,to]),(-1,16,4.5,T[1],['v',to]),(1,11.6,4.4,T[3],['v','v']),(-1,10.4,4.6,T[2],[ve,ar]),(-1,5.6,4.2,T[0],[to,ve,ar]),(1,6.4,4.4,T[1],[ar,to,ve])):banco(s,z,L,t,m)
    for z,y0,y1,d in((26,6.2,6.6,.7),(19,6.6,5.9,.8),(14,6.6,7,1),(12.5,5.3,6.2,.7),(9,7.2,6.8,1),(8.6,6.9,5.4,.8)):ln([P(-3.5+7*t,y0+(y1-y0)*t-d*np.sin(np.pi*t),z) for t in np.linspace(0,1,24)],w=lw(z,30))
    vestiti(5.35,13,-3.5,3.5,8)

def disegna(cz,cx,t,vento=1.,gente=True):
    global CZ,CX,TT,VENTO,GENTE
    CZ,CX,TT,VENTO,GENTE=cz,cx,t,vento,gente;o.clear();BU.clear();R.seed(11);scena()
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">'+''.join(o)+'</svg>',[(*P(x,y,z),D(z)) for x,y,z in BU]
