import numpy as np, json, wave
SR=48000; T=json.load(open('app/pub/timeline.json')); N=int(T['total']*SR); rng=np.random.default_rng(3)
fx=np.zeros((N,2)); mu=np.zeros((N,2)); ids=[k for k in T if k!='total']; cut={k:max(0,T[k]['start']-(.22 if k=='sito' else .07)) for k in ids}; W=lambda n,i:T[n]['words'][i]
def filt(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4));return np.fft.irfft(X,len(x))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*(1-max(0,pan)); b[i:i+len(x),1]+=x*g*(1+min(0,pan))
tt=lambda d:np.arange(int(d*SR))/SR
def whoosh(d=.42,hi=6000):
    t=tt(d);n=rng.normal(size=len(t));e=np.exp(-((t-d*.55)/(d*.2))**2);a=filt(n,250,1400);b=filt(n,1200,hi);k=t/d;return (a*(1-k)+b*k*1.2)*e*.9
def boom(d=1.5,f=44):
    t=tt(d);return np.tanh(1.6*np.sin(2*np.pi*(f*t+38*.05*(1-np.exp(-t/.05))))*np.exp(-t/.42))*.8+filt(rng.normal(size=len(t)),60,900)*np.exp(-t/.03)*.6
def click(f=2400,d=.03): t=tt(.08);return (np.sin(2*np.pi*f*t)*.5+filt(rng.normal(size=len(t)),1500,8000))*np.exp(-t/d*3)
def pop(f=520): t=tt(.16);return np.sin(2*np.pi*(f*t+300*t*t*4))*np.exp(-t/.035)
def bell(f,d=2.2): t=tt(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t/(d*.3/m**.6)) for m,a in((1,.6),(2.01,.25),(3.02,.12),(5.4,.05)))
for n in ids[1:]: 
    if n not in('vede',): add(fx,whoosh(),cut[n]-.24,.34,rng.uniform(-.4,.4))
# shutter
sl=W('vetrina',5); t0=.12; k=0
while True:
    k+=1; q=k/24; 
    if q>=1: break
    add(fx,click(900+rng.uniform(-200,200),.03),t0+(sl-t0)*q**(1/1.5),.2)
t=tt(sl-.1); add(fx,filt(rng.normal(size=len(t)),180,2400)*(.3+.7*(t/t[-1])**2)*(1+.6*np.sin(2*np.pi*31*t)),.12,.16)
t=tt(.9); add(fx,sum(np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d in((187,.12),(431,.09),(963,.07),(1710,.04)))*.35+filt(rng.normal(size=len(t)),200,5000)*np.exp(-t/.05),sl,.55); add(fx,boom(),sl,.75)
for i in range(4): add(fx,pop(620+60*i),cut['telefono']+.15+i*.36,.26,.2)
add(fx,boom(1.2,50),W('telefono',5),.5)
for i in range(15): add(fx,click(3000+rng.uniform(-500,500),.015),cut['cercano']+.1+.05*i,.13)
add(fx,boom(1.2,46),W('cercano',3),.55)
t=tt(1.0); add(fx,np.sin(2*np.pi*(260*t-90*t*t))*np.exp(-t/.3)*(1+.4*np.sin(2*np.pi*13*t)),W('profilo',4),.13)
for i in range(5): t=tt(.2); add(fx,filt(rng.normal(size=len(t)),500,2500)*np.exp(-t/.03)+np.sin(2*np.pi*240*t)*np.exp(-t/.05)*.5,cut['chiuso']+.12+.43*i,.4*.62**i)
for i in range(16): add(fx,pop(700+i*22),cut['altro']+.3+(i*.618%1)*.38+.5,.09,.3)
t=tt(.3); add(fx,click(1300,.05),cut['vede'],.9); add(fx,boom(2.2,36),cut['vede'],.8)
d=.95; t=tt(d); add(fx,filt(rng.normal(size=len(t)),500,7000)*(t/d)**3,cut['sito']-d,.3)
for a in(.12,.32,.54,.9): add(fx,whoosh(.3,8000),cut['sito']+a-.1,.2,(-1)**int(a*10)*.4)
add(fx,click(1800,.05),W('video',4)-.02,.8); add(fx,click(1100,.05),W('video',4)+.06,.6); add(fx,boom(1,48),W('video',4),.5)
for i in range(4): add(fx,pop(560+70*i),W('sassi',2)+.4+i*.2,.17)
add(fx,bell(880),W('sassi',6)+.2,.16); add(fx,bell(1318.5),W('sassi',6)+.28,.12)
# music: dark drone in D minor, opens to D major-ish lift on the solution
def pad(fs,a,b,g,br):
    d=b-a+.9;t=tt(d);x=np.zeros((len(t),2));env=np.minimum(1,t/.35)*np.minimum(1,np.maximum(0,(d-t)/.9))
    for f in fs:
        for c,dt in((0,.997),(1,1.003)):
            for h in range(1,br): x[:,c]+=np.sin(2*np.pi*f*dt*h*t+rng.uniform(0,6))/h**1.7
    x*=env[:,None]*g; i=int(a*SR); x=x[:N-i]; mu[i:i+len(x)]+=x
c=cut; sil=c['vede']
pad([73.4,110,146.8,174.6],0,c['cercano'],.05,7);pad([58.3,116.5,146.8,174.6],c['cercano'],c['chiuso'],.05,7);pad([49,98,146.8,233.1],c['chiuso'],c['problema'],.05,8);pad([55,110,164.8,220],c['problema'],sil,.045,6)
pad([73.4,146.8,220,293.7,370],c['sito'],c['video'],.055,9);pad([98,146.8,246.9,293.7,392],c['video'],c['sassi'],.055,9);pad([73.4,146.8,220,293.7,370,440],c['sassi'],T['total']-.9,.055,9)
def kick(): t=tt(.35);return np.sin(2*np.pi*(46*t+5*(1-np.exp(-t/.03))))*np.exp(-t/.11)
def hat(): t=tt(.07);return filt(rng.normal(size=len(t)),6000,14000)*np.exp(-t/.014)
b=.5; x=sl+b
while x<sil-.1: add(mu,kick(),x,.33); add(mu,hat(),x+b/2,.07,.3); x+=b
x=c['sito']; i=0; ar=[293.7,440,587.3,740,587.3,440]
while x<T['total']-1.2:
    if i%2==0: add(mu,kick(),x,.5)
    add(mu,hat(),x+.125,.1,.3); add(mu,bell(ar[i%6],.7),x,.055,(-1)**i*.4); x+=b/2; i+=1
vo=np.load('vo/mix.npy'); vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]; vo=filt(vo,75,17000); vo/=max(1e-6,np.abs(vo).max()); vo=np.tanh(vo*1.7)/np.tanh(1.7)*.82
e=np.convolve(np.abs(vo),np.ones(4800)/4800,'same'); duck=1/(1+7*e)
y=vo[:,None]+(mu*.36+fx*.5)*duck[:,None]; f=int(.5*SR); y[-f:]*=np.linspace(1,0,f)[:,None]; y=np.tanh(y*1.05)*.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close();print('ok',N/SR,np.abs(y).max(),np.abs(vo).mean(),np.abs(mu).mean())
