import os,sys
k=sys.argv[1]; R=os.getcwd(); d=f'w_{k}'; os.makedirs(d+'/data',exist_ok=True)
for f in('city','tiles','ENGINE','SKILL','places.json','ids.py','prep1.py','photo.py'):
    if not os.path.lexists(f'{d}/{f}'): os.symlink(f'{R}/{f}',f'{d}/{f}')
os.chdir(d); src=open('prep1.py').read(); exec(src[:src.index("exec(open('m1.py')")])
exec(open('/tmp/claude-0/s/536272459585/scratchpad/bcity/city_prep.py').read()); exec(open('ids.py').read())
P=json.load(open('places.json')); H=dict(upd=(2.15,1.95)).get(k,(1.35,1.5)); I=ids(k); print(k,{i:len(v) for i,v in I.items()},[round(x,5) for v in I.values() for x in v[-1].bounds])
city('city/'+k,tuple(P[k]),H,4000 if k=='upd' else 2600,I,**({'boost':1.0} if k=='dlsu' else {}))
import shutil
for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'{R}/data/{k}_{f}')
