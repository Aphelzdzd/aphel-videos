import json as _j
WJ=_j.load(open('data/words.json'))
def l(n,x=None): return [q['t'] for q in WJ if q['l']==n and (x is None or q['w'].strip('.,!?')==x)][0]
RIDES=[5,7,10,13,16,19,22,25,28]; ARR=[6,8,11,14,17,20,23,26,29]
BREATH=[l(3),l(6,'GAYA-GAYA'),l(8),l(12),l(14),l(17),l(21,'TINAGO'),l(23),l(26),l(29,'SIGMA'),l(31)]
#--
add('stamp',.03,.5); add('stamp',l(1)-.05,.5); add('whoosh_long',l(2)-.2,.5)
for i in range(4): add('pop',.25+i*.14,.3)
def school(t,b=0):
    add('stamp',t-.05,.55); add('ding',t+.18,.42)
    for i in range(6): add('pop',t+.02+i*.06,.20)
    if b: add('boom',t,.5)
for r,q in zip(RIDES,ARR):                      # the ride: up, small bumps on the road, down
    a,b=l(r)-.32,l(q)-.12; add('whoosh_long',a,.42); add('whoosh_fast',b-.5,.36)
    t=a+1.0
    while t<b-.8: add('pop',t,.10); t+=.42
for i,(nn,xx) in enumerate([(3,None),(6,'GAYA-GAYA'),(8,None),(12,None),(14,None),(17,None),(21,'TINAGO'),(23,None),(26,None),(29,'SIGMA')]): school(l(nn,xx),i in(0,7,9))
add('whoosh_fast',l(4)-.2,.35); add('stamp',l(4)+.1,.42); add('ding',l(4)+.4,.35)          # second school
for i in range(4): add('pop',l(6)-.05+i*.13,.35)
for i in range(3): add('pop',l(8)+.35+i*.45,.22)
add('whoosh_fast',l(9)-.2,.35); add('riser',l(9),.26)
for x in('Armstrong','Aldrin','Apollo'): add('ding',l(9,x)-.05,.42); add('pop',l(9,x),.4)
add('whoosh_long',l(9,'Apollo'),.45)
add('stamp',l(11)-.02,.35)
for i in range(4): add('pop',l(11,'BUHAY')+i*.62,.28)
add('stamp',l(12,'malapit'),.40)
add('pop',l(13,'Pagod')+.35,.35); add('whoosh_fast',l(15)-.1,.35); add('stamp',l(15,'PAHINGA')-.05,.42); add('ding',l(15,'PAHINGA')+.2,.35)
add('pop',l(16)+.2,.35); add('stamp',l(17,'college')+.03,.42); add('whoosh_fast',l(18)-.2,.35); add('stamp',l(18)-.03,.42); add('ding',l(18)+.35,.35)
add('pop',l(20),.35); add('shrink',l(21,'TINAGO')-.12,.5)
for i in range(6): add('pop',l(24)+.05+i*.36,.32)
add('pop',l(26,'huwag'),.4)
for i in range(9): add('pop',l(27)+i*.25,.24)
add('riser',l(29,'pinakamalupit')-.1,.3); add('stamp',l(30)-.03,.42); add('ding',l(30,'Datu'),.4)
add('whoosh_long',l(31)-.38,.5); add('stamp',l(31)-.03,.5)
for i in range(10): add('pop',l(31)+.45+i*.06,.3)
add('stamp',l(31,'pangalan')-.08,.45); add('stamp',l(31,'elementary')-.08,.5); add('ding',l(31,'mo')+.3,.5)
