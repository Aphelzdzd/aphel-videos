import pickle,json,sys
from shapely import wkb,make_valid
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union,transform
K=lambda x,y,z=None:((x-121.02)*107.66,(y-14.70)*110.6)
D={}
for n,s,c,g in pickle.load(open('div.pkl','rb')):
    if c=='land' and n in('Caloocan','Quezon City','Valenzuela','Malabon','Navotas','Manila','Marikina','San Juan','Mandaluyong','Meycauayan','San Jose del Monte'):D[n]=make_valid(transform(K,wkb.loads(g)))
B=[(n,make_valid(transform(K,wkb.loads(g)))) for n,s,c,g in pickle.load(open('brgy.pkl','rb')) if s=='microhood' or n in('Masambong','Mariblo','Manresa','Damar')]
QC=D['Quezon City'];q=[(n,g) for n,g in B if g.area>.05 and g.representative_point().within(QC)]
if len(sys.argv)>1:
    for n,g in sorted(q,key=lambda a:-a[1].centroid.y):print(n,round(g.centroid.x,1),round(g.centroid.y,1),round(g.area,1),end='; ')
    sys.exit()
P39='Unang Sigaw,Balong Bato,Balong-Bato,Apolonio Samson,Balingasa,Pag-Ibig sa Nayon,Pag-ibig sa Nayon,Manresa,Damar,Masambong,San Jose,Paang Bundok,Salvacion,N.S. Amoranto,Lourdes,Maharlika,Santa Teresita,Saint Peter,St. Peter,Siena,Sienna,Santo Domingo,Santo Domingo (Matalahib),Talayan,Tatalon,San Isidro Labrador,Doña Josefa,San Antonio,Del Monte,Mariblo'.split(',')
P48='Baesa,Talipapa,Sangandaan,Sauyo,Bagbag,San Bartolome,Gulod,Santa Lucia,Santa Monica,Novaliches Proper,Nagkaisang Nayon,Capri,San Agustin,Kaligayahan,Pasong Putik,Pasong Putik Proper,Greater Lagro,Fairview,North Fairview,Tandang Sora,Culiat,New Era,Pasong Tamo,Bahay Toro'.split(',')
def pick(L,near):
    g=[x for n,x in q if n in L]; print(near,sorted(set(L)-{n for n,_ in q})); return unary_union([x.buffer(.04) for x in g]).buffer(-.03)
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda a:a.area)
fill=lambda g:Polygon(g.exterior)
cal=sorted(D['Caloocan'].geoms,key=lambda a:-a.area);N,So=cal[0],cal[1]
nov=D.get('x');a=pick(P39,'39');b=pick(P48,'48')
# close small holes between the picked barangays and the Caloocan edge
a=fill(big(a.buffer(.25).buffer(-.25)));b=fill(big(b.buffer(.25).buffer(-.25)))
b=b.intersection(QC);a=a.intersection(QC).difference(b);b=fill(big(b));a=fill(big(a))
R=QC.difference(a.buffer(.01)).difference(b.buffer(.01));parts=[p for p in getattr(R,'geoms',[R]) if p.area>.02];print('rest',[round(p.area,2) for p in sorted(parts,key=lambda p:-p.area)][:9])
r=fill(big(R))
# loose scraps go to the piece they touch most
for p in sorted(parts,key=lambda p:-p.area)[1:]:
    if p.buffer(.03).intersection(b).area>p.buffer(.03).intersection(a).area:b=b.union(p.buffer(.02))
    else:a=a.union(p.buffer(.02))
b=fill(big(b));a=fill(big(a))
O=dict(N=N,S=So,P39=a,P48=b,QCR=r,VAL=big(D['Valenzuela']),MAL=big(D['Malabon']),MNL=big(D['Manila']),NAV=big(D['Navotas']))
O={k:big(make_valid(fill(v).simplify(.018))) for k,v in O.items()}
for k,v in O.items():print(k,round(v.area,1),len(v.exterior.coords),[round(c,1) for c in (v.representative_point().x,v.representative_point().y)])
C={n:[round(g.centroid.x,3),round(g.centroid.y,3)] for n,g in q if n in('Baesa','San Bartolome','Bagbag','Apolonio Samson','Balong Bato','Balong-Bato','Unang Sigaw','Salvacion','Paang Bundok','N.S. Amoranto','Bahay Toro')}
print(C)
from shapely.ops import nearest_points
x,y=nearest_points(N,So);print('gap',x.distance(y),x.coords[0],y.coords[0])

from shapely.geometry import box
G={n:g for n,g in q}
PA=O['P39'].intersection(box(-20,-6.05,20,20));PB=O['P39'].difference(box(-20,-6.05,20,20))
P=O['P48'];T={k:big(G[n].intersection(P)) for k,n in dict(BA='Baesa',SB='San Bartolome',BB='Bagbag').items()}
PR=P.difference(unary_union([t.buffer(.004) for t in T.values()]))
scr=[p for p in getattr(PR,'geoms',[PR])];scr.sort(key=lambda p:-p.area);print('PR parts',[round(p.area,2) for p in scr][:6]);PR=scr[0]
for p in scr[1:]:
    k=max(T,key=lambda k:p.buffer(.03).intersection(T[k]).area);T[k]=T[k].union(p.buffer(.012))
A=dict(N=O['N'],S=O['S'],PA=PA,PB=PB,QCR=O['QCR'],VAL=O['VAL'],PR=PR,**T)
A={k:big(make_valid(fill(big(v)).simplify(.012))) for k,v in A.items()}
def un(*k):return big(fill(big(unary_union([A[i].buffer(.06) for i in k]).buffer(-.05))).simplify(.02))
nv=('PR','BA','SB','BB');U=dict(CAL1=un('S','PA','PB'),NOV=un('N',*nv),CAL=un('S','PA','PB','N',*nv),QC0=un('QCR'),QC1=un('QCR','PA','PB'),QC2=un('QCR','PA','PB',*nv),N=un('N'),S=un('S'),VAL=un('VAL'),BA=un('BA'),SB=un('SB'),BB=un('BB'),PA=un('PA'),PB=un('PB'),MID=un(*nv))
# smooth a little so the outline tube does not kink
U={k:big(v.buffer(.05).buffer(-.05)).simplify(.03) for k,v in U.items()}
R=lambda v:[[round(c,3) for c in p] for p in v.exterior.coords][:-1]
json.dump(dict(a={k:R(v) for k,v in A.items()},u={k:R(v) for k,v in U.items()},c={k:[round(v.representative_point().x,2),round(v.representative_point().y,2),round(v.centroid.x,2),round(v.centroid.y,2)] for k,v in {**U,**A}.items()},gap=[x.coords[0],y.coords[0]]),open('p/data/areas.json','w'))
print({k:(round(v.area,1),len(v.exterior.coords)) for k,v in {**A}.items()});print({k:(round(v.area,1),len(v.exterior.coords),round(v.centroid.x,1),round(v.centroid.y,1)) for k,v in U.items()})
