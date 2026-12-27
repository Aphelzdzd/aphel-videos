import json,math,numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
sys.path.insert(0,'.')
from shapely.geometry import shape
PR=[shape(f['geometry']).buffer(0) for f in json.load(open('SKILL/data/ph_provinces.geojson'))['features']]
lon0,lat0,lon1,lat1=113.7,4.1,127.5,21.7
mx=lambda lon:(lon+180)/360
my=lambda lat:(1-math.log(math.tan(math.pi/4+math.radians(lat)/2))/math.pi)/2
x0,y0,x1,y1=mx(lon0),my(lat1),mx(lon1),my(lat0);W=2512;H=round(W*(y1-y0)/(x1-x0))
im=Image.new('L',(W,H));d=ImageDraw.Draw(im);ln=Image.new('L',(W,H));dl=ImageDraw.Draw(ln)
K=lambda c:((mx(c[0])-x0)/(x1-x0)*W,(my(c[1])-y0)/(y1-y0)*H)
for g in PR:
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon':continue
        q=[K(c) for c in p.exterior.coords];d.polygon(q,fill=255);dl.line(q+[q[0]],fill=255,width=3)
q=K((114.284,11.053));d.ellipse([q[0]-9,q[1]-9,q[0]+9,q[1]+9],fill=255)
m=np.asarray(im)>127
lon=np.radians(lon0+(lon1-lon0)*(np.arange(W)+.5)/W);v=y0+(y1-y0)*(np.arange(H)+.5)/H;lat=np.arctan(np.sinh(math.pi*(1-2*v)))
P=dict(ZB=(21.12,121.95),ZT=(4.6,119.38),ZL=(5.366,125.42),ZP=(11.053,114.284));D=[]
for a,o in P.values():
    a,o=math.radians(a),math.radians(o);D.append(np.sin(lat)[:,None]*math.sin(a)+np.cos(lat)[:,None]*math.cos(a)*np.cos(lon-o)[None])
z=np.argmin(np.stack(D),0)
col=dict(ZB=(70,200,255),ZT=(255,150,40),ZL=(80,225,120),ZP=(255,95,170))
print({k:round(float((m&(z==i)).sum()/m.sum()*100),1) for i,k in enumerate(P)})
L=np.asarray(ln)>127
for i,k in enumerate(P):
    a=m&(z==i);c=np.zeros((H,W,4),np.uint8);c[a,:3]=col[k];c[a,3]=255
    e=a&L;c[e,:3]=(np.array(col[k])*.62).astype(np.uint8)
    for p in('c2',):
        Image.fromarray(c,'RGBA').save(f'data/{k}.png');Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)).resize((W//2,H//2)).save(f'data/{k}_glow.png')
