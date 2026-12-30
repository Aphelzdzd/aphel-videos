T=dict(ust=3.0,fall=9.0,ftn=11.2,r1=15.8,obl=20.2,flash=23.4,snk=26.0,r2=31.0,bng=35.8,look=38.6,gala=41.6,twist=45.8,card=49.4,ask=53.0)
BREATH=[T['fall'],T['flash'],T['look']+.9,T['card']+1.95]
#--
add('stamp',.03,.5)
for i in range(3): add('pop',.22+i*.16,.34)
add('whoosh_long',2.6,.5); add('stamp',T['ust']+1.0,.5); add('stamp',T['ust']+1.35,.35)
for i in range(8): add('pop',5.3+i*.42,.14)
add('riser',T['fall']-1.4,.30); add('boom',T['fall'],.6); add('stamp',T['fall'],.6); add('ding',T['fall']+.25,.3)
add('whoosh_fast',T['ftn']-.3,.42); add('stamp',T['ftn']+.4,.42)
for i in range(16): add('pop',T['ftn']+.9+i*.22,.12+.05*(i%3))
add('ding',T['ftn']+2.6,.55)
for a,b in((T['r1'],T['obl']),(T['r2'],T['bng'])):
    add('whoosh_long',a-.1,.45); add('whoosh_fast',b-.9,.4); t=a+1.1
    while t<b-1.1: add('pop',t,.11); t+=.40
add('stamp',T['obl']-.05,.5); add('stamp',T['obl']+.3,.35); add('riser',T['flash']-1.3,.28); add('ding',T['flash'],.6); add('whoosh_fast',T['flash']-.05,.4); add('stamp',T['flash']+.92,.6); add('boom',T['flash']+.92,.45)
add('whoosh_fast',T['snk']-.3,.42); add('stamp',T['snk']+.35,.45); add('shrink',T['snk']+1.3,.45); add('ding',T['snk']+3.45,.5); add('stamp',T['snk']+3.4,.4)
add('stamp',T['bng'],.45); add('riser',T['look']-1.2,.30); add('whoosh_fast',T['look'],.5); add('boom',T['look']+.9,.6); add('stamp',T['look']+.9,.55)
add('whoosh_fast',T['gala']-.3,.42); add('stamp',T['gala']+.35,.42)
for i in range(4): add('pop',T['gala']+.1+i*.12,.3)
add('shrink',T['gala']+2.0,.35)
add('whoosh_long',T['twist']-.45,.5); add('stamp',T['twist']+1.3,.5); add('ding',T['twist']+1.55,.5)
for i in range(3): add('whoosh_fast',T['twist']+1.5+i*.22,.22)
add('whoosh_fast',T['card']-.1,.4)
for i in range(20): add('pop',T['card']+.55+i*.07,.30)
add('boom',T['card']+1.95,.55); add('stamp',T['card']+1.95,.55)
add('whoosh_long',T['ask']-.4,.45); add('stamp',T['ask']+.1,.45); add('stamp',T['ask']+.35,.5)
for i in range(5): add('pop',T['ask']+.7+i*.12,.35)
add('ding',T['ask']+1.35,.5)
