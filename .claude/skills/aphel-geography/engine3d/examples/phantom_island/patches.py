patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',6,6,108,-7,142,28,440,90)
patch('D',8,8,122.4,5.6,130.2,12.4,620,130)
_m,_e=mosaic,elev; last=[None]
def mosaic(k,z,*b):
    if k=='ele': last[0]=b
    return _m(k,z,*b)
def elev(im):
    e=_e(im); lo=_e(_m('ele',8,*last[0])); lo=blur(lo,1.6); lo=np.asarray(Image.fromarray(lo).resize((e.shape[1],e.shape[0]),Image.BICUBIC)); return np.where(e>0.5,e,np.minimum(lo,-1.5)).astype(np.float32)
patch('E',11,10,124.9,10.05,126.55,11.35,420,110)
