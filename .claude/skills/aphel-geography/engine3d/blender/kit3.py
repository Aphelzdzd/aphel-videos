# small Blender kit: everything in metres. x = across the sidewalk, y = away from the camera, z = up.
import bpy,bmesh,math,random,os,numpy as np
from mathutils import Matrix,Vector,noise
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); F=os.environ.get('FONTS',HERE+'/fonts')+'/'     # folder with Montserrat.ttf
rnd=random.Random(5); G={}; ST=[Matrix.Identity(4)]; CUR=['x']
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); G.clear(); MC.clear()
class at:
    def __init__(s,loc=(0,0,0),rz=0,k=1,rx=0,ry=0): s.m=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(k,4)
    def __enter__(s): ST.append(ST[-1]@s.m)
    def __exit__(s,*a): ST.pop()
class grp:
    def __init__(s,n): s.n=n
    def __enter__(s): CUR.append(s.n)
    def __exit__(s,*a): CUR.pop()
def put(bm,mat,smooth=None):
    me=bpy.data.meshes.new('m'); 
    if smooth is not None:
        for f in bm.faces: f.smooth=True
        for e in bm.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>smooth: e.smooth=False
    bm.to_mesh(me); bm.free(); me.transform(ST[-1]); 
    if ST[-1].determinant()<0: me.flip_normals()
    me.materials.append(mat); o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o); G.setdefault(CUR[-1],[]).append(o); return o
def M4(loc,rot): 
    m=Matrix.Translation(loc)
    if rot: m=m@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')
    return m
def box(sz,loc,mat,rot=None,bev=.008,seg=1):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((*sz,1)))
    b=min(bev,min(sz)*.45)
    if b>.0005: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
    bm.transform(M4(loc,rot)); return put(bm,mat,.6 if seg>1 else None)
def cyl(r,h,loc,mat,r2=None,seg=20,rot=None,bev=0,cap=True):     # centre at loc, along z
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=cap,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>1],offset=bev,segments=2,profile=.5,affect='EDGES')
    bm.transform(M4(loc,rot)); return put(bm,mat,.7)
def ball(r,loc,mat,sc=(1,1,1),u=18,v=12,rot=None):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r); bm.transform(M4(loc,rot)@Matrix.Diagonal((*sc,1))); return put(bm,mat,9)
def tor(R,r,loc,mat,rot=None,u=28,v=10,sc=(1,1,1)):
    bm=bmesh.new(); V=[[bm.verts.new(((R+r*math.cos(b*2*math.pi/v))*math.cos(a*2*math.pi/u),(R+r*math.cos(b*2*math.pi/v))*math.sin(a*2*math.pi/u),r*math.sin(b*2*math.pi/v))) for b in range(v)] for a in range(u)]
    for a in range(u):
        for b in range(v): bm.faces.new((V[a][b],V[(a+1)%u][b],V[(a+1)%u][(b+1)%v],V[a][(b+1)%v]))
    bm.transform(M4(loc,rot)@Matrix.Diagonal((*sc,1))); return put(bm,mat,9)
def tube(P,r,mat,v=6):
    P=[Vector(p) for p in P]; bm=bmesh.new(); R=[]; up=Vector((0,0,1))
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=d.cross(up if abs(d.z)<.95 else Vector((1,0,0))).normalized(); b=d.cross(a); rr=r[i] if isinstance(r,(list,tuple)) else r
        R.append([bm.verts.new(p+a*math.cos(k*2*math.pi/v)*rr+b*math.sin(k*2*math.pi/v)*rr) for k in range(v)])
    for i in range(len(P)-1):
        for k in range(v): bm.faces.new((R[i][k],R[i+1][k],R[i+1][(k+1)%v],R[i][(k+1)%v]))
    bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return put(bm,mat,.9)
def bez(a,b,c,d,n=10):
    a,b,c,d=map(Vector,(a,b,c,d)); return [a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3 for t in [i/n for i in range(n+1)]]
