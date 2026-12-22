import subprocess,os,glob,numpy as np
from PIL import Image
D='/tmp/claude-0/s/947371704263/scratchpad/kar/vid/'
os.chdir(D)
from comp import frame
V='/tmp/claude-0/s/947371704263/scratchpad/zap/10A7SSX23chCX69skjncR138ydpNIyw7D.mp4'
# (src start, src end, speed, hold after (s), text idx)
SEG=[(48.8,56.3,1.3,0,0),(68.6,73.8,1.0,0,1),(129.8,132.3,1.0,0,2),(158.4,162.4,1.0,0,2),
     (119.9,121.0,1.0,2.0,3),(117.0,119.6,1.0,0.8,4)]
FPS=30; XF=0.3
os.makedirs('src',exist_ok=True)
segs=[]
for k,(a,b,sp,hold,ti) in enumerate(SEG):
    pat='src/s%d_%%04d.jpg'%k
    if not glob.glob('src/s%d_*.jpg'%k):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',V,'-vf','fps=60,scale=-2:820','-q:v','2',pat],check=True)
    fs=sorted(glob.glob('src/s%d_*.jpg'%k))
    n=int(round((b-a)/sp*FPS))
    seq=[fs[min(len(fs)-1,int(i*sp*60/FPS))] for i in range(n)]+[fs[-1]]*int(hold*FPS)
    segs.append((seq,ti))
# timeline with crossfades
out=[]  # list of (fileA,fileB,mix,textweights)
starts=[];t=0
for seq,ti in segs: starts.append(t); t+=len(seq)-int(XF*FPS)
total=t+int(XF*FPS)
os.makedirs('out',exist_ok=True)
for f in glob.glob('out/*.png'): os.remove(f)
x=int(XF*FPS)
# text change times: start of each segment whose text differs from previous
tchg=[(starts[i],segs[i][1]) for i in range(len(segs)) if i==0 or segs[i][1]!=segs[i-1][1]]
def textw(fi):
    w={}
    for j,(s0,ti) in enumerate(tchg):
        if j==0: fin=1.0
        else: fin=np.clip((fi-s0-0.15*FPS)/(0.35*FPS),0,1)
        e=tchg[j+1][0] if j+1<len(tchg) else 10**9
        fout=np.clip((e-fi)/(0.25*FPS),0,1)
        v=min(fin,fout)
        if v>0: w[ti]=v
    return list(w.items())
cache={}
def img(p):
    if p not in cache:
        if len(cache)>40: cache.clear()
        cache[p]=Image.open(p).convert('RGB')
    return cache[p]
for fi in range(total):
    act=[(i,fi-starts[i]) for i in range(len(segs)) if 0<=fi-starts[i]<len(segs[i][0])]
    if len(act)==1:
        i,l=act[0]; fr=img(segs[i][0][l])
    else:
        (i,l),(j,m)=act[0],act[1]; al=m/x
        fr=Image.blend(img(segs[i][0][l]),img(segs[j][0][m]),min(1,al))
    frame(fr,textw(fi)).save('out/%04d.png'%fi)
print(total,total/FPS)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','out/%04d.png','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','slajd_telefon.mp4'],check=True)
