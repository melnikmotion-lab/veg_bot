import sys; A=sys.argv[1:]; sys.argv=['r40.py']; exec(open('r40.py').read())
HS2=0.6; HX2=int(544-HS2*540); HY2=int(1545-HS2*520)
def her(cv,fr,t,shadow=True):
    m=cv2.resize(cv2.imread('mask2/%05d.png'%int(round(t*30)),0),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
    rgb=cv2.resize(fr,None,fx=HS2,fy=HS2,interpolation=cv2.INTER_AREA); a=cv2.resize(m,None,fx=HS2,fy=HS2,interpolation=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(a,(0,0),18)*0.25; paste(cv,np.zeros_like(rgb)+np.float32([120,50,80]),sh,HX2+10,HY2+10); paste(cv,rgb,a,HX2,HY2)
NEW={28.38:(0.62,1000,700),29.98:(0.50,1300,700),30.72:(0.62,1000,700),31.60:(0.50,1380,700),32.68:(0.75,450,560)}
AS=[(a,b,r,t0,t1,*NEW.get(a,(s,ay,fy)),ex) for a,b,r,t0,t1,s,ay,fy,ex in AS]
out=[]
for t in map(float,A):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    out.append(Image.fromarray(np.clip(render(fr,int(round(t*30)),t),0,255).astype(np.uint8)[:,97:983]))
c=Image.new('RGB',(232*len(out),500),'white')
for i,im in enumerate(out): c.paste(im.resize((222,480)),(i*232,20))
c.save('varA.jpg',quality=85)
