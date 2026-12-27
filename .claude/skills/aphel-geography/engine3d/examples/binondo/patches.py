patch('A',3,3,-180,-84,179.999,84,512,0)
patch('B',7,7,107,-2,129,20,560,90)
exec(open('photo.py').read()); exec(open('city_prep.py').read()); import geo
photo('M',10,10,120.1,13.7,121.9,15.3,500,120,soft=2,minpx=400,k=2.2)
photo('L',14,12,120.80,14.42,121.18,14.78,420,200,soft=6,k=1.2,emax=8,minpx=2500)
photo('N',15,13,120.925,14.550,121.030,14.650,300,220,soft=8,emax=.01,k=1.2,minpx=1500)
I=geo.island()
city('../city',(14.5985,120.9755),(1.75,1.75),4096,{1:[I]},isle=list(I.exterior.coords),nobridge=[(14.59573,120.97738,.13)])
json.dump(dict(isle=[[round(a,5),round(b,5)] for a,b in I.exterior.simplify(.00003).coords],walls=geo.walls()),open('data/geo.json','w'))
