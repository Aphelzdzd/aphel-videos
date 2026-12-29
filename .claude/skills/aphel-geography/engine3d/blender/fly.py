# fly.py city outdir frames W samples : the real city (every building footprint from Overture/OpenStreetMap) in Blender light, camera drops to one street
import sys,json,os,time,math,numpy as np; import kit3 as K; from kit3 import *; from juan import plain,V
k,od,fr,W,sm=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); DD=os.environ.get('CITY_DATA',HERE+'/data')+'/'; M=json.load(open(DD+k+'_city.json')); la0,lo0=M['c']; U=10.
SPOT=dict(ceb=(10.31385,123.89195,-22,['Osmeña Boulevard']),bac=(14.5328,120.9945,250,['Redemptorist Road']),ust=(14.60775,120.99075,47,['España Boulevard']),mak=(14.5432,121.0193,42,['EDSA']),ort=(14.58745,121.05705,15,['EDSA']))[k]
K.reset(); tx,ty=(SPOT[1]-lo0)*M['kx']*U,(SPOT[0]-la0)*M['ky']*U; hx,hz=M['hx']*U,M['hz']*U
Q=[(x*U,-z*U,i,j) for nm,L in M['roads'].items() if nm in SPOT[3] for i,l in enumerate(L) for j,(x,z) in enumerate(l)]; RL=[[(x*U,-z*U) for x,z in l] for nm,L in M['roads'].items() if nm in SPOT[3] for l in L]
best=min(((math.hypot(a[0]+(b[0]-a[0])*u-tx,a[1]+(b[1]-a[1])*u-ty),a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,b[0]-a[0],b[1]-a[1]) for l in RL for a,b in zip(l,l[1:]) for u in(0,.25,.5,.75,1) if math.hypot(b[0]-a[0],b[1]-a[1])>.05)); _,tx,ty,dx,dy=best; h_=math.degrees(math.atan2(dx,dy)); h0=SPOT[2]; h_+=180 if math.cos(math.radians(h_-h0))<0 else 0; print('AT',tx,ty,h_)
v=np.fromfile(DD+k+'_cv.bin','<f4').reshape(-1,10); c=np.fromfile(DD+k+'_cc.bin',np.uint8).reshape(-1,4); n=len(v); P=np.stack([v[:,0]*U,-v[:,2]*U,v[:,1]*U],1)
me=bpy.data.meshes.new('b'); me.vertices.add(n); me.vertices.foreach_set('co',P.astype('f').ravel()); me.loops.add(n); me.loops.foreach_set('vertex_index',np.arange(n,dtype='i')); me.polygons.add(n//3); me.polygons.foreach_set('loop_start',np.arange(0,n,3,dtype='i')); me.polygons.foreach_set('loop_total',np.full(n//3,3,'i'))
uv=me.uv_layers.new(name='pic'); uv.data.foreach_set('uv',np.stack([v[:,3],P[:,2]/U*1000],1).astype('f').ravel()); ca=me.color_attributes.new('col','FLOAT_COLOR','CORNER'); q=(c[:,:3]/255.)**2.6; ca.data.foreach_set('color',np.c_[q,(np.abs(v[:,5])+np.abs(v[:,6])>.1).astype(float)].astype('f').ravel()); me.update(); me.validate()
m=NT('city'); a=m.k('VertexColor',layer_name='col'); u=m.k('UVMap',uv_map='pic'); br=m.k('TexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=3.2; br.inputs['Row Height'].default_value=3.9; br.inputs['Mortar Size'].default_value=.95; br.inputs['Mortar Smooth'].default_value=.05; m.l(u.outputs[0],br.inputs['Vector']); w=m.math('MULTIPLY',m.math('SUBTRACT',1.,br.outputs[1]),a.outputs[1]); col=m.mix(m.math('MULTIPLY',w,.78),a.outputs[0],rgb(0x2c4254)); m.l(col,m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value=.75; me.materials.append(m.m); bpy.context.scene.collection.objects.link(bpy.data.objects.new('b',me))
im=Image.open(DD+k+'_ct.jpg'); 
g=NT('g'); t=g.k('TexImage'); t.image=bpy.data.images.load(os.path.realpath(DD+k+'_ct.jpg')); t.interpolation='Cubic'; uu=g.k('UVMap',uv_map='pic'); g.l(uu.outputs[0],t.inputs[0]); g.l(t.outputs[0],g.b.inputs['Base Color']); g.b.inputs['Roughness'].default_value=.9
bm=bmesh.new(); ul=bm.loops.layers.uv.new('pic'); f=bm.faces.new([bm.verts.new(p) for p in((-hx,-hz,0),(hx,-hz,0),(hx,hz,0),(-hx,hz,0))]); [l.__getitem__(ul).__setattr__('uv',q) for l,q in zip(f.loops,((0,0),(1,0),(1,1),(0,1)))]; put(bm,g.m)
YL=plain(0xffb000,.5,0,.8); RD=plain(0xe0101c,.35,.6,.25)
for nm,L in M['roads'].items():
    if nm in SPOT[3]:
        for l in L:
            pt=[(x*U,-z*U,.10) for x,z in l if math.hypot(x*U-tx,-z*U-ty)<11]
            if len(pt)>1: tube(pt,.055,YL,6)
WHp=plain(0xffffff,.4); pin=[ball(.30,(0,0,1.02),RD,(1,1,1),28,20),cyl(.02,.88,(0,0,.46),RD,.262,28),ball(.13,(0,0,1.18),WHp,(1,1,.9),20,14),ball(.14,(0,-.22,1.05),WHp,(1,1,1),20,14)]; rings=[tor(1.,.035,(0,0,0),RD,u=56,v=8) for _ in range(2)]
light(-125,42,4.4,.75); he=math.radians(h_); F=V((math.sin(he),math.cos(he),0)); s=bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[0].default_value=(.62,.80,1,1)
cm=cam((0,0,5),(0,0,0),42); r=s.render; r.engine='CYCLES'; r.use_persistent_data=True; s.cycles.samples=sm; s.cycles.use_denoising=True; s.cycles.denoising_prefilter='FAST'; s.cycles.max_bounces=2; s.cycles.seed=0; r.resolution_x=W; r.resolution_y=W*16//9; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=-.35; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; cm.data.clip_end=500; os.makedirs(od,exist_ok=True); t0=time.time()
for n in ([int(x) for x in fr.split(',')] if ',' in fr else range(int(fr))):
    p=f'{od}/{n:04d}.jpg'
    if os.path.exists(p): continue
    t=n/30; e=1-(1-min(1,t/1.05))**2.6; d=13.5*(1-e)+4.4*e; el=math.radians(60*(1-e)+34*e); T=V((tx,ty,.25)); l=T-F*d*math.cos(el)+V((0,0,d*math.sin(el))); cm.location=l; cm.rotation_euler=(T+V((0,0,.55*e))-l).to_track_quat('-Z','Y').to_euler()
    b=min(1,t/.22); b=0 if b<=0 else 1+2.7*(b-1)**3+1.7*(b-1)**2; z=d/7; [(o.__setattr__('location',(tx,ty,.12+.25*abs(math.sin(t*5))*math.exp(-t*2))),o.__setattr__('scale',(b*(.35+.10*d),)*3),o.__setattr__('rotation_euler',(0,0,-he))) for o in pin]
    for i,o in enumerate(rings): q=(t*1.5+i*.5)%1; o.location=(tx,ty,.14); o.scale=(.2+.9*q,)*2+(1,); o.hide_render=False
    r.filepath=p; bpy.ops.render.render(write_still=True); print('F',n,round(time.time()-t0,1),flush=True)
