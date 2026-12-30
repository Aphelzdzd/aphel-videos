T=json.load(open('t0.json')); MO=T['fall']+.25; HD=T['flash']+.42; PU=T['pum']
BREATH=[MO,HD,T['del'],PU]
#--
add('stamp',.03,.5)
for i in range(3): add('pop',.22+i*.16,.34)
add('stamp',T['lah']+.4,.35); add('whoosh_long',T['ust']-.45,.5); add('stamp',T['nm'],.5); add('stamp',T['rule'],.4)
for i in range(6): add('pop',T['rule']+.7+i*.38,.14)
add('riser',MO-1.4,.30); add('boom',MO,.6); add('stamp',MO,.6)
for k in('f1','f2','f4','f3'): add('ding',T[k]-.03,.6); add('pop',T[k]+.12,.4)       # same bell for every "Alam n'yo ba?"
add('whoosh_fast',T['half']-.15,.45); add('stamp',T['half']+.35,.4); add('whoosh_long',T['f1b']-.1,.45); add('pop',T['f1b']+.65,.4); add('whoosh_long',T['old']-.15,.5); add('stamp',T['old']+1.0,.5)
add('whoosh_fast',T['ftn']-.3,.42); add('stamp',T['bawi'],.45)
for i in range(12): add('pop',T['lig']+i*.16,.12+.05*(i%3))
add('ding',T['fw']+.15,.5)
for a,b in((T['r1'],T['obl']),(T['r2'],T['bng'])):
    add('whoosh_long',a-.1,.45); add('whoosh_fast',b-.9,.4); t=a+1.1
    while t<b-1.1: add('pop',t,.11); t+=.40
add('stamp',T['obl']-.05,.5); add('stamp',T['obl']+.3,.35); add('riser',T['flash']-1.3,.28); add('whoosh_fast',T['flash']-.05,.5); add('stamp',HD,.6); add('boom',HD,.45)
add('shrink',T['f2']+.15,.35)
for i in range(18): add('pop',T['f2']+1.35+i*.11,.2+.06*(i%3))
add('stamp',T['mag'],.55)
add('whoosh_fast',T['snk']-.3,.42); add('stamp',T['snk']+.2,.45); add('shrink',T['sink'],.45)
add('whoosh_fast',T['sapa']-.2,.4); add('stamp',T['wal'],.55); add('whoosh_fast',T['wal']+.2,.3)
add('stamp',T['bng'],.45); add('riser',T['look']-1.2,.30); add('whoosh_fast',T['look'],.5); add('boom',T['del'],.6); add('stamp',T['del'],.55)
add('whoosh_long',T['mk']-.3,.4); add('stamp',T['mk']+.1,.35)
add('whoosh_fast',T['gala']-.4,.42); add('stamp',T['gala']+.1,.42)
for i in range(4): add('pop',T['gala']+.25+i*.12,.3)
add('shrink',T['gb']+.35,.35); add('stamp',T['gb'],.35)
add('whoosh_long',T['twist']-.45,.5); add('stamp',T['twist']+.15,.45); add('stamp',T['rec']-.35,.4); add('stamp',T['urb'],.55)
for i in range(3): add('whoosh_fast',T['urb']-.05+i*.2,.24)
add('whoosh_fast',T['card']-.1,.4)
for i in range(20): add('pop',T['kasi']-.55+i*.075,.28)
add('boom',PU,.55); add('stamp',PU,.55)
add('whoosh_long',T['ask']-.4,.45); add('stamp',T['ask']+.05,.45); add('stamp',T['ask']+.35,.5)
for i in range(5): add('pop',T['ask']+.55+i*.1,.35)
add('ding',T['ask']+1.5,.5)
