import numpy as np,subprocess,json
sr=22050;p=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v/src.mp4','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
H=220;N=1024;w=np.hanning(N);n=(len(p)-N)//H;S=np.abs(np.fft.rfft(np.stack([p[i*H:i*H+N]*w for i in range(n)]),axis=1));f=np.fft.rfftfreq(N,1/sr);T=(np.arange(n)*H+N/2)/sr
def flux(a,b):
    L=np.log1p(30*S[:,(f>=a)&(f<b)]);d=np.r_[0,np.maximum(np.diff(L,axis=0),0).sum(1)];return d/np.percentile(d,99)
low,voc=flux(30,130),flux(350,3500)
a=low+0*voc;a=a-a.mean();c=np.correlate(a,a,'full')[len(a)-1:];r=sr/H
L=[(60*r/l,c[l]/c[0]) for l in range(int(r*60/180),int(r*60/60))];print('bpm',[(round(b,1),round(v,2)) for b,v in sorted(L,key=lambda x:-x[1])[:8]])
pk=lambda x,th,g:[i for i in range(2,n-2) if x[i]>th and x[i]==x[max(0,i-g):i+g+1].max()]
K=[round(float(T[i]),2) for i in pk(low,.45,9)];V=[(round(float(T[i]),2),round(float(voc[i]),2)) for i in pk(voc,.28,6)]
print('colpi',K);print('voce',[v[0] for v in V])
e=np.sqrt((S[:,(f>350)&(f<3000)]**2).mean(1));json.dump(dict(t=T.round(3).tolist(),e=(e/np.percentile(e,97)).round(3).tolist(),k=K,v=V),open('clip/ritmo.json','w'))
