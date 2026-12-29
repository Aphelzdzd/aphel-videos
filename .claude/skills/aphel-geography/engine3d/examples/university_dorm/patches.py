src=open('prep1.py').read(); exec(src[:src.index("exec(open('m1.py')")])
_m=json.load(open('data/meta.json')); 
for k in('A','B','P','M1'): meta[k]=_m[k]
exec(open('photo.py').read()); P=json.load(open('places.json'))
photo('M2',14,12,120.86,14.46,121.15,14.715,240,240,soft=3,k=1.4,minpx=1500)
np.zeros(meta['M2']['gw']*meta['M2']['gh'],'<f4').tofile('data/M2.bin')
for k in('ust','dlsu','admu','upd'):
    a,o=P[k]; photo('L_'+k,15,12,o-.023,a-.023,o+.023,a+.023,120,150,soft=3,k=1.4,minpx=1500)
    np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
meta['L_taal']=_m['L_taal']
json.dump(meta,open('data/meta.json','w'))
