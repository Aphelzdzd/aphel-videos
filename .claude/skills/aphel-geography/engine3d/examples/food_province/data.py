import json
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
F=json.load(open('/home/user/aphel-videos/.claude/skills/aphel-geography/data/ph_provinces.geojson'))['features'];G=[shape(f['geometry']) for f in F];NM=[f['properties']['name'] for f in F];T=STRtree(G)
O=[r for r in json.load(open('../next/w.json')) if (r[4] or 0)>=.5 and r[5]!='permanently_closed'];out={'pts':{},'poly':{}}
M={'lomi':['Batangas'],'batchoy':['Iloilo','Cebu'],'kinalas':['Camarines Sur','Albay','Sorsogon','Camarines Norte','Masbate','Catanduanes'],'chicharon':['Bulacan']}
for k,ps in M.items():
    seen=set();L=[]
    for r in O:
        if k not in r[6]:continue
        p=Point(r[1],r[0]);i=int(T.nearest(p));key=(round(r[0],3),round(r[1],3))
        if G[i].distance(p)>=.05 or key in seen:continue
        seen.add(key);L.append([round(r[0],4),round(r[1],4),(2 if k=='batchoy' and NM[i]=='Cebu' else 1) if NM[i] in ps else 0])
    out['pts'][k]=L;print(k,len(L),sum(x[2]==1 for x in L),sum(x[2]==2 for x in L))
print(sorted(NM))
for n in ['Batangas','Iloilo','Cebu','Camarines Sur','Albay','Sorsogon','Camarines Norte','Masbate','Catanduanes','Bulacan']:
    i=NM.index(n);g=G[i].simplify(.004);out['poly'][n]=[[[round(a,3),round(b,3)] for b,a in q.exterior.coords] for q in getattr(g,'geoms',[g]) if q.area>.002]
json.dump(out,open('data/pts.json','w'));import os;print(os.path.getsize('data/pts.json'),{n:len(v) for n,v in out['poly'].items()})
