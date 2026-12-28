# il sito e' guidato dal pollice: durante il contatto la pagina si sposta degli stessi pixel del dito
import numpy as np,json
A=np.load('m/q2.npy');cl=lambda x:float(min(1,max(0,x)))
Y={};X={}
for lo,hi in((0,255),(386,558)):
    s=A[(A[:,0]>=lo)&(A[:,0]<hi)];k=np.exp(-.5*(np.arange(-3,4)/.8)**2);k/=k.sum()
    for c,o in((10,Y),(9,X)):
        v=np.convolve(np.pad(s[:,c],3,mode='edge'),k,'valid')
        for f,q in zip(s[:,0].astype(int),v):o[f]=q
# appoggio, stacco, pagina
SW=[(4,24,0),(46,83,1),(112,149,2),(218,246,3),(480,515,4)];N=8
def pos(f):
    p=0. if f<300 else 4.
    for a,b,i in SW:
        if (a<300)!=(f<300) or f<a:continue
        if f<=b:p=i+max(0,Y[a]-Y[f])/844
        else:
            q=i+(Y[a]-Y[b])/844;v=max(0,(Y[b-2]-Y[b])/2/844);t=min(1,(f-b)/N)
            e=1-(1-t)**3.4;p=q+(i+1-q)*max(e,min(1,v*(f-b)/(i+1-q)))
    return float(p)
press=lambda f,a,b:cl((f-a)/2)*cl((b-f)/3)
TAP=dict(basilico=175,ora=470,prenota=532)
F=list(range(0,254))+list(range(455,558))
S=[dict(p=pos(f),a=[0,cl((f-TAP['basilico'])/24)],slot=3 if f>=TAP['ora'] else -1,ok=cl((f-TAP['prenota']-2)/11),ox=X[f]/390,oy=(Y[f]+28)/844,giu=[press(f,172,180),press(f,529,538)]) for f in F]
if __name__=='__main__':
    json.dump(dict(F=F,S=S),open('m/plan.json','w'))
    for a,b,i in SW:
        e=[abs((pos(f)-pos(a))*844-max(0,Y[a]-Y[f])) for f in range(a,b+1)];print(i,'dito',round(Y[a]-Y[b]),'px; scarto massimo pagina/dito',round(max(e),2))
    print('polpastrello: basilico y',round(Y[175]+28),'(545-609)  ora y',round(Y[470]+28),'(570-644)  prenota y',round(Y[532]+28),'(452-540)')
