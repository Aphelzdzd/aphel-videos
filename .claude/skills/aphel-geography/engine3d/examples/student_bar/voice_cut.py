import json,subprocess
SR=44100
S=[(0,3.98,1.15),(3.98,7.78,1.0),(7.78,16.6,1.15),(16.6,18.01,1.0),('p',.12),(18.01,19.56,1.0),(19.56,23.13,1.12),(23.13,24.78,1.04),(24.78,29.86,1.13),(29.86,33.61,1.0),(33.61,35.72,1.08),(35.72,41.17,1.14),(41.17,42.65,1.0),('p',.15),(42.65,45.0,1.0),('p',.2),(45.0,46.44,1.0)]
f=[];n=0;t=0;M=[]
for s in S:
    if s[0]=='p': f.append(f'aevalsrc=0:d={s[1]}:s={SR}[a{n}]');t+=s[1]
    else:
        a,b,k=s; e=f',rubberband=tempo={k}:pitchq=quality:formant=preserved' if k!=1 else ''
        d=(b-a)/k; f.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=mono{e},apad=whole_dur={d:.4f},atrim=0:{d:.4f},afade=t=in:d=0.006,afade=t=out:st={d-.006:.4f}:d=0.006[a{n}]');M.append((a,b,k,t));t+=d
    n+=1
fc=';'.join(f)+';'+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice_src.mp3','-filter_complex',fc,'-map','[o]','-ar',str(SR),'-b:a','192k','voice.mp3'],check=True)
def mp(x):
    for a,b,k,o in M:
        if x<=b+1e-6: return o+max(0,x-a)/k
    return t
W=[]
for x in json.load(open('raw.json')):
    m=(x['start']+x['end'])/2; q=[z for z in M if z[0]<=m<=z[1]+.05][0]; g=lambda v:q[3]+(min(max(v,q[0]),q[1])-q[0])/q[2]
    W.append(dict(t=round(g(x['start']),3),d=round(g(x['end'])-g(x['start']),3),w=x['text'].strip('"').rstrip('.,"')))
json.dump(W,open('data/words.json','w'),ensure_ascii=False); print('speech',round(t,2)); print(' '.join(f"{w['w']}@{w['t']:.2f}" for w in W))
