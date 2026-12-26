import json,os,sys
import numpy as np,wave
sys.path.insert(0,'ENGINE')
import geo_render2 as G; d=os.path.abspath(G._sfx_dir())
W=json.load(open('data/words.json')); D=W[-1]['t']+W[-1]['d']+1.3; open('data/dur.txt','w').write(f'{D:.3f}')
sr=44100; n=int((D+.3)*sr); mix=np.zeros(n,np.float32); C={}
VOICE=os.path.exists('voice.mp3')      # James, starting at 0 s; words.json must hold this file's real word times
w=lambda s,k=0:[x['t'] for x in W if x['w']==s][k]
def add(f,t,g):
    a=C.setdefault(f,G.load_audio(f'{d}/{f}.wav',sr)); i=int(max(t,0)*sr); m=min(len(a),n-i); mix[i:i+m]+=a[:m]*g
m=G.load_audio(f'{d}/music_geo.wav',sr)
while len(m)<n: m=np.concatenate([m,m])
tt=np.arange(n)/sr; env=np.clip(tt/.15,0,1)*np.clip((D-tt)/.7,0,1)
BREATH=[]; cues=open('cues.py').read()      # cues.py: BREATH=[times]; then add('sound',time,gain) lines
exec(cues.split('#--')[0])
for t in BREATH: env*=1-.55*np.exp(-((tt-t+.12)/.16)**2)
mix+=m[:n]*env*.30
exec(cues)
if VOICE:
    v=G.load_audio('voice.mp3',sr)[:n]; e=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); k=np.ones(n,np.float32); k[:len(v)]-=.62*np.clip(e/.03,0,1)
    mix=mix*.42*k; mix[:len(v)]+=v*(.8/max(1e-6,np.abs(v).max()))
mix*=.96/max(1e-6,np.abs(mix).max())
with wave.open('bed.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype(np.int16).tobytes())
