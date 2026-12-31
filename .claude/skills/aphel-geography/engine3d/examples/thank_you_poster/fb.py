import bpy,math,random,json,sys,numpy as np
from mathutils import Vector as V
W,HH=int(sys.argv[-3]),int(sys.argv[-2]);SMP=int(sys.argv[-1])
random.seed(8)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def srgb(h):
    c=[((h>>s)&255)/255 for s in(16,8,0)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
MT={}
def mat(h,r=.55,name=None):
    if h in MT:return MT[h]
    m=bpy.data.materials.new(str(h));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(h);b.inputs['Roughness'].default_value=r;MT[h]=m;return m
# ---- map slab: real heights, sea floor flattened to a gentle relief
h=np.load('h.npy');X0,X1,Y0,Y1=json.load(open('ext.json'));n,w=h.shape;MW=10.;MH=MW*n/w
z=np.where(h>0,.035+np.power(np.clip(h,0,None)/2500,.75)*.42,np.clip(h,-6000,0)/6000*.22)
my=lambda la:.5-math.log(math.tan(math.pi/4+math.radians(la)/2))/(2*math.pi)
def pos(la,lo):
    u=((lo+180)/360-X0)/(X1-X0);v=(my(la)-Y0)/(Y1-Y0);i,j=min(n-1,max(0,int(v*n))),min(w-1,max(0,int(u*w)));return V((u*MW-MW/2,MH/2-v*MH,float(z[i,j])+.0)),float(h[i,j])
xs=np.linspace(-MW/2,MW/2,w);ys=np.linspace(MH/2,-MH/2,n)
gx,gy=np.meshgrid(xs,ys);co=np.stack([gx,gy,z],-1).reshape(-1,3)
idx=np.arange(n*w).reshape(n,w);f=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('map');me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4))
uv=me.uv_layers.new();U=np.stack([(co[:,0]+MW/2)/MW,(co[:,1]+MH/2)/MH],-1)[f.ravel()];uv.data.foreach_set('uv',U.ravel());me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
o=bpy.data.objects.new('map',me);sc.collection.objects.link(o)
m=bpy.data.materials.new('mapm');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('//map.png' if 0 else __import__('os').path.abspath('map.png'));t.interpolation='Cubic'
hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.08;hs.inputs['Value'].default_value=1.45;nt.links.new(t.outputs[0],hs.inputs['Color']);nt.links.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;me.materials.append(m)
# slab sides follow the edge heights
B=-.75;vs=[];fs=[];rim=[(idx[0,k])for k in range(w)]+[idx[k,w-1]for k in range(1,n)]+[idx[n-1,k]for k in range(w-2,-1,-1)]+[idx[k,0]for k in range(n-2,0,-1)]
for k in rim:x,y,zz=co[k];vs+=[(x,y,zz),(x,y,B)]
N=len(rim)
for k in range(N):a=2*k;c=2*((k+1)%N);fs.append((a,c,c+1,a+1))
sm=bpy.data.meshes.new('side');sm.from_pydata(vs,[],fs);so=bpy.data.objects.new('side',sm);sc.collection.objects.link(so);sm.materials.append(mat(0x0d2f6e))
# ---- people
SPH={}
def sph(seg,mt,cut=None):
    k=(seg,mt.name,cut)
    if k in SPH:return SPH[k]
    R=seg//2;v=[(0,0,1)];
    for i in range(1,R):
        a=math.pi*i/R;v+=[(math.sin(a)*math.cos(2*math.pi*j/seg),math.sin(a)*math.sin(2*math.pi*j/seg),math.cos(a)) for j in range(seg)]
    v.append((0,0,-1));f=[(0,1+j,1+(j+1)%seg)for j in range(seg)]
    for i in range(R-2):
        for j in range(seg):a,b2=1+i*seg+j,1+i*seg+(j+1)%seg;f.append((a,a+seg,b2+seg,b2))
    l=1+(R-2)*seg;f+=[(l+j,len(v)-1,l+(j+1)%seg)for j in range(seg)]
    if cut is not None:bad={i for i,(x,y,zz)in enumerate(v) if (y<.02 and zz<.48) or zz<cut};f=[q for q in f if not any(i in bad for i in q)]
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(mt);SPH[k]=me;return me
def ball(c,r,mt,s=(1,1,1),seg=32,par=None,cut=None):
    q=bpy.data.objects.new('b',sph(seg,mt,cut));sc.collection.objects.link(q);q.location=c;q.scale=[r*k for k in s];q.parent=par;return q
