# real city in 3D from Overture Maps / OpenStreetMap footprints. Run from patches.py after photo():
#   CITY=dict(src=folder with *.parquet, c=(lat,lon), half=(km east, km north), px=4096, ids={id:[polygons lon/lat]}, over={id:(min h,max h)})
def city(src,c,half,px=4096,ids={},isle=None,minarea=28,nobridge=[],boost=1.2,seed=3):
    import pyarrow.parquet as pq, mapbox_earcut as ec
    from shapely import wkb, STRtree
    from shapely.geometry import Polygon,box as sbox,Point
    from shapely.ops import unary_union
    from PIL import ImageDraw,ImageFilter
    rg=np.random.default_rng(seed); la0,lo0=c; KX=111.32*math.cos(math.radians(la0)); KY=110.6
    X=lambda lo:(lo-lo0)*KX; Z=lambda la:-(la-la0)*KY; hx,hz=half; pw=px; ph=round(px*hz/hx); s=pw/(2*hx)
    pix=lambda p:((X(p[0])+hx)*s,(Z(p[1])+hz)*s); bb=sbox(lo0-hx/KX,la0-hz/KY,lo0+hx/KX,la0+hz/KY)
    rd=lambda n,cols:pq.read_table(f'{src}/{n}.parquet',columns=cols).to_pylist(); nm=lambda r:(r['names'] or {}).get('primary') or ''
    # ground picture: the satellite photo, sharpened with real streets and water
    b=(mx(lo0-hx/KX),my(la0+hz/KY),mx(lo0+hx/KX),my(la0-hz/KY)); g=np.asarray(mosaic('sat',15,*b).resize((pw,ph),Image.BICUBIC)).astype(np.float32)/255
    g=np.clip(g,0,1)**.62; q=g.mean(-1,keepdims=True); g=np.clip(q+(g-q)*1.35,0,1)*np.array([1.02,1.0,.95]); g=g*.72+np.array([.80,.78,.72])*.28
    im=Image.fromarray((g*255).astype(np.uint8)); d=ImageDraw.Draw(im); gl=Image.new('L',(pw,ph),0); dg=ImageDraw.Draw(gl); wt=Image.new('L',(pw,ph),0); dw=ImageDraw.Draw(wt); isl=Image.new('L',(pw//2,ph//2),0)
    polys=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='Polygon']; lines=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='LineString']
    for r in rd('land_use',['names','subtype','class','geometry']):
        G=wkb.loads(r['geometry'])
        if G.intersects(bb) and r['class'] in('park','grass','garden','golf_course','fairway','pitch','village_green','recreation_ground','green'):
            for p in polys(G): d.polygon([pix(v) for v in p.exterior.coords],fill=(104,158,84) if r['class']!='grass' else (128,172,98))
    W=[]
    for r in rd('water',['names','class','geometry']):
        G=wkb.loads(r['geometry'])
        if not G.intersects(bb) or r['class'] in('swimming_pool','ditch','drain'): continue
        W+=polys(G)
        for l in lines(G):
            if r['class'] in('canal','river','stream') and 'Pasig' not in nm(r): W.append(l.buffer(.00007 if r['class']!='stream' else .00005))
    W=unary_union(W)
    for p in polys(W):
        dw.polygon([pix(v) for v in p.exterior.coords],fill=255)
        for h in p.interiors: dw.polygon([pix(v) for v in h.coords],fill=0)
    wd=dict(motorway=.020,trunk=.020,primary=.017,secondary=.014,tertiary=.011,unclassified=.0085,residential=.0070,living_street=.006,pedestrian=.006,service=.0042); R=[]
    for r in rd('segment',['names','class','geometry']):
        G=wkb.loads(r['geometry']); w=wd.get(r['class'])
        if w and G.intersects(bb): R.append((w,nm(r),[pix(v) for v in G.coords]))
    R.sort(key=lambda r:r[0])
    for e,col in((.0045,(196,192,182)),(0,None)):
        for w,n,l in R:
            k=max(2,round((w+e)*s)); cc=col or ((92,98,110) if w>.010 else (112,116,124)); d.line(l,fill=cc,width=k,joint='curve')
            for v in(l[0],l[-1]): d.ellipse([v[0]-k/2,v[1]-k/2,v[0]+k/2,v[1]+k/2],fill=cc)
    for w,n,l in R:
        if w>.010: d.line(l,fill=(236,214,120),width=max(1,round(.0009*s)))
        if w>.0042: dg.line(l,fill=255 if w>.010 else 150,width=max(2,round(w*s*.8)))
    br=Image.new('L',(pw,ph),0); db=ImageDraw.Draw(br)
    for w,n,l in R:
        if w>=.0085: db.line(l,fill=255,width=max(2,round((w+.002)*s)))
    a_=np.asarray(wt).copy(); a_[(np.asarray(br)>0)&(a_>0)]=128; yy,xx=np.mgrid[0:ph,0:pw]
    for la,lo,rk in nobridge: cx_,cy_=pix((lo,la)); m_=(xx-cx_)**2+(yy-cy_)**2<(rk*s)**2; a_[m_&(a_==128)]=255
    wt=Image.fromarray(a_)          # 128 = road over water: a bridge today, open water long ago
    # buildings
    ID=[(k,Polygon(p) if not hasattr(p,'geom_type') else p) for k,v in ids.items() for p in v]
    B=[]; sh=Image.new('L',(pw,ph),0); ds=ImageDraw.Draw(sh)
    for r in rd('building',['names','height','num_floors','geometry','bbox','is_underground']):
        q=r['bbox']
        if q['xmin']<bb.bounds[0] or q['xmax']>bb.bounds[2] or q['ymin']<bb.bounds[1] or q['ymax']>bb.bounds[3]: continue
        for G in polys(wkb.loads(r['geometry'])):
            P=np.array([(X(v[0]),Z(v[1])) for v in G.exterior.coords[:-1]]); p=Polygon(P*1000).buffer(0).simplify(.9)
            if p.geom_type!='Polygon' or p.area<minarea: continue
            P=np.array(p.exterior.coords[:-1]); 
            if Polygon(P).exterior.is_ccw: P=P[::-1]
            A=p.area; cx,cz=p.centroid.x/1000,p.centroid.y/1000; ll=Point(cx/KX+lo0,la0-cz/KY); k=next((i for i,z in ID if z.contains(ll)),0)
            f=r['num_floors']; h=r['height'] or (f*3.4+1 if f else None)
            if h is None: h=3.2*(1+rg.integers(1,3 if A<90 else 4 if A<400 else 5))+rg.random()*1.6
            B.append((P/1000,min(h,170)*boost/1000,k,nm(r),(cx,cz))); o=h*boost/1000
            pp=[((v[0]+hx)*s,(v[1]+hz)*s) for v in P/1000]; qq=[(x+o*.62*s,y-o*.42*s) for x,y in pp]
            for i in range(len(pp)): j=(i+1)%len(pp); ds.polygon([pp[i],pp[j],qq[j],qq[i]],fill=255)
            ds.polygon(qq,fill=255)
    a=np.asarray(im).astype(np.float32)*(1-.42*np.asarray(sh.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255)[...,None]
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save('data/ct.jpg',quality=92)
    if isle is not None: ImageDraw.Draw(isl).polygon([(x/2,y/2) for x,y in map(pix,isle)],fill=255)
    mk=lambda i:np.asarray(i.resize((pw//2,ph//2),Image.LANCZOS))
    Image.fromarray(np.dstack([mk(wt),mk(gl.filter(ImageFilter.GaussianBlur(5))),np.asarray(isl.filter(ImageFilter.GaussianBlur(1)))]).astype(np.uint8)).save('data/cm.png')
    walls=np.array([[238,226,204],[226,212,190],[214,208,200],[244,240,230],[222,196,166],[200,206,212],[232,206,176],[206,186,166],[236,218,184],[190,198,204]]); roofs=np.array([[168,86,64],[150,74,60],[176,180,184],[196,198,198],[142,150,158],[188,112,82],[122,140,150],[208,206,198],[104,132,120],[160,150,140]])
    V=[];C_=[]
    for P,h,k,n,(cx,cz) in B:
        wc=walls[rg.integers(10)]*(.90+.12*rg.random()); rc=roofs[rg.integers(10)]*(.88+.2*rg.random()); rn=rg.integers(1,255); u=rg.random()*30; N=len(P)
        for i in range(N):
            a_,b_=P[i],P[(i+1)%N]; t=b_-a_; L=math.hypot(*t)
            if L<1e-6: continue
            nx,nz=-t[1]/L,t[0]/L; q=[(a_,0,u),(b_,0,u+L*1000),(b_,h,u+L*1000),(a_,h,u)]; u+=L*1000
            for j in(0,1,2,0,2,3): v,y,uu=q[j]; V.append((v[0],y,v[1],uu,h*1000/boost,nx,nz,k,cx,cz)); C_.append((*wc,rn))
        T=ec.triangulate_float64(P.astype(np.float64),np.array([N],np.uint32))
        for j in T: V.append((P[j][0],h,P[j][1],0,h*1000/boost,0,0,k,cx,cz)); C_.append((*rc,rn))
    RD={}
    for w,n,l in R:
        if n: RD.setdefault(n,[]).append([[round(v[0]/s-hx,4),round(v[1]/s-hz,4)] for v in l])
    V=np.array(V,'<f4'); C_=np.array(C_).clip(0,255).astype(np.uint8); V.tofile('data/cv.bin'); C_.tofile('data/cc.bin')
    json.dump(dict(c=[la0,lo0],kx=KX,ky=KY,hx=hx,hz=hz,n=len(V),b=len(B),roads=RD),open('data/city.json','w'))
    print('city',len(B),'buildings',len(V),'vertices',pw,ph,flush=True); return B
