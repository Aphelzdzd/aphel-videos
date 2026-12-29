# bake.py scene group size samples [hide,groups] [name] : Blender light and shadow painted into one picture for each group
import sys,time; t0=time.time(); sc,g,px,sm=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); hide=[x for x in (sys.argv[5] if len(sys.argv)>5 else '').split(',') if x]; name=sys.argv[6] if len(sys.argv)>6 else g; sys.argv=sys.argv[:1]
M=__import__(sc); from kit3 import *; import kit3
M.build(); light(*( (48,54) if sc=='ortigas' else ())); cam(*M.CAM); s=bpy.context.scene; C=Vector(M.CAM[0])
mv={'jeep','bus'}
for k,L in kit3.G.items():
    if (k in hide) or (k in mv and k!=g):
        for o in L: o.hide_render=True
org=[]
V_=[Vector(M.CAM[0]),Vector((0,-40,30)),Vector((-1.6,-5,2.2)),Vector((2.2,-5,2.2)),Vector((0,-3.2,3.2))]+([Vector((20,-30,20)),Vector((-20,-30,20))] if g in('far','bld') else [])
for o in kit3.G[g]:          # faces that no camera of the video can see are left out
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); D=[f for f in bm.faces if all((v-f.calc_center_median()).dot(f.normal)<-.02 for v in V_)]
    if D and len(D)<len(bm.faces): bmesh.ops.delete(bm,geom=D,context='FACES'); bm.to_mesh(o.data)
    bm.free()
for o in kit3.G[g]:
    me=o.data; n=len(me.vertices); co=np.empty(n*3,np.float32); me.vertices.foreach_get('co',co); org.append(co.copy()); p=co.reshape(-1,3); c=p.mean(0); d=max(2.5,float(np.linalg.norm(p-np.array(C),axis=1).min())); w=1 if g in mv else min(1,6/d)**.9
    if g not in mv and p[:,1].max()<C.y-1: w*=.1
    me.vertices.foreach_set('co',((p-c)*w+c).ravel())
o=join(g); me=o.data; uv=me.uv_layers.new(name='bk'); me.uv_layers.active=uv; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.2,island_margin=1.6/px,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
me.vertices.foreach_set('co',np.concatenate(org)); me.update(); print('uv',round(time.time()-t0),flush=True)
im=bpy.data.images.new('b',px,px,float_buffer=True,alpha=True)
for m in me.materials:
    n=m.node_tree.nodes; q=n.new('ShaderNodeTexImage'); q.image=im; [setattr(x,'select',False) for x in n]; q.select=True; n.active=q
s.render.engine='CYCLES'; s.cycles.samples=sm; s.cycles.max_bounces=4; s.cycles.use_adaptive_sampling=False; s.cycles.sample_clamp_indirect=4; b=s.render.bake; b.margin=3; b.use_clear=True
try: b.view_from='ACTIVE_CAMERA'
except Exception as e: print(e)
def get(): a=np.empty(px*px*4,np.float32); im.pixels.foreach_get(a); return a.reshape(px,px,4)[::-1,:,:3].copy()
if sm:
    bpy.ops.object.bake(type='COMBINED'); X=get(); print('bake',round(time.time()-t0),flush=True); s.cycles.samples=1; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'COLOR'}); np.savez(f'{HERE}/out/{sc}_{name}.npz',c=X,a=get())
me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',T); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); U=np.empty(len(me.loops)*2,np.float32); me.uv_layers['bk'].data.foreach_get('uv',U); P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); U=U.reshape(-1,2)
np.concatenate([P[vi[T]][:,[0,2,1]]*np.array([1,1,-1],np.float32),U[T]],1).astype('<f4').tofile(f'{HERE}/out/{sc}_{name}.bin'); print(sc,name,len(T)//3,'tris',round(time.time()-t0),'s',flush=True)
