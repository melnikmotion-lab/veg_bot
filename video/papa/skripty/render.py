import numpy as np,subprocess,json,sys,math,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
V=sys.argv[1]; D='papa/'
ZAD=V.endswith('_zad'); V=V.replace('_zad','')
if ZAD: import zad3 as zad, erase
ev=json.load(open(D+'events.json'))
W,H=1080,1920
for e in ev:
    e['pic']=Image.open(D+f"pics/{e['i']}.png").convert('RGBA')
    x0,y0,x1,y1=e['box']; e['c']=((x0+x1)/2,(y0+y1)/2); e['wh']=(x1-x0,y1-y0)
    e['side']=-1 if e['c'][0]<W/2 else 1
    e['mask']=e['pic'].getchannel('A')
    random.seed(e['i']); e['rnd']=random.random()
def ease_back(p,s=1.6): p-=1; return p*p*((s+1)*p+s)+1
def ease_out(p): return 1-(1-p)**3
FL=7  # flight frames
def place(img,layer,cx,cy):
    img.paste(layer,(int(cx-layer.width/2),int(cy-layer.height/2)),layer)
def xform(pic,sc,rot,alpha=1):
    w,h=pic.size; im=pic.resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.BICUBIC)
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
    if alpha<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
    return im
def outside(layer,e,pos):
    # cut picture mask out of a layer placed with top-left pos, so baked picture stays visible
    m=Image.new('L',layer.size,0); x0,y0=e['box'][0]-pos[0],e['box'][1]-pos[1]
    m.paste(e['mask'],(x0,y0)); a=ImageChops.multiply(layer.getchannel('A'),ImageChops.invert(m))
    layer=layer.copy(); layer.putalpha(a); return layer
def star(sz,col=(255,255,255,255)):
    s=max(2,int(sz)); im=Image.new('RGBA',(s*2,s*2),(0,0,0,0)); d=ImageDraw.Draw(im)
    pts=[]
    for k in range(8):
        r=s if k%2==0 else s*0.28; a=k*math.pi/4-math.pi/2; pts.append((s+r*math.cos(a),s+r*math.sin(a)))
    d.polygon(pts,fill=col); return im
# ---- scrapbook assets
def paper(e):
    w,h=e['wh'];pad=26;P=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0));d=ImageDraw.Draw(P)
    d.rectangle([0,0,P.width-1,P.height-1],fill=(250,246,236,255))
    for x in range(0,P.width,22): d.line([(x,0),(x,P.height)],fill=(214,222,236,255),width=2)
    for y in range(0,P.height,22): d.line([(0,y),(P.width,y)],fill=(214,222,236,255),width=2)
    sh=Image.new('RGBA',(P.width+40,P.height+40),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([20,26,P.width+20,P.height+26],fill=(0,0,0,70))
    sh=sh.filter(ImageFilter.GaussianBlur(9)); sh.paste(P,(20,20),P)
    return sh.rotate(-3+6*e['rnd']-3,Image.BICUBIC,expand=True)
def tape(e):
    w=int(min(220,e['wh'][0]*0.45));h=54;T=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(T)
    pts=[(0,0)]+[(w,0)]+[(w-(6 if k%2 else 0),k*h/8) for k in range(9)]+[(0+(6 if k%2 else 0),h-k*h/8) for k in range(9)]
    d.polygon([(0,0),(w,0)]+[(w-(7 if k%2 else 0),k*h/8) for k in range(1,9)]+[(7 if k%2 else 0,h-k*h/8) for k in range(1,9)],fill=(238,160,185,205))
    return T.rotate(-7+14*e['rnd'],Image.BICUBIC,expand=True)
# ---- doodle outline
def doodle(e,prog):
    w,h=e['wh'];pad=40;L=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0));d=ImageDraw.Draw(L)
    random.seed(e['i']*7); pts=[]
    per=2*(w+h); n=60
    for loop in range(2):
        o=14+loop*9
        for k in range(n):
            s=k/n*per
            if s<w: x,y=s,0
            elif s<w+h: x,y=w,s-w
            elif s<2*w+h: x,y=w-(s-w-h),h
            else: x,y=0,h-(s-2*w-h)
            dx=-o if x<=0 else (o if x>=w else 0); dy=-o if y<=0 else (o if y>=h else 0)
            pts.append((pad+x+dx+random.uniform(-4,4),pad+y+dy+random.uniform(-4,4)))
    m=int(len(pts)*min(1,prog))
    if m>1: d.line(pts[:m],fill=(255,255,255,235),width=6,joint='curve')
    return L,(e['box'][0]-pad,e['box'][1]-pad)
