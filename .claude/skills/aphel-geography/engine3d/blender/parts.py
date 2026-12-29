from kit3 import *
def std():
    global CON,CON2,BLK,YEL,TIN,RUST,RUB,CHR,DK,WOOD,GLS,WHT,WIRE,GRY,STEEL
    CON=mat(0x9d9a92,0x7f7b72,.9,0,2.5,.5,.5); CON2=mat(0x8b877d,0x6c675d,.92,0,3,.6,.6); BLK=mat(0x24252a,None,.8,0,4,.4,.2); YEL=mat(0xd9a520,0xb08018,.7,0,5,.5,.45,0,.6); TIN=mat(0xa7adb1,0x7c8084,.45,.3,3,.2,.5); RUST=mat(0x8f8a84,0x7a3f1f,.8,.1,1.6,.3,.7,0,.9)
    RUB=mat(0x1b1b1d,0x2b2926,.85,0,9,.2,0); CHR=mat(0xc9ced4,0x9aa0a8,.22,.85,6,.1,.1); DK=mat(0x121316,None,.6,0,5,.1,.1); WOOD=mat(0x7d5836,0x553a22,.8,0,4,.4,.4); GLS=mat(0x26323c,0x37464f,.08,.1,1.5,.1,.15); WHT=mat(0xd9d6cc,0xb5b0a2,.7,0,2,.5,.55); WIRE=mat(0x17171a,None,.7,0,3,0,0); GRY=mat(0x6b6f74,0x53565a,.6,.2,4,.3,.4); STEEL=mat(0x878d93,0x64696f,.4,.6,5,.3,.3)
