import json,math,pyarrow.parquet as pq
from shapely import wkb
from shapely.geometry import Point,box
from shapely.ops import unary_union,linemerge
P=json.load(open('places.json'))
ST=dict(teka=['Teka Street'],walang=['Walang Walang Street'],paramdam=['Paramdam Street'],pakiusap=['Pakiusap Street'],manahimik=['Manahimik Street'],liko=['Biglang Liko Street'],whiz=['Cheese Whiz Street','Eden Cheese Street'],tsis=['Tsismosa Street'],dito=['Dito Street','Doon Street'],batugan=['Batugan Street'])
def lines(k,n):
    a,o=P[k];L=[wkb.loads(r['geometry']) for r in pq.read_table(f'city/{k}/segment.parquet',columns=['names','geometry']).to_pylist() if ((r['names'] or {}).get('primary') or '')==n]
    if k=='dito' and n=='Doon Street': L=[l for l in L if l.distance(Point(o,a))<.003]
    return L
def near(k,n,r=.0017):
    a,o=P[k];g=unary_union(lines(k,n));return g.intersection(Point(*g.interpolate(.5,normalized=True).coords[0]).buffer(r)) if g.geom_type=='LineString' else g.intersection(Point(o,a).buffer(r))
def schools():
    o={}
    for r in pq.read_table('city/batugan/land_use.parquet',columns=['names','subtype','geometry']).to_pylist():
        n=(r['names'] or {}).get('primary') or '';g=wkb.loads(r['geometry'])
        if r['subtype']=='education' and g.geom_type in('Polygon','MultiPolygon'): o[n]=g
    return o
def ids(k):
    d={i+1:[near(k,n).buffer(.00021)] for i,n in enumerate(ST[k])}
    if k=='batugan':
        for i,(n,g) in enumerate(schools().items()): d[i+2]=[g.buffer(.00004)]
    return d
if __name__=='__main__':
    O={};m=lambda g:g.length*109000
    for k in ST:
        try:
            a,o=P[k];O[k]=[]
            for n in ST[k]:
                L=lines(k,n);u=unary_union(L);g=linemerge(L) if len(L)>1 else L[0]
                O[k].append([[[round(c[1],6),round(c[0],6)] for c in l.coords] for l in L]);c=u.centroid
                print(k,n,len(L),'parts',round(m(u)),'m centre',round(c.y,5),round(c.x,5),'bounds m',round((u.bounds[2]-u.bounds[0])*107700),round((u.bounds[3]-u.bounds[1])*110600))
        except Exception as e: print(k,'wait',repr(e)[:80])
    try:
        for n,g in schools().items(): print('school',n,round(g.centroid.y,5),round(g.centroid.x,5),'to street m',round(g.distance(unary_union(lines('batugan','Batugan Street')))*109000)); O.setdefault('sch',[]).append([n,g.centroid.y,g.centroid.x])
    except Exception as e: print(repr(e)[:80])
    json.dump(O,open('data/streets.json','w'))