assets={}
def overlays(img,n):
    for e in ev:
        i=e['i']; r=n-i; end=e['end']
        if r<-FL or (r>40 and not (V=='skrap' and n<end)): continue
        if n>=end: continue
        cx,cy=e['c']
        # flight pose
        if r<0 or (i==0 and n<FL):
            p=(r+FL)/FL if i>0 else (n+1)/FL
            if V=='naklejka':
                q=ease_out(p); sc=1.6-0.6*q; rot=(-10+20*e['rnd'])*(1-q); ox,oy=0,-60*(1-q); al=min(1,p*2.5)
            elif V=='skrap':
                q=ease_back(p,1.3); sc=1.0+0.15*(1-p); rot=8*e['side']*(1-q); ox,oy=0,300*(1-q); al=min(1,p*3)
            else:
                q=ease_back(p,1.2); sc=1.0+0.1*(1-p); rot=-12*e['side']*(1-q); ox,oy=e['side']*-1*-420*(1-q)*1,0; al=min(1,p*3)
            # behind
            if V=='naklejka':
                b=xform(sticker(e),sc,rot,al); place(img,b,cx+ox,cy+oy)
            if V=='skrap':
                b=xform(get(e,'paper',paper),sc,rot,al); place(img,b,cx+ox,cy+oy)
            place(img,xform(e['pic'],sc,rot,al),cx+ox,cy+oy)
            continue
        r2=r if i>0 else n-FL
        # landed: bounce (scale>=1 covers baked picture)
        if V=='naklejka':
            if r2<10:
                fade=1-max(0,(r2-3)/7); b=sticker(e)
                b=outside_center(b,e,fade); 
            if r2<6: place(img,xform(e['pic'],1+0.06*math.sin(math.pi*r2/6),0),cx,cy)
            if r2<12:
                k=r2/12
                random.seed(i)
                for s in range(7):
                    a=s/7*2*math.pi+random.uniform(-.3,.3); w,h=e['wh']
                    R=0.5*math.hypot(w,h)*0.8+90*ease_out(k)
                    place(img,star(32*(1-k)+3),cx+R*math.cos(a)*w/math.hypot(w,h)*1.3,cy+R*math.sin(a)*h/math.hypot(w,h)*1.3)
        elif V=='skrap':
            P=get(e,'paper',paper); pos=(int(cx-P.width/2),int(cy-P.height/2))
            Pc=get(e,'paperc',lambda e:outside(P,e,pos))
            img.paste(Pc,pos,Pc)
            if r2<6: place(img,xform(e['pic'],1+0.05*math.sin(math.pi*r2/6),0),cx,cy)
            if r2>=2:
                T=get(e,'tape',tape); k=min(1,(r2-2)/4); sc=1.4-0.4*ease_out(k)
                place(img,xform(T,sc,0,min(1,k*2)),cx+(e['rnd']-0.5)*e['wh'][0]*0.4,e['box'][1]+4-20*(1-k))
        else:
            if r2<6: place(img,xform(e['pic'],1+0.05*math.sin(math.pi*r2/6),0),cx,cy)
            if r2<30:
                L,pos=doodle(e,r2/9); fade=1-max(0,(r2-20)/10)
                if fade<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*fade)))
                img.paste(L,pos,L)
            if 2<=r2<22:
                k=(r2-2)/20; s=star(30*math.sin(math.pi*min(1,k*3))**0.5 if k<0.34 else 30*(1-(k-0.34)/0.66)+4)
                place(img,s,e['box'][2] if e['side']<0 else e['box'][0],e['box'][1])
def get(e,key,fn):
    if key not in e: e[key]=fn(e)
    return e[key]
def sticker(e):
    if 'st' not in e:
        m=e['mask']; pad=14; M=Image.new('L',(m.width+2*pad,m.height+2*pad),0); M.paste(m,(pad,pad))
        M=M.filter(ImageFilter.MaxFilter(2*pad-1)).filter(ImageFilter.GaussianBlur(1.5))
        S=Image.new('RGBA',M.size,(255,255,255,0)); S.putalpha(M); e['st']=S
    return e['st']
def outside_center(b,e,fade):
    cx,cy=e['c']; pos=(int(cx-b.width/2),int(cy-b.height/2)); L=outside(b,e,pos)
    if fade<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*fade)))
    img_cur.paste(L,pos,L)
dec=subprocess.Popen(['ffmpeg','-v','error','-i',D+'src/papa.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
lim=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+f'v_{V}{"_zad" if ZAD else ""}.mp4'],stdin=subprocess.PIPE)
n=0
while n<lim:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    img_cur=Image.frombytes('RGB',(W,H),b)
    if ZAD: img_cur=erase.erase(img_cur,n); zad.behind(img_cur,n,ev)
    overlays(img_cur,n)
    enc.stdin.write(img_cur.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
