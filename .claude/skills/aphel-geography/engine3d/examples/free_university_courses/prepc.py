import os,sys,json,shutil,math
k=sys.argv[1]; R=os.getcwd(); P=dict(tup=(14.58711,120.98455),naap=(14.5262,121.0228),pup=(14.5978,121.0095),upd=(14.6525,121.0655))
H=dict(tup=(1.15,1.15),naap=(1.45,1.35),pup=(1.25,1.2),upd=(2.0,1.95))[k]; a,o=P[k]
import pyarrow.parquet as pq,pyarrow.compute as pc
from shapely import wkb
from shapely.ops import unary_union
d=.024; b=(o-d,a-d,o+d,a+d)
for n in('building','segment','water','land_use'):
    t=pq.read_table(f'../m5/{n}.parquet'); q=t.column('bbox').combine_chunks(); f=lambda x:pc.struct_field(q,x)
    m=pc.and_(pc.and_(pc.less(f('xmin'),b[2]),pc.greater(f('xmax'),b[0])),pc.and_(pc.less(f('ymin'),b[3]),pc.greater(f('ymax'),b[1]))); pq.write_table(t.filter(m),f'city/{k}/{n}.parquet'); del t
N=dict(tup='Technological University of the Philippines',naap='Philippines State College of Aeronautics',pup='Polytechnic University of the Philippines',upd='University of the Philippines Diliman')[k]
G=[wkb.loads(r['geometry']) for r in pq.read_table(f'city/{k}/land_use.parquet',columns=['names','class','geometry']).to_pylist() if ((r['names'] or {}).get('primary') or '')==N and r['class'] in('university','college')]
G=[p for g in G for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']; G.sort(key=lambda p:-p.area)
json.dump([[[round(y,6),round(x,6)] for x,y in p.simplify(.00002).exterior.coords] for p in G if p.area>G[0].area*.05],open(f'data/{k}_camp.json','w')); print(k,'camp',len(G),[round(g.area*1.19e6*1e4/1e0/1e4*1e0,2) for g in G],G[0].centroid)
os.makedirs(f'w_{k}/data',exist_ok=True)
for f in('city','tiles','ENGINE','SKILL','prep1.py','photo.py'):
    if not os.path.lexists(f'w_{k}/{f}'): os.symlink(f'{R}/{f}',f'w_{k}/{f}')
os.chdir(f'w_{k}'); src=open('prep1.py').read(); exec(src[:src.index("exec(open('m1.py')")])
cp=open('../../../bcity/city_prep.py').read(); q0='g=g*.72+np.array([.80,.78,.72])*.28'; assert q0 in cp; exec(cp.replace(q0,'g=g*.10+np.array([.735,.725,.665])*.90'))
city('city/'+k,(a,o),H,4000 if k=='upd' else 3000,{1:[p.buffer(.00003) for p in G]})
for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'{R}/data/{k}_{f}')
