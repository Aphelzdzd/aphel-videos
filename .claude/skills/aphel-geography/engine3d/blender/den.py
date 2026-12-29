import sys,os,oidn,numpy as np
from PIL import Image
sys.path.insert(0,'.')
def tone(a):
    a=np.clip(a,0,None)*.80; a=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14); a=np.clip(a,0,1); return np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055)
f=sys.argv[1]; Z=np.load(f'out/{f}.npz'); c=np.ascontiguousarray(Z['c'],np.float32); al=np.ascontiguousarray(np.clip(Z['a'],0,1),np.float32); o=np.zeros_like(c); d=oidn.NewDevice(); oidn.CommitDevice(d); q=oidn.NewFilter(d,'RT'); h,w=c.shape[:2]
for n,x in(('color',c),('albedo',al),('output',o)): oidn.SetSharedFilterImage(q,n,x,oidn.FORMAT_FLOAT3,w,h)
oidn.RawFunctions.oidnSetFilter1b(q,b'hdr',True) if hasattr(oidn.RawFunctions,'oidnSetFilter1b') else None
oidn.CommitFilter(q); oidn.ExecuteFilter(q); print(f,oidn.GetDeviceError(d),float(o.mean()),float(c.mean()))
Image.fromarray((tone(o)*255+.5).astype('uint8')).save(f'out/{f}.jpg',quality=93,subsampling=0); os.remove(f'out/{f}.npz')
