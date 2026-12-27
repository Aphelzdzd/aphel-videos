import re,json,math
src=open('prep.py').read().split("exec(open('patches.py')")[0]; exec(src)
from isla import isla,C0
from PIL import ImageFont
from scipy import ndimage as nd
L0,A0,L1,A1=115.0,3.6,131.8,20.6; W=2400; H=round(W*(A1-A0)/((L1-L0)*math.cos(math.radians(12)))); rng=np.random.default_rng(3); print(W,H)
b=(mx(L0),my(A1),mx(L1),my(A0)); e=blur(elev(mosaic('ele',7,*b)),1.0)
ys=np.array([ (my(A1-(A1-A0)*(j+.5)/H)-b[1])/(b[3]-b[1])*e.shape[0]-.5 for j in range(H)]); xs=(np.arange(W)+.5)/W*e.shape[1]-.5
def noise(s,a): return ndz(rng.random((H//s+3,W//s+3)),s)*a
def ndz(q,s): return np.asarray(Image.fromarray(q.astype(np.float32)).resize((W,H),Image.BICUBIC))-.5
gx,gy=np.meshgrid(xs,ys); k=e.shape[1]/W; gx=gx+(noise(60,26)+noise(18,10))*k; gy=gy+(noise(60,26)+noise(18,10))*k      # a wobbly hand-drawn coast
E=nd.map_coordinates(e,[gy,gx],order=1,mode='nearest'); land=E>4; lab,n=nd.label(land); ar=nd.sum(land,lab,range(1,n+1)); land=np.isin(lab,1+np.where(ar>260)[0])
X=lambda lo:(lo-L0)/(L1-L0)*W; Y=lambda la:(A1-la)/(A1-A0)*H
paper=np.array([.925,.835,.64])*(1+(noise(300,.16)+noise(90,.09)+noise(24,.05)+ndz(rng.random((H//2,W//2)),2)*.05)[...,None])
INK=np.array([.27,.15,.08])
def drawland(c,land,seed):
    d=nd.distance_transform_edt(~land); di=nd.distance_transform_edt(land); c=c.copy()
    c=np.where(land[...,None],c*np.array([.93,.90,.70]),c); wash=np.clip(1-di/34,0,1)*land; c=c*(1-.38*wash[...,None]*(1-np.array([.62,.72,.38])))
    a=np.clip(1-np.abs(di-1.5)/2.8,0,1)*land
    for r,s in((9,.55),(18,.38),(29,.24)): a=np.maximum(a,np.clip(1-np.abs(d-r)/1.5,0,1)*s*(~land))
    return c*(1-a[...,None]*.9)+INK*a[...,None]*.9,di
def hills(im,di,n,seed,mn=26):
    r=np.random.default_rng(seed); d=ImageDraw.Draw(im,'RGBA'); yy,xx=np.where(di>mn); P=[]
    for _ in range(n*14):
        if len(yy)==0 or len(P)>=n: break
        i=r.integers(len(yy)); p=(xx[i],yy[i])
        if all((p[0]-q[0])**2+((p[1]-q[1])*1.5)**2>46**2 for q in P): P.append(p)
    for x,y in sorted(P,key=lambda p:p[1]):
        s=r.uniform(15,23); q=[(x-s,y+s*.5),(x-s*.45,y-s*.35),(x-s*.05,y-s*.8),(x+s*.4,y-s*.25),(x+s,y+s*.5)]; d.polygon(q,fill=(214,190,132,255)); d.line(q,fill=(74,42,22,235),width=4,joint='curve')
        for t in(.25,.45,.65): d.line([(x-s*.05+s*t*.6,y-s*.8+s*t*1.1),(x+s*t*.35+3,y+s*.42)],fill=(74,42,22,170),width=2)
F=lambda s,f='Italic':ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/LiberationSerif-{f}.ttf',s)
def text(im,s,x,y,sz,rot=0,sp=0,f='BoldItalic'):
    fo=F(sz,f); w=int(sum(fo.getlength(c)+sp for c in s))+40; t=Image.new('RGBA',(w,sz*2),(0,0,0,0)); d=ImageDraw.Draw(t); q=20
    for c in s: d.text((q,sz*.4),c,font=fo,fill=(62,32,16,245),stroke_width=6,stroke_fill=(232,212,160,190)); q+=fo.getlength(c)+sp
    q=20
    for c in s: d.text((q,sz*.4),c,font=fo,fill=(62,32,16,255)); q+=fo.getlength(c)+sp
    t=t.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(t,(int(x-t.width/2),int(y-t.height/2)))
# rhumb lines first, under the land
rl=Image.new('L',(W,H),0); d=ImageDraw.Draw(rl); cx,cy=X(129.0),Y(16.2)
for i in range(32):
    a=math.pi*i/16; d.line([(cx,cy),(cx+4000*math.sin(a),cy-4000*math.cos(a))],fill=120 if i%4==0 else 66,width=3)
c=paper*(1-(np.asarray(rl)/255.*(~land))[...,None]*.55)+INK*(np.asarray(rl)/255.*(~land))[...,None]*.55
c,di=drawland(c,land,1); im=Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).convert('RGBA'); hills(im,di,150,5)
# compass
d=ImageDraw.Draw(im,'RGBA'); d.ellipse([cx-120,cy-120,cx+120,cy+120],fill=(226,203,148,255),outline=(74,42,22,255),width=5); d.ellipse([cx-92,cy-92,cx+92,cy+92],outline=(74,42,22,200),width=3)
for i in range(16):
    a=math.pi*i/8; r=(150 if i%4==0 else 112 if i%2==0 else 78); s=15 if i%4==0 else 11; p=(cx+r*math.sin(a),cy-r*math.cos(a))
    for g,col in((1,(150,44,30,255) if i%4==0 else (74,42,22,255)),(-1,(236,214,160,255))): d.polygon([(cx,cy),(cx+s*1.6*math.sin(a+g*.75),cy-s*1.6*math.cos(a+g*.75)),p],fill=col,outline=(74,42,22,255))
text(im,'N',cx,cy-186,58,f='Bold')
text(im,'MINDANAO',X(124.95),Y(7.75),82,8,8); text(im,'LUZON',X(121.2),Y(16.9),70,-62,8); text(im,'BOHOL',X(124.15),Y(9.35),42,0,2); text(im,'MARE',X(128.6),Y(12.9),84,0,22,'Italic'); text(im,'PACIFICVM',X(128.7),Y(12.0),62,0,10,'Italic')
# frame with a degree scale and burnt, torn edges
m=34; d.rectangle([m,m,W-m,H-m],outline=(74,42,22,255),width=5); d.rectangle([m+34,m+34,W-m-34,H-m-34],outline=(74,42,22,255),width=4)
for i in range(0,60):
    x0=m+(W-2*m)*i/60; x1=m+(W-2*m)*(i+1)/60; y0=m+(H-2*m)*i/60; y1=m+(H-2*m)*(i+1)/60
    if i%2==0:
        for q in([x0,m+3,x1,m+32],[x0,H-m-32,x1,H-m-3],[m+3,y0,m+32,y1],[W-m-32,y0,W-m-3,y1]): d.rectangle(q,fill=(74,42,22,235))
a=np.asarray(im).astype(np.float32)/255; yy,xx=np.mgrid[0:H,0:W]; ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))+noise(40,26)+noise(12,10)
burn=np.clip(ed/80,0,1)[...,None]; a[...,:3]*=.62+.38*burn**.7
for q in(.33,.66): a[...,:3]*=(1-.10*np.exp(-((xx/W-q)*W/7)**2))[...,None]; 
a[...,:3]*=(1-.10*np.exp(-((yy/H-.5)*H/7)**2))[...,None]; a[...,3]=np.clip((ed-7)/4,0,1); fr=(np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))<34)[...,None]; pp=np.clip(paper,0,1)*(.62+.38*burn**.7); a[...,:3]=np.where(fr,pp,a[...,:3])
Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save('data/antique.png')
# ---- the island as its own ink layer
P=isla(); la0,la1,lo0,lo1=C0[0]-1.35,C0[0]+1.35,C0[1]-1.2,C0[1]+1.2; w2=round((lo1-lo0)/(L1-L0)*W*2); h2=round((la1-la0)/(A1-A0)*H*2)
ms=Image.new('L',(w2,h2),0); ImageDraw.Draw(ms).polygon([((q[1]-lo0)/(lo1-lo0)*w2,(la1-q[0])/(la1-la0)*h2) for q in P],fill=255); la=np.asarray(ms)>127
W,H=w2,h2; c,di=drawland(np.ones((h2,w2,3))*np.array([.925,.835,.64]),la,2); q=Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).convert('RGBA')
def big(im,di):
    t=im.copy(); hills(t,di,26,9,30); return t
q=big(q,di); text(q,'S. JOHAN',w2/2+2,h2/2-14,84,-74,3); dd=nd.distance_transform_edt(~la); A=np.asarray(q).copy(); A[...,3]=(np.clip((40-dd)/12,0,1)*255).astype(np.uint8); Image.fromarray(A).save('data/isla_ink.png')
json.dump(dict(sheet=[L0,A0,L1,A1],ink=[lo0,la0,lo1,la1],isla=P,c=C0),open('data/antique.json','w')); print('ink',w2,h2)
from shapely.geometry import Polygon
import math as M; pg=Polygon([(x*M.cos(M.radians(8.7))*111.2,y*111.2) for y,x in P]); print('area km2',pg.area,pg.bounds[2]-pg.bounds[0],pg.bounds[3]-pg.bounds[1])
def poly(n,box): 
    g=[p for p in PR[n].geoms if p.bounds[0]>box[0] and p.bounds[2]<box[1] and p.area>.02 and p.bounds[1]>box[2]]; p=max(g,key=lambda p:p.area).simplify(.002); return [[round(y,4),round(x,4)] for x,y in p.exterior.coords]
json.dump(dict(bohol=poly('Bohol',(123,125,9)),siargao=poly('Surigao del Norte',(125.93,126.3,9.7))),open('data/shapes.json','w'))
# ---- true cross-section of the trench under it
import numpy as np
def grid(z,lo0,la0,lo1,la1,n):
    b=(mx(lo0),my(la1),mx(lo1),my(la0)); e=elev(mosaic('ele',z,*b)); e=blur(e,max(.6,e.shape[1]/n*.5)); h=round(n*e.shape[0]/e.shape[1]); return np.asarray(Image.fromarray(e).resize((n,h),Image.BILINEAR))
f=grid(9,126.6,8.1,127.6,9.3,400); i=np.unravel_index(f.argmin(),f.shape); cla=9.3-1.2*i[0]/f.shape[0]; clo=126.6+1.0*i[1]/f.shape[1]; print('deepest under the island',f.min(),cla,clo)
W0=.62; t=grid(9,clo-W0,cla-.02,clo+W0,cla+.93,240); t.astype('<f4').tofile('data/trench.bin'); json.dump(dict(tw=t.shape[1],th=t.shape[0],wkm=2*W0*111.32*math.cos(math.radians(cla)),dkm=.95*110.6,min=float(t.min()),lat=cla,lon=clo),open('data/cut.json','w')); print(t.shape,t.min(),t.max())
