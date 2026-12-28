import numpy as np, json, subprocess, wave
SR=48000;T=json.load(open('app/pub/timeline.json'));N=int(T['total']*SR);ids=[k for k in T if k!='total'];c={k:max(0,T[k]['start']-(.22 if k=='sito' else .07)) for k in ids};W=lambda n,i:T[n]['words'][i];c['end']=T['total']
def ld(n,af='anull'):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'sfx/{n}.wav','-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy();return x
out=np.zeros((N,2))
def put(x,t,g,fi=.004,fo=.03):
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None]
    i=int(t*SR);x=x[:max(0,N-i)];out[i:i+len(x)]+=x*g
def bed(n,a,b,rms,off=0,fi=.12,fo=.12,af='highpass=f=70'):
    x=ld(n,af)[int(off*SR):][:int((b-a)*SR)];put(x,a,rms/np.sqrt((x**2).mean()),fi,fo)
def hit(n,t,pk,af='anull',s=0,e=None):
    x=ld(n,af)[int(s*SR):None if e is None else int(e*SR)];put(x,t,pk/np.abs(x).max())
room='aecho=0.8:0.5:23|41|67:0.22|0.14|0.08'
off=W('vetrina',5)+.12
bed('crowd',0,off+.05,.03,fo=.08); bed('city',off,c['cercano'],.02,1)
hit('slam',off-.03,.5,room+',lowpass=f=6500'); hit('shed',off+.25,.12,'lowpass=f=5000',.3,1.2)
hit('keys',c['cercano']+.08,.09,'lowpass=f=5500',.15,1.0)
bed('city',c['cercano'],c['chiuso'],.009,2.5)
hit('slam2',c['chiuso']+.12,.26,room+',lowpass=f=4500'); bed('city',c['chiuso'],c['altro'],.012,.5)
bed('crowd',c['altro'],c['problema'],.03,3); hit('steps',c['altro']+.1,.2,'lowpass=f=5000',0,1.5)
bed('city',c['problema'],c['vede'],.03,3,.15,.02); hit('switch2',c['vede'],.32,room,0,.2)
# silence under "nessuno lo vede"; the shop fills up again on the solution
bed('crowd',c['sito'],c['video'],.034,1,.5,.15); hit('bell',W('sito',7)-.05,.09,'lowpass=f=6000,'+room)
bed('crowd',c['video'],W('video',4),.026,4,.1,.02); bed('crowd',c['sassi'],T['total'],.02,5,.4,1.0)
vo=np.load('vo/mix.npy');vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
w=lambda f,x:(lambda h:(h.setnchannels(2),h.setsampwidth(2),h.setframerate(SR),h.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()),h.close()))(wave.open(f,'wb'))
v=np.repeat((vo/np.abs(vo).max()*.7)[:,None],2,1); w('mix2.wav',v+out); w('amb.wav',out)
for k in ids: a,b=int(T[k]['start']*SR),int(T[k]['end']*SR);print(k,'voce/ambiente dB',round(20*np.log10(np.sqrt((v[a:b]**2).mean())/(np.sqrt((out[a:b]**2).mean())+1e-6)),1))
