import sys,json,shutil,os
exec(open('prep.py').read().split('SEA=[')[0])
exec(open('SKILL/engine3d/city_prep.py').read())
from camp import ids,P
k=sys.argv[1];r=os.path.abspath('.');I=ids(k);os.makedirs('t_'+k+'/data',exist_ok=True);os.chdir('t_'+k)
for n in('ENGINE','SKILL','tiles'):
    if not os.path.exists(n): os.symlink(r+'/'+n,n)
city(r+'/city/'+k,P[k],(1.2,1.4),2400,I)
for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'{r}/data/{k}_{f}')
print(k,'ok')
