# python3 getv.py : voice_full.mp3 + rawwords.json ([{text,start,end}]) -> voice.mp3 + data/words.json + D. Only silence is shortened, then one light tempo change
import json,re,subprocess,numpy as np
RAW=json.load(open('rawwords.json'));sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_full.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
TG=0;Ws=[]
for x in RAW:
    s=x['text'].strip()
    if s.startswith('['):TG=1
    if not TG and re.search(r'\w',s):Ws.append(x)
    if s.endswith(']'):TG=0
Ln=[len(l.split()) for l in open('lines.txt').read().strip().split('\n')];BD=[Ws[sum(Ln[:n])]['start'] for n in(3,4,6,8,10,12,13,15)]     # before a flight the natural pause stays longer
h=441;n=len(a)//h;r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));q=r<np.abs(a).max()*.015;keep=.22;cuts=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        k=.05 if i==0 else .46 if any(abs(j*.01-b)<.12 for b in BD) else keep
        if (j-i)*.01>k+.03:cuts.append((i*.01+(0 if i==0 else k*.55),j*.01-k*.45))
        i=j
    else:i+=1
out=[];p=0;f=int(.004*sr)
for s,e in cuts+[(len(a)/sr,0)]:
    b=a[int(p*sr):int(s*sr)].copy()
    if len(b)>2*f: w=np.linspace(0,1,f);b[:f]*=w;b[-f:]*=w[::-1]
    out.append(b);p=e
y=np.concatenate(out);L=len(y)/sr;K=min(1.16,max(1,L/33.0));print('full',len(a)/sr,'trimmed',round(L,2),'tempo',round(K,3))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-af',f'atempo={K:.4f}','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
T=lambda t:(t-sum(max(0,min(t,e)-s) for s,e in cuts))/K
W=[];tag=0
for x in RAW:
    s=x['text'].strip()
    if s.startswith('['):tag=1
    if not tag and re.search(r'\w',s):W.append(x)
    if s.endswith(']'):tag=0
E=[(i,w) for i,l in enumerate(open('lines.txt').read().strip().split('\n')) for w in l.split()];N=lambda s:re.sub(r'\W','',s.lower())
assert len(E)==len(W),(len(E),len(W),[x['text'] for x in W])
res=[]
NUM={'5':'five','4':'four','3':'three','2':'two','1':'one'}
for (i,w),x in zip(E,W):
    if N(NUM.get(N(w),w)).replace('-','')!=N(x['text'].replace('-','')):print('DIFF',w,x['text'])
    t0,t1=T(x['start']),T(x['end']);res.append(dict(t=round(max(0,t0),3),d=round(max(.05,t1-t0),3),w=w.rstrip('.,:'),l=i,**({'b':1} if w[-1] in '.,:!?' else {})))
json.dump(res,open('data/words.json','w'),ensure_ascii=False);D=round(res[-1]['t']+res[-1]["d"]+1.3,2)
s=open('scene.js').read();open('scene.js','w').write(re.sub(r'(?m)^const D=[\d.]+;',f'const D={D};',s));print('D',D)
for k in range(20):print(k,' '.join(f"{x['w']}@{x['t']:.2f}" for x in res if x['l']==k))
