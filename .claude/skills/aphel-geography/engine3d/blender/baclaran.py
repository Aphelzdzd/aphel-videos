import street2; from street2 import *
def build():
    street2.init(6); globals().update({k:v for k,v in vars(street2).items() if k.isupper()}); base()
    SG=[([('DRY GOODS',.55),('WHOLESALE • RETAIL',.26)],'#d8262c',['#ffffff','#ffe23a'],'#a01018'),([('RTW',.6),('DAMIT • SHORTS',.26)],'#1e58b0',['#ffe23a','#ffffff'],'#123a80'),([('TSINELAS',.55),('LAHAT NG SIZE',.28)],'#1f8a46',['#ffffff','#ffe23a'],'#125a2c'),([('BAG • PITAKA',.5)],'#7a4a9a',['#ffffff'],'#58307a')]
    WL=[(0xd8b48a,0x7a5a3a),(0x9fc0c4,0x4a6a7a),(0xe0d8c8,0x7a7468),(0xc9a0a0,0x704848)]
    def row(ys,sd,f):
        y=ys
        for i in range(f): w=(5.2,6.0,4.6,5.6)[(i+sd)%4]; fl=(3,2,4,3)[(i+sd)%4]; shop(y,w,3.2*fl+.5,*WL[(i+sd)%4],SG[(i+sd)%4],(0,2,0,1)[(i+sd)%4],i*3+sd,fl); y+=w+.05
    with grp('bld'), at((-1.62,0,0)): row(-7.2,0,5)
    with grp('far'):
        with at((-1.62,0,0)): row(19.6,1,9); row(-29.5,1,4)
        with at((27,60,0),math.pi): row(-20,2,14)
        # LRT-1 runs over the middle of the road
        C=mat(0xa9a7a0,0x86837a,.85,0,1.2,.3,.6)
        for i in range(8): pillar(7.2,3+i*14,.85,6.6)
        box((8.2,140,1.0),(7.2,46,8.0),C,None,.05); [box((.25,140,1.1),(7.2+e*4,46,8.9),C,None,.02) for e in(-1,1)]
        with at((8.8,40,8.6)): box((2.6,42,3.3),(0,0,1.9),mat(0xe9e6dc,None,.35,0,2,0,.2),None,.2,3); box((2.64,41,1.0),(0,0,2.3),GLS,None,.0); box((2.66,41.6,.35),(0,0,1.2),mat(0xd2a01c,None,.4,0,2,0,0),None,0)
        car(3.7,22,0,0xd8dadc); car(3.8,31,0,0x8a1a1e); car(11.5,15,math.pi,0x2b3440); [box((3,130,.1),(21+i*3,44,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for i in range(2)]
        for i in range(7): stall(.95,16.5+i*2.1,-.1+math.pi/2*0,20+i,1.25,.9)
    with grp('jeep'), at((3.75,5.2,-.04)): jeep(route='BACLARAN • LRT',c2=0xe0a01a)
    with grp('prop'), at((0,0,.155)):
        stall(-1.02,-.7,.10,1,1.0,.95,1,0x1f6fb8); stall(1.02,.55,-.06,2,1.05,.95,1,0xc0302a); stall(-1.02,2.3,.05,3,1.0,.95,1,0x2f9a5a); stall(1.02,3.7,-.05,4,1.05,.95,1,0xe0b030); stall(-1.0,5.6,0,5,1.0,.95); stall(1.0,7.0,0,6,1.05,.95); stall(-1.0,9.2,0,7,1.0,.95); stall(1.0,10.6,0,8,1.05,.95)
        # a line of shirts right across the way, at head height
        tube([(-1.05,.15,2.02),(-.3,.12,1.955),(.3,.1,1.95),(1.05,.05,2.02)],.007,WIRE,5); [shirt(-.52+i*.27,.13-.02*i,1.965+.05*abs(i-2)/2,c,.10*(i-2),.82,'') for i,c in enumerate((0xf0c22a,0x2a7ac8,0xf2efe6,0x3aa050,0xf08ab0))]
        with at((1.15,-2.5,0)): 
            box((.75,.7,.5),(0,0,.3),mat(0xc79a5b,0xa87c40,.9,0,3,0,0),None,.01); box((.6,.5,.35),(-.02,.03,.73),mat(0xc79a5b,0xa87c40,.9,0,3,0,0),(0,0,.2),.01); [ball(.09,(-.25+i*.16,-.05+.1*(i%2),.95),mat((0xd23a2a,0x2a7ac8,0xf0c22a,0x3aa050)[i],None,.6,0,4,0,0),(1.4,.8,.5)) for i in range(4)]
        stool(-1.15,-2.3,0x2a6bc6); stool(.95,-3.5,0xc62a2a)
        pole(1.35,12.6,8.6,1,5,1)
    with grp('wire'): wires((1.35,12.6,8.6),(1.3,34,8.6),10,3); wires((1.35,12.6,8.6),(1.3,-20,8.6),12,8)
CAM=((-.05,-7.9,2.7),(.0,-.2,1.05))
