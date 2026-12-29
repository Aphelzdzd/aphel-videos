# full.py [sheet t1,t2..] : the whole silent video. intro 126 f | 5 x (29 city + 72 street) | 456 reason, fix, question
import sys,os,math,json,subprocess,functools,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from put import frame
from multiprocessing import Pool
Image.MAX_IMAGE_PIXELS=None; W,H=1080,1920; FD=os.environ.get('FONTS','fonts')+'/'
@functools.lru_cache(None)
def ft(z,k=900):
    f=ImageFont.truetype(FD+'Montserrat.ttf',int(z)); f.set_variation_by_axes([k]); return f
@functools.lru_cache(None)
def an(z): return ImageFont.truetype(FD+'Anton-Regular.ttf',int(z))
cl=lambda x,a=0.,b=1.:min(b,max(a,x)); sm=lambda u:(lambda v:v*v*(3-2*v))(cl(u))
def back(u): u=cl(u); return 0 if u<=0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
IN,FL,ST=126,29,72; ITEM=FL+ST; WH=IN+5*ITEM; N=WH+456
L=[('ceb','cebu',8,'5','OSMEÑA BLVD, CEBU','NAKAPARADANG MOTOR'),('bac','baclaran',10,'4','BACLARAN, PARAÑAQUE','PANINDA SA DAAN'),('ust','espana',8,'3','ESPAÑA, MAYNILA','POSTE + MOTOR'),('mak','edsa',8,'2','EDSA, MAKATI','LUMAPAD NA, MAY POSTE PA'),('ort','ortigas',14,'1','MRT ORTIGAS','HALIGI + ESCALATOR')]
def big(im,s,x,y,z,k=1,fill='#ffd21f',st='#17120a',rot=0,al=1.):      # fat title with outline and drop shadow
    if k<=.02 or al<=.01: return
    z=max(8,int(z*k)); f=an(z); q=ImageDraw.Draw(im); w=q.textlength(s,font=f); lw=max(3,int(z*.075))
    if w>W*.93/ max(k,.01)*k and k<=1.001: z=int(z*W*.93/w); f=an(z); w=q.textlength(s,font=f)
    c=Image.new('RGBA',(int(w+lw*4+20),int(z*1.6+lw*4)),(0,0,0,0)); d=ImageDraw.Draw(c); X,Y=c.width/2,c.height/2; d.text((X,Y+lw*1.3),s,font=f,fill=st,anchor='mm',stroke_width=lw,stroke_fill=st); d.text((X,Y),s,font=f,fill=fill,anchor='mm',stroke_width=lw,stroke_fill=st)
    if rot: c=c.rotate(rot,Image.BICUBIC,expand=True)
    if al<1: a=np.asarray(c).copy(); a[...,3]=(a[...,3]*al).astype('uint8'); c=Image.fromarray(a)
    im.paste(c,(int(x-c.width/2),int(y-c.height/2)),c)
def pill(im,s,x,y,z,k=1,bg=(226,40,38,255),fg='#fff'):
    if k<=.02: return
    f=ft(max(8,z*k)); q=ImageDraw.Draw(im,'RGBA'); w=q.textlength(s,font=f)+z*1.3*k; h=z*1.75*k; q.rounded_rectangle((x-w/2+3,y-h/2+6,x+w/2+3,y+h/2+6),h*.32,fill=(0,0,0,90)); q.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),h*.32,fill=bg); q.text((x,y),s,font=f,fill=fg,anchor='mm')
def card(im,k,p,o,e):
    if e<=.01: return
    q=ImageDraw.Draw(im,'RGBA'); y=int(200-(1-e)*330); f1,f2,f3=ft(144),ft(57),ft(42); w=max(q.textlength(p,font=f2),q.textlength(o,font=f3))+262
    if w>1040: g=1040/w; f2,f3=ft(57*g),ft(42*g); w=1040
    x=(W-w)/2; q.rounded_rectangle((x+6,y+10,x+w+6,y+205),42,fill=(0,0,0,90)); q.rounded_rectangle((x,y,x+w,y+195),42,fill=(255,255,255,248)); q.rounded_rectangle((x,y,x+176,y+195),42,fill=(226,40,38,255)); q.text((x+88,y+98),k,font=f1,fill='#fff',anchor='mm'); q.text((x+210,y+64),p,font=f2,fill='#14213d',anchor='lm'); q.text((x+210,y+136),o,font=f3,fill='#d92a28',anchor='lm')
def cap(im,s,y=1395):       # the script line, for reading along until the voice is made
    q=ImageDraw.Draw(im,'RGBA'); f=ft(50,800); R=[]
    for w in s.split():
        if R and q.textlength(R[-1]+' '+w,font=f)<900: R[-1]+=' '+w
        else: R.append(w)
    for i,r in enumerate(R): q.text((W/2,y+i*64),r,font=f,fill='#fff',anchor='mm',stroke_width=7,stroke_fill='#101828')
