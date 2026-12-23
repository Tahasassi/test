from PIL import Image, ImageFilter
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import glob; LAST=len(glob.glob('app/pub/f/cafe_*.jpg'))
def go(i):
    a=np.asarray(Image.open(f'app/pub/f/cafe_{i:03d}.jpg')).astype(float)[:700]; r,g,b=a[...,0],a[...,1],a[...,2]
    sky=np.clip((b-r-10)/18,0,1)*np.clip((b-62)/22,0,1)
    k=np.clip((b-58)/14,0,1)[:455]; k[:, :178]=sky[:455,:178]; k[:,803:852]=sky[:455,803:852]; sky[:455]=np.maximum(sky[:455],k)
    sky[466:,385:745]=0; sky[606:]=0
    fg=Image.fromarray(((1-sky)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))
    o=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); o.putalpha(fg); o.save(f'app/pub/f/cafeM_{i:03d}.png',compress_level=3)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: list(e.map(go,range(1,LAST+1)))
    p=None
    for i in range(1,67):
        a=np.asarray(Image.open(f'app/pub/f/reel_{i:03d}.jpg').resize((96,168))).astype(float)
        if p is not None and abs(a-p).mean()>18: print('taglio al frame',i)
        p=a
