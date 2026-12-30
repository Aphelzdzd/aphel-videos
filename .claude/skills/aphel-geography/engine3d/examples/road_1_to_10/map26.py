# K = wide satellite map with hills and clean sea; L = Metro Manila, satellite tone with real roads and water drawn sharp
src_=open('prep1.py').read(); exec(src_[:src_.index("exec(open('m1.py')")]); exec(open('photo.py').read())
import pyarrow.parquet as pq,shapely,shutil,sys
from shapely.geometry import box as BX
from shapely.ops import unary_union
_m=json.load(open('../p25/data/meta.json'))
for k in 'AB':
    meta[k]=_m[k]
    for e in('.jpg','.bin','_a.png'): shutil.copy(f'../p25/data/{k}{e}','data/')
W_=pq.read_table('../p15/city/metro/water.parquet',columns=['subtype','class','geometry']).to_pylist(); WT_=[(r['subtype'],r['class'],shapely.from_wkb(r['geometry'])) for r in W_]
SEA=(62,140,170)
def paint(name,d,XY,small=1):
    for st,c,g in WT_:
        if c in('swimming_pool','ditch','drain','fountain'): continue
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='LineString':
                if not small or c not in('canal','river','stream'): continue
                p=p.buffer(.00012 if c=='river' else .00006)
            if p.geom_type=='Polygon' and (small or p.area>1e-4):
                d.polygon(list(map(tuple,XY(shapely.get_coordinates(p.exterior)))),fill=SEA)
def proj(b,w,h): return lambda c: np.stack([((c[:,0]+180)/360-b[0])/(b[2]-b[0])*w,((1-np.log(np.tan(np.pi/4+np.radians(c[:,1])/2))/np.pi)/2-b[1])/(b[3]-b[1])*h],1)
print(sorted([(round(g.area,4),st,c,[round(v,2) for v in g.bounds]) for st,c,g in WT_],reverse=True)[:8])
if 'K' in sys.argv:
    photo('M',10,10,119.6,13.4,122.2,15.7,500,120,soft=2,minpx=400,k=2.2,sea=(40,120,160))
    photo('K',12,11,120.25,14.18,121.42,14.99,420,150,soft=3,k=2.0,minpx=3000,sea=SEA,mixs=.8,tmax=14)
    q=meta['K']; im=Image.open('data/K.jpg'); d=ImageDraw.Draw(im); paint('K',d,proj(q['box'],q['w'],q['h']),0); im.save('data/K.jpg',quality=93)
if 'L' in sys.argv:
    lo0,la0,lo1,la1=120.86,14.365,121.20,14.805; HP=8000; b=(mx(lo0),my(la1),mx(lo1),my(la0)); ph=HP; pw=round(ph*(b[2]-b[0])/(b[3]-b[1])); s=pw/(107.75*(lo1-lo0)); print(pw,ph,'px/km',s)
    g=mosaic('sat',14,*b).resize((pw,ph),Image.BICUBIC); g=np.asarray(g).astype(np.float32)/255; g=np.clip(g,0,1)**.62; q=g.mean(-1,keepdims=True); g=np.clip(q+(g-q)*1.6,0,1)*np.array([1.02,1.0,.93],np.float32); g=g*.80+np.array([.70,.69,.62],np.float32)*.20
    im=Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)); del g,q; d=ImageDraw.Draw(im); XY=proj(b,pw,ph)
    for r in pq.read_table('../p15/city/metro/land_use.parquet',columns=['class','geometry']).to_pylist():
        if r['class'] in('park','golf_course','fairway','recreation_ground','cemetery'):
            x=shapely.from_wkb(r['geometry'])
            for p in getattr(x,'geoms',[x]):
                if p.geom_type=='Polygon' and p.area<.01: d.polygon(list(map(tuple,XY(shapely.get_coordinates(p.exterior)))),fill=(112,164,90))
    paint('L',d,XY)
    wd=dict(motorway=.050,trunk=.046,primary=.036,secondary=.028,tertiary=.019,unclassified=.011,residential=.009)
    t=pq.read_table('../c5src/segment.parquet',columns=['class','subtype','geometry']); C=t.column('class').to_pylist(); Gm=shapely.from_wkb(t.column('geometry').to_numpy(zero_copy_only=False))
    R=sorted((wd[c],i) for i,c in enumerate(C) if c in wd); L={i:list(map(tuple,XY(shapely.get_coordinates(Gm[i])))) for _,i in R}
    for lo,hi in((0,.0195),(.0195,1)):
        Z=[r for r in R if lo<=r[0]<hi]
        if lo:
            for w,i in Z: d.line(L[i],fill=(96,92,88),width=max(2,round((w+.014)*s)),joint='curve')
        for w,i in Z: d.line(L[i],fill=((250,240,205) if w>.03 else (238,232,216)) if lo else (206,200,186),width=max(1,round(w*s)),joint='curve' if w>.02 else None)
    im.save('data/L.jpg',quality=92); im.resize((pw//8,ph//8)).save('m.jpg')
    fe=ph//16; yy=np.minimum(np.arange(ph//4),np.arange(ph//4)[::-1])/(fe/4); xx=np.minimum(np.arange(pw//4),np.arange(pw//4)[::-1])/(fe/4); a=np.clip(np.minimum(yy[:,None],xx[None]),0,1); a=a*a*(3-2*a); Image.fromarray((a*255).astype(np.uint8)).save('data/L_a.png')
    gw=120; gh=round(gw*ph/pw); np.zeros(gw*gh,'<f4').tofile('data/L.bin'); meta['L']=dict(box=b,gw=gw,gh=gh,w=pw,h=ph,mg=fe*(lo1-lo0)/pw*1.55,lon=[lo0,lo1],lat=[la0,la1])
old=json.load(open('data/meta.json')) if os.path.exists('data/meta.json') else {}
old.update(meta); json.dump({k:old[k] for k in 'ABMKL' if k in old},open('data/meta.json','w'))
