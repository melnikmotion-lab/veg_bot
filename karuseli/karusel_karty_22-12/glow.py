import math,subprocess,sys
src=open('v6.html').read()
def burst(cx,cy,r1,r2,n,col,rot=0):
    p=[]
    for i in range(2*n):
        a=math.pi*i/n+rot; r=r1 if i%2==0 else r2
        p.append('%.1f,%.1f'%(cx+r*math.cos(a),cy+r*math.sin(a)))
    return '<polygon points="%s" fill="%s"/>'%(' '.join(p),col)
def scallop(cx,cy,r,n,col):
    s=''
    for i in range(n):
        a=2*math.pi*i/n
        s+='<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'%(cx+r*math.cos(a),cy+r*math.sin(a),r*math.sin(math.pi/n)*1.35,col)
    return s+'<circle cx="%d" cy="%d" r="%d" fill="%s"/>'%(cx,cy,r,col)
sh='filter:drop-shadow(0 5px 4px rgba(120,40,70,.28))'
def layer(inner):
    return '<svg width="1080" height="1350" style="position:absolute;left:0;top:0;%s">%s</svg>'%(sh,inner)
cx,cy=500,850
A=(layer(burst(cx,cy,410,320,18,'#fbdbe6'))+layer(burst(cx,cy,360,285,18,'#f7bcd0',math.pi/18))
   +layer(burst(cx,cy,310,250,18,'#f29ab8')))
def sil(src_,l,t,w,r,dx,dy,col):
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;aspect-ratio:560/810;transform:rotate(%ddeg);'
     'background:%s;-webkit-mask:url(%s) center/100%% 100%% no-repeat;mask:url(%s) center/100%% 100%% no-repeat;'
     'filter:drop-shadow(0 4px 4px rgba(120,40,70,.3))"></div>')%(l+dx,t+dy,w,r,col,src_,src_)
B=''.join(sil('box_yaz.webp',170,540,390,-12,dx,dy,c)+sil('box_sad.webp',380,600,450,6,dx,dy,c)
   for dx,dy,c in [(-54,48,'#fbdbe6'),(-36,32,'#f7bcd0'),(-18,16,'#f29ab8')])
B=layer(scallop(cx,cy,330,22,'#fbdbe6'))+B
arrow=('<svg width="190" height="120" viewBox="0 0 190 120" style="position:absolute;right:20px;bottom:40px;'
 'filter:drop-shadow(0 5px 4px rgba(120,40,70,.35))"><path d="M10 45 H110 V15 L180 60 L110 105 V75 H10 Z" '
 'fill="#e4608f" stroke="#fff" stroke-width="9" stroke-linejoin="round" paint-order="stroke"/></svg>')
for k,G in [('g1',A),('g2',B)]:
    s=src.replace('rotate(3.0deg) scale(0.92)">','rotate(3.0deg) scale(0.92)">'+G,1)
    s=s.replace('</body>',arrow+'</body>')
    open(k+'.html','w').write(s); subprocess.run(['node','shot.js',k])
from PIL import Image,ImageDraw,ImageFont
W,H=540,675;g=Image.new('RGB',(W*2+30,H+20),'white');d=ImageDraw.Draw(g)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
for i,k in enumerate(['g1','g2']):
    x=10+i*(W+10);g.paste(Image.open(k+'.png').convert('RGB').resize((W,H)),(x,10))
    d.rectangle([x,10,x+60,66],fill='black');d.text((x+16,16),str(i+1),fill='white',font=f)
g.save('glow2.jpg',quality=88)
