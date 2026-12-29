# why.py : one street that shows the reason and the fix. x: 0 = shop fronts, bigger = the road. Local time t in seconds.
# 0-1.6 Juan asks | 1.6-4.6 the road grows, the posts stay | 4.6-7.6 the count | 7.6-11.3 the fix | 11.3-15.2 the question
import sys,os,time,math; import street2,parts; from street2 import *; import kit3 as K; from juan import *; import act; from act import Path,K_
Z=.16; act.Z=Z; act.A=Z+.085
W0,W1,W2=5.0,2.45,5.0          # sidewalk width: before, now, after giving back one lane
def width(t): return K_(t,(1.6,W1),(1.601,W0),(2.45,W0),(3.35,W1),(12.4,W1),(13.3,W2))
street2.init(3); globals().update({k:v for k,v in vars(street2).items() if k.isupper() and k not in('W',)})
ANIM=[]                          # (objects, function t -> (dx,dy,dz,scale))
def take(fn,build,piv=(0,0,0)):
    old=dict(G); G.clear(); build(); L=[o for v in G.values() for o in v]; G.clear(); G.update(old); O=bpy.data.objects.new('mv',None); bpy.context.scene.collection.objects.link(O)
    D={}
    for o in L: D.setdefault((o.data.materials[0].name,bool(o.data.uv_layers)),[]).append(o)
    for (m,u),Q in D.items():
        if u:
            for o in Q: o.data.transform(Matrix.Translation(-V(piv))); o.parent=O
            continue
        bm=bmesh.new(); [bm.from_mesh(o.data) for o in Q]; me=bpy.data.meshes.new('mv'); bm.to_mesh(me); bm.free(); me.materials.append(Q[0].data.materials[0]); me.transform(Matrix.Translation(-V(piv))); o=bpy.data.objects.new('mv',me); bpy.context.scene.collection.objects.link(o); o.parent=O; bpy.data.batch_remove(Q)
    ANIM.append((O,V(piv),fn)); return O
SG=[([('SARI-SARI',.6)],'#d8262c',['#ffffff'],'#a01018'),([('PANADERYA',.55)],'#1e58b0',['#ffe23a'],'#123a80'),([('KARINDERYA',.55)],'#1f8a46',['#ffffff'],'#125a2c'),([('BARBERO',.6)],'#f4f2ea',['#c0202a'],'#d8d4c8'),([('LABADA',.6)],'#7a4a9a',['#ffffff'],'#58307a')]
WL=[(0xe8c98f,0x9a5a3a),(0xa8d0d4,0x4a7a8a),(0xf0dcc0,0x8a6a4a),(0xcfe0b0,0x5a7848),(0xe8b8b0,0x804848)]
with grp('s'):
    y=-10
    for i in range(3): shop(y,4.6,3.2*(2+i%2)+.4,*WL[i],SG[i],(0,2,0)[i],i*3,2+i%2); y+=4.65        # -10 .. 3.95
    y=13.2
    for i in range(6): shop(y,4.8,3.2*(3-i%2)+.4,*WL[(i+3)%5],SG[(i+3)%5],(1,0,2)[i%3],i*3+7,3-i%2); y+=4.85
    # the free lot between the shops: a parking bay and a small market
    FL=mat(0xb9b3a4,0x9d9686,.9,0,2,.2,.2); box((9,9.2,.2),(-4.5,8.55,.06),FL,None,0); box((.2,9.2,3.2),(-8.9,8.55,1.6),mat(0xe8dcc0,0xc8b898,.85,0,2,.5,.5),None,0)
    for i in range(7): box((3.0,.08,.012),(-1.9,4.35+i*.72,.168),mat(0xf4f4ee,None,.7,0,5,0,0),None,0)
    with at((-.35,4.15,0)): cyl(.04,2.6,(0,0,1.3),STEEL,seg=12); box((.05,1.0,.9),(0,0,2.5),mat(0x1a4ea8,None,.4,0,2,0,0),None,.02); 
    with at((-.31,4.15,2.5),math.pi/2): quad(.94,.84,(0,-.02,0),pic(sign([('P',.6),('MOTOR',.24)],.94,.84,'#1a4ea8',['#ffffff'],None,420),.4,.0))
    for e in(9.3,12.9): [cyl(.06,3.0,(x,e,1.6),STEEL,seg=10) for x in(-.6,-5.6)]
    sheet(4.2,6.2,mat(0x2f9a5a,0x1f7a44,.55,.1,2,0,.2),(-3.1,11.1,3.15),(0,.10,math.pi/2),.03,.3)
    with at((-.02,11.1,3.25),math.pi/2): box((3.9,.08,.75),(0,0,0),mat(0x1f7a44,None,.5,0,2,0,0),None,.02); quad(3.8,.66,(0,-.05,0),pic(sign([('PALENGKE',.66)],3.8,.66,'#1f7a44',['#ffffff'],None,900),.4,.0))
    A=asphalt(); box((13,160,.1),(8.4,40,-.09),A,None,0); C2=mat(0x8b877d,0x6c675d,.92,0,3,.3,.3); box((9,160,.24),(19.2,40,.04),mat(0x7a9a5a,0x5f7f46,.95,0,1,0,0),None,0); box((.25,160,.28),(14.8,40,.06),C2,None,.02)
    for i in range(12): tree(17,-12+i*6.5,2.6,.9)
    box((60,160,.05),(-36,40,-.2),mat(0x9aa88a,0x7f9070,.95,0,.3,0,0),None,0)
    LW=mat(0xe8e6dc,0xb0aea6,.8,0,8,0,0,0,.6); [box((.14,2.0,.012),(x,-20+j*4.4,-.034),LW,None,0) for x in(8.0,11.4) for j in range(30)]
