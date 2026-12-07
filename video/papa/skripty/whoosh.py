import numpy as np,wave
sr=48000;d=0.45;t=np.arange(int(sr*d))/sr
rng=np.random.default_rng(3);n=rng.standard_normal(len(t))
# moving band-pass: cutoff sweeps up then down, via simple one-pole filters per sample
fc=400+2600*np.sin(np.pi*t/d)**2
y=np.zeros_like(n);lp=0;lp2=0
for k in range(len(n)):
    a=1-np.exp(-2*np.pi*fc[k]/sr)
    lp+=a*(n[k]-lp); lp2+=a*0.5*(lp-lp2)
    y[k]=lp-lp2*0.6
env=np.sin(np.pi*np.clip(t/d,0,1))**3
env*=np.exp(-((t-0.28)/0.16)**2)*0.6+0.4
y=y*env; y/=np.abs(y).max()
st=np.stack([y*(0.6+0.4*t/d),y*(1-0.4*t/d)],1)  # light pan
w=wave.open('whoosh.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((st*32000).astype('<i2').tobytes());w.close()
