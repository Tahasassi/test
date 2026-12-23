from tts6 import *
L[6]="Il totale?"
sp=[1.12,1.1,1.1,1.08,1.12,1.14,1.05,1.05,1.08,1.05,1.05]
X=[]
for l,v in zip(L,sp):
    g=s.GenerationConfig();g.sid=8;g.speed=v;g.num_steps=16;g.extra={'lang':'it'};a=T.generate(l,g);x=np.array(a.samples,np.float32);sr=a.sample_rate
    n=int(.02*sr);e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]);on=np.where(e>.012*1)[0];x=x[max(0,on[0]-2)*n:(on[-1]+4)*n];e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)])
    q=[];k=0
    while k<len(e):
        if e[k]<.012:
            j=k
            while j<len(e) and e[j]<.012:j+=1
            if j-k>=6 and k>0 and j<len(e):q.append((round(k*.02,2),round(j*.02,2)))
            k=j
        else:k+=1
    X.append(x);print(l,round(len(x)/sr,2),q)
np.savez('vo/scontrino.npz',*X,sr=sr)
