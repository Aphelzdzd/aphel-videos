import os,json,time,sys,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,pyarrow.parquet as pq,urllib.parse as u
from concurrent.futures import ThreadPoolExecutor
p=u.urlparse(os.environ['HTTPS_PROXY']);po={'scheme':'http','host':p.hostname,'port':p.port}
if p.username: po.update(username=u.unquote(p.username),password=u.unquote(p.password or ''))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt'); t0=time.time()
PL={'moa':(120.955,14.497,121.019,14.561),'cebu':(123.840,10.245,123.955,10.350),'ala':(121.000,14.375,121.085,14.460),'fair':(121.022,14.700,121.092,14.768)}
K={'building':['names','height','num_floors','is_underground','geometry','bbox'],'segment':['names','class','geometry'],'land_use':['names','subtype','class','geometry'],'water':['names','subtype','class','geometry'],'place':['names','categories','geometry']}
def kind(a):
    th,ty=a; d=ds.dataset(f"overturemaps-us-west-2/release/{os.environ.get('OVERTURE','2026-12-16.0')}/theme={th}/type={ty}/",filesystem=S,format='parquet')
    def one(k):
        o=f'city/{k}/{ty}.parquet'
        if os.path.exists(o): return
        b=PL[k]; f=(pc.field('bbox','xmin')<b[2])&(pc.field('bbox','xmax')>b[0])&(pc.field('bbox','ymin')<b[3])&(pc.field('bbox','ymax')>b[1])
        t=d.to_table(filter=f,columns=K[ty]); os.makedirs(f'city/{k}',exist_ok=True); pq.write_table(t,o+'.part'); os.rename(o+'.part',o); print(f'{time.time()-t0:5.0f}s',k,ty,t.num_rows,flush=True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,PL))
with ThreadPoolExecutor(5) as ex: list(ex.map(kind,[('buildings','building'),('transportation','segment'),('base','land_use'),('base','water'),('places','place')]))
print('GOT')
