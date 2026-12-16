from PIL import Image, ImageDraw, ImageFilter, ImageFont
import glob
W,H=1080,1920
me=Image.open('me160.png').convert('RGB'); scr=Image.open('scr.png').convert('RGB')
F=glob.glob('/usr/share/fonts/**/Inter*SemiBold*.[ot]tf',recursive=True)[0]
def phone(w):
    sw=w; sh=int(sw*2532/1170); b=int(w*0.045); r=int(w*0.16)
    PW,PH=sw+2*b,sh+2*b
    im=Image.new('RGBA',(PW+10,PH),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((PW-4,int(PH*.22),PW+6,int(PH*.33)),4,fill=(40,40,44))
    d.rounded_rectangle((0,0,PW-1,PH-1),r,fill=(28,28,30))
    d.rounded_rectangle((3,3,PW-4,PH-4),r-3,outline=(95,95,100),width=3)
    s=scr.resize((sw,sh),Image.LANCZOS)
    m=Image.new('L',(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),r-b,fill=255)
    im.paste(s,(b,b),m)
    iw=int(sw*0.3); ih=int(sw*0.085)
    d.rounded_rectangle((b+sw//2-iw//2,b+int(sw*0.03),b+sw//2+iw//2,b+int(sw*0.03)+ih),ih//2,fill=(0,0,0))
    return im
def put(bg,im,x,y,blur=35,alpha=140,dy=24):
    a=im.split()[3].point(lambda v:alpha if v>0 else 0)
    sh=Image.new('RGBA',(im.width+200,im.height+200),(0,0,0,0)); s2=Image.new('RGBA',im.size,(0,0,0,0)); s2.putalpha(a); sh.paste(s2,(100,100))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)),(x-100,y-100+dy)); bg.alpha_composite(im,(x,y))
def rounded(im,r,border=0):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=255)
    im=im.convert('RGBA'); im.putalpha(m)
    if not border: return im
    fr=Image.new('RGBA',(im.width+2*border,im.height+2*border),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,fr.width-1,fr.height-1),r+border,fill=(255,255,255,255)); fr.alpha_composite(im,(border,border)); return fr
def sub(bg,text,y=1500):
    f=ImageFont.truetype(F,60); d=ImageDraw.Draw(bg); tw=d.textlength(text,font=f); x=(W-tw)/2
    lay=Image.new('RGBA',bg.size,(0,0,0,0)); ImageDraw.Draw(lay).text((x,y),text,font=f,fill=(0,0,0,255),stroke_width=14,stroke_fill=(0,0,0,255))
    lay=lay.filter(ImageFilter.GaussianBlur(10)); bg.alpha_composite(lay); bg.alpha_composite(lay); d.text((x,y),text,font=f,fill='white')
