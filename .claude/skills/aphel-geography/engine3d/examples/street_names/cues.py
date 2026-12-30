l=lambda n,x=None:[a['t'] for a in W if a['l']==n and (x is None or a['w'].rstrip('.,!?:')==x)][0]
BREATH=[l(4),l(8),l(11),l(17),l(21),l(26),l(31),l(33)]
#--
l=lambda n,x=None:[a['t'] for a in W if a['l']==n and (x is None or a['w'].rstrip('.,!?:')==x)][0]
add('stamp',.03,.5); add('whoosh_long',l(1)-.8,.5)
for i in range(4): add('pop',.25+i*.14,.35)
def flight(t): add('whoosh_long',t,.42)
def street(t,b=0):
    add('stamp',t-.05,.55); add('ding',t+.18,.42)
    for i in range(6): add('pop',t+.02+i*.06,.2)
    if b: add('boom',t,.5)
add('pop',l(1)+.02,.4); add('pop',l(2)-.05,.55); add('pop',l(3)-.05,.45)
for i in range(4): add('pop',l(3)+.12+i*.22,.28)          # clock
street(l(4),1); add('grow',l(5)-.10,.5); add('ding',l(5)+.15,.45)
flight(l(6)-.28); add('pop',l(6)+.3,.4); add('grow',l(7)-.06,.45); add('pop',l(7)-.05,.55); add('shrink',l(7)+.12,.35); street(l(8))
flight(l(9)-.45); add('pop',l(9)+.25,.4); add('pop',l(10),.4)
for i in range(4): add('pop',l(10,'PARAMDAM')+.05+i*.24,.42)
street(l(11))
for q,s in((12,'PAKIUSAP'),(13,'MANAHIMIK'),(14,'BIGLANG')): add('whoosh_fast',l(q)-.06,.55); street(l(q,s))
add('drag',l(14,'LIKO')-.05,.6); add('boom',l(14,'LIKO')+.02,.4)
flight(l(15)-.45); add('pop',l(15)+.28,.4); add('grow',l(16)-.06,.45); add('pop',l(16)-.05,.5); street(l(17)); add('whoosh_fast',l(18)-.3,.45); add('stamp',l(18,'EDEN')-.05,.5); add('ding',l(18,'EDEN')+.12,.4)
flight(l(19)-.45); add('pop',l(19)+.28,.4); add('pop',l(20)-.05,.5)
for i in range(4): add('stamp',l(20)+.02+i*.09,.28)      # windows open
street(l(21))
for j in range(3): add('pop',l(21)+.35+j*.3,.4)
flight(l(22)-.45); add('pop',l(22)+.25,.4); add('pop',l(23)-.05,.55); add('pop',l(24)-.03,.4); add('pop',l(25)-.03,.5); street(l(26)); add('stamp',l(26,'DOON')-.05,.5)
add('whoosh_fast',l(27)-.25,.45); add('stamp',l(27)-.05,.5); add('ding',l(27)+.4,.5)
flight(l(28)-.45); add('pop',l(28)+.28,.4); add('pop',l(29)-.05,.55); add('pop',l(30),.55); street(l(31),1)
add('whoosh_fast',l(32)-.3,.45); add('stamp',l(32)-.03,.45); add('ding',l(32)+.2,.4); add('ding',l(32)+.4,.4)
add('whoosh_long',l(33)-.4,.5); add('stamp',l(33)-.03,.5)
for i in range(10): add('pop',l(33)+.35+i*.07,.3)
add('stamp',l(33,'pinakakakaibang')-.05,.45); add('stamp',l(33,'pangalan')-.05,.4); add('stamp',l(33,'sa')-.05,.5); add('ding',W[-1]['t']+.3,.5)
