import sys,parts; from parts import *
def column(x,y,r,h):
    C=mat(0xa9a7a0,0x86837a,.85,0,1.6,.5,.65)
    with at((x,y,.155)):
        cyl(r,h,(0,0,h/2),C,seg=40); box((r*2.7,r*2.7,.34),(0,0,.17),C,None,.03,2)
        for i in range(7): cyl(r+.004,.2,(0,0,.46+i*.2),BLK if i%2 else YEL,seg=40)
        prof([(-r*1.1,h-.1),(r*1.1,h-.1),(r*1.5,h+.7),(-r*1.5,h+.7)],r*5.4,C,bev=.05)
        quad(.62,.42,(0,-r-.012,2.35),pic(sign([('MIND',.4),('YOUR HEAD',.32)],.62,.42,'#f2c21a',['#111111'],'#111111',500),.6,.4)); 
        for z in(1.95,3.2): cyl(r+.012,.05,(0,0,z),STEEL,seg=40)
        tube([(r*.72,-r*.72,.1),(r*.72,-r*.72,h)],.035,mat(0xc8742a,None,.6,0,3,.3,.4),8)
def escalator(x,y,rise=4.7,run=8.2,w=1.42):      # goes up and away from the camera
    a=math.atan2(rise,run); L=math.hypot(rise,run); BS=mat(0xa9b0b6,0x848b92,.32,.7,5,.35,.25); gl=mat(0x86a6ae,0x6d8c95,.08,.1,2,.1,.1); HR=mat(0x18191b,None,.45,0,5,.05,0)
    with at((x,y,.155)):
        prof([(-1.15,0),(-1.15,.22),(0,.24),(run,rise+.24),(run+1.6,rise+.24),(run+1.6,rise-.75),(run+.1,rise-.75),(.95,-.0)],w,BS,bev=.02)
        for e in(-1,1):
            prof([(-.95,.22),(-1.05,.95),(-.95,1.12),(.05,1.16),(run,rise+1.14),(run+1.5,rise+1.14),(run+1.5,rise+.24),(run,rise+.24),(0,.24)],.05,gl,(e*(w/2-.09),0,0),.008)
            tube(smooth([(e*(w/2-.09),-.9,.42),(e*(w/2-.09),-1.12,.66),(e*(w/2-.09),-1.10,.98),(e*(w/2-.09),-.88,1.17),(e*(w/2-.09),.10,1.20),(e*(w/2-.09),run*.5,rise*.5+1.19),(e*(w/2-.09),run,rise+1.18),(e*(w/2-.09),run+1.5,rise+1.18)],5),.045,HR,8)
            box((.16,1.2,.10),(e*(w/2-.09),-.5,.27),BS,None,.02); prof([(0,.24),(run,rise+.24),(run,rise+.36),(0,.36)],.19,BS,(e*(w/2-.09),0,0),.01)
            prof([(.6,.10),(run,rise-.20),(run,rise-.32),(.9,.0)],.02,mat(0xd8262c,None,.4,0,4,.2,.2),(e*(w/2+.006),0,0),0)
        n=20
        for i in range(n):
            yy=(i+.5)*run/n; z=(i+.5)*rise/n+.27; box((w-.36,run/n+.02,.05),(0,yy,z),GRY,None,.004); box((w-.36,.035,rise/n+.03),(0,yy-run/n/2,z-rise/n/2),STEEL,None,.002); box((w-.36,.035,.008),(0,yy-run/n/2+.02,z+.028),YEL,None,0)
            for k in range(13): box((.012,run/n*.8,.012),(-w/2+.25+k*(w-.5)/12,yy,z+.028),STEEL,None,0)
        box((w-.3,1.05,.03),(0,-.6,.245),STEEL,None,.004); box((w-.36,.10,.006),(0,-.12,.265),YEL,None,0)
        for e in(-1,1): cyl(.05,2.75,(e*(w/2+.02),-1.0,1.37),STEEL,seg=14)
        box((w+.5,.14,.60),(0,-1.0,2.62),mat(0x1a4e9c,None,.35,0,4,.1,.2),None,.02); quad(w+.4,.52,(0,-1.078,2.62),pic(sign([('ORTIGAS STATION',.50),('ESCALATOR',.28)],w+.4,.52,'#1a4e9c',['#ffffff','#ffe23a'],'#ffffff'),.35,.15))
