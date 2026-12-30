# the three real railway lines (Overture / OpenStreetMap) as one polyline each, with km of every station
import json,math
R=json.load(open('../t6/rail.json'))
def pick(a,b,tol=.0016):
    c=[x for x in R if x['n'] and x['c'] in('light_rail','subway') and math.dist(x['q'][0],a)<tol and math.dist(x['q'][-1],b)<tol]
    return max(c,key=lambda x:len(x['q']))['q']
L1=pick((121.026,14.656),(120.999,14.535))+pick((120.999,14.535),(120.990,14.486))
L2=pick((120.979,14.604),(121.119,14.624))
M3=pick((121.034,14.649),(121.055,14.583))+pick((121.055,14.583),(121.052,14.580))+pick((121.052,14.580),(121.015,14.540))+pick((121.014,14.539),(121.004,14.538))
S={'L1':[('Fernando Poe Jr.',14.65754,121.02114),('Balintawak',14.65742,121.0039),('Monumento',14.65429,120.98388),('5th Avenue',14.64442,120.98354),('R. Papa',14.63604,120.98229),('Abad Santos',14.63064,120.98141),('Blumentritt',14.62273,120.9829),('Tayuman',14.61667,120.98273),('Bambang',14.6111,120.98247),('Doroteo Jose',14.60533,120.98204),('Carriedo',14.59917,120.98136),('Central Terminal',14.5928,120.98162),('United Nations',14.58253,120.98463),('Pedro Gil',14.57657,120.98802),('Quirino',14.57029,120.99155),('Vito Cruz',14.56345,120.99476),('Gil Puyat',14.55416,120.99714),('Libertad',14.54775,120.99862),('EDSA',14.53887,121.00063),('Baclaran',14.53428,120.99835),('Redemptorist-Aseana',14.53028,120.99294),('MIA Road',14.51843,120.99299),('PITX',14.50835,120.99127),('Ninoy Aquino Ave.',14.49888,120.99437),('Dr. Santos',14.48529,120.98958)],
'L2':[('Recto',14.60357,120.98339),('Legarda',14.60088,120.99257),('Pureza',14.6017,121.0051),('V. Mapa',14.60409,121.01712),('J. Ruiz',14.61057,121.0261),('Gilmore',14.61354,121.03415),('Betty Go-Belmonte',14.6186,121.04271),('Cubao',14.6228,121.0529),('Anonas',14.628,121.06473),('Katipunan',14.63106,121.07277),('Santolan',14.62211,121.08598),('Marikina-Pasig',14.62045,121.10064),('Antipolo',14.62477,121.12131)],
'M3':[('North Avenue',14.65219,121.03235),('Quezon Avenue',14.64264,121.03856),('GMA Kamuning',14.63531,121.04332),('Cubao',14.61948,121.05107),('Santolan-Annapolis',14.60775,121.0565),('Ortigas',14.58787,121.05672),('Shaw Boulevard',14.58106,121.05348),('Boni',14.57378,121.04817),('Guadalupe',14.56704,121.04558),('Buendia',14.55437,121.03424),('Ayala',14.54924,121.0279),('Magallanes',14.54192,121.01931),('Taft Avenue',14.53762,121.0017)]}
kx,ky=107.7,110.6
out={}
for k,q in(('L1',L1),('L2',L2),('M3',M3)):
    p=[]
    for lo,la in q:
        if not p or math.hypot((la-p[-1][0])*ky,(lo-p[-1][1])*kx)>.02: p.append([la,lo])
    first,last=S[k][0],S[k][-1]
    if math.hypot((p[0][0]-first[1])*ky,(p[0][1]-first[2])*kx)>.15 and k!='L2': p.insert(0,[first[1],first[2]])
    if math.hypot((p[-1][0]-last[1])*ky,(p[-1][1]-last[2])*kx)>.15: p.append([last[1],last[2]])
    cum=[0]
    for a,b in zip(p,p[1:]): cum.append(cum[-1]+math.hypot((b[0]-a[0])*ky,(b[1]-a[1])*kx))
    st=[]
    for n,la,lo in S[k]:
        best=(9,0)
        for i,(a,b) in enumerate(zip(p,p[1:])):
            ax,ay=(a[1]-lo)*kx,(a[0]-la)*ky;dx,dy=(b[1]-a[1])*kx,(b[0]-a[0])*ky;d2=dx*dx+dy*dy or 1e-9;u=max(0,min(1,-(ax*dx+ay*dy)/d2));e=math.hypot(ax+u*dx,ay+u*dy)
            if e<best[0]: best=(e,cum[i]+u*(cum[i+1]-cum[i]))
        st.append([n,round(best[1],3),round(best[0],3)])
    out[k]=dict(p=p,st=st);print(k,len(p),'km',round(cum[-1],2),'between end stations',round(st[-1][1]-st[0][1],2));print(' ',[(n,round(m,1),e) for n,m,e in st])
json.dump(out,open('data/lines.json','w'),ensure_ascii=False)
