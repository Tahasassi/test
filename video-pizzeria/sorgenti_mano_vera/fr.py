import subprocess,sys
from multiprocessing import Pool
# fotogrammi dei due tratti, in PNG-free jpg q alta a 4096
def go(a): s,n,d=a;subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s/25),'-i','cl/5075217.mp4','-frames:v',str(n),'-start_number',str(s),'-q:v','2',f'm/f/{d}%04d.jpg'])
if __name__=='__main__':
    J=[(s,63 if s<189 else 66,'') for s in(0,63,126,189)]+[(s,43,'') for s in(386,429,472,515)]
    with Pool(4) as p:p.map(go,J)
