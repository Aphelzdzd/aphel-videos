import pyarrow.parquet as pq,shapely,numpy as np,heapq,math,json
t=pq.read_table('m5/segment.parquet',columns=['class','geometry']);C=t.column('class').to_pylist();G=shapely.from_wkb(t.column('geometry').to_numpy(zero_copy_only=False))
W=dict(motorway=1.6,trunk=.9,primary=.85,secondary=.95,tertiary=1.15,unclassified=1.6,residential=2.0)
A={}
for c,g in zip(C,G):
    if c not in W or g.geom_type!='LineString': continue
    x=shapely.get_coordinates(g)
    if x[:,0].min()>121.10 or x[:,0].max()<120.96 or x[:,1].min()>14.67 or x[:,1].max()<14.55: continue
    P=[(round(a,6),round(b,6)) for a,b in x]
    for p,q in zip(P,P[1:]):
        d=math.hypot((p[0]-q[0])*107.7,(p[1]-q[1])*110.6); 
        for u,v in((p,q),(q,p)): A.setdefault(u,[]).append((v,d*W[c],d))
K=np.array(list(A)); print(len(K))
near=lambda la,lo: tuple(K[np.argmin(((K[:,0]-lo)*107.7)**2+((K[:,1]-la)*110.6)**2)])
S=dict(upd=(14.6549,121.0585),admu=(14.6402,121.0745),ust=(14.6072,120.9895),ue=(14.6011,120.9893),map=(14.5905,120.9772),plm=(14.5872,120.9757),upm=(14.5787,120.9846),dls=(14.5650,120.9940))
def go(a,b):
    D={a:0};F={};Q=[(0,a)];Z=set()
    while Q:
        d,u=heapq.heappop(Q)
        if u in Z: continue
        Z.add(u)
        if u==b: break
        for v,w,_ in A[u]:
            if d+w<D.get(v,9e9): D[v]=d+w;F[v]=u;heapq.heappush(Q,(D[v],v))
    if b not in D: return None
    o=[b]
    while o[-1]!=a:o.append(F[o[-1]])
    return o[::-1]
ks=list(S);N=[near(*S[k]) for k in ks];R=[]
for i in range(7):
    p=go(N[i],N[i+1]); print(ks[i],ks[i+1],p and len(p),p and round(sum(math.hypot((a[0]-b[0])*107.7,(a[1]-b[1])*110.6) for a,b in zip(p,p[1:])),2),'km')
    q=shapely.simplify(shapely.LineString(p),.00012); R.append([[round(y,5),round(x,5)] for x,y in q.coords])
json.dump(R,open('p/data/route.json','w'));print([len(r) for r in R])
