import sys,os,glob,cv2,numpy as np;sys.path.insert(0,'loc')
from paint import load,paint
from multiprocessing import Pool
N=372;os.makedirs('loc/p',exist_ok=True)
def one(i):
    o=f'loc/p/{i:04d}.jpg'
    if os.path.exists(o):return
    # strokes are repainted every third frame, like hand-painted animation; the end matches the start
    B=lambda i:(i//3)%124
    m=paint(*load(f'loc/r/{i:04d}.exr'),B(i))
    if i>=N-5:
        # settle exactly into frame 0
        k=(i-(N-6))/6;m=m*(1-k)+paint(*load('loc/r/0000.exr'),B(i))*k
    d=np.random.default_rng(i).normal(0,.004,m.shape[:2]+(1,));cv2.imwrite(o,(np.clip(m+d,0,1)*255+.5).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
    L=[i for i in range(N) if os.path.exists(f'loc/r/{i:04d}.exr')]
    with Pool(4) as p:p.map(one,L,chunksize=4)
    print(len(glob.glob('loc/p/*.jpg')))
