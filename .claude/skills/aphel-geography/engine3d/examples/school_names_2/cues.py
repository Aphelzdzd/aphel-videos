BREATH=[w('BOLBOLO'),w('GAYA-GAYA'),w('MOONWALK!'),w('BUHAY',1),w('PAHINGA'),w('COLLEGE',1),w('TINAGO!'),w('TALON-TALON!'),w('BAYAG'),w('SIGMA'),w('Ikaw')]
#--
AR=[4.83,8.14,10.87,14.55,18.16,22.89,26.01,29.06,33.22,38.63]; DP=[0,6.3,9.69,13.18,17.01,20.61,24.86,27.91,31.77,37.08]
add('stamp',.03,.5); add('stamp',w('Tara')-.05,.5); add('whoosh_long',w('Simula')-.2,.5)
for i in range(4): add('pop',.25+i*.14,.3)
def school(t,b=0):
    add('stamp',t-.05,.55); add('ding',t+.18,.42)
    for i in range(6): add('pop',t+.02+i*.06,.20)
    if b: add('boom',t,.5)
for i in range(1,10): add('whoosh_long',DP[i]-.05,.45); add('whoosh_fast',AR[i]-.42,.38)
for i,(kk,qq) in enumerate([('BOLBOLO',0),('GAYA-GAYA',0),('MOONWALK!',0),('BUHAY',1),('PAHINGA',0),('COLLEGE',1),('TINAGO!',0),('TALON-TALON!',0),('BAYAG',0),('SIGMA',0)]): school(w(kk,qq),i in(0,7,9))
for i in range(4): add('pop',w('GAYA-GAYA')-.05+i*.13,.35)
for i in range(4): add('pop',w('MOONWALK!')+.35+i*.98/2,.22)
add('riser',w('Galing')-.1,.28); add('whoosh_long',w('Apollo'),.5)
for i in range(5): add('pop',w('BUHAY')+i*.68,.30)
add('stamp',w('COLLEGE',1)+.03,.4); add('shrink',w('TINAGO!')-.12,.5)
for i in range(6): add('pop',w('Tumatalon')+.05+i*.36,.32)
for i in range(8): add('pop',w('Sa',3)+i*.25,.24)
add('riser',w('pinakamalupit')-.1,.3)
add('whoosh_long',w('Ikaw')-.38,.5); add('stamp',w('Ikaw')-.03,.5)
for i in range(10): add('pop',w('Ikaw')+.45+i*.06,.3)
add('stamp',w('pangalan')-.08,.45); add('stamp',w('elementary')-.08,.5); add('ding',w('mo?',2)+.3,.5)