P_=pave()
def slab(): 
    for j in range(-22,60): box((1,1.99,.20),(.5,j*2+1,.06),P_,None,0)
walk=take(None,slab); K1=mat(0xd9a520,0xb08018,.7,0,5,.3,.3,0,.6)
kerb=take(None,lambda:[box((.22,1.97,.26),(.11,j*2+1,.05),K1 if j%2 else CON,None,.02) for j in range(-22,60)])
lane=take(None,lambda:box((2.35,150,.02),(6.2,30,-.028),plain(0xffd21f,.8,0,.35),None,0))
MARK=take(None,lambda:[box((.14,2.0,.012),(4.75,-20+j*4.4,-.034),LW,None,0) for j in range(30)])
# plants that stood on the wide sidewalk and come back at the end
for i in range(10):
    yy=-2.2+i*5
    take(lambda t,i=i:(0,0,0,(1-ss(2.35+i*.03,2.6+i*.03,t)) if t<4 and t>1.6 else ss(13.1+i*.05,13.5+i*.05,t)),lambda yy=yy:(box((1.0,1.0,.28),(4.0,yy,.28),C2,None,.03),tree(4.0,yy,2.5,.62,7)),(4.0,yy,.16))
# posts
PY=[-6.4,-1.6,3.2,8.0,12.8,17.6,22.4,27.2,32,36.8]
for i,yy in enumerate(PY):
    def fp(t,i=i):
        s=8.25+i*.07; k=ss(s,s+.8,t); q=1-.0; return(.92*k,0,.75*math.sin(math.pi*min(1,max(0,(t-s)/.8))),1)
    take(fp,lambda yy=yy,i=i:pole(1.32,yy,7.2,0,i+3,1),(1.32,yy,.155))
# parked motorcycles and stalls: in the way first, then in their own place
CO=(0xb81e22,0x1f56a8,0x1b1c20,0xe8e8e4,0x2c8a5a,0xd87a1a)
def hop(a,b,s,d=.75,h=1.1,r0=0,r1=0):
    def f(t):
        u=ss(s,s+d,t); v=min(1,max(0,(t-s)/d)); on=1 if t<1.6 else ss(3.45,3.75,t); return(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,h*math.sin(math.pi*v),on,r0+(r1-r0)*u)
    return f
