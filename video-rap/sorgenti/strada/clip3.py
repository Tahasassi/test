# clip CHERRIR: mezzo viso (arancione) e sguardo (viola) che si alternano, parole spruzzate a tempo
import sys;sys.path.insert(0,'strada')
from muri import *
import subprocess,json,os
T0=2.5;FPS=30;N=530
AR,VI,BI,NE='#ff5a2c','#7a2be0','#f4efe4','#111216'
# (tipo, inizio, fine, foto, lato/angolo, righe) riga=(colore,[(parola,tempo)...], y, altezza)
def S4(a,b,ks,lato,righe):return dict(t=4,a=a,b=b,k=ks,q=lato,r=righe)
def S8(a,b,k,rot,su,giu):return dict(t=8,a=a,b=b,k=[k],q=rot,su=su,giu=giu)
SC=[
S8(2.5,3.4,'w2',-3,[[('Lgass',0)]],[[('Wallit',2.6)]]),
S4(3.4,4.72,['w2','w1'],0,[(BI,[('jeld',3.4)]),(BI,[('3la',3.71)]),(AR,[('3dham',4.15)])]),
S8(4.72,6.05,'h1',2,[[('7ata',4.72)],[('l7ajem',5.03)]],[[('y9olli',5.29)],[('onfe5',5.64)]]),
S4(6.05,7.0,['n1','n2'],1,[(BI,[('msayeb',6.05)]),(AR,[('fel',6.46)]),(AR,[('bar',6.74)])]),
S8(7.0,8.05,'n2',-3,[[('9adech',7.0)],[('wech',7.24)]],[[('men',7.37)],[('calories',7.52)]]),
S4(8.05,9.15,['h1'],0,[(BI,[('wa9t',8.05)]),(AR,[('menich',8.19)]),(AR,[('le9i',8.72)])]),
S8(9.15,9.85,'w2',3,[[('ta9a',9.15)]],[[('ma',9.37),('le9i',9.55)]]),
S4(9.85,10.6,['w2','w1'],1,[(BI,[('hazzetni',9.85)]),(AR,[('se9i',10.36)])]),
S8(10.6,12.05,'k1',-2,[[('bessif',10.6)],[('7al',11.06),('sif',11.21)]],[[('wahj',11.41)],[('yonfe5',11.61)]]),
S4(12.05,12.85,['n1','n2'],0,[(BI,[('fel',12.05)]),(BI,[('5otta',12.2)]),(AR,[('7amessi',12.38)])]),
S8(12.85,14.37,'w2',-3,[[('w',12.85),('le',12.97),('jour',13.18),('J',13.38)]],[[('te5ouni',13.54)],[('3ini',14.011)]]),
S8(14.37,15.15,'h1',3,[[('fi',14.37)]],[[('anfe9i',14.57)]]),
S4(15.15,16.8,['w2','w1'],1,[(BI,[('N5arrej',15.15)]),(AR,[('zouz',15.6)]),(AR,[('jnoun',15.81)]),(BI,[('men',16.1),('ra9i',16.26)])]),
S8(16.8,17.7,'w2',-3,[[('enna9em',16.8)]],[[('psycho',17.46)]]),
S4(17.7,18.4,['h1'],0,[(BI,[('enna9em',0)]),(BI,[('psycho',0)]),(BI,[('logue',17.7)]),(AR,[('3la',17.92)]),(AR,[('bouh',18.13)])]),
S8(18.4,20.2,'w2',-3,[[('n5arrej',18.4)],[('el',18.88),('tma3',19.029)]],[[('men',19.23),('west',19.38)],[('l7arra9',19.58)]]),
]
FT='strada/f/sedgwick-ave-display.ttf'
_v=volto
def volto(k,*a):
    # bocche aperte: togliere il contrasto esagerato dalla pittura
    if k in('w1','n1','n2'):
        q=f'strada/{k}b.png'
        if not os.path.exists(q):
            i=cv2.imread(f'strada/{k}.png',-1);g=i[...,:3].astype(np.float32);c=cv2.GaussianBlur(cv2.morphologyEx(i[...,:3],cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17))),(0,0),1.5).astype(np.float32);yy,xx=np.mgrid[:g.shape[0],:g.shape[1]];m=np.clip((1.15-np.hypot((xx-822)/165,(yy-1338)/52))*4,0,1)[...,None]*.6;i[...,:3]=(g*(1-m)+c*m).clip(0,255);z=f'strada/{k}b_{os.getpid()}.png';cv2.imwrite(z,i);os.replace(z,q)
        k+='b'
    return _v(k,*a)
