# rawwords.json (l,text,start,end) + voice_full.mp3 -> shorter pauses, the channel's usual speed-up, words.json, D
import json,re,subprocess,sys,numpy as np
TGT=float(sys.argv[1]) if len(sys.argv)>1 else 36.5
W=json.load(open('rawwords.json'));sr=44100
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_full.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
h=441;n=len(a)//h;r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));q=r<np.abs(a).max()*.015;keep=.22;cuts=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        if (j-i)*.01>keep+.03:cuts.append((i*.01+keep*.5,j*.01-keep*.5))
        i=j
    else:i+=1
out=[];p=0;f=int(.004*sr)
for s,e in cuts+[(len(a)/sr,0)]:
    b=a[int(p*sr):int(s*sr)].copy();w=np.linspace(0,1,f);b[:f]*=w;b[-f:]*=w[::-1];out.append(b);p=e
y=np.concatenate(out);L=len(y)/sr;K=min(1.16,max(1,L/TGT));print('full',len(a)/sr,'trimmed',L,'tempo',K)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-af',f'atempo={K:.4f}','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
T=lambda t:(t-sum(max(0,min(t,e)-s) for s,e in cuts))/K
res=[dict(t=round(T(x['start']),3),d=round(max(.05,T(x['end'])-T(x['start'])),3),w=x['text'].rstrip('.,:'),l=x['l'],**({'b':1} if x['text'][-1] in '.,:!?' else {})) for x in W]
json.dump(res,open('data/words.json','w'),ensure_ascii=False);D=round(res[-1]['t']+res[-1]['d']+1.1,1)
for x in res:print(x['w'],x['t'],end=' | ')
print('\nD',D)
for fn,pat,new in(('scene.js',r'(?m)^const D=[\d.]+;',f'const D={D};'),('mix.py',r'; D=[\d.]+;',f'; D={D};')):
    s=open(fn).read();s,c=re.subn(pat,new,s);assert c==1;open(fn,'w').write(s)
