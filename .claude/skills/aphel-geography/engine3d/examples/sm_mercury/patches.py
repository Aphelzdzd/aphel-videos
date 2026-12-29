_m=json.load(open('../p10/data/meta.json'))
for k in 'ABP': meta[k]=_m[k]
import shutil; from shapely.geometry import Point,shape; import pyarrow.parquet as pq,shapely
exec(open('photo.py').read()); exec(open('../bcity/city_prep.py').read())
P=json.load(open('places.json'))
src=open('../p12/patches.py').read(); exec(src[src.index('def area'):src.index('CEN={}')])
area('M1',(120.60,14.24,121.42,15.02),'north',.09)
def bl(k,la,lo):
    r=[shapely.from_wkb(x) for x in pq.read_table(f'city/{k}/building.parquet',columns=['geometry']).column(0).to_pylist()]
    return min(r,key=lambda g:g.distance(Point(lo,la))).buffer(.00003)
ID={'quiapo':{1:[bl('quiapo',14.59852,120.9819)]},'north':{1:[bl('north',14.65684,121.03035)],2:[bl('north',14.65682,121.02751)],3:[bl('north',14.65652,121.03235)]}}
for k,(a,o) in P.items():
    photo('L_'+k,14,12,o-.0225,a-.045,o+.0225,a+.02,120,150,soft=3,k=1.4,minpx=1500) if 0 else photo('L_'+k,15,12,o-.023,a-.023,o+.023,a+.023,120,150,soft=3,k=1.4,minpx=1500)
    np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
    city('city/'+k,(a,o),(1.35,1.5),2600,ID[k])
    for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'data/{k}_{f}')
for k in ID:
    for i,g in ID[k].items(): print(k,i,[round(v,5) for v in g[0].minimum_rotated_rectangle.exterior.coords[0]],[[round(a,5),round(b,5)] for a,b in g[0].minimum_rotated_rectangle.exterior.coords])
