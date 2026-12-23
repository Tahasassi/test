import json,random
random.seed(4)
A=["Volevo venire sabato sera.","Ho cercato gli orari: niente.","Il menù: niente.","Ultima foto: due anni fa.","Eravamo in sei.","Siamo andati altrove."]
B=["Trovati in dieci secondi.","Menù, foto, orari: tutto lì.","Eravamo in sei. Torneremo."]
def typ(L,t,cps,pause):
    ev=[];s='';ends=[]
    for i,l in enumerate(L):
        if i: s+='\n'
        for j,ch in enumerate(l):
            s+=ch;ev.append([round(t,3),s]);t+=(1/cps)*random.uniform(.6,1.4)*(1.35 if ch==' ' else 1)*(3.2 if ch==':' else 1)
        ends.append(round(t,3));t+=pause[i]
    return ev,t,ends
a,t,ea=typ(A,.45,20,[.3,.25,.25,.45,.6,.35]); pub=round(t+.35,3); dele=round(pub+1.15,3)
s=a[-1][1];d=[];t=dele;g=.07
while s:
    k=1 if len(d)<9 else 3 if len(d)<24 else 8
    s=s[:-k];d.append([round(t,3),s]);t+=g;g=max(.034,g*.93)
off=round(t+.35,3);man=round(off+2.3,3);on=round(man+2.5,3)
b,t2,eb=typ(B,on+1.05,27,[.16,.2,.1]); ok=round(t2+.25,3); sassi=round(ok+1.6,3)
json.dump(dict(a=a,d=d,b=b,ea=ea,eb=eb,pub=pub,dele=dele,off=off,man=man,on=on,ok=ok,sassi=sassi,total=round(sassi+3.1,2)),open('app4/pub/timeline.json','w'),ensure_ascii=False)
print(dict(ea=ea,pub=pub,dele=dele,off=off,man=man,on=on,eb=eb,ok=ok,sassi=sassi,total=sassi+3.3))
