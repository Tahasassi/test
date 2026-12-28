import numpy as np, subprocess, json, os
SR=48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af','atempo=1.05','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
A=[('vetrina',0,2.037551,"La tua vetrina chiude alle otto."),('telefono',2.037551,2.847347,"Il telefono dei tuoi clienti, mai."),('sito',4.884898,2.194286,"Ti serve un sito che li faccia entrare."),('video',7.079184,1.645714,"Un video che li fermi."),('sassi',12.878367,4.127347,"Sassi Lab. Un'attività diversa, un sito diverso.")]
B=[('cercano',0,2.35102,"Ti cercano: nessun sito."),('profilo',2.35102,3.317551,"Aprono il tuo profilo: fermo da due anni."),('chiuso',5.668571,1.645714,"Pensano che hai chiuso."),('altro',7.314286,1.48898,"E vanno da un altro."),('problema',8.803265,2.272653,"Il problema non è il tuo lavoro."),('vede',11.075918,1.724082,"È che nessuno lo vede.")]
clips={}
for f,L in (('vo/a.mp3',A),('vo/b.mp3',B)):
    x=load(f) if os.path.exists(f) and os.path.getsize(f)>1000 else None
    for n,s,d,t in L:
        s/=1.05; d/=1.05
        if x is None: clips[n]=(None,d-.25,t,[]);continue
        y=x[int(s*SR):int((s+d)*SR)]
        w=480; e=np.array([np.sqrt((y[i:i+w]**2).mean()) for i in range(0,len(y)-w,w)]); on=np.where(e>.012)[0]
        a=max(0,on[0]*w-1200); b=min(len(y),(on[-1]+1)*w+3000); y=y[a:b].copy()
        y[:300]*=np.linspace(0,1,300); y[-1500:]*=np.linspace(1,0,1500)
        e=np.array([np.sqrt((y[i:i+w]**2).mean()) for i in range(0,len(y)-w,w)])
        q=[];st=None
        for i,v in enumerate(e):
            if v<.01 and st is None: st=i
            if v>=.01 and st is not None:
                if i-st>=9 and st>5: q.append((st*.01,i*.01))
                st=None
        clips[n]=(y,len(y)/SR,t,q)
order=[('vetrina',.12),('telefono',.16),('cercano',.2),('profilo',.2),('chiuso',.2),('altro',.18),('problema',.38),('vede',.14),('sito',.5),('video',.2),('sassi',.32)]
t=.15; out={}; mix=np.zeros(SR*40,np.float32)
for n,g in order:
    y,d,txt,q=clips[n]
    if n!='vetrina': t+=g
    W=txt.split(); 
    # allocate words, snapping punctuation breaks to the longest pause
    segs=[]; cur=[]
    for w in W:
        cur.append(w)
        if w[-1] in ':,.' and w is not W[-1]: segs.append(cur);cur=[]
    segs.append(cur); br=sorted(sorted(q,key=lambda p:p[0]-p[1])[:len(segs)-1])
    if len(br)<len(segs)-1: segs=[W];br=[]
    edges=[0]+[v for p in br for v in p]+[d]; ws=[]
    for i,sg in enumerate(segs):
        a,b=edges[2*i],edges[2*i+1]; c=np.cumsum([0]+[len(w)+1 for w in sg]); ws+=[round(t+a+(b-a)*k/c[-1],3) for k in c[:-1]]
    out[n]=dict(start=round(t,3),end=round(t+d,3),words=ws,text=W)
    if y is not None: i=int(t*SR); mix[i:i+len(y)]+=y
    t+=d
out['total']=round(t+1.1,2)
json.dump(out,open('app/pub/timeline.json','w'),ensure_ascii=False,indent=0)
np.save('vo/mix.npy',mix[:int(out['total']*SR)])
for k,v in out.items(): print(k,v if k=='total' else (v['start'],v['end'],v['words']))
