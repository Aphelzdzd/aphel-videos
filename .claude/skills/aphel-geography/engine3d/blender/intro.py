# Juan alone on a clear background for the opening: looks up at the map, points, then turns to us
import sys,time; AV=sys.argv[:]; sys.argv=["x","cebu","x","0","1","1"]; from juan import *; from act import K_; sys.argv=AV
od,a0,st,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); K.reset(); light(-35,45,4.6,1.35); j=Juan(1); s=bpy.context.scene; r=s.render; cam((0,-7.2,1.25),(0.12,0,.98),17.5); r.engine='CYCLES'; r.film_transparent=True; s.cycles.samples=5; s.cycles.use_denoising=True; r.resolution_y=H; r.resolution_x=round(H*.80); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=.25; r.image_settings.color_mode='RGBA'; import os; os.makedirs(od,exist_ok=True)
for n in range(a0,108,st):
    p=f'{od}/{n:04d}.png'
    if os.path.exists(p): continue
    t=n/30; yaw=K_(t,(0,.30),(1.0,.30),(1.5,.75),(2.7,.75),(3.2,.2)); c,z=math.cos(yaw),math.sin(yaw); A=.085; f=lambda a,b,w:(a*c+b*z,a*z-b*c,A,yaw+w,0); k=K_(t,(.0,1),(1.0,1),(1.3,0)); q=K_(t,(1.15,0),(1.6,1),(2.8,1),(3.2,0)); e=K_(t,(3.1,0),(3.5,1)); w=lambda a,b,h:(a*c+b*z,a*z-b*c,h)
    L=V(w(.44,.20,1.17+.02*math.sin(t*9)))*k+V((.50,.10,1.62+.02*math.sin(t*8)))*q+V(w(.36,.22,1.52+.05*math.sin(t*13)))*e; m=max(.001,k+q+e); L=L/m
    j.pose(dict(x=0,y=0,z=0,yaw=yaw,fL=f(.10,.03,.12),fR=f(-.10,.0,-.12),drop=.014+.005*math.sin(t*3.4),kL=min(1,m),kR=0,hL=tuple(L),pL=(1,.2,-.4),aL=(0,.12,.2,0),aR=(-.05,.16+.10*k,.25,0),hy=.25*q-.1*e,hp=-.10*q,hr=-.10*k+.06*math.sin(t*2.6),side=.04*k,bagyaw=yaw)); [o.__setattr__('hide_render',not(n%67 in(20,21,22))) for o in j.lids]; r.filepath=p; bpy.ops.render.render(write_still=True)
