import os,io,math,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ThreadPoolExecutor
import urllib.request,ssl
Image.MAX_IMAGE_PIXELS=None
ctx=ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE') or None)
def get(u,p):
    if not os.path.exists(p):
        for k in range(4):
            try:
                b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'map-video'}),context=ctx,timeout=30).read(); open(p,'wb').write(b); break
            except Exception as e:
                if k==3: raise
    return Image.open(p).convert('RGB')
def mx(lon): return (lon+180)/360
def my(lat): return (1-math.log(math.tan(math.pi/4+math.radians(lat)/2))/math.pi)/2
def mosaic(kind,z,x0,y0,x1,y1):   # mercator 0..1 box
    n=2**z; px=[v*n*256 for v in(x0,y0,x1,y1)]; W=round(px[2]-px[0]); H=round(px[3]-px[1])
    out=Image.new('RGB',(W,H)); jobs=[]
    for ty in range(int(px[1]//256),min(n-1,int((px[3]-1)//256))+1):
        for tx in range(int(px[0]//256),min(n-1,int((px[2]-1)//256))+1):
            u=f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{ty}/{tx}.jpg' if kind=='sat' else f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{tx}/{ty}.png'
            jobs.append((u,f'tiles/{kind}_{z}_{tx}_{ty}',(round(tx*256-px[0]),round(ty*256-px[1]))))
    with ThreadPoolExecutor(16) as ex:
        for im,j in zip(ex.map(lambda j:get(j[0],j[1]),jobs),jobs): out.paste(im,j[2])
    return out
def elev(im):
    a=np.asarray(im).astype(np.float32); return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def blur(a,s):
    from numpy.fft import rfft2,irfft2
    p=int(s*4)+1; b=np.pad(a,p,mode='edge'); fy=np.fft.fftfreq(b.shape[0])[:,None]; fx=np.fft.rfftfreq(b.shape[1])[None]
    return irfft2(rfft2(b)*np.exp(-2*(math.pi*s)**2*(fx**2+fy**2)),s=b.shape)[p:-p,p:-p].astype(np.float32)
def ramp(d,st):
    xs=[s[0] for s in st]; return np.stack([np.interp(d,xs,[s[1][c] for s in st]) for c in range(3)],-1).astype(np.float32)
SEA=[(-9000,(6,14,48)),(-6000,(8,26,78)),(-4000,(10,40,108)),(-2000,(14,62,140)),(-800,(20,92,170)),(-200,(34,138,196)),(-60,(62,184,212)),(0,(120,222,222))]
def colour(sat,e,kmpp):
    s=np.asarray(sat).astype(np.float32)/255
    s=np.clip(s,0,1)**.72; g=s.mean(-1,keepdims=True); s=np.clip(g+(s-g)*1.45,0,1)*np.array([1.04,1.02,.92])
    sea=ramp(blur(e,1.2),SEA)/255
    lm=np.clip((blur((e>0.5).astype(np.float32),.7)-.25)*2,0,1)[...,None]
    def shade(h,k):
        gy,gx=np.gradient(h); gx*=k/(kmpp*1000); gy*=k/(kmpp*1000); n=np.sqrt(gx*gx+gy*gy+1)
        return (gx*.55+gy*.55+.63)/n          # light from the north-west
    es=blur(e,.8)
    sl=np.clip(shade(np.maximum(es,0),5)/.63,.35,1.7)[...,None]; ss=np.clip(shade(np.minimum(blur(e,2),0),7)/.63,.4,1.7)[...,None]
    c=sea*ss*(1-lm)+s*sl*lm
    return np.clip(c,0,1),lm,np.clip(sl*lm+ss*(1-lm),.4,1.6)
from shapely.geometry import shape
ENG='ENGINE/data/'; SK='SKILL/data/'
C10={f['properties']['ADMIN']:shape(f['geometry']).buffer(0) for f in json.load(open(ENG+'countries10m.geojson'))['features']}
PR={f['properties']['name']:shape(f['geometry']).buffer(0) for f in json.load(open(SK+'ph_provinces.geojson'))['features']}
def overlay(name,g,box,W,H,sh,flag=None,col=None,ea=None):
    x0,y0,x1,y1=box; K=lambda c:((mx(c[0])-x0)/(x1-x0)*W,(my(c[1])-y0)/(y1-y0)*H)
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); ln=Image.new('L',(W,H),0); dl=ImageDraw.Draw(ln); pts=[]
    lw=max(3,W//520)
    for p in [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']:
        q=[K(c) for c in p.exterior.coords]; pts+=q; d.polygon(q,fill=255); dl.line(q+[q[0]],fill=255,width=lw,joint='curve')
    P=np.array(pts); bx=(max(0,P[:,0].min()),max(0,P[:,1].min()),min(W,P[:,0].max()),min(H,P[:,1].max()))
    base=np.zeros((H,W,3),np.float32)
    if flag:
        bw,bh=int(bx[2]-bx[0]),int(bx[3]-bx[1]); f=Image.open(ENG+f'flags/{flag}.png').convert('RGB')
        if flag=='ph': f=f.transpose(Image.TRANSPOSE)     # hung vertically: hoist up, blue on the viewer's left
        s=max(bw/f.width,bh/f.height); f=f.resize((int(f.width*s)+1,int(f.height*s)+1),Image.LANCZOS)
        ox,oy=(int((f.width-bw)*{'ph':.3,'tw':.03,'no':.2,'se':.2,'dk':.2,'fi':.2}.get(flag,.5))),(f.height-bh)//2; f=f.crop((ox,oy,ox+bw,oy+bh))
        base[int(bx[1]):int(bx[1])+bh,int(bx[0]):int(bx[0])+bw]=np.asarray(f)/255.
    else: base[:]=np.array(col)/255.
    c=np.clip(base*(.35+.65*sh),0,1); L=np.asarray(ln).astype(np.float32)[...,None]/255
    c=c*(1-L)+np.array([1,.93,.45])*L; a=np.maximum(np.asarray(m)/255.*.9,L[...,0])
    Image.fromarray((np.dstack([c,a])*255).astype(np.uint8),'RGBA').save(f'data/{name}.png')
    gl=Image.fromarray((np.maximum(np.asarray(m),0)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W/160)); gl.resize((W//2,H//2)).save(f'data/{name}_glow.png')
meta={}
def clip(g,x0,y0,x1,y1):
    from shapely.geometry import box; return g.intersection(box(x0,y0,x1,y1))
def patch(name,z,ze,lon0,lat0,lon1,lat1,gw,feather,ovs=()):
    box=(mx(lon0),my(lat1),mx(lon1),my(lat0)); sat=mosaic('sat',z,*box); W,H=sat.size
    e=elev(mosaic('ele',ze,*box).resize((W,H),Image.NEAREST) if ze!=z else mosaic('ele',z,*box))
    if z-ze>1: e=blur(e,2**(z-ze))     # coarse heights stretched up: smooth away the square steps
    kmpp=40075*math.cos(math.radians((lat0+lat1)/2))*(box[2]-box[0])/W
    c,lm,sh=colour(sat,e,kmpp); a=np.ones((H,W),np.float32)
    if feather:
        yy=np.minimum(np.arange(H),np.arange(H)[::-1])/feather; xx=np.minimum(np.arange(W),np.arange(W)[::-1])/feather
        a=np.clip(np.minimum(yy[:,None],xx[None]),0,1); a=a*a*(3-2*a)
    Image.fromarray((c*255).astype(np.uint8)).save(f'data/{name}.jpg',quality=93); Image.fromarray((a*255).astype(np.uint8)).save(f'data/{name}_a.png')
    gh=round(gw*H/W); g=np.asarray(Image.fromarray(blur(e,W/gw*.55)).resize((gw,gh),Image.BILINEAR)); g.astype('<f4').tofile(f'data/{name}.bin')
    for (n,geom,fl,co) in ovs: overlay(n,geom,box,W,H,sh,fl,co)
    meta[name]=dict(box=box,gw=gw,gh=gh,w=W,h=H,mg=feather*(lon1-lon0)/W*1.55,lon=[lon0,lon1],lat=[lat0,lat1]); print(name,W,H,gh,e.min(),e.max(),flush=True)
exec(open('patches.py').read())      # patch(name, photo zoom, height zoom, lon0, lat0, lon1, lat1, grid, soft edge px, [(lift, shape, flag or None, colour or None)])
rng=np.random.default_rng(4); acc=np.zeros((1024,2048),np.float32)     # clouds, wraps in x
for o in range(3,9):
    n=2**o; r=rng.random((n//2+1,n)); r=np.concatenate([r,r[:,:1]],1).astype(np.float32)
    acc+=np.asarray(Image.fromarray(r).resize((2048,1024),Image.BICUBIC))*.58**(o-3)
acc=(acc-acc.min())/(acc.max()-acc.min()); q=np.quantile(acc,.60); cl=np.clip((acc-q)/(1-q)*1.9,0,1)**1.2; Image.fromarray((cl*255).astype(np.uint8)).save('data/cloud.png')
json.dump(meta,open('data/meta.json','w'))