F5='strada/f/permanent-marker.ttf' # il 5 del font da graffiti sembra una b
def riga(ws,x,y,larg,alt,rot,sp):
    tx=' '.join(w for w,_ in ws);ft=lambda s:{c:ImageFont.truetype(F5 if c=='5' else FT,round(s*(.86 if c=='5' else 1))) for c in set(tx)};L=lambda f:[f['5'].size/.86*.52 if c=='5' else f[c].getlength(c) for c in tx]
    s=min(int(200*larg/sum(L(ft(200)))),alt);sp=max(1,round(s*sp/300));f=ft(s);l=L(f);x0=x-sum(l)/2;xs=x0+np.cumsum([0]+l[:-1]);b=ImageFont.truetype(FT,s).getbbox('Ea',stroke_width=sp);base=ImageFont.truetype(FT,s).getmetrics()[0];yb=y-(b[1]+b[3])/2+base;out=[];pos=0
    for w,t in ws:
        z=Image.new('L',(W,H),0);d=ImageDraw.Draw(z)
        ca=-ImageFont.truetype(FT,s).getbbox('E',anchor='ls')[1]
        for q in range(pos,pos+len(w)):
            if tx[q]!='5':d.text((xs[q],yb),tx[q],255,font=f[tx[q]],stroke_width=sp,anchor='ls');continue
            # 5 disegnato a mano: barra in alto, spigolo, pancia aperta a sinistra
            lw=.125*s;an=np.radians(np.linspace(-125,128,40));U=lambda u,v:(float(xs[q]+u*s),float(yb-ca*1.04+v*ca*1.08));cor=[U(.40,.07),U(.13,.10),U(.10,.47)]+[U(.235+.165*np.cos(t),.68+.245*np.sin(t)) for t in an]
            m5=np.zeros((H,W),np.uint8);cv2.polylines(m5,[np.int32(np.array(cor)*16)],False,255,int(round(lw)),cv2.LINE_AA,4);z.paste(255,(0,0),Image.fromarray(m5))
        z=z.rotate(rot,center=(x,y),resample=3);out.append((np.array(z,np.float32)/255,t));pos+=len(w)+1
    return out
def vernice(mask,r,schizzi,gocce):
    al=cv2.GaussianBlur(mask,(0,0),16)*.3*(.65+.5*r.random((H,W)));p=(r.random((H,W))<np.clip(cv2.GaussianBlur(mask,(0,0),30)*.028*schizzi,0,.05)).astype(np.float32);p=np.maximum(cv2.GaussianBlur(p,(0,0),.7)*2.6,cv2.GaussianBlur(cv2.dilate(p*(r.random((H,W))<.12),cv2.getStructuringElement(2,(5,5))),(0,0),.7))
    a=np.clip(np.maximum(np.maximum(cv2.GaussianBlur(mask,(0,0),1.2),al*.6),p),0,1).astype(np.float32)
    k=np.ones((9,9));e=cv2.erode(mask,k);ys,xs=np.nonzero(e-cv2.warpAffine(e,np.float32([[1,0,0],[0,1,-6]]),(W,H))>.5);g=[]
    if len(ys):
        for i in r.integers(0,len(ys),gocce):g.append((int(xs[i]),int(ys[i]),int(r.gamma(2.,60))+40,int(r.integers(3,7)),r.uniform(.05,.25)))
    c=np.nonzero(mask.max(0)>.5)[0];return a,g,(c[0],c[-1])
def mappa_luce(cx,cy,rx,ry,mi):return (mi+(1.12-mi)*np.exp(-(((X-cx)/rx)**2+((Y-cy)/ry)**2)))[...,None]*(1+(hx('#fff2dc')/255-1)*.8)
Y,X=np.mgrid[:H,:W].astype(np.float32);pieno=lambda c:np.ones((H,W,3),np.float32)*hx(c)
def prepara(i,s):
    r=rgn(100+i);G=[]
    if s['t']==4:
        q=s['q'];m=muro(2969398,.6 if not q else .25,.5,1.05)*1.05
        if q:m=m[:,::-1].copy()
        D=(W-X) if q else X;m=dipingi(m,pieno('#16150f'),np.clip((D-480+noise(r,160,3)*30)/60,0,1),.72,.8);n1=noise(r,120,3);z=np.clip((575+noise(r,120,3)*22-D)/6,0,1)*np.clip((Y-60)/40,0,1);m=dipingi(m,pieno('#e8421e'),z*np.clip((1840+noise(r,90,3)*30-Y)/30,0,1),.93,.8);tag=np.clip((560+n1*22-D)/6,0,1);B=[]
        for k in s['k']:p,a=volto(k,.98,W-60 if q else 60,900,0,2300,240,3);B.append(dipingi(m,grigio(p,'#0b0a0c','#ffe9d2'),a*tag,.97,.7))
        R=len(s['r']);st={2:430,3:400,4:335,5:300}[R];y0=930-st*(R-1)/2
        rg_=[(c,ws,268 if q else 812,y0+j*st,425,300,4 if q else -4,5) for j,(c,ws) in enumerate(s['r'])];L=mappa_luce(540,900,1000,1300,.55);tx=.35
    else:
        m=muro(3964363,.5 if i%4 else .1,.5 if i%4 else .8,1.1)*.78;p,a=volto(s['k'][0],1.12,540,985,s['q'],2800,10);c=pieno('#111216')*(1-a[...,None])+grigio(p,'#0d0e12','#fbf4e6')*a[...,None];B=[m];G=[c,noise(r,150,3)*12+(X-540)*(-.05 if s['q']<0 else .05)*1.,rilievo(m,30,.7)]
        def zona(rr,c0,cy,n):
            st=225;return [(c0,ws,540,cy+(j-(len(rr)-1)/2)*st,930 if len(rr)==1 else 880,300 if len(rr)==1 else 250,-3 if s['q']<0 else 3,3) for j,ws in enumerate(rr)]
        rg_=zona(s['su'],NE,450,0)+zona(s['giu'],VI,1455,1);L=mappa_luce(540,950,1000,1350,.6);tx=.4
    P=[]
    for c,ws,x,y,la,al,ro,sp in rg_:
        for mk,t in riga(ws,x,y,la,al,ro,sp):a,g,xx=vernice(mk,r,.75,6 if c!=NE else 3);P.append((c,a,g,xx,t))
    cols=list(dict.fromkeys(p[0] for p in P));rel={c:np.clip(hx(c)*rilievo(B[0],30,tx),0,255)*L for c in cols}
    return dict(B=[b*L for b in B],G=G,P=P,rel=rel,L=L)
