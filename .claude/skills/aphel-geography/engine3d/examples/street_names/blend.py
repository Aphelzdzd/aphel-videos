# the drawn map keeps its sharp streets near the scene and takes the look of the photo towards its edge, so no grey box shows on the flight
import sys,json;s_=open('prep.py').read();exec(s_[:s_.index("from shapely.geometry import shape")])
k=sys.argv[1];m=json.load(open(f'data/L_{k}.meta'));a,o=json.load(open('places.json'))[k];b=m['box']
im=Image.open(f'data/L_{k}.jpg').convert('RGB');W,H=im.size;s=np.asarray(mosaic('sat',13,*b).resize((W//2,H//2),Image.BICUBIC)).astype(np.float32)/255
s=np.clip(s,0,1)**.72;g=s.mean(-1,keepdims=True);s=np.clip(g+(s-g)*1.45,0,1)*np.array([1.04,1.02,.92],np.float32)
x=(b[0]+(b[2]-b[0])*np.arange(W//2)/(W//2)-mx(o))*40075*math.cos(math.radians(a));y=(b[1]+(b[3]-b[1])*np.arange(H//2)/(H//2)-my(a))*40075*math.cos(math.radians(a))
w=np.clip((np.maximum(abs(x)[None],abs(y)[:,None])-1.3)/2.2,0,1);w=(w*w*(3-2*w)*.66)[...,None]
f=lambda z:Image.fromarray(np.clip(z,0,255).astype(np.uint8))
S=f(s*255).resize((W,H),Image.BILINEAR);M=f(w[...,0]*255).resize((W,H),Image.BILINEAR);Image.composite(S,im,M).save(f'data/L_{k}.jpg',quality=90);print(k)
