# act.py street outdir first last step [w] [samples] : Juan walks up, avoids the thing in his way, walks on. Every footstep stays where it lands.
import sys,math,os,time; from juan import *
sc,od=sys.argv[1:3]; f0,f1,st=map(int,sys.argv[3:6]); W=int(sys.argv[6]) if len(sys.argv)>6 else 540; sm=int(sys.argv[7]) if len(sys.argv)>7 else 8
Z=.16; A=Z+.085
def K_(t,*k):       # keys (t,value), eased
    if t<=k[0][0]: return k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<=b: w=ss(a,b,t); return u+(v-u)*w if not isinstance(u,tuple) else tuple(x+(y-x)*w for x,y in zip(u,v))
    return k[-1][1]
class Path:        # pts (time,x,y,yaw): where the hips go; footprints are laid once, from the same path
    def __init__(s,pts,step=.50,ph=0):
        n=600; s.T=np.linspace(-.6,4.2,n); L=[pts[0][0]-1]+[p[0] for p in pts]+[pts[-1][0]+1]
        def ser(i):
            v=np.array([p[i] for p in pts],float); t=np.array([p[0] for p in pts]); a=np.interp(s.T,t,v); 
            sl0=(v[1]-v[0])/(t[1]-t[0]); a=np.where(s.T<t[0],v[0]+sl0*(s.T-t[0]),a); k=np.hanning(75); k/=k.sum(); return np.convolve(np.pad(a,37,'edge'),k,'valid')
        s.x,s.y,s.w=ser(1),ser(2),ser(3); d=np.hypot(np.diff(s.x),np.diff(s.y)); s.d=np.r_[0,np.cumsum(d)]; s.step=step; s.ph=s.d/(2*step)+ph; s.v=np.r_[d,d[-1]]/(s.T[1]-s.T[0]); s.v=np.convolve(np.pad(s.v,20,'edge'),np.ones(41)/41,'valid')
    def at(s,t): return tuple(float(np.interp(t,s.T,a)) for a in(s.x,s.y,s.w))
    def phase(s,t): return float(np.interp(t,s.T,s.ph))
    def spd(s,t): return float(np.interp(t,s.T,s.v))
    def mark(s,p,q,wd): # footprint of the stance whose middle is at phase p
        p=min(max(p,s.ph[0]),s.ph[-1]); i=float(np.interp(p,s.ph,s.T)); x,y,w=s.at(i); return V((x+q*wd*math.cos(w),y+q*wd*math.sin(w),0)),w
    def foot(s,t,q,wd=.082,lift=.075):
        p=s.phase(t)+(0 if q>0 else .5); k=math.floor(p); u=p-k; D=.60; am=min(1,s.spd(t)/.9)       # u<D: on the ground
        c=k+D/2-(0 if q>0 else .5); a,wa=s.mark(c,q,wd)
        if u<D:
            r=u/D; pt=-.26*am*(1-ss(0,.16,r))+.52*am*ss(.62,1,r); z=.075*am*ss(.62,1,r); return (a.x,a.y,A+z,wa+q*.10,pt)
        b,wb=s.mark(c+1,q,wd); r=(u-D)/(1-D); e=ss(0,1,r); m=a.lerp(b,e); return (m.x,m.y,A+(.075*am*(1-ss(0,.7,r)))+lift*am*math.sin(math.pi*r)**1.2,wa+(wb-wa)*e+q*.10,.52*am*(1-ss(0,.55,r))-.26*am*ss(.55,1,r))
    def body(s,t):
        x,y,w=s.at(t); p=s.phase(t); a=min(1,s.spd(t)/1.0); c=math.cos(2*math.pi*(p-.30)); q=math.sin(2*math.pi*(p-.05)); br=.004*math.sin(t*3.2)
        return dict(x=x,y=y,z=Z,yaw=w,drop=.028+a*(.020-.020*math.cos(4*math.pi*(p-.30))*-1)-br,sway=a*.022*c,roll=-a*.045*c,yawh=a*.13*q,twist=-a*.24*q,bend=.03+a*.045,hy=a*.05*q,hp=-.02,fL=s.foot(t,1),fR=s.foot(t,-1),aL=(a*.50*q,.10,.22+a*.22+a*.18*max(0,-q),0),aR=(-a*.24*q,.11,.14,0),kL=0,kR=0,bag=a*.13*math.sin(2*math.pi*(p-.16)),bagr=a*.05*c)
def add(d,**k):
    for a,v in k.items(): d[a]=d.get(a,0)+v
    return d
