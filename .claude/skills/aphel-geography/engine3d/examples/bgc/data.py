import pickle,json,math
from shapely import wkb
r=pickle.load(open('../golf/bgc.pkl','rb'));nm=lambda x:(x['names'] or {}).get('primary') or ''
c=(121.0509,14.5507);R=[]
for x in r:
    g=wkb.loads(x['geometry']);ok=(x['confidence'] or 0)>=.5 and x['operating_status']!='permanently_closed'
    d=math.hypot((g.x-c[0])*107.737,(g.y-c[1])*110.65)
    if ok and x['basic_category']=='restaurant' and d<=1:R.append([round(g.y,5),round(g.x,5)])
    if 'embass' in (nm(x)+str(x['basic_category'])).lower() and d<1.6:print(nm(x),round(g.y,5),round(g.x,5),x['confidence'],x['basic_category'],x['operating_status'])
print(len(R));json.dump(R,open('data/food.json','w'))
