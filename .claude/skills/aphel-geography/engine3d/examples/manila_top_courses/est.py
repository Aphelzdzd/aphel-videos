# placeholder word times until James's audio is ready
import json,re
s=re.sub(r'\[[^]]*\]','',open('../script.txt').read()).replace('One hundred percent','100%').replace('Two hundred seventy','270').replace('Fifty-four','54').replace('fifty-four','54').replace('Eighty-nine','89')
L={'100%':1.0,'270':1.0,'54':.55,'89':.6}; t=.12; o=[]
for x in s.split():
    d=L.get(x.rstrip(',')) or .14+.052*len(re.sub(r'\W','',x)); e=x.rstrip('.,'); r=dict(t=round(t,3),d=round(d,3),w=e)
    if x[-1] in '.,!?': r['b']=1
    o.append(r); t+=d+(.16 if x[-1] in '!?' else .06 if x[-1]==',' else .01)
k=40.6/t
for r in o: r['t']=round(r['t']*k,3); r['d']=round(r['d']*k,3)
json.dump(o,open('data/words.json','w'),ensure_ascii=False); print(k,o[-1],[ (r['w'],r['t']) for r in o])