def scene(sc):
    if sc=='cebu':       # turns sideways, shuffles past the handlebars with the bag held high
        P=Path([(0,-.62,.75,0),(.75,-.66,-.05,.25),(1.15,-.74,-.36,1.12),(2.25,-.74,-1.30,1.12),(2.6,-.70,-1.70,.35),(3.2,-.55,-2.45,0)],.36,.1)
        def f(t):
            d=P.body(t); k=K_(t,(.55,0),(1.05,1),(2.2,1),(2.6,0)); x,y,w=P.at(t); d.update(hR=(x+.24,y-.13,1.17+.012*math.sin(t*9)),hL=(x+.30,y-.37,1.20+.012*math.sin(t*9)),kR=k,kL=k,pL=(.8,.2,-.6),pR=(-.9,.2,-.5),bagyaw=w); return add(d,side=-.07*k,hy=K_(t,(.2,0),(.5,.45),(.8,.2),(1.1,-.95),(2.2,-.95),(2.55,0)),hp=K_(t,(.2,0),(.5,.25),(1.0,.12),(2.4,0)),twist=-.10*k)
        C=lambda t:((-.50,-5.5+.25*t,1.78),(-.12,-.5-.2*t,1.0),46)
    elif sc=='baclaran':   # sees the shirts, ducks, one hand lifts them, stands up again
        P=Path([(0,-.03,1.70,0),(1.0,.0,.72,0),(2.05,-.02,-.12,0),(2.6,.0,-.75,0),(3.2,.02,-1.45,0)],.46,.2)
        def f(t):
            d=P.body(t); k=K_(t,(.75,0),(1.25,1),(1.95,1),(2.5,0)); x,y,w=P.at(t); h=K_(t,(.7,0),(1.15,1),(1.9,1),(2.3,0)); d.update(hL=(x+.23,y-.36,1.50),kL=h,pL=(1,.1,-.6)); return add(d,drop=.15*k,bend=.50*k,pitch=.10*k,back=.03*k,hp=K_(t,(.3,0),(.7,-.22),(1.2,-.36),(1.9,-.36),(2.5,0)),hr=.08*k,side=.06*k)
        C=lambda t:((.12,-5.2+.2*t,1.62),(.0,.3-.25*t,1.10),50)
    elif sc=='espana':     # curves round the post, hand on it, body tilted away
        P=Path([(0,.30,1.15,0),(.8,.22,.30,.12),(1.45,-.24,-.62,.30),(2.0,-.24,-1.25,.05),(2.6,.05,-1.95,-.35),(3.2,.22,-2.65,-.1)],.46,.35)
        def f(t):
            d=P.body(t); k=K_(t,(1.05,0),(1.5,1),(2.0,1),(2.45,0)); h=K_(t,(1.05,0),(1.45,1),(1.95,1),(2.3,0)); d.update(hL=(.232,-1.17,1.30),kL=h,pL=(.8,-.2,-.7)); return add(d,side=-.30*k,roll=-.07*k,sway=-.05*k,hr=.22*k,hy=K_(t,(.3,0),(.8,.30),(1.6,.45),(2.2,0)),hp=K_(t,(.3,0),(.7,-.10),(1.4,0)))
        C=lambda t:((-.25,-6.5+.2*t,1.9),(.0,-.5-.15*t,1.05),46)
    elif sc=='edsa':       # back to the wall, side steps through the gap, hand on the post
        P=Path([(0,.18,1.35,0),(.7,.05,.72,-.1),(1.15,-.30,.22,1.25),(2.35,-.31,-.88,1.25),(2.75,-.18,-1.30,.3),(3.2,.0,-1.90,0)],.34,.0)
        def f(t):
            d=P.body(t); k=K_(t,(.75,0),(1.15,1),(2.3,1),(2.7,0)); x,y,w=P.at(t); h=K_(t,(1.0,0),(1.4,1),(1.95,1),(2.3,0)); d.update(hL=(.225,-.40,1.28),kL=h,pL=(.7,.5,-.6),bagyaw=w); return add(d,bend=-.09*k,side=.04*k,hy=K_(t,(.2,0),(.5,.25),(.85,0),(1.2,-1.0),(2.3,-1.0),(2.7,0)),hp=K_(t,(.2,0),(.5,-.15),(1.1,.05)),drop=.01*k)
        C=lambda t:((-.10,-5.1+.2*t,1.74),(.16,.1-.2*t,1.08),47)
    else:                  # squeezes by the big column, stops, looks back at it, scratches his head
        P=Path([(0,-.86,-.75,0),(1.0,-.88,-1.75,0),(1.65,-.62,-2.65,.10),(2.0,-.46,-3.05,.15),(2.05,-.46,-3.06,.15),(3.2,-.46,-3.06,.15)],.44,.25)
        def f(t):
            d=P.body(t); h=K_(t,(1.85,0),(2.35,1)); x,y,w=P.at(t); d.update(hL=(x+.15+.022*math.sin(t*17)*h,y-.10,1.79),kL=h,pL=(1,-.1,.3)); return add(d,hy=K_(t,(.4,0),(.8,.5),(1.5,.6),(1.95,.2),(2.4,.45)),hp=K_(t,(.4,0),(.8,-.16),(1.6,-.10),(2.4,-.05)),hr=-.13*h,side=.04*h)
        C=lambda t:((-.42,-7.3+.25*t,1.9),(.10,-1.3-.25*t,1.22),46)
    return P,f,C
