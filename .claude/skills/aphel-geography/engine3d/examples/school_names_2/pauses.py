import json,re,subprocess,numpy as np
W=json.load(open('rawwords.json'))   # word times made by align.py (local, from the pauses in the audio)
RIDE={5,7,10,13,16,19,22,25,28}
def gap(p,q):                      # silence wanted between two words
    if p['l']==q['l']: return None
    if q['l'] in RIDE: return {16:.95}.get(q['l'],.78)
    if p['l'] in RIDE: return 1.7 if p['l']==19 else 1.15 if p['l']!=16 else .8
    return {31:.95,2:.35,1:.22}.get(q['l'],.24)
sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_full.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
h=220;n=len(a)//h;r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));r=np.convolve(r,np.ones(5)/5,'same');th=np.abs(a).max()*.014
def quiet(t0,t1):                  # longest quiet run around a word border
    i0,i1=int(max(0,t0-.12)*sr/h),int((t1+.12)*sr/h);best=(0,0);i=i0
    while i<i1:
        if r[i]<th:
            j=i
            while j<n and r[j]<th:j+=1
            if j-i>best[1]-best[0]:best=(i,j)
            i=j
        else:i+=1
    return best[0]*h/sr,best[1]*h/sr
ops=[];tot=0
for p,q in zip(W,W[1:]):
    s,e=quiet(p['end'],q['start']);g=gap(p,q);d=e-s
    if g is None: g=min(d,.22)
    if d<=.02: s=e=(p['end']+q['start'])/2 if g>.05 else s
    ops.append((s,e,g if g>.02 else e-s))
seg=[];pos=0;f=int(.005*sr);mp=[];out=0
s0,e0=0,max(0,W[0]['start']-.03);pos=e0;ptr=0;tl=[]
for s,e,g in ops+[(len(a)/sr,len(a)/sr,0)]:
    if s<pos: continue
    b=a[int(pos*sr):int(s*sr)].copy();k=min(f,len(b)//2);ww=np.linspace(0,1,k)
    if k: b[:k]*=ww;b[-k:]*=ww[::-1]
    tl.append((pos,s,out));seg.append(b);out+=len(b)/sr
    z=int(g*sr);seg.append(np.zeros(z,np.float32));out+=z/sr;pos=e
y=np.concatenate(seg)
def T(t):
    for i,(p,s,o0) in enumerate(tl):
        if t<=s or i==len(tl)-1: return o0+max(0,t-p)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
res=[]
for x in W:
    e=x['text'];t0,t1=T(x['start']),T(x['end']);res.append(dict(t=round(t0,3),d=round(max(.05,t1-t0),3),w=e.rstrip('.,:'),l=x['l'],**({'b':1} if e[-1] in '.,:!?' else {})))
json.dump(res,open('data/words.json','w'),ensure_ascii=False);open('words.js','w').write('export default '+json.dumps(res,ensure_ascii=False))
last=None
for x in res:
    if x['l']!=last: print(f"\n{x['l']:2d} {x['t']:6.2f}",end=' ');last=x['l']
    print(x['w'],end=' ')
end=res[-1]['t']+res[-1]['d'];D=round(end+1.0,2);print('\nend',end,'audio',len(y)/sr,'D',D)
s=open('scene.js').read();s=re.sub(r'(?m)^const D=[\d.]+;',f'const D={D};',s);open('scene.js','w').write(s);m=open('mix.py').read();m=re.sub(r'; D=[\d.]+;',f'; D={D};',m);open('mix.py','w').write(m)