for i in range(6): take(hop((1.75,-3.9+i*.85+(5.2 if i>2 else 0),.16),(-1.9,4.72+i*.72,.16),8.75+i*.09,.8,1.5,2.05,math.pi/2),lambda i=i:moto(0,0,0,CO[i],0x17181b,.1))
for i in range(3): take(hop((.62,(1.75,14.6,17.4)[i],.16),(-1.3-(i==2)*2.0,(10.0,12.1,10.8)[i],.16),9.05+i*.12,.85,1.6,math.pi/2,math.pi/2),lambda i=i:stall(0,0,0,i+1,1.3,.85,0,(0xc0302a,0x1f6fb8,0xe0b030)[i]))
# cars drive on
def carf(y0,v,x,x2=None): return lambda t:(x if x2 is None else K_(t,(12.2,x),(13.2,x2)),(y0+v*t+30)%95-30,-.04,1)
for y0,v,x,x2,rz,c in((-14,5.5,6.2,9.6,math.pi,0xd8dadc),(12,5.5,6.2,9.6,math.pi,0x2a6ab0),(34,5.5,6.2,9.6,math.pi,0xe8b020),(2,5.2,9.7,None,math.pi,0x8a1a1e),(24,5.2,9.7,None,math.pi,0xe8e8e4),(-8,-6,12.9,None,0,0x2b3440),(20,-6,12.9,None,0,0xc9ccd0)): take(carf(y0,v,x,x2),lambda rz=rz,c=c:car(0,0,rz,c))
take(lambda t:(3.55,(-2+5.2*t+30)%95-30,-.04,ss(3.5,3.8,t)*(1-ss(11.9,12.2,t))),lambda:car(0,0,math.pi,0x35a060)); take(lambda t:(3.55,(22+5.2*t+30)%95-30,-.04,ss(3.5,3.8,t)*(1-ss(11.9,12.2,t))),lambda:car(0,0,math.pi,0xd8d0c0))
# rings for the count
RG=plain(0xff2a2a,.5,0,2.2)
for i,yy in enumerate(PY): take(lambda t,i=i:(0,0,0,back_(t,4.75+i*.17)*(1-ss(7.5,7.7,t))),lambda yy=yy:(tor(.62,.055,(1.32,yy,.24),RG),tor(.40,.04,(1.32,yy,1.6),RG),tor(.40,.04,(1.32,yy,3.4),RG)),(1.32,yy,.2))
def back_(t,s): u=min(1,max(0,(t-s)/.28)); return 0 if u<=0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
light(128,50,4.6,1.35)
# one mesh for each plain material
D={}
for L in G.values():
    for o in L:
        if not o.data.uv_layers: D.setdefault(o.data.materials[0].name,[]).append(o)
gone=[]
for m,L in D.items(): bm=bmesh.new(); [bm.from_mesh(o.data) for o in L]; me=bpy.data.meshes.new('all'); bm.to_mesh(me); bm.free(); me.materials.append(L[0].data.materials[0]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('all',me)); gone+=L
bpy.data.batch_remove(gone); G.clear()
J1=Juan(.35); J2=Juan(1)
# Juan: asks beside a post (looking at the camera), later walks on the clear sidewalk, then stands on the wide one
PW=Path([(8.6,.95,6.5,0),(11.3,.95,3.1,0)],.50,.1); PW.T=np.linspace(8.0,12.6,600)
def P2(a,b,yaw,t0,t1): 
    p=Path([(0,*a,yaw),(t1-t0,*b,yaw)],.48,.1); return lambda t:p.body(t-t0)
def stand(x,y,yaw,t,**k):
    c,n=math.cos(yaw),math.sin(yaw); f=lambda a,b,w:(x+a*c+b*n,y+a*n-b*c,Z+.085,yaw+w,0); d=dict(x=x,y=y,z=Z,yaw=yaw,fL=f(.10,.02,.12),fR=f(-.10,.0,-.12),drop=.014+.004*math.sin(t*3),aL=(0,.12,.2,0),aR=(0,.12,.16,0),kL=0,kR=0,bagyaw=yaw); d['w_']=lambda a,b,z:(x+a*c+b*n,y+a*n-b*c,z); d.update(k); return d
