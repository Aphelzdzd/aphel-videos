# real road lines: shortest path through way-points, preferring the edges that carry the route
import heapq,json,collections,re
from shapely.geometry import LineString
import pyarrow.parquet as pq,shapely
R=[((r['names'] or {}).get('primary'),r['class'],r['subclass'],[(x.get('name'),x.get('ref'),x.get('network')) for x in (r['routes'] or [])],shapely.from_wkb(r['geometry']))
   for r in pq.read_table('segment.parquet',columns=['names','subtype','class','subclass','routes','geometry']).to_pylist()
   if r['subtype']=='road' and r['class'] in('motorway','trunk','primary','secondary','tertiary','residential','unclassified')]
def d(a,b):return((b[0]-a[0])**2*107.7**2+(b[1]-a[1])**2*110.6**2)**.5
def tags(n,rt):
    S=set()
    for x in rt:
        m=re.search(r'(Circumferential|Radial) Road (\d+)',x[0] or '')
        if m:S.add(m[1][0]+m[2])
        if x[2]in('PH:N','PH:E') and x[1]:S.add('N'+x[1])
    if n:S.add(n)
    return S
A=collections.defaultdict(list);K=lambda c:(round(c[0],5),round(c[1],5))
for n,k,s,rt,g in R:
    t=tags(n,rt);C=[K(c) for c in g.coords];big=k in('trunk','primary','motorway','secondary')
    for a,b in zip(C,C[1:]):
        w=d(a,b);A[a].append((b,w,t,big));A[b].append((a,w,t,big))
N=list(A)
def near(p,want):
    q=[n for n in N if abs(n[0]-p[1])<.006 and abs(n[1]-p[0])<.006];z=[n for n in q if any(e[2]&want for e in A[n])] or q
    return min(z,key=lambda n:d(n,(p[1],p[0])))
def path(ps,want):
    want=set(want);o=[];P=[near(p,want) for p in ps]
    for s,e in zip(P,P[1:]):
        D={s:0};pr={};H=[(0,s)]
        while H:
            c,u=heapq.heappop(H)
            if u==e:break
            if c>D[u]:continue
            for v,w,t,big in A[u]:
                q=c+w*(1 if t&want else 5 if big else 12)
                if q<D.get(v,1e9):D[v]=q;pr[v]=u;heapq.heappush(H,(q,v))
        else:print('NO PATH',s,e);continue
        L=[e]
        while L[-1]!=s:L.append(pr[L[-1]])
        o+=L[::-1][1 if o else 0:]
    l=LineString(o).simplify(.00006);return [[round(y,5),round(x,5)] for x,y in l.coords],round(sum(d(a,b) for a,b in zip(o,o[1:])),1)
Q={ # way-points (lat,lon), names/routes to follow
'C1':([(14.6005,120.9655),(14.6005,120.991),(14.5832,120.9755)],['C1']),
'C2':([(14.6205,120.9605),(14.6165,120.986),(14.584,121.0025),(14.5642,120.9855)],['C2','N140']),
'C3a':([(14.6400,120.9565),(14.6440,121.004),(14.6035,121.0215)],['C3']),
'C3b':([(14.5710,121.0190),(14.5615,121.0150),(14.5515,120.9865)],['C3']),
'C4':([(14.6500,120.9475),(14.6573,120.984),(14.6560,121.029),(14.6000,121.0595),(14.5490,121.0290),(14.5355,120.985)],['C4']),
'C5':([(14.6920,120.9715),(14.6935,121.0180),(14.6680,121.0335),(14.6740,121.0600),(14.6660,121.0745),(14.6150,121.0715),(14.5880,121.0800),(14.5430,121.0535),(14.5130,121.0330),(14.4965,121.0040),(14.4750,120.9720)],['C5']),
'C6':([(14.4870,121.0470),(14.4890,121.0630),(14.5590,121.1350)],['C6']),
'R1':([(14.5845,120.9750),(14.5350,120.9920),(14.4750,120.9680),(14.4640,120.9350)],['R1']),
'R2':([(14.5920,120.9810),(14.5370,121.0000),(14.4600,120.9680),(14.4200,120.9420)],['R2']),
'R3':([(14.5760,120.9970),(14.4870,121.0450),(14.4000,121.0460)],['R3']),
'R4':([(14.5790,121.0100),(14.5672,121.0250),(14.5480,121.0640)],['Pedro Gil Street','New Panaderos Street','J. P. Rizal Avenue','J. P. Rizal Street','Tejeron Street','N190','Kalayaan Avenue']),
'R5':([(14.5945,121.0270),(14.5740,121.0570),(14.5850,121.0900),(14.5890,121.1350)],['N141','N60','Shaw Boulevard']),
'R6':([(14.6000,120.9930),(14.6200,121.0530),(14.6210,121.0870),(14.6260,121.1200)],['N180','N59']),
'R7':([(14.6040,120.9860),(14.6470,121.0480),(14.6900,121.0870),(14.7300,121.0480)],['R7','N170']),
'R8':([(14.6170,120.9880),(14.6560,121.0000),(14.7300,120.9900)],['N160','E1','NE1','NE5','North Luzon Expressway','A. Bonifacio Avenue','Dimasalang Street','Blumentritt Road']),
'R9':([(14.6030,120.9820),(14.6573,120.9840),(14.7000,120.9660),(14.7600,120.9500)],['N150','N1','MacArthur Highway','Rizal Avenue']),
'R10':([(14.5960,120.9620),(14.6500,120.9475)],['R10','N120'])}
o={k:dict(zip(('p','km'),path(*v))) for k,v in Q.items()}
o['gap']=dict(km=round(d(o['C3a']['p'][-1][::-1],o['C3b']['p'][0][::-1]),2))
for k,v in o.items():print(k,v['km'],len(v.get('p',[])))
json.dump(o,open('rings.json','w'))
