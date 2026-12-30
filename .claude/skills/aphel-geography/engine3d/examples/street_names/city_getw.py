import sys,os,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,pyarrow.parquet as pq,urllib.parse as u
p=u.urlparse(os.environ.get('HTTPS_PROXY','http://localhost:3128'));po={'scheme':'http','host':p.hostname,'port':p.port}
if p.username: po.update(username=u.unquote(p.username),password=u.unquote(p.password or ''))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
th,ty=sys.argv[1:3];b=tuple(map(float,sys.argv[3].split(',')))      # base|buildings|transportation|places  type  west,south,east,north
d=ds.dataset(f'overturemaps-us-west-2/release/{os.environ.get('OVERTURE','2026-12-16.0')}/theme={th}/type={ty}/',filesystem=S,format='parquet')
f=(pc.field('bbox','xmin')<b[2])&(pc.field('bbox','xmax')>b[0])&(pc.field('bbox','ymin')<b[3])&(pc.field('bbox','ymax')>b[1])
C={'building':['height','num_floors','geometry'],'segment':['class','geometry'],'land_use':['class','geometry'],'water':['class','geometry']}[ty];t=d.scanner(filter=f,columns=C,batch_size=16384,fragment_readahead=2,batch_readahead=4).to_table();pq.write_table(t,ty+'.parquet');print(ty,t.num_rows,t.column_names)
