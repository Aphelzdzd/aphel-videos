import pyarrow.parquet as pq,pyarrow.compute as pc,os,math
from shapely import wkb
os.makedirs('city',exist_ok=True)
b=(120.9585,14.5700,121.0165,14.6070)
for n in('building','segment','water','land_use'):
    t=pq.read_table(f'../p15/city/metro/{n}.parquet'); q=t.column('bbox').combine_chunks(); f=lambda k:pc.struct_field(q,k)
    m=pc.and_(pc.and_(pc.less(f('xmin'),b[2]),pc.greater(f('xmax'),b[0])),pc.and_(pc.less(f('ymin'),b[3]),pc.greater(f('ymax'),b[1]))); t=t.filter(m); pq.write_table(t,f'city/{n}.parquet'); print(n,t.num_rows)
P=dict(PUP=(14.59967,121.01078),TUP=(14.58705,120.98462),PNU=(14.58719,120.98284),UPM=(14.57763,120.98666),PLM=(14.58676,120.97621))
for n in('land_use','building'):
    for r in pq.read_table(f'city/{n}.parquet',columns=['names','class','geometry']).to_pylist():
        g=wkb.loads(r['geometry']);c=g.centroid;nm=(r['names'] or {}).get('primary') or ''
        if not nm: continue
        for k,(a,o) in P.items():
            d=math.hypot((c.y-a)*110.6,(c.x-o)*107.7)
            if (n=='land_use' and d<.35) or (n=='building' and d<.3 and any(z in nm.lower() for z in['univ','college','pgh','general hosp','plm','tup','pup'])): print(n,k,nm,r['class'],round(d,3),round(g.area*107.7*110.6*100,2),'ha',g.geom_type)
