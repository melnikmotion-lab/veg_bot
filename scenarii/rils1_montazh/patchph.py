import sys; sys.argv=['r40.py']; exec(open('ph40.py').read())
A,B=int(28.38*30)-2,int(30.95*30)+2; N=int(END*FPS)
old=subprocess.Popen(['ffmpeg','-v','error','-i','v_rils1_0-40.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
src=subprocess.Popen(['ffmpeg','-v','error','-ss',str(A/FPS),'-i','r1.mov','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','886x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','v2.mp4'],stdin=subprocess.PIPE)
for fi in range(N):
    o=old.stdout.read(886*1920*3)
    if len(o)<886*1920*3: break
    if A<=fi<=B:
        fr=np.frombuffer(src.stdout.read(W*H*3),np.uint8).reshape(H,W,3).astype(np.float32)
        o=np.clip(render(fr,fi,fi/FPS),0,255).astype(np.uint8)[:,97:983].copy().tobytes()
    enc.stdin.write(o)
enc.stdin.close(); enc.wait()
subprocess.run(['ffmpeg','-v','error','-y','-i','v2.mp4','-f','f32le','-ar','48000','-ac','2','-i','a40.f32','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','rils1_0-40.mp4'])
print('ok')
