import numpy as np,subprocess,json
SR=48000
def load(p,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
TR=[('posto',0,2.434,"Stasera proviamo quel posto all'angolo?"),('cerco',2.434,3.886,"Aspetta, lo cerco... mh, non ha neanche un sito."),('insta',6.32,1.28,"Guarda su Instagram!"),('post',7.6,3.12,"Ultimo post... due anni fa."),('chiuso',10.72,1.6,"Ma avrà chiuso?"),('altro',12.32,2.56,"Boh, andiamo da quest'altro. Prenoto!"),('tu',14.88,2.24,"E tu... non lo saprai mai."),('oppure',17.12,1.2,"Oppure..."),('bello',18.32,3.12,"Oh, guarda che bello questo! Prenota, prenota!"),('sassi',21.44,2.16,"Sassi Lab. Fatti trovare.")]
GAP=dict(posto=.12,cerco=.1,insta=.08,post=.12,chiuso=.16,altro=.14,tu=.55,oppure=.3,bello=.35,sassi=.3); MAXP=dict(cerco=.32,post=.4,tu=.45,bello=.16,altro=.16,sassi=.3)
x=load('vo/dialogo.mp3'); w=480; env=lambda y:np.array([np.sqrt((y[i:i+w]**2).mean()) for i in range(0,len(y)-w,w)])
t=0;out={};mix=np.zeros(SR*40,np.float32)
for n,s,d,txt in TR:
    y=x[int(s*SR):int((s+d)*SR)]; e=env(y); th=max(.004,e.max()*.035); on=np.where(e>th)[0]; y=y[max(0,on[0]*w-1400):(on[-1]+1)*w+3500].copy()
    # shorten inner pauses
    e=env(y); parts=[];st=None;q=[];last=0;pos=0
    for i,v in enumerate(e):
        if v<th and st is None: st=i
        if v>=th and st is not None:
            if st>4 and i-st>=10:
                L=(i-st)*.01; keep=min(L,MAXP.get(n,.2)); a=int((st*.01+keep/2)*SR); b=int((i*.01-keep/2)*SR); parts.append(y[last:a]); pos+=len(parts[-1]); q.append(((pos/SR)-keep/2,(pos/SR)+keep/2)); last=b
            st=None
    parts.append(y[last:]); y=np.concatenate(parts); y[:240]*=np.linspace(0,1,240); y[-1500:]*=np.linspace(1,0,1500); D=len(y)/SR
    W=txt.split(); segs=[];cur=[]
    for k in W:
        cur.append(k)
        if k[-1] in '.,!?' and k is not W[-1]: segs.append(cur);cur=[]
    segs.append(cur); br=sorted(sorted(q,key=lambda p:p[0]-p[1])[:len(segs)-1])
    if len(br)<len(segs)-1:
        # not every comma is a pause: merge the shortest neighbours
        while len(segs)-1>len(br): 
            j=min(range(len(segs)-1),key=lambda j:sum(map(len,segs[j]+segs[j+1]))); segs[j:j+2]=[segs[j]+segs[j+1]]
    ed=[0]+[v for p in br for v in p]+[D]; ws=[]
    for i,sg in enumerate(segs):
        a,b=ed[2*i],ed[2*i+1];c=np.cumsum([0]+[len(k)+1 for k in sg]);ws+=[round(float(t+GAP[n]+a+(b-a)*k/c[-1]),3) for k in c[:-1]]
    t+=GAP[n]; out[n]=dict(start=round(t,3),end=round(t+D,3),words=ws,text=W); i=int(t*SR); mix[i:i+len(y)]+=y; t+=D; print(n,out[n]['start'],out[n]['end'],ws,[tuple(round(float(v),2) for v in p) for p in q])
out['total']=round(t+1.5,2); json.dump(out,open('app/pub/timeline3.json','w'),ensure_ascii=False); np.save('vo/mix3.npy',mix[:int(out['total']*SR)]); print(out['total'])
