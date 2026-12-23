import json,wave,subprocess,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;T=json.load(open('app7/pub/timeline.json'));N=int(T['total']*SR);exec(h)
X=dec('vo/urlare.mp3');V=np.zeros((N,2));O=[0,3.053,7.44,10.92,14.72,17.44,21.04,22.36]
# turn, from, to, time in the video, target level
Q=[(0,.03,2.85,.06,.13),(1,.05,.85,2.90,.14),(1,1.0,2.0,3.64,.14),(1,2.1,3.15,4.50,.14),(1,3.18,4.15,5.42,.15),(2,.02,2.28,6.2,.13),(2,2.55,3.48,8.45,.13),(3,.4,2.0,9.7,.11),(3,2.33,3.7,11.72,.13),(4,.27,1.62,13.68,.13),(4,1.8,2.72,15.72,.13),(5,.4,2.3,17.68,.13),(5,2.5,3.6,19.78,.13),(6,.08,1.32,22.48,.13),(7,.28,1.22,24.28,.13),(7,1.24,2.35,25.22,.13),(7,2.36,3.5,26.32,.13)]
for i,a,b,t,g in Q:
    y=X[int((O[i]+a)*SR):int((O[i]+b)*SR)].copy();e=np.sqrt(np.convolve(y[:,0]**2,np.ones(2400)/2400,'same'));r=np.sqrt((y[e>e.max()*.25]**2).mean());n=480;y[:n]*=np.linspace(0,1,n)[:,None];y[-n*3:]*=np.linspace(1,0,n*3)[:,None];k=int(t*SR);y*=(1+1.2*np.clip((np.arange(len(y))/SR-.6)/.06,0,1))[:,None] if t==5.42 else (1+1.2*np.clip((np.arange(len(y))/SR-1.96)/.05,0,1))[:,None] if t==6.2 else 1;V[k:k+len(y)]+=y*g/r
room='aecho=0.8:0.5:23|41|67:0.22|0.14|0.08'
bed('mkt',0,T['D'],.03,0,.05,.012); bed('mkt2',T['B'],T['D'],.022,1,.1,.012); bed('crowd',T['B'],T['D'],.02,2,.5,.012)
hit('slam2',T['D'],.16,room+',lowpass=f=4000'); bed('vuoto',T['D']+.15,T['E']+.2,.006,1,.5,.3); bed('city',T['E'],T['F'],.007,1,.3,.2)
SW=[0,1.5,2.0,2.45,3.0]
for i in range(4): bed(['mkt','mkt2'][i%2],T['F']+SW[i]+.06,T['F']+SW[i+1]+.05,[.02,.05,.04,.03][i],1.5+i*1.3,.02,.03)
K=ld('keys','highpass=f=120,lowpass=f=4000')
for a in SW[1:]: c=K[int(.158*SR):int(.25*SR)];put(c/np.abs(c).max(),T['F']+a,.12,.002,.03)
hit('shut',T['G']+1.48,.18,'lowpass=f=8000',0,.6); bed('hall',T['G'],T['L'],.011,0,.5,.3)
hit('bell',T['I']+.05,.13,'lowpass=f=6500'); hit('steps',T['I']+.1,.14,'lowpass=f=5000',0,1.1); bed('hall',T['L'],T['total'],.013,2,.3,.9)
duck=np.sqrt(np.convolve(V[:,0]**2,np.ones(9600)/9600,'same'));duck=1-.45*np.clip(duck/.05,0,1);bg=out*duck[:,None]
for i,a,b,t,g in Q: k=slice(int(t*SR),int((t+b-a)*SR));print(i,round(t,2),'voce/ambiente dB',round(10*np.log10((V[k]**2).mean()/((bg[k]**2).mean()+1e-9)),1))
x=V+bg;x/=max(1,np.abs(x).max()/.95);h2=wave.open('mix7.wav','wb');h2.setnchannels(2);h2.setsampwidth(2);h2.setframerate(SR);h2.writeframes((x*32767).astype(np.int16).tobytes());h2.close()
