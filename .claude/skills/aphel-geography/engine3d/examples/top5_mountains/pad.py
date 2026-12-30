# a short breath of silence before each flight, cut in at the quietest moment
import json,re,subprocess,numpy as np
sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
W=json.load(open('data/words.json'));cut=[]
for n,g in((3,.2),(4,.25),(6,.3),(8,.3),(10,.25),(12,.2),(13,.2),(14,.15),(15,.25)):
    i=[k for k,x in enumerate(W) if x['l']==n][0];t=W[i]['t'];s=[(np.sqrt((a[int((t-d)*sr)-220:int((t-d)*sr)+220]**2).mean()),t-d) for d in np.arange(-.03,.30,.01)];r,p=min(s);cut.append((p,g));print(n,round(t,2),'quiet at',round(p,2),'level',round(float(r/np.abs(a).max()),4))
o=[];q=0;f=int(.006*sr)
for p,g in cut+[(len(a)/sr,0)]:
    b=a[int(q*sr):int(p*sr)].copy();w=np.linspace(0,1,f);b[:f]*=w;b[-f:]*=w[::-1];o+=[b,np.zeros(int(g*sr),np.float32)];q=p
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-b:a','192k','voice.mp3'],input=np.concatenate(o).tobytes(),check=True)
for x in W:x['t']=round(x['t']+sum(g for p,g in cut if x['t']+.04>=p),3)
json.dump(W,open('data/words.json','w'),ensure_ascii=False);D=round(W[-1]['t']+W[-1]['d']+1.4,2);s=open('scene.js').read();open('scene.js','w').write(re.sub(r'(?m)^const D=[\d.]+;',f'const D={D};',s));print('D',D,[round(x['t'],2) for x in W if x is W[0] or x['l']!=W[W.index(x)-1]['l']])
