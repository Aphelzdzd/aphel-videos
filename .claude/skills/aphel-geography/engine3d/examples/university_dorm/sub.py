import pyarrow.parquet as pq,pyarrow.compute as pc
b=(121.041,14.631,121.084,14.670)
for n in('building','segment','water','land_use'):
    t=pq.read_table(f'city/metro/{n}.parquet'); q=t.column('bbox').combine_chunks(); f=lambda k:pc.struct_field(q,k)
    m=pc.and_(pc.and_(pc.less(f('xmin'),b[2]),pc.greater(f('xmax'),b[0])),pc.and_(pc.less(f('ymin'),b[3]),pc.greater(f('ymax'),b[1]))); pq.write_table(t.filter(m),f'city/upd2/{n}.parquet'); print(n,m.true_count if hasattr(m,'true_count') else '')
