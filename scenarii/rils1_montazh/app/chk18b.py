import cv2,json,numpy as np
L=json.load(open('fra/log.json')); t0=json.load(open('marks.json'))[0][1]
def tpl(n,w):
    c=cv2.imread('/home/user/she-bot/static/s/%02d.jpg'%n,0); return cv2.resize(c,(w,int(c.shape[0]*w/c.shape[1])),interpolation=cv2.INTER_AREA)
T={n:[tpl(n,w) for w in (78,82,86)] for n in (15,17,28,31,39,25,32)}
fs=[x for x in L if 39.2<=x[1]-t0<=46.5][::4]
mx={n:0 for n in T}
for fn,ts in fs:
    g=cv2.resize(cv2.imread('fra/'+fn.split('/')[1],0),None,fx=0.25,fy=0.25)
    for n,ts_ in T.items():
        for t in ts_: mx[n]=max(mx[n],cv2.matchTemplate(g,t,cv2.TM_CCOEFF_NORMED).max())
print(len(fs),{n:round(float(v),2) for n,v in mx.items()})
