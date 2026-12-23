import wave,subprocess,numpy as np
s=open('audio3.py').read();h=s[s.index('def dec'):s.index("vo=np.load")]
SR=48000;TOT=15.5;N=int(TOT*SR);exec(h)
z=np.load('tts/q2.npz');sr=int(z['sr']);V=np.zeros((N,2));sp=[]
for i,t in enumerate((.45,3.1,5.55,9.0,12.62)):
    x=z[f'arr_{i}'];x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x);x[:240]*=np.linspace(0,1,240);x[-1200:]*=np.linspace(1,0,1200);y=np.repeat(x[:,None],2,1).astype(np.float32)
    # outside dry, inside with a little of the room
    y=dec(None,'highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=1.5'+(',apad=pad_dur=0.25,aecho=1:1:19|31|47:0.13|0.09|0.06' if i else ''),y.tobytes());e=np.sqrt(np.convolve(y[:,0]**2,np.ones(2400)/2400,'same'));y*=.12/np.sqrt((y[e>e.max()*.25]**2).mean());k=int(t*SR);y=y[:N-k];V[k:k+len(y)]+=y;sp.append((k,k+len(y)))
# street, then the glass, then the hush of the room, then the street again inside the phone
bed('night',0,3.9,.020,0,.01,1.1); bed('night',13.3,TOT,.020,9.5-2.2,2.0,.01)
bed('room2',2.7,TOT-.3,.012,0,1.0,1.4); bed('tick',3.3,14.6,.016,0,1.2,1.0,'highpass=f=200')
d=np.sqrt(np.convolve(V[:,0]**2,np.ones(9600)/9600,'same'));bg=out*(1-.35*np.clip(d/.05,0,1))[:,None]
print([round(float(10*np.log10((V[a:b]**2).mean()/((bg[a:b]**2).mean()+1e-9))),1) for a,b in sp])
x=V+bg;w=wave.open('mix9.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
