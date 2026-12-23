from PIL import Image,ImageFilter,ImageOps
import numpy as np,onnxruntime as ort
W,H=1242,2208
def crop(n,x,y,w): im=Image.open(f'st/{n}.jpg').convert('RGB');return im.crop((x,y,x+w,y+round(w*H/W))).resize((W,H),Image.LANCZOS)
C={'merA':crop('mer',250,0,965),'merB':crop('mer',1330,0,965),'cop':crop('cop',765,0,966),'don':crop('don',170,0,1449),'cam':crop('cam',262,0,1449),'vuo':crop('vuo',189,0,1134)}
h=Image.open('st/hat.jpg').convert('RGB').crop((1010,0,2420,1717));s=W/1410;h=h.resize((W,round(1717*s)),Image.LANCZOS);top=H-h.height
c=Image.new('RGB',(W,H));wall=h.crop((0,0,W,60)).resize((W,top+60)).filter(ImageFilter.GaussianBlur(12));c.paste(wall,(0,0));m=Image.new('L',h.size,255);m.paste(Image.linear_gradient('L').resize((W,60)),(0,0));c.paste(h,(0,top),m);C['hat']=c
t=Image.open('st/tel.jpg').convert('RGB');C['tel']=t.resize((round(2576*1656/1717),1656),Image.LANCZOS)
so=ort.SessionOptions();so.intra_op_num_threads=4;S=ort.InferenceSession('model/bl.onnx',so)
for k,im in C.items():
    im.save(f'app6/pub/i/{k}.jpg',quality=93)
    if k in('vuo','tel'):continue
    x=(np.asarray(im.resize((1024,1024),Image.LANCZOS)).astype(np.float32)/255-[.485,.456,.406])/[.229,.224,.225]
    o=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0];o=1/(1+np.exp(-o))
    a=Image.fromarray((np.clip((o-.08)/.84,0,1)*255).astype(np.uint8)).resize(im.size,Image.LANCZOS)
    f=im.copy();f.putalpha(a);f.save(f'app6/pub/i/{k}M.png',compress_level=3);print(k,flush=True)
sh=Image.new('RGB',(300*6,533),(0,200,0))
for i,k in enumerate(['merA','merB','cop','don','cam','hat']): f=Image.open(f'app6/pub/i/{k}M.png').resize((300,533));sh.paste(f,(i*300,0),f)
s2=Image.new('RGB',(1800,533));[s2.paste(C[k].resize((300,533)),(i*300,0)) for i,k in enumerate(['merA','merB','cop','don','cam','hat'])]
o=Image.new('RGB',(1800,1066));o.paste(s2,(0,0));o.paste(sh,(0,533));o.save('m6.png')
