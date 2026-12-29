patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,24,560,90)
patch('P',9,9,117.6,5.4,126.9,19.3,560,130)
exec(open('photo.py').read()); exec(open('../bcity/city_prep.py').read())
import shutil; from camp import camp,Q
P=json.load(open('places.json'))
# wide area: real mountains, measured from the school's own height, flat close to the school
def area(n,box,L,half=.045):
    a0,o0=np.mean([P[k] for k in L],0); patch(n,11,10,*box,360,200)
    m=meta[n]; gw,gh=m['gw'],m['gh']; h=np.fromfile(f'data/{n}.bin','<f4').reshape(gh,gw); lo=box[0]+(box[2]-box[0])*np.arange(gw)/(gw-1); la=box[3]-(box[3]-box[1])*np.arange(gh)/(gh-1); LO,LA=np.meshgrid(lo,la)
    ref=np.median([h[np.argmin(abs(la-P[k][0])),np.argmin(abs(lo-P[k][1]))] for k in L]); e0=h.copy(); h=np.maximum(0,h-ref); print(n,'school height',ref)
    for k in L:
        r=np.maximum(abs(LA-P[k][0]),abs(LO-P[k][1])); u=np.clip((r-half*1.15)/(half*1.6),0,1); h=h*(u*u*(3-2*u))
    b=np.minimum(np.minimum(LO-box[0],box[2]-LO),np.minimum(LA-box[1],box[3]-LA)); b=np.clip((b-m['mg'])/.07,0,1); b=b*b*(3-2*b); h=np.where(e0<0,np.minimum(e0,0)*(h>=0),e0*(1-b)+h*b)
    h.astype('<f4').tofile(f'data/{n}.bin')
area('M1',(122.0,10.45,122.8,11.45),['walang','bayag'])
area('M2',(123.4,12.95,124.15,13.65),['hindi'])
area('M3',(120.05,15.6,120.75,16.3),['ano'])
area('M4',(120.8,14.32,121.55,14.95),['parang','antipolo'])
area('M5',(120.6,13.58,121.28,14.21),['tulo'])
area('M6',(121.75,6.6,122.45,7.3),['putik'])
area('M7',(120.1,17.0,120.8,17.7),['suso'])
for k,(a,o) in P.items():
    photo('L_'+k,14,12,o-.045,a-.045,o+.045,a+.045,120,150,soft=3,k=1.6,minpx=1500)
    np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
    if os.environ.get('NOCITY'): continue
    ks=['inuman','cabading'] if k=='antipolo' else [k]; h=(1.66,1.70) if k=='antipolo' else (1.2,1.4)
    city('city/'+k,(a,o),h,3000 if k=='antipolo' else 2400,{i+1:[camp(q)[0]] for i,q in enumerate(ks)})
    for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'data/{k}_{f}')
