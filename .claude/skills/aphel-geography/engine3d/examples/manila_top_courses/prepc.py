import os,sys,json,shutil,math
k=sys.argv[1]; R=os.getcwd()
P=dict(qc=(14.6468,121.0705),mnl=(14.5875,120.9855)); H=dict(qc=(2.0,2.15),mnl=(1.85,3.55))[k]; a,o=P[k]; PX=dict(qc=3900,mnl=3300)[k]
import pyarrow.parquet as pq,pyarrow.compute as pc
from shapely import wkb
dx,dy=(H[0]+.5)/107.7,(H[1]+.5)/110.6; b=(o-dx,a-dy,o+dx,a+dy); os.makedirs(f'city/{k}',exist_ok=True)
for n in('building','segment','water','land_use'):
    t=pq.read_table(f'../m5/{n}.parquet'); q=t.column('bbox').combine_chunks(); f=lambda x:pc.struct_field(q,x)
    m=pc.and_(pc.and_(pc.less(f('xmin'),b[2]),pc.greater(f('xmax'),b[0])),pc.and_(pc.less(f('ymin'),b[3]),pc.greater(f('ymax'),b[1]))); pq.write_table(t.filter(m),f'city/{k}/{n}.parquet'); del t
N=dict(qc=dict(upd='University of the Philippines Diliman',admu='Ateneo de Manila University'),mnl=dict(ust='University of Santo Tomas',ue='University of the East',map='Mapúa University',plm='Pamantasan ng Lungsod ng Maynila',upm='University of the Philippines Manila',dls='De La Salle University Manila'))[k]
Z={s:[] for s in N}
for r in pq.read_table(f'city/{k}/land_use.parquet',columns=['names','class','geometry']).to_pylist():
    n=(r['names'] or {}).get('primary') or ''
    for s,v in N.items():
        if n==v and r['class'] in('university','college'):
            g=wkb.loads(r['geometry']); Z[s]+=[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
J=lambda p:[[round(y,6),round(x,6)] for x,y in p.simplify(.00002).exterior.coords]
for s,L in Z.items():
    L.sort(key=lambda p:-p.area); json.dump([J(p) for p in L if p.area>L[0].area*.05],open(f'data/{s}_camp.json','w')); print(s,[(round(p.area*1.19e10),round(p.centroid.y,5),round(p.centroid.x,5)) for p in L[:3]])
os.makedirs(f'w_{k}/data',exist_ok=True)
for f in('city','tiles','ENGINE','SKILL','prep1.py','photo.py'):
    if not os.path.lexists(f'w_{k}/{f}'): os.symlink(f'{R}/{f}',f'w_{k}/{f}')
os.chdir(f'w_{k}'); src=open('prep1.py').read(); exec(src[:src.index("exec(open('m1.py')")])
cp=open('../../../bcity/city_prep.py').read(); q0='g=g*.72+np.array([.80,.78,.72])*.28'; assert q0 in cp; exec(cp.replace(q0,'g=g*.10+np.array([.735,.725,.665])*.90'))
city('city/'+k,(a,o),H,PX,{i+1:[p.buffer(.00003) for p in Z[s]] for i,s in enumerate(N)})
for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'{R}/data/{k}_{f}')
