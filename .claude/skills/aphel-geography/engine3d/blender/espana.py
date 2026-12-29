import sys,parts; from parts import *
def build():
    reset(); std(); globals().update({k:v for k,v in vars(parts).items() if k.isupper()}); random.seed(1)
    with grp('gnd'):       # sidewalk near the camera, kerb, gutter
        P=pave(); 
        for j in range(-8,16):
            for i in range(3): dz=(rnd.uniform(-.012,.012) if rnd.random()<.7 else rnd.uniform(-.03,.03)); box((.998,.998,.20),(-1.0+i,j+.5,.06+dz),P,(rnd.uniform(-.012,.012),rnd.uniform(-.012,.012),0),.012)
        for j in range(-8,16): box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else mat(0xc9c5ba,0x8b877d,.85,0,3,.6,.5),(0,0,rnd.uniform(-.01,.01)),.025,2)
    with grp('road'):
        A=asphalt(); [box((3.0,4.0 if j<8 else 20,.1),(3.2+i*3.0,(-14+j*4) if j<8 else 30+(j-8)*20,-.09),A,None,0) for i in range(4) for j in range(12)]; box((.45,130,.012),(1.95,44,-.035),CON2,None,0)
        for j in range(-6,30): box((.13,1.7,.006),(5.4,j*3.4,-.037),mat(0xd9d8d0,0x8a8a86,.8,0,8,0,0,0,.9),None,0)
        for j in range(16,86): box((3.0,.99,.20),(.0,j+.5,.06),CON2,None,.01)
        for j in range(16,86,1): box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else CON,None,.02)
        box((1.6,130,.34),(12.4,44,.08),CON2,None,.02); box((3,130,.24),(30,44,.05),CON2,None,.0); box((15.5,130,.1),(21,44,-.09),A,None,0)
        with at((2.5,1.0,-.036)): cyl(.32,.012,(0,0,0),STEEL,seg=26)
    SG=[([('SARI-SARI STORE',.55),('LOAD • YELO • KAPE',.28)],'#d8262c',['#ffffff','#ffe23a'],'#a01018'),([('PHOTOCOPY',.52),('PRINT • THESIS • ID',.30)],'#1e58b0',['#ffe23a','#ffffff'],'#123a80'),([('KARINDERYA',.55),('LUTONG BAHAY',.30)],'#1f8a46',['#ffffff','#ffe23a'],'#125a2c'),([('BEDSPACE',.52),('MALAPIT SA CAMPUS',.28)],'#f2c21a',['#b01414','#222222'],'#e09a10'),([('BARBERO',.6)],'#f4f2ea',['#c0202a'],'#d8d4c8'),([('MILK TEA',.58),('BUY 1 TAKE 1',.26)],'#7a4a9a',['#ffffff','#ffe23a'],'#58307a')]
    WL=[(0xcfc3a4,0x8a4a3a),(0x9fc0c4,0x4a6a7a),(0xd8b48a,0x7a5a3a),(0xc4cfa8,0x5a7048),(0xe0d8c8,0x7a7468),(0xc9a0a0,0x704848)]
    def row(ys,sd,f):
        y=ys
        for i in range(f): w=(5.2,6.0,4.6,5.6,4.8,6.4)[(i+sd)%6]; fl=(2,3,2,4,3,2)[(i+sd)%6]; shop(y,w,3.2*fl+.5,*WL[(i+sd)%6],SG[(i+sd)%6],(0,1,0,2,1,0)[(i+sd)%6],i*3+sd,fl); y+=w+.05
    with grp('bld'), at((-1.62,0,0)): row(-7.2,0,5)
    with grp('far'):
        with at((-1.62,0,0)): row(19.6,5,11)
        with at((31.6,60,0),math.pi): row(-20,2,14)
    PO=[(.42,-1.15,8.8),(-.62,3.4,8.4),(.75,9.2,8.8),(-.35,16.5,8.6),(.6,26,8.8),(.6,38,8.8),(.6,52,8.8),(.6,70,8.8)]
    with grp('prop'), at((0,0,.155)):
        for i,(x,y,h) in enumerate(PO[:4]): pole(x,y,h,i%2==0,i+3,1,(.0,.03,-.02,.02)[i])
        moto(-.95,-.35,2.62,0xb81e22); moto(1.02,2.0,2.2,0x1f56a8); moto(1.05,4.6,2.35,0x1b1c20,0x24262b); moto(-.95,5.6,2.75,0x2c8a5a)
        cart(.75,6.9,-.25); potted(-1.35,1.05,1,3); potted(-1.32,1.55,.8,4); potted(-1.36,-4.4,1.05,5); cone(.10,3.0); stool(-1.2,2.4,0xd8d4c8)
        with at((1.36,-2.6,0)): box((.05,.05,2.0),(0,0,1.0),STEEL); quad(.5,.62,(0,-.035,1.8),pic(sign([('BAWAL',.30),('PUMARADA',.24),('DITO',.24)],.5,.62,'#f6f4ee',['#c01818'],'#c01818',500),.5,.45)); box((.52,.02,.64),(0,-.015,1.8),STEEL)
    with grp('far'):
        for i,(x,y,h) in enumerate(PO[4:]): pole(x,y,h,i%2,i+11,1)
        car(6.9,14,0,0xd8dadc); car(3.7,24,0,0x8a1a1e); car(7.1,31,0,0x2b3440); car(3.6,41,0,0xe8e8e4); car(10,20,0,0x55606a); car(10.2,45,0,0xc0a040); car(17,10,math.pi,0x7a8088); car(20.5,24,math.pi,0xd8dadc)
        for i in range(9): cyl(.10,2.6,(12.4,6+i*9,1.5),WOOD,.07,8); [ball(1.05,(12.4+rnd.uniform(-.7,.7),6+i*9+rnd.uniform(-.7,.7),3.1+rnd.uniform(-.4,.7)),mat((0x3f7a34,0x4f8a3a,0x2f6430)[k%3],0x23481f,.8,0,7,0,0,0,.9),(1,1,.8),14,10) for k in range(7)]
    with grp('jeep'), at((3.75,3.2,-.04)): jeep()
    with grp('wire'):
        for i in range(7): wires(PO[i],PO[i+1],18 if i<4 else 9,i+2)
        wires((.42,-1.15,8.8),(.2,-14,8.6),18,40)
        for i,(p,b) in enumerate((((.42,-1.15,6.5),(-1.6,-3,5.9)),((-.62,3.4,6.2),(-1.6,6,5.2)),((.75,9.2,6.4),(-1.6,12,6.2)),((.42,-1.15,6.2),(13,-1,7)),((.75,9.2,6.4),(12.4,14,6.8)))): drop(p,b,i,5)
    with grp('far'):          # what the diving camera sees behind the start
        for j in range(-26,-8): box((3.0,.99,.20),(0,j+.5,.06),CON2,None,.01); box((.20,.985,.24),(1.61,j+.5,.05),YEL if j%2 else CON,None,.02)
        with at((-1.62,0,0)): row(-29.5,1,4)
        for i in range(4): [box((3.0,8,.1),(3.2+i*3.0,-20-j*8,-.09),mat(0x55565a,0x3d3e40,.9,0,1.5,0,0),None,0) for j in range(2)]
CAM=((.12,-9.3,3.55),(.12,-.2,1.0))
if __name__=='__main__':
    build(); light(); cam(*(CAM if len(sys.argv)<3 else eval(sys.argv[2]))); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=20; s.cycles.use_denoising=True; s.cycles.max_bounces=4; s.render.resolution_x=540; s.render.resolution_y=960; s.view_settings.view_transform='AgX'; s.render.filepath=HERE+'/out/esp.png' if len(sys.argv)<2 else sys.argv[1]; print({k:(len(v),sum(len(o.data.polygons) for o in v)) for k,v in G.items()}); bpy.ops.render.render(write_still=True)
