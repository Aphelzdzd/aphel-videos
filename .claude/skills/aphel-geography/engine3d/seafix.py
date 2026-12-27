# close-up patches: keep the sharp land, take the sea (colour and depth) from the wide map so no square shows
import json,sys,numpy as np
from PIL import Image,ImageFilter
from concurrent.futures import ThreadPoolExecutor
Image.MAX_IMAGE_PIXELS=None
d,big=sys.argv[1],sys.argv[2];M=json.load(open(f'{d}/data/meta.json'));C=M[big];im=Image.open(f'{d}/data/{big}.jpg');hc=np.fromfile(f'{d}/data/{big}.bin','<f4').reshape(C['gh'],C['gw'])
for n in sys.argv[3:]:
    q=M[n];b=q['box'];c=C['box'];f=lambda x,y:((x-c[0])/(c[2]-c[0]),(y-c[1])/(c[3]-c[1]))
    (x0,y0),(x1,y1)=f(b[0],b[1]),f(b[2],b[3]);W,H=q['w'],q['h']
    sea=im.resize((W,H),Image.BICUBIC,box=(x0*C['w'],y0*C['h'],x1*C['w'],y1*C['h']))
    h=np.fromfile(f'{d}/data/{n}.bin','<f4').reshape(q['gh'],q['gw']);hC=np.asarray(Image.fromarray(hc).resize((q['gw'],q['gh']),Image.BILINEAR,box=(x0*C['gw'],y0*C['gh'],x1*C['gw'],y1*C['gh'])))
    m=Image.fromarray(((h>1.5)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(W/500))
    a=np.clip((np.asarray(m)/255-.18)/.4,0,1)[...,None].astype(np.float32)
    o=np.asarray(Image.open(f'{d}/data/{n}.jpg')).astype(np.float32)*a+np.asarray(sea).astype(np.float32)*(1-a)
    Image.fromarray(o.astype(np.uint8)).save(f'{d}/data/{n}.jpg',quality=93)
    np.where(h>1.5,h,np.minimum(hC,0)).astype('<f4').tofile(f'{d}/data/{n}.bin');print(n,'land',round(float((h>1.5).mean()),2))
