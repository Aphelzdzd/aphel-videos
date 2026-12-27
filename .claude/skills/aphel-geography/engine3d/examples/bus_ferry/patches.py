patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',6,6,108,0,142,28,440,90)
patch('D',8,8,116.3,4.3,127.6,19.4,640,120)
# close-ups borrow their sea depth from the same z8 data as D, so no square shows from far away
_m,_e=mosaic,elev; last=[None]
def mosaic(k,z,*b):
    if k=='ele': last[0]=b
    return _m(k,z,*b)
def elev(im):
    e=_e(im); lo=_e(_m('ele',8,*last[0])); lo=blur(lo,1.6); lo=np.asarray(Image.fromarray(lo).resize((e.shape[1],e.shape[0]),Image.BICUBIC)); return np.where(e>0.5,e,np.minimum(lo,-1.5)).astype(np.float32)
patch('N',12,11,123.80,12.20,124.60,12.90,420,110)
patch('J',14,14,124.90,11.24,125.05,11.37,360,90)
patch('L',12,11,124.90,9.55,125.70,10.40,420,110)
