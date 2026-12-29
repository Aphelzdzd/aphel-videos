_m=json.load(open('../p10/data/meta.json'))
for k in 'ABP': meta[k]=_m[k]
exec(open('photo.py').read()); exec(open('../bcity/city_prep.py').read())
import shutil; from shapely.geometry import Point
P=json.load(open('places.json'))
VC=dict(pangit=((0,-.12),.17),kilikili=((.21,.03),.20),saksak=((-.196,-.33),.20),mataba=((0,-.08),.20),paa=((-.07,.0),.17))   # houses around the village centre (km east, km south), radius km
def area(n,box,k,half=.045):
    patch(n,11,10,*box,360,200)
    m=meta[n]; gw,gh=m['gw'],m['gh']; h=np.fromfile(f'data/{n}.bin','<f4').reshape(gh,gw); lo=box[0]+(box[2]-box[0])*np.arange(gw)/(gw-1); la=box[3]-(box[3]-box[1])*np.arange(gh)/(gh-1); LO,LA=np.meshgrid(lo,la)
    ref=max(0,h[np.argmin(abs(la-P[k][0])),np.argmin(abs(lo-P[k][1]))]); e0=h.copy(); h=np.maximum(0,h-ref); print(n,'village height',ref)
    r=np.maximum(abs(LA-P[k][0]),abs(LO-P[k][1])); u=np.clip((r-half*1.15)/(half*1.6),0,1); h=h*(u*u*(3-2*u))
    b=np.minimum(np.minimum(LO-box[0],box[2]-LO),np.minimum(LA-box[1],box[3]-LA)); b=np.clip((b-m['mg'])/.07,0,1); b=b*b*(3-2*b); h=np.where(e0<0,np.minimum(e0,0)*(h>=0),e0*(1-b)+h*b)
    h.astype('<f4').tofile(f'data/{n}.bin')
CEN={}
for i,(k,(a,o)) in enumerate(P.items()):
    area(f'M{i+1}',(o-.38,a-.38,o+.38,a+.38),k)
for k,(a,o) in P.items():
    photo('L_'+k,14,12,o-.045,a-.045,o+.045,a+.045,120,150,soft=3,k=1.6,minpx=1500)
    np.zeros(meta['L_'+k]['gw']*meta['L_'+k]['gh'],'<f4').tofile(f'data/L_{k}.bin')
    (x,z),r=VC[k]; kx=111.32*math.cos(math.radians(a)); la,lo=a-z/110.6,o+x/kx; CEN[k]=(la,lo)
    from shapely import affinity
    g=affinity.scale(Point(lo,la).buffer(1),r/kx,r/110.6)
    city('city/'+k,(a,o),(1.35,1.5),2600,{1:[g]})
    for f in('ct.jpg','cm.png','cv.bin','cc.bin','city.json'): shutil.move('data/'+f,f'data/{k}_{f}')
json.dump(CEN,open('data/camp.json','w'))
