"""Gives a finished voice its rhythm back: only silence is added, the speech itself is never touched.
python voice_rhythm.py "word[#n]=seconds" ...     run in the project folder; reads voice.mp3 and data/words.json, keeps copies as *_flat
word[#n]=0.55 : the pause just BEFORE that word (n = 0 for the first time it is said). Sentence ends get at least 0.32 s by themselves.
A place where James runs two words together has no real gap: it is skipped and reported, never cut."""
import json,sys,os,shutil,subprocess
import numpy as np
SR=44100
for a,b in (('voice.mp3','voice_flat.mp3'),('data/words.json','data/words_flat.json')):
    if not os.path.exists(b): shutil.copy(a,b)
W=json.load(open('data/words_flat.json'))
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_flat.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
h=SR//200; r=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1)); loud=np.percentile(r,90); quiet=loud*.06
want={i+1:.32 for i,w in enumerate(W[:-1]) if w.get('b') or w['w'][-1] in '!?'}
for s in sys.argv[1:]:
    k,v=s.rsplit('=',1); k,n=(k.rsplit('#',1)+['0'])[:2]
    want[[i for i,w in enumerate(W) if w['w']==k][int(n)]]=float(v)
ins=[]
for i,v in sorted(want.items()):
    lo,hi=int((W[i-1]['t']+W[i-1]['d']-.14)*200),int((W[i]['t']+.10)*200); m=lo+int(np.argmin(r[lo:hi]))
    if r[m]>quiet: print('no gap before',W[i]['w'],'- skipped'); continue
    s=e=m
    while r[s-1]<=quiet: s-=1
    while r[e+1]<=quiet: e+=1
    if ins and s*.005<=ins[-1][1]<=(e+1)*.005: continue          # same gap as the word before
    add=v-(e-s+1)*.005
    if add>.02: ins.append((i,(m+.5)*.005,add)); print(f"{W[i-1]['w']} | {W[i]['w']}  {(e-s+1)*.005:.2f} -> {v:.2f}")
out=[];p=0;f=int(.004*SR);ramp=np.linspace(1,0,f,dtype=np.float32)
for _,t,add in ins:
    q=int(t*SR);x=a[p:q].copy();x[-f:]*=ramp
    if p: x[:f]*=ramp[::-1]
    out+=[x,np.zeros(int(add*SR),np.float32)];p=q
x=a[p:].copy()
if p: x[:f]*=ramp[::-1]
y=np.concatenate(out+[x])
for i,w in enumerate(W): w['t']=round(w['t']+sum(add for j,_,add in ins if j<=i),3)
json.dump(W,open('data/words.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
print(f'speech {len(a)/SR:.2f} -> {len(y)/SR:.2f} s, video {W[-1]["t"]+W[-1]["d"]+1.3:.2f} s (never over 45)')