def build(full=1):
    reset(); std(); globals().update({k:v for k,v in vars(parts).items() if k.isupper()}); random.seed(1); C=mat(0xa9a7a0,0x86837a,.85,0,1.6,.5,.65)
    with grp('gnd'):
        P=pave(); TC=mat(0xd2a626,0xa8801a,.8,0,6,.0,0)
        for j in range(-8,16):
            for i in range(3): box((.998,.998,.20),(-1.0+i,j+.5,.06+rnd.uniform(-.012,.012)),P,(rnd.uniform(-.01,.01),rnd.uniform(-.01,.01),0),.012)
            box((.30,.99,.012),(-.98,j+.5,.168),TC,None,.003); [cyl(.016,.008,(-1.08+a*.066,j+.1+b*.2,.177),TC,seg=6) for a in range(4) for b in range(5)]
            box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else BLK,(0,0,rnd.uniform(-.01,.01)),.025,2)
        box((.24,34,2.5),(-1.66,9,1.3),C,None,.0); 
        for i in range(12): box((.34,.42,2.75),(-1.66,-7+i*2.9,1.4),C,None,.02); box((.40,.50,.10),(-1.66,-7+i*2.9,2.82),C,None,.02)
        for i in range(11): 
            for k in range(8): box((.03,.03,.75),(-1.66,-6.55+i*2.9+k*.30,2.9),BLK,None,0)
            box((.04,2.5,.04),(-1.66,-5.55+i*2.9,3.15),BLK,None,0)
    with grp('road'):
        A=asphalt(); [box((3.0,4.0 if j<8 else 20,.1),(3.2+i*3.0,(-14+j*4) if j<8 else 30+(j-8)*20,-.09),A,None,0) for i in range(7) for j in range(12)]; box((.45,130,.012),(1.95,44,-.035),CON2,None,0)
        for x in(5.3,8.8,12.3): [box((.13,1.7,.006),(x,j*3.4,-.037),mat(0xd9d8d0,0x8a8a86,.8,0,8,0,0,0,.9),None,0) for j in range(-6,30)]
        for j in range(16,86): box((3.0,.99,.20),(.0,j+.5,.06),CON2,None,.01); box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else BLK,None,.02)
        for j in range(-4,34): prof([(-.30,-.04),(-.30,.10),(-.12,.38),(-.09,.82),(.09,.82),(.12,.38),(.30,.10),(.30,-.04)],2.0,mat(0xd9a520,0xb08018,.7,0,5,.5,.45,0,.6) if j%2 else CON,(12.4,j*2.05,0),.01,1,None,(0,0,math.pi/2))
        with at((-1.66,26.5,0)): box((.24,60,2.5),(0,30,1.3),C,None,0)
    with grp('col'): column(1.0,-2.3,.37,5.6)
    with grp('esc'): escalator(.50,.75)
    with grp('far'):
        for y in(11.2,): column(.95,y,.55,5.2)
        for y in(24,38,52,66): column(1.0,y,.7,6.2)
        with at((0,0,0)):      # the station deck over the road
            box((16,13,.6),(6.6,16.2,5.35),C,None,.03); box((16.2,.5,1.0),(6.6,9.8,5.7),mat(0x1a4e9c,0x163f7e,.4,0,3,0,.4),None,.03); quad(9.5,.86,(5.0,9.535,5.7),pic(sign([('MRT-3   ORTIGAS STATION',.66)],9.5,.86,'#1a4e9c',['#ffffff'],None,2000),.35,.15))
            box((15.6,12,.1),(6.6,16.2,9.3),TIN); [box((.22,.22,3.6),(-.9+i*3.0,10.2,7.6),STEEL) for i in range(6)]; box((15.4,.06,1.5),(6.6,10.1,7.4),GLS); [box((.06,.09,1.5),(-1+i*1.05,10.05,7.4),WHT,None,0) for i in range(15)]; sheet(17,14,mat(0x4d7a96,0x3d6078,.5,.2,2,0,.4),(6.6,16.2,9.75),(.05,0,0),.05,.3)
            box((9,90,.9),(8.5,68,6.6),C,None,.04); 
            for e in(4.1,12.9): box((.25,90,1.0),(e,68,7.5),C,None,.02)
        for i in range(13):
            with at((-3.6+rnd.uniform(-.5,.5),-6+i*4.4,0)): cyl(.13,3.6,(0,0,1.8),WOOD,.09,10); [ball(1.0,(rnd.uniform(-.9,.9),rnd.uniform(-1,1),4.0+rnd.uniform(-.7,.9)),mat((0x3f7a34,0x4f8a3a,0x2f6430)[k%3],0x23481f,.8,0,7,0,0,0,.9),(1,1,.8),14,10) for k in range(8)]
        for x,y,h,w,c in((-13,16,26,11,0x8fa6b4),(-15,34,38,13,0xb8b0a0),(-14,56,30,12,0x7f98a8),(-24,80,46,16,0xa8b4bc)):
            box((w,w,h),(x,y,h/2),mat(c,None,.4,0,1,0,.2),None,0); [box((w+.06,w+.06,1.5),(x,y,3+j*3.3),GLS,None,0) for j in range(int(h/3.3)-1)]
        car(7.0,12,0,0xd8dadc); car(3.7,21,0,0x8a1a1e); car(10.4,17,0,0x2b3440); car(7.1,29,0,0xc0a040); car(3.6,35,0,0xe8e8e4); car(10.5,33,0,0x55606a); car(15.5,14,0,0x7a8088)
    with grp('bus'), at((3.95,5.5,-.04)):
        G_=mat(0x1f7a4c,0x1a6640,.25,0,3,.25,.2); W_=mat(0xe8e8e2,None,.3,0,3,.3,.2); box((2.5,11,2.75),(0,5.5,1.75),W_,None,.16,3); box((2.52,10.9,.9),(0,5.5,.92),G_,None,.05,2); box((2.54,10.0,.95),(0,5.6,2.15),GLS,None,.03); 
        for e in(-1,1): [box((.05,.07,.95),(e*1.262,1.4+i*1.35,2.15),W_,None,0) for i in range(7)]; [cyl(.50,.3,(e*1.12,yy,.52),RUB,seg=30,rot=(0,math.pi/2,0),bev=.04) for yy in(2.0,8.6)]; [cyl(.27,.32,(e*1.13,yy,.52),CHR,seg=18,rot=(0,math.pi/2,0)) for yy in(2.0,8.6)]; box((.34,.05,.18),(e*.86,-.02,.78),mat(0xf4f6f2,None,.05,0,2,0,0,.4),None,.02); box((.09,.3,.42),(e*1.42,-.2,2.3),BLK,None,.03,2); tube([(e*1.2,.05,2.7),(e*1.42,-.18,2.6)],.02,BLK,6)
        box((2.24,.06,1.35),(0,.0,2.02),GLS,None,.05,2); box((2.1,.06,.34),(0,-.01,2.90),BLK,None,.03); quad(1.9,.27,(0,-.045,2.90),pic(sign([('EDSA CAROUSEL',.72)],1.9,.27,'#101010',['#ff9a1a']),.4,.0)); box((2.45,.12,.3),(0,-.03,.50),BLK,None,.03); quad(.42,.16,(0,-.10,.52),pic(sign([('NAB 789',.74)],.42,.16,'#f4f4f0',['#111111'],px=400),.5,.2)); tube([(-.7,-.05,1.45),(.1,-.06,1.7)],.012,BLK,5)
    with grp('far'):
        for j in range(-26,-8): box((3.0,.99,.20),(0,j+.5,.06),CON2,None,.01); box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else BLK,None,.02)
        box((.24,18,2.5),(-1.66,-17,1.3),C,None,0); box((12,60,.1),(-7.9,10,-.06),mat(0x6f8a52,0x55703e,.95,0,1.2,0,0),None,0)
        for i in range(7): [box((3.0,8,.1),(3.2+i*3.0,-20-j*8,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for j in range(2)]
CAM=((.05,-9.6,3.6),(.05,-.4,1.15))
if __name__=='__main__':
    build(); light(48,54); cam(*(CAM if len(sys.argv)<3 else eval(sys.argv[2]))); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=16; s.cycles.use_denoising=True; s.cycles.max_bounces=4; s.render.resolution_x=540; s.render.resolution_y=960; s.view_settings.view_transform='AgX'; s.render.filepath=HERE+'/'+sys.argv[1]; print({k:(len(v),sum(len(o.data.polygons) for o in v)) for k,v in G.items()}); bpy.ops.render.render(write_still=True)
