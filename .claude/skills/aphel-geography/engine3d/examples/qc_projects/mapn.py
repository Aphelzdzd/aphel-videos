# N = close map of the Project areas: soft satellite base, real roads, water, parks and every building drawn sharp (1.8 m per pixel)
import json,sys,numpy as np,pyarrow.parquet as pq,shapely
from PIL import Image,ImageDraw,ImageFilter;Image.MAX_IMAGE_PIXELS=None
meta=json.load(open('data/meta.json'));L=meta['L']
mx=lambda o:(o+180)/360
my=lambda a:(1-np.log(np.tan(np.pi/4+np.radians(a)/2))/np.pi)/2
NM=sys.argv[1];lo0,la0,lo1,la1=(120.975,14.565,121.100,14.700) if NM=='N' else (120.9865,14.5725,121.0125,14.6005);b=(mx(lo0),my(la1),mx(lo1),my(la0));ph=7800 if NM=='N' else 5000;pw=round(ph*(b[2]-b[0])/(b[3]-b[1]));s=pw/(107.75*(lo1-lo0));print(pw,ph,'px/km',s)
im=Image.open('data/L.jpg');q=L['box'];c=[(b[0]-q[0])/(q[2]-q[0])*L['w'],(b[1]-q[1])/(q[3]-q[1])*L['h'],(b[2]-q[0])/(q[2]-q[0])*L['w'],(b[3]-q[1])/(q[3]-q[1])*L['h']]
im=im.crop([round(v) for v in c]).resize((pw//4,ph//4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)).resize((pw,ph),Image.BICUBIC)
im=Image.blend(im,Image.new('RGB',(pw,ph),(150,152,132)),.35);d=ImageDraw.Draw(im)
def XY(c):return np.stack([((c[:,0]+180)/360-b[0])/(b[2]-b[0])*pw,((1-np.log(np.tan(np.pi/4+np.radians(c[:,1])/2))/np.pi)/2-b[1])/(b[3]-b[1])*ph],1)
box=shapely.box(lo0,la0,lo1,la1);pts=lambda g:list(map(tuple,XY(shapely.get_coordinates(g))))
def rd(f,cols):
    t=pq.read_table(f,columns=cols+['geometry'],filters=[(('bbox','xmin'),'<',lo1),(('bbox','xmax'),'>',lo0),(('bbox','ymin'),'<',la1),(('bbox','ymax'),'>',la0)] if 0 else None)
    g=shapely.from_wkb(t.column('geometry').to_numpy(zero_copy_only=False));k=shapely.intersects(g,box);cs=[np.array(t.column(c).to_pylist(),object)[k] for c in cols];return cs,g[k]
(cl,),g=rd('../../p15/city/metro/land_use.parquet',['class'])
o=np.argsort(-shapely.area(g))
for i in o:
    if cl[i] in('park','golf_course','recreation_ground','cemetery','fairway','garden','pitch','playground'):
        for p in getattr(g[i],'geoms',[g[i]]):
            if p.geom_type=='Polygon':d.polygon(pts(p.exterior),fill=(126,178,92) if cl[i]!='fairway' else (150,200,110))
(cl,),g=rd('../../p15/city/metro/water.parquet',['class'])
for c_,x in zip(cl,g):
    if c_ in('swimming_pool','ditch','drain','fountain'):continue
    for p in getattr(x,'geoms',[x]):
        if p.geom_type=='LineString':p=p.buffer(.00011 if c_=='river' else .00005)
        if p.geom_type=='Polygon':d.polygon(pts(p.exterior),fill=(62,140,170))
wd=dict(motorway=.030,trunk=.028,primary=.024,secondary=.018,tertiary=.013,unclassified=.008,residential=.0065,service=.0035)
(C,),G=rd('../../c5src/segment.parquet',['class']);R=sorted((wd[c],i) for i,c in enumerate(C) if c in wd);P={i:pts(G[i]) for _,i in R if G[i].geom_type=='LineString'};R=[r for r in R if r[1] in P];print(len(R),'roads')
for lo,hi in((0,.0125),(.0125,1)):
    Z=[r for r in R if lo<=r[0]<hi]
    if lo:
        for w,i in Z:d.line(P[i],fill=(104,98,90),width=max(2,round((w+.007)*s)),joint='curve')
    for w,i in Z:d.line(P[i],fill=((255,238,176) if w>.02 else (246,240,224)) if lo else (214,208,194),width=max(1,round(w*s)),joint='curve' if w>.009 else None)
# buildings with a small shadow
t=pq.read_table('../../p15/city/metro/building.parquet',columns=['geometry','bbox']);bb=t.column('bbox').combine_chunks();f=lambda n:np.asarray(bb.field(n))
k=np.where((f('xmin')<lo1)&(f('xmax')>lo0)&(f('ymin')<la1)&(f('ymax')>la0))[0];g=shapely.from_wkb(t.column('geometry').take(k).to_numpy(zero_copy_only=False));print(len(g),'buildings')
RF=[(196,150,128),(206,196,180),(180,176,170),(214,206,192),(168,120,100),(190,184,176),(150,160,168),(222,214,200)];rng=np.random.default_rng(4);h=rng.integers(0,8,len(g));E=[]
for x in g:
    p=x if x.geom_type=='Polygon' else max(x.geoms,key=lambda a:a.area);E.append(XY(shapely.get_coordinates(p.exterior)))
for e in E:d.polygon(list(map(tuple,e+np.array([1.6,1.8])*(1 if NM=='N' else 3))),fill=(92,90,84))
for e,c_ in zip(E,h):d.polygon(list(map(tuple,e)),fill=RF[c_])
im.save('data/'+NM+'.jpg',quality=90);im.resize((pw//8,ph//8)).save('m.jpg');im.crop((3000,3000,4000,4200)).save('m2.jpg')
fe=ph//14;yy=np.minimum(np.arange(ph//4),np.arange(ph//4)[::-1])/(fe/4);xx=np.minimum(np.arange(pw//4),np.arange(pw//4)[::-1])/(fe/4);a=np.clip(np.minimum(yy[:,None],xx[None]),0,1);a=a*a*(3-2*a);Image.fromarray((a*255).astype(np.uint8)).save('data/'+NM+'_a.png')
gw=100;gh=round(gw*ph/pw);np.zeros(gw*gh,'<f4').tofile('data/'+NM+'.bin');meta[NM]=dict(box=b,gw=gw,gh=gh,w=pw,h=ph,mg=fe*(lo1-lo0)/pw*1.55,lon=[lo0,lo1],lat=[la0,la1]);json.dump(meta,open('data/meta.json','w'))
