import random, math
from helpers import *
from PIL import ImageChops
alpha=Image.open('me160_a.png').convert('L')
def bgA():  # светлое розовое пространство
    g=Image.new('RGB',(W,H)); px=[]
    top=(255,214,226); bot=(244,160,190)
    d=ImageDraw.Draw(g)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((90,300,990,1500),fill=120)
    glow=glow.filter(ImageFilter.GaussianBlur(200))
    g=Image.composite(Image.new('RGB',(W,H),(255,240,245)),g,glow)
    return g.convert('RGBA')
def bgB():  # глубокое розовое пространство
    g=Image.new('RGB',(W,H)); d=ImageDraw.Draw(g)
    top=(196,74,120); bot=(120,30,70)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((140,250,940,1350),fill=150)
    glow=glow.filter(ImageFilter.GaussianBlur(220))
    g=Image.composite(Image.new('RGB',(W,H),(255,170,200)),g,glow)
    return g.convert('RGBA')
def snow(bg,seed,n=140,col=(255,255,255)):
    random.seed(seed)
    for layer,(cnt,rr,bl,al) in enumerate([(n,(3,6),1,200),(n//3,(8,14),4,150),(12,(20,34),12,90)]):
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        for _ in range(cnt):
            x=random.uniform(0,W); y=random.uniform(0,H); r=random.uniform(*rr)
            d.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(al*random.uniform(.6,1)),))
        bg.alpha_composite(L.filter(ImageFilter.GaussianBlur(bl)))
SPAN=1230
def me_circle(bg,cx,cy,R,ring=(255,255,255),pop=24):
    # кроп: голова у верхнего края, выезжает на pop px
    s=2*R/SPAN; ox=cx-540*s; oy=cy-R-(680-pop/s)*s+ (pop)  # head top(600)->cy-R-pop
    oy=(cy-R-pop)-600*s
    P=90; mp=Image.new('RGB',(me.width+2*P,me.height)); mp.paste(me,(P,0))
    mp.paste(me.crop((0,0,P,me.height)).transpose(Image.FLIP_LEFT_RIGHT),(0,0)); mp.paste(me.crop((me.width-P,0,me.width,me.height)).transpose(Image.FLIP_LEFT_RIGHT),(me.width+P,0))
    ap=Image.new('L',mp.size,0); ap.paste(alpha,(P,0)); ox-=P*s
    big=mp.resize((int(mp.width*s),int(mp.height*s)),Image.LANCZOS).convert('RGBA')
    am=ap.resize(big.size,Image.LANCZOS).point(lambda v:255 if v>160 else 0).filter(ImageFilter.GaussianBlur(1.5))
    full=Image.new('RGBA',(W,H),(0,0,0,0)); full.alpha_composite(big,(int(ox),int(oy)))
    fa=Image.new('L',(W,H),0); fa.paste(am,(int(ox),int(oy)))
    circ=Image.new('L',(W,H),0); ImageDraw.Draw(circ).ellipse((cx-R,cy-R,cx+R,cy+R),fill=255)
    upper=Image.new('L',(W,H),0); ImageDraw.Draw(upper).rectangle((cx-R,cy-R-pop-40,cx+R,cy),fill=255)
    m=ImageChops.lighter(circ,ImageChops.multiply(fa,upper))
    # тень
    sh=Image.new('RGBA',(W,H),(60,0,30,0)); sh.putalpha(circ.point(lambda v:90 if v else 0))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)),(0,18))
    # кольцо позади
    rl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(rl).ellipse((cx-R-7,cy-R-7,cx+R+7,cy+R+7),outline=ring+(255,),width=7)
    bg.alpha_composite(rl)
    full.putalpha(m); bg.alpha_composite(full)
    # передняя часть кольца (нижняя половина) поверх
    fr=rl.copy(); lo=Image.new('L',(W,H),0); ImageDraw.Draw(lo).rectangle((0,cy,W,H),fill=255)
    fr.putalpha(ImageChops.multiply(fr.split()[3],lo)); bg.alpha_composite(fr)
T='все иллюстрации ручная работа'
for name,bgf,ring,col in [('D',bgA,(255,255,255),(255,255,255)),('E',bgB,(255,214,226),(255,255,255))]:
    bg=bgf(); snow(bg,1)
    me_circle(bg,540,440,175,ring)
    p=phone(400); put(bg,p,(W-p.width)//2,660,alpha=120)
    snow(bg,7,n=25)  # немного снега поверх
    sub(bg,T,1555)
    bg.convert('RGB').save(name+'.jpg',quality=90)
    bg.convert('RGB').resize((270,480)).save(name+'_s.jpg')