F=lambda a:a/30
c0,w0=F(IN),F(WH)
CAP=[(0,2.75,'Saan sa Pilipinas maraming sidewalk ang may harang?'),(9e3,9e4,'')]+[(c0+i*F(ITEM),c0+(i+1)*F(ITEM),s) for i,s in enumerate(('Lima, Osmeña Boulevard sa Cebu: nakaparadang mga motor!',"Apat, Baclaran: paninda, kaliwa't kanan!",'Tatlo, España: poste na, may motor pa!','Dalawa, EDSA: lumapad na, pero may mga poste pa rin!','At una, MRT Ortigas: kilala sa makitid na daan!'))]+[(w0+a,w0+b,s) for a,b,s in((0,1.6,'Pero bakit nga ba ganito?'),(1.6,3.4,'Pinalapad ang kalsada,'),(3.4,4.6,'pero naiwan ang poste!'),(4.6,7.65,"Noong 2018, mga isang libo't anim na raan 'yan, sa Metro Manila pa lang!"),(7.65,8.3,'Solusyon?'),(8.3,9.3,'Unahing ilipat ang poste,'),(9.3,11.35,'at bigyan ng pwesto ang motor at paninda!'),(11.35,15.3,'Kaya papayag ka bang bawasan ng isang lane ang kalsada, para lumapad ang sidewalk?'))]
@functools.lru_cache(None)
def PH(): return Image.open('../gis/out/P_big.png').convert('RGB')
PX=lambda la,lo:((lo-116.0)/11.6,(lambda m:(m(21.6)-m(la))/(m(21.6)-m(4.0)))(lambda a:math.log(math.tan(math.pi/4+math.radians(a)/2))))
PIN=[(14.5328,120.9945),(14.60775,120.99075),(14.5432,121.0193),(14.58745,121.05705),(10.31385,123.89195)]
def intro(n):
    t=n/30; M=PH(); mw,mh=M.size; cu,cv=PX(*PIN[4]); z=1.0*(1+.03*t)*math.exp(1.15*sm((t-3.2)/1.0)**1.2); u=sm((t-3.15)/.75); cx=.5+(cu-.5)*u; cy=.435+(cv-.47)*u; vw=.80/z; vh=vw*(H/W)*(mw/mh); y0=cy-vh*(.5-.05*(1-u)); x0=cx-vw/2; vv=max(0,min(1-vh,y0)); y0=vv if vh<1 else y0
    im=M.resize((W,H),Image.BICUBIC,(max(0,x0*mw),max(0,y0*mh),min(mw,(x0+vw)*mw),min(mh,(y0+vh)*mh))); S=lambda la,lo:(lambda p:((p[0]-x0)/vw*W,(p[1]-y0)/vh*H))(PX(la,lo)); q=ImageDraw.Draw(im,'RGBA')
    mn,cb=S(14.57,121.02),S(*PIN[4]); fade=1-sm((t-3.2)/.3)
    for i,(p,s,t0) in enumerate(((mn,'METRO MANILA',.0),(cb,'CEBU',.0))):
        k=1 if t0==0 else back((t-t0)/.3)
        for j in range(3): r=((t*.9+j/3)%1); R_=34+110*r; q.ellipse((p[0]-R_,p[1]-R_,p[0]+R_,p[1]+R_),outline=(255,40,40,int(255*(1-r))),width=8)
        q.ellipse((p[0]-30,p[1]-30,p[0]+30,p[1]+30),fill=(226,30,34,255),outline=(255,255,255,255),width=7)
        if fade>.05 and t>.9+.45*i: 
            kk=back((t-.9-.45*i)/.25); pill(im,s+(' ×4' if i==0 else ' ×1'),p[0]+(255 if i==0 else 95),p[1]+(0 if i==0 else 78),36,kk*fade,(20,33,61,245))
    J=Image.open(f'out/in/{min(n,107):04d}.png'); J=J.resize((720,900),Image.LANCZOS); k=1-sm((t-3.1)/.45); jy=1920-880+int((1-k)*980)
    if k>.01: J=J.resize((int(J.width*.98),int(J.height*.98)),Image.LANCZOS); e=Image.new('L',(W,H),0); ImageDraw.Draw(e).ellipse((150,jy+820,470,jy+866),fill=120); im.paste((6,20,48),(0,0),e.filter(ImageFilter.GaussianBlur(14))); im.paste(J,(-70,jy),J)
    k=1+.05*math.exp(-t*7); a=1-sm((t-2.62)/.12)
    if a>.02: big(im,'SAAN MARAMING',W/2,262,142,k,'#ffffff',al=a); big(im,'SIDEWALK NA',W/2,416,170,k,al=a); big(im,'MAY HARANG?!',W/2,583,170,k,'#ff4a3d','#ffffff' if 0 else '#17120a',al=a)
    k=back((t-2.75)/.22)*(1-sm((t-3.95)/.2)); big(im,'TOP 5',W/2,400,300,k,rot=3)
    if n>=IN-7: c=Image.open('out/fly_ceb/0000.jpg').convert('RGB'); u=(n-IN+8)/8; z=1.25-.25*u; c=c.resize((int(W*z),int(H*z)),Image.LANCZOS).crop((int(W*(z-1)/2),int(H*(z-1)/2),int(W*(z-1)/2)+W,int(H*(z-1)/2)+H)); im=Image.blend(im,c,sm(u))
    return im
