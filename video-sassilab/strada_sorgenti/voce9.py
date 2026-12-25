import numpy as np,wave
SR=44100;D=21.8;N=int(SR*D);K=1/.964
v=np.fromfile('vo/Ap.raw','<f4').astype(float);print('rapporto durata',len(v)/SR/15.05)
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
def ltas(x,n=4096):
    return np.mean([np.abs(np.fft.rfft(x[k:k+n]*np.hanning(n)))**2 for k in range(0,len(x)-n,n//2)],0)
# tono: avvicinato al riferimento, solo a bande larghe e senza esagerare
r=rd('ref/a.wav');r=np.concatenate([r[int(a*SR):int(b*SR)] for a,b in((3.07,4.6),(6.2,6.95),(8.1,9.2))])
fr=np.fft.rfftfreq(4096,1/SR);c=np.array([85,170,350,700,1400,2800,5200,9000]);A,B=ltas(v),ltas(r)
def band(S):return np.array([10*np.log10(S[(fr>f/1.4)&(fr<f*1.4)].mean()) for f in c])
d=band(B)-band(A);d-=d[1:4].mean();lim=np.array([3,2,2,2.5,2.5,4.5,2.5,4.5]);g=np.clip(d*.7,-lim,lim);print('correzione dB',dict(zip(c.tolist(),g.round(1).tolist())))
L=len(v)+SR;F=np.fft.rfftfreq(L,1/SR);G=np.interp(np.log(np.maximum(F,20)),np.log(c),g);H=10**(G/20)*(1/(1+(58/np.maximum(F,1))**6))**.5*(1/(1+(F/16500)**8))**.5
v=np.fft.irfft(np.fft.rfft(v,L)*H,L)[:len(v)]
def env(x,fc):
    a=np.abs(x);L=len(x)*2;f=np.fft.rfftfreq(L,1/SR);return np.maximum(np.fft.irfft(np.fft.rfft(a,L)*np.exp(-(f/fc)**2),L)[:len(x)],1e-6)
# de-esser
L=len(v)*2;f=np.fft.rfftfreq(L,1/SR);s=np.fft.irfft(np.fft.rfft(v,L)*(1/(1+np.exp(-(f-5200)/250))),L)[:len(v)];q=env(s,40)/env(v,12);v=v-s*(1-np.minimum(1,.42/np.maximum(q,.01)))
v/=np.sqrt((v[np.abs(v)>.02]**2).mean());e=env(v,9);v*=np.clip((.8/e)**.28,.72,1.35)
out=np.zeros(N)
P=((.04,1.20,.08,.2),(1.96,4.2,2.0,3.70),(4.52,5.95,6.77,5.2),(6.08,7.22,8.60,6.2),(7.33,8.74,10.65,8.23),(8.95,10.24,12.87,9.47),(10.36,11.26,15.46,10.4),(11.38,13.07,16.65,11.6),(13.28,15.05,18.78,14.8))
for a,b,s0,kw in P:
    s0+=(kw-a)*(1.12-K)-(20/30 if s0>6 else 0)-(10/30 if s0>15 else 0);x=v[int(a*K*SR):int(b*K*SR)].copy();m=int(.01*SR);x[:m]*=np.linspace(0,1,m);x[-4*m:]*=np.cos(np.linspace(0,np.pi/2,4*m))**2
    k=int(s0*SR);out[k:k+len(x)]+=x[:N-k]
# limitatore morbido
out=out/np.abs(out).max()*1.5;out=np.tanh(out*.9)/np.tanh(1.35);out*=.8/np.abs(out).max()
with wave.open('a9.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
b=[(60,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,7000),(7000,12000)]
S=ltas(out);n=S[(fr>250)&(fr<1000)].sum();print('tono finale',[round(10*np.log10(S[(fr>=x)&(fr<y)].sum()/n),1) for x,y in b])
z=[np.sqrt((out[i:i+441]**2).mean()) for i in range(0,N-441,441)];print('silenzio tra le frasi',min(z),'attivo %',np.mean(np.array(z)>.01).round(2))
