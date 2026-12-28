s=open('k2/real.py').read();i=s.index('# --- voci');exec(s[:i].replace('T=18.7','T=18.88'))
sa=lev(ld('real/sala.wav','highpass=f=90,lowpass=f=7000'),-24);di=ld('real/dita1.wav','highpass=f=220,lowpass=f=4500');di/=abs(di).max();on=[int(q*SR) for q in(.0,.13,.27,.41)]
b=np.stack([loop(sa,n,0),loop(sa,n,3.1)])*env([(0,-60),(.25,-4),(14.7,-4),(15.4,-13),(18.0,-15),(18.88,-60)])
g=lambda f:f/25 if f<300 else (254+f-455)/25
for k,(f,v) in enumerate(((13,-24),(60,-26),(132,-24),(186,-15),(208,-15),(232,-24),(477,-14),(489,-25),(529,-12))):
    a=on[k%4];put(b,di[a:a+int(.09*SR)],g(f)-.02,v,.15)
tz=ld('real/tonfo.wav','lowpass=f=3000');tz/=abs(tz).max();put(b,tz,7.0,-27,-.5)
x=b/abs(b).max()*.8;w=wave.open('m/a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x.T*32767).astype('<i2').tobytes())
