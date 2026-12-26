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
for t in (w('380'),w('100')): env*=1-.55*np.exp(-((tt-t+.12)/.16)**2)       # small breath before each reveal
mix+=m[:n]*env*.30
add('whoosh_long',0,.8); add('stamp',.05,.8); add('boom',.08,.7)              # opening
for t in (w('Kung'),w('Papuntang'),w('Pero'),w('Halos'),w('Isang'),w('Kapitbahay')): add('whoosh_fast',t-.2,.75)
add('pop',w('Japan')-.1,.5); add('ding',w('Totoo'),.5)
for t in (w('Dito'),w('380')+.1,w('100')): add('pop',t+.55,.6)                # Juan lands
add('pop',w('Mavulis')-.1,.4); add('drag',w('Manila',1),.55); add('ding',w('730')+.9,.5)
add('riser',w('380')-.95,.45); add('boom',w('380'),.75); add('ding',w('380')+.9,.55)
add('grow',w('Laoag')-.1,.5); add('glitch',w('teka'),.45)
add('riser',w('100')-.95,.5); add('grow',w('Taiwan'),.55); add('boom',w('100'),.8); add('ding',w('100')+.9,.55)
for t in (w('Japan',2),w('Taiwan',1)): add('pop',t-.1,.5)
add('whoosh_long',w('Passport'),.7); add('shrink',w('kulang'),.45)
if VOICE:
    v=G.load_audio('voice.mp3',sr)[:n]; e=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); k=np.ones(n,np.float32); k[:len(v)]-=.62*np.clip(e/.03,0,1)
    mix=mix*.75*k; mix[:len(v)]+=v*(.8/max(1e-6,np.abs(v).max()))
mix*=.96/max(1e-6,np.abs(mix).max())
with wave.open('bed.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype(np.int16).tobytes())
