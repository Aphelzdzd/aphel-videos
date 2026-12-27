import pyarrow.parquet as pq,json
from shapely import wkb
from shapely.geometry import box,Point,Polygon
from shapely.ops import unary_union
D='../city/'
nm=lambda r:(r['names'] or {}).get('primary') or ''
rd=lambda n,c:pq.read_table(D+n+'.parquet',columns=c).to_pylist()
def island():
    W=[]
    for r in rd('water',['names','class','geometry']):
        g=wkb.loads(r['geometry'])
        if g.geom_type in('Polygon','MultiPolygon'): 
            if r['class'] not in('swimming_pool','fountain','fishpond'): W.append(g.buffer(.00002))
        elif 'Estero' in nm(r): W.append(g.buffer(.00006))
    L=box(120.966,14.588,120.986,14.610).difference(unary_union(W)); p=[q for q in getattr(L,'geoms',[L]) if q.contains(Point(120.9762,14.5985))][0]
    return p
def walls():
    o=[]
    for r in rd('infrastructure',['class','geometry']):
        if r['class']=='city_wall':
            g=wkb.loads(r['geometry']); g=g.exterior if g.geom_type=='Polygon' else g; o.append([(round(x[0],5),round(x[1],5)) for x in g.simplify(.00004).coords])
    return o
def campus():
    return {nm(r):wkb.loads(r['geometry']) for r in rd('land_use',['names','class','geometry']) if r['class'] in('university','college') and nm(r)}
if __name__=='__main__':
    p=island(); c=p.centroid; print(p.bounds,'area ha',p.area*107.7*110.6*100, c.x,c.y)
    print([len(w) for w in walls()]); print(len(campus()))
