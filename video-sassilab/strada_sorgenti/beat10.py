src=open('aud8.py').read();src=src[:src.index('W=lambda')].replace('D=23.6;','D=21.8;');src=src.split('def put(b,t,x,g=1,pan=0):_put')[0].replace('_put=put','')
exec(src)
E8=60/102.5/2;O=.13;S16=E8/2
def at(e8,s=0,sw=.018):return O+e8*E8+s*S16+(sw if s%2 else 0)      # swing leggero
dr=np.zeros((N,2));ba=np.zeros((N,2));le=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def snare():t=T(.22);return np.sin(2*np.pi*(185*t+30*(1-np.exp(-t*50))/50))*np.exp(-t*26)*.7+filt(nz(.22),1200,9500)*np.exp(-t*24)*.75
def k2():t=T(.3);return np.tanh(1.6*(np.sin(2*np.pi*(52*t+130*(1-np.exp(-t*38))/38))*np.exp(-t*11)+.25*filt(nz(.3),1500,6000)*np.exp(-t*220)))
def snap():t=T(.12);return filt(nz(.12),1300,4200)*(np.exp(-t*60)+.4*np.exp(-((t-.009)*500)**2))
def bass(m,d):
    t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*h*t)/h**1.3*np.exp(-t*h*1.6) for h in range(1,7));y=np.tanh(2.6*x);y=y-.45*filt(y,0,110)+.5*filt(y,350,2200);return y*.7*np.minimum(1,t/.004)*np.minimum(1,(t[-1]-t)/.025)
def pluck(m,d=.5):   # clavicembalo giocattolo
    t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*h*t*(1+.0002*h*h))*np.exp(-t*(6+h*2.2))/h**.75 for h in range(1,11) if f*h<11000)*np.minimum(1,t/.0015)*np.minimum(1,(t[-1]-t)/.03)
def stab(ch,d=.5):
    t=T(d);return sum(saw(hz(m),d,2600,.004) for m in ch)[:len(t)]*np.exp(-t*7)/3
A=((0,74),(2,73),(4,74),(7,77),(8,76),(10,74),(12,69),(14,70));B=((0,67),(2,70),(4,69),(7,68),(8,69),(11,73),(12,76),(14,73))
Ab=((0,38),(3,38),(6,45),(8,41),(11,40),(14,37));Bb=((0,43),(3,43),(6,46),(8,45),(11,45),(14,33))
HIT={13,23,37,54,66};mute=[(12,13),(22,23),(36,37),(52.5,54),(65,66)]
def on(p):return not any(a<=p<b-1e-6 for a,b in mute)
def full(t):return 3.9<=t<7.4 or 10.9<=t<12.1 or 15.8<=t<20.9
def soft(t):return 7.4<=t<10.9 or 14.45<=t<15.8
for bar in range(-2,9):
    s0=13+bar*8-(8 if 0 else 0);L,Bn=(A,Ab) if bar%2==0 else (B,Bb)
    for s in range(16):
        p=s0+s/2;t=at(s0,s)
        if p<0 or t>20.9 or not on(p):continue
        fu,so=full(t),soft(t)
        if fu or so:
            if s in((0,6,10) if bar%2==0 else (0,3,10,14)) and (fu or s==0):put(dr,t,k2(),.95)
            if s in(4,12):put(dr,t,snare(),.62 if fu else .4,.04);put(dr,t+.004,clap(),.4 if fu else .2,-.1)
            if s%2==0 or (s in(7,15) and fu):put(dr,t,hat(.035 if s%4 else .05),.55 if s%4 else .75,.3)
        elif s in(4,12):put(dr,t,snap(),.7,.15)
        for q,m in Bn:
            if q==s:
                if fu or so:put(ba,t,bass(m,.24 if q not in(8,) else .3),.42)
                elif t>12:put(ba,t,bass(m,.18),.2)
        for q,m in L:
            if q==s:put(le,t,pluck(m),.17 if fu else .2,-.22);fu and put(le,t,pluck(m+12,.3),.05,.35)
for h in HIT:
    t=at(h);put(dr,t,impact(.8),.3);put(dr,t,k2(),.7);put(le,t,stab((50,57,62,65)),.3);put(dr,t,clap(),.5)
# rullata prima dei colpi grandi, forbici come percussione, chiusura
for h in(37,54):
    for i in range(4):put(dr,at(h)-(4-i)*S16*.5-.29,snare(),.16+.07*i)
for i in range(5):put(fx,8.61+i*.315,snip(),.85,.15)
put(fx,9.96,paper(.7),.7);put(fx,4.4,whoosh(.5,.85),.4);put(fx,14.0,whoosh(.5,.85),.5);put(fx,7.0,whoosh(.55,.6),.35)
t=at(71);put(dr,t,k2(),.9);put(dr,t,snare(),.6);put(le,t,stab((38,50,57,62),.7),.35);put(ba,t,bass(38,.7),.4)
for i,m in enumerate((62,69,74)):put(le,t+.02*i,bell(hz(m+12),1.1),.12,(i-1)*.4)
def room(x,g,sd):
    n=int(.5*SR);z=np.random.default_rng(sd).standard_normal((n,2))*np.exp(-np.arange(n)/SR*11)[:,None];o=np.zeros_like(x);L=N+n
    for c in(0,1):o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(filt(z[:,c],300,6000),L),L)[:N]
    return o/np.abs(o).max()*g
dr=np.stack([dr[:,c]+.9*filt(dr[:,c],1500,14000) for c in(0,1)],1);le=np.stack([le[:,c]+.5*filt(le[:,c],1800,9000) for c in(0,1)],1)
put(fx,0,whoosh(.75,.4),.6);put(le,at(0),pluck(62,.8),.22);put(le,at(0),pluck(50,.9),.25)
x=dr*.8+ba*.62+le*2.1+fx*.7;x+=room(le+fx*.4,.10,1)+room(dr,.05,2)
print('livelli',[round(float(np.sqrt((b**2).mean())),3) for b in(dr*.8,ba*.62,le*2.1,fx*.7)])
x/=np.abs(x).max();x=np.tanh(x*2.1);n=int(.3*SR);x[-n:]*=np.linspace(1,0,n)[:,None];x*=.88/np.abs(x).max()
print('hit',[round(at(h),3) for h in sorted(HIT)],'fine',round(at(71),2),'nan',np.isnan(x).any())
with wave.open('a10.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
