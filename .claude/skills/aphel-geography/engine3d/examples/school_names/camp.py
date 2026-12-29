import json,math,pyarrow.parquet as pq
from shapely import wkb
from shapely.geometry import Point
P=json.load(open('places.json'));Q={**{k:v for k,v in P.items() if k!='antipolo'},'cabading':[14.6286,121.22572],'inuman':[14.62466,121.21732]}
want=dict(walang='Walang Elem',hindi='Hindi Elem',parang='Parang Elem',putik='Putik Central',suso='Suso Elem',inuman='Inuman Elem',cabading='Cabading Elem',bayag='Bayag National',ano='Ano Elem',tulo='Tulo Elem')
def camp(k):
    d='city/'+('antipolo' if k in('cabading','inuman') else k);a,o=Q[k]
    for r in pq.read_table(d+'/land_use.parquet',columns=['names','geometry']).to_pylist():
        if ((r['names'] or {}).get('primary') or '').startswith(want[k]): return wkb.loads(r['geometry']).buffer(.00004),1
    c=math.cos(math.radians(a)); return Point(o,a).buffer(.00048),0
def nb(k,g):
    d='city/'+('antipolo' if k in('cabading','inuman') else k);n=0
    for r in pq.read_table(d+'/building.parquet',columns=['geometry']).to_pylist():
        if g.contains(wkb.loads(r['geometry']).centroid): n+=1
    return n
if __name__=='__main__':
    C={}
    for k in want:
        g,f=camp(k);c=g.centroid;C[k]=(c.y,c.x);b=g.bounds;print(k,'polygon' if f else 'point only',round(c.y,5),round(c.x,5),'size m',round((b[2]-b[0])*107000),round((b[3]-b[1])*110600),'buildings',nb(k,g))
    a,b=C['inuman'],C['cabading'];print('inuman-cabading km',math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*111.32*math.cos(math.radians(14.63))))
    a,b=Q['inuman'],Q['cabading'];print('points km',math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*111.32*math.cos(math.radians(14.63))))
    json.dump(C,open('data/camp.json','w'))