if __name__=='__main__':
    M=__import__(sc); M.build(); az,el,pw,sk=dict(baclaran=(8,58,5.6,3.4),ortigas=(48,54,4.6,1.25)).get(sc,(52,50,4.6,1.25)); light(az,el,pw,sk)
    D={}       # one mesh for each plain material keeps every frame fast (pictures keep their own mesh)
    for g,L in K.G.items():
        for o in L:
            if not o.data.uv_layers: D.setdefault(o.data.materials[0].name,[]).append(o)
    gone=[]
    for m,L in D.items():
        bm=bmesh.new(); [bm.from_mesh(o.data) for o in L]; me=bpy.data.meshes.new('all'); bm.to_mesh(me); bm.free(); me.materials.append(L[0].data.materials[0]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('all',me)); gone+=L
    bpy.data.batch_remove(gone); K.G.clear(); print('J',len(bpy.data.objects),flush=True)
    j=Juan(1 if sc!='ortigas' else .15); P,f,C=scene(sc); c=cam((0,-5,2),(0,0,1),46); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.use_persistent_data=True; s.cycles.samples=sm; s.cycles.use_denoising=True; s.cycles.denoising_prefilter='FAST'; s.cycles.max_bounces=3; r.resolution_x=W; r.resolution_y=W*16//9; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=.25; s.cycles.seed=0; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; os.makedirs(od,exist_ok=True); t0=time.time()
    # the street is rendered once (bg.png); after that only the box around Juan and his shadow
    from bpy_extras.object_utils import world_to_camera_view as wcv
    H=W*16//9; r.resolution_y=H; l,k,fv=C((f1-1)/60); c.location=l; c.rotation_euler=(V(k)-V(l)).to_track_quat('-Z','Y').to_euler(); c.data.angle=math.radians(fv); r.image_settings.file_format='PNG'; sun=bpy.data.objects['sun']
    if not os.path.exists(od+'/bg.png') and f0==0:
        [setattr(o,'hide_render',True) for o in j.obs]; s.cycles.samples=12; r.filepath=od+'/bg.png'; bpy.ops.render.render(write_still=True); [setattr(o,'hide_render',False) for o in j.obs]; s.cycles.samples=sm; print('BG',round(time.time()-t0,1),flush=True)
    r.use_border=True; r.use_crop_to_border=True
    for n in range(f0,f1,st):
        p=f'{od}/{n:04d}.png'
        if os.path.exists(p): continue
        t=n/30; j.pose(f(t)); bl=(n%67) in(20,21,22); [o.__setattr__('hide_render',not bl) for o in j.lids]; bpy.context.view_layer.update(); d=sun.matrix_world.to_3x3()@V((0,0,-1))
        M4_=np.array(c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=W,y=H)@c.matrix_world.inverted()); pts=[]
        for o in j.obs: q=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',q); pts.append(q.reshape(-1,3)[::3])
        q=np.concatenate(pts); q=np.r_[q,q+np.array(d)[None]*(np.maximum(0,q[:,2]-Z)/-d.z)[:,None]]; q=np.c_[q,np.ones(len(q))]@M4_.T; q=q[:,:2]/q[:,3:]*.5+.5; lo,hi=q.min(0),q.max(0)
        m=34; x0,x1=lo[0]*W-m,hi[0]*W+m; y0,y1=lo[1]*H-m,hi[1]*H+m; x0,y0=max(0,int(x0)),max(0,int(y0)); x1,y1=min(W,int(x1)),min(H,int(y1)); e=.25; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=(x0+e)/W,(x1+e)/W,(y0+e)/H,(y1+e)/H
        r.filepath=p; bpy.ops.render.render(write_still=True); open(f'{od}/{n:04d}.txt','w').write(f'{x0} {H-y1}'); print('F',n,x1-x0,y1-y0,round(time.time()-t0,1),flush=True)
