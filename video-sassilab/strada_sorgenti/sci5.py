import numpy as np
from PIL import Image,ImageFilter,ImageDraw
F=ImageFilter;im=Image.open('/root/.claude/uploads/be96fa9e-4312-58d4-88fb-4a78709d5440/05b3aac5-image.jpg').convert('RGB');k=im.width/1333
im=im.crop((437,553,1262,2099));w,h=im.size;ox,oy=340,430
x=np.asarray(im).astype('f4');l=x@np.array([.3,.59,.11],'f4');yy,xx=np.mgrid[:h,:w]
r=np.hypot(xx-(664-ox)*k,yy-(1025-oy)*k)
sm=np.asarray(im.filter(F.GaussianBlur(1.2))).astype('f4');sl=sm.mean(-1);sat=sm[...,0]-sm[...,2]
a=np.clip((142-sl)/34,0,1)*np.clip((34-sat)/10,0,1);a[r<33*k]=1
A=Image.fromarray((a*255).astype('u1')).filter(F.MaxFilter(9)).filter(F.MinFilter(9)).filter(F.MinFilter(3))
# tieni solo il pezzo grande
import scipy.ndimage as nd
b=np.asarray(A)>90;lab,n=nd.label(b);c=np.bincount(lab.ravel());c[0]=0;keep=nd.binary_dilation(lab==c.argmax(),iterations=2);b2=nd.binary_fill_holes(b&keep);hol=b2&~b;hl,hn=nd.label(hol)
for i in range(1,hn+1):
    if (hl==i).sum()<900:b[hl==i]=1
M0=Image.fromarray(((b&keep)*255).astype('u1'));M1=M0.filter(F.MedianFilter(41));zz=(yy>(1120-oy)*k)&(yy<(1550-oy)*k)
b=np.where(zz,np.asarray(M1)>90,b&keep)
A=Image.fromarray(((b)*255).astype('u1')).filter(F.GaussianBlur(1.6)).point(lambda v:max(0,min(255,int((v-90)*2.6))))
# via polvere: mediana + apertura, perno originale
op=im.convert('L').filter(F.MinFilter(9)).filter(F.MaxFilter(9)).filter(F.MedianFilter(15)).filter(F.GaussianBlur(1.5));o=np.asarray(op).astype('f4')
o=np.minimum(o,95);mix=np.clip((r-31*k)/(3*k),0,1)[...,None]
g=np.random.default_rng(1).normal(0,1.3,(h,w));body=np.repeat((o*1.05+6+g)[...,None],3,2)*np.array([1,1,1.03])
out=x*(1-mix)+body*mix;j=Image.fromarray(out.clip(0,255).astype('u1'))
f=lambda P:[((p-ox)*k,(q-oy)*k) for p,q in P]
MA=Image.new('L',(w,h),0);d=ImageDraw.Draw(MA);d.polygon(f([(560,420),(606,430),(667,738),(716,1000),(735,1030),(1000,1100),(1000,1640),(664,1640),(664,1110),(606,1060),(590,900)]),fill=255)
MB=Image.eval(MA,lambda v:255-v);ImageDraw.Draw(MB).polygon(f([(668,745),(716,1000),(700,1100),(620,1100),(650,1000)]),fill=255)
al=np.asarray(A).astype('f4')/255
for m,n in((MA,'sciA2'),(MB,'sciB2')):
    q=j.copy();q.putalpha(Image.fromarray((al*np.asarray(m.filter(F.GaussianBlur(.6)))).astype('u1')));q.save(f'as/{n}.png')
