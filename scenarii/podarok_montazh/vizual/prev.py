# HLG-кадр -> обычная картинка так, как в нём выглядит графика (белый SDR = 75% HLG), обрезка под экран айфона
import sys,subprocess,numpy as np
from PIL import Image
f,t,out=sys.argv[1],sys.argv[2],sys.argv[3]; full=len(sys.argv)>4
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',t,'-i',f,'-frames:v','1','-vf','scale=in_color_matrix=bt2020:in_range=tv,format=rgb48le','-f','rawvideo','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.uint16).reshape(1920,1080,3).astype(np.float32)/65535
a,b,c=0.17883277,0.28466892,0.55991073
lin=np.where(x<=0.5,x*x/3,(np.exp((x-c)/a)+b)/12)/0.2650
M=np.array([[0.6274,0.3293,0.0433],[0.0691,0.9195,0.0114],[0.0164,0.0880,0.8956]]); lin=np.clip(lin@np.linalg.inv(M).T,0,1)
v=np.where(lin<=0.0031308,lin*12.92,1.055*lin**(1/2.4)-0.055)
im=Image.fromarray((v*255+.5).astype(np.uint8))
if not full: im=im.crop((97,0,983,1920))
im.save(out,quality=92)