ez=lambda u:1-(1-np.clip(u,0,1))**3
def quadro(s,d,f,gr):
    t=T0+f/FPS;u=(t-s['a'])/(s['b']-s['a']);on=[p[4] for p in d['P'] if p[4]>0]
    o=d['B'][0]
    if len(d['B'])>1:
        al=[t-x for x in on if t>=x-.02];o=d['B'][1 if al and min(al)<.13 else 0]
    if s['t']==8:
        c,n,rel=d['G'];ap=1 if s['a']==2.5 else ez((t-s['a']+.034)/.17);h=255*ap;z=np.clip((h-np.abs(Y-950+0-n*0+(-(n)))+0)/7,0,1);y0,y1=560,1340
        dx=(18 if s['q']<0 else -18)*(u-.5)*2;dy=5*np.sin(t*3);cc=cv2.warpAffine(c,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[y0:y1];zz=z[y0:y1,:,None]*.97;o=o.copy();om=cv2.GaussianBlur(z[y0:y1],(0,0),9)[...,None];o[y0:y1]*=1-.35*om*(1-zz);o[y0:y1]=o[y0:y1]*(1-zz)+np.clip(cc*rel[y0:y1],0,255)*d['L'][y0:y1]*zz
    for c in d['rel']:
        A=np.zeros((H,W),np.float32);g=np.zeros((H,W),np.uint8)
        for cc,a,gg,(x0,x1),tw in d['P']:
            if cc!=c:continue
            q=(t-tw+.06)/.17 if tw>0 else 9
            if q<=0:continue
            A=np.maximum(A,a if q>=1.4 else a*np.clip((x0-60+(x1-x0+200)*q-X)/80,0,1))
            for x,y,Lg,w,rit in gg:
                v=(t-tw-.12-rit)/1.3 if tw>0 else 1
                if v>0:e=int(Lg*ez(v));cv2.line(g,(x,y-6),(x,y+e),255,w,cv2.LINE_AA);cv2.ellipse(g,(x,y+e),(w-1,w+4),0,0,360,255,-1,cv2.LINE_AA)
        A=np.maximum(A,cv2.GaussianBlur(g,(0,0),.8).astype(np.float32)/255)[...,None]*.96;o=o*(1-A)+d['rel'][c]*A
    k=max([np.exp(-(t-x)/.08) for x in on if t>=x-.01] or [0]);sc=1.02+.035*np.clip(u,0,1)+.03*np.exp(-(t-s['a'])/.07)*(s['a']>2.5)+.010*k
    M=cv2.getRotationMatrix2D(((540 if s['t']==8 else 200 if s['q'] else 880),930),.25*np.sin(t*2.1),sc);M[0,2]+=3*np.sin(t*2.7);M[1,2]+=4*np.sin(t*1.9);o=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return (o+gr[(f//2)%4]).clip(0,255).astype(np.uint8)
def scena(a):
    i,fs=a;cv2.setNumThreads(1);s=SC[i];d=prepara(i,s);r=rgn(5);gr=[r.normal(0,4,(H,W,1)).astype(np.float32) for _ in range(4)]
    for f in fs:cv2.imwrite(f'strada/q/{f:04d}.jpg',quadro(s,d,f,gr),[1,96])
def lavori(fs):
    J=[]
    for i,s in enumerate(SC):
        q=[f for f in fs if s['a']-1e-6<=T0+(f+.5)/FPS<s['b']-1e-6]
        for k in range(0,len(q),28):J.append((i,q[k:k+28]))
    return J
if __name__=='__main__':
    os.makedirs('strada/q',exist_ok=True);prova=len(sys.argv)>1
    fs=range(N) if not prova else sorted({min(N-1,int((s['b']-T0)*FPS)-2) for s in SC}|{0,int((4.15-T0)*FPS)+1})
    J=lavori(fs)
    with Pool(4) as p:p.map(scena,sorted(J,key=lambda j:-len(j[1])),chunksize=1)
    if prova:cv2.imwrite('../r/c3.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(f'strada/q/{f:04d}.jpg'),(270,480),interpolation=3) for f in q]) for q in(list(fs)[:9],list(fs)[9:18])]))
