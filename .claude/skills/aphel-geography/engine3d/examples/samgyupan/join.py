import json
import os
from PIL import Image
import numpy as np
K='frames/%04d.jpg';F='fr/%04d.jpg';miss=[]
def blur(p,o,w):
    a=np.asarray(Image.open(p).convert('RGB')).astype('float32');q=np.pad(a,((0,0),(w,w),(0,0)),'edge');c=np.cumsum(q,1);Image.fromarray(((c[:,2*w:]-c[:,:-2*w])[:,:1080]/(2*w)).clip(0,255).astype('uint8')).save(o,quality=93)
RG=json.load(open('maps.json'));N=1338;B={}
for x,y in RG:
    B.update({x:95,x+1:50,x+2:20,y-3:20,y-2:50,y-1:95})
os.makedirs('all',exist_ok=True)
for i in range(N):
    o='all/%04d.jpg'%i
    if os.path.lexists(o): os.remove(o)
    p=(K if any(x<=i<y for x,y in RG) else F)%i
    if not os.path.exists(p): miss.append(i); continue
    if i in B: blur(p,o,B[i])
    else: os.symlink(os.path.abspath(p),o)
print('missing',miss)
