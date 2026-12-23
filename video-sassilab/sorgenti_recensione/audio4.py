import re,json,random
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
import numpy as np,subprocess,wave
SR=48000;T=json.load(open('app4/pub/timeline.json'));N=int(T['total']*SR);exec(h);random.seed(2)
K=ld('keys','highpass=f=120,lowpass=f=6500');at=[.17,.4,.51,.57,.64,.75,.83,.9,1.05,1.21,1.31,1.5,1.63,1.77,1.96,2.12]
cl=[K[int((a-.012)*SR):int((a+.075)*SR)] for a in at];cl=[c/np.abs(c).max() for c in cl]
def key(t,g): put(random.choice(cl),t,g*random.uniform(.6,1),.002,.03)
prev=''
for t,x in T['a']: key(t,.2 if x[-1]!=' ' else .26)
for t,x in T['d']: key(t,.17)
for t,x in T['b']: key(t,.18)
key(T['dele'],.32); key(T['ok'],.34)
bed('crowd',0,T['off'],.026,0,.05,.05)
room='aecho=0.8:0.5:23|41|67:0.22|0.14|0.08'
hit('switch2',T['off'],.3,room,0,.2)
bed('city',T['man'],T['on'],.013,3,.5,.1)
bed('crowd',T['on'],T['sassi']+.1,.045,1,.06,.4); hit('bell',T['ok']+.22,.12,'lowpass=f=6500')
bed('hall',T['sassi'],T['total'],.022,0,.3,.9)
x=out;h2=wave.open('mix4.wav','wb');h2.setnchannels(2);h2.setsampwidth(2);h2.setframerate(SR);x=x/np.abs(x).max()*.8;h2.writeframes((x*32767).astype(np.int16).tobytes());h2.close()
