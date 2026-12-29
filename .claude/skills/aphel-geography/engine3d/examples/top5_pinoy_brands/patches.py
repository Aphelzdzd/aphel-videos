_m=json.load(open('../p10/data/meta.json'))
for k in 'ABP': meta[k]=_m[k]
import shutil; from shapely.geometry import Point,shape; import pyarrow.parquet as pq,shapely
exec(open('photo.py').read()); exec(open('../bcity/city_prep.py').read())
P=json.load(open('places.json')); P['manila']=[14.5990,120.9825]
src=open('../p12/patches.py').read(); exec(src[src.index('def area'):src.index('CEN={}')])
patch('B2',6,6,126.5,23.6,147.5,46.5,420,70)
patch('M1',11,10,120.50,13.42,121.46,15.02,360,200)
m=meta['M1']; gw,gh=m['gw'],m['gh']; h=np.fromfile('data/M1.bin','<f4').reshape(gh,gw); LO,LA=np.meshgrid(np.linspace(120.50,121.46,gw),np.linspace(15.02,13.42,gh))
for k,(a,o) in P.items():
    r=np.maximum(abs(LA-a),abs(LO-o)); u=np.clip((r-.028)/.05,0,1); h=np.where(h>0,h*(u*u*(3-2*u)),h)
h.astype('<f4').tofile('data/M1.bin')
def bl(k,la,lo):
    r=[shapely.from_wkb(x) for x in pq.read_table(f'city/{k}/building.parquet',columns=['geometry']).column(0).to_pylist()]
    return min(r,key=lambda g:g.distance(Point(lo,la))).buffer(.00003)
ID={'mega':{1:[bl('mega',14.58497,121.0568)]}}
for k,(a,o) in P.items():
    photo('L_'+k,15,12,o-.023,a-.023,o+.023,a+.023,120,150,soft=3,k=1.4,minpx=1500)
    np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
    city('city/'+k,(a,o),(1.35,1.5),2600,ID.get(k,{}))
    for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'data/{k}_{f}')
print(ID['mega'][1][0].bounds)
