import json,math,pyarrow.parquet as pq
from shapely import wkb
from shapely.ops import unary_union,polygonize,linemerge
exec(open('ids.py').read())
S=lambda g,e=.00004:[[round(b,6),round(a,6)] for a,b in g.simplify(e).exterior.coords]
C={}
for k,n in dict(ust='University of Santo Tomas',dlsu='De La Salle University Manila',admu='Ateneo de Manila University',upd='University of the Philippines Diliman').items():
    g=lu(k,n); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area); C[k]=S(g); print(k,n,round(g.area*107.7*110.6*100,1),'ha',len(C[k]))
L=[]
for r in pq.read_table('city/upd/segment.parquet',columns=['names','class','geometry']).to_pylist():
    n=(r['names'] or {}).get('primary') or ''; g=wkb.loads(r['geometry'])
    if n in('Osmeña Avenue','M. Roxas Avenue','Roxas Avenue'): L.append(g); print(n,[round(v,4) for v in g.bounds])
P=sorted(polygonize(unary_union([l.buffer(0) if 0 else l for l in L])),key=lambda q:-q.area); print([ (round(q.area*107.7*110.6*100,1),[round(v,4) for v in q.bounds]) for q in P[:4]])
if P: C['oval']=S(P[0],.00002)
def cen(k,ns): return [[round(g.centroid.y,6),round(g.centroid.x,6)] for g in bd(k,ns)]
C['admu_dorm']=cen('admu',['Cervini Hall','Eliazo Hall','University Dorms','International Residence Halls']); C['admu_cls']=cen('admu',['Science and Engineering Complex']); print(C['admu_dorm'],C['admu_cls'])
a,b=C['admu_dorm'][0],C['admu_cls'][0]
for a in C['admu_dorm']: print('m to SEC',[round(math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*107.7)*1000) for b in C['admu_cls']])
json.dump(C,open('data/geo.json','w'))
