import numpy as np,wave
SR=44100;D=23.6;N=int(SR*D);rng=np.random.default_rng(3);mu=np.zeros((N,2));fx=np.zeros((N,2));duck=np.ones(N)
T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,x,g=1,pan=0):
    i=int(t*SR);n=min(len(x),N-i)
    if n<=0:return
    x=x[:n]*g;b[i:i+n,0]+=x*np.sqrt((1-pan)/2)*1.41;b[i:i+n,1]+=x*np.sqrt((1+pan)/2)*1.41
def filt(x,lo=0,hi=22050):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);H=1/(1+(f/hi)**6)
    if lo:H*=1-1/(1+(f/lo)**6)
    return np.fft.irfft(X*H,len(x))
nz=lambda d:rng.standard_normal(int(d*SR))
def kick():t=T(.35);return np.sin(2*np.pi*(48*t+110*(1-np.exp(-t*32))/32))*np.exp(-t*9)+.2*np.exp(-t*400)
def clap():t=T(.25);return filt(nz(.25),900,7000)*(np.exp(-t*22)+.6*np.exp(-((t-.012)*300)**2))*.5
def hat(d=.05):t=T(d*3);return filt(nz(d*3),7500)*np.exp(-t/d*2.2)*.35
def impact(d=1.6):t=T(d);return np.sin(2*np.pi*(34*t+90*(1-np.exp(-t*14))/14))*np.exp(-t*3)*1.1+filt(nz(d),40,900)*np.exp(-t*8)*1.2+filt(nz(d),1500,9000)*np.exp(-t*22)*.5
def whoosh(d,peak=.75):
    t=T(d);u=t/d;e=np.where(u<peak,(u/peak)**3,((1-u)/(1-peak))**2);a=filt(nz(d),200,1400);b=filt(nz(d),1500,8000);return (a*(1-u)+b*u)*e*.8
def riser(d):t=T(d);u=t/d;ph=2*np.pi*np.cumsum(110*2**(u*2.5))/SR;return (np.sin(ph)*.25+filt(nz(d),1200,9000)*.5)*u**2.4
def glass():
    x=np.zeros(int(1.3*SR))
    for _ in range(70):
        s=rng.random()**2*.7;t=T(.4);g=np.sin(2*np.pi*rng.uniform(2200,9500)*t)*np.exp(-t*rng.uniform(14,45))*rng.uniform(.03,.16);i=int(s*SR);x[i:i+len(g)]+=g
    n=filt(nz(1.3),2500,12000)*np.exp(-T(1.3)*9)*.5;return x+n[:len(x)]
def click():t=T(.05);return (np.sin(2*np.pi*1900*t)*np.exp(-t*170)+filt(nz(.05),2000,9000)*np.exp(-t*300)*.6)
def bell(f,d=1.6):t=T(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,3),(2.01,.25,5),(2.76,.2,7),(5.4,.08,12)))
def saw(f,d,hi=1800,a=.01,k=0):
    t=T(d);x=np.zeros(len(t))
    for det in(.996,1,1.004):
        for h in range(1,1+min(24,int(6000/f))):x+=np.sin(2*np.pi*f*det*h*t+h*det)/h/(1+(f*h/hi)**3)
    return x/3*np.minimum(1,t/a)*np.minimum(1,(d-t)/.03)*np.exp(-t*k)
hz=lambda m:440*2**((m-69)/12)
def snip():
    t=T(.16);return filt(nz(.16),2500,12000)*(np.exp(-t*60)+.8*np.exp(-((t-.09)*90)**2))*.7+np.sin(2*np.pi*3900*t)*np.exp(-t*45)*.18
def paper(d=.5):
    t=T(d);return filt(nz(d),700,9000)*(.35+.65*np.abs(filt(nz(d),0,40))*8)*np.sin(np.pi*t/d)**.6*.45
def tick():return filt(nz(.05),1800,7000)*np.exp(-T(.05)*70)*.6
_put=put
def put(b,t,x,g=1,pan=0):_put(b,t+(.95 if t>=7 else 0),x,g,pan)

W=lambda t:t if t<2 else t+.93 if t<14.9 else t+2.38 if t<17.3 else t+2.8
F=lambda t,x,g=1,p=0:put(fx,W(t),x,g*.8,p)
CH={'Am':(33,[57,60,64]),'F':(29,[53,57,60]),'D':(26,[53,57,62]),'E':(28,[52,56,59]),'C':(36,[52,55,60]),'G':(31,[55,59,62])}
segs=((0,3.02,'Am'),(3.02,4.45,'F'),(4.45,6.52,'C'),(6.52,8.08,'G'),(8.08,10.71,'D'),(10.71,12.05,'Am'),(12.05,13.35,'F'),(13.35,14.8,'D'),(14.8,16.4,'E'),(16.4,18.7,'F'),(18.7,20.8,'C'))
for s,e,c in segs:
    s=W(s);e=W(e) if e<20.8 else 23.6
    r,ch=CH[c]
    for m in ch+[ch[0]+12]:put(mu,s,saw(hz(m),min(e-s+.12,23.6-s),620,.14),.12,(m%5-2)/4)
    t=T(min(e-s,23.6-s));put(mu,s,np.sin(2*np.pi*hz(r+(12 if r<30 else 0))*t)*np.minimum(1,t/.02)*np.minimum(1,(t[-1]-t)/.05)*np.exp(-t*.5),.34)
def felt(m,d=3.2):
    t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(1.1+.75*h))/h**1.7 for h in range(1,7))
    return x*np.minimum(1,t/.007)+filt(nz(d),200,900)*np.exp(-t*60)*.12
