# sfx.py : music and effects of the silent draft, same mix as the map videos. Run from p17 (needs ENGINE)
import os,sys,wave,numpy as np
sys.path.insert(0,'ENGINE'); import geo_render2 as G; d=os.path.abspath(G._sfx_dir()); sr=44100; IN,IT,FL=126/30,101/30,29/30; WH=IN+5*IT; D=WH+15.2; n=int(D*sr); mix=np.zeros(n,np.float32); C={}
def add(f,t,g):
    a=C.setdefault(f,G.load_audio(f'{d}/{f}.wav',sr)); i=int(max(t,0)*sr); m=min(len(a),n-i)
    if m>0: mix[i:i+m]+=a[:m]*g
m=G.load_audio(f'{d}/music_geo.wav',sr)
while len(m)<n: m=np.concatenate([m,m])
tt=np.arange(n)/sr; env=np.clip(tt/.15,0,1)*np.clip((D-tt)/.7,0,1)
for t in [.05,2.75,WH,WH+3.4,WH+7.65,WH+11.35]: env*=1-.55*np.exp(-((tt-t+.12)/.16)**2)
mix+=m[:n]*env*.42
add('boom',.02,.4); add('stamp',.05,.5); add('pop',.95,.35); add('pop',1.4,.35); add('riser',2.05,.25); add('stamp',2.78,.5); add('ding',2.85,.3); add('whoosh_long',3.2,.45)
for i in range(5):
    a=IN+i*IT; add('whoosh_fast',a-.1,.4); add('ding',a+.12,.28); add('whoosh_fast',a+FL-.12,.38); add('stamp',a+FL+.02,.4)
    for k in range(5): add('pop',a+FL+.25+k*.42,.10)
add('boom',IN+4*IT+FL,.35); w=lambda x:WH+x
add('whoosh_long',w(-.2),.45); add('stamp',w(.15),.5); add('whoosh_long',w(1.5),.4); add('pop',w(1.65),.35); add('grow',w(2.45),.45); add('stamp',w(3.5),.5); add('boom',w(3.52),.35)
for k in range(12): add('pop',w(4.75+k*.14),.16)
add('stamp',w(6.45),.5); add('whoosh_long',w(7.5),.42); add('ding',w(7.72),.4)
for x in(8.3,9.35,9.95): add('whoosh_fast',w(x-.12),.3); add('pop',w(x),.45); add('ding',w(x+.05),.22)
add('whoosh_long',w(11.2),.42); add('stamp',w(11.42),.45); add('grow',w(12.4),.35); add('pop',w(13.5),.5); add('pop',w(13.8),.5); add('ding',w(14.1),.4)
mix*=.70/np.abs(mix).max()
with wave.open('../side/out/bed.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype(np.int16).tobytes())
print(round(D,2),'s rms',round(float(np.sqrt((mix**2).mean())),3))
