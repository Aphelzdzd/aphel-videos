# colour the empty parts of a baked picture, so no dark seams show from far away
import sys,numpy as np
from PIL import Image
f=sys.argv[1]; a=np.asarray(Image.open(f)).astype(np.float32); m=(a.sum(2)>9).astype(np.float32)[...,None]; P=[(a*m,m)]
while P[-1][0].shape[0]>4: c,w=P[-1]; h=c.shape[0]//2; r=lambda x:x[:h*2,:h*2].reshape(h,2,h,2,-1).sum((1,3)); C,W_=r(c),r(w); s=np.maximum(W_,1e-6); k=np.minimum(W_,1); P.append((C/s*k,k))
o=P[-1][0]/np.maximum(P[-1][1],1e-6)
for c,w in P[-2::-1]: n=c.shape[0]; u=np.repeat(np.repeat(o,2,0),2,1); u=np.pad(u,((0,max(0,n-u.shape[0])),(0,max(0,n-u.shape[1])),(0,0)),mode='edge')[:n,:n]; o=c+u*(1-w)
Image.fromarray(o.clip(0,255).astype('uint8')).save(f,quality=93,subsampling=0)