W_A=P2((1.0,4.4),(1.0,.6),0,9.2,12.4)
YA=.62       # turned to the camera, which stands on the road side
def juan(t):
    if t<1.6:
        d=stand(.98,-7.75,YA,t); w=d['w_']; k=ss(.25,.55,t); b=.02*math.sin(t*9); d.update(hL=w(.40,.24,1.16+b),kL=k,pL=(.9,.4,-.4),hr=-.12*k,hy=K_(t,(0,.55),(.35,0)),side=.05*k,hp=-.03,aR=(-.08,.26*k+.1,.35,0)); return J1,d
    if 9.2<t<12.2: 
        d=W_A(t); k=ss(9.9,10.3,t)*(1-ss(11.5,11.9,t)); x,y=d['x'],d['y']; d.update(hL=(x+.34,y-.10,1.62+.05*math.sin(t*14)),kL=k,pL=(1,.3,-.4),hy=.35*ss(9.8,10.2,t),hr=.06*k); return J2,d
    if t>=12.2:
        d=stand(2.75,-5.3,.60,t); w=d['w_']; k=ss(12.7,13.1,t); s=math.sin(t*3.4); d.update(hL=w(.44,.26,1.20+.10*s),kL=k,pL=(.9,.4,-.4),hr=-.08*s,side=.04*s,aR=(-.05,.22,.3,0)); return J2,d
    return None,None
CAMK=[(0,(3.0,-12.3,1.75),(1.25,-7.6,1.16),40),(1.55,(2.85,-11.9,1.7),(1.22,-7.6,1.18),40),(1.6,(11.5,-15.5,9.6),(2.7,-1.2,.2),40),(3.4,(11.0,-14.6,9.0),(2.4,-1.0,.3),40),(4.5,(9.0,-13.2,7.0),(1.9,-.8,.9),40),(5.0,(7.6,-12.6,6.6),(1.7,1.5,1.0),42),(7.5,(6.6,-9.0,6.2),(1.5,7.0,.8),42),(7.95,(10.8,-8.4,8.6),(.6,3.0,.4),44),(10.4,(7.6,-6.6,5.2),(.8,2.6,.8),44),(11.2,(7.4,-6.6,5.0),(.8,1.6,.8),44),(12.1,(10.6,-14.0,7.2),(3.4,-2.6,.4),42),(13.4,(8.3,-12.2,3.9),(3.5,-4.0,1.15),42),(15.3,(7.1,-10.9,3.0),(3.3,-4.4,1.2),42)]
def camera(t):
    k=CAMK
    for (a,*u),(b,*v) in zip(k,k[1:]):
        if t<=b: w=ss(a,b,t) if b-a>.06 else 1.0; return[tuple(x+(y-x)*w for x,y in zip(p,q)) if isinstance(p,tuple) else p+(q-p)*w for p,q in zip(u,v)]
    return k[-1][1:]
if __name__=='__main__':
    od=sys.argv[1]; fs=[int(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else range(int(sys.argv[2]),456,int(sys.argv[3])); W=int(sys.argv[4]); sm=int(sys.argv[5]); os.makedirs(od,exist_ok=True)
    c=cam((0,-5,2),(0,0,1),40); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.use_persistent_data=True; s.cycles.samples=sm; s.cycles.use_denoising=True; s.cycles.denoising_prefilter='FAST'; s.cycles.max_bounces=2; s.cycles.seed=0; r.resolution_x=W; r.resolution_y=W*16//9; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=.25; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; t0=time.time(); print('OBJ',len(bpy.data.objects),flush=True)
    for n in fs:
        p=f'{od}/{n:04d}.jpg'
        if os.path.exists(p): continue
        t=n/30; X=width(t); walk.scale=(X,1,1); kerb.location=(X,0,0); a_=ss(11.4,11.7,t)*(1-ss(12.9,13.3,t)); lane.location=(-2.63,0,-.2*(1-a_)-(0 if a_>.02 else 1)); MARK.location=(0,0,0 if X<4 else -1)
        for O,pv,fn in ANIM:
            if fn is None: continue
            v=fn(t); o_=v[3]; O.location=pv+V(v[:3]); O.scale=(max(.0001,o_),)*3; O.rotation_euler=(0,0,v[4] if len(v)>4 else 0)
            for q in O.children: q.hide_render=o_<.01
        who,d=juan(t); bl=(n%67) in(20,21,22)
        for J_ in(J1,J2):
            for o in J_.obs: o.hide_render=J_ is not who
            for o in J_.lids: o.hide_render=not(J_ is who and bl)
        if who: who.pose(d)
        l,k,fv=camera(t); c.location=l; c.rotation_euler=(V(k)-V(l)).to_track_quat('-Z','Y').to_euler(); c.data.angle=math.radians(fv); r.filepath=p; bpy.ops.render.render(write_still=True); print('F',n,round(time.time()-t0,1),flush=True)
