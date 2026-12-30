src=open('prep1.py').read(); exec(src[:src.index("exec(open('m1.py')")])
import pyarrow.parquet as pq
from shapely import wkb
from shapely.ops import unary_union
cp=open('../bcity/city_prep.py').read(); q0='g=g*.72+np.array([.80,.78,.72])*.28'; assert q0 in cp; exec(cp.replace(q0,'g=g*.10+np.array([.735,.725,.665])*.90'))
LU=[((r['names'] or {}).get('primary') or '',r['class'],wkb.loads(r['geometry'])) for r in pq.read_table('city/land_use.parquet',columns=['names','class','geometry']).to_pylist()]
f=lambda *n:unary_union([g for a,c,g in LU if a in n]).buffer(.00002)
G=dict(TUP=f('Technological University of the Philippines'),PLM=f('Pamantasan ng Lungsod ng Maynila'),PNU=f('Philippine Normal University'),PUP=f('Polytechnic University of the Philippines'),UPM=f('University of the Philippines Manila','UP Manila College of Arts & Sciences','College of Medicine','College of Public Health'),PGH=f('Philippine General Hospital'))
old=json.load(open('../p24/data/geo.json')); C={'walls':old['walls'],'campus':{}}
for k,g in G.items():
    P=sorted(getattr(g,'geoms',[g]),key=lambda q:-q.area); c=P[0].representative_point(); 
    C['campus'][k]=dict(c=[round(P[0].centroid.y,6),round(P[0].centroid.x,6)],p=[[[round(b,6),round(a,6)] for a,b in q.exterior.simplify(.00002).coords] for q in P]); print(k,C['campus'][k]['c'],[len(q) for q in C['campus'][k]['p']],[round(v,5) for v in g.bounds])
json.dump(C,open('data/geo.json','w'))
city('city',(14.5885,120.9880),(2.95,1.90),5120,{i+1:[p for p in getattr(G[k],'geoms',[G[k]])] for i,k in enumerate(['TUP','PLM','PNU','PUP','UPM','PGH'])})
