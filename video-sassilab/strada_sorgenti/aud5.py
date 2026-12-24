import numpy as np,wave
SR=44100;D=19.05;N=int(SR*D);rng=np.random.default_rng(3);mu=np.zeros((N,2));fx=np.zeros((N,2));duck=np.ones(N)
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
def drum(a,b,full):
    t=a
    while t<b-.01:
        put(mu,t,kick(),.85);i=int(t*SR);n=int(.22*SR);duck[i:i+n]=np.minimum(duck[i:i+n],np.linspace(.25,1,n)[:N-i])
        put(mu,t+.25,hat(),.5,.2)
        if full:
            for q in(.125,.375):put(mu,t+q,hat(.03),.28,-.3)
            if round((t-a)/.5)%2==1:put(mu,t,clap(),.75)
        t+=.5

F=lambda t,x,g=1,p=0:put(fx,t,x,g,p)
def snip():
    t=T(.16);return filt(nz(.16),2500,12000)*(np.exp(-t*60)+.8*np.exp(-((t-.09)*90)**2))*.7+np.sin(2*np.pi*3900*t)*np.exp(-t*45)*.18
def paper(d=.5):
    t=T(d);return filt(nz(d),700,9000)*(.35+.65*np.abs(filt(nz(d),0,40))*8)*np.sin(np.pi*t/d)**.6*.45
def tick():return filt(nz(.05),1800,7000)*np.exp(-T(.05)*70)*.6
_put=put
def put(b,t,x,g=1,pan=0):_put(b,t+(.95 if t>=7 else 0),x,g,pan)
CH={'Am':(33,[57,60,64]),'F':(29,[57,60,65]),'D':(26,[57,62,65]),'E':(28,[56,59,64]),'C':(36,[55,60,64])}
bs=np.zeros((N,2));pad=np.zeros((N,2))
for s,e,c in((1.5,3.05,'Am'),(3.05,4.55,'F'),(4.55,6.15,'C'),(6.15,8.02,'D'),(8.02,9.05,'Am'),(9.05,10.1,'F'),(10.1,11,'D'),(11,12.45,'Am'),(12.45,14.05,'F'),(14.05,15.95,'D'),(15.95,18.1,'C')):
    r,ch=CH[c]
    for m in ch:put(pad,s,saw(hz(m),e-s,900,.04),.1,(m%5-2)/4)
    st=s;k=0
    while st<e-.05:
        if [1,0,1,1,0,1,1,0][k%8]:put(bs,st,saw(hz(r+(12 if k%8==5 else 0)),.23,650,.004,3),.42)
        st+=.25;k+=1
drum(1.5,6.9,True);drum(8.02,10.0,True);drum(11,12.0,True);drum(12.45,17.5,True)
t=T(1.5);put(mu,0,np.sin(2*np.pi*55*t)*.2*np.minimum(1,(1.5-t)/.02))
for x,g in((bs,1),(pad,1)):mu+=x*duck[:,None]*g
F(0,whoosh(.75,.35),1);F(.42,impact(1.1),.6);F(1.0,whoosh(.5,.85),.6)
for z in(.25,.75,.95,1.17,3.2,10.28,10.58,12.62,14.2,16.4,16.62):F(z,tick(),.7)
F(1.5,impact(),1)
for i in range(3):F(1.75+i*.17,click(),.7,(i-1)*.5)
for z in(6.15,):F(z-.42,whoosh(.62,.68),.95)
for i in range(4):
    z=3.97+i*.3;F(z-.4,whoosh(.42,.9),.35,(-1)**i*.5);F(z,impact(.4),.75);F(z,click(),.9,(-1)**i*.4);F(z+.02,bell([392,494,587,784][i],.6),.22)
F(5.25,impact(1),.95);F(6.25,whoosh(.5),.4)
def G(t,x,g=1,p=0):_put(fx,t,x,g,p)
for i in range(5):
    z=6.68+i*.315;G(z+(.13 if i else .05),paper(.2),.35);G(z+(.15 if i else .08),snip(),.7);G(z+.27,snip(),1.25,.1);G(z+.28,click(),.4)
G(6.7,riser(1.6),.35);G(8.3,paper(.75),1.2);G(8.35,whoosh(.55,.5),.6)
t=T(2.0);_put(mu,6.95,np.sin(2*np.pi*55*t)*.2*np.minimum(1,t/.1)*np.minimum(1,(2.0-t)/.05));F(8.02,impact(1.4),1);F(8.02,click(),.8)
F(1.9,paper(.4),.5);F(2.35,riser(.7),.8);F(2.7,whoosh(.4,.92),.9);F(3.05,impact(1.2),.9)
for i in range(4):F(5.5+i*.06,tick(),1,(i-1.5)*.5)
F(5.45,whoosh(.4,.5),.6)
F(9.65,whoosh(.6,.45),.8);F(10.2,paper(.25),.6);F(10.22,tick(),1);F(10.72,whoosh(.3,.9),.6);F(10.8,paper(.25),.4)
F(13.3,whoosh(.55,.4),.9);F(13.8,impact(.6),.8);F(13.8,whoosh(.28,.92),.8);F(14.05,impact(1.2),.9)
F(11,impact(1),.95);F(11.55,riser(.9),.8);F(12.05,whoosh(.5,.85),.8);F(12.45,impact(2),1.1);F(12.87,impact(.6),.6)
F(14.5,impact(.6),.5)
for i in range(3):F(14.85+i*.35,impact(.35),.55);F(14.85+i*.35,bell([784,988,1318][i],1),.3,(i-1)*.4)
F(15.85,paper(.45),.8);F(16.02,impact(1.4),.9);F(16.1,bell(1046,1.9),.35)
x=mu*.6+fx*.62
# piccola coda di riverbero
ir=np.zeros((int(.9*SR),2));k=np.exp(-T(.9)*6)
for c in(0,1):
    ir[:,c]=filt(nz(.9),300,5000)*k;L=N+len(ir);w=np.fft.irfft(np.fft.rfft((fx*.6+pad*.35)[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:N];x[:,c]+=w/np.abs(w).max()*.16
x=np.tanh(x*1.15);x[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None];x*=.89/np.abs(x).max()
with wave.open('a.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