def tube(pts,r,mt,par=None,cyc=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    c.materials.append(mt);q=bpy.data.objects.new('t',c);sc.collection.objects.link(q);q.parent=par
    for e in(pts[0],pts[-1]):ball(e,r,mt,seg=16,par=par)
    return q
def man(loc,k,turn=0,limb=0xf08a24,shirt=0xe03a30,short=0x2459c9,arms='up',hair=None,sal=False,lean=0,long=False,tilt=-.3,horn=None,face=''):
    e=bpy.data.objects.new('p',None);sc.collection.objects.link(e);e.location=loc;e.scale=(k,)*3;e.rotation_euler=(lean,0,turn)
    L,S,P,Wh,Bk=mat(limb),mat(shirt),mat(short),mat(0xfbf6ec),mat(0x16181d,.3);F=-1 # front = -y
    for s in(-1,1):tube([(s*.115,0,.42),(s*.13,0,.24),(s*.135,-.01,.055)],.062,L,e);ball((s*.14,-.045,.045),.072,Bk,(1,1.45,.62),24,e)
    for s in(-1,1):tube([(s*.09,0,.47),(s*.125,0,.31)],.098,P,e)
    ball((0,0,.47),.155,P,(1.05,.85,.7),24,e)
    tube([(0,0,.52),(0,0,.66),(0,0,.80)],.165,S,e)
    A={'up':((.36,0,.98),(.44,-.02,1.25)),'wave':((.38,-.02,.86),(.47,-.05,1.18)),'heart':((.30,-.13,.66),(.05,-.215,.77)),'down':((.27,-.02,.63),(.25,-.06,.44))}
    for s,a in() if face else ((-1,arms.split('-')[0]),(1,arms.split('-')[-1])):
        q,r=A[a];tube([(s*.13,0,.83),(s*q[0],q[1],q[2]),(s*r[0],r[1],r[2])],.056,L,e);ball((s*r[0],r[1],r[2]),.075,L,seg=20,par=e)
        ball((s*.15,0,.825),.082,S,seg=20,par=e)
    if horn:
        r=A[arms.split('-')[-1]][1]
        for q in horns(horn):
            o2=bpy.data.objects.new('hn',q);sc.collection.objects.link(o2);o2.parent=e;o2.location=(r[0],r[1]-.03,r[2]-.10);o2.rotation_euler=(.12,.30,0)
    H=1.17;ball((0,0,H),.265,Wh,(1,.95,1),48,e)
    for s in(-1,1):ball((s*.088,F*.238,H+.035),.034,Bk,(1,.5,1.35),16,e)
    if face:sm=None
    else:
        sm=[(x,F*math.sqrt(max(0,.252**2-x*x*1.0-(zz)**2*.9))-.004,H+zz) for x,zz in[(-.095,-.075),(-.05,-.118),(0,-.132),(.05,-.118),(.095,-.075)]];tube(sm,.0125,Bk,e)
    if hair:
        ball((0,.028,H+.035),.281,mat(hair),(1,.96,1),48,e,-.75 if long else -.2).modifiers.new('s','SOLIDIFY').thickness=.07
    if sal:
        if 'cone' not in SPH:
            n2=96;v=[(0,0,.285)]+[(.5*math.cos(6.283185*j/n2),.5*math.sin(6.283185*j/n2),0)for j in range(n2)]+[(0,0,.255)]+[(.5*math.cos(6.283185*j/n2),.5*math.sin(6.283185*j/n2),-.02)for j in range(n2)]
            f=[(0,1+j,1+(j+1)%n2)for j in range(n2)]+[(n2+1,n2+2+(j+1)%n2,n2+2+j)for j in range(n2)]+[(1+j,n2+2+j,n2+2+(j+1)%n2,1+(j+1)%n2)for j in range(n2)]
            me=bpy.data.meshes.new('cone');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[i<2*n2 for i in range(len(f))]);me.materials.append(mat(0xe3b04f,.8));SPH['cone']=me
            for r in(.5,.38,.25,.12):
                c=bpy.data.curves.new('ring','CURVE');c.dimensions='3D';c.bevel_depth=.0085;c.resolution_u=16;sp=c.splines.new('NURBS');sp.points.add(31);sp.use_cyclic_u=True
                for j,p in enumerate(sp.points):p.co=(r*math.cos(6.283185*j/32),r*math.sin(6.283185*j/32),.285*(1-r/.5)+.002,1)
                c.materials.append(mat(0xa9742a,.8));SPH['r%s'%r]=c
        for k2 in('cone','r0.5','r0.38','r0.25','r0.12'):
            q=bpy.data.objects.new('h',SPH[k2]);sc.collection.objects.link(q);q.location=(0,.01,H+.125);q.location=(0,.01-tilt*.16,H+.125-tilt*.05);q.rotation_euler=(tilt,0,0);q.parent=e
    return e
