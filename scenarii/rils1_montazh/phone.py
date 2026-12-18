import sys; A=sys.argv[1:]; sys.argv=['r40.py']; exec(open('r40.py').read())
PBG2=np.float32([250,237,242])            # #FAEDF2
from PIL import ImageDraw as _D, ImageFont as _F
import glob as _g
_FN=_g.glob('/usr/share/fonts/**/Inter*SemiBold*.[ot]tf',recursive=True)[0]
PSW=574; PX0,PY0=222,235
def phone(cv,img):
    sw=PSW; sh=int(sw*2532/1170); b=int(sw*0.045); r=int(sw*0.16); PW,PH=sw+2*b,sh+2*b
    k=sw/1170; sbh=sh-int(2400*k)
    top=np.clip(img[40,40],0,255).astype(np.uint8)
    s=Image.new('RGB',(sw,sh),tuple(int(x) for x in top))
    s.paste(Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((sw,sh-sbh),Image.LANCZOS),(0,sbh))
    d=_D.Draw(s); lum=top.mean(); fg=(255,255,255) if lum<140 else (0,0,0)
    f=_F.truetype(_FN,int(sw*0.042)); d.text((int(sw*0.13),int(sbh*0.62)),'14:23',font=f,fill=fg,anchor='lm')
    x=int(sw*0.70); y=int(sbh*0.62)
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
CR=145; CX,CY=262,1405                    # кружок с Лилой
def krug(cv,fr):
    s=2*CR/860; c=cv2.resize(fr[470:1330,114:974],(2*CR,2*CR),interpolation=cv2.INTER_AREA)
    m=np.zeros((2*CR,2*CR),np.float32); cv2.circle(m,(CR,CR),CR,1,-1,cv2.LINE_AA)
    sh=np.zeros((H,W),np.float32); cv2.circle(sh,(CX+6,CY+12),CR,1,-1); sh=cv2.GaussianBlur(sh,(0,0),20)*0.3
    cv[:]=cv*(1-sh[...,None])+np.float32([150,90,110])*sh[...,None]
    ring=np.zeros((H,W),np.float32); cv2.circle(ring,(CX,CY),CR+6,1,-1,cv2.LINE_AA); cv[:]=cv*(1-ring[...,None])+255*ring[...,None]
    paste(cv,c,m,CX-CR,CY-CR)
def ph_scene(fr,t,img):
    cv=np.zeros((H,W,3),np.float32)+PBG2; phone(cv,img); krug(cv,fr)
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    return cv
out=[]
for t in map(float,A):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    for a,b,rec,t0_,t1_,*_ in AS:
        if a<=t<b: break
    img=appfr(rec,t0_+(t-a)*(t1_-t0_)/(b-a))
    out.append(np.clip(ph_scene(fr,t,img),0,255).astype(np.uint8)[:,97:983])
Image.fromarray(out[0]).save('phone1.jpg',quality=90)
from PIL import ImageDraw
im=Image.fromarray(out[0]).copy(); d=ImageDraw.Draw(im)
d.rectangle((767,797,885,1660),outline=(255,0,0),width=4); d.rectangle((38,1536,556,1690),outline=(0,0,255),width=4)
im.resize((443,960)).save('chk/phone1_z.jpg')
