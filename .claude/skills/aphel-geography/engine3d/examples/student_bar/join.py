import os
from PIL import Image
import numpy as np
K='../k2/frames/%04d.jpg';F='fr/%04d.jpg';miss=[]
def blur(p,o,w):
    a=np.asarray(Image.open(p).convert('RGB')).astype('float32');q=np.pad(a,((0,0),(w,w),(0,0)),'edge');c=np.cumsum(q,1);Image.fromarray(((c[:,2*w:]-c[:,:-2*w])[:,:1080]/(2*w)).clip(0,255).astype('uint8')).save(o,quality=93)
B={191:20,192:50,193:95,941:80,942:45,943:18,1009:20,1010:50,1011:95,1098:80,1099:45,1100:18,1154:20,1155:50,1156:95}
os.makedirs('all',exist_ok=True)
for i in range(1335):
    o='all/%04d.jpg'%i
    if os.path.lexists(o): os.remove(o)
    k=i<194 or 941<=i<1012 or 1098<=i<1157; p=(K if k else F)%i
    if not os.path.exists(p): miss.append(i); continue
    if i in B: blur(p,o,B[i])
    else: os.symlink(os.path.abspath(p),o)
print('missing',miss)