def horns(cols):
    k='horn%s'%(cols,)
    if k in SPH:return SPH[k]
    out=[];n2=40;L=.54;seg=7
    for i in range(seg):
        z0,z1=L*i/seg,L*(i+1)/seg;R=lambda z:.028+.022*z/L+.115*(z/L)**2.6
        v=[(R(zz)*math.cos(6.283185*j/n2),R(zz)*math.sin(6.283185*j/n2),zz)for zz in np.linspace(z0,z1,6)for j in range(n2)];f=[(a*n2+j,a*n2+(j+1)%n2,(a+1)*n2+(j+1)%n2,(a+1)*n2+j)for a in range(5)for j in range(n2)]
        me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(mat(cols[i%2],.3));out.append(me)
    SPH[k]=out;return out
EL=math.radians(24);CAM=V((0,-.4-40*math.cos(EL),40*math.sin(EL)))
JLA,JLO=16.6,121.1;jp,_=pos(JLA,JLO);jp.z=.12
def horn_at(p,d,e,L,r1):
    d=V(d).normalized();rot=V((0,0,1)).rotation_difference(d);n2=64;seg=9
    R=lambda z:.036+.03*z/L+r1*(z/L)**2.5
    for i in range(seg):
        z0,z1=L*i/seg,L*(i+1)/seg
        for sc2,m in((1,mat([0xe8293b,0xffd23a][i%2],.28)),(.93,mat(0x8f1220,.5))):
            v=[(R(zz)*sc2*math.cos(6.283185*j/n2),R(zz)*sc2*math.sin(6.283185*j/n2),zz)for zz in np.linspace(z0,z1,8)for j in range(n2)];f=[(a*n2+j,a*n2+(j+1)%n2,(a+1)*n2+(j+1)%n2,(a+1)*n2+j)for a in range(7)for j in range(n2)]
            me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);q=bpy.data.objects.new('h',me);sc.collection.objects.link(q);q.parent=e;q.location=p;q.rotation_mode='QUATERNION';q.rotation_quaternion=rot
    c=bpy.data.curves.new('rim','CURVE');c.dimensions='3D';c.bevel_depth=.018;c.resolution_u=16;sp=c.splines.new('NURBS');sp.points.add(31);sp.use_cyclic_u=True
    for j,q in enumerate(sp.points):q.co=(R(L)*.98*math.cos(6.283185*j/32),R(L)*.98*math.sin(6.283185*j/32),L,1)
    c.materials.append(mat(0xffd23a,.28));q=bpy.data.objects.new('rim',c);sc.collection.objects.link(q);q.parent=e;q.location=p;q.rotation_mode='QUATERNION';q.rotation_quaternion=rot
# Juan blows a big torotot: turned to the right, cheeks full
H=1.17;MO=V((0,-.255,H-.09));DI=V((0,-.88,.42)).normalized()
A2={-1:MO+DI*.52+V((-.075,.0,-.05)),1:MO+DI*.34+V((.07,.0,-.06))}
def juan_blow(loc,k,turn):
    e=man(loc,k,turn=turn,arms='none-none',sal=True,lean=0,tilt=-.36,face='blow')
    horn_at(MO,DI,e,1.50,.27)
    L=mat(0xf08a24);S=mat(0xe03a30)
    for s2 in(-1,1):
        h=A2[s2];tube([(s2*.13,0,.83),(s2*.34,-.20,.80),tuple(h)],.056,L,e);ball(h,.082,L,seg=20,par=e);ball((s2*.15,0,.825),.082,S,seg=20,par=e)
        ball((s2*.115,-.175,H-.085),.088,mat(0xffa3a0,.6),(1,.8,.85),24,e)
    return e
