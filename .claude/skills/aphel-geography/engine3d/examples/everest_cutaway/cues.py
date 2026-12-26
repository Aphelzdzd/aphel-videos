hk=w('Kasya!'); S1=w('Ito')-.1; S2=w('Ang')-.1; DR=w('Ihulog')+.12; MA=w('apat')-.1; SB=w('Noong')-.1
BREATH=[hk,w('10,000'),w('Pinoy!'),w('Basura')]
#--
add('whoosh_long',0,.8); add('stamp',.05,.8); add('boom',.08,.6)
add('shrink',hk,.6); add('boom',hk+.2,.8); add('whoosh_fast',w('Lubog')-.15,.5); add('ding',w('Lubog')+.1,.5)
for t in (S1,S2,SB,w('Pero')): add('whoosh_fast',t-.15,.7)
add('pop',w('Emden')-.05,.55); add('pop',w('Siargao')-.1,.5); add('drag',S2+.5,.55); add('ding',w('10,000')+.45,.55)
add('whoosh_long',DR-.4,.6); add('boom',DR+.3,.85); add('grow',w('mahigit'),.5); add('ding',w('kilometro'),.5)
for i in range(4): add('stamp',MA+i*.42+.3,.6)
add('ding',w('lubog'),.55); add('pop',w('unang')-.05,.5); add('riser',w('Pinoy!')-1.0,.5); add('boom',w('Pinoy!'),.75); add('ding',w('Pinoy!')+.1,.6); add('pop',w('Si'),.5)
add('glitch',w('nauna')-.05,.5); add('stamp',w('Basura'),.8); add('shrink',w('Basura')+.15,.5)
