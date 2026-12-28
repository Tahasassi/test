# figura in piedi, resa come mappa di toni: i tratti di penna la seguiranno
import numpy as np,cv2
W,H=540,960
pos=np.array([.42,2.45,3.0]);aim=np.array([0,.93,0.]);z=aim-pos;z/=np.linalg.norm(z);x=np.cross(z,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(x,z);FO=1395.;CX,CY=275.,548.
def cam(p):
    d=np.asarray(p,float)-pos;k=FO/(d@z);return np.array([CX+(d@x)*k,CY-(d@y)*k,k])
def cono(p,a,b,ra,rb,s=(1,1,1)):
    s=np.array(s,np.float32);p=p*s;a=np.array(a,np.float32)*s;b=np.array(b,np.float32)*s;pa=p-a;ba=b-a;t=np.clip(pa@ba/(ba@ba),0,1);return np.sqrt(((pa-t[...,None]*ba)**2).sum(-1))-(ra+(rb-ra)*t)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def piega(p,f,s):
    a=1-np.abs(np.sin(p[...,1]*f*.5+1.6*np.sin(p[...,0]*8+s)+p[...,0]*9*np.cos(s*2)+p[...,2]*6));return a**3*(.5+.5*np.sin(p[...,0]*15+p[...,1]*9+s))
def pieghe(p,f,s):return np.sin(p[...,1]*f+2.3*np.sin(p[...,0]*9+s)+1.7*np.sin(p[...,2]*11+s*2)+p[...,0]*13)*np.sin(p[...,0]*17+p[...,1]*7+s)
def parti(p):
    X=p[...,0];Y=p[...,1]
    # gambe: peso sulla destra, l'altra rilassata
    l=[]
    for h,k,a,s in(((-.095,.9,0),(-.125,.49,.03),(-.15,.1,-.01),0.),((.095,.9,0),(.16,.5,.07),(.235,.1,.06),2.)):
        g=su(cono(p,h,k,.112,.092),cono(p,k,a,.092,.098),.03);g+=-1.5*piega(p,44,s+.6)*(.006+.012*np.exp(-((Y-.14)/.1)**2)+.008*np.exp(-((Y-.5)/.09)**2)+.008*np.exp(-((Y-.84)/.08)**2));l.append(g)
    pan=np.minimum(*l)
    sc=np.minimum(su(cono(p,(-.155,.05,-.05),(-.185,.045,.15),.05,.05,(1,1.05,1)),cono(p,(-.15,.1,-.02),(-.165,.08,.05),.052,.045),.03),su(cono(p,(.24,.05,.02),(.3,.045,.2),.05,.05,(1,1.05,1)),cono(p,(.235,.1,.05),(.26,.08,.11),.052,.045),.03));sc=np.maximum(sc,-Y)
    t=su(cono(p,(0,.8,0),(0,1.33,-.01),.215,.2,(1,1,1.45)),cono(p,(-.165,1.385,-.02),(.165,1.385,-.02),.07,.07),.09);t=np.maximum(t,.85+.012*np.sin(X*14)-Y)
    b=None
    for q in(-1,1):
        c=su(cono(p,(q*.225,1.37,-.02),(q*.345,1.1,-.05),.072,.064),cono(p,(q*.345,1.1,-.05),(q*.2,.93,.115),.064,.05),.025);b=c if b is None else np.minimum(b,c)
    gi=su(t,b,.03)-1.6*piega(p,30,1.3)*(.007+.009*np.exp(-((Y-1.08)/.1)**2))
    co=np.full(X.shape,9.,np.float32);n=14
    for i in range(n):
        a0,a1=[-2.2+4.4*j/n*1. for j in(i,i+1)];P=lambda a:(np.sin(a)*.105,1.45+.035*np.cos(a)*-1,np.cos(a)*-.09+.0);co=np.minimum(co,cono(p,P(a0),P(a1),.026,.026))
    gi=np.minimum(gi,co)
    ne=cono(p,(0,1.36,.0),(0,1.55,.02),.068,.066)
    return[gi,pan,sc,ne]
def dist(p):return np.minimum.reduce(parti(p))
def main():
    v,u=np.mgrid[:H,:W].astype(np.float32);D=((u-CX)[...,None]*x-(v-CY)[...,None]*y+FO*z).astype(np.float32);D/=np.linalg.norm(D,axis=-1,keepdims=True);o=pos.astype(np.float32)
    t=np.full((H,W),2.0,np.float32);act=np.ones((H,W),bool)
    for _ in range(70):
        d=dist(o+D[act]*t[act][:,None]);tt=t[act]+d*.8;t[act]=tt;new=act.copy();new[act]=(d>.0012)&(tt<5.2);act=new
        if act.sum()<50:break
    P=o+D*t[...,None];hit=(t<5.1)&(P[...,1]>.001)
    q=P[hit];prt=np.argmin(np.stack(parti(q)),0);e=.004;N=np.stack([dist(q+np.eye(3,dtype=np.float32)[i]*e)-dist(q-np.eye(3,dtype=np.float32)[i]*e) for i in range(3)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    L=np.array([-.62,.72,.5]);L/=np.linalg.norm(L);dif=np.clip(N@L,0,1)
    def ombra(p,st=.03):
        s=np.ones(len(p),np.float32);k=np.full(len(p),st,np.float32)
        for _ in range(26):
            d=dist(p+L.astype(np.float32)*k[:,None]);h=cono(p+L.astype(np.float32)*k[:,None],(0,1.62,.03),(0,1.8,0),.1,.13);d=np.minimum(d,h);s=np.minimum(s,np.clip(d*14/k+.0,0,1));k+=np.clip(d,.02,.12)
        return s
    ao=np.clip(np.minimum(dist(q+N*.05)/.05,dist(q+N*.12)/.12),0,1);sh=ombra(q+N*.01);lum=.22+.78*dif*(.3+.7*sh);lum*=.45+.55*ao
    base=np.array([.50,.92,1.12,.75])[prt];ton=np.ones((H,W),np.float32);ton[hit]=np.clip(lum*base,0,1)
    I=np.zeros((H,W),np.int32);I[hit]=prt+1
    # profondita per separare i volumi e direzione del tratto lungo la forma
    nor=np.zeros((H,W,2),np.float32);nor[hit]=np.stack([N@x,-(N@y)],-1)
    # terra
    tg=-o[1]/D[...,1];G=o+D*tg[...,None];m=~hit&(np.abs(G[...,0])<2.2)&(np.abs(G[...,2])<2.2);so=np.ones((H,W),np.float32);so[m]=ombra(G[m].astype(np.float32),.01)
    np.savez('penna/corpo.npz',ton=ton,I=I,t=np.where(hit,t,9),nor=nor,so=so)
    cv2.imwrite('../r/co.jpg',np.hstack([ton*255,so*255]))
if __name__=='__main__':main()
