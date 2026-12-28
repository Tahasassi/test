# stato del sito fotogramma per fotogramma, guidato dal pollice misurato
import numpy as np,json
A=np.load('m/q2.npy');tip={int(r[0]):r[9:11] for r in A};ty=lambda f:tip[f][1]
SW=[(13,25,0),(60,80,1),(132,150,2),(232,248,3),(489,515,4)]
def pos(f):
    p=0 if f<300 else 4
    for a,b,i in SW:
        if f<a:break
        if f<=b: p=i+max(0,(ty(a)-ty(f))/844*1.5)
        else:
            q=i+max(0,(ty(a)-ty(b))/844*1.5);v=(ty(b-3)-ty(b))/844*1.5/3;t=min(1,(f-b)/13);p=q+(i+1-q)*(1-(1-t)**3.2)
    return float(p)
cl=lambda x:float(min(1,max(0,x)))
F=list(range(0,254))+list(range(455,558))
S=[dict(p=pos(f),a=[cl((f-186)/25),cl((f-208)/25)],slot=2 if f>=477 else -1,ok=cl((f-529)/11),ox=tip[f][0]/390,oy=tip[f][1]/844) for f in F]
json.dump(dict(F=F,S=S),open('m/plan.json','w'));print(len(F),[(f,round(s['p'],2)) for f,s in zip(F,S)][::12])
