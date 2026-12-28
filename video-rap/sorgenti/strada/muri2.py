import sys;sys.argv=sys.argv[:1]+sys.argv[1:]
sys.path.insert(0,'strada')
from muri import *
Y,X=np.mgrid[:H,:W].astype(np.float32)
pieno=lambda c:np.ones((H,W,3),np.float32)*hx(c)
gr=lambda p:np.clip(cv2.cvtColor(p.clip(0,255).astype(np.uint8),6).astype(np.float32)/255,0,1)
def E5(): # stencil a tre toni su muro bianco
    r=rgn(21);m=muro(7794434,.2,.5,1.25)*.93;p,a=volto('w2',.62,540,1000,0,2450,60,2);g=cv2.GaussianBlur(gr(p),(0,0),2.2)
    for s,c in((1.1,'#e9e4d8'),(.60,'#8d9296'),(.33,'#14161a')):
        k=np.clip((s-g)*22+.5,0,1)*a;m=dipingi(m,pieno(c),cv2.GaussianBlur(k,(0,0),.8),.95,.6)
    m=spray(m,testo('Wallit','permanent-marker',540,1620,860,-3,4),'#ffffff',r,.15,.5,9,1.2,.3);fine(luce(m,540,950,1000,1400,.62),r,5)
def E6(): # murale a colori, parola gigante dietro la testa
    r=rgn(22);m=muro(14070660,.4,.4,1.1)*.8;m=dipingi(m,pieno('#2540c8'),np.clip(1.5-np.abs(Y-900)/760+noise(r,150,3)*.12,0,1),.9,.8)
    m=spray(m,testo('LGASS','sedgwick-ave-display',540,215,900,0,10),'#ffd21f',r,.3,.7,0,1.2,.4);p,a=volto('w1',.60,540,1090,0,2750,200,5)
    ed=cv2.GaussianBlur(cv2.dilate(a,np.ones((21,21))),(0,0),2);m=dipingi(m,pieno('#ffffff'),ed,.95,.5);m=dipingi(m,p*1.08,a,.97,.55)
    m=spray(m,testo('Wallit','sedgwick-ave-display',540,1720,760,-3,16),'#0b0d10',r,.3,.6,0,1.2,.4);m=spray(m,testo('Wallit','sedgwick-ave-display',536,1712,745,-3,3),'#ffffff',r,.1,.4,8,1.2,.4);fine(luce(m,540,950,1000,1350,.6),r,6)
def E7(): # muro di manifesti ripetuti
    r=rgn(23);m=muro(3122779,.5,.5,1)*1.4;cols=['#f2ece0','#f5b921','#ef5b2b','#37b6a8'];ks=['h1','w2','n1','w1'];n=0
    for j in range(4):
        for i in range(3):
            cx=180+i*360+r.normal(0,8);cy=240+j*480+r.normal(0,8);w,h=176,236;t=r.normal(0,.03);R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);q=np.array([(-w,-h),(w,-h),(w,h),(-w,h)])@R.T+(cx,cy);f=carta(r,q);p,a=volto(ks[(i+j)%4],.205,cx,cy-20,0,2760,40,j*3+i);c=cols[(i*2+j)%4];d=(1-gr(p))*a;im=pieno(c)*(1-d[...,None])+hx('#141318')*d[...,None];om=cv2.GaussianBlur(cv2.warpAffine(f,np.float32([[1,0,5],[0,1,8]]),(W,H)),(0,0),7);m=m*(1-.6*om*(1-f))[...,None];pi=1+noise(r,130,3)*.035;m=m*(1-f[...,None])+im*pi[...,None]*f[...,None]
    for t,y in(('zouz',760),('jnoun',1190)):m=spray(m,testo(t,'sedgwick-ave-display',540,y,980,-5,22),'#0b0b0d',r,.4,.8,0,1.4,.2);m=spray(m,testo(t,'sedgwick-ave-display',534,y-8,965,-5,5),'#ffffff',r,.1,.6,9,1.2,.2)
    fine(luce(m,540,960,1000,1400,.62),r,7)
