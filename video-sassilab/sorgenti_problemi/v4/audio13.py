import numpy as np,json,subprocess,wave
SR=48000;T=json.load(open('app12/pub/timeline.json'));N=int(T['total']*SR)
C=dict(posto=0,cerco=2.4,insta=6.24,post=7.52,chiuso=10.62,altro=12.3,tu=14.98,oppure=17.42,bello=18.8,sassi=22.2);LOST=T['altro']['words'][4]+.32;BOOK=T['bello']['words'][5]+.18
def dec(p,af='anull',inp=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-f','f32le','-ac','2','-ar','48000','-i','-'] if inp is not None else ['-i',p])+['-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],input=inp,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
P={'clock':'sfx/clock.mp3','hall':'sfx/hall.mp3'};ld=lambda n,af='anull':dec(P.get(n,f'sfx/{n}.wav'),af)
out=np.zeros((N,2))
def put(x,t,g,fi=.004,fo=.03):
    x=x.copy();a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];i=int(t*SR);x=x[:max(0,N-i)];out[i:i+len(x)]+=x*g
def bed(n,a,b,rms,off=0,fi=.1,fo=.1,af='highpass=f=70'):
    x=ld(n,af)[int(off*SR):];L=int((b-a)*SR);X=int(.5*SR)
    while len(x)<L:
        y=ld(n,af);k=np.linspace(0,1,X)[:,None];x=np.concatenate([x[:-X],x[-X:]*(1-k)+y[:X]*k,y[X:]])
    x=x[:L];put(x,a,rms/np.sqrt((x**2).mean()),fi,fo)
def hit(n,t,pk,af='anull',s=0,e=None):
    x=ld(n,af)[int(s*SR):None if e is None else int(e*SR)];put(x,t,pk/np.abs(x).max())
vo=np.load('vo/mix3.npy');vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];v=np.repeat((vo/np.abs(vo).max()*.7)[:,None],2,1)
for k,g in dict(tu=2.1,cerco=1.35,chiuso=1.3,oppure=1.3,post=1.2,altro=1.1).items(): v[int((T[k]['start']-.03)*SR):int((T[k]['end']+.03)*SR)]*=g
bed('crowd',0,C['cerco'],.026,0,.05,.08); bed('city',C['cerco'],C['chiuso'],.011,1); bed('crowd',C['chiuso'],C['altro'],.024,2,.04,.04); bed('city',C['altro'],LOST,.011,4)
bed('clock',.0,LOST,.012,0,.02,.01)
hit('keys',2.75,.05,'lowpass=f=5500',.15,1.0)
hit('bell',LOST,.06,'lowpass=f=6000'); bed('city',C['tu']+.1,17.3,.006,3,.3,.3); hit('switch',T['tu']['words'][5]-.05,.07,'lowpass=f=6500')
a=v[int(2.4*SR):int(14.8*SR)]+out[int(2.4*SR):int(14.8*SR)]
rw=dec(None,'asetrate=48000*11,aresample=48000,highpass=f=250,lowpass=f=5000',a[::-1].astype(np.float32).tobytes());put(rw,C['oppure'],.10/np.abs(rw).max()*1.0,.03,.12)
bed('hall',C['bello'],T['total'],.017,0,.25,.9); bed('crowd',C['bello'],C['sassi']+.3,.016,4,.25,.4); hit('bell',BOOK,.08,'lowpass=f=6500')
w=lambda f,x:(lambda h:(h.setnchannels(2),h.setsampwidth(2),h.setframerate(SR),h.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()),h.close()))(wave.open(f,'wb'))
w('mix13.wav',v+out)
for k in C:
    a,b=int(T[k]['start']*SR),int(T[k]['end']*SR);print(k,'voce/ambiente dB',round(20*np.log10(np.sqrt((v[a:b]**2).mean())/(np.sqrt((out[a:b]**2).mean())+1e-6)),1),'voce',round(20*np.log10(np.sqrt((v[a:b]**2).mean())),1))
