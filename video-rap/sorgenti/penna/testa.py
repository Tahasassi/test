# testa: toni della foto, piegati con la camera piu in alto
import cv2,numpy as np
src=open('estrai.py').read();exec(src[:src.index('def go(k)')].replace('import cv2,numpy as np,onnxruntime as ort,sys','import cv2,numpy as np'))
k='w2';f,y0,y1,L,R=F[k];im=cv2.imread(U+f+'-image.png');g=im.shape[1]/921;im=im[int(y0*g):int(y1*g)];d=np.hypot(R[0]-L[0],R[1]-L[1])*g;an=np.degrees(np.arctan2(R[1]-L[1],R[0]-L[0]));c=((L[0]+R[0])/2*g,((L[1]+R[1])/2-y0)*g);M=cv2.getRotationMatrix2D(c,an,495/d);M[0,2]+=OW/2-c[0];M[1,2]+=1180-c[1]
I=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=cv2.imread('volti/w2_2.png',-1)[...,3]
Y,X=np.mgrid[:OH,:OW].astype(np.float32);m=np.where(Y<1630,1,np.clip((1-((X-1045)/500)**2-((Y-1630)/500)**2)*30,0,1));A=(cv2.erode(A,np.ones((15,15)))*m).astype(np.uint8)
KT=[-1200,-560,-115,0,235,290,318,455,690,820];KS=[-1160,-515,-120,0,250,320,390,535,810,980]
t=np.arange(-1300,1000.);v=np.interp(t,KT,KS);w=np.hanning(61);w/=w.sum();z=np.convolve(v,w,'same');z[:31]=v[:31];z[-31:]=v[-31:]
h,w0=2100,1700;y,x=np.mgrid[:h,:w0].astype(np.float32);yy=y-1230;xx=x-850;u=xx/520;yy2=yy+u*u*np.interp(yy,[-600,0,300,800],[10,16,30,60]);sy=np.interp(yy2,t,z).astype(np.float32)+1180;hs=np.interp(yy2,[-1150,-500,0,400,820],[1.10,1.09,1.0,.94,.86]);sx=(1050+xx/hs).astype(np.float32)
J=cv2.remap(I,sx,sy,1);a=cv2.remap(A,sx,sy,1)
G=cv2.cvtColor(J,6).astype(np.float32)/255;p=G[1230-300:1230+300,850-330:850+330];lo,hi=np.percentile(p,[2,96]);G=np.clip((G-lo)/(hi-lo),0,1.1)
G=G+.7*(G-cv2.GaussianBlur(G,(0,0),60));G=np.clip(G,0,1)**.85
raw=cv2.GaussianBlur(cv2.cvtColor(J,6).astype(np.float32)/255,(0,0),2)
for q in(-1,1):
    ex=850+q*248;ey=1243;d=((x-ex)/150)**2+((y-ey)/62)**2;m=np.clip((1.2-d)/.5,0,1);b=raw[ey-45:ey+45,ex-120:ex+120];l,hh=np.percentile(b,[3,90]);G=G*(1-m)+m*np.clip((raw-l)/(hh-l),0,1)**.9
np.savez('penna/testa.npz',G=G.astype(np.float32),a=a);cv2.imwrite('../r/te.jpg',cv2.resize((G*255*(a/255.)+255*(1-a/255.)).astype('uint8'),None,fx=.4,fy=.4,interpolation=3))
