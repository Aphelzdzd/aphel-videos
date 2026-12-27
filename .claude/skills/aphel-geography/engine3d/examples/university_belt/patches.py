patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,20,560,90)
exec(open('photo.py').read()); exec(open('city_prep.py').read()); import geo
photo('M',10,10,120.1,13.7,121.9,15.3,500,120,soft=2,minpx=400,k=2.2)
photo('L',14,12,120.80,14.42,121.18,14.78,420,200,soft=6,k=1.2,emax=8,minpx=2500)
photo('N',15,13,120.925,14.550,121.030,14.650,300,220,soft=8,emax=.01,k=1.2,minpx=1500)
from shapely.geometry import Polygon as PG
C=geo.campus(); key=[('UST','University of Santo Tomas'),('FEU','Far Eastern University'),('UE','University of the East'),('CEU','Centro Escolar University'),('SAN BEDA','San Beda University'),('NU','National University'),('SAN SEBASTIAN','San Sebastian College - Recoletos'),('ARELLANO','Arellano University'),('LA CONSOLACION','La Consolacion College Manila'),('TIP','Technological Institute of the Philippines - P. Casal Campus'),('NTC','National Teachers College'),('MLQU','Manuel L. Quezon University'),('HOLY SPIRIT','College of the Holy Spirit Manila'),('SANTA CATALINA','Santa Catalina College'),('SANTA RITA','Santa Rita College'),('UM','University of Manila Noli-Fili'),('PCCR','Philippine College of Criminology'),('SAMSON','Samson College of Science and Technology'),('GUZMAN','Guzman Institute Of Technology'),('PERPETUAL','Perpetual Help College of Manila'),('ABE','ABE - International Business College')]
ids={i+1:[C[n].buffer(.00001)] for i,(s,n) in enumerate(key)}
B=city('../city',(14.6020,120.9870),(2.0,1.95),4096,ids)
json.dump(dict(walls=geo.walls(),campus=[dict(s=s,c=[round(C[n].representative_point().y,5),round(C[n].representative_point().x,5)],p=[[round(v[0],5),round(v[1],5)] for v in max(getattr(C[n],'geoms',[C[n]]),key=lambda q:q.area).exterior.simplify(.00003).coords]) for s,n in key]),open('data/geo.json','w'))
photo('Q',12,11,121.55,12.70,122.45,13.80,420,140,soft=7,minpx=400,k=2.2)
W,H=meta['Q']['w'],meta['Q']['h']; overlay('mrq',PR['Marinduque'],meta['Q']['box'],W,H,np.ones((H,W,1),np.float32),None,(60,190,110))
