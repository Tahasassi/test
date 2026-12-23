import json,random,subprocess,wave,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;T=json.load(open('app5/pub/timeline.json'));N=int(T['total']*SR);exec(h)
room='aecho=0.8:0.5:23|41|67:0.22|0.14|0.08'
K=ld('keys','highpass=f=120,lowpass=f=5500')
def key(t,a,g): c=K[int((a-.012)*SR):int((a+.08)*SR)];put(c/np.abs(c).max(),t,g,.002,.03)
bed('city',0,T['zoom'],.012,1,.1,.3); bed('sciss',.0,T['zoom']+.1,.011,0,.1,.3,'highpass=f=200,lowpass=f=6000,'+room); bed('clock',0,T['run'],.008,0,.05,.05)
for i,b in enumerate(T['b']): key(b[0],[.17,.51,.75,1.05,1.31,1.63,1.96,.4,.9][i],.24)
hit('bell',T['b'][0][0],.09,'lowpass=f=6000'); hit('bell',T['b'][-1][0],.09,'lowpass=f=6000')
v=ld('vibr2','lowpass=f=5000'); 
for t in(T['vib'],T['vib']+.8): x=v[int(.05*SR):int(.6*SR)];put(x,t,.42/np.abs(v).max(),.02,.05)
key(T['msg'],.51,.4)
bed('city',T['msg']+.5,T['back'],.006,3,.5,.2)
bed('hall',T['back'],T['total'],.03,0,.3,.9); bed('sciss',T['back']+.1,T['diff'],.012,2,.2,.3,'highpass=f=200,lowpass=f=6000,'+room)
hit('bell',T['sito']+.1,.12,'lowpass=f=6500')
x=out/np.abs(out).max()*.8;h2=wave.open('mix5.wav','wb');h2.setnchannels(2);h2.setsampwidth(2);h2.setframerate(SR);h2.writeframes((x*32767).astype(np.int16).tobytes());h2.close()
