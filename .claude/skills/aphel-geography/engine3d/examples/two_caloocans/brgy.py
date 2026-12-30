import re
s=open('d.py').read()
s=s.replace("b['xmax']-b['xmin']<.6 and n and r['subtype'] in('locality','county','localadmin','region','macrocounty')","n and r['subtype'] in('neighborhood','macrohood','microhood','borough')").replace('div.pkl','brgy.pkl').replace("ymin')<14.82","ymin')<14.79").replace("ymax')>14.5","ymax')>14.6").replace("<121.2)","<121.14)")
s=s[:s.index("K=lambda")]+"print(len(out))\nK=lambda x,y:((x-121.0)*107.65,(y-14.7)*110.63)\nprint(', '.join(sorted(n+'|'+s[:3]+'|'+str(round(wkb.loads(g).area*11909,1)) for n,s,c,g in out)))"
exec(s)
