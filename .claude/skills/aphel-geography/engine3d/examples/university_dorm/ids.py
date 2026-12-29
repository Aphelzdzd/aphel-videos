import pyarrow.parquet as pq,math,json
from shapely import wkb
from shapely.ops import unary_union
def lu(k,n,cl=None):
    G=[wkb.loads(r['geometry']) for r in pq.read_table(f'city/{k}/land_use.parquet',columns=['names','class','geometry']).to_pylist() if ((r['names'] or {}).get('primary') or '')==n and (not cl or r['class']==cl)]
    return max(G,key=lambda g:g.area)
def bd(k,names):
    o=[]
    for r in pq.read_table(f'city/{k}/building.parquet',columns=['names','geometry']).to_pylist():
        if any(((r['names'] or {}).get('primary') or '').startswith(n) for n in names): o.append(wkb.loads(r['geometry']).buffer(.00002))
    return o
def tall():
    o=[]
    for r in pq.read_table('city/dlsu/building.parquet',columns=['height','num_floors','geometry']).to_pylist():
        g=wkb.loads(r['geometry']);c=g.centroid;h=r['height'] or (r['num_floors'] or 0)*3.4
        if h>=50 and math.hypot((c.y-14.5648)*110.6,(c.x-120.9932)*107.7)<.8: o.append(g.buffer(.00002))
    return o
def ids(k):
    if k=='ust': return {1:[lu(k,'University of Santo Tomas')]}
    if k=='dlsu':
        c=lu(k,'De La Salle University Manila'); return {1:[c],2:[g for g in tall() if not c.contains(g.centroid)]}
    if k=='admu': return {1:bd(k,['Cervini Hall','Eliazo Hall','University Dorms','International Residence Halls']),2:bd(k,['Science and Engineering Complex']),3:[lu(k,'Ateneo de Manila University')]}
    if k=='upd': return {1:bd(k,['Acacia Res','Ipil Res','Kalayaan','Yakal Res','Sampaguita Res','Kamia Res','Sanggumay','Molave','Kagitingan','Kamagong','Centennial Dorm','Ilang-Ilang'])[:],2:[lu(k,'University of the Philippines Diliman')]}
