BREATH=[w('dagat'),w('tambakan'),w('ibinubuga'),w('matigas'),w('binuksan'),w('Ikaw')]
#--
add('whoosh_long',0,.5); add('stamp',.05,.5); add('ding',w('MOA'),.45); add('riser',w('dagat')-1.0,.4); add('boom',w('dagat')+.02,.65); add('whoosh_long',w('dagat'),.45)
for t in (w('Dati')-.12,w('Pero')-.1,w('Paano?')-.1,w('Pero',1)-.1,w('Ang')-.1,w('Ikaw')-.1): add('whoosh_fast',t-.12,.5)
add('drag',w('Roxas'),.4); add('stamp',w('lupa')-.3,.45); add('stamp',w('1970s'),.5); add('whoosh_long',w('tambakan')-.05,.5); add('stamp',w('tambakan'),.45)
for i in range(7): add('stamp',w('pader')+.12+i*.13,.32+.03*(i%3))
add('boom',w('pader')+.75,.5)
for h in (w('matangay')+.1,w('buhangin')+.32): add('whoosh_long',h-.35,.45); add('drag',h,.45)
add('grow',w('hinihigop')-.1,.5); add('drag',w('hinihigop')+.3,.35); add('whoosh_long',w('ibinubuga')-.05,.6); add('grow',w('ibinubuga')+.1,.45); add('pop',w('loob!'),.5)
add('shrink',w('malambot'),.5); add('drag',w('sinisiksik')-.1,.5); add('drag',w('sinisiksik')+.55,.45); add('stamp',w('sinisiksik'),.4)
T1=w('matigas')+.03
for i in range(6):
    t0=w('ibinabaon')-.05+i*.17
    for b in range(1,4): add('stamp',t0+(T1-t0)*(b-.1)/3 if b<3 else T1,.24 if b<3 else .3)
add('boom',T1+.02,.65)
add('stamp',w('2006'),.5); add('riser',w('binuksan')-.9,.35); add('boom',w('binuksan')-.02,.5); add('ding',w('MOA',1),.6)
for i in range(6): add('pop',w('MOA',1)+i*.05,.25)
add('whoosh_long',w('dagat!')-.1,.45); add('ding',w('dagat!')+.1,.45); add('pop',w('tambak?'),.45); add('riser',w('600')-.7,.3); add('stamp',w('600')+.15,.55)
for i in range(10): add('pop',w('lampas')+.14+i*.085,.4)
add('ding',w('Luneta!'),.55)
for x in (.35,.7,1.05): add('pop',w('ilang')+x,.45)
add('boom',w('dagat?'),.5); add('ding',w('dagat?')+.35,.5)
for t in (w('Sunod')-.1,w('ibinubuga')-.14,w('Saka')-.08,w('Kaya')-.1): add('whoosh_fast',t-.1,.45)
