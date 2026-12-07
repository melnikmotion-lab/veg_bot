# убрать белые субтитры «мой папа кришнаит» в первых кадрах (дублируют заголовок)
import numpy as np,cv2
from PIL import Image
PL=np.load('papa/plate.npy').astype(np.float32)
def erase(img,n):
    if n>38: return img
    a=np.asarray(img).copy(); y0,y1=240,384
    reg=a[y0:y1]; m=cv2.dilate((reg.min(2)>190).astype(np.uint8)*255,np.ones((33,41),np.uint8))
    m=cv2.GaussianBlur(m,(0,0),6).astype(np.float32)[...,None]/255
    a[y0:y1]=(reg*(1-m)+PL*m).astype(np.uint8)
    return Image.fromarray(a)