def E8(): # solo lo sguardo, parole sopra e sotto
    r=rgn(24);m=muro(3964363,.5,.5,1.1)*.78;n=noise(r,150,3);z=np.clip((255-np.abs(Y-950+(X-540)*.05)+n*12)/7,0,1);p,a=volto('w2',1.12,540,985,-3,2800,10);m=dipingi(m,pieno('#111216'),np.clip(z*1,0,1),.96,.6);m=dipingi(m,grigio(p,'#0d0e12','#fbf4e6'),a*z,.97,.7)
    m=spray(m,testo('enna9em','sedgwick-ave-display',540,470,960,-3,8),'#111216',r,.3,.7,0,1.2,.4)
    m=spray(m,testo('psycho','sedgwick-ave-display',540,1450,960,-3,8),'#7a2be0',r,.35,.8,14,1.2,.4);fine(luce(m,540,950,1000,1350,.6),r,8)
def E9(): # linea spray neon di notte
    r=rgn(25);m=muro(2969398,.3,.5,1.1)*.55;p,a=volto('h1',.62,540,1010,0,2500,200,4);m=dipingi(m,grigio(p,'#050507','#8fa0c8'),a,.9,.6)
    def neon(m,k,c):
        c=hx(c);return m+c*(cv2.GaussianBlur(k,(0,0),42)*1.1+cv2.GaussianBlur(k,(0,0),12)*.55)[...,None]+(255-m)*np.clip(k,0,1)[...,None]*(.55+.45*c/255)
    b=cv2.GaussianBlur((a>.5).astype(np.float32),(0,0),9);b=(b>.32).astype(np.uint8);b[1560:]=0;cs,_=cv2.findContours(b,0,1);k=np.zeros((H,W),np.uint8);c=max(cs,key=cv2.contourArea)[:,0];c=c[c[:,1]<1545];br=np.nonzero(np.hypot(*np.diff(c,axis=0).T)>40)[0]
    for s in np.split(c,br+1):cv2.polylines(k,[np.int32(s)],False,255,9,cv2.LINE_AA)
    m=neon(m,k/255.,'#ff2fa8');t=testo('te5ouni','sedgwick-ave-display',540,330,900,-3);m=neon(m,t,'#27d8ff');t=testo('3ini','sedgwick-ave-display',540,1700,480,-3);m=neon(m,t,'#27d8ff');fine(m,r,9)
def E10(): # le parole riempiono il muro, lui piccolo in basso
    r=rgn(26);m=muro(1022218,.35,.5,1.1)*.92
    for i,(t,c) in enumerate((('enna9em','#0f1013'),('psycho','#0f1013'),('logue','#e0367a'),('3la','#0f1013'),('bouh','#0f1013'))):m=spray(m,testo(t,'permanent-marker',540,150+i*222,900,-3,5,235),c,r,.25,.7,4,1.1,.5)
    p,a=volto('w1',.30,540,1560,0,2850,120,3);ed=cv2.GaussianBlur(cv2.dilate(a,np.ones((27,27))),(0,0),2);m=dipingi(m,pieno('#f2c81e'),ed,.97,.5);m=dipingi(m,grigio(p,'#0f1013','#fff8ea'),a,.97,.5);fine(luce(m,540,950,1100,1500,.66),r,10)
if __name__=='__main__':
    fs={'5':E5,'6':E6,'7':E7,'8':E8,'9':E9,'10':E10};ks=sys.argv[1:] or list(fs)
    with Pool(4) as p:p.map(go,[fs[k] for k in ks],chunksize=1)
    cv2.imwrite('../r/s2.jpg',np.vstack([np.hstack([cv2.imread(f'strada/s_{i}.png') for i in q]) for q in((5,6,7),(8,9,10))]))
