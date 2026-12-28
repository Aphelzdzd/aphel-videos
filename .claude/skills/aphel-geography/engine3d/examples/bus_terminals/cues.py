BREATH=[w('Hindi'),w('CUBAO!'),w('Cubao!'),w('Pero'),w('Ikaw')]
#--
add('whoosh_long',0,.45); add('stamp',.05,.5)
for k in (.5,1.05,1.35): add('pop',k,.25)
add('boom',w('Hindi'),.6); add('shrink',w('Hindi')+.1,.35)
add('whoosh_long',w('Sabi')-.05,.45); add('ding',w('Sabi')+.28,.55); add('stamp',w('Cavite!'),.5)
add('whoosh_fast',w('Kaya')-.1,.45); 
for i in range(3): add('grow',w('hinati')+i*.12,.35); add('pop',w('hinati')+.12+i*.13,.4)
for a,b in (('Taga-Pangasinan','CUBAO!'),('Taga-Batangas','BUENDIA'),('Taga-Cavite?','PITX')):
    add('whoosh_long',w(a)-.2,.42); add('stamp',w(a),.35); add('boom',w(b),.5); add('ding',w(b)+.08,.4)
    for i in range(4): add('pop',w(a)+.15+i*.13,.22)
add('whoosh_long',w('Eh')-.12,.45); add('grow',w('taga-Bicol?'),.3)
for s in (w('Cubao!'),w('Pasay!',1),w('PITX!')): add('stamp',s,.55); add('drag',s-.05,.3)
add('boom',w('Lahat',1),.5); add('ding',w('Lahat',1)+.1,.4)
add('glitch',w('Pero')-.02,.4); add('whoosh_fast',w('Pero')+.05,.4); add('ding',w('May')-.5,.55); add('grow',w('Dasma-Cubao'),.4); add('stamp',w('Dasma-Cubao'),.4)
add('whoosh_long',w('Kaya',1)-.1,.5)
for i in range(10): add('pop',w('Kaya',1)+.15+i*.09,.24)
add('riser',w('daan')-1.0,.3); add('boom',w('pa-Cubao!'),.55)
add('whoosh_long',w('Ikaw')-.15,.5); add('stamp',w('Ikaw'),.45); add('stamp',w('bumababa?'),.45)
for s in ('Cubao','Pasay','PITX?'): add('stamp',w(s),.5); add('pop',w(s)+.05,.4)
