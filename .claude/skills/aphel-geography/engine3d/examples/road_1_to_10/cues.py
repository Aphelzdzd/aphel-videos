R=[w(f'R-{i}') for i in range(1,10)]+[w('At')]; PE=w('PERO'); IK=w('Ikaw'); PP=[w('papuntang',i) for i in range(10)]
NM=[w('Roxas'),w('Taft'),w('Osmeña'),w('J.P'),w('Ortigas'),w('Aurora'),w('España'),w('Bonifacio'),w('Rizal',1),w('Tabi')]
BREATH=[w('Nandiyan'),R[0],PE,IK]
#--
add('stamp',.03,.5); add('whoosh_long',.1,.34); add('ding',w('ROAD 10!')+.05,.42)
for i in range(9): add('pop',w('ROAD 1')+i*(w('ROAD 9?!')+.05-w('ROAD 1'))/8,.26)
add('riser',w('pangalan')-.55,.24)
for i in range(9): add('pop',w('pangalan')-.02+i*.045,.24)
add('ding',w('na!')+.05,.42); add('whoosh_long',w('Lahat')-.1,.45); add('grow',w('Lahat')+.05,.34); add('stamp',w('Maynila!')-.02,.34)
for i,t in enumerate(R): add('whoosh_fast',t-.24,.44); add('stamp',t-.04,.44); add('ding',t+.10,.26)
for i,t in enumerate(NM): add('pop',t-.06,.36); add('drag',t+.05,.12)
for i,t in enumerate(PP): add('grow',t+.02,.32); add('drag',t+.25,.10)
D_=['Cavite!','Baclaran!','Alabang!','Pateros!','Cainta!','Marikina!','Fairview!','Bulacan!','Monumento!','Navotas!']
for x in D_: add('ding',w(x)+.12,.34)
add('pop',w('daan')-.3,.32); add('pop',w('hanggang',1)-.08,.34); add('pop',w('NLEX')-.02,.30)
for i in range(3): add('pop',PP[9]+.05+i*.09,.26)
add('riser',PE-.6,.28); add('boom',PE+.02,.40); add('whoosh_long',PE-.2,.42); add('stamp',PE,.4)
for i in range(16): add('pop',w('Ang')-.05+i*.065,.18)
add('riser',w('Bataan!')-.55,.28); add('stamp',w('Bataan!')-.05,.55); add('ding',w('Bataan!')+.12,.44)
add('whoosh_long',IK-.18,.46); add('stamp',IK-.02,.40); add('stamp',w('anong')-.03,.42)
for i in range(10): add('pop',IK+.05+i*.05,.24)
add('ding',w('pauwi?')+.1,.46)
