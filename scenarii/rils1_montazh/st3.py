# стоковые картинки к «покопаться в себе / визуальное искусство / психотерапию» — над головой, по одной
def _ld(f):
    im=Image.open(f).convert('RGBA'); h=300; return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
ST3=[(11.84,_ld('stok_kopatsya.png')),(12.70,_ld('stok_iskusstvo.jpg')),(14.18,_ld('stok_terapiya.jpg'))]
ST3_END=15.17
def pop2(cv,img,t0,t1,t,cx,cy):
    if t<t0 or t>=t1: return
    p=min(1,(t-t0)/0.23); q=1-(1-p)**3; sc=0.85+0.15*q; al=min(1,p*2.5)*min(1,(t1-t)/0.2)
    s=img.resize((int(img.width*sc),int(img.height*sc)),Image.BICUBIC)
    a=np.asarray(s,np.float32); A=a[...,3:]/255*al
    x0=int(cx-s.width/2); y0=int(cy-s.height/2)
    cv[y0:y0+s.height,x0:x0+s.width]=cv[y0:y0+s.height,x0:x0+s.width]*(1-A)+a[...,:3]*A
def put_st3(cv,t):
    for i,(t0,img) in enumerate(ST3):
        t1=ST3[i+1][0]+0.12 if i+1<len(ST3) else ST3_END
        pop2(cv,img,t0,t1,t,540,352)
