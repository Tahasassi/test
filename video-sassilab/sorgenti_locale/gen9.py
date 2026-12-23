from tts6 import *
import sys
LL=["Hai acceso le luci.","Hai apparecchiato.","È tutto pronto.","Ma là fuori... nessuno sa che esisti.","Fatti trovare."]
for sid in(1,2,4):
    X=[]
    for l,v in zip(LL,(.98,1,.98,.98,.96)):
        g=s.GenerationConfig();g.sid=sid;g.speed=v;g.num_steps=20;g.extra={'lang':'it'};a=T.generate(l,g);x=np.array(a.samples,np.float32);sr=a.sample_rate
        n=int(.02*sr);e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]);on=np.where(e>.01)[0];X.append(x[max(0,on[0]-2)*n:(on[-1]+5)*n])
    np.savez(f'tts/q{sid}.npz',*X,sr=sr);print(sid,[round(len(x)/sr,2) for x in X])
