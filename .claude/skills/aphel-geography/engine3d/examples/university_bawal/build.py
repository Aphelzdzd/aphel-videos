import json,shutil,sys,os
src=open('prep.py').read(); exec(src.split("exec(open('patches.py')")[0]); exec(open('photo.py').read()); exec(open('../bcity/city_prep.py').read())
import pyarrow.parquet as pq
from shapely import wkb
a,o=14.1640,121.2412
if sys.argv[1]=='city':
    ids={}
    for r in pq.read_table('city/uplb/building.parquet',columns=['names','geometry']).to_pylist(): pass
    city('city/uplb',(a,o),(1.3,1.45),2600,{}); 
    for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'data/uplb_{f}')
else:
    p29=json.load(open('../p29/data/meta.json')); p15=json.load(open('../p15/data/meta.json'))
    for k in 'ABP': meta[k]=p29[k]
    meta['M1']=p15['M1']
    patch('M6',14,12,121.10,14.05,121.36,14.29,260,240); patch('M2',14,12,120.86,14.46,121.15,14.715,240,240); shutil.copy('../p15/data/M2.bin','data/M2.bin') if (meta['M2']['gw'],meta['M2']['gh'])==(p15['M2']['gw'],p15['M2']['gh']) else print('M2 grid differs')
    meta['M5']=p15['M5']
    for k,(a1,o1) in dict(ust=(14.6097,120.9894),upd=(14.6505,121.0625)).items():
        photo('L_'+k,15,12,o1-.023,a1-.023,o1+.023,a1+.023,120,150,soft=3,k=1.4,minpx=1500); np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
    photo('L_uplb',15,12,o-.023,a-.023,o+.023,a+.023,120,150,soft=3,k=1.4,minpx=1500)
    np.zeros(meta['L_uplb']['gw']*meta['L_uplb']['gh'],'<f4').tofile('data/L_uplb.bin')
    for n in('M1','M6'):
        m=meta[n]; shutil.copy('../p15/data/M1.bin','data/M1.bin') if n=='M1' else 0; gw,gh=m['gw'],m['gh']; h=np.fromfile(f'data/{n}.bin','<f4').reshape(gh,gw); LO,LA=np.meshgrid(np.linspace(*m['lon'],gw),np.linspace(m['lat'][1],m['lat'][0],gh))
        r=np.maximum(abs(LA-a),abs(LO-o)); u=np.clip((r-.019)/.03,0,1); u=u*u*(3-2*u); near=np.clip(1-(np.hypot(LA-14.14,LO-121.2)-.12)/.1,0,1)
        k=1-near*.62; h=np.where(h>0,np.maximum(0,h-25*near)*u*k,h); h.astype('<f4').tofile(f'data/{n}.bin'); print(n,h.max())
    json.dump(meta,open('data/meta.json','w')); print(list(meta))
