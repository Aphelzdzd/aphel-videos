# review centers in Overture places inside the 1 km circle -> data/rc.json (run once; needs city/place.parquet)
import pyarrow.parquet as pq,shapely,re,math,json,sys
R=pq.read_table(sys.argv[1]).to_pylist();km=lambda a,b:math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*107.7)
o=(14.6025,120.9895);prc=(14.60488,120.98838);B={}
drop=re.compile(r'PRC\b|Professional Regulation|Teresa|Dioresa|IELTS|NCLEX HAAD|Online Review Support|Technical Support|UE Center',re.I)
key=[('manor','manor'),('resa ','resa'),('sultan','sultan'),('srg','sultan'),('prtc','prtc'),('professional review and training','prtc'),('cbrc','cbrc'),('balita','cbrc'),('pentagon','pentagon'),('smart edge','smartedge'),('ppre','ppre'),('philippine professional review experts','ppre'),('aces','aces')]
for r in R:
    n=(r['names'] or {}).get('primary') or ''
    if not re.search(r'review|CPAR|ReSA\b|PRTC|RaDTECH',n,re.I) or drop.search(n):continue
    g=shapely.from_wkb(r['geometry']);p=(g.y,g.x);c=r.get('confidence') or 0
    if km(p,o)>1:continue
    k=next((b for a,b in key if a in n.lower()+' '),re.sub(r'\W','',n.lower()))
    if k not in B or c>B[k][1]:B[k]=(n,c,p)
P=[(n,p,round(km(p,prc),3)) for n,c,p in B.values() if c>=.5]
print(len(P),'review centers;',sum(d<=.3 for _,_,d in P),'within 300 m of PRC')
Q=[[(p[1]-120.9895)*107.7,(p[0]-14.6025)*110.6] for _,p,_ in P]      # spread the ones in the same building so each pin can be seen
for _ in range(400):
    for i in range(len(Q)):
        for j in range(i):
            dx,dy=Q[i][0]-Q[j][0],Q[i][1]-Q[j][1];d=math.hypot(dx,dy) or 1e-6;m=.034
            if d<m:
                if d<1e-5:dx,dy,d=math.cos(i),math.sin(i),1
                s=(m-d)/2*.5 if d<1 else m/2;Q[i][0]+=dx/d*s;Q[i][1]+=dy/d*s;Q[j][0]-=dx/d*s;Q[j][1]-=dy/d*s
json.dump([dict(c=[round(14.6025+q[1]/110.6,6),round(120.9895+q[0]/107.7,6)],near=d<=.3) for q,(n,p,d) in zip(Q,P)],open('data/rc.json','w'))
print(max(km(p,(14.6025+q[1]/110.6,120.9895+q[0]/107.7)) for q,(n,p,d) in zip(Q,P)),'km largest shift')
