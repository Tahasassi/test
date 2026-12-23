import json,wave,subprocess,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;T=json.load(open('app6/pub/timeline.json'));N=int(T['total']*SR);exec(h)
room='aecho=0.8:0.5:23|41|67:0.22|0.14|0.08'
bed('mkt',0,T['D'],.045,0,.05,.012); bed('mkt2',1.15,T['D'],.045,1,.03,.012); bed('mkt',T['B'],T['C'],.05,4,.4,.4); bed('crowd',T['B'],T['D'],.035,2,.5,.012)
hit('slam2',T['D'],.22,room+',lowpass=f=4000'); bed('vuoto',T['D']+.15,T['E']+.2,.008,1,.5,.3)
bed('city',T['E'],T['F'],.008,1,.3,.2)
SW=[0]+[1.15,1.75,2.25,2.7]
for i in range(4): bed(['mkt','mkt2'][i%2],T['F']+SW[i]+.06,T['F']+SW[i+1]+.05,.075,1.5+i*1.3,.02,.03)
K=ld('keys','highpass=f=120,lowpass=f=4000')
for a in SW[1:]: c=K[int(.158*SR):int(.25*SR)];put(c/np.abs(c).max(),T['F']+a,.16,.002,.03)
hit('shut',T['G']+.93,.3,'lowpass=f=8000',0,.6); bed('hall',T['G'],T['sassi'],.012,0,.5,.3)
hit('bell',T['H']+.35,.12,'lowpass=f=6500'); hit('steps',T['I']+.05,.16,'lowpass=f=5000',0,1.4)
bed('hall',T['L'],T['total'],.02,2,.3,.9)
x=out/np.abs(out).max()*.8;h2=wave.open('mix6.wav','wb');h2.setnchannels(2);h2.setsampwidth(2);h2.setframerate(SR);h2.writeframes((x*32767).astype(np.int16).tobytes());h2.close()
