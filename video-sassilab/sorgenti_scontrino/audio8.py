import json,wave,subprocess,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;T=json.load(open('app8/pub/timeline.json'));N=int(T['total']*SR);exec(h)
z=np.load('vo/scontrino.npz');sr=int(z['sr']);V=np.zeros((N,2));spans=[]
for i,t in enumerate(T['v']):
    x=z[f'arr_{i}'];x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x);e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same'));r=np.sqrt((x[e>e.max()*.25]**2).mean())
    y=np.repeat((x*.13/r)[:,None],2,1).astype(np.float32);y[:240]*=np.linspace(0,1,240)[:,None];y[-960:]*=np.linspace(1,0,960)[:,None]
    y=dec(None,'highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,aecho=1:1:11|19:0.10|0.06',y.tobytes());k=int(t*SR);y=y[:N-k];y*=.095/np.sqrt((y**2).mean());V[k:k+len(y)]+=y;spans.append((k,k+len(y)))
A=ld('prn','highpass=f=90');B=ld('prn2','highpass=f=90')
def burst(a,b,g,src,off): x=src[int(off*SR):int((off+b-a+.05)*SR)];put(x/np.sqrt((x**2).mean()),a,g,.008,.05)
for a,b,g,src,o in [(.05,.5,.05,A,0),(1.6,2.5,.028,A,.5),(3.3,3.7,.035,B,0),(6.95,7.3,.055,A,3.6),(9.15,9.5,.055,B,2),(10.95,11.3,.055,A,.1),(13.5,13.85,.055,B,3.1),(16.7,17.15,.05,A,3.7),(18.42,18.62,.08,A,.6),(20,20.3,.045,B,4),(20.6,21.3,.022,B,.6),(21.3,23.3,.05,B,0),(23.3,24.4,.016,A,.3)]: burst(a,b,g,src,o)
hit("coin",18.5,.22); hit('tear',T['RIP']-.33,.75,'highpass=f=60',0,1.5); hit('rust',T['RIP']+.55,.16)
bed('hall',0,T['TOT']+.8,.008,0,.05,.25); bed('hall',18.5,T['total'],.008,3,.3,.9)
d=np.sqrt(np.convolve(V[:,0]**2,np.ones(7200)/7200,'same'));bg=out*(1-.5*np.clip(d/.05,0,1))[:,None]
print('voce/ambiente dB',[round(10*np.log10((V[a:b]**2).mean()/((bg[a:b]**2).mean()+1e-9)),1) for a,b in spans])
x=V+bg;x/=max(1,np.abs(x).max()/.95);w=wave.open('mix8.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
