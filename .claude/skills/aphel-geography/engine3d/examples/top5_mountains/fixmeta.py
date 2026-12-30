import json,math,numpy as np,shutil,glob
m={}
for f in glob.glob('data/meta_*.json'):m.update(json.load(open(f)))
m={k:m[k] for k in 'ABPMNQUV'};json.dump(m,open('data/meta.json','w'))
q=m['P'];h=np.fromfile('../../kalye/data/P.bin','<f4').reshape(q['gh'],q['gw']);b=q['box']
lo=(b[0]+(b[2]-b[0])*np.arange(q['gw'])/(q['gw']-1))*360-180;y=b[1]+(b[3]-b[1])*np.arange(q['gh'])/(q['gh']-1);la=np.degrees(np.arctan(np.sinh(np.pi*(1-2*y))));LO,LA=np.meshgrid(lo,la);k=np.full(h.shape,.3)
for n in 'MN':
    z=m[n];d=np.maximum(np.maximum(z['lon'][0]-LO,LO-z['lon'][1]),np.maximum(z['lat'][0]-LA,LA-z['lat'][1]));u=np.clip((d-.05)/.6,0,1);k=np.minimum(k,.3*u*u*(3-2*u))
np.where(k<.299,np.maximum(h,0)*k,np.where(h>0,h*k,h)).astype('<f4').tofile('data/P.bin')
