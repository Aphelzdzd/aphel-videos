BREATH=[w('#10'),w('Pero'),w('Mall'),w('Kaya'),w('Eh')]
#--
add('stamp',.03,.5); add('whoosh_long',w('ilalatag')-.15,.42)
for i in range(6): add('pop',w('ilalatag')+.05+i*.09,.28)
add('grow',w('tatlo')-.05,.35); add('stamp',w('Vatican!')-.08,.5)
S=[w('SM'),w('SM',1),w('Ayala'),w('Gateway'),w('SM',2),w('Festival'),w('Ayala',1)]
for r,s in zip(['#10','#9','#8','#7','#6','Tabla','at'],S): add('whoosh_fast',w(r)-.22,.42); add('pop',w(r)-.02,.30); add('stamp',s-.03,.34)
add('pop',w('Ayala')+.32,.3); add('grow',w('hari')-.12,.4); add('ding',w('hari')+.18,.42); add('ding',w('Festival')+.3,.3); add('ding',w('Ayala',1)+.2,.3)
add('riser',w('Pero')-.35,.26); add('whoosh_long',w('Pero')-.25,.4); add('stamp',w('Vatican')-.38,.45)
for r,s in(('Pangatlo',w('SM',3)),('Pangalawa',w('SM',4))): add('whoosh_fast',w(r)-.2,.4); add('grow',s-.05,.42); add('stamp',s-.03,.45)
add('riser',w('At')-.1,.3); add('whoosh_fast',w('At')-.2,.4); add('boom',w('Mall')-.02,.42); add('stamp',w('Mall')-.03,.5); add('ding',w('Asia!')+.15,.45); add('pop',w('sqm!')+.25,.4)
add('whoosh_long',w('Kaya')-.25,.4); add('pop',w('saan')-.04,.35); add('stamp',w('nag-park!')-.05,.48)
add('whoosh_long',w('Pito')-.5,.42)
for i in range(7): add('pop',w('Pito')+.28+i*.085,.26)
for i in range(3): add('pop',w('tatlo',1)-.02+i*.085,.32)
add('stamp',w('Cebu!',2)-.3,.35)
add('whoosh_fast',w('Eh')-.2,.42); add('pop',w('ikaw')-.04,.35); add('ding',w('pinupuntahan?')+.3,.4)
