BREATH=[w('1974!'),w('peke'),w('isa'),w('1974'),w('anong')]
#--
add('whoosh_long',0,.6); add('stamp',.05,.7); add('ding',w('1945')+.1,.4); add('riser',w('1974!')-.8,.4); add('boom',w('1974!')+.3,.7)
for t in (w('Sa')-.05,w('Ito')-.1,w('Apat')-.08,w('Kaya')-.1,w('Nabawasan')-.1,w('Kaya',1)-.08,w('dati')-.08,w('Kung')-.08): add('whoosh_fast',t-.12,.6)
add('stamp',w('Lubang'),.55); add('drag',w('malapit'),.45); add('pop',w('Maynila')-.1,.55)
for i in range(4): add('pop',w('Apat')+.05+i*.17,.5)
add('stamp',w('nagtago'),.5); add('drag',w('Hinulugan')+.1,.5); add('pop',w('papel'),.45); add('stamp',w('tapos'),.6)
add('boom',w('peke'),.7); add('stamp',w('tuloy'),.5)
for t in (w('Nabawasan')+.1,w('Nabawasan')+.7,w('hanggang',1)): add('stamp',t,.5)
add('boom',w('isa'),.5); add('stamp',w('Utos'),.45); add('stamp',w('kumander'),.5); add('stamp',w('susundin'),.45)
add('stamp',w('1974'),.6); add('drag',w('pinuntahan')-.2,.5); add('stamp',w('dati'),.45); add('pop',w('nagtitinda')-.08,.6); add('ding',w('libro'),.4); add('stamp',w('tapos',1),.55); add('ding',w('na!'),.6)
add('stamp',w('anong'),.6); add('ding',w('mo?')+.05,.6)
