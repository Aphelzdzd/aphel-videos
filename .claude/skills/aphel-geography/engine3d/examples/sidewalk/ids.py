import pyarrow.parquet as pq
from shapely import wkb
def ids(k):
    n=['Ortigas'] if k=='ort' else []
    o=[wkb.loads(r['geometry']).buffer(.00002) for r in pq.read_table(f'city/{k}/building.parquet',columns=['names','geometry']).to_pylist() if ((r['names'] or {}).get('primary') or '') in n]
    return {1:o} if o else {}
