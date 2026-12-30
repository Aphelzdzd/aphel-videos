# wider map data (about 9 km) around every street, for the sharp drawn map outside the 3D city
import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor as X
P=json.load(open('places.json'));J=[]
for k,(a,o) in P.items():
    os.makedirs('wide/'+k,exist_ok=True);r=.040
    for th,ty in(('buildings','building'),('transportation','segment'),('base','land_use'),('base','water')):
        if not os.path.exists(f'wide/{k}/{ty}.parquet'): J.append((k,th,ty,f'{o-r},{a-r},{o+r},{a+r}'))
def g(j):
    k,th,ty,b=j
    p=subprocess.run(['python3','../../city_getw.py',th,ty,b],cwd='wide/'+k,capture_output=True,text=True);return k,ty,(p.stdout or p.stderr)[-70:].split('[')[0]
with X(3) as e:
    for r in e.map(g,J): print(*r,flush=True)
print('ALL DONE')
