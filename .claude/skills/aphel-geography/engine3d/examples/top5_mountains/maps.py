# close maps (real satellite colour + shading from 30 m heights, flat) and mountain models (30 m heights + picture) ; run with the venv python
import re,json,sys,numpy as np,rasterio
from rasterio.merge import merge
src=open('/home/user/aphel-videos/.claude/skills/aphel-geography/engine3d/prep.py').read();exec(src[:src.index("exec(open('patches.py')")].replace("patch('A'","#"))
from scipy.ndimage import map_coordinates,gaussian_filter as gf
D='../dem/'
def dem(fs):
    a,T=merge([rasterio.open(D+f+'.tif') for f in fs]);return a[0].astype(np.float32),T
PH=dict(bk=dem(['N07_00_E124','N08_00_E124','N07_00_E125','N08_00_E125']),ap=dem(['N06_00_E125','N07_00_E125']),pu=dem(['N16_00_E120','N16_00_E121']),ev=dem(['N27_00_E086','N27_00_E087','N28_00_E086','N28_00_E087']))
def smp(k,lat,lon,o=1):
    a,T=PH[k];c,r=~T*(lon,lat);return map_coordinates(a,[np.asarray(r)-.5,np.asarray(c)-.5],order=o,mode='nearest')
rng=np.random.default_rng(3)
def lut(e,ks):
    hs=[k[0] for k in ks];return np.stack([np.interp(e,hs,[k[1][i]/255 for k in ks]) for i in range(3)],-1).astype(np.float32)
LU=dict(fo=[(0,(142,176,84)),(500,(128,170,76)),(1000,(104,158,66)),(1500,(70,134,58)),(2100,(52,114,54)),(2600,(70,122,60)),(2950,(128,146,82))],
 pu=[(0,(150,168,86)),(900,(122,158,74)),(1600,(76,134,60)),(2300,(56,116,56)),(2620,(84,128,62)),(2720,(190,176,92)),(2950,(222,200,112))],
 ap=[(0,(140,174,82)),(900,(110,162,68)),(1500,(66,130,56)),(2200,(54,116,54)),(2650,(96,126,70)),(2800,(158,146,120)),(2950,(196,186,166))],
 ev=[(0,(150,128,104)),(5200,(150,132,112)),(5700,(206,214,226)),(6300,(238,244,252)),(8850,(250,252,255))])
def paint(s,e,m,kind='fo',dt=1):
    # colour drawn from real height and slope (the photo is cloudy up here); lowland keeps the photo's fields where it is clear. s: photo 0..1, e: heights, m: metres per pixel
    H,W=e.shape;rn=lambda q:gf(rng.standard_normal((H,W)).astype(np.float32),q)
    g0=gf(e,max(.5,14/m));gy,gx=np.gradient(g0);gx/=m;gy/=m;sl=np.hypot(gx,gy)
    z=rn(max(1,45/m));z/=z.std();z2=rn(max(1,220/m));z2/=z2.std()
    c=lut(e+z*45+z2*60,LU[kind]);
    p=np.clip(s,0,1)**.62;q=p.mean(-1,keepdims=True);sat=p.max(-1)-p.min(-1);p=np.clip(q+(p-q)*1.5,0,1)*np.array([1.12,1.12,.92])
    if kind!='ev':
        ok=np.clip((sat-.10)/.08,0,1)*np.clip((.72-q[...,0])/.10,0,1)*np.clip((1350-e)/400,0,1)*np.clip((p[...,1]-p[...,2])/.08,0,1);ok=gf(ok.astype(np.float32),2)[...,None]*.75;c=c*(1-ok)+p*ok
    rock=np.clip((sl-(1.05 if kind!='ev' else .95))/.35,0,1)*(1 if kind!='ev' else .85);rc=np.array([.56,.52,.44] if kind!='ev' else [.40,.36,.36]);c=c*(1-rock[...,None]*.8)+rc*rock[...,None]*.8
    k=1.25;n=np.sqrt((gx*k)**2+(gy*k)**2+1);sh=(gx*k*.55+gy*k*.55+.63)/n/.63
    lo1,lo2=gf(e,max(1,120/m)),gf(e,max(1,420/m));sh=np.clip(sh,.38,1.5)*(1+.20*np.clip((e-lo1)/28,-1,1)+.16*np.clip((e-lo2)/90,-1,1))
    if kind!='ev':
        t=rn(1.15);t/=t.std();t=(t-np.roll(t,(1,1),(0,1)))*.9+t*.35;f=np.clip((sl-.10)/.12,0,1)*(1-rock)*np.clip((3000-e)/300,.25,1);sh=sh*(1+dt*.095*f*t)
    else:
        t=rn(1.6);t/=t.std();sh=sh*(1+.03*t)
    sh=np.clip(sh,.34,1.5)[...,None];cool=np.array([.86,.95,1.12]);w=np.clip((1-sh)/.6,0,1);return np.clip(c*sh*(1-w*.55+w*.55*cool)*1.06,0,1)
