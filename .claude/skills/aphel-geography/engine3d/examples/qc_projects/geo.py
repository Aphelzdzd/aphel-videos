import pickle,json,shapely
from shapely import wkb
from shapely.ops import transform,unary_union
from shapely.geometry import MultiPoint,Polygon
import pyarrow.parquet as pq
LA,LO=14.64,121.04
K=lambda x,y,z=None:((x-LO)*107.7,(y-LA)*110.6)
D={}
for n,s,c,g in pickle.load(open('all.pkl','rb')): D.setdefault(n,[]).append(transform(K,wkb.loads(g)))
O={}
def big(g): return max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') else g
def merge(*n): return big(unary_union([D[k][0].buffer(.02) for k in n]).buffer(-.02))
O['1']=merge('Roxas');O['2']=merge('Quirino 2-A','Quirino 2-B','Quirino 2-C');O['3']=merge('Quirino 3-A','Amihan','Claro','Duyan-Duyan')
O['4']=big(D['Project 4'][0]);O['6']=merge('Project 6');O['7']=merge('Veterans Village','Bungad');O['8']=merge('Bahay Toro')
# Project 5: the walk-up buildings around the Bagong Barangay addresses in Pandacan
pt=MultiPoint([K(o,a) for a,o in[(14.58587,121.00127),(14.58445,121.00015),(14.58601,121.00016),(14.58646,121.0002),(14.5853,121.00023),(14.58591,121.00041),(14.58581,121.00069),(14.5866,120.99971),(14.5861,120.99973),(14.58528,120.99968),(14.58676,120.99955)]])
O['5']=pt.convex_hull.buffer(.03)
for n in('Quirino 2-A','Quirino 3-A','Veterans Village'):O[n]=big(D[n][0])
for r in pq.read_table('../p15/city/metro/land_use.parquet',columns=['class','names','geometry']).to_pylist():
    if r['class']=='golf_course' and 'Veterans' in str(r['names']): O['golf']=transform(K,shapely.from_wkb(r['geometry']))
print({k:(round(v.area*100,1),[round(a,2) for a in v.centroid.coords[0]],[round(a,2) for a in v.bounds]) for k,v in O.items()})
print('4-5 km',O['4'].distance(O['5']),'2-3 overlap',O['2'].intersection(O['3']).area*100,'d23',O['2'].distance(O['3']))
i=D['Project 2'][0];print('P2 loc vs union',i.area*100,'P3',D['Project 3'][0].area*100)
P={k:[[round(a,3),round(b,3)] for a,b in big(v.simplify(.006)).exterior.coords[:-1]] for k,v in O.items()}
# real house positions inside each area: centre, size, angle
t=pq.read_table('../p15/city/metro/building.parquet',columns=['geometry','bbox']);import numpy as np
bb=t.column('bbox').combine_chunks();f=lambda n:np.asarray(bb.field(n));k=np.where((f('xmin')<121.09)&(f('xmax')>120.99)&(f('ymin')<14.69)&(f('ymax')>14.575))[0]
g=shapely.from_wkb(t.column('geometry').take(k).to_numpy(zero_copy_only=False));cx=((f('xmin')[k]+f('xmax')[k])/2-LO)*107.7;cyy=((f('ymin')[k]+f('ymax')[k])/2-LA)*110.6
H={}
rng=np.random.default_rng(3)
for n in'12345678':
    q=O[n].buffer(-.012);shapely.prepare(q);idx=np.where(shapely.contains_xy(q,cx,cyy))[0];L=[]
    for j in idx:
        x=transform(K,g[j]);a=x.area*1e6
        if a<45 or a>2500: continue
        r=x.minimum_rotated_rectangle.exterior.coords;e=sorted([(np.hypot(r[m+1][0]-r[m][0],r[m+1][1]-r[m][1]),np.arctan2(r[m+1][1]-r[m][1],r[m+1][0]-r[m][0])) for m in(0,1)]);L.append([round(float(cx[j]),4),round(float(cyy[j]),4),round(float(e[1][0]),4),round(float(e[0][0]),4),round(float(e[1][1]),2)])
    print(n,len(idx),len(L));rng.shuffle(L);H[n]=[list(map(float,l)) for l in L[:900]]
json.dump(dict(a=P,h=H,c={k:[round(a,3) for a in v.representative_point().coords[0]] for k,v in O.items()}),open('p/data/areas.json','w'),separators=(',',':'))
