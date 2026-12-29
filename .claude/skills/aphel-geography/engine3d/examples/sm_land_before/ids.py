import pyarrow.parquet as pq
from shapely import wkb
from shapely.geometry import Point
NM=dict(cebu={1:['SM City Cebu','The Northwing at SM City Cebu','SM City Cebu Northwing Expansion','SM City Cebu Steeldeck Parking'],2:['Ayala Center Cebu','Metro Ayala Center Cebu']},sea={1:['SM Seaside City Cebu']},cubao={1:['Gateway Mall 1','Gateway Mall 2']},moa={1:['Main Mall','South Wing','North Wing','Entertainment Mall'],2:['Ayala Malls Manila Bay']},north={1:['SM City North Edsa']},mega={1:['SM Megamall Building A','SM Megamall Building B','SM Megamall Building C','SM Megamall Building D']},fair={2:['Annex 1'],3:['Annex 2'],4:['SM Fairview Parkway']})
PT=dict(fair={1:[(14.73417,121.05944)]},ala={1:[(14.41726,121.04052),(14.4164,121.04159)]},north={1:[(14.65515,121.03207)]})
def ids(k):
    o={}
    R=[(((r['names'] or {}).get('primary') or ''),wkb.loads(r['geometry'])) for r in pq.read_table(f'city/{k}/building.parquet',columns=['names','geometry']).to_pylist()]
    for i,n in NM.get(k,{}).items(): o.setdefault(i,[]).extend(g.buffer(.00002) for a,g in R if a in n)
    for i,p in PT.get(k,{}).items(): o.setdefault(i,[]).extend(min((g for a,g in R if g.distance(Point(x,y))<.0004 and g.area>4e-7),key=lambda g:g.centroid.distance(Point(x,y))).buffer(.00002) for y,x in p)
    for i in o: o[i]=[g if g.contains(g.centroid) else g.convex_hull for g in o[i]]
    return o
