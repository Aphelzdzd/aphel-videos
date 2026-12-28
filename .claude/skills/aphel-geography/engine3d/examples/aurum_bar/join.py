# map frames (story.js) + people frames (film.html) -> all/; a short sideways blur hides each cut on the map side
import os,subprocess
from PIL import Image
import numpy as np
K='frames/%04d.jpg';F='../au/fr/%04d.jpg';N=1297;miss=[]
def blur(p,o,w):
    a=np.asarray(Image.open(p).convert('RGB')).astype('float32');q=np.pad(a,((0,0),(w,w),(0,0)),'edge');c=np.cumsum(q,1);Image.fromarray(((c[:,2*w:]-c[:,:-2*w])[:,:1080]/(2*w)).clip(0,255).astype('uint8')).save(o,quality=93)
B={136:20,137:50,138:95,702:95,703:50,704:20,882:20,883:50,884:95}
os.makedirs('all',exist_ok=True)
for i in range(N):
    o='all/%04d.jpg'%i
    if os.path.lexists(o): os.remove(o)
    p=(K if i<139 or 702<=i<885 else F)%i
    if not os.path.exists(p): miss.append(i); continue
    if i in B: blur(p,o,B[i])
    else: os.symlink(os.path.abspath(p),o)
print('missing',miss[:20],len(miss))
