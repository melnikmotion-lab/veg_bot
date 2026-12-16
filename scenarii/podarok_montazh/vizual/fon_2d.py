# Чистый объёмный фон в цветах SHE: стена, мягкий угол, пол, низкий сугроб
import numpy as np, cv2
from PIL import Image
W,H=1080,1920; HOR=1380
y,x=np.mgrid[0:H,0:W].astype(np.float32)
def c(h): return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)
def lerp(a,b,t): return a*(1-t[...,None])+b*t[...,None]
# стена: сверху чуть глубже, к низу светлее
tw=np.clip(y/HOR,0,1)
img=lerp(c('EDBFD0'),c('F9D3DF'),tw**0.8)
# мягкий свет на стене за героями
gl=np.exp(-((x-540)**2/(2*420**2)+(y-700)**2/(2*520**2)))
img=lerp(img,c('FCE7EF'),gl*0.75)
# угол стены и пола: лёгкая тень по горизонту, пол светлее к зрителю
band=np.exp(-((y-HOR)/70)**2); img=lerp(img,c('E8B3C6'),band*0.45)
tf=np.clip((y-HOR)/(H-HOR),0,1)*(y>HOR)
img=lerp(img,c('FBE3EB'),tf**0.7*0.8)
# виньетка по бокам
v=np.clip((np.abs(x-540)/540)**2.2,0,1); img=lerp(img,c('E6B5C8'),v*0.35)
# сугроб внизу
rng=np.random.default_rng(3); xs=np.arange(W,dtype=np.float32)
top=1745+18*np.sin(xs/140+0.7)+10*np.sin(xs/57+2)+6*np.sin(xs/23)
top=cv2.GaussianBlur(top[None,:],(0,0),6)[0]
m=(y>top[None,:]).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2.2)
d=np.clip((y-top[None,:])/120,0,1)
# объём сугроба: верхний край освещён, ниже — тень с розовым
dtop=np.gradient(top); lit=np.clip(0.6-dtop[None,:]*0.4,0,1)
snow=lerp(c('FFF7FA'),c('EDD3DF'),d**0.6)
snow=lerp(snow,c('FFFFFF'),np.exp(-((y-top[None,:]-6)/10)**2)*lit*0.6)
img=lerp(img,snow,m)
img+=rng.normal(0,1.2,img.shape)   # против полос
Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save('bg2d.png')
np.save('snowtop.npy',top)
