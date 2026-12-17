# кадры на правку (без анимации)
import os,sys
src=open('rr3.py').read().split('# ---- звук ----')[0].replace('if t>=4.86:','if os.environ.get("OLDX","1")=="1" and t>=4.86:')
exec(src)
F=P+'fonts/'
# 1) свечка: холст поворота по размеру + свечение без чёрной каймы
def xform(rgb,a,s=1.0,ang=0.0,piv=None):
    h,w=a.shape
    if piv is None: piv=(w/2,h/2)
    R=max(math.hypot(cx_-piv[0],cy_-piv[1]) for cx_ in (0,w) for cy_ in (0,h))
    S=int(2*R*s)+6
    M=cv2.getRotationMatrix2D(piv,ang,s); M[0,2]+=S/2-piv[0]; M[1,2]+=S/2-piv[1]
    r=cv2.warpAffine(rgb*a[...,None],M,(S,S),flags=cv2.INTER_LINEAR); al=cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_LINEAR)
    r=r/np.maximum(al,1e-4)[...,None]; return r,al,S/2
cs=open('rr.py').read(); cs=cs[cs.index('def make_candle'):cs.index('CANDLE=make_candle()')]
cs=cs.replace("gl=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(gl).ellipse((x0+w//2-70*S,y0-150*S,x0+w//2+70*S,y0-0*S),fill=(255,200,90,150))\n    gl=gl.filter(ImageFilter.GaussianBlur(28*S))",
 "ga=Image.new('L',im.size,0); ImageDraw.Draw(ga).ellipse((x0+w//2-70*S,y0-150*S,x0+w//2+70*S,y0-0*S),fill=150); ga=ga.filter(ImageFilter.GaussianBlur(28*S))\n    gl=Image.new('RGBA',im.size,(255,200,90,0)); gl.putalpha(ga)")
assert 'putalpha(ga)' in cs
exec(cs); CANDLE=make_candle()
# 2) подарки ярче
def vivid(rgb,k=1.75,c=1.12):
    hsv=cv2.cvtColor(np.clip(rgb,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[...,1]=np.clip(hsv[...,1]*k,0,255); x=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    return np.clip((x-128)*c+128,0,255)
GB[:]=[((vivid(b[0]),b[1]),(vivid(l[0]),l[1]),pv) for b,l,pv in GB]
GFULL[:]=[(vivid(g[0]),g[1]) for g in GFULL]
GS=0.76; GOB=462; GXS[:]=[250,540,830]
FALL[:]=[(x,y,vx,k,sc*1.35) for x,y,vx,k,sc in FALL]
# 3) заголовок розовый, другим шрифтом
def tl(s,fp,size,cy,wght=None,fill=255):
    f=ImageFont.truetype(fp,size)
    if wght: f.set_variation_by_axes([wght])
    d0=ImageDraw.Draw(Image.new('L',(9,9))); b=d0.textbbox((0,0),s,font=f); xb=d0.textbbox((0,0),'x',font=f)
    tw=b[2]-b[0]; x0=W/2-tw/2; xh=xb[3]-xb[1]; top=cy-xh/2
    L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text((x0-b[0],top-xb[1]),s,font=f,fill=255)
    pad=int(12*size/44)
    M=Image.new('L',(W,H),0); ImageDraw.Draw(M).rounded_rectangle([x0-6,top-pad,x0+tw+6,top+xh+pad],radius=14,fill=255)
    sh=np.clip(np.asarray(M.filter(ImageFilter.GaussianBlur(13)),np.float32)/255*1.25,0,1)*0.88
    return np.asarray(L,np.float32)/255,sh
PINK=np.float32([255,150,195])
TV={'A':[('что подарить на Новый Год',F+'Kurale-Regular.ttf',50,1395,None),('ПОДРУГЕ',F+'Kurale-Regular.ttf',108,1490,None)],
    'B':[('что подарить на Новый Год',F+'PlayfairDisplay-Italic%5Bwght%5D.ttf',50,1395,500),('ПОДРУГЕ',F+'PlayfairDisplay%5Bwght%5D.ttf',100,1490,800)],
    'C':[('что подарить на Новый Год',F+'MarckScript-Regular.ttf',58,1395,None),('Подруге',F+'MarckScript-Regular.ttf',130,1490,None)]}
def title(cv,t):
    for a,sh in TLV:
        cv[:]=cv*(1-sh[...,None]); cv[:]=cv*(1-a[...,None])+PINK*a[...,None]
# 4) «для тех, кто любит…» — её карты над головой
CS=[(11.84,'s/02.jpg'),(12.70,'s/13.jpg'),(14.06,'s/35.jpg')]
CI={k:load(ST+f,h=310) for k,f in CS}
room0=room
def room(fr,m,t):
    cv=room0(fr,m,t)
    if 11.5<=t<15.17:
        for k,f in CS:
            if t>=k: cur=k
        pass  # карты убраны (Лила 17.12): здесь будут её стоковые картинки
    return cv
def frame(t):
    i=int(round(t*FPS))
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    cv=room(fr,mask(i),t)
    return cv
out=P+'sek/k/p/'; os.makedirs(out,exist_ok=True)
for v in 'ABC':
    TLV=[tl(*x) for x in TV[v]]
    cv=frame(1.5); 
    if v=='A': pass
    Image.fromarray(cv.clip(0,255).astype(np.uint8)[:,97:983]).resize((443,960)).save(out+'t%s.jpg'%v,quality=88)
for n,t in (('2',4.2),('3',5.6),('4',8.5),('5',10.5),('5a',12.0),('5b',13.0),('5c',14.5)):
    SPK.clear() if 'SPK' in dir() else None
    cv=frame(t); subtitle(cv,[s for s0,s in CH if s0<=t][-1],SUBR)
    Image.fromarray(cv.clip(0,255).astype(np.uint8)[:,97:983]).resize((443,960)).save(out+'k%s.jpg'%n,quality=88)
print('ok')
