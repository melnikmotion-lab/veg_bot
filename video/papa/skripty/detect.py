import subprocess,numpy as np,sys
from scipy import ndimage
W,H=270,480
p=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,H,W,3).astype(np.int16)
np.save('f270.npy',f.astype(np.uint8))
N=len(f)
for i in range(1,N-4):
    a=np.abs(f[i]-f[i-1]).max(2)>45
    s=np.abs(f[i+4]-f[i]).max(2)<18
    m=a&s
    m[:90]=False  # subtitles zone
    m=ndimage.binary_opening(m,iterations=2)
    lab,n=ndimage.label(m)
    for k,sl in enumerate(ndimage.find_objects(lab)):
        area=(lab[sl]==k+1).sum()
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if area>600 and area>0.35*h*w:
            print(f"{i} {i/30:.2f} x{sl[1].start*4}-{sl[1].stop*4} y{sl[0].start*4}-{sl[0].stop*4} fill={area/(h*w):.2f}")
