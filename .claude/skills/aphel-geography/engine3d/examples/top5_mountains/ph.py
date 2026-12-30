# H: the whole country, bright land with a glowing coast on a deep blue sea, for the opening
import json
s=open('maps.py').read();exec(s[:s.index("def close(")].split("meta=json.load")[0])
from shapely.geometry import shape
from scipy.ndimage import binary_dilation
D=json.load(open('data/meta.json'));q=D['P'];b=q['box'];W,H=q['w'],q['h'];z=9
e=elev(mosaic('ele',z,*b).resize((W,H),Image.BILINEAR));sat=np.asarray(mosaic('sat',z,*b).resize((W,H),Image.BICUBIC)).astype(np.float32)/255
im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
for f in json.load(open('/home/user/aphel-videos/.claude/skills/aphel-geography/data/ph_provinces.geojson'))['features']:
    g=shape(f['geometry'])
    for p in getattr(g,'geoms',[g]):d.polygon([((mx(a)-b[0])/(b[2]-b[0])*W,(my(c)-b[1])/(b[3]-b[1])*H) for a,c in p.exterior.coords],fill=255)
ph=np.asarray(im)>0;near=binary_dilation(ph[::4,::4],iterations=6).repeat(4,0).repeat(4,1)[:H,:W];near=np.pad(near,((0,H-near.shape[0]),(0,W-near.shape[1])));ph=(ph|((e>1.5)&near)).astype(np.float32);ph=gf(ph,.8)[...,None]
m=40075000*math.cos(math.radians(12.4))*(b[2]-b[0])/W;c=paint(sat,np.maximum(gf(e,.6),0),m/2.6,'fo',dt=.0);g=c.mean(-1,keepdims=True);c=np.clip((g+(c-g)*1.12)*np.array([.74,.90,.72]),0,1)
base=np.asarray(Image.open('data/P.jpg').convert('RGB')).astype(np.float32)/255;base=np.stack([gf(base[...,i],2.4) for i in range(3)],-1);land=(gf((e>.5).astype(np.float32),1)[...,None]);sea=base*np.array([.62,.80,1.0]);sea=sea*(1-land)+base*.45*land
g1=gf(ph[...,0],5)[...,None];g2=gf(ph[...,0],26)[...,None];sea=sea+np.array([.55,.95,1.])*g1*.75+np.array([.05,.35,.55])*np.clip(g2*1.6,0,1)*.6
o=np.clip(sea*(1-ph)+c*ph,0,1);Image.fromarray((o*255).astype(np.uint8)).save('data/H.jpg',quality=92)
fe=200;yy=np.minimum(np.arange(H),np.arange(H)[::-1])/fe;xx=np.minimum(np.arange(W),np.arange(W)[::-1])/fe;a=np.clip(np.minimum(yy[:,None],xx[None]),0,1);a=a*a*(3-2*a);Image.fromarray((a*255).astype(np.uint8)).resize((W//4,H//4)).save('data/H_a.png')
gw,gh=q['gw'],q['gh'];np.zeros(gw*gh,'<f4').tofile('data/H.bin');D['H']=dict(q,mg=0);json.dump(D,open('data/meta.json','w'));print(W,H,round(m))
Image.fromarray((o*255).astype(np.uint8)).resize((W//3,H//3)).save('m.jpg')