def smooth(P,n=5):
    P=[Vector(p) for p in P]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def prof(pts,w,mat,loc=(0,0,0),bev=.02,seg=2,taper=None,rot=None):   # shape in the y-z plane, thickness w along x
    bm=bmesh.new(); n=len(pts); L=[bm.verts.new((-w/2,*p)) for p in pts]; R=[bm.verts.new((w/2,*p)) for p in pts]
    bm.faces.new(L); bm.faces.new(R[::-1])
    for i in range(n): bm.faces.new((L[i],R[i],R[(i+1)%n],L[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.35],offset=bev,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    if taper:
        for v in bm.verts: v.co.x*=taper(v.co.y,v.co.z)
    bm.transform(M4(loc,rot)); return put(bm,mat,.8)
def sheet(w,h,mat,loc,rot=None,wave=.018,pitch=.076,along='x',sag=0,nu=None,nv=2):   # corrugated sheet: w along x, h along y
    nu=nu or max(6,int(w/pitch*6)); bm=bmesh.new(); V=[]
    for i in range(nu+1):
        x=(i/nu-.5)*w; V.append([bm.verts.new((x,(j/nv-.5)*h,wave*math.sin(x/pitch*2*math.pi)-sag*(1-(2*j/nv-1)**2))) for j in range(nv+1)])
    for i in range(nu):
        for j in range(nv): bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    e=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); bmesh.ops.translate(bm,vec=(0,0,-.004),verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    bm.transform(M4(loc,rot)); return put(bm,mat,1.2)
def quad(w,h,loc,mat,rot=None,uv=True):      # upright picture facing -y
    bm=bmesh.new(); u=bm.loops.layers.uv.new('pic'); V=[bm.verts.new(p) for p in((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))]; f=bm.faces.new(V)
    for l,c in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=c
    bm.transform(M4(loc,rot)); return put(bm,mat)
# ---- materials: a colour, a second colour in patches, dirt at the foot and rain streaks
MC={}
def rgb(h): 
    c=[(h>>s&255)/255 for s in(16,8,0)]; return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c)+(1,)
class NT:
    def __init__(s,n): s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.n=s.t.nodes; s.b=next(x for x in s.n if x.type=='BSDF_PRINCIPLED'); s.g=s.n.new('ShaderNodeNewGeometry')
    def k(s,t,**a):
        q=s.n.new('ShaderNode'+t)
        for k,v in a.items(): setattr(q,k,v)
        return q
    def l(s,a,b): s.t.links.new(a,b)
    def mix(s,f,a,b,mode='MIX'):
        q=s.k('Mix',data_type='RGBA',blend_type=mode); S={x.identifier:x for x in q.inputs}
        for v,i in((f,'Factor_Float'),(a,'A_Color'),(b,'B_Color')):
            if isinstance(v,(int,float,tuple)): S[i].default_value=v
            else: s.l(v,S[i])
        return next(x for x in q.outputs if x.identifier=='Result_Color')
    def math(s,op,a,b=0):
        q=s.k('Math',operation=op)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: s.l(v,q.inputs[i])
        return q.outputs[0]
    def pos(s,sc=(1,1,1)):
        q=s.k('Mapping'); s.l(s.g.outputs['Position'],q.inputs['Vector']); q.inputs['Scale'].default_value=sc; return q.outputs[0]
    def noi(s,scale,det=4,sc=(1,1,1),lo=.4,hi=.6,rough=.55):
        q=s.k('TexNoise'); q.inputs['Scale'].default_value=scale; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=rough; s.l(s.pos(sc),q.inputs['Vector']); return s.rng(q.outputs[0],lo,hi)
    def rng(s,v,lo,hi,a=0.,b=1.):
        q=s.k('MapRange',clamp=True); s.l(v,q.inputs['Value']); [q.inputs[i].__setattr__('default_value',x) for i,x in((1,lo),(2,hi),(3,a),(4,b))]; return q.outputs[0]
    def z(s,lo,hi): q=s.k('SeparateXYZ'); s.l(s.g.outputs['Position'],q.inputs[0]); return s.rng(q.outputs[2],lo,hi,1.,0.)
def mat(c,c2=None,rough=.7,metal=0,sc=3.,dirt=.35,streak=.3,emit=0,amt=.5,foot=.6,spec=.4):
    k=(c,c2,rough,metal,sc,dirt,streak,emit,amt,foot)
    if k in MC: return MC[k]
    n=NT('m'); a=rgb(c); b=rgb(c2) if c2 is not None else tuple(v*.78 for v in a[:3])+(1,)
    col=n.mix(n.math('MULTIPLY',n.noi(sc,6),amt),a,b)
    if streak: col=n.mix(n.math('MULTIPLY',n.noi(2.2,5,(6,6,.35),.50,.68),streak),col,rgb(0x3b352c))
    if dirt: col=n.mix(n.math('MULTIPLY',n.math('MULTIPLY',n.z(.12,foot+.12),n.noi(5,6,lo=.3,hi=.6)),dirt*1.6),col,rgb(0x4a4236))
    n.l(col,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=rough; n.b.inputs['Metallic'].default_value=metal
    if emit: n.b.inputs['Emission Color'].default_value=a; n.b.inputs['Emission Strength'].default_value=emit
    MC[k]=n.m; return n.m
def pic(im,rough=.55,grime=.35,emit=0,alpha=False):
    p=f'{HERE}/tex/{len(os.listdir(HERE+"/tex")):03d}_{os.getpid()}.png'; im.save(p); n=NT('pic'); t=n.k('TexImage'); t.image=bpy.data.images.load(p); u=n.k('UVMap',uv_map='pic'); n.l(u.outputs[0],t.inputs[0])
    col=n.mix(n.math('MULTIPLY',n.noi(2.4,6,(4,4,.8),.48,.72),grime),t.outputs[0],rgb(0x5a5040)); n.l(col,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=rough
    if alpha: n.l(t.outputs[1],n.b.inputs['Alpha'])
    return n.m
def font(z,f='Montserrat.ttf'):
    q=ImageFont.truetype(F+f,z)
    try: q.set_variation_by_axes([900])
    except Exception: pass
    return q
def sign(L,w,h,bg,fg=['#ffffff'],bd=None,px=1100,fn=None,grad=None):   # L = [(text, share of height)]
    H=round(px*h/w); im=Image.new('RGB',(px,H),bg); d=ImageDraw.Draw(im)
    if grad:
        a=np.asarray(im).astype(float); g=np.linspace(0,1,H)[:,None,None]; c=np.array([int(grad[i:i+2],16) for i in(1,3,5)]); im=Image.fromarray((a*(1-g)+c*g).astype('uint8')); d=ImageDraw.Draw(im)
    if bd: d.rectangle((0,0,px-1,H-1),outline=bd,width=max(6,H//22))
    y=H*(1-sum(s for _,s in L))/2
    for i,(t,s) in enumerate(L):
        z=int(H*s*.86); f=font(z,(fn or ['Montserrat.ttf'])[i%len(fn or [1])]); W=d.textlength(t,font=f)
        if W>px*.92: z=int(z*px*.92/W); f=font(z,(fn or ['Montserrat.ttf'])[i%len(fn or [1])])
        d.text((px/2,y+H*s/2),t,font=f,fill=fg[i%len(fg)],anchor='mm'); y+=H*s
    return im
def asphalt():
    n=NT('asphalt'); c=n.mix(n.noi(90,3,lo=.35,hi=.65),rgb(0x3d3e40),rgb(0x5b5b5a)); c=n.mix(n.math('MULTIPLY',n.noi(.9,6),.55),c,rgb(0x6d6a64)); c=n.mix(n.math('MULTIPLY',n.noi(2.3,5,lo=.60,hi=.72),.7),c,rgb(0x232427))
    v=n.k('TexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=.55; w=n.k('TexNoise'); w.inputs['Scale'].default_value=3.; n.l(n.pos(),w.inputs['Vector']); vm=n.k('VectorMath',operation='MULTIPLY_ADD'); n.l(w.outputs[1],vm.inputs[0]); vm.inputs[1].default_value=(.5,.5,0); n.l(n.g.outputs['Position'],vm.inputs[2]); n.l(vm.outputs[0],v.inputs['Vector'])
    c=n.mix(n.math('MULTIPLY',n.rng(v.outputs[0],.0,.018,1.,0.),n.noi(.5,3,lo=.45,hi=.55)),c,rgb(0x1c1c1e)); n.l(c,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=.85; return n.m
def pave():       # old concrete pavers: joints, broken and dark tiles, gum, stains, cracks
    n=NT('pave'); b=n.k('TexBrick'); b.offset=0; b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.5; b.inputs['Row Height'].default_value=.5; b.inputs['Mortar Size'].default_value=.011; b.inputs['Color1'].default_value=rgb(0xa39c8f); b.inputs['Color2'].default_value=rgb(0x857d70); b.inputs['Mortar'].default_value=rgb(0x3d3830); n.l(n.g.outputs['Position'],b.inputs['Vector'])
    c=n.mix(n.math('MULTIPLY',n.noi(60,3,lo=.35,hi=.65),.35),b.outputs[0],rgb(0x6f685c)); c=n.mix(n.math('MULTIPLY',n.noi(1.1,7),.55),c,rgb(0x6a6358)); c=n.mix(n.math('MULTIPLY',n.noi(2.7,6,lo=.60,hi=.70),.75),c,rgb(0x33302b))
    c=n.mix(n.math('MULTIPLY',n.noi(26,1,lo=.72,hi=.76),.8),c,rgb(0x2a2826))
    v=n.k('TexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=.8; w=n.k('TexNoise'); w.inputs['Scale'].default_value=4.; n.l(n.pos(),w.inputs['Vector']); vm=n.k('VectorMath',operation='MULTIPLY_ADD'); n.l(w.outputs[1],vm.inputs[0]); vm.inputs[1].default_value=(.4,.4,0); n.l(n.g.outputs['Position'],vm.inputs[2]); n.l(vm.outputs[0],v.inputs['Vector'])
    c=n.mix(n.math('MULTIPLY',n.rng(v.outputs[0],.0,.014,1.,0.),n.noi(.7,3,lo=.47,hi=.55)),c,rgb(0x201d19)); n.l(c,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=.9; return n.m
# ---- light, join, bake, save
def light(az=52,el=50,power=5.2,sky=1.25):
    s=bpy.context.scene; L=bpy.data.lights.new('sun','SUN'); L.energy=power; L.angle=.012; L.color=(1,.93,.80); o=bpy.data.objects.new('sun',L); s.collection.objects.link(o); o.rotation_euler=(math.radians(90-el),0,math.radians(az))
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes; bg=next((x for x in n if x.type=='BACKGROUND'),None) or n.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.50,.68,1,1); bg.inputs[1].default_value=sky
    if not bg.outputs[0].links: q=next((x for x in n if x.type=='OUTPUT_WORLD'),None) or n.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],q.inputs[0])
def cam(loc,look,fov=45):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle=math.radians(fov); c.clip_start=.05; s.camera=o; return o
def join(n):
    L=G[n]; bpy.ops.object.select_all(action='DESELECT')
    for o in L:
        if 'pic' not in o.data.uv_layers: o.data.uv_layers.new(name='pic')
        o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=n; G[n]=[o]; return o
def tone(a):   # soft film curve, linear in, sRGB out
    a=np.clip(a,0,None)*.80; a=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14); a=np.clip(a,0,1); return np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055)
