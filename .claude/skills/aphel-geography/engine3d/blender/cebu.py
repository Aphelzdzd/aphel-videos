import street2; from street2 import *
def build():
    street2.init(4); globals().update({k:v for k,v in vars(street2).items() if k.isupper()}); base(curb=(CON,CON2))
    L=mat(0xe6e0cf,0xbcb49e,.85,0,1.6,.6,.6)
    with grp('bld'):
        box((.24,30,1.05),(-1.68,7,.68),L,None,.02); [box((.40,.40,2.3),(-1.68,-7+i*3,1.3),L,None,.03) for i in range(11)]; [box((.5,.5,.12),(-1.68,-7+i*3,2.5),L,None,.03) for i in range(11)]
        for i in range(10): [cyl(.013,1.15,(-1.68,-6.7+i*3+k*.2,1.75),BLK,seg=6) for k in range(13)]; [box((.03,2.6,.035),(-1.68,-5.5+i*3,z),BLK,None,0) for z in(1.3,2.25)]
        for i in range(8): tree(-3.6+rnd.uniform(-.5,.4),-6+i*4,3.6,1.05)
    with grp('far'):
        for i in range(12): tree(-4+rnd.uniform(-.6,.6),24+i*6,4,1.2)
        with at((-1.68,24,0)): box((.24,90,1.05),(0,42,.68),L,None,.02)
        G_=mat(0x6f8a52,0x55703e,.95,0,1.2,0,0); box((16,60,.1),(-9.9,10,-.06),G_,None,0); box((1.6,120,.34),(10.4,44,.08),CON2,None,.02); 
        for i in range(12): cyl(.07,7,(10.4,4+i*10,3.6),STEEL,.05,10); [tube([(10.4,4+i*10,7),(10.4+e*.8,4+i*10,7.3),(10.4+e*1.6,4+i*10,7.2)],.035,STEEL,6) for e in(-1,1)]; ball(.8,(10.4,9+i*10,.9),mat(0x3f7a34,0x23481f,.8,0,7,0,0,0,.9),(.8,1.6,.8),12,8)
        [box((3,120,.1),(12.7+i*3,44,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for i in range(3)]
        # the Capitol with its dome closes the view
        W_=mat(0xf0ead8,0xd6ceb8,.8,0,.6,0,.2)
        with at((3.5,112,0)):
            box((60,14,11),(0,7,5.5),W_,None,.1); box((17,17,13),(0,6,6.5),W_,None,.1); cyl(5.4,4.5,(0,6,15),W_,seg=36); ball(5.5,(0,6,17),mat(0xb9c4bd,0x93a59b,.5,0,.5,0,.3),(1,1,.95),36,20); cyl(.9,2.6,(0,6,23),W_,.7,16); ball(.95,(0,6,24.4),W_)
            [cyl(.65,9,(-6+i*2.4,-2.9,5.6),W_,.55,18) for i in range(6)]; [box((1.6,.1,2.4),(-27+i*3.4,-.05,z),GLS,None,0) for i in range(17) for z in(3.2,7.6) if abs(-27+i*3.4)>9.5]
        for x,y,h,w,c in((-15,44,20,11,0xb8b0a0),(24,60,22,12,0x9fb0ba),(25,30,16,11,0xd0c4a8)): tower(x,y,h,w,c)
        car(4.0,17,0,0xd8dadc); car(7.2,24,0,0x8a1a1e); car(3.8,33,0,0x2b3440); car(7.1,42,0,0xe8e8e4)
        with at((7.1,8,-.04)): jeep(route='CAPITOL • COLON',c2=0x1f8a4a)
        for i,(x,y,h) in enumerate(((1.25,20,8.8),(1.25,34,8.8),(1.25,50,8.8))): pole(x,y,h,i%2,i+11,1)
    CO=(0xb81e22,0x1f56a8,0x1b1c20,0xe8e8e4,0x2c8a5a,0xd87a1a,0x6a6e74,0xb81e22)
    with grp('prop'), at((0,0,.155)):
        for i in range(13): moto(.52+rnd.uniform(-.05,.05),-3.1+i*.86,1.98+rnd.uniform(-.07,.07),CO[i%8],0x17181b,rnd.uniform(.08,.13))
        with at((-1.36,1.9,0)): box((.05,.05,2.1),(0,0,1.05),STEEL); quad(.58,.66,(0,-.035,1.9),pic(sign([('NO',.26),('PARKING',.26),('SA SIDEWALK',.2)],.58,.66,'#f6f4ee',['#c01818'],'#c01818',500),.5,.3)); box((.6,.02,.68),(0,-.015,1.9),STEEL)
        pole(1.28,-5.4,8.6,1,5,1); potted(-1.35,4.3,.9,3)
    with grp('wire'): wires((1.28,-5.4,8.6),(1.25,20,8.8),12,3); wires((1.28,-5.4,8.6),(1.2,-22,8.6),10,8); wires((1.25,20,8.8),(1.25,34,8.8),9,4)
CAM=((-.35,-8.6,3.0),(-.05,-.2,1.0))
