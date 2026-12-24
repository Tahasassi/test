import numpy as np,wave
SR=44100;D=21;N=SR*D;rng=np.random.default_rng(3);mu=np.zeros((N,2));fx=np.zeros((N,2));duck=np.ones(N)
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
CH={'Am':(33,[57,60,64,69]),'F':(29,[57,60,65,69]),'C':(36,[55,60,64,67]),'G':(31,[55,59,62,67])}
bars=[(2,'Am'),(4,'F'),(6,'Am'),(8,'F'),(12,'Am'),(14,'F'),(16.3,'C')]
def drum(a,b,full):
    t=a
    while t<b-.01:
        put(mu,t,kick(),.85);i=int(t*SR);n=int(.22*SR);duck[i:i+n]=np.minimum(duck[i:i+n],np.linspace(.25,1,n)[:N-i])
        put(mu,t+.25,hat(),.5,.2)
        if full:
            for q in(.125,.375):put(mu,t+q,hat(.03),.28,-.3)
            if round((t-a)/.5)%2==1:put(mu,t,clap(),.75)
        t+=.5
# intro
t=T(2);put(mu,0,np.sin(2*np.pi*55*t)*.16*np.minimum(1,t/.05)*np.minimum(1,(2-t)/.02)+filt(nz(2),80,500)*.05)
put(fx,0,impact(1.2),.45);put(fx,.95,impact(.8),.4)
for q in(.55,.62,1.1):put(fx,q,filt(nz(.05),2500,6000)*np.exp(-T(.05)*50),.18)
bs=np.zeros((N,2));pad=np.zeros((N,2))
for s,c in bars:
    e={2:4,4:6,6:8,8:10,12:14,14:16.3,16.3:17.95}[s];r,ch=CH[c];d=e-s
    for m in ch:put(pad,s,saw(hz(m),d,900,.05),.085,(m%5-2)/4)
    st=s;k=0
    while st<e-.05:
        if [1,0,1,1,0,1,1,0][k%8]:put(bs,st,saw(hz(r+(12 if k%8==5 else 0)),.23,500 if s<6 else 850,.004,3),.42)
        if s!=8 or 1:put(pad,st,saw(hz(ch[(k*3)%4]+12),.2,2600,.003,14),.17,.5*(-1)**k)
        st+=.25;k+=1
drum(2,5.9,False);drum(6,9.9,True);drum(12,16.2,True);drum(16.5,17.9,False)
for x,g in((bs,1),(pad,1)):mu+=x*duck[:,None]*g
# effetti
F=lambda t,x,g=1,p=0:put(fx,t,x,g,p)
F(1.35,whoosh(.66,.95),.9);F(2,impact(),1);F(2,glass(),.9);F(2.35,whoosh(.6),.6)
for i,q in enumerate(np.linspace(2.6,3.0,9)):F(q,click(),.22,(i%3-1)*.6)
F(3.7,whoosh(.7,.8),.35);F(4.5,click(),1);F(4.55,bell(880,.9),.35);F(4.68,bell(1318,1.2),.35);F(4.75,whoosh(.5),.3);F(5.25,whoosh(.78,.95),.9)
for q in(6,6.5,7,7.5):F(q,impact(.5),.5);F(q-.12,whoosh(.16,.8),.4)
F(7.06,whoosh(.35),.5);F(8,whoosh(.5,.3),.6)
for i in range(6):F(8.25+i*.25,click(),.35,(i%2-.5))
F(9.5,whoosh(.5,.97),.9);F(10,impact(1.8),.8)
def heart(t0,g):
    for o,a in((0,1),(.17,.7)):t=T(.25);F(t0+o,np.sin(2*np.pi*52*t)*np.exp(-t*14),g*a)
heart(10.4,.7);heart(11.2,.8);F(11.2,riser(.8),.8)
t=T(.7);F(11.2,np.sign(np.sin(2*np.pi*(700+900*t/.7)*t))*.05*(np.sin(2*np.pi*22*t)>0),.8)
F(12,impact(2.2),1.15);F(12.05,whoosh(1.25,.45),.7);F(13.15,bell(1760,1.4),.3)
for i,q in enumerate((14,14.5,15)):F(q-.1,whoosh(.25,.5),.5,(i-1)*.6);F(q,impact(.4),.45)
F(15.5,whoosh(.82,.97),1);F(16.3,impact(1.2),.7);F(16.35,bell(1046,1.8),.4,.2);F(16.5,bell(1318,1.8),.4,-.2);F(16.65,bell(1568,1.8),.3)
F(17.3,whoosh(.66,.97),1);F(17.95,impact(1.8),1);F(18.42,click(),1.1)
for m in(48,55,64,72,76):F(17.98,saw(hz(m),2.4,1500,.01,1.5),.16,(m%3-1)*.5)
F(18.5,bell(1046,2),.3);F(18.9,click(),.8);F(20.6,filt(nz(.08),400,3000)*np.exp(-T(.08)*60),.5)
x=mu*.62+fx*.62
# piccola coda di riverbero
ir=np.zeros((int(.9*SR),2));k=np.exp(-T(.9)*6)
for c in(0,1):
    ir[:,c]=filt(nz(.9),300,5000)*k;L=N+len(ir);w=np.fft.irfft(np.fft.rfft((fx*.6+pad*.35)[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:N];x[:,c]+=w/np.abs(w).max()*.16
x=np.tanh(x*1.15);x[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None];x*=.89/np.abs(x).max()
with wave.open('a.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
