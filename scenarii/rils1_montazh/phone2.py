import sys; ARG=sys.argv[1:]; sys.argv=['phone.py','0']
src=open('phone.py').read().split('out=[]')[0]; exec(src)
def recfr(path,t):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v','1','-vf','scale=1170:2532','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(2532,1170,3).astype(np.float32)
def phone_full(cv,img):
    sw=PSW; sh=int(sw*2532/1170); b=int(sw*0.045); r=int(sw*0.16); PW,PH=sw+2*b,sh+2*b
    img=img.copy(); SB=174; img[:SB]=img[8,585]       # её строка состояния (красная запись, «TELEGRAM») — закрываем и рисуем свою
    s=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((sw,sh),Image.LANCZOS)
    k=sw/1170; sbh=int(SB*k); d=_D.Draw(s); fg=(0,0,0) if img[8,585].mean()>140 else (255,255,255)
    f=_F.truetype(_FN,int(sw*0.042)); y=int(sbh*0.58); d.text((int(sw*0.13),y),'14:23',font=f,fill=fg,anchor='lm')
    x=int(sw*0.70)
    for i in range(4): h=4+i*3; d.rectangle((x+i*7,y+6-h,x+i*7+4,y+6),fill=fg)
    for rr_ in (14,9,4): d.arc((x+40-rr_,y+2-rr_,x+40+rr_,y+2+rr_),225,315,fill=fg,width=3)
    d.rounded_rectangle((x+62,y-7,x+92,y+7),4,outline=fg,width=2); d.rectangle((x+65,y-4,x+84,y+4),fill=fg); d.rectangle((x+93,y-3,x+95,y+3),fill=fg)
    im=Image.new('RGBA',(PW+10,PH),(0,0,0,0)); d=_D.Draw(im)
    d.rounded_rectangle((PW-4,int(PH*.22),PW+6,int(PH*.33)),4,fill=(40,40,44))
    d.rounded_rectangle((0,0,PW-1,PH-1),r,fill=(28,28,30))
    d.rounded_rectangle((3,3,PW-4,PH-4),r-3,outline=(95,95,100),width=3)
    m=Image.new('L',(sw,sh),0); _D.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),r-b,fill=255); im.paste(s,(b,b),m)
    iw=int(sw*0.3); ih=int(sw*0.085)
    d.rounded_rectangle((b+sw//2-iw//2,b+int(sw*0.03),b+sw//2+iw//2,b+int(sw*0.03)+ih),ih//2,fill=(0,0,0))
    A_=np.asarray(im,np.float32); al=A_[...,3]/255
    alp=np.pad(al,100); sh_=cv2.GaussianBlur(alp,(0,0),30)*0.35; paste(cv,np.zeros(alp.shape+(3,),np.float32)+np.float32([150,90,110]),sh_,PX0-100,PY0-76)
    paste(cv,A_[...,:3],al,PX0,PY0)
PSW=520; PX0,PY0=290,240
CR=130; CX,CY=262,1300
ZA='../zap/10A7SSX23chCX69skjncR138ydpNIyw7D.mp4'
t,rt=float(ARG[0]),float(ARG[1]); rp=ARG[2] if len(ARG)>2 else ZA
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
cv=np.zeros((H,W,3),np.float32)+PBG2; phone_full(cv,recfr(rp,rt)); krug(cv,fr)
s_=cur_sub(t)
if s_: subtitle(cv,s_,SUBR)
o=np.clip(cv,0,255).astype(np.uint8)[:,97:983]
Image.fromarray(o).save('phone2.jpg',quality=90)
from PIL import ImageDraw
im=Image.fromarray(o).copy(); d=ImageDraw.Draw(im)
d.rectangle((767,797,885,1660),outline=(255,0,0),width=4); d.rectangle((38,1536,556,1690),outline=(0,0,255),width=4)
im.resize((443,960)).save('chk/phone2_z.jpg')
