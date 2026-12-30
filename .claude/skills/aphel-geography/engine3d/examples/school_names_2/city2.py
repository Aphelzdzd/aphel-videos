import sys,json,shutil,os
exec(open('prep.py').read().split('SEA=[')[0])
exec(open('../bcity/city_prep.py').read())
from camp import camp
from shapely.geometry import Polygon
X=json.load(open('data/extra.json'));P=json.load(open('places.json'));P['pahinga']=[13.9124,121.4158]
k=sys.argv[1];a,o=P[k];os.makedirs('t_'+k+'/data',exist_ok=True)
g2=Polygon([(q[1],q[0]) for q in X['poly'][k]]).buffer(.00004)
g1=camp(k)[0];r=os.path.abspath('.')
os.chdir('t_'+k)
for n in('ENGINE','SKILL','tiles'):
    if os.path.exists(r+'/'+n) and not os.path.exists(n): os.symlink(r+'/'+n,n)
city(r+'/city/'+k,(a,o),(1.2,1.4),2400,{1:[g1],2:[g2]})
for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'{r}/data/{k}_{f}')
print(k,'ok')
