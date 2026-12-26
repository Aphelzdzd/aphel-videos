BREATH=[w('20,000'),w('36,000!'),w('7,000'),w('Habambuhay')]
#--
add('whoosh_long',0,.8); add('stamp',.05,.8); add('boom',.08,.55)
for t in (w('Ang'),w('Pero'),w('Ang',1),w('Kasi'),w('bawat'),w('Kung'),w('Kaya')): add('whoosh_fast',t-.2,.65)
add('grow',w('America')-.1,.55); add('drag',w('20,000')-.1,.5); add('ding',w('20,000')+.9,.5)
add('riser',w('36,000!')-1.0,.5); add('boom',w('36,000!'),.8); add('ding',w('36,000!')+.7,.6); add('stamp',w('Halos'),.65); add('glitch',w('Paano?'),.5)
for i in range(5): add('pop',w('Kasi')+.5+i*.18,.4)
add('stamp',w('7,000'),.6); add('grow',w('bawat')-.1,.5); add('pop',w('gilid!')-.05,.5)
add('drag',w('iuunat'),.55); add('riser',w('halos')-1.0,.45); add('boom',w('halos')+.4,.7); add('ding',w('mundo!'),.6)
add('pop',w('libutin')-.05,.45); add('shrink',w('magpaalam'),.45); add('stamp',w('Habambuhay'),.8); add('ding',w('Habambuhay')+.15,.5)
