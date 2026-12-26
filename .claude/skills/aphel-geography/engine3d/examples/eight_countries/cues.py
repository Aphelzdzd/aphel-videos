BREATH=[w('112'),w('kulang'),w('Panalo')]
#--
add('whoosh_long',0,.8); add('stamp',.05,.8); add('boom',.08,.6)
for t in (w('Pilipinas'),w('Simulan'),w('Dagdagan'),w('New'),w('Sweden'),w('Walong'),w('Kaya')): add('whoosh_fast',t-.2,.7)
add('grow',w('112')-.2,.55); add('boom',w('112'),.65); add('ding',w('112')+.8,.55)
for k in ('Canada','Australia'): add('pop',w(k)-.1,.6); add('drag',w(k),.45); add('ding',w(k)+1.0,.5)
for k in ('New','Sweden','Norway','Denmark','Finland','Ireland'): add('pop',w(k)-.1,.65)
add('stamp',w('Walong')+.05,.7); add('glitch',w('kulang')-.05,.5); add('riser',w('Panalo')-1.0,.5); add('boom',w('Panalo'),.8); add('ding',w('Panalo')+.1,.6); add('ding',w('lamang'),.5)
for i in range(6): add('pop',w('Kaya')+1.0+i*.12,.35)
add('ding',w('kabayan!'),.6)