def item(i,n):
    c,d,s0,k,p,o=L[i]; e=1-(1-min(1,n/9))**3
    if n<FL: im=Image.open(f'out/fly_{c}/{n:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
    else: im=frame('out/v/'+d,s0+n-FL).resize((W,H),Image.LANCZOS)
    m=n-FL
    if 0<=m<4: im=Image.blend(im,Image.new('RGB',im.size,'white'),.6*(1-m/4))
    card(im,k,p,o,e); note(im); return im
def note(im,s='ILUSTRASYON • Sariling listahan, hindi opisyal na ranking'): ImageDraw.Draw(im).text((W/2,1580),s,font=ft(28,800),fill='#fff',anchor='mm',stroke_width=4,stroke_fill='#14213d')
def why(n):
    t=n/30; im=Image.open(f'out/w/{n:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
    for s in(0,1.6):
        if s<=t<s+.13: im=Image.blend(im,Image.new('RGB',im.size,'white'),.7*(1-(t-s)/.13))
    out=lambda a:1-sm((t-a)/.12)
    big(im,'BAKIT GANITO?',W/2,290,215,back((t-.12)/.25)*(t<1.6))
    if t>1.6: pill(im,'DATI',W/2,190,62,back((t-1.63)/.2)*(t<3.42),(31,122,68,255)); pill(im,'NGAYON',W/2,190,62,back((t-3.45)/.2)*(t<4.6),(226,40,38,255))
    big(im,'KALSADA, PINALAPAD',W/2,340,135,back((t-2.45)/.22)*(t<3.42),'#fff'); big(im,'POSTE, NAIWAN!',W/2,340,170,back((t-3.5)/.22)*(t<4.6))
    if 4.6<=t<7.65:
        v=int(round(1600*(1-(1-cl((t-4.75)/1.7))**2.2),-1)); k=back((t-4.62)/.22); big(im,f'MGA {v:,}',W/2,265,230,k*(1+.08*math.exp(-max(0,t-6.45)*8)*(t>6.45))); pill(im,'POSTENG NAIWAN SA METRO MANILA',W/2,432,38,back((t-4.8)/.22),(20,33,61,245)); pill(im,'GMA News, Disyembre 2018',W/2,512,27,back((t-5)/.22),(255,255,255,235),'#14213d')
    if 7.65<=t<11.35:
        big(im,'SOLUSYON',W/2,225,190,back((t-7.7)/.22),'#5ee08a'); q=ImageDraw.Draw(im,'RGBA')
        for i,(a,s) in enumerate(((8.3,'ILIPAT ANG POSTE'),(9.35,'PARKING PARA SA MOTOR'),(9.95,'PALENGKE PARA SA PANINDA'))):
            k=back((t-a)/.22); y=375+i*92
            if k>.02: pill(im,'     '+s,W/2,y,40,k,(255,255,255,245),'#14213d'); w=q.textlength('     '+s,font=ft(40)); x=W/2-w/2+16; q.line([(x-15,y+1),(x-3,y+14),(x+20,y-15)],fill=(24,150,74,255),width=10,joint='curve')
    if t>=11.35:
        big(im,'PAPAYAG KA BA?',W/2,235,200,back((t-11.4)/.25)*(1+.02*math.sin(t*5))); pill(im,'BAWASAN NG 1 LANE, LAPARAN ANG SIDEWALK',W/2,392,34,back((t-11.8)/.22),(20,33,61,245))
        k=back((t-13.5)/.25); k2=back((t-13.8)/.25); pill(im,'PAYAG',290,1240,78,k*(1+.03*math.sin(t*6)),(24,150,74,255)); pill(im,'HINDI',790,1240,78,k2*(1+.03*math.sin(t*6+3)),(226,40,38,255)); pill(im,'O',540,1240,40,k2,(255,255,255,245),'#14213d')
    note(im,'ILUSTRASYON'); return im
def make(n):
    if n<IN: im=intro(n)
    elif n<WH: i,m=divmod(n-IN,ITEM); im=item(i,m)
    else: im=why(n-WH)
    t=n/30
    for a,b,s in CAP:
        if a<=t<b and a>0: cap(im,s,1395 if n>=IN else 1230)
    ImageDraw.Draw(im).text((82,120),'APHEL',font=ft(34),fill='#fff',anchor='lm',stroke_width=4,stroke_fill='#14213d'); return im
def one(n): make(n).save(f'out/z/{n:04d}.jpg',quality=94)
if __name__=='__main__':
    if len(sys.argv)>2:
        T_=[int(x) for x in sys.argv[2].split(',')]; c=min(8,len(T_)); im=Image.new('RGB',(c*272,((len(T_)-1)//c+1)*484))
        for i,n in enumerate(T_):
            try: im.paste(make(n).resize((270,480),Image.LANCZOS),(i%c*272,i//c*484))
            except FileNotFoundError as e: print(n,e.filename)
        im.save(sys.argv[1],quality=90); sys.exit()
    os.makedirs('out/z',exist_ok=True)
    with Pool(4) as P: P.map(one,range(N),6)
