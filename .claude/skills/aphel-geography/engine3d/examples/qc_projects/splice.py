# new opening line (hook.mp3) in place of the first two lines of the first take (v1/voice.mp3); writes voice.mp3, data/words.json and D
import json,re,subprocess,numpy as np
sr=44100;ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).copy()
v,h=ld('v1/voice.mp3'),ld('hook.mp3');W=json.load(open('v1/words.json'));M=min(x['t'] for x in W if x['l']==2)
e=np.abs(h)>np.abs(h).max()*.02;a,b=np.argmax(e)/sr,(len(e)-np.argmax(e[::-1]))/sr;a=max(0,a-.03)
rms=lambda x:np.sqrt((x[np.abs(x)>np.abs(x).max()*.05]**2).mean());h*=rms(v)/rms(h);pk=np.abs(v).max()
if np.abs(h).max()>pk*1.05:h*=pk*1.05/np.abs(h).max()
c=4.40;h=h[int(a*sr):int(min(len(h)/sr,b+.03)*sr)];n=int(.01*sr);h[-n:]*=np.linspace(1,0,n);t=v[int(c*sr):];gap=np.zeros(int(.16*sr),np.float32)
y=np.concatenate([h,gap,t]);sh=(len(h)+len(gap))/sr-c
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-b:a','192k','voice.mp3'],input=y.tobytes(),check=True)
R=[(.08,.4,'Bakit'),(.48,.56,'may'),(.64,.96,'Project'),(1.04,1.2,'1'),(1.24,1.28,'to'),(1.44,2.08,'8?!')]
N=[dict(t=round(max(0,s-a),3),d=round(max(.05,q-s),3),w=w,l=0,**({'b':1} if w=='8?!' else {})) for s,q,w in R]+[dict(x,t=round(x['t']+sh,3)) for x in W if x['l']>1]
json.dump(N,open('data/words.json','w'),ensure_ascii=False);D=round(40.88+sh,2)
s=open('scene.js').read();open('scene.js','w').write(re.sub(r'(?m)^const D=[\d.]+;',f'const D={D};',s))
s=open('mix.py').read();open('mix.py','w').write(re.sub(r'D=[\d.]+;',f'D={D};',s,count=1));print('hook speech',a,b,'shift',sh,'D',D,'Mga at',M+sh,'len',len(y)/sr)
