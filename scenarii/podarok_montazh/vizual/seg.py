import mediapipe as mp, numpy as np, sys
from PIL import Image
from mediapipe.tasks.python import vision, BaseOptions
opt=vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/tmp/claude-0/s/947371704263/scratchpad/models/multi.tflite'),output_confidence_masks=True)
seg=vision.ImageSegmenter.create_from_options(opt)
im=np.array(Image.open(sys.argv[1]).convert('RGB'))
r=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=im))
bg=r.confidence_masks[0].numpy_view()
a=np.clip((1-np.squeeze(bg))*255,0,255).astype("uint8")
Image.fromarray(a).save(sys.argv[2])
