import os
from PIL import Image
import numpy as np
K='frames/%04d.jpg';F='fr/%04d.jpg';miss=[]
def blur(p,o,w):
    a=np.asarray(Image.open(p).convert('RGB')).astype('float32');q=np.pad(a,((0,0),(w,w),(0,0)),'edge');c=np.cumsum(q,1);Image.fromarray(((c[:,2*w:]-c[:,:-2*w])[:,:1080]/(2*w)).clip(0,255).astype('uint8')).save(o,quality=93)
B={226:20,227:50,228:95,1100:80,1101:45,1102:18,1239:20,1240:50,1241:95}
os.makedirs('all',exist_ok=True)
for i in range(1350):
    o='all/%04d.jpg'%i
    if os.path.lexists(o): os.remove(o)
    p=(K if i<229 or 1100<=i<1242 else F)%i
    if not os.path.exists(p): miss.append(i); continue
    if i in B: blur(p,o,B[i])
    else: os.symlink(os.path.abspath(p),o)
print('missing',miss)
