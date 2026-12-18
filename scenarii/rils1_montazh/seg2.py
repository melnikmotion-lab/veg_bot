import numpy as np,cv2,subprocess,sys,mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/tmp/claude-0/s/947371704263/scratchpad/models/multi.tflite'),output_confidence_masks=True))
w,h=540,960; T0=float(sys.argv[1]); D=float(sys.argv[2])
p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(T0),'-t',str(D),'-i','r1.mov','-vf',f'scale={w}:{h},format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
i=int(round(T0*30)); PM=None; K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))
while True:
    raw=p.stdout.read(w*h*3)
    if len(raw)<w*h*3: break
    f=np.frombuffer(raw,np.uint8).reshape(h,w,3)
    cm=[c.numpy_view().squeeze().astype(np.float32) for c in seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(f))).confidence_masks]
    body=cm[1]+cm[2]+cm[3]+cm[4]
    near=cv2.erode(cv2.dilate((body>0.5).astype(np.uint8),K),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(np.float32)
    pa=body+cm[5]*near
    PM=pa if PM is None else PM*0.35+pa*0.65
    a=np.clip((PM-0.4)/0.2,0,1)
    n_,lab,st_,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8),8)
    if n_>1: big=1+np.argmax(st_[1:,cv2.CC_STAT_AREA]); a=a*cv2.dilate((lab==big).astype(np.uint8),np.ones((7,7),np.uint8))
    cv2.imwrite(f'mask2/{i:05d}.png',(cv2.GaussianBlur(a,(0,0),1.2)*255).astype(np.uint8)); i+=1
print(i)
