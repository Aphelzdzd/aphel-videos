# shared pieces for the three newer streets
import sys,parts; from parts import *
def base(pv=None,curb=None,left=True):
    P=pv or pave()
    with grp('gnd'):
        for j in range(-8,16):
            for i in range(3): box((.998,.998,.20),(-1.0+i,j+.5,.06+rnd.uniform(-.012,.012)),P,(rnd.uniform(-.01,.01),rnd.uniform(-.01,.01),0),.012)
            box((.20,.985,.24),(1.61,j+.5,.05),(curb or (CON,YEL))[j%2],(0,0,rnd.uniform(-.01,.01)),.025,2)
    with grp('road'):
        A=asphalt(); [box((3.0,4.0 if j<8 else 20,.1),(3.2+i*3.0,(-14+j*4) if j<8 else 30+(j-8)*20,-.09),A,None,0) for i in range(6) for j in range(12)]; box((.45,130,.012),(1.95,44,-.035),CON2,None,0)
        for x in(5.3,8.8): [box((.13,1.7,.006),(x,j*3.4,-.037),mat(0xd9d8d0,0x8a8a86,.8,0,8,0,0,0,.9),None,0) for j in range(-6,30)]
        for j in range(16,86): box((3.0,.99,.20),(.0,j+.5,.06),CON2,None,.01); box((.20,.985,.24),(1.61,j+.5,.05),(curb or (CON,YEL))[j%2],None,.02)
    with grp('far'):
        for j in range(-26,-8): box((3.0,.99,.20),(0,j+.5,.06),CON2,None,.01); box((.20,.985,.24),(1.61,j+.5,.05),(curb or (CON,YEL))[j%2],None,.02)
        for i in range(6): [box((3.0,8,.1),(3.2+i*3.0,-20-j*8,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for j in range(2)]
def tree(x,y,h=4,s=1,n=9):
    with at((x,y,0),0,s): cyl(.14,h,(0,0,h/2),WOOD,.09,10); [ball(1.0,(rnd.uniform(-1,1),rnd.uniform(-1,1),h+.3+rnd.uniform(-.7,.9)),mat((0x3f7a34,0x4f8a3a,0x2f6430)[k%3],0x23481f,.8,0,7,0,0,0,.9),(1,1,.8),14,10) for k in range(n)]
def tower(x,y,h,w,c): box((w,w,h),(x,y,h/2),mat(c,None,.4,0,1,0,.2),None,0); [box((w+.06,w+.06,1.5),(x,y,3+j*3.3),GLS,None,0) for j in range(int(h/3.3)-1)]
def shirt(x,y,z,c,rz=0,s=1,k=0):     # a T-shirt on a hanger, top of hook at z
    M=mat(c,None,.85,0,5,0,0,0,.4)
    with at((x,y,z),rz,s):
        o=[(-.20,-.13),(-.33,-.24),(-.27,-.33),(-.19,-.27),(-.19,-.78),(.19,-.78),(.19,-.27),(.27,-.33),(.33,-.24),(.20,-.13),(.07,-.10),(0,-.135),(-.07,-.10)]
        prof([(a,b) for a,b in o],.035,M,(0,0,0),.008,1,None,(0,0,math.pi/2)); tube([(0,0,-.10),(0,0,-.03),(.02,0,.0),(.0,0,.02)],.004,CHR,4)
        if k: quad(.20,.20,(0,-.020,-.34),pic(sign([(k,.42)],.2,.2,'#%06x'%c,['#ffffff'],None,220),.8,.05))
def stall(x,y,rz=0,seed=1,w=1.7,d=.95,rack=1,cv=0x1f6fb8):    # ukay / clothes stall, front to -y
    r=random.Random(seed); C=(0xd23a2a,0xf0c22a,0x2a7ac8,0x3aa050,0xf2efe6,0xe07a28,0x7a3a9a,0xf08ab0,0x20242c,0x35b5b0)
    with at((x,y,0),rz):
        box((w,d,.04),(0,0,.74),WOOD,None,.006); [cyl(.018,.74,(e*(w/2-.06),f*(d/2-.06),.37),STEEL,seg=8) for e in(-1,1) for f in(-1,1)]
        T=mat(cv,None,.7,0,3,.4,.2); sheet(w,.62,T,(0,-d/2-.01,.44),(math.pi/2,0,0),.010,.21)
        for i in range(6):
            for j in range(3):
                X=-w/2+.17+i*(w-.34)/5; Y=-d/2+.17+j*(d-.34)/2; n=r.randint(2,6)
                for q in range(n): box((.23,.25,.028),(X+r.uniform(-.012,.012),Y+r.uniform(-.012,.012),.775+q*.031),mat(r.choice(C),None,.9,0,5,0,0,0,.35),(0,0,r.uniform(-.08,.08)),.010,2)
        [cyl(.018,2.35,(e*(w/2-.02),f*(d/2-.02),1.18),STEEL,seg=8) for e in(-1,1) for f in(-1,1)]
        if rack:
            for f in(-1,1): tube([(-w/2,f*(d/2-.02),2.02),(w/2,f*(d/2-.02),2.02)],.013,CHR,8)
            for i in range(7): shirt(-w/2+.16+i*(w-.32)/6,-d/2+.02,2.02,r.choice(C),r.uniform(.5,1.0),.86)
            shirt(0,-d/2-.05,2.03,r.choice(C[:4]),0,.95,('SALE','₱100','PILIPINAS')[seed%3])
        sheet(w+.35,d+.75,mat(r.choice((0x2a6ab8,0xd2502a,0x2f9a5a,0xe0b030)),None,.6,0,2,0,.5),(0,-.05,2.42),(.13,0,0),.015,.42,sag=.05)
        quad(.62,.24,(-.3,-d/2-.03,1.02),pic(sign([(r.choice(('3 FOR ₱100','₱50 LANG','BAGSAK PRESYO')),.6)],.62,.24,'#fff04a',['#d01616'],'#d01616',420),.6,.1))
def pillar(x,y,r=.9,h=7): cyl(r,h,(x,y,h/2),mat(0xa9a7a0,0x86837a,.85,0,1.2,.5,.65),seg=36); box((1.4,5.4,1.1),(x,y,h+.3),mat(0xa9a7a0,0x86837a,.85,0,1.2,.2,.5),(0,0,math.pi/2),.08)
def init(sd): reset(); std(); globals().update({k:v for k,v in vars(parts).items() if k.isupper()}); random.seed(sd)