def pole(x,y,h=8.6,trafo=1,seed=1,paint=1,lean=0):
    r=random.Random(seed)
    with at((x,y,0),r.uniform(-.2,.2),1,0,lean):
        cyl(.165,h,(0,0,h/2),CON,.105,24)
        if paint:
            for i in range(6): cyl(.168-.0012*i,.2,(0,0,.18+i*.2),BLK if i%2 else YEL,.167-.0012*i,24)
        for i in range(9): z=2.6+i*.42; cyl(.012,.34,(0,0,z),STEEL,seg=6,rot=(0,math.pi/2,.2 if i%2 else 1.5))
        for z,w in((h-.45,2.3),(h-1.25,1.9)):
            box((w,.10,.12),(0,-.16,z),WOOD); 
            for e in(-1,1): tube([(e*w*.33,-.16,z-.04),(e*.05,-.13,z-.62)],.018,STEEL,5)
            for i in range(4): u=(i/3-.5)*w*.9; cyl(.045,.12,(u,-.16,z+.12),mat(0x7a4230,None,.25,0,3,0,.1),.03,10); ball(.035,(u,-.16,z+.2),mat(0xd9ddd8,None,.2,0,3,0,.1),u=10,v=8)
        if trafo:
            with at((.40,-.10,h-2.55)):
                cyl(.25,.82,(0,0,0),GRY,seg=26,bev=.03); cyl(.265,.05,(0,0,.40),GRY,seg=26); 
                for i in range(12): a=i*math.pi/6; box((.05,.012,.6),(math.cos(a)*.285,math.sin(a)*.285,-.03),GRY,(0,0,a),0)
                for e in(-1,1): cyl(.035,.24,(e*.11,0,.53),mat(0x7a4230,None,.25,0,3,0,.1),.02,10)
                box((.24,.06,.06),(-.25,0,.2),STEEL); box((.24,.06,.06),(-.25,0,-.2),STEEL)
        # meters, boxes, a thick cable bundle and coils left hanging
        for i in range(r.choice((2,3,4))):
            z=2.75+(i//2)*.42; xx=-.13+(i%2)*.26; box((.21,.13,.30),(xx,-.21,z),GRY,None,.02,2); cyl(.075,.09,(xx,-.29,z+.03),mat(0xbfd0d6,None,.1,0,3,0,.1),.065,16,(math.pi/2,0,0)); box((.09,.01,.05),(xx,-.281,z-.09),WHT)
        box((.42,.22,.62),(.02,-.24,1.95 if r.random()<.4 else 3.75),mat(0x8b9094,0x6c5a48,.6,.2,3,.2,.7),None,.015)
        for i in range(9): a=r.uniform(2.6,5.4); tube([(math.cos(a)*(.17+.0*i),math.sin(a)*.19,.05 if i<2 else 2.4+r.random()),(math.cos(a+.15)*.18,math.sin(a+.15)*.18,4.2),(math.cos(a-.1)*.15,math.sin(a-.1)*.17,h-1.4)],r.uniform(.009,.02),WIRE,5)
        for i in range(3):
            z=4.3+i*.55; X=r.uniform(-.25,.25); R=r.uniform(.24,.36)
            for j in range(5): tor(R+j*.013+r.uniform(-.01,.01),.010,(X,-.23-j*.016,z-R*.6),WIRE,(math.pi/2+r.uniform(-.12,.12),0,r.uniform(-.15,.15)),26,5)
            tube([(X,-.24,z-R*1.6),(X+.12,-.2,z-R*1.6-.4),(X+r.uniform(-.2,.2),-.24,z-R*1.6-.9)],.009,WIRE,5)
        for z,b in((1.62,.30),(4.05,.3),(5.4,.3)): cyl(.176-.007*z,.03,(0,0,z),STEEL,.176-.007*z,24)
        for i,(t,bg,fg) in enumerate(r.sample([('ROOM\nFOR RENT','#ffe94a','#c01818'),('BEDSPACE\nLADIES ONLY','#ffffff','#1a3fa0'),('WANTED:\nHELPER','#fff8dc','#111111'),('TUBERO\n24 HRS','#ffffff','#c01818'),('LOST:\nPAYONG','#ffffff','#111111')],3)):
            w,hh=.24,.30; im=Image.new('RGB',(260,325),bg); d=ImageDraw.Draw(im); d.multiline_text((130,120),t,font=font(40),fill=fg,anchor='mm',align='center')
            for j in range(4): d.line((40,205+j*24,220-j*20,205+j*24),fill='#777',width=6)
            quad(w,hh,(-.05+i*.05,-.172,1.52+i*.33),pic(im,.8,.4),(0,.08*(i-1),(i-1)*.25))
def wires(A,B,n=16,seed=2,sag=.55,off=0):    # from pole A to pole B (x,y,top)
    r=random.Random(seed)
    for i in range(n):
        lo=r.random(); za=A[2]-(.2+lo*2.4); zb=B[2]-(.2+lo*2.4)+r.uniform(-.2,.2); xa=A[0]+r.uniform(-.9,.9)*(1-lo*.7); xb=B[0]+r.uniform(-.9,.9)*(1-lo*.7); s=sag*r.uniform(.5,1.9)+lo*.35; L=[]
        for k in range(17): t=k/16; L.append((xa+(xb-xa)*t+.05*math.sin(t*9+i),A[1]+(B[1]-A[1])*t,za+(zb-za)*t-4*s*t*(1-t)))
        tube(L,r.choice((.008,.010,.013,.022)),WIRE,5)
def drop(a,b,seed=1,n=5):
    r=random.Random(seed)
    for i in range(n):
        s=r.uniform(.2,.7); tube([(a[0]+(b[0]-a[0])*t+r.uniform(-.01,.01),a[1]+(b[1]-a[1])*t+i*.05,a[2]+(b[2]-a[2])*t-4*s*t*(1-t)) for t in [k/12 for k in range(13)]],.009,WIRE,5)
def moto(x,y,rz,c,c2=0x17181b,lean=.10):    # small underbone, front to +y before turning
    with at((x,y,0),rz,1,0,lean):
        P=mat(c,None,.22,0,4,.15,.12); S=mat(c2,None,.55,0,6,.15,.1); R=.285
        for yy in(-.62,.62):
            tor(R-.045,.050,(0,yy,R),RUB,(0,math.pi/2,0),36,10); tor(R-.095,.016,(0,yy,R),CHR,(0,math.pi/2,0),30,6); cyl(.05,.13,(0,yy,R),CHR,seg=14,rot=(0,math.pi/2,0)); cyl(.10,.012,(.045,yy,R),STEEL,seg=20,rot=(0,math.pi/2,0))
            for i in range(12): a=i*math.pi/6; tube([(.02*(-1)**i,yy+math.cos(a)*.05,R+math.sin(a)*.05),(0,yy+math.cos(a+.2)*.19,R+math.sin(a+.2)*.19)],.0035,CHR,4)
        for e in(-1,1): tube([(e*.075,.63,R),(e*.075,.50,.62),(e*.06,.43,.86)],.020,CHR,8); tube([(e*.095,-.62,R),(e*.095,-.44,.66)],.022,CHR,8); tube([(e*.095,-.62,R),(e*.09,-.05,.34)],.020,S,6)
        prof([(.36,.60),(.62,.64),(.88,.50),(.90,.46),(.62,.58),(.38,.54)],.15,P,bev=.012)                                             # front fender
        prof([(.50,.98),(.56,.80),(.46,.50),(.22,.32),(-.04,.34),(-.02,.42),(.18,.46),(.33,.66),(.40,.98)],.36,P,bev=.035,taper=lambda y,z:1-.55*max(0,min(1,(z-.55)/.6)))   # leg shield
        prof([(.02,.50),(.10,.58),(-.18,.72),(-.62,.80),(-.92,.90),(-.98,.84),(-.72,.62),(-.40,.48)],.24,P,bev=.03,taper=lambda y,z:1 if y>-.5 else 1-.5*(-y-.5)/.5)
        prof([(.08,.66),(.10,.72),(-.20,.80),(-.55,.86),(-.86,.93),(-.90,.89),(-.55,.77),(-.18,.70)],.27,S,bev=.03,taper=lambda y,z:.75 if y>0 else 1)                       # seat
        prof([(.10,.50),(.16,.30),(-.10,.18),(-.36,.22),(-.38,.42),(-.1,.48)],.22,STEEL,bev=.02); cyl(.075,.26,(0,.02,.36),STEEL,seg=16,rot=(math.pi/2-.4,0,0)); cyl(.09,.27,(0,-.18,.30),STEEL,seg=18,rot=(0,math.pi/2,0))
        tube(smooth([(.10,.05,.26),(.15,-.10,.18),(.16,-.45,.22),(.17,-.62,.30)],4),.02,CHR,8); cyl(.045,.42,(.17,-.72,.35),CHR,.038,16,(math.pi/2+.18,0,0))
        prof([(.40,.96),(.58,.92),(.60,1.02),(.52,1.12),(.38,1.10)],.22,P,bev=.03); ball(.085,(0,.575,1.0),mat(0xe9eef0,None,.05,0,2,0,0,.15),(1.1,.5,.85)); 
        for e in(-1,1):
            tube(smooth([(e*.05,.44,1.10),(e*.18,.42,1.13),(e*.33,.33,1.10)],4),.013,S,8); cyl(.021,.13,(e*.33,.31,1.10),RUB,seg=10,rot=(.55,math.pi/2,0) if e>0 else (-.55,math.pi/2,0)); tube([(e*.24,.40,1.12),(e*.30,.42,1.30)],.006,S,5); ball(.062,(e*.32,.42,1.33),S,(1.15,.3,.8),12,8); ball(.028,(e*.13,.60,.93),mat(0xff9a20,None,.2,0,2,0,0,.1),u=10,v=7); box((.10,.09,.03),(e*.16,.05,.30),RUB)
        prof([(-.92,.80),(-.97,.86),(-1.0,.82),(-.95,.76)],.16,mat(0xc01818,None,.15,0,2,0,0,.1),bev=.01); quad(.20,.13,(0,-.985,.68),pic(sign([('123 ABC',.7)],.2,.13,'#f4f4f0',['#1a7a3a'],px=300),.5,.2),(.25,0,0)); tube([(0,-.1,.2),(-.22,-.02,.0)],.013,STEEL,6)
        with at((0,-.93,1.06)): box((.40,.34,.30),(0,0,0),S,None,.04,3); box((.41,.35,.02),(0,0,.05),STEEL,None,.004)
def cart(x,y,rz=0):         # street food cart with an umbrella and stools
    with at((x,y,0),rz):
        A=mat(0x2f78b8,0x25609a,.5,0,4,.5,.4); box((1.25,.72,.55),(0,0,.80),A,None,.02,2); box((1.36,.82,.05),(0,0,1.10),TIN,None,.01)
        for e in(-1,1):
            tor(.25,.028,(e*.66,.05,.28),RUB,(0,math.pi/2,0),28,8); [tube([(e*.66,.05,.28),(e*.66,.05+math.cos(a)*.24,.28+math.sin(a)*.24)],.005,CHR,4) for a in [i*math.pi/5 for i in range(10)]]; tube([(e*.52,-.30,.02),(e*.52,-.30,.54)],.02,STEEL,6); [cyl(.016,1.1,(e*.6,yy,1.62),STEEL,seg=8) for yy in(-.33,.33)]
        quad(1.2,.42,(0,-.37,.80),pic(sign([('FISHBALL',.5),('KIKIAM • KWEK-KWEK',.28)],1.2,.42,'#ffd91a',['#d01616','#13307a'],'#d01616'),.5,.35)); box((1.0,.5,.02),(0,0,1.62),GLS,None,0)
        cyl(.22,.10,(-.32,0,1.17),DK,.27,24); cyl(.235,.02,(-.32,0,1.215),mat(0xb57a18,None,.12,0,3,0,0),seg=24)
        for i in range(14): a=i*2.4; ball(.036,(-.32+math.cos(a)*.045*math.sqrt(i),math.sin(a)*.045*math.sqrt(i),1.235),mat(0xe3b25a,0xc98f35,.5,0,20,0,0),u=10,v=7)
        for i,c in enumerate((0xd2521c,0x7a3a18,0xd8c22a)): cyl(.062,.17,(.05+i*.17,-.12,1.21),mat(c,None,.25,0,3,0,0),seg=16); cyl(.03,.05,(.05+i*.17,-.12,1.32),WHT,.02,12)
        for i in range(3): cyl(.05,.16,(.12+i*.13,.16,1.2),mat(0xeeeeea,None,.5,0,3,0,0),.06,14)
        cyl(.022,2.35,(.0,.28,1.35),STEEL,seg=10); n=8; R=1.18
        for i in range(n):
            bm=bmesh.new(); a0,a1=i*2*math.pi/n,(i+1)*2*math.pi/n; V=[bm.verts.new((0,.28,2.62))]; P=[]
            for k in range(1,6): u=k/5; P.append([bm.verts.new((math.cos(a0+(a1-a0)*j/4)*R*u*(1-.05*math.sin(j/4*math.pi)),.28+math.sin(a0+(a1-a0)*j/4)*R*u*(1-.05*math.sin(j/4*math.pi)),2.62-.52*u**1.6-.03*math.sin(j/4*math.pi)*u)) for j in range(5)])
            for j in range(4): bm.faces.new((V[0],P[0][j],P[0][j+1])); [bm.faces.new((P[k][j],P[k+1][j],P[k+1][j+1],P[k][j+1])) for k in range(4)]
            put(bm,mat((0xd8262c,0xf0ead8,0x1f8f4e,0xf0ead8)[i%4],None,.7,0,3,.0,.25),1)
        for sx,sy,c in((-.95,-.45,0xc62a2a),(1.0,-.6,0x2a6bc6)): stool(sx,sy,c)
def stool(x,y,c):
    m=mat(c,None,.4,0,4,.35,.15)
    with at((x,y,0),x*3): box((.29,.29,.03),(0,0,.44),m,None,.012,2); [tube([(e*.15,f*.15,0),(e*.115,f*.115,.43)],.018,m,5) for e in(-1,1) for f in(-1,1)]; [box((.23,.012,.04),(0,f*.125,.27),m) for f in(-1,1)]; [box((.012,.23,.04),(f*.125,0,.27),m) for f in(-1,1)]
def potted(x,y,s=1,seed=1):
    r=random.Random(seed); L=[mat(c,None,.6,0,6,0,0) for c in(0x3f7a34,0x5b9440,0x2c5f2a)]
    with at((x,y,0),r.random()*6,s):
        cyl(.13,.27,(0,0,.135),mat(r.choice((0xb5562f,0xd8d4c8,0x3b6ea8,0xd8b02a)),None,.7,0,5,.5,.5),.16,18); cyl(.14,.02,(0,0,.262),mat(0x3b2a1c,None,.95,0,9,0,0),seg=16)
        for i in range(26):
            a=r.random()*6.28; h=r.uniform(.25,.75); d=r.uniform(.12,.36); P=[(0,0,.26),(math.cos(a)*d*.45,math.sin(a)*d*.45,.26+h*.75),(math.cos(a)*d,math.sin(a)*d,.26+h*.8)]; bm=bmesh.new(); Q=[Vector(p) for p in smooth(P,4)]; w=.045; s_=Vector((-math.sin(a),math.cos(a),0)); V=[(bm.verts.new(p-s_*w*math.sin(math.pi*(k+.6)/(len(Q)+.2))),bm.verts.new(p+s_*w*math.sin(math.pi*(k+.6)/(len(Q)+.2)))) for k,p in enumerate(Q)]
            for k in range(len(Q)-1): bm.faces.new((V[k][0],V[k+1][0],V[k+1][1],V[k][1]))
            put(bm,L[i%3],1)
def trash(x,y,seed=1):
    r=random.Random(seed)
    for i in range(4): ball(.17,(x+r.uniform(-.2,.2),y+r.uniform(-.25,.25),.12+.13*(i==3)),mat((0x1c1c20,0x23252b,0x2a4a7a,0x1c1c20)[i],None,.35,0,8,.1,0),(1,.9,.75),14,10); cyl(.03,.09,(x,y,.33),mat(0x1c1c20,None,.4,0,8,0,0),.055,9); 
    for i in range(7): box((.10,.07,.01),(x+r.uniform(-.7,.7),y+r.uniform(-.7,.7),.008),mat(r.choice((0xd8d4c8,0xc02a2a,0x2a6bc6,0xd8b02a)),None,.6,0,5,0,0),(0,r.uniform(-.2,.2),r.random()*6),0)
def cone(x,y):
    O=mat(0xe4571a,None,.6,0,4,.5,.2); box((.36,.36,.03),(x,y,.015),O,None,.008); cyl(.13,.62,(x,y,.33),O,.025,22); cyl(.099,.10,(x,y,.36),WHT,.082,22)
def ac(x,y,z,rz=0):
    with at((x,y,z),rz):
        box((.62,.5,.42),(0,-.2,0),WHT,None,.015,2)
        for i in range(9): box((.54,.012,.012),(0,-.452,-.15+i*.037),GRY,None,0)
        box((.68,.5,.03),(0,-.2,-.24),RUST); 
        for e in(-1,1): tube([(e*.28,-.42,-.25),(e*.28,.04,-.55)],.014,RUST,5)
def jeep(name='jeep',route='QUIAPO  •  ESPAÑA',c=0xb9c0c6,c2=0xc8231f):    # front to -y (it drives to the camera)
    S=mat(c,0xa3abb2,.28,.65,5,.25,.2); R=mat(c2,None,.3,0,4,.2,.15); B=mat(0x1d56a8,None,.3,0,4,.2,.15); Y=mat(0xf0b91c,None,.35,0,4,.2,.15)
    box((1.92,4.0,.10),(0,.75,.62),GRY,None,.01); W=.96
    for e in(-1,1):
        box((.05,3.7,.62),(e*W,.95,.95),S,None,.015); box((.058,3.7,.13),(e*W,.95,1.12),R,None,.005); box((.060,3.7,.05),(e*W,.95,1.00),Y,None,.004); box((.060,3.7,.09),(e*W,.95,.80),B,None,.004)
        for i in range(6): cyl(.024,.82,(e*W,-.85+i*.72,1.66),CHR,seg=8)
        box((.05,3.75,.10),(e*W,.95,2.08),S,None,.01); box((.35,3.2,.06),(e*.72,1.05,1.02),mat(0x8f1f24,None,.5,0,4,.1,0),None,.02)
        for i,yy in enumerate((-.35,.35,1.05,1.75)): 
            m=mat((0xd8c8a0,0x3a78c0,0xc04040,0xe0e0dc,0x44a060,0x303848)[(i*2+(e>0))%6],None,.8,0,5,0,0); ball(.19,(e*.70,yy,1.36),m,(1,.8,1.4),12,10); ball(.115,(e*.70,yy,1.74),mat((0x9a6a48,0xb98560)[i%2],None,.7,0,3,0,0),(1,1,1.12),12,10); ball(.123,(e*.70,yy+.02,1.78),mat(0x1a1512,None,.7,0,3,0,0),(1,1,1),12,10)
        # fenders, lamps, wheels
        prof([(-2.55,.62),(-2.50,.92),(-2.30,1.06),(-1.95,1.06),(-1.55,.90),(-1.30,.64),(-1.42,.62),(-1.66,.82),(-1.95,.92),(-2.22,.90),(-2.40,.76),(-2.44,.62)],.36,S,(e*.76,0,0),.015)
        for yy in(-1.92,1.9): cyl(.37,.23,(e*.80,yy,.37),RUB,seg=30,rot=(0,math.pi/2,0),bev=.03); cyl(.21,.24,(e*.81,yy,.37),CHR,seg=20,rot=(0,math.pi/2,0)); cyl(.07,.27,(e*.82,yy,.37),STEEL,seg=12,rot=(0,math.pi/2,0))
        cyl(.13,.12,(e*.50,-2.50,1.03),CHR,.14,22,(math.pi/2,0,0)); cyl(.112,.02,(e*.50,-2.566,1.03),mat(0xfff6da,None,.05,0,2,0,0,.5),seg=22,rot=(math.pi/2,0,0)); cyl(.05,.06,(e*.80,-2.52,.95),mat(0xff9a20,None,.2,0,2,0,0,.2),seg=14,rot=(math.pi/2,0,0))
        tube([(e*.94,-1.05,1.50),(e*1.18,-1.20,1.55)],.012,CHR,6); box((.16,.03,.24),(e*1.20,-1.21,1.58),CHR,None,.02,2)
    prof([(-2.42,.66),(-2.46,1.18),(-2.38,1.27),(-1.15,1.36),(-1.05,1.30),(-1.05,.66)],1.02,S,bev=.05,seg=3); prof([(-2.40,1.275),(-1.20,1.365),(-1.20,1.375),(-2.40,1.285)],.34,R,bev=0)
    for i in range(9): box((.045,.05,.44),((i-4)*.095,-2.475,.96),CHR,None,.01)
    box((.98,.05,.05),(0,-2.48,1.21),CHR,None,.01); box((1.98,.13,.17),(0,-2.68,.55),CHR,None,.03,2); box((1.6,.08,.05),(0,-2.70,.74),CHR,None,.01); quad(.42,.17,(0,-2.752,.55),pic(sign([('ABC 1234',.74)],.42,.17,'#f2c21a',['#111111'],px=420),.5,.2))
    for i,e in enumerate((-1,1)): cyl(.022,.17,(e*.28,-2.2,1.40),CHR,seg=8); ball(.05,(e*.28,-2.2,1.50),CHR,(1.6,1,.8),12,8)
    prof([(-1.12,1.30),(-.98,2.04),(-.94,2.04),(-1.08,1.30)],1.86,GLS,bev=0); 
    for x in(-.94,0,.94): tube([(x,-1.125,1.32),(x,-.985,2.05)],.028,CHR,8)
    box((1.9,.06,.06),(0,-1.12,1.32),CHR); ball(.13,(-.42,-.72,1.66),mat(0x9a6a48,None,.7,0,3,0,0),u=12,v=10); ball(.2,(-.42,-.70,1.30),mat(0xe0e0dc,None,.8,0,3,0,0),(1.1,.8,1.3),12,10)
    prof([(-1.30,2.10),(-1.22,2.20),(-.6,2.28),(2.5,2.28),(2.78,2.20),(2.80,2.10)],2.06,S,bev=.04,seg=3); prof([(-1.24,2.215),(-.6,2.293),(2.5,2.293),(2.5,2.30),(-.6,2.30),(-1.24,2.222)],.9,B,bev=0)
    with at((0,-1.16,2.36),0,1,-.12): box((1.72,.07,.32),(0,0,0),CHR,None,.015); quad(1.66,.27,(0,-.045,0),pic(sign([(route,.72)],1.66,.27,'#12307a',['#ffe23a'],'#ffffff'),.4,.15))
    quad(1.7,.10,(0,-1.145,2.13),pic(sign([('BARYA LANG PO SA UMAGA',.8)],1.7,.10,'#c8231f',['#ffffff']),.4,.15)); box((1.8,.05,1.3),(0,2.75,1.4),DK)
def car(x,y,rz,c):
    P=mat(c,None,.15,.1,5,.2,.08)
    with at((x,y,0),rz):
        prof([(-2.1,.32),(-2.14,.62),(-2.0,.78),(-1.15,.92),(1.45,.98),(2.05,.92),(2.12,.62),(2.08,.32)],1.70,P,bev=.09,seg=3,taper=lambda y,z:1-.06*abs(y/2.1)**3); prof([(-1.12,.90),(-.42,1.40),(.75,1.44),(1.62,.96)],1.42,GLS,bev=.05,seg=2); prof([(-.46,1.39),(-.36,1.45),(.70,1.49),(.82,1.43)],1.30,P,bev=.03)
        for e in(-1,1):
            for yy in(-1.32,1.32): cyl(.32,.22,(e*.76,yy,.32),RUB,seg=28,rot=(0,math.pi/2,0),bev=.03); cyl(.20,.23,(e*.77,yy,.32),CHR,seg=14,rot=(0,math.pi/2,0))
            ball(.13,(e*.60,-2.02,.68),mat(0xeef2f4,None,.05,0,2,0,0,.25),(1.5,.6,.7),14,9); ball(.11,(e*.62,2.03,.76),mat(0xb01818,None,.1,0,2,0,0,.1),(1.4,.5,.8),14,9); box((.12,.09,.10),(e*.93,-.72,.98),P,None,.03,2)
        box((.9,.05,.16),(0,-2.10,.50),DK,None,.02); quad(.40,.15,(0,-2.16,.42),pic(sign([('NEO 456',.74)],.4,.15,'#f4f4f0',['#111111'],px=400),.5,.2))
def shutter(w,h,x,y,z,m):       # roll-up door facing +x side is made by the caller's at()
    sheet(h,w,m,(x,y,z+h/2),(math.pi/2,math.pi/2,0),.012,.09)
def shop(y0,w,H,wall,trim,sg,kind=0,seed=1,floors=2):   # front wall on x=0 facing +x, from y0 to y0+w
    r=random.Random(seed); W=mat(wall,None,.85,0,1.8,.7,.75,0,.55); T=mat(trim,None,.7,0,3,.5,.6)
    with at((0,y0+w/2,0),math.pi/2):     # now local x runs along the street, local -y looks at the sidewalk
        box((w,7,H),(0,3.5,H/2),W,None,.0); box((w+.02,.22,.16),(0,-.02,3.15),T); box((w+.06,.34,.18),(0,-.04,H-.05),T)
        for e in(-1,1): box((.28,.16,3.1),(e*(w/2-.14),-.03,1.55),T)
        ow=w-.8
        if kind==0:     # open shop: deep dark room with shelves of goods
            box((ow,.06,2.5),(0,-.005,1.3),DK,None,0); box((ow,.5,.92),(0,-.16,.46),T,None,.02); box((ow+.05,.62,.05),(0,-.17,.94),WOOD)
            for j in range(4):
                box((ow-.1,.16,.03),(0,-.09,1.15+j*.36),WOOD,None,0)
                for i in range(int(ow/.125)): 
                    c=r.choice((0xd23a2a,0xe8c22a,0x2a7ac8,0x3aa050,0xe8e4d8,0xe07a28,0x7a3a9a)); hh=r.uniform(.14,.28); box((.095,.10,hh),(-ow/2+.12+i*.125,-.11,1.17+j*.36+hh/2),mat(c,None,.4,0,6,0,0),None,.008)
            for i in range(9): X=-ow/2+.2+i*(ow-.4)/8; tube([(X,-.33,2.42),(X,-.33,2.1)],.004,WIRE,3); box((.12,.02,.34),(X,-.34,1.95),mat(r.choice((0xd23a2a,0xe8c22a,0x2a7ac8,0x3aa050)),None,.25,0,6,0,0),(0,0,.1),.004)
        elif kind==1:   # roll-up door
            sheet(2.55,ow,TIN if seed%2 else mat(0x5d7f93,0x7a4a2a,.6,.2,1.6,.5,.6,0,.7),(0,-.05,1.3),(math.pi/2,math.pi/2,0),.013,.085); box((ow+.1,.34,.32),(0,-.12,2.72),GRY,None,.02)
        else:           # glass front with a grille
            box((ow,.05,2.3),(0,-.01,1.35),GLS,None,0); box((ow,.12,.3),(0,-.03,.2),T)
            for i in range(int(ow/.16)+1): cyl(.009,2.3,(-ow/2+i*.16,-.07,1.35),WHT,seg=6)
            for z in(.5,1.1,1.7,2.3): box((ow,.02,.025),(0,-.075,z),WHT,None,0)
        # awning + sign
        cw=mat(*r.choice(((0x3f7a55,0x2f5a40),(0x9a4030,0x7a3020),(0x8f9498,0x7a4a2a),(0x2f5f90,0x274a70))),.6,.2,1.6,.0,.6,0,.7); sheet(w-.15,.80,cw,(0,-.40,2.92),(.24,0,0),.018,.076)
        for e in(-1,0,1): tube([(e*(w/2-.2),-.76,2.82),(e*(w/2-.2),-.02,2.55)],.016,RUST,5)
        L,bg,fg,gr=sg; sw=w-.5; box((sw+.06,.10,1.02),(0,-.14,3.78),STEEL,None,.01); quad(sw,.96,(0,-.196,3.78),pic(sign(L,sw,.96,bg,fg,None,1500,None,gr),.45,.30))
        for f in range(1,floors):
            z0=3.2*f+1.25
            for i in range(max(1,int(w/2.3))):
                n=max(1,int(w/2.3)); X=(i-(n-1)/2)*w/n; box((1.36,.10,1.26),(X,-.01,z0+.65),T,None,.01); box((1.2,.08,1.1),(X,-.04,z0+.65),GLS,None,0); 
                for a in(-1,0,1): box((.035,.05,1.1),(X+a*.3,-.075,z0+.65),WHT,None,0)
                k=r.random()
                if k<.42: ac(X+.02,0.02,z0-.10)
                if k>.3:
                    for q in range(9): cyl(.008,1.35,(X-.6+q*.15,-.22,z0+.62),RUST,seg=5)
                    for z in(0,.65,1.3): box((1.28,.018,.018),(X,-.22,z0-.03+z),RUST,None,0); box((.018,.22,.018),(X-.62,-.11,z0-.03+z),RUST,None,0); box((.018,.22,.018),(X+.62,-.11,z0-.03+z),RUST,None,0)
                elif k<.62: sheet(1.5,.5,cw,(X,-.25,z0+1.42),(.3,0,0),.012,.076)
            if r.random()<.6:
                tube([(-w/2+.3,-.55,z0+.95),(w/2-.3,-.55,z0+.9)],.006,WIRE,4); [tube([(e*(w/2-.3),0,z0+.95),(e*(w/2-.3),-.55,z0+.93)],.012,RUST,4) for e in(-1,1)]
                for i in range(int(w/.52)): c=r.choice((0xe8e4d8,0xd23a2a,0x2a5ab8,0xe8c22a,0x3a9a70,0x222630,0xf0a0b8)); hh=r.uniform(.4,.75); box((.40,.018,hh),(-w/2+.65+i*.5,-.55,z0+.93-hh/2),mat(c,None,.9,0,3,0,.1),(r.uniform(-.06,.06),0,r.uniform(-.12,.12)),.004)
        for e in(1,): tube([(e*(w/2-.38),-.08,.1),(e*(w/2-.38),-.08,H-.3)],.045,mat(0xc8742a,None,.6,0,3,.3,.4),8)
        if r.random()<.7: cyl(.55,1.25,(w*.2,2.2,H+.75),mat(0x2a5a9a,None,.5,0,3,0,.4),seg=22)
        sheet(w,6,RUST,(0,3.0,H+.10),(-.05,0,0),.018,.12)
