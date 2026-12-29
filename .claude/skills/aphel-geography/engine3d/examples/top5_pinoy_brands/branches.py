import os,json,re,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,urllib.parse as u
p=u.urlparse(os.environ['HTTPS_PROXY']);po={'scheme':'http','host':p.hostname,'port':p.port}
if p.username: po.update(username=u.unquote(p.username),password=u.unquote(p.password or ''))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=places/type=place/',filesystem=S,format='parquet')
f=(pc.field('bbox','xmin')>116.5)&(pc.field('bbox','xmax')<127)&(pc.field('bbox','ymin')>4.5)&(pc.field('bbox','ymax')<21.5)
R=[]
for b in d.scanner(columns=['names','bbox','basic_category','confidence','addresses'],filter=f,batch_size=50000,batch_readahead=4,fragment_readahead=2).to_batches():
    nm=pc.utf8_lower(pc.fill_null(pc.struct_field(b.column('names'),'primary'),''))
    m=pc.match_substring_regex(nm,r'jollibee|potato corner|mcdonald')
    for r in b.filter(m).to_pylist(): R.append([r['names']['primary'],round(r['bbox']['ymin'],5),round(r['bbox']['xmin'],5),r['basic_category'],r['confidence'],((r['addresses'] or [{}])[0] or {}).get('locality')])
json.dump(R,open('shops.json','w'),ensure_ascii=False);print(len(R))