for s,e,c in segs:
    r,ch=CH[c];s=W(s);e=W(e) if e<20.8 else 23.6;n=[ch[0]+12,ch[2]+12,ch[1]+24,ch[2]+12]
    put(mu,s,felt(ch[0],min(3.2,23.6-s)),.24,-.2);t=s+.35;k=0
    while t<e-.2:put(mu,t,felt(n[k%4],min(2.6,23.6-t)),.13*(.8+.2*(k%2)),(-.3,.25,.4,-.1)[k%4]);t+=.7;k+=1
# apertura
F(0,whoosh(.8,.35),.8);F(.45,impact(1),.35);F(2.42,paper(.42),.4);F(2.62,whoosh(.45,.85),.6);F(3.02,impact(1.6),1)
for i in range(3):F(3.36+i*.15,click(),.6,(i-1)*.5)
F(3.7,riser(.75),.55);F(4.05,whoosh(.45,.92),.9);F(4.45,impact(1),.6)
for i in range(4):
    z=5.37+i*.3;F(z-.4,whoosh(.42,.9),.3,(-1)**i*.5);F(z,impact(.4),.6);F(z,click(),.7,(-1)**i*.4)
F(6.6,impact(1),.8);F(6.85,whoosh(.4,.5),.45)
for i in range(4):F(6.92+i*.06,tick(),.9,(i-1.5)*.5)
F(7.13,whoosh(.62,.68),.8)
for i in range(5):
    z=8.08+i*.315;F(z+(.13 if i else .05),paper(.2),.35);F(z+(.15 if i else .08),snip(),.6);F(z+.27,snip(),1.15,.1);F(z+.28,click(),.35)
F(9.7,paper(.75),1);F(9.75,whoosh(.55,.5),.5);F(10.73,impact(1.4),.85)
F(12.0,whoosh(.6,.45),.6);F(12.55,paper(.25),.5);F(12.57,tick(),.9);F(12.95,paper(.28),.35)
F(13.07,whoosh(.3,.9),.45);F(13.35,impact(1.1),.75);F(13.9,riser(.9),.5);F(14.4,whoosh(.5,.85),.7);F(14.8,impact(1.6),.8);put(fx,16.88,impact(.9),.6);[(put(fx,z-.16,whoosh(.2,.8),.3,p),put(fx,z,click(),.45,p),put(fx,z,impact(.3),.22)) for z,p in((16.18,-.4),(16.55,.4),(16.88,0))]
F(15.65,whoosh(.55,.4),.7);F(16.15,impact(.6),.5);F(16.15,whoosh(.28,.92),.6);F(16.4,impact(1.1),.6);F(17.66,impact(.7),.5)
for i in range(3):F(17.75+i*.22,impact(.35),.45);F(17.75+i*.22,bell([784,988,1318][i],1),.2,(i-1)*.4)
F(18.55,paper(.45),.7);F(18.72,impact(1.4),.8);F(18.8,bell(1046,1.9),.28);F(19.15,tick(),.6);F(19.37,tick(),.6)
# voce
import sys
R=1.12;w=wave.open('vo/A.wav');v0=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;of=float(sys.argv[2])
vo=np.zeros(N)
for a0,a1,s in((.04,1.24,.08),(1.36,4.2,1.33),(4.52,5.95,6.77),(6.08,7.22,8.60),(7.33,8.74,10.65),(8.95,10.24,12.87),(10.36,11.26,15.46),(11.38,13.07,16.65),(13.28,15.3,18.78)):
    # nastro rallentato: voce piu' grave e piu' lenta, senza artefatti
    b0,b1=int((a0+of)*SR),min(len(v0),int((a1+of)*SR));g=v0[b0:b1];z=np.interp(np.arange(int(len(g)*R))/R,np.arange(len(g)),g)
    m=int(.012*SR);z[:m]*=np.linspace(0,1,m);z[-m*3:]*=np.linspace(1,0,m*3);k=int(s*SR);vo[k:k+len(z)]+=z[:N-k]
vo=vo/np.sqrt((vo[np.abs(vo)>.02]**2).mean())*.15
vo=filt(vo,55)+filt(vo,85,220)*.18-filt(vo,5200,9500)*.3
env=np.sqrt(np.maximum(0,filt(vo**2,0,6)))+1e-5;g=np.clip((.13/env)**.22,.75,1.2);vo=vo*g
vo=vo*0+1e-9*np.sin(np.arange(N));env=env*0
duck2=1-.5*np.clip(filt(np.clip(env/.05,0,1),0,3.5),0,1)
music=(mu*.75+fx*.45)*duck2[:,None]
def verb(x,d,k0,lo,hi,seed):
    n=int(d*SR);z=np.random.default_rng(seed).standard_normal((n,2))*np.exp(-T(d)*k0)[:n,None];out=np.zeros((N,2))
    for c in(0,1):
        ir=filt(z[:,c],lo,hi);L=N+n;out[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:N]
    return out/np.abs(out).max()
V=np.stack([vo,vo],1);x=music+verb(music,1.2,5,250,5000,3)*.12+V*1.75+verb(V,.55,11,180,3800,4)*.10
0 and print('voce rms',np.sqrt((vo[np.abs(vo)>.01]**2).mean())*1.75,'musica sotto voce',np.sqrt((music[env>.04]**2).mean()))
x=np.tanh(x*1.05);n=int(.45*SR);x[-n:]*=np.linspace(1,0,n)[:,None];x*=.89/np.abs(x).max()
with wave.open('a8%s.wav'%sys.argv[1],'wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
