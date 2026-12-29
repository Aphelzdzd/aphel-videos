import json,re,collections,math
K=json.load(open('k.json'));P=[]
for r in K:
    a=(r['addresses'] or [{}])[0] or {}
    if (a.get('country') or 'PH')!='PH':continue
    if r.get('operating_status') in('permanently_closed','temporarily_closed'):continue
    if (r['confidence'] or 0)<.5:continue
    n=(r['names'] or {}).get('primary') or '';b=r['bbox']
    P.append((n,(b['ymin']+b['ymax'])/2,(b['xmin']+b['xmax'])/2,a.get('locality'),a.get('region'),(r['taxonomy'] or {}).get('primary')))
# merge same name within 60 m
Q=[]
g=collections.defaultdict(list)
for p in P:
    k=re.sub(r'\W','',p[0].lower());c=(k)
    if any(math.hypot((q[1]-p[1])*110.6,(q[2]-p[2])*108)<.15 for q in g[c]):continue
    g[c].append(p);Q.append(p)
S=[p for p in Q if re.search(r'sam+g|gyeop|gyup',p[0],re.I)]
print('korean-ish',len(P),'merged',len(Q),'samgy names',len(S))
print(collections.Counter(p[5] for p in Q).most_common(12))
C={'Quezon City':(14.65,121.05,7),'Manila':(14.595,120.985,4),'Makati':(14.555,121.025,3.5),'Angeles':(15.145,120.57,6),'Baguio':(16.41,120.595,4.5),'Cebu City':(10.32,123.9,7),'Davao City':(7.08,125.6,10),'Friendship Hwy':(15.155,120.558,1.6),'Iloilo':(10.71,122.55,5),'CDO':(8.48,124.64,6)}
for n,(a,b,r) in C.items():
    f=lambda L:sum(math.hypot((p[1]-a)*110.6,(p[2]-b)*110.6*math.cos(math.radians(a)))<r for p in L)
    print(n,'samgy',f(S),'all korean',f(Q))
print(collections.Counter((p[3] or '').title() for p in S).most_common(30))
# densest 500 m circle
def dens(L,r=.5):
    best=[]
    for p in L:
        m=[q for q in L if abs(q[1]-p[1])<.016 and math.hypot((q[1]-p[1])*110.6,(q[2]-p[2])*107)<r];best.append((len(m),round(p[1],4),round(p[2],4),p[3]))
    best.sort(key=lambda b:-b[0]);o=[]
    for b in best:
        if all(math.hypot((b[1]-x[1])*110.6,(b[2]-x[2])*107)>1.5 for x in o):o.append(b)
        if len(o)>=12:break
    return o
print('dens samgy',dens(S));print('dens korean',dens(Q))
print('north',max(S,key=lambda p:p[1]),'south',min(S,key=lambda p:p[1]),'west',min(S,key=lambda p:p[2]),'east',max(S,key=lambda p:p[2]))
json.dump([[round(p[1],5),round(p[2],5),p[0]] for p in S],open('s.json','w'))
import random;random.seed(1);print([p[0] for p in random.sample(S,14)])
for r in (1,1.6): print(r,"km korean",dens(Q,r)[:7])
for nm in ("samgyupsalamat","romantic baboy","premier the samg"): print(nm,sum(nm in p[0].lower() for p in Q))
print(sum(p[1]>=0 for p in S), "provinces/regions", len(set(p[4] for p in S)), collections.Counter(p[4] for p in S).most_common(8))
