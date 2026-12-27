# true satellite photo for close-ups: the sea keeps its real shape, heights are softened and set to 0 on water
def photo(name,z,ze,lon0,lat0,lon1,lat1,gw,feather,soft=3,k=2.5,emax=1e9,sea=(70,170,200),mixs=.5,up=1.45,bg=.045,tmax=1e9,minpx=0):
    box=(mx(lon0),my(lat1),mx(lon1),my(lat0)); sat=mosaic('sat',z,*box); W,H=sat.size
    e=elev(mosaic('ele',ze,*box).resize((W,H),Image.BILINEAR if ze==z else Image.NEAREST)); e=blur(np.clip(e,0,emax),soft)
    kmpp=40075*math.cos(math.radians((lat0+lat1)/2))*(box[2]-box[0])/W
    s=np.asarray(sat).astype(np.float32)/255; r,g,b=[blur(s[...,i],1.5) for i in range(3)]
    wat=np.clip((b-r-.015)/.05,0,1)*np.clip((b-g+bg)/.04,0,1)*np.clip((.62-g)/.1,0,1)
    turq=np.clip((g-r-.09)/.06,0,1)*np.clip((b-r-.05)/.05,0,1)*np.clip((b-g+.10)/.05,0,1)*(e<tmax)
    wat=np.clip(np.maximum(wat,turq),0,1)
    if minpx:
        from scipy.ndimage import label
        L,n_=label(wat>.5); sz=np.bincount(L.ravel()); sz[0]=0; wat=wat*(sz[L]>minpx)
    m=blur((wat>.5).astype(np.float32),1.2)[...,None]
    p=np.clip(s,0,1)**.62; q=p.mean(-1,keepdims=True); p=np.clip(q+(p-q)*up,0,1)*np.array([1.05,1.02,.95])
    h=e*(1-blur((wat>.5).astype(np.float32),2)); gy,gx=np.gradient(blur(h,1.5)); gx=gx*k/(kmpp*1000); gy=gy*k/(kmpp*1000); n=np.sqrt(gx*gx+gy*gy+1); sh=np.clip((gx*.55+gy*.55+.63)/n/.63,.45,1.5)[...,None]
    tq=turq[...,None]; w=np.clip(p*1.25,0,1)*(1-mixs)+np.array(sea)/255*mixs; w=w*(1-tq*.6)+np.array([120,226,222])/255*tq*.6
    c=np.clip(p*sh*(1-m)+w*m,0,1); a=np.ones((H,W),np.float32)
    yy=np.minimum(np.arange(H),np.arange(H)[::-1])/feather; xx=np.minimum(np.arange(W),np.arange(W)[::-1])/feather; a=np.clip(np.minimum(yy[:,None],xx[None]),0,1); a=a*a*(3-2*a)
    Image.fromarray((c*255).astype(np.uint8)).save(f'data/{name}.jpg',quality=93); Image.fromarray((a*255).astype(np.uint8)).save(f'data/{name}_a.png'); Image.fromarray((np.clip(m[...,0],0,1)*255).astype(np.uint8)).save(f'data/{name}_sea.png')
    gh=round(gw*H/W); np.asarray(Image.fromarray(blur(h,W/gw*.55)).resize((gw,gh),Image.BILINEAR)).astype('<f4').tofile(f'data/{name}.bin')
    meta[name]=dict(box=box,gw=gw,gh=gh,w=W,h=H,mg=feather*(lon1-lon0)/W*1.55,lon=[lon0,lon1],lat=[lat0,lat1]); print(name,W,H,gh,h.max(),flush=True)
def flat(name,poly,grow=6):
    m=meta[name]; b=m['box']; gw,gh=m['gw'],m['gh']; k=4; im=Image.new('L',(gw*k,gh*k)); from PIL import ImageDraw,ImageFilter
    ImageDraw.Draw(im).polygon([((mx(o)-b[0])/(b[2]-b[0])*gw*k,(my(a)-b[1])/(b[3]-b[1])*gh*k) for o,a in poly],fill=255)
    im=im.filter(ImageFilter.MaxFilter(2*grow+1)).filter(ImageFilter.GaussianBlur(4)).resize((gw,gh)); h=np.fromfile(f'data/{name}.bin','<f4').reshape(gh,gw)*(1-np.clip(np.asarray(im)/255*1.6,0,1)); h.astype('<f4').tofile(f'data/{name}.bin')
