import pyarrow as pa,pyarrow.parquet as pq,sys
for n,c in dict(building=['id','names','height','num_floors','is_underground','bbox','geometry'],segment=['id','names','subtype','class','bbox','geometry'],water=['id','names','subtype','class','bbox','geometry'],land_use=['id','names','subtype','class','bbox','geometry']).items():
    a=pq.read_table(f'../../p15/city/metro/{n}.parquet',columns=c); b=pa.concat_tables([pq.read_table(f'../{d}/{n}.parquet',columns=c) for d in('mid','south')]); s=set(a.column('id').to_pylist())
    _x=b.column('id').to_pylist();_k=[];_z=set()
    for i in _x: _k.append(i not in _z); _z.add(i)
    b=b.filter(pa.array(_k)); b=b.filter(pa.array([i not in s for i in b.column('id').to_pylist()])); t=pa.concat_tables([a.cast(b.schema) if a.schema!=b.schema else a,b]); pq.write_table(t,f'../m5/{n}.parquet'); print(n,t.num_rows)