juan_blow(jp,3.75,math.radians(44))
# followers: only on land, spaced out, none in Borneo or behind Juan's feet
P=[];rows=[(20.42,121.96),(5.07,119.98),(9.85,118.75),(8.75,117.75),(11.2,119.45),(13.1,121.1),(10.35,123.9),(12.0,125.0),(13.35,123.45),(7.15,125.45),(8.5,124.6),(6.95,122.1),(10.75,122.55),(9.6,125.6),(6.05,121.05),(14.2,122.75),(9.85,124.15),(12.35,123.6),(12.1,120.1),(10.55,122.95),(11.45,122.6),(17.4,122.05),(6.4,124.8),(8.05,123.5),(7.7,124.6),(8.4,126.0),(10.15,125.05),(7.0,126.2),(11.25,124.75),(12.85,124.05),(15.2,120.2),(14.75,121.0),(18.0,120.75),(14.0,120.9),(15.6,121.2)]
for la,lo in rows:
    p,hh=pos(la,lo)
    if hh<=0:
        for q in range(1,60):
            c=[(la+dy*.02,lo+dx*.02)for dx in range(-q,q+1)for dy in(-q,q)]+[(la+dy*.02,lo+dx*.02)for dy in range(-q,q+1)for dx in(-q,q)];c=[k for k in c if pos(*k)[1]>0]
            if c:p,hh=pos(*c[0]);print('moved',la,lo,c[0]);break
    if (p.xy-jp.xy).length>1.15:P.append(p)
    else:print('near juan',la,lo)
for _ in range(9000):
    la,lo=random.uniform(5.6,18.4),random.uniform(118.2,126.5)
    if la<7.6 and lo<119.6:continue
    p,hh=pos(la,lo)
    if hh<12 or (p.xy-jp.xy).length<1.4 or min((p.xy-q.xy).length for q in P)<.47:continue
    P.append(p)
    if len(P)>=78:break
print('people',len(P))
SH=[0xe03a30,0xf7c21c,0x2e9e5b,0xffffff,0x7b4fc9,0xff7f3f,0x18a5b8,0xf06a9b,0x2459c9];SK=[0xb5713f,0xc98a56,0x8f5530,0xdba06c];HR=[0x17120f,0x2c1a12,0x3b2417]
for i,p in enumerate(P):
    p=p.copy();p.z-=.02;d=random.random();man(p,random.uniform(.50,.60),turn=random.uniform(-.35,.35)-p.x*.03,limb=random.choice(SK),shirt=SH[i%9],short=random.choice([0x23314f,0x3a3f4a,0x6b4a2f,0x2459c9]),arms=random.choice(['up','up','wave-down','down-wave','heart-wave']),hair=None if d<.12 else random.choice(HR),sal=d<.12,long=random.random()<.45,lean=-.22,horn=random.choice([None,None,(0xe8293b,0xffd23a),(0x18a5b8,0xffffff),(0xf06a9b,0xffd23a)]))
# ---- ground catcher, light, camera
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,B));g=bpy.context.object;g.is_shadow_catcher=True
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.32,.42,1,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.42
s=bpy.data.lights.new('s','SUN');s.energy=2.1;s.angle=.12;s.color=(1,.90,.76);so=bpy.data.objects.new('s',s);sc.collection.objects.link(so);so.rotation_euler=(math.radians(46),math.radians(-24),0)
for loc,col,en in(((-9,11,6),(1,.62,.18),2600),((9,9,6),(1,.22,.55),2300)):
    l=bpy.data.lights.new('a','AREA');l.size=5;l.energy=en;l.color=col;lo2=bpy.data.objects.new('a',l);sc.collection.objects.link(lo2);lo2.location=loc;lo2.rotation_euler=(V((0,1,0))-V(loc)).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);sc.collection.objects.link(cam);sc.camera=cam;cam.location=CAM;tg=V((0,-.4,0));cam.rotation_euler=(tg-CAM).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=100;c.shift_y=.205
import time;print('built',time.process_time());sc.render.engine='CYCLES';sc.cycles.samples=SMP;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=HH;sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=__import__('os').path.abspath('r.png');bpy.ops.render.render(write_still=True)
