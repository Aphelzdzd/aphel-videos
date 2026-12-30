# sharp streets for close shots: real road lines (Overture/OSM) as flat coloured shapes, never a stretched photo.
#   python3 street.py <folder with segment/land_use .parquet>  -> data/street.bin (x,z float32 pairs) + data/street.json (colour runs, painted in order)
import sys,json,math,numpy as np,pyarrow.parquet as pq,mapbox_earcut as ec
from shapely import wkb,affinity
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union,substring
from shapely.prepared import prep
src=sys.argv[1]; M=json.load(open('data/city.json')); la0,lo0=M['c']; KX,KY=M['kx']*1000,M['ky']*1000
X=lambda p:((p[0]-lo0)*KX,-(p[1]-la0)*KY)               # metres from the city centre, z to the south
CM=json.load(open('data/geo.json'))['campus']; reg0=unary_union([Point(X((c['c'][1],c['c'][0]))).buffer(430,48) for c in CM.values()]+[Point(X((120.9790,14.5825))).buffer(330,48)]); near=Point(X((120.9790,14.5825))).buffer(1)
wd=dict(motorway=20,trunk=20,primary=17,secondary=14,tertiary=11,unclassified=8.5,residential=7,living_street=6,pedestrian=6,service=4.2)
WTR=[]
rd=lambda n,c:pq.read_table(f'{src}/{n}.parquet',columns=c).to_pylist(); parts=lambda G,t:[p for p in getattr(G,'geoms',[G]) if p.geom_type==t and not p.is_empty]
for r in rd('water',['class','geometry']):
    if r['class'] in('swimming_pool','ditch','drain','fountain'): continue
    WTR+=[Polygon([X(v) for v in p.exterior.coords]).buffer(0) for p in parts(wkb.loads(r['geometry']),'Polygon')]
reg=reg0.difference(unary_union(WTR))
road,zeb=[],[]
for r in rd('segment',['names','class','subclass','geometry']):
    L=wkb.loads(r['geometry'])
    if L.geom_type!='LineString': continue
    L=LineString([X(p) for p in L.coords])
    if not L.intersects(reg0): continue
    if r['subclass']=='crosswalk': zeb.append(L)
    elif r['class'] in wd: road.append((wd[r['class']],(r['names'] or {}).get('primary') or '',L))
green=[Polygon([X(v) for v in p.exterior.coords]) for r in rd('land_use',['class','geometry']) if r['class'] in('park','grass','garden','pitch','village_green','recreation_ground','green','golf_course','fairway') for p in parts(wkb.loads(r['geometry']),'Polygon')]
big=[r for r in road if r[0]>=14]; mid=[r for r in road if r[0]>=7]
U=lambda e,q=road:unary_union([l.buffer(w/2+e,cap_style='round',join_style='round',quad_segs=10) for w,n,l in q])
asph=U(0).intersection(reg0); curb=U(.45,mid).intersection(reg); walk=U(4.2,mid).intersection(reg)
junc={}                                                  # no lane lines where another street crosses
def cross(n): 
    if n not in junc: junc[n]=unary_union([l.buffer(w/2+3) for w,m,l in mid if m!=n]+[z.buffer(4) for z in zeb])
    return junc[n]
seg=lambda a,b,w:LineString([a,b]).buffer(w/2,cap_style='flat')
white,yell=[],[]
for w,n,l in big:
    d=3.
    while d<l.length-3:
        g=substring(l,d,d+3.2)
        if g.length>1 and not g.intersects(cross(n)): white.append(g.buffer(.16,cap_style='flat'))
        d+=7.5
    o=[m for v,k,m in big if k==n and m is not l]; last=None; run=[]
    def flush():
        if len(run)>2:
            q=LineString(run).simplify(.15).difference(cross(n))
            for h in parts(q,'LineString'): yell.extend([h.parallel_offset(.28,s).buffer(.11,cap_style='flat') for s in('left','right') if h.length>2])
        run.clear()
    for d in np.arange(0,l.length,2.):                   # double yellow line half way between the two directions
        p=l.interpolate(d); q2=l.interpolate(min(d+1,l.length)); best=None
        for m in o:
            t=m.project(p); q=m.interpolate(t); D=p.distance(q)
            if 5<D<17 and 1<t<m.length-1 and (best is None or D<best[0]): best=(D,q)
        u=(q2.x-p.x,q2.y-p.y)
        if best and u[0]*(best[1].y-p.y)-u[1]*(best[1].x-p.x)<0: run.append(((p.x+best[1].x)/2,(p.y+best[1].y)/2))
        else: flush()
    flush()
for z in zeb:
    z=z.intersection(asph)
    for h in parts(z,'LineString'):
        d=1.
        while d<h.length-.8:
            a,b=h.interpolate(d-.4),h.interpolate(d+.4); L=max(1e-6,a.distance(b)); nx,ny=-(b.y-a.y)/L*2.2,(b.x-a.x)/L*2.2; p=h.interpolate(d); white.append(seg((p.x-nx,p.y-ny),(p.x+nx,p.y+ny),.75)); d+=1.5
yell=unary_union(yell).difference(unary_union([p.buffer(.2) for p in white])); white=unary_union(white)
b=near.bounds; ang=17                                    # paving joints, turned to follow the street
G=[LineString([(b[0]-60,y),(b[2]+60,y)]) for y in np.arange(b[1]-60,b[3]+60,3)]+[LineString([(x,b[1]-60),(x,b[3]+60)]) for x in np.arange(b[0]-60,b[2]+60,3)]
G=affinity.rotate(unary_union([g.buffer(.05,cap_style='flat') for g in G]),ang,origin=near.centroid).intersection(near)
gr=unary_union(green).intersection(reg)
rg=np.random.default_rng(4); hole=[]
for w,n,l in big:
    for d in np.arange(12,l.length,38):
        p=l.interpolate(d+rg.uniform(-6,6)); s=2.4*(1 if rg.random()<.5 else -1); hole.append(Point(p.x+s,p.y+s*.3).buffer(.5,16))
lay=[('#b9b09b',reg),('#a69d88',G.difference(walk).difference(gr)),('#7fa658',gr),('#d3cab6',walk),('#bcb29c',G.intersection(walk)),('#f2eee2',curb),('#565b66',asph),('#474b55',unary_union(hole).intersection(asph)),('#f4d24a',yell),('#f7f6f0',white)]
P=[];run=[]
for c,g in lay:
    n0=len(P)
    for p in parts(g,'Polygon'):
        p=p.simplify(.02); rings=[np.array(r.coords[:-1]) for r in [p.exterior,*p.interiors]]; v=np.concatenate(rings); P+=list(v[ec.triangulate_float64(v,np.cumsum([len(r) for r in rings]).astype(np.uint32))])
    run.append([c,n0,len(P)-n0])
np.asarray(P,np.float32).__truediv__(1000).astype(np.float32).tofile('data/street.bin'); json.dump(run,open('data/street.json','w')); print(run)
