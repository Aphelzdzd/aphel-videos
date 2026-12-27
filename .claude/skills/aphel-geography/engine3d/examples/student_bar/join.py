import os
from PIL import Image
import numpy as np
K='../k2/frames/%04d.jpg';F='fr/%04d.jpg';miss=[]
def blur(p,o,w):
    a=np.asarray(Image.open(p).convert('RGB')).astype('float32');q=np.pad(a,((0,0),(w,w),(0,0)),'edge');c=np.cumsum(q,1);Image.fromarray(((c[:,2*w:]-c[:,:-2*w])[:,:1080]/(2*w)).clip(0,255).astype('uint8')).save(o,quality=93)
B={219:20,220:50,221:95,937:80,938:45,939:18,997:20,998:50,999:95,1081:80,1082:45,1083:18,1134:20,1135:50,1136:95}
os.makedirs('all',exist_ok=True)
for i in range(1338):
    o='all/%04d.jpg'%i
    if os.path.lexists(o): os.remove(o)
    k=i<222 or 937<=i<1000 or 1081<=i<1137; p=(K if k else F)%i
    if not os.path.exists(p): miss.append(i); continue
    if i in B: blur(p,o,B[i])
    else: os.symlink(os.path.abspath(p),o)
print('missing',miss)
