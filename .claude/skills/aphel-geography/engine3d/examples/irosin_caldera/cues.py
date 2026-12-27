BREATH=[w('bulkan!'),w('nakapaikot!'),w('sumabog'),w('bumagsak'),w('bagong'),w('Ikaw')]
#--
add('whoosh_long',0,.5); add('stamp',.05,.5); add('riser',w('bulkan!')-1.0,.4); add('boom',w('bulkan!'),.6)
for t in (w('Irosin')-.5,w('Pero')-.1,w('Paano')-.1,w('Tinabunan')-.1,w('Bulusan')-.35,w('Ikaw')-.12): add('whoosh_fast',t-.1,.5)
add('stamp',w('Irosin'),.5)
for i in range(13): add('pop',w('60,000')-.5+i*.056,.2)
add('ding',w('60,000')+.45,.45); add('stamp',w('bundok'),.4); add('whoosh_long',w('bundok')-.05,.5); add('ding',w('nakapaikot!')+.35,.45); add('stamp',w('caldera'),.55)
add('pop',w('nangyari?'),.45); add('stamp',w('40,000'),.45); add('riser',w('sumabog')-1.0,.45); add('boom',w('sumabog'),.75); add('drag',w('sumabog')+.1,.5); add('boom',w('higanteng')+.4,.4); add('whoosh_long',w('Lumabas'),.5); add('drag',w('magma'),.4)
add('shrink',w('nahungkag'),.55); add('riser',w('bumagsak')-.75,.35); add('drag',w('bumagsak'),.6); add('boom',w('bumagsak')+.7,.75); add('stamp',w('Naiwan'),.4)
add('drag',w('11')-.05,.4); add('stamp',w('11')+.15,.5); add('ding',w('lapad'),.45); add('whoosh_long',w('Tinabunan'),.45); add('drag',w('putik'),.45); add('drag',w('buhangin'),.4); add('grow',w('naging'),.5); add('ding',w('palayan'),.55)
add('grow',w('tumubong'),.6); add('drag',w('tumubong')+.2,.45); add('stamp',w('bagong'),.5); add('ding',w('Bulusan'),.5); add('boom',w('Pumutok'),.6); add('stamp',w('2025!'),.55); add('drag',w('2025!'),.35)
add('stamp',w('titira'),.45); add('stamp',w('loob',1),.45); add('pop',w('bulkan?')-.2,.5); add('pop',w('bulkan?')+.1,.5); add('ding',w('bulkan?')+.45,.5)
