import onnxruntime as o,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter,ImageDraw,ImageOps
U='/root/.claude/uploads/be96fa9e-4312-58d4-88fb-4a78709d5440/'
so=o.SessionOptions();so.intra_op_num_threads=2;s=o.InferenceSession('isnet.onnx',so);n=s.get_inputs()[0].name
B=ImageFilter.GaussianBlur
def L(f):
    im=ImageOps.exif_transpose(Image.open(U+f)).convert('RGB');return im
def seg(im):
    x=np.asarray(im.resize((1024,1024),Image.LANCZOS)).astype('f4')/255-.5
    m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    return np.asarray(Image.fromarray((m*255).astype('u1')).resize(im.size,Image.BICUBIC)).astype('f4')/255
def save(im,a,nm,box=None):
    a=Image.fromarray((np.clip(a,0,1)*255).astype('u1')).filter(ImageFilter.MinFilter(3)).filter(B(.9));im=im.copy();im.putalpha(a)
    b=box or a.point(lambda v:255*(v>25)).getbbox();im.crop(b).save(f'as/{nm}.png');print(nm,im.size,b)
def lev(im,lo,hi,g,sat=1):
    x=np.clip((np.asarray(im).astype('f4')/255-lo)/(hi-lo),0,1)**g;y=x@np.array([.3,.59,.11],'f4');x=y[...,None]+(x-y[...,None])*sat
    return Image.fromarray((np.clip(x,0,1)*255).astype('u1'))
def sign():
    im=L('237e9c04-image.jpg');x=np.asarray(im).astype('f4');k=im.width/1334
    warm=np.clip((x[...,0]-x[...,2]+6)/10,0,1)*np.clip((x[...,0]-95)/30,0,1)
    R=Image.new('L',im.size,0);d=ImageDraw.Draw(R)
    for P in([(482,757),(533,692),(757,654),(757,772),(530,802)],[(356,869),(433,808),(748,783),(748,902),(418,914)],[(193,970),(296,912),(733,909),(733,1030),(294,1031)],[(764,525),(811,525),(809,1062),(797,2002),(747,2002),(761,1062)],[(730,628),(842,628),(842,665),(757,665),(757,738),(842,738),(842,800),(750,800),(750,870),(842,870),(842,932),(738,932),(738,1006),(840,1006),(840,1064),(728,1064)]):d.polygon([(p*k,q*k) for p,q in P],fill=255)
    d.ellipse([v*k for v in(744,448,836,538)],fill=255)
    save(lev(im,.06,1,1.12,.8),warm*(np.asarray(R)/255.),'sign',(int(180*k),int(440*k),int(850*k),im.height))
def key():
    im=L('5767d30f-image.jpg');x=np.asarray(im.filter(B(1))).astype('f4');k=im.width/1334
    a=np.clip((8-(x[...,2]-x[...,0]))/14,0,1);yy,xx=np.mgrid[:im.height,:im.width]/k
    a*=(yy>474)&(xx<930)&(xx>205)
    save(lev(im,.03,.46,.8,.28),a,'key')
def sc():
    im=L('05b3aac5-image.jpg');x=np.asarray(im).astype('f4').mean(-1);k=im.width/1333;a=np.clip((92-x)/26,0,1)
    a[(np.mgrid[:im.height,:im.width][1]<340*k)]=0;pv=np.mgrid[:im.height,:im.width]/k;d=(pv[0]-1025)**2+(pv[1]-664)**2<30**2;a[d]=1
    save(im,a,'sci',(int(340*k),int(430*k),int(980*k),int(1630*k)))
def gold():
    im=L('8e46187c-image.jpg');m=seg(im);save(lev(im,.03,.72,.72,.95),np.clip((m-.35)*3,0,1),'gold')
def bust():
    im=L('eaa66c99-image.jpg');m=seg(im);save(lev(im,.1,.86,.78,.12),np.clip((m-.4)*4,0,1),'bust')
def alex():
    im=L('20d1f9b0-image.jpg');m=seg(im);save(lev(im,.06,.75,.8,0),np.clip((m-.4)*4,0,1),'alex')
def cam():
    im=L('6098fb85-image.jpg');k=im.width/1329;c=im.crop((0,int(1010*k),int(870*k),im.height));R=Image.new('L',c.size,0);ImageDraw.Draw(R).ellipse((155+254-228,316+263-228,155+254+228,316+263+228),fill=255);save(lev(c,.02,.95,.9,.5),np.asarray(R)/255.,'cam')
def misc():
    im=L('d825981c-image.jpg');im.save('as/trevi.jpg',quality=93);print('trevi',im.size)
    g=L('5788648f-image.png') if 0 else Image.open(U+'5788648f-image.png').convert('RGB');k=g.width/921
    for nm,b in dict(s1=(0,1129,305,1309),s2=(308,1129,613,1297),s3=(616,1129,921,1292),s4=(308,1477,613,1745),s5=(616,1482,921,1745)).items():
        c=g.crop([int(round(v*k)) for v in b]);c.resize((c.width*2,c.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)).save(f'as/{nm}.jpg',quality=94)
with ThreadPoolExecutor(3) as e:
    for r in[e.submit(f) for f in(sign,key,sc,cam,misc)]:r.result()

# forbici in due meta che ruotano sul perno
i=Image.open('as/sci.png');w,h=i.size;k=1717/1333;ox,oy=340,430
f=lambda P:[((a-ox)*k,(b-oy)*k) for a,b in P]
A=Image.new('L',i.size,0);d=ImageDraw.Draw(A);d.polygon(f([(560,420),(606,430),(667,738),(716,1000),(735,1030),(1000,1100),(1000,1640),(664,1640),(664,1110),(606,1060),(590,900)]),fill=255)
C=Image.eval(A,lambda v:255-v);d2=ImageDraw.Draw(C);d2.polygon(f([(668,745),(716,1000),(700,1100),(620,1100),(650,1000)]),fill=255)
al=np.asarray(i.getchannel('A')).astype('f4')/255
for m,nm in((A,'sciA'),(C,'sciB')):
    j=i.copy();j.putalpha(Image.fromarray((al*np.asarray(m.filter(B(.6)))).astype('u1')));j.save(f'as/{nm}.png')
for nm in('key','bust','sign'):
    t=Image.open(f'as/{nm}.png');print(nm,t.size)
print('sci',i.size)
