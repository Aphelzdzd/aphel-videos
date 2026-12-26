import re
src=open('prep.py').read().split("exec(open('patches.py')")[0]; exec(src)
def grid(z,lo0,la0,lo1,la1,n):
    b=(mx(lo0),my(la1),mx(lo1),my(la0)); im=mosaic('ele',z,*b); e=elev(im); e=blur(e,max(.6,e.shape[1]/n*.5)); h=round(n*e.shape[0]/e.shape[1]); return np.asarray(Image.fromarray(e).resize((n,h),Image.BILINEAR)),mosaic('sat',z,*b)
full,_=grid(9,125.2,9.0,127.8,11.6,520); i=np.unravel_index(full.argmin(),full.shape); la=11.6-(11.6-9.0)*i[0]/full.shape[0]; lo=125.2+2.6*i[1]/full.shape[1]; print('deepest in data',full.min(),la,lo)
W0=.62; cut=la-.02
t,_=grid(9,lo-W0,cut,lo+W0,cut+.95,240); print(t.shape,t.min(),t.max()); t.astype('<f4').tofile('data/trench.bin')
out=dict(tw=t.shape[1],th=t.shape[0],wkm=2*W0*111.32*math.cos(math.radians(la)),dkm=.95*110.6,min=float(t.min()),lat=la,lon=lo)
for n,(la,lo,r) in dict(everest=(27.9881,86.925,.15),mayon=(13.2572,123.6856,.085)).items():
    k=math.cos(math.radians(la)); g,s=grid(12,lo-r/k,la-r,lo+r/k,la+r,180); g=np.asarray(Image.fromarray(g).resize((180,180))); g.astype('<f4').tofile(f'data/{n}.bin')
    a=np.asarray(s).astype(np.float32)/255; a=np.clip(a,0,1)**.7; Image.fromarray((a*255).astype(np.uint8)).resize((1024,1024)).save(f'data/{n}.jpg',quality=92); out[n]=dict(km=2*r*110.6,max=float(g.max())); print(n,g.min(),g.max())
json.dump(out,open('data/cut.json','w')); print(out)
