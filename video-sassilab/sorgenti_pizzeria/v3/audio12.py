import json,wave,subprocess,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;T=json.load(open('app11/pub/timeline.json'));N=int(T['total']*SR);exec(h)
Q=dec('vo/piz.mp3','highpass=f=75');V=np.zeros((N,2));sp=[]
Q2=dec('vo/piz2.mp3','highpass=f=75')
for a,b,t,tp,*o in T['v']:
    y=(Q2 if o else Q)[int(max(0,a-.05)*SR):int((b+.07)*SR)].copy();n=int(.02*SR);y[:n]*=np.linspace(0,1,n)[:,None];y[-n*2:]*=np.linspace(1,0,n*2)[:,None]
    if tp!=1:y=dec(None,f'atempo={tp}',y.astype(np.float32).tobytes())
    e=np.sqrt(np.convolve(y[:,0]**2,np.ones(2400)/2400,'same'));g=.115/np.sqrt((y[e>e.max()*.25]**2).mean());k=int((t-.05)*SR);V[k:k+len(y)]+=y*g;sp.append((k,k+len(y)))
K=ld('keys','highpass=f=120,lowpass=f=5500')
def key(t,a,g): c=K[int((a-.012)*SR):int((a+.08)*SR)];put(c/np.abs(c).max(),t,g,.002,.03)
# full = voices at the tables; empty = only the night outside
bed('crowd',0,T['wipe']+.5,.022,0,.03,.6); bed('night',T['wipe']+.2,T['half']+.5,.014,0,.4,.5); bed('crowd',T['half']+.1,T['ph']+.4,.018,3,.3,.4)
bed('city',T['ph'],T['zoom']+.2,.007,1,.4,.4); bed('night',T['zoom'],T['back']+.1,.012,2,.4,.3)
for i,b in enumerate(T['b']): key(b[0],[.17,.51,.75,1.05,1.31,1.63,1.96,.4,.9][i],.2)
v=ld('vibr2','lowpass=f=5000')
for t in(T['vib'],T['vib']+.8): x=v[int(.05*SR):int(.6*SR)];put(x,t,.2/np.abs(v).max(),.02,.05)
key(T['msg'],.51,.3);key(T['ord'],.51,.3)
for i in range(9): key(T['tr']+.32+i*.078,[.17,.51,.75,1.05,1.31,1.63,1.96,.4,.9][i],.1)
bed('crowd',T['back'],T['diff']+.2,.024,5,.3,.5); bed('hall',T['back'],T['total'],.012,0,.3,.9)
d=np.sqrt(np.convolve(V[:,0]**2,np.ones(9600)/9600,'same'));bg=out*(1-.45*np.clip(d/.05,0,1))[:,None]
print('voce/ambiente dB',[round(float(10*np.log10((V[a:b]**2).mean()/((bg[a:b]**2).mean()+1e-9))),1) for a,b in sp])
x=V+bg;w=wave.open('mix12.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
