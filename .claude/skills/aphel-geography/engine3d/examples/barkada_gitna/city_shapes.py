import pickle,pyarrow.parquet as pq,shapely,json
from shapely.ops import unary_union
from shapely.geometry import box
C=pickle.load(open('ncr.pkl','rb'))
L=[shapely.from_wkb(r['geometry']) for r in pq.read_table('nl/land.parquet').to_pylist() if r['class'] in('land','island','islet')]
L=[g for g in L if 'Polygon' in g.geom_type];bb=box(120.88,14.3,121.2,14.8);land=unary_union([shapely.make_valid(g).intersection(bb) for g in L])
W=[(r['class'],shapely.from_wkb(r['geometry'])) for r in pq.read_table('nl/water.parquet').to_pylist()]
lk=unary_union([shapely.make_valid(g) for c,g in W if 'Polygon' in g.geom_type and c in('lake','lagoon','water') and g.area*12000>20]);print('lake',lk.area*12000)
land=land.difference(lk)
pop={'Quezon City':3084270,'Manila':1902590,'Caloocan':1712945,'Taguig':1308085,'Pasig':853050,'Valenzuela':725173,'Parañaque':703245,'Las Piñas':615549,'Muntinlupa':552225,'Mandaluyong':465902,'San Juan':134312,'Marikina':471323,'Malabon':389454,'Navotas':253353,'Makati':304344,'Pasay':458119,'Pateros':67812}
o={}
for k,v in pop.items():
    g=C[k].intersection(land);ps=[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area*12000>.4]
    ps=[p.simplify(.0002) for p in ps]
    o[k]=dict(pop=v,km2=round(sum(p.area for p in ps)*111.2*107.7,1),polys=[[[round(x,5),round(y,5)] for x,y in p.exterior.coords] for p in ps],c=[round(q,4) for q in max(ps,key=lambda p:p.area).representative_point().coords[0]])
    print(k,o[k]['km2'],len(ps),sum(len(p) for p in o[k]['polys']),o[k]['c'])
json.dump(o,open('ncr.json','w'),ensure_ascii=False)
