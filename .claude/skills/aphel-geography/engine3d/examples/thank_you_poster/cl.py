from PIL import Image;import numpy as np
a=np.asarray(Image.open('r.png')).astype(float).copy();a[...,3]=np.clip((a[...,3]-9)/246*255,0,255);Image.fromarray(a.round().astype('uint8')).save('r.png')
