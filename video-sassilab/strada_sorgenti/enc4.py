import numpy as np,glob,subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
HT=[(0,6),(.1,6),(.2,6),(.3,6),(.4,9),(1.5,10),(3.05,7),(3.97,4),(4.27,5),(4.57,4),(4.87,4),(5.2,9),(8.02,10),(8.6,7),(9.35,9),(11,9),(12.45,9),(13.8,6),(14.85,5),(15.2,5),(15.55,6),(16.02,6)]
def fr(i):
    L=sorted(glob.glob(f'outD/{i:04d}_*.jpg'));f=[np.asarray(Image.open(p)).astype('f4') for p in L];x=(sum(f)/len(f)+.5).astype('u1');t=i/30
    a=1+sum(p*np.exp(-(t-h)*11) for h,p in HT if 0<=t-h+.001<.35);n=int(round(a))
    y=x.copy();y[:,n:,0]=x[:,:-n,0];y[:,:-n,2]=x[:,n:,2];return y.tobytes()
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i a.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,noise=alls=3:allf=t -af loudnorm=I=-14:TP=-2.5:LRA=9 -ar 48000 -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest reel4.mp4'.split(),stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as e:
    for k in range(0,543,16):
        for b in e.map(fr,range(k,min(k+16,543))):p.stdin.write(b)
p.stdin.close();print(p.wait())