meta=json.load(open('../../kalye/data/meta.json'));meta={k:meta[k] for k in'ABP'}
def close(name,k,kind,box,z=14,fe=330):
    lo0,la0,lo1,la1=box;b=(mx(lo0),my(la1),mx(lo1),my(la0));sat=mosaic('sat',z,*b);W,H=sat.size
    x=b[0]+(np.arange(W)+.5)/W*(b[2]-b[0]);y=b[1]+(np.arange(H)+.5)/H*(b[3]-b[1]);lon=x*360-180;lat=np.degrees(np.arctan(np.sinh(np.pi*(1-2*y))));LO,LA=np.meshgrid(lon,lat);e=smp(k,LA,LO)
    m=40075000*math.cos(math.radians((la0+la1)/2))*(b[2]-b[0])/W;c=paint(np.asarray(sat).astype(np.float32)/255,e,m,kind);Image.fromarray((c*255).astype(np.uint8)).save(f'data/{name}.jpg',quality=92)
    yy=np.minimum(np.arange(H),np.arange(H)[::-1])/fe;xx=np.minimum(np.arange(W),np.arange(W)[::-1])/fe;a=np.clip(np.minimum(yy[:,None],xx[None]),0,1);a=a*a*(3-2*a);Image.fromarray((a*255).astype(np.uint8)).resize((W//4,H//4)).save(f'data/{name}_a.png')
    gw=100;gh=round(gw*H/W);np.zeros(gw*gh,'<f4').tofile(f'data/{name}.bin');meta[name]=dict(box=b,gw=gw,gh=gh,w=W,h=H,mg=fe*(lo1-lo0)/W*1.55,lon=[lo0,lo1],lat=[la0,la1]);print(name,W,H,'m/px',round(m,1),flush=True)
def wide(name,box,z=11,fe=520):
    lo0,la0,lo1,la1=box;b=(mx(lo0),my(la1),mx(lo1),my(la0));sat=mosaic('sat',z,*b);W,H=sat.size;e=elev(mosaic('ele',z,*b));m=40075000*math.cos(math.radians((la0+la1)/2))*(b[2]-b[0])/W
    ls=np.asarray(sat).astype(np.float32)/255;c0,_,_=colour(sat,e,m/1000);sea=gf((e<=0.5).astype(np.float32),1.2)[...,None];sea=np.clip(sea*2-.5,0,1);c=paint(ls,np.maximum(e,0),m,'fo');c=c*(1-sea)+c0*sea
    Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'data/{name}.jpg',quality=92)
    yy=np.minimum(np.arange(H),np.arange(H)[::-1])/fe;xx=np.minimum(np.arange(W),np.arange(W)[::-1])/fe;a=np.clip(np.minimum(yy[:,None],xx[None]),0,1);a=a*a*(3-2*a);Image.fromarray((a*255).astype(np.uint8)).resize((W//4,H//4)).save(f'data/{name}_a.png')
    gw=120;gh=round(gw*H/W);np.zeros(gw*gh,'<f4').tofile(f'data/{name}.bin');meta[name]=dict(box=b,gw=gw,gh=gh,w=W,h=H,mg=0,lon=[lo0,lo1],lat=[la0,la1]);print(name,W,H,'m/px',round(m,1),flush=True)
MD={}
def model(name,k,kind,la,lo,r,z=14,N=301,px=2400):
    cx,cy=111.32*math.cos(math.radians(la)),110.6
    q=np.linspace(-r,r,N);X,Y=np.meshgrid(q,q[::-1]);h=smp(k,la+Y/cy,lo+X/cx,3);h.astype('<f4').tofile(f'data/m_{name}.bin')
    q=(np.arange(px)+.5)/px*2*r-r;X,Y=np.meshgrid(q,q[::-1]);LA,LO=la+Y/cy,lo+X/cx;e=smp(k,LA,LO,3)
    b=(mx(LO.min()),my(LA.max()),mx(LO.max()),my(LA.min()));sat=np.asarray(mosaic('sat',z,*b)).astype(np.float32)/255
    u=((LO+180)/360-b[0])/(b[2]-b[0])*sat.shape[1]-.5;yy=(1-np.log(np.tan(np.pi/4+np.radians(LA)/2))/np.pi)/2;v=(yy-b[1])/(b[3]-b[1])*sat.shape[0]-.5
    s=np.stack([map_coordinates(sat[...,i],[v,u],order=1,mode='nearest') for i in range(3)],-1);c=paint(s,e,2000*r/px,kind)
    Image.fromarray((c*255).astype(np.uint8)).save(f'data/m_{name}.jpg',quality=92);i=np.argmax(np.where(X*X+Y*Y<r*r,e,0));MD[name]=dict(lat=la,lon=lo,r=r,n=N,max=float(e.max()),min=float(np.where(X*X+Y*Y<r*r,e,9e9).min()));print(name,MD[name],flush=True)
w=sys.argv[1:]
if 'wide' in w or not w:
    pass
import os
J=dict(M=lambda:wide('M',(123.75,6.45,126.35,9.15)),N=lambda:wide('N',(120.05,15.75,121.75,17.45)),Q=lambda:close('Q','bk','fo',(124.60,7.76,125.10,8.32)),U=lambda:close('U','ap','ap',(125.05,6.78,125.50,7.20)),V=lambda:close('V','pu','pu',(120.70,16.40,121.10,16.80)),
 kal=lambda:model('kal','bk','fo',7.9553,124.8022,7.5),kit=lambda:model('kit','bk','fo',8.128,124.9203,8.0),pul=lambda:model('pul','pu','pu',16.5978,120.8989,7.0),apo=lambda:model('apo','ap','ap',6.9875,125.2708,8.0),eve=lambda:model('eve','ev','ev',27.9882,86.9254,9.0))
for a,k,q,la,lo in[('b5','bk','fo',7.9553,124.8022),('b4','bk','fo',8.1394,124.9167),('b3','pu','pu',16.5978,120.8989),('b2','bk','fo',8.1169,124.9239),('b1','ap','ap',6.9875,125.2708)]:J[a]=(lambda a=a,k=k,q=q,la=la,lo=lo:model(a,k,q,la,lo,2.4,N=181,px=1100))
for n in(w or J):J[n]()
json.dump(meta,open(f'data/meta_{"_".join(w)}.json','w'));json.dump(MD,open(f'data/md_{"_".join(w)}.json','w'))
