import numpy as np,glob,subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
def fr(i):
    f=[np.asarray(Image.open(p)).astype('f4') for p in (sorted(glob.glob(f'outB/{i:04d}_*.jpg')) or sorted(glob.glob(f'outA/{i:04d}_*.jpg')))];return (sum(f)/len(f)+.5).astype('u1').tobytes()
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i a.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,noise=alls=3:allf=t -af loudnorm=I=-14:TP=-2.5:LRA=9 -ar 48000 -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest reel.mp4'.split(),stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as e:
    for k in range(0,486,16):
        for b in e.map(fr,range(k,min(k+16,486))):p.stdin.write(b)
p.stdin.close();print(p.wait())
