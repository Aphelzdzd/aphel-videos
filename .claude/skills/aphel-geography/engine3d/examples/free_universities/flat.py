# flat.py name src lon0 lat0 lon1 lat1 height_px : a sharp drawn map (real streets, houses, water) for everything outside the 3D city
import sys; src_=open('prep1.py').read(); exec(src_[:src_.index("exec(open('m1.py')")])
import pyarrow.parquet as pq,pyarrow.compute as pc,shapely
name,src=sys.argv[1:3]; lo0,la0,lo1,la1=map(float,sys.argv[3:7]); HP=int(sys.argv[7])
b=(mx(lo0),my(la1),mx(lo1),my(la0)); ph=HP; pw=round(ph*(b[2]-b[0])/(b[3]-b[1])); kmw=111.32*math.cos(math.radians((la0+la1)/2))*(lo1-lo0); s=pw/kmw
g=np.asarray(mosaic('sat',14,*b).resize((pw,ph),Image.BICUBIC)).astype(np.float32)/255
g=np.clip(g,0,1)**.62; q=g.mean(-1,keepdims=True); g=np.clip(q+(g-q)*1.35,0,1)*np.array([1.02,1.0,.95],np.float32); g=g*.12+np.array([.735,.725,.665],np.float32)*.88
im=Image.fromarray((g*255).astype(np.uint8)); del g,q; d=ImageDraw.Draw(im)
def XY(c): return np.stack([((c[:,0]+180)/360-b[0])/(b[2]-b[0])*pw,((1-np.log(np.tan(np.pi/4+np.radians(c[:,1])/2))/np.pi)/2-b[1])/(b[3]-b[1])*ph],1)
def rd(n,cols): 
    t=pq.read_table(f'{src}/{n}.parquet',columns=cols); return t,shapely.from_wkb(t.column('geometry').to_numpy(zero_copy_only=False))
t,G=rd('land_use',['class','geometry']); C=t.column('class').to_pylist()
for c,x in zip(C,G):
    if c in('park','grass','garden','golf_course','fairway','pitch','village_green','recreation_ground','green'):
        for p in getattr(x,'geoms',[x]):
            if p.geom_type=='Polygon': d.polygon(list(map(tuple,XY(shapely.get_coordinates(p.exterior)))),fill=(104,158,84) if c!='grass' else (128,172,98))
t,G=rd('water',['class','geometry']); C=t.column('class').to_pylist()
for c,x in zip(C,G):
    if c in('swimming_pool','ditch','drain'): continue
    for p in getattr(x,'geoms',[x]):
        if p.geom_type=='LineString': p=p.buffer(.00006) if c in('canal','river','stream') else None
        if p is not None and p.geom_type=='Polygon':
            d.polygon(list(map(tuple,XY(shapely.get_coordinates(p.exterior)))),fill=(64,142,164))
            for h in p.interiors: d.polygon(list(map(tuple,XY(shapely.get_coordinates(h)))),fill=(170,176,150))
wd=dict(motorway=.022,trunk=.022,primary=.019,secondary=.016,tertiary=.012,unclassified=.009,residential=.0075,living_street=.0065,pedestrian=.006,service=.0045)
t,G=rd('segment',['class','geometry']); C=t.column('class').to_pylist(); R=sorted(((wd[c],i) for i,c in enumerate(C) if c in wd)); L={i:list(map(tuple,XY(shapely.get_coordinates(G[i])))) for _,i in R}
for e,col in((.0045,(196,192,182)),(0,None)):
    for w,i in R: d.line(L[i],fill=col or ((92,98,110) if w>.010 else (112,116,124)),width=max(1,round((w+e)*s)),joint='curve' if w>.01 else None)
for w,i in R:
    if w>.012: d.line(L[i],fill=(236,214,120),width=1)
t,G=rd('building',['height','num_floors','geometry']); H=t.column('height').to_numpy(zero_copy_only=False); F=t.column('num_floors').to_numpy(zero_copy_only=False)
roofs=np.array([[168,86,64],[150,74,60],[176,180,184],[196,198,198],[142,150,158],[188,112,82],[122,140,150],[208,206,198],[104,132,120],[160,150,140]]); rg=np.random.default_rng(3); n=len(G); RC=(roofs[rg.integers(10,size=n)]*(.88+.2*rg.random((n,1)))).clip(0,255).astype(int); r_=rg.random(n)
G=np.array([max(g.geoms,key=lambda q:q.area) if g.geom_type=='MultiPolygon' else g for g in G],object); A=shapely.area(G)*1.195e10; E=shapely.get_exterior_ring(G); CO,ix=shapely.get_coordinates(E,return_index=True); P=XY(CO); st=np.searchsorted(ix,np.arange(n+1)); hh=np.where(np.isfinite(H.astype(float)),H.astype(float),np.where(np.isfinite(F.astype(float)),F.astype(float)*3.4+1,5+5*r_)); hh=np.minimum(hh,60)/1000*s
ok=[i for i in range(n) if A[i]>=24 and st[i+1]-st[i]>3]
for i in ok:
    p=P[st[i]:st[i+1]]; d.polygon((p+[hh[i]*.55,-hh[i]*.30]).ravel().tolist(),fill=(74,76,84))
for i in ok:
    p=P[st[i]:st[i+1]]; d.polygon((p+[0,-hh[i]*.18]).ravel().tolist(),fill=tuple(RC[i]))
im.save(f'data/{name}.jpg',quality=90)
fe=ph//22; yy=np.minimum(np.arange(ph//4),np.arange(ph//4)[::-1])/(fe/4); xx=np.minimum(np.arange(pw//4),np.arange(pw//4)[::-1])/(fe/4); a=np.clip(np.minimum(yy[:,None],xx[None]),0,1); a=a*a*(3-2*a); Image.fromarray((a*255).astype(np.uint8)).save(f'data/{name}_a.png')
gw=140; gh=round(gw*ph/pw); np.zeros(gw*gh,'<f4').tofile(f'data/{name}.bin')
json.dump(dict(box=b,gw=gw,gh=gh,w=pw,h=ph,mg=fe*(lo1-lo0)/pw*1.55,lon=[lo0,lo1],lat=[la0,la1]),open(f'data/{name}.meta','w')); print(name,pw,ph,'m/px',1000/s,len(ok),'houses')
