import street2; from street2 import *
def build():
    street2.init(9); globals().update({k:v for k,v in vars(street2).items() if k.isupper()}); base(curb=(YEL,BLK))
    C=mat(0xa9a7a0,0x86837a,.85,0,1.6,.5,.65); GR=mat(0x4f8a3a,0x2f6430,.9,0,8,0,0,0,.9)
    with grp('bld'):
        box((.26,34,2.7),(-.90,9,1.4),mat(0xc9c2b0,0x9a9382,.88,0,1.2,.7,.75),None,0); [box((.40,.5,3.0),(-.98,-7+i*3.4,1.5),C,None,.02) for i in range(10)]
        for i in range(60): ball(rnd.uniform(.18,.34),(-.80+rnd.uniform(-.08,.06),-7+i*.5,2.8+rnd.uniform(-.35,.25)),GR,(.7,1.2,.8),10,7)
        for i in range(6): tree(-3.0,-6+i*5,4,1.1)
    with grp('far'):
        box((.26,70,2.7),(-.90,61,1.4),mat(0xc9c2b0,0x9a9382,.88,0,1.2,.7,.75),None,0); box((12,130,.1),(-7.9,40,-.06),mat(0x6f8a52,0x55703e,.95,0,1.2,0,0),None,0)
        for x,y,h,w,c in((-13,14,30,11,0x8fa6b4),(-15,32,44,13,0xb8b0a0),(-14,54,36,12,0x7f98a8),(-22,80,60,16,0xa8b4bc),(33,24,40,14,0xb4a898),(34,52,55,15,0x8aa0b0),(32,84,46,14,0xc4b8a4)): tower(x,y,h,w,c)
        for i in range(8): pillar(16.5,4+i*13,.95,6.4)      # MRT-3 in the middle of EDSA
        box((8.6,140,1.0),(16.5,46,7.8),C,None,.05); [box((.25,140,1.1),(16.5+e*4.2,46,8.7),C,None,.02) for e in(-1,1)]
        with at((14.9,34,8.4)): box((2.6,46,3.3),(0,0,1.9),mat(0xe9e6dc,None,.35,0,2,0,.2),None,.2,3); box((2.64,45,1.0),(0,0,2.3),GLS,None,0); box((2.66,45.6,.35),(0,0,1.2),mat(0x1a4e9c,None,.4,0,2,0,0),None,0)
        [box((3,130,.1),(21+i*3,44,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for i in range(4)]
        for j in range(-4,34): prof([(-.30,-.04),(-.30,.10),(-.12,.38),(-.09,.82),(.09,.82),(.12,.38),(.30,.10),(.30,-.04)],2.0,YEL if j%2 else CON,(12.4,j*2.05,0),.01,1,None,(0,0,math.pi/2))
        car(3.8,16,0,0xd8dadc); car(7.1,20,0,0x8a1a1e); car(10.4,15,0,0x2b3440); car(3.7,27,0,0xc0a040); car(7.0,33,0,0xe8e8e4); car(10.5,30,0,0x55606a)
        # footbridge over the road
        with at((0,40,0)): box((26,2.6,.35),(11,0,6.0),C,None,.02); [box((26,.06,1.1),(11,e*1.27,6.75),mat(0x2f8a9a,None,.5,0,2,0,.4),None,0) for e in(-1,1)]; box((26.4,3,.12),(11,0,8.7),RUST)
        for i in range(3): pole(.35+.2*(i%2),20+i*9,8.8,i%2,i+11,1)
    PO=[(.40,-.35,8.8),(.25,4.6,8.6),(.55,9.8,8.8),(.1,15,8.6)]
    with grp('prop'), at((0,0,.155)):
        for i,(x,y,h) in enumerate(PO): pole(x,y,h,i%2==0,i+7,1,(.0,.02,-.02,.02)[i])
        with at((1.25,1.6,0)): cyl(.035,2.7,(0,0,1.35),STEEL,seg=12); box((.62,.03,.62),(0,-.05,2.45),mat(0x1a4ea8,None,.4,0,2,0,.1),None,.02); quad(.60,.60,(0,-.07,2.45),pic(sign([('EDSA',.42),('MAKATI',.24)],.6,.6,'#1a4ea8',['#ffffff'],'#ffffff',420),.4,.15))
        tube([(.40,-.35,5.2),(1.0,-.6,1.2),(1.45,-.8,.02)],.012,STEEL,6)                    # stay wire
        box((.62,.5,1.05),(-.42,7.6,.53),mat(0x7f9a86,0x5a7a62,.6,.1,3,.5,.6),None,.02); trash(1.15,3.3,3); cone(1.15,-2.6)
        P=mat(0x8a8478,0x6a655a,.95,0,3,0,0); [box((rnd.uniform(.2,.45),rnd.uniform(.2,.4),.07),(rnd.uniform(.9,1.3),rnd.uniform(.4,1.3),.03),P,(rnd.uniform(-.2,.2),rnd.uniform(-.2,.2),rnd.random()*3),.01) for _ in range(6)]
    with grp('wire'):
        L=PO+[(.25,20,8.8),(-.1,29,8.8),(.25,38,8.8)]; [wires(L[i],L[i+1],16 if i<3 else 9,i+2) for i in range(6)]; wires(PO[0],(.3,-16,8.6),16,40)
CAM=((-.15,-8.4,3.0),(-.02,-.2,1.05))
