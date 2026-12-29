from look import *
import look
o=dem('P'); m=bpy.data.materials.new('p'); o.data.materials.clear(); o.data.materials.append(m); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.1
t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{H}/data/P_sat.tif'); t.interpolation='Cubic'; t.extension='EXTEND'; c=N.new('ShaderNodeTexCoord'); K.new(c.outputs['Generated'],t.inputs[0]); K.new(t.outputs[0],b.inputs['Base Color']); o.data.shade_smooth()
W=int(sys.argv[1]); w,h=o.dimensions.x,o.dimensions.y; o.scale=(1e-5,1e-5,1.4e-4); bpy.context.view_layer.update(); bb=[o.matrix_world@Vector(x) for x in o.bound_box]; cx=(bb[0].x+bb[6].x)/2; cy=(bb[0].y+bb[6].y)/2; say(w,h,cx,cy)
sun(36,-45,4.6,ks=.6); a=cam((cx,cy,50),(cx,cy,0)); a.rotation_euler=(0,0,0); a.data.type='ORTHO'; a.data.sensor_fit='HORIZONTAL'; a.data.ortho_scale=w*1e-5*1800/1799; look.EXP=.5; shot(sys.argv[3],W,round(W*2813/1800),int(sys.argv[2]))
