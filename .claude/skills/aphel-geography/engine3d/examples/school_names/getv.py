import json,re,subprocess,numpy as np
ID='<generation id>';o=None
def walk(x):
    global o
    if isinstance(x,str):
        if ID in x and x.lstrip().startswith('{'):
            try: walk(json.loads(x))
            except Exception: pass
    elif isinstance(x,dict):
        if x.get('media') and x.get('generation_links'): o=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for l in open('<saved tool result with the word times>'):
    if ID in l: walk(json.loads(l))
subprocess.run(['curl','-sS','--fail','-o','voice_full.mp3',o['generation_links'][0]['fallback_download_url']],check=True)
RAW=o['media'][0]['words'];json.dump(RAW,open('rawwords.json','w'))
sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_full.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
h=441;n=len(a)//h;r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));q=r<np.abs(a).max()*.015
keep=.12;cuts=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        if (j-i)*.01>keep+.03:cuts.append((i*.01+keep*.5,j*.01-keep*.5))
        i=j
    else:i+=1
cuts=[((a+b)/2-(b-a)*.2,(a+b)/2+(b-a)*.2) for a,b in cuts]
print('full',len(a)/sr,'cut',sum(e-s for s,e in cuts),[(round(s,2),round(e,2)) for s,e in cuts])
out=[];p=0;f=int(.004*sr)
for s,e in cuts+[(len(a)/sr,0)]:
    b=a[int(p*sr):int(s*sr)].copy();w=np.linspace(0,1,f);b[:f]*=w;b[-f:]*=w[::-1];out.append(b);p=e
y=np.concatenate(out);L=len(y)/sr;TGT=43.5;K=max(1,L/TGT);print('trimmed',L,'tempo',K)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-af',f'atempo={K:.4f}','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
T=lambda t:(t-sum(max(0,min(t,e)-s) for s,e in cuts))/K
W=[x for x in RAW if x['text'][0]!='['];M={('nineteen','ninety-five'):'1995',('tatlumpung','bilyong'):'₱30 BILYONG',('pitong','daang'):'700+',('R.K',):'RK',('C-5',):'C5',('walong',):'8'}
c=lambda s:s.rstrip('.,:!?"');res=[];i=0
while i<len(W):
    k,s=1,None
    for z in(2,1):
        key=tuple(c(x['text']) for x in W[i:i+z])
        if key in M:k,s=z,M[key];break
    e=W[i+k-1]['text'];tail=re.search(r'[!?]+"?$',e);t=s+(tail.group(0) if tail else '') if s else e.rstrip('.,:')
    t=t.replace('"Gum','“Gum').replace('!"','!”');t0,t1=T(W[i]['start']),T(W[i+k-1]['end'])
    res.append(dict(t=round(t0,3),d=round(max(.05,t1-t0),3),w=t,**({'b':1} if e[-1] in '.,:!?"' else {})));i+=k
json.dump(res,open('data/words.json','w'),ensure_ascii=False);open('words.js','w').write('export default '+json.dumps(res,ensure_ascii=False))
print(' '.join(f"{x['w']}@{x['t']:.2f}" for x in res));print('end',res[-1]['t']+res[-1]['d'])
