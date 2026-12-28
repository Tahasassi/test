import cv2,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor as TP
SEQ=list(range(254))+list(range(455,558))+list(range(556,540,-1));OUT='/home/user/test/video-pizzeria/reel_mano_vera.mp4'
cap=[cv2.imread(f'm/t/{i}.png',-1).astype(np.float32) for i in range(4)];CT=[(-.3,2.3),(2.45,5.2),(6.9,9.95),(10.3,14.7)]
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
N=len(SEQ);Z=9
def fr(i):
    if i<N+Z:
        im=cv2.imread(f'm/o/{SEQ[min(i,N-1)]:04d}.png');t=i/25
        for c,(a,b) in zip(cap,CT):
            if a<=t<b:
                q=min(sm((t-a)/.2),sm((b-t)/.16));y0,y1=120,300;k=.94+.06*q;L=cv2.warpAffine(c[y0:y1],np.float32([[k,0,540*(1-k)],[0,k,75*(1-k)]]),(1080,y1-y0),flags=cv2.INTER_AREA);al=L[...,3:]/255*q;im[y0:y1]=(im[y0:y1]*(1-al)+L[...,:3]*al).astype('uint8')
        if i>=N:
            q=(i-N+1)/Z;s=np.exp(q*q*np.log(9));x,y=PT;im=cv2.warpAffine(im,np.float32([[s,0,(540-x)*q-(s-1)*x],[0,s,(960-y)*q-(s-1)*y]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            f=sm((q-.55)/.45);im=(im*(1-f)+np.float32([27,38,201])*f).astype('uint8')
        return im
    return cv2.imread(f'm/e/{i-N-Z:03d}.png')
PT=(560,1010)
if __name__=='__main__':
    TT=N+Z+90;p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','m/mute.mp4'],stdin=subprocess.PIPE)
    with TP(4) as ex:
        for i in range(0,TT,24):
            for im in ex.map(fr,range(i,min(TT,i+24))):p.stdin.write(im.tobytes())
    p.stdin.close();p.wait();print(TT/25)
