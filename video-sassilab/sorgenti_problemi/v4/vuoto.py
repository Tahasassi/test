import cv2,numpy as np
A=np.stack([cv2.imread(f'app/pub/f/cafe_{i:03d}.jpg') for i in range(1,178,3)])
m=np.median(A,0).astype(np.float32);lo=np.percentile(A,22,0).astype(np.float32)
w=np.zeros(m.shape[:2],np.float32);w[950:1330,462:650]=1;w=cv2.GaussianBlur(w,(0,0),9)[...,None]
e=np.clip(m*(1-w)+lo*w,0,255).astype(np.uint8)
x0,y0,W=0,318,668;H=round(W*16/9)
c=cv2.resize(e[y0:y0+H,x0:x0+W],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),2.2),-.35,0)
cv2.imwrite('app12/pub/vuoto.jpg',c,[1,94])
# bicycle in front of the lettering: dark parts inside its own box
g=cv2.GaussianBlur(cv2.cvtColor(c,cv2.COLOR_BGR2GRAY),(0,0),1).astype(np.float32)
k=1080/W;b=np.zeros_like(g);a=lambda v,o:int((v-o)*k);b[a(1225,y0):a(1480,y0),a(30,x0):a(462,x0)]=1
M=np.clip((62-g)/22,0,1)*b;cv2.imwrite('app12/pub/vuotoM.png',np.dstack([c,(M*255).astype(np.uint8)]))
print('insegna',(570-x0)*k,(632-y0)*k,k)
