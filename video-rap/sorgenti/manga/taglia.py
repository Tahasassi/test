import cv2,numpy as np
S=2
def poly(p):
    m=np.zeros((2200,2000),'uint8');cv2.fillPoly(m,[np.int32([(a*S,b*S) for a,b in p])],255);return cv2.GaussianBlur(m,(0,0),2).astype(np.float32)/255
fa=poly([(284,470),(282,560),(289,690),(300,780),(316,850),(350,925),(410,988),(493,1012),(580,988),(640,925),(672,850),(690,780),(703,690),(712,560),(712,470)])
ha=poly([(262,560),(262,440),(290,392),(420,372),(560,372),(690,430),(722,480),(728,560),(716,640),(690,560),(300,560),(286,640)])
for k in('w1','w2'):
    i=cv2.imread(f'manga/{k}.png',-1);K=np.load(f'manga/{k}_K.npy');A=i[...,3]/255.;A=cv2.erode(A,np.ones((5,5)))
    cv2.imwrite(f'manga/{k}_viso.png',np.dstack([i[...,:3],fa*255]).astype('uint8'))
    k2=np.dstack([np.full(K.shape,11),np.full(K.shape,17),np.full(K.shape,29),K*A*ha*255]);cv2.imwrite(f'manga/{k}_ricci.png',k2.clip(0,255).astype('uint8'))
