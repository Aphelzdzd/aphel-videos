# python mkwords.py raw.json "sampung libong=10,000" "twenty twenty-one=2021"
# raw.json = the transcription's word list [{"text","start","end"}]; writes data/words.json. Spoken numbers become numerals; times never change.
import json,re,sys
W=[dict(t=x['start'],e=x['end'],w=x['text']) for x in json.load(open(sys.argv[1]))]
for a,b in (m.rsplit('=',1) for m in sys.argv[2:]):
    n=len(a.split())
    for i in range(len(W)-n+1):
        if ' '.join(re.sub(r'[,.]+$','',x['w']) for x in W[i:i+n])==a: W[i:i+n]=[dict(t=W[i]['t'],e=W[i+n-1]['e'],w=b)]; break
    else: print('no match:',a)
for x in W: x['w']=re.sub(r'[.,:]+$','',x['w'])
json.dump([dict(t=x['t'],d=round(x['e']-x['t'],3),w=x['w']) for x in W],open('data/words.json','w'),ensure_ascii=False); print(' '.join(x['w'] for x in W))
