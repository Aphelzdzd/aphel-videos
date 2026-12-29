# still.py street out.png [w] [samples] : the finished street with Juan avoiding the thing in his way (real Cycles render)
import sys,math; from juan import *
sc,out=sys.argv[1:3]; W=int(sys.argv[3]) if len(sys.argv)>3 else 432; sm=int(sys.argv[4]) if len(sys.argv)>4 else 12; pv=len(sys.argv)>5
M=__import__(sc); M.build(); az,el=(48,54) if sc=='ortigas' else (52,50); (az,el,pw,sk)=dict(baclaran=(8,58,5.6,3.4)).get(sc,(az,el,4.6,1.25)); light(az,el,pw,sk)
Z=.16; A=Z+.085
def P(x,y,yaw,fl,fr,**k):      # feet: (side, ahead, turn, pitch, lift) in Juan's own frame
    c,n=math.cos(yaw),math.sin(yaw); f=lambda q:(x+q[0]*c+q[1]*n,y+q[0]*n-q[1]*c,A+(q[4] if len(q)>4 else 0),yaw+q[2],q[3] if len(q)>3 else 0); d=dict(x=x,y=y,z=Z,yaw=yaw,fL=f(fl),fR=f(fr)); d.update(k); return d
D=dict(
 # squeezes past the parked motorcycles: sideways, belly in, bag lifted over the handlebars
 cebu=P(-.72,-1.25,1.10,(.20,.06,.1),(-.20,.02,-.1,.25,.015),drop=.035,side=-.07,hy=-.95,hp=.10,hL=(-.42,-1.62,1.20),hR=(-.48,-1.38,1.17),pL=(.8,.2,-.6),pR=(-.9,.2,-.5),twist=-.10,bagyaw=1.2),
 # ducks under the clothes line
 baclaran=P(-.02,.02,.0,(.09,.30,0,0),(-.10,-.24,0,.45,.045),drop=.17,back=.02,bend=.52,pitch=.10,hp=-.38,hL=(.20,-.34,1.50),pL=(1,.1,-.6),aR=(-.10,.22,.35,0),side=.10,hr=.10),
 # leans round the post with one hand on it
 espana=P(-.22,-1.42,.10,(.10,.20,0,0),(-.12,-.16,0,.35,.03),drop=.05,side=-.34,roll=-.08,sway=-.05,hr=.24,hy=.22,hL=(.235,-1.22,1.34),pL=(.8,-.2,-.7),aR=(.12,.34,.30,0),bagr=.10),
 # back to the wall, feet in line with it
 edsa=P(-.30,-.42,1.30,(.24,.03,.05),(-.17,.0,-.05,.30,.02),drop=.03,side=.05,bend=-.05,hy=-1.02,hp=.06,hr=-.05,hL=(.17,-.52,1.32),pL=(.7,.5,-.6),hR=(-.42,-.80,.80),bagyaw=1.4,twist=-.10),
 # stops, scratches his head, looks at what is left of the way
 ortigas=P(-.28,-3.35,.15,(.10,.03,.12),(-.10,.0,-.15),drop=.015,hL=(-.12,-3.52,1.78),pL=(1,-.1,.3),hy=.34,hr=-.14,hp=-.04,aR=(0,.12,.15,0),side=.04))
j=Juan(1 if sc!='ortigas' else .15); j.pose(D[sc])
CAMS=dict(cebu=((-.50,-5.3,1.75),(-.10,-.4,1.02),46),baclaran=((.12,-5.0,1.62),(.0,.2,1.12),50),espana=((-.25,-6.3,1.9),(.0,-.3,1.10),46),edsa=((-.10,-4.9,1.72),(.18,.2,1.12),47),ortigas=((-.35,-8.0,2.0),(.05,-1.2,1.25),46))
cam(*CAMS[sc]); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; s.cycles.samples=sm; s.cycles.use_denoising=True; s.cycles.max_bounces=4; r.resolution_x=W; r.resolution_y=W*16//9; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=.25; r.filepath=out; bpy.ops.render.render(write_still=True)
