import os,json,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,urllib.parse as u
from shapely import wkb;from shapely.ops import transform,nearest_points
p=u.urlparse(os.environ['HTTPS_PROXY']);po={'scheme':'http','host':p.hostname,'port':p.port}
if p.username: po.update(username=u.unquote(p.username),password=u.unquote(p.password or ''))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=divisions/type=division_area/',filesystem=S,format='parquet')
B=pc.field('bbox');f=(pc.field('bbox','xmin')<121.2)&(pc.field('bbox','xmax')>120.9)&(pc.field('bbox','ymin')<14.82)&(pc.field('bbox','ymax')>14.5)&(pc.field('country')=='PH')
R=d.to_table(columns=['names','subtype','class','geometry','bbox'],filter=f).to_pylist()
out=[]
for r in R:
    n=(r['names'] or {}).get('primary');b=r['bbox']
    if b['xmax']-b['xmin']<.6 and n and r['subtype'] in('locality','county','localadmin','region','macrocounty') :out.append((n,r['subtype'],r['class'],r['geometry']))
import pickle;pickle.dump(out,open('div.pkl','wb'))
K=lambda x,y:((x-121.0)*107.65,(y-14.7)*110.63)
for n,s,c,g in out:print(n,s,c,round(transform(lambda x,y,z=None:K(x,y),wkb.loads(g)).area,2))
