# rough word times only to build the pictures; the real ones come from the voice
import json,re
t=.05;R=[]
for i,l in enumerate(open('lines.txt').read().strip().split('\n')):
    W=l.split()
    for j,x in enumerate(W):
        d=.075+.058*len(re.sub(r"\W","",x));R.append(dict(t=round(t,3),d=round(d,3),w={'dalawampu':'20','apatnapu':'40'}.get(x,x.rstrip('.,:')),l=i,**({'b':1} if x[-1] in '.,:!?' else {})));t+=d+(.12 if x[-1]==',' else .02)
    t+=.12
json.dump(R,open('data/words.json','w'),ensure_ascii=False);D=round(t+.9,2);print('D',D)
s=open('scene.js').read();s=re.sub(r'(?m)^const D=[\d.]+;',f'const D={D};',s);open('scene.js','w').write(s)
