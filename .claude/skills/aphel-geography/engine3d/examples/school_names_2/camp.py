import json,math,pyarrow.parquet as pq
from shapely import wkb
from shapely.geometry import Point
# exact school points (Overture); places.json = map centres
Q=dict(college=(11.15521,125.63625),gaya=(14.79548,121.04933),buhay=(14.42829,121.44834),pahinga=(13.91611,121.42159),tinago=(9.60832,123.8252),talon=(6.90913,122.11381),moon=(14.49235,121.0098),bolbolo=(17.37214,120.60114),bayag=(10.76852,122.35049),sigma=(11.42346,122.6644))
want=dict(college='College Elem',gaya='Gaya-Gaya Elem',buhay='Buhay Elem',pahinga='Pahinga Norte Elem',tinago='Tinago Elem',talon='Talon-Talon Elem',moon='Moonwalk National',bolbolo='Bolbolo Elem',bayag='Bayag Elem',sigma='Sigma')
def camp(k):
    a,o=Q[k];best=None
    for r in pq.read_table('city/'+k+'/land_use.parquet',columns=['names','subtype','class','geometry']).to_pylist():
        n=((r['names'] or {}).get('primary') or '');g=wkb.loads(r['geometry'])
        if g.geom_type not in('Polygon','MultiPolygon') or r['subtype']!='education': continue
        if n.lower().startswith(want[k].lower()) or g.contains(Point(o,a)):
            if n.lower().startswith(want[k].lower()): best=(g,n);break
            best=best or (g,n)
    if best: return best[0].buffer(.00004),best[1] or 'no name'
    return Point(o,a).buffer(.00048),0
def nb(k,g): return sum(g.contains(wkb.loads(r['geometry']).centroid) for r in pq.read_table('city/'+k+'/building.parquet',columns=['geometry']).to_pylist())
if __name__=='__main__':
    C={}
    for k in want:
        try: g,f=camp(k)
        except Exception as e: print(k,'wait',str(e)[:60]);continue
        c=g.centroid;C[k]=(c.y,c.x);b=g.bounds;print(k,f or 'POINT ONLY',round(c.y,5),round(c.x,5),'m',round((b[2]-b[0])*107000),round((b[3]-b[1])*110600),'buildings',nb(k,g))
    json.dump(C,open('data/camp.json','w'))
