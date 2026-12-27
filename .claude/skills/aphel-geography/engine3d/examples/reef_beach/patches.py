patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',6,6,108,0,142,28,380,90)
patch('D',9,9,120.4,10.6,125.2,14.6,460,120)
_m,_e=mosaic,elev; last=[None]
def mosaic(k,z,*b):
    if k=='ele': last[0]=b
    return _m(k,z,*b)
def elev(im):
    e=_e(im); lo=blur(_e(_m('ele',9,*last[0])),1.6); lo=np.asarray(Image.fromarray(lo).resize((e.shape[1],e.shape[0]),Image.BICUBIC)); return np.where(e>0.5,e,np.minimum(lo,-1.5)).astype(np.float32)
_e0=elev
def elev(im): return np.where(_e0(im)>0.5,_e0(im)*.42,_e0(im))      # Mayon would look like a needle at the engine's x6
patch('M',12,12,123.45,12.98,124.05,13.52,420,110)
elev=_e0
# Boracay: keep the REAL satellite picture of land, sand and reef; only the open sea around it is painted blue
_c=colour
def colour(sat,e,k):
    from scipy import ndimage as nd
    c,lm,sh=_c(sat,e,k); s=np.asarray(sat).astype(np.float32)/255; b=np.stack([blur(s[...,i],1.2) for i in range(3)],-1)
    lab,n=nd.label(e>0.5); ar=nd.sum(e>0.5,lab,range(1,n+1)); land=np.isin(lab,1+np.where(ar>9000)[0]); land|=(s.mean(-1)>.36)&(np.arange(s.shape[1])[None]>s.shape[1]*.35)
    land=nd.binary_opening(land,iterations=1); L=np.clip(blur(land.astype(np.float32),.8),0,1)[...,None]
    r=np.clip(s,0,1)**.58; g=r.mean(-1,keepdims=True); r=np.clip(g+(r-g)*1.4,0,1)*np.array([1.04,1.03,.98])
    q=np.clip((b[...,1]-b[...,0]-.055)/.11,0,1); near=np.clip(1-nd.distance_transform_edt(~land)/210,0,1)**.6; q=blur(q*near,1.0)[...,None]
    deep=np.array([.05,.36,.66])*(.9+.25*near[...,None]); wat=deep*(1-q)+np.clip(r*np.array([.9,1.12,1.1]),0,1)*q
    return np.clip(wat*(1-L)+r*np.clip(sh,.9,1.1)*L,0,1),L,np.ones_like(sh)
patch('Q',14,13,121.80,11.84,122.05,12.08,520,120)
