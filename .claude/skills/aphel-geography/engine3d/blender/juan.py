# Juan, version 2: one smooth skinned figure (metres, z up, faces -y). bind() builds him once, pose() bends him, Walk plants real footsteps.
import bpy,bmesh,math,numpy as np,random
from mathutils import Matrix,Vector
import kit3 as K
from kit3 import *
R=math.radians; V=Vector
J=dict(pel=V((0,0,.84)),spi=V((0,.004,.95)),che=V((0,.006,1.08)),nec=V((0,.0,1.235)),hea=V((0,-.004,1.30)),
 uaL=V((.168,.004,1.185)),faL=V((.198,.012,.955)),haL=V((.212,-.004,.735)),uaR=V((-.168,.004,1.185)),faR=V((-.198,.012,.955)),haR=V((-.212,-.004,.735)),
 thL=V((.082,0,.80)),shL=V((.088,-.006,.43)),foL=V((.090,.012,.085)),thR=V((-.082,0,.80)),shR=V((-.088,-.006,.43)),foR=V((-.090,.012,.085)))
B=list(J); IX={b:i for i,b in enumerate(B)}
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def fab(c,c2=None,rough=.85,weave=0,sheen=.3):
    n=NT('fab'); a=rgb(c); b=rgb(c2) if c2 else tuple(v*.8 for v in a[:3])+(1,); t=n.k('TexCoord'); o=n.k('TexNoise'); o.inputs['Scale'].default_value=9; o.inputs['Detail'].default_value=4; n.l(t.outputs['UV'],o.inputs['Vector']); col=n.mix(n.math('MULTIPLY',n.rng(o.outputs[0],.4,.62),.35),a,b); n.l(col,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=rough; n.b.inputs['Specular IOR Level'].default_value=.25
    if 'Sheen Weight' in n.b.inputs: n.b.inputs['Sheen Weight'].default_value=sheen
    return n.m
def skin(c):
    n=NT('skin'); n.b.inputs['Base Color'].default_value=rgb(c); n.b.inputs['Roughness'].default_value=.48; n.b.inputs['Specular IOR Level'].default_value=.35; n.b.inputs['Subsurface Weight'].default_value=.18; n.b.inputs['Subsurface Radius'].default_value=(.03,.012,.006); n.b.inputs['Subsurface Scale'].default_value=.5; return n.m
def plain(c,rough=.4,coat=0,emit=0):
    n=NT('pl'); n.b.inputs['Base Color'].default_value=rgb(c); n.b.inputs['Roughness'].default_value=rough; n.b.inputs['Coat Weight'].default_value=coat
    if emit: n.b.inputs['Emission Color'].default_value=rgb(c); n.b.inputs['Emission Strength'].default_value=emit
    return n.m
def loft(RG,mat,seg=28,cap=(True,True),sup=2.0):     # rings: (x,y,z,rx,ry) from low to high, soft squares with sup>2
    bm=bmesh.new(); uv=bm.loops.layers.uv.new('pic'); L=[]
    P=[V(r) if len(r)==3 else r for r in RG]; Q=[]
    for i in range(len(P)-1):
        a,b,c,d=[np.array(P[j],float) for j in(max(i-1,0),i,i+1,min(i+2,len(P)-1))]
        for k in range(5): t=k/5; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    Q.append(np.array(P[-1],float))
    for x,y,z,rx,ry in Q:
        r=[]
        for k in range(seg): a=k*2*math.pi/seg; c,s=math.cos(a),math.sin(a); r.append(bm.verts.new((x+math.copysign(abs(c)**(2/sup),c)*max(rx,.0005),y+math.copysign(abs(s)**(2/sup),s)*max(ry,.0005),z)))
        L.append(r)
    for i in range(len(L)-1):
        for k in range(seg):
            f=bm.faces.new((L[i][k],L[i][(k+1)%seg],L[i+1][(k+1)%seg],L[i+1][k]))
            for l,(u,v) in zip(f.loops,((k,i),(k+1,i),(k+1,i+1),(k,i+1))): l[uv].uv=(u/seg*3,v*.08)
    if cap[0]: bm.faces.new(L[0][::-1])
    if cap[1]: bm.faces.new(L[-1])
    return put(bm,mat,1.1)
class Juan:
    def __init__(s,smile=1,shirt=0xd22f2a):
        SK=skin(0xb87546); SK2=skin(0xa9683c); SH=fab(shirt,0xa51f1f); SW=fab(0xf4efe4,0xd9d2c4); JN=fab(0x27406f,0x1a2c50,.9); WH=plain(0xfaf9f5,.12,1); BK=plain(0x15100d,.12,1); IR=plain(0x4a2912,.15,1); HR=fab(0x17110f,0x2a201b,.6); SO=plain(0xf3f1ec,.55); RB=plain(0xd22f2a,.5); GR=plain(0x3a3f48,.6); LP=skin(0x9c4a38); TE=plain(0xffffff,.25,.5)
        old=dict(K.G); K.G.clear()
        # torso: polo shirt that flares a little at the hem
        with grp('torso'):
            loft([(0,.004,.725,.192,.134),(0,.004,.78,.190,.133),(0,.004,.87,.170,.118),(0,.006,.98,.163,.112),(0,.008,1.08,.172,.112),(0,.008,1.15,.180,.106),(0,.007,1.192,.168,.094),(0,.006,1.222,.120,.078),(0,.004,1.240,.076,.066),(0,.002,1.254,.056,.056)],SH,44,sup=2.35)
            loft([(0,.004,.722,.1935,.1355),(0,.004,.737,.1940,.1360)],SW,44,sup=2.35)
        with grp('che'):
            tor(.062,.013,(0,.0,1.247),SW,(R(8),0,0),sc=(1,.98,1.1))
            for q in(-1,1):
                bm=bmesh.new(); C=[(q*.004,-.066,1.252),(q*.052,-.040,1.262),(q*.074,-.052,1.228),(q*.040,-.096,1.204)]; v1=[bm.verts.new(p) for p in C]; v2=[bm.verts.new((x*1.0,y-.008,z+.004)) for x,y,z in C]; bm.faces.new(v1); bm.faces.new(v2[::-1]); [bm.faces.new((v1[i],v2[i],v2[(i+1)%4],v1[(i+1)%4])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.003,segments=2,profile=.5,affect='EDGES'); put(bm,SW,.8)
            box((.024,.006,.090),(0,-.0985,1.158),SH,(R(-10),0,0),.003)
            for z in(1.182,1.145): ball(.0052,(0,-.0985-(1.19-z)*.16,z),plain(0xffffff,.3),(1,.6,1))
            with at((.084,-.1035,1.105),rx=R(-4)): box((.058,.004,.064),(0,0,0),SH,None,.002); box((.058,.006,.010),(0,-.001,.03),SW,None,.002)
        with grp('nec'): loft([(0,.004,1.205,.050,.050),(0,.002,1.25,.046,.047),(0,-.002,1.32,.047,.050)],SK,24)
        # head
        with grp('hea'):
            hz=1.435; loft([(0,-.012,hz-.150,.030,.030),(0,-.012,hz-.140,.066,.066),(0,-.010,hz-.105,.103,.100),(0,-.006,hz-.055,.127,.124),(0,-.002,hz+.0,.137,.134),(0,0,hz+.055,.133,.133),(0,.002,hz+.10,.108,.110),(0,.002,hz+.135,.055,.058),(0,.002,hz+.145,.01,.01)],SK,44,sup=2.12)
            for q in(-1,1):
                ball(.034,(q*.137,.010,hz-.022),SK,(.42,.8,1.12),rot=(0,0,R(q*-18))); ball(.020,(q*.146,.004,hz-.022),SK2,(.35,.7,1.1),rot=(0,0,R(q*-18)))
                ball(.036,(q*.053,-.1105,hz+.004),WH,(1,.52,1.24),24,18)
                ball(.0195,(q*.050,-.1265,hz+.002),IR,(1,.36,1.12),20,14); ball(.0120,(q*.050,-.1318,hz+.002),BK,(1,.36,1.12),16,12); ball(.0048,(q*.050+.008,-.1362,hz+.013),plain(0xffffff,.1,0,1.2),(1,.5,1))
                ball(.0385,(q*.053,-.1080,hz+.012),SK,(1.02,.56,1.20),24,14) if 0 else None
                tube([(q*(.053-.036),-.1262,hz+.030),(q*.040,-.1330,hz+.0445),(q*.062,-.1300,hz+.0440),(q*.0905,-.1100,hz+.026)],[.0035,.0048,.0048,.0030],HR,8)          # lash line
                tube(smooth([(q*.020,-.1375,hz+.058),(q*.052,-.1350,hz+.071),(q*.094,-.1080,hz+.052)],6),[.0065+.0035*math.sin(math.pi*i/12) for i in range(13)],HR,10)
                ball(.026,(q*.082,-.094,hz-.048),skin(0xc87450),(1,.42,.72))
            s.lids=[ball(.0385,(q*.053,-.1105,hz+.004),SK2,(1.0,.62,1.20),24,16) for q in(-1,1)]
            ball(.0215,(0,-.143,hz-.030),SK,(1.12,.95,.88)); [ball(.0125,(q*.018,-.135,hz-.036),SK,(1,.9,.85)) for q in(-1,1)]
            # smile with teeth
            m=[(x,-.1345+abs(x)**2*5.2,hz-.082+x*x*8.6*smile) for x in np.linspace(-.050,.050,11)]; tube(m,[.0035+.0025*math.sin(math.pi*i/10) for i in range(11)],LP,8)
            bm=bmesh.new(); T_=[(x,-.1325+abs(x)**2*5.2,hz-.081+x*x*8.6*smile) for x in np.linspace(-.043,.043,13)]; a=[bm.verts.new(p) for p in T_]; b=[bm.verts.new((p[0],p[1]+.004,p[2]-.0225*math.cos(p[0]/.0431*math.pi/2)**.5-.0002)) for p in T_]; [bm.faces.new((a[i],b[i],b[i+1],a[i+1])) for i in range(12)]; put(bm,TE,3)
            tube([(p[0],p[1]+.0005,p[2]-.0002) for p in [((x,-.1335+abs(x)**2*5.2,hz-.0815+x*x*8.6*smile-.0235*math.cos(x/.0431*math.pi/2)**.5)) for x in np.linspace(-.043,.043,13)]],.0038,LP,8)
            # hair and salakot
            loft([(0,.030,hz-.060,.100,.090),(0,.022,hz-.01,.137,.118),(0,.012,hz+.05,.140,.128),(0,.006,hz+.10,.118,.116),(0,.004,hz+.13,.08,.08)],HR,36)
            for q in(-1,1): loft([(q*.129,-.022,hz-.052,.006,.010),(q*.133,-.026,hz-.01,.010,.022),(q*.128,-.03,hz+.05,.014,.040)],HR,12)
            HT=s.straw(); n=48; bm=bmesh.new(); uv=bm.loops.layers.uv.new('pic'); pr=[(.004,.168),(.03,.160),(.075,.135),(.135,.098),(.200,.060),(.252,.032),(.262,.024),(.258,.016),(.20,.046),(.13,.085),(.07,.118),(.004,.138)]; L=[[bm.verts.new((r*math.cos(a*2*math.pi/n),.004+r*math.sin(a*2*math.pi/n),hz+.072+z)) for a in range(n)] for r,z in pr]
            for i in range(len(L)-1):
                for k in range(n):
                    f=bm.faces.new((L[i][k],L[i+1][k],L[i+1][(k+1)%n],L[i][(k+1)%n]))
                    for l,(u,v) in zip(f.loops,((k,i),(k,i+1),(k+1,i+1),(k+1,i))): l[uv].uv=(u/n*14,pr[v][0]*34)
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); put(bm,HT,1.4); tor(.258,.0075,(0,.004,hz+.094),plain(0x8a5a2a,.6),u=56); tor(.126,.0085,(0,.004,hz+.178),plain(0xc22a26,.7),u=48,sc=(1,1,1.6)); ball(.013,(0,.004,hz+.244),plain(0x8a5a2a,.5))
            for q in(-1,1): tube(smooth([(q*.135,.0,hz+.135),(q*.146,-.012,hz+.02),(q*.128,-.022,hz-.07),(q*.05,-.040,hz-.150),(0,-.043,hz-.156)],5),.0032,plain(0x5a3820,.7),6)
        # arms, sleeves, hands
        for S,q in(('L',1),('R',-1)):
            a,b,c=J['ua'+S],J['fa'+S],J['ha'+S]; ax=lambda t:a.lerp(b,t) if t<=1 else b.lerp(c,t-1)
            def limb(ts,rs,mat,seg=22,cap=(True,True),yk=1.0): return loft([(*ax(t),r,r*yk) for t,r in zip(ts,rs)],mat,seg,cap)
            with grp('arm'+S): limb([2.02,1.85,1.55,1.25,1.0,.75,.45,.1,-.02],[.0215,.0225,.030,.034,.0325,.036,.040,.043,.03],SK)
            with grp('arm'+S): limb([.64,.62,.42,.18,.02,-.07,-.115],[.0600,.0605,.0585,.0595,.0560,.040,.010],SH,28); limb([.645,.605],[.0614,.0618],SW,28)
            with grp('ha'+S):
                x,y,z=c; loft([(x+q*.001,y-.002,z-.088,.012,.026),(x,y-.002,z-.075,.0165,.036),(x,y-.002,z-.045,.0185,.038),(x,y,z-.012,.0185,.028),(x,y,z+.012,.0205,.0215)],SK,20,sup=2.3)
                for i,(dy,l) in enumerate(((-.028,.058),(-.0095,.068),(.009,.064),(.026,.050))): tube(bez((x,y+dy-.002,z-.070),(x-q*.002,y+dy*1.05,z-.070-l*.45),(x-q*.008,y+dy*1.05,z-.070-l*.8),(x-q*.018,y+dy,z-.072-l*.98),7),[.0092,.0095,.0094,.0092,.009,.0085,.0075,.0045],SK,10)
                tube(bez((x-q*.004,y-.024,z-.028),(x-q*.010,y-.046,z-.040),(x-q*.016,y-.054,z-.062),(x-q*.020,y-.052,z-.086),7),[.0125,.0125,.0118,.0112,.0108,.0100,.0088,.005],SK,10)
            if S=='L':
                with grp('fa'+S): p=b.lerp(c,.86); tor(.0245,.0065,p,plain(0x2b2320,.5),sc=(1,1,1.3)); cyl(.0165,.010,(p.x+.0265,p.y,p.z),plain(0xd8dce2,.2),rot=(0,R(90),0),bev=.002)
            a2,b2,c2=J['th'+S],J['sh'+S],J['fo'+S]; ax2=lambda t:a2.lerp(b2,t) if t<=1 else b2.lerp(c2,t-1)
            with grp('leg'+S):
                loft([(*(ax2(t)+V((0,(.010 if 1.1<t<1.7 else 0),0))),r,r*1.06) for t,r in((1.98,.033),(1.8,.036),(1.5,.049),(1.3,.053),(1.08,.050),(.95,.053),(.8,.058),(.5,.068))],SK,24)
                loft([(*(ax2(t)),r,r*1.10) for t,r in((.90,.0800),(.885,.0815),(.6,.0830),(.3,.0860),(.05,.080),(-.08,.070),(-.16,.04))],JN,32,sup=2.2); loft([(*(ax2(t)),r,r*1.10) for t,r in((.905,.0812),(.86,.0824))],fab(0x35548f),32,sup=2.2)
            with grp('fo'+S):
                x,y,z=c2; loft([(x,y,z-.02,.038,.040),(x,y,z+.03,.0385,.0405),(x,y,z+.045,.0365,.0385)],SW,20)        # sock
                bm=bmesh.new(); N_=26; rows=[]
                for zz,k,f in((-.085,.94,1),(-.083,1.0,1),(-.062,1.0,1),(-.058,.955,1),(-.040,.94,.99),(-.018,.80,.93),(.004,.62,.62),(.020,.52,.42)):
                    r=[]
                    for i in range(N_):
                        t=i*2*math.pi/N_; cx,cy=math.cos(t),math.sin(t); L_=.150*f+.012 if cy<0 else .068; hx=.050*k*(1+.10*max(0,-cy)*(1 if zz<0 else 0)); r.append(bm.verts.new((x+math.copysign(abs(cx)**.86,cx)*hx,y+math.copysign(abs(cy)**.86,cy)*L_*(.6+.4*k if zz>-.05 else 1),z+zz)))
                    rows.append(r)
                for i in range(len(rows)-1):
                    for j in range(N_): bm.faces.new((rows[i][j],rows[i][(j+1)%N_],rows[i+1][(j+1)%N_],rows[i+1][j]))
                bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1]); o=put(bm,SO,.8); o.data.materials.append(RB)
                for i,p in enumerate(o.data.polygons): p.material_index=1 if 2*N_<=i<3*N_ else 0
                for i in range(4): tube([(x-.024+.002*i,y-.040-.022*i,z+.000-.0105*i),(x,y-.046-.022*i,z+.0065-.0105*i),(x+.024-.002*i,y-.040-.022*i,z+.000-.0105*i)],.0035,GR,6)
        with grp('pel'): loft([(0,.004,.735,.10,.085),(0,.004,.77,.138,.104),(0,.004,.83,.146,.108),(0,.004,.90,.138,.102)],JN,36,sup=2.3)
        # bayong hangs from the right hand
        with grp('bag'):
            h=J['haR']+V((0,0,-.095)); BY=s.bayong(); x,y,z=h
            loft([(x,y,z-.36,.060,.125),(x,y,z-.35,.075,.142),(x,y,z-.20,.080,.150),(x,y,z-.075,.072,.152),(x,y,z-.070,.066,.146)],BY,40,(True,False),sup=4.5); loft([(x,y,z-.085,.0745,.1545),(x,y,z-.066,.0745,.1545)],plain(0x1f7a45,.7),40,(False,False),sup=4.5)
            for q in(-1,1): tube(bez((x+q*.066,y-.07,z-.09),(x+q*.05,y-.075,z+.022),(x+q*.05,y+.075,z+.022),(x+q*.066,y+.07,z-.09),14),.0065,plain(0x1f7a45,.7),8)
            for i,(c,r) in enumerate(((0x3f9a3a,.05),(0xe0852a,.036),(0xc9372c,.034),(0x57a83f,.045))): ball(r,(x+(-.02 if i%2 else .02),y-.08+i*.055,z-.075),mat(c,rough=.5,dirt=0,streak=0))
            tube(bez((x,y+.05,z-.1),(x,y+.07,z),(x+.02,y+.10,z+.06),(x+.03,y+.15,z+.10),8),[.012,.013,.013,.012,.010,.009,.008,.006,.003],mat(0x3f8f3a,dirt=0,streak=0),8)
        # one mesh, one weight table
        VV=[];W=[];ob=[]
        for g,L in K.G.items():
            for o in L: ob.append((g,o))
        s.parts=[]
        for g,o in ob:
            n=len(o.data.vertices); a=np.empty(n*3,'f'); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); w=np.zeros((n,len(B)+1),'f')
            if g=='bag': w[:,-1]=1
            elif g=='torso':
                for i,p in enumerate(a): u=ss(.84,1.0,p[2]); v=ss(.98,1.12,p[2]); h=.62*(1-ss(.72,.86,p[2])); l=ss(-.09,.09,p[0]); w[i,IX['pel']]=(1-u)*(1-h); w[i,IX['thL']]=(1-u)*h*l; w[i,IX['thR']]=(1-u)*h*(1-l); w[i,IX['spi']]=u*(1-v); w[i,IX['che']]=u*v
            elif g=='nec':
                for i,p in enumerate(a): u=ss(1.24,1.31,p[2]); w[i,IX['che']]=(1-ss(1.21,1.26,p[2])); r_=1-w[i,IX['che']]; w[i,IX['nec']]=r_*(1-u); w[i,IX['hea']]=r_*u
            elif g[:3]=='arm':
                S=g[3]
                for i,p in enumerate(a): c0=1-ss(1.105,1.235,p[2]) if abs(p[0])<.19 else 1; c0=max(c0,ss(.12,.165,abs(p[0]))); u=1-ss(J['fa'+S].z-.045,J['fa'+S].z+.045,p[2]); h=1-ss(J['ha'+S].z-.02,J['ha'+S].z+.03,p[2]); w[i,IX['che']]=1-c0; w[i,IX['ua'+S]]=c0*(1-u); w[i,IX['fa'+S]]=c0*u*(1-h*.5); w[i,IX['ha'+S]]=c0*u*h*.5
            elif g[:3]=='leg':
                S=g[3]
                for i,p in enumerate(a): h=ss(.74,.85,p[2]); u=1-ss(.43-.055,.43+.055,p[2]); w[i,IX['pel']]=h; w[i,IX['th'+S]]=(1-h)*(1-u); w[i,IX['sh'+S]]=(1-h)*u
            else: w[:,IX[g]]=1
            s.parts.append((o,np.c_[a,np.ones(n,'f')],w))
        K.G.clear(); K.G.update(old); s.obs=[o for _,o in ob]
        for o in s.lids: o.hide_render=True
    def straw(s):
        n=NT('straw'); t=n.k('TexCoord'); c=n.k('TexChecker'); c.inputs['Scale'].default_value=1.0; m=n.k('Mapping'); m.inputs['Scale'].default_value=(4,1,1); n.l(t.outputs['UV'],m.inputs[0]); n.l(m.outputs[0],c.inputs[0]); c.inputs[1].default_value=rgb(0xe3b765); c.inputs[2].default_value=rgb(0xc9954a)
        o=n.k('TexNoise'); o.inputs['Scale'].default_value=2.; n.l(t.outputs['UV'],o.inputs['Vector']); col=n.mix(n.math('MULTIPLY',n.rng(o.outputs[0],.4,.7),.3),c.outputs[0],rgb(0x9c6a30)); n.l(col,n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=.75; b=n.k('Bump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.002; n.l(c.outputs[1],b.inputs['Height']); n.l(b.outputs[0],n.b.inputs['Normal']); return n.m
    def bayong(s):
        n=NT('bay'); t=n.k('TexCoord'); m=n.k('Mapping'); m.inputs['Scale'].default_value=(8,18,1); c=n.k('TexChecker'); c.inputs['Scale'].default_value=1.; n.l(t.outputs['UV'],m.inputs[0]); n.l(m.outputs[0],c.inputs[0]); c.inputs[1].default_value=rgb(0x2f9a57); c.inputs[2].default_value=rgb(0xf0cf62); n.l(c.outputs[0],n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=.6; return n.m
    # ---- pose
    def pose(s,p):
        """p: x,y,z(ground),yaw | drop,sway,pitch,roll,yawh (pelvis) | bend,side,twist (spine) | hy,hp,hr (head) | aL,aR=(forward,out,elbow,twist) or hL,hR=world hand target | fL,fR=(x,y,z,yaw,pitch) world ankles | bag swing"""
        g=lambda k,d=0:p.get(k,d); Mz=lambda a:Matrix.Rotation(a,4,'Z'); Mx=lambda a:Matrix.Rotation(a,4,'X'); My=lambda a:Matrix.Rotation(a,4,'Y'); T=Matrix.Translation
        root=T((p['x'],p['y'],g('z')))@Mz(p['yaw']); M={}
        pel=root@T((g('sway'),g('back'),J['pel'].z-g('drop')))@Mz(g('yawh'))@My(g('roll'))@Mx(g('pitch')); M['pel']=pel
        spi=pel@T(J['spi']-J['pel'])@Mz(g('twist')*.5)@My(g('side')*.5)@Mx(g('bend')*.5); M['spi']=spi
        che=spi@T(J['che']-J['spi'])@Mz(g('twist')*.5)@My(g('side')*.5)@Mx(g('bend')*.5); M['che']=che
        nec=che@T(J['nec']-J['che'])@Mz(g('hy')*.35)@My(g('hr')*.4)@Mx(g('hp')*.4); M['nec']=nec
        M['hea']=nec@T(J['hea']-J['nec'])@Mz(g('hy')*.65)@My(g('hr')*.6)@Mx(g('hp')*.6)
        def aim(a,b,rest,hint):   # matrix at a whose rest direction points to b; hint = forward
            z=-(b-a).normalized(); y=(hint-z*hint.dot(z)).normalized(); x=y.cross(z); X=Matrix((x,y,z)).transposed()
            z0=-rest.normalized(); h0=V((0,1,0)); y0=(h0-z0*h0.dot(z0)).normalized(); x0=y0.cross(z0); X0=Matrix((x0,y0,z0)).transposed(); return T(a)@(X@X0.transposed()).to_4x4()
        def ik(a,t,l1,l2,pole):
            d=t-a; L=min(d.length,(l1+l2)*.998); u=d.normalized(); t=a+u*L; c=(l1*l1+L*L-l2*l2)/(2*l1*L); c=max(-1,min(1,c)); q=(pole-u*pole.dot(u)); q=q.normalized() if q.length>1e-5 else V((0,0,1)); return a+u*(l1*c)+q*(l1*math.sqrt(1-c*c)),t
        for S,q in(('L',1),('R',-1)):
            a,b,c=J['ua'+S],J['fa'+S],J['ha'+S]; l1,l2=(b-a).length,(c-b).length; A=che@T(a-J['che']); o=A.translation; bk=(che.to_3x3()@V((q*.35,1,-.15))).normalized()
            if 'k'+S in p:      # arm swing blended into a hand target by weight
                k=p['k'+S]; f,ou,eb,tw=p.get('a'+S,(0,.06,.15,0)); C=che.to_3x3(); Q_=Matrix.Rotation(q*tw,3,'Z')@Matrix.Rotation(f,3,'X')@Matrix.Rotation(-q*ou,3,'Y'); w0=o+C@(Q_@V((0,0,-1)))*l1+C@(Q_@V((0,-math.sin(eb),-math.cos(eb))))*l2; pb=V((q*.25,1,-.15)); pt=V(p.get('p'+S,(q*.7,.6,-.6))); el,wr=ik(o,w0.lerp(V(p.get('h'+S) or w0),k)+V((0,-.10,.02))*(4*k*(1-k)),l1,l2,(C@(pb.lerp(pt,k))).normalized())
            elif p.get('h'+S) is not None: el,wr=ik(o,V(p['h'+S]),l1,l2,(che.to_3x3()@V(p.get('p'+S,(q*.7,.6,-.6)))).normalized())
            else:
                f,ou,eb,tw=p.get('a'+S,(0,.06,.15,0)); C=che.to_3x3(); d1=C@(Matrix.Rotation(q*tw,3,'Z')@Matrix.Rotation(f,3,'X')@Matrix.Rotation(-q*ou,3,'Y')@V((0,0,-1))); el=o+d1*l1; d2=C@(Matrix.Rotation(q*tw,3,'Z')@Matrix.Rotation(f-eb if 0 else f,3,'X')@Matrix.Rotation(-q*ou,3,'Y')@Matrix.Rotation(-eb if 0 else 0,3,'X')@V((0,-math.sin(eb),-math.cos(eb)))); wr=el+d2*l2
            f1=(che.to_3x3()@V((0,1,0))); dn=(el-o).normalized(); hb=(el-(o+wr)/2); h_=hb.normalized() if hb.length>.008 else f1; h_=(h_+f1*.25).normalized()
            M['ua'+S]=aim(o,el,b-a,h_); M['fa'+S]=aim(el,wr,c-b,h_); hd=M['fa'+S].copy(); hd.translation=wr; r=p.get('w'+S,(0,0,0)); M['ha'+S]=hd@Mz(r[2])@Mx(r[0])@My(r[1])
            a,b,c=J['th'+S],J['sh'+S],J['fo'+S]; o=pel@(a-J['pel']); fx,fy,fz,fw,fp=p['f'+S]; an=V((fx,fy,fz)); fwd=(Mz(fw)@V((0,-1,0))).to_3d()
            pw=(pel.to_3x3()@V((q*.12,-1,.05))).normalized(); kn,an2=ik(o,an,(b-a).length,(c-b).length,(pw*.45+fwd*.55).normalized()); f2=-(kn-(o+an2)/2); f2=f2.normalized() if f2.length>.01 else -fwd; f2=(f2-fwd*.3).normalized()
            M['th'+S]=aim(o,kn,b-a,f2); M['sh'+S]=aim(kn,an2,c-b,f2); M['fo'+S]=T(an2)@Mz(fw)@Mx(fp)
        D=[M[b]@Matrix.Translation(-J[b]) for b in B]; h0=J['haR']+V((0,0,-.080)); grip=M['haR']@(h0-J['haR']); by=g('bagyaw',p['yaw']); D.append(T(grip)@Mz(by)@Mx(g('bag'))@My(g('bagr'))@T(-h0)); s.M=M
        A=np.array([[list(r) for r in m] for m in D],'f')
        for o,co,w in s.parts:
            X=np.einsum('vb,bij,vj->vi',w,A[:,:3,:],co,optimize=True); o.data.vertices.foreach_set('co',X.astype('f').ravel()); o.data.update()
