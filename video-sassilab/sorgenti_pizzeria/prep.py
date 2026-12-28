import cv2,numpy as np
U='/root/.claude/uploads/85fc237e-675e-5566-a45c-a3b7e0158691/';O='app9/pub/'
F=cv2.resize(cv2.imread('piz/full.png'),(1296,2304));E0=cv2.imread('/root/.claude/projects/-home-user-test/85fc237e-675e-5566-a45c-a3b7e0158691/tool-results/mcp-vidIQ-blob-1798100686599-tach95.jpg');print(E0.shape)
E0=cv2.resize(E0,(1296,2304),interpolation=cv2.INTER_CUBIC)
g=lambda x:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY))
s=cv2.SIFT_create(8000);k1,d1=s.detectAndCompute(g(E0),None);k2,d2=s.detectAndCompute(g(F),None)
m=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.75*b.distance]
H,ok=cv2.findHomography(np.float32([k1[a.queryIdx].pt for a in m]),np.float32([k2[a.trainIdx].pt for a in m]),cv2.RANSAC,3);print(len(m),int(ok.sum()),H.round(3))
W=cv2.warpPerspective(E0,H,(1296,2304),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# same colour as the original where nothing changed
f=lambda x:cv2.GaussianBlur(x.astype(np.float32),(0,0),60);W=np.clip(W*np.clip((f(F)+8)/(f(W)+8),.8,1.25),0,255).astype(np.uint8)
cv2.imwrite(O+'full.jpg',F,[1,93]);cv2.imwrite(O+'empty.jpg',W,[1,93])
d=np.abs(F.astype(int)-W).mean(2);print('diff media sopra',d[:900].mean().round(1),'sotto',d[900:].mean().round(1))
cv2.imwrite('piz/al.png',cv2.resize(np.hstack([F,W,cv2.merge([np.clip(d*3,0,255).astype(np.uint8)]*3)]),(1500,889),interpolation=cv2.INTER_AREA))
for n,o,h in(('56e841a3','forno',1920),('ab709f55','cameriere',1920),('9eee8aed','pizza',1920)):
    a=cv2.imread(U+n+'-image.jpg');a=cv2.resize(a,None,fx=h/a.shape[0],fy=h/a.shape[0],interpolation=cv2.INTER_CUBIC);cv2.imwrite(O+o+'.jpg',a,[1,92]);print(o,a.shape)
a=cv2.imread(U+'17b4dbb4-image.jpg');a=cv2.resize(a,(1280,1920),interpolation=cv2.INTER_AREA);hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);x=a.astype(np.float32);gr=x[...,1]-np.maximum(x[...,0],x[...,2])
m=(gr>38).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);i=1+st[1:,4].argmax();print('schermo',st[i]);m=(l==i).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15)));M=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),1)
x[...,1]=np.minimum(x[...,1],np.maximum(x[...,0],x[...,2])+4);cv2.imwrite(O+'mano.png',np.dstack([np.clip(x,0,255),255*(1-M)]).astype(np.uint8))
ys,xs=np.where(m);print(xs.min(),xs.max(),ys.min(),ys.max())
