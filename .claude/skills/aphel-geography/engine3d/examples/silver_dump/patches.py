patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',6,6,108,0,142,28,440,90)
patch('D',8,8,117.4,11.6,123.6,16.8,480,120)
_m,_e=mosaic,elev; last=[None]
def mosaic(k,z,*b):
    if k=='ele': last[0]=b
    return _m(k,z,*b)
def elev(im):
    e=_e(im); lo=_e(_m('ele',8,*last[0])); lo=blur(lo,1.6); lo=np.asarray(Image.fromarray(lo).resize((e.shape[1],e.shape[0]),Image.BICUBIC)); return np.where(e>0.5,e,np.minimum(lo,-1.5)).astype(np.float32)
patch('L',13,12,119.80,13.55,120.45,14.05,520,120)
patch('L',12,12,120.28,14.08,120.98,14.72,520,110)
