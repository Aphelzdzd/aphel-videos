import os,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,pyarrow.parquet as pq,urllib.parse as u
p=u.urlparse(os.environ['HTTPS_PROXY']);po={'scheme':'http','host':p.hostname,'port':p.port}
if p.username: po.update(username=u.unquote(p.username),password=u.unquote(p.password or ''))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=places/type=place/',filesystem=S,format='parquet')
print(d.schema.names)
f=(pc.field('bbox','xmin')<126.7)&(pc.field('bbox','xmax')>116.8)&(pc.field('bbox','ymin')<21.3)&(pc.field('bbox','ymax')>4.5)
W=pq.ParquetWriter('ph.parquet',None) if 0 else None
cols=[c for c in('names','taxonomy','basic_category','confidence','bbox','addresses','operating_status') if c in d.schema.names];print(cols,d.schema.field('taxonomy').type if 'taxonomy' in cols else '')
n=0;k=[]
for b in d.scanner(columns=cols,filter=f,batch_size=50000).to_batches():
    n+=b.num_rows
    nm=pc.utf8_lower(pc.struct_field(b.column('names'),'primary'));cat=pc.fill_null(pc.struct_field(b.column('taxonomy'),'primary'),'') if 'taxonomy' in cols else pc.fill_null(b.column('basic_category'),'')
    m=pc.or_kleene(pc.match_substring_regex(pc.fill_null(nm,''),'sam+g[iy]|samgy|korean (bbq|barb|grill)|gyeopsal|gyupsal'),pc.match_substring(cat,'korean'))
    k+=b.filter(m).to_pylist()
import json;json.dump(k,open('k.json','w'));print('places in box',n,'korean-ish',len(k))
