L=lambda n,s,k=0:[x['t'] for x in W if x['l']==n and x['w']==s][k]
S0=lambda n:[x['t'] for x in W if x['l']==n][0]
T=[S0(i) for i in range(16)]
BREATH=[T[1],T[2],T[6],T[8],T[11],T[13],T[15]]
#--
add('stamp',.03,.5); add('whoosh_long',.1,.34)
for x in('LRT-1','LRT-2','MRT-3?!'): add('ding',L(0,x)+.05,.36)
add('whoosh_long',T[1]-.25,.42); add('stamp',T[1]+.1,.4); add('whoosh_fast',L(1,'bubong')-.5,.42); add('boom',L(1,'bubong')+.05,.34); add('pop',L(1,'siya!'),.36); add('stamp',L(1,'huwag')-.03,.42)
for i in(2,7,10): add('whoosh_long',T[i]-.28,.44); add('stamp',T[i]-.02,.46); add('ding',T[i]+.15,.34)
for i,w0 in((2,'papuntang'),(3,'Rizal'),(3,'lampas'),(3,'tatawid'),(4,'Taft'),(4,'hanggang'),(5,'PITX'),(5,'hanggang'),(7,'Galing'),(7,'U-Belt'),(7,'tapos'),(9,'Santolan'),(9,'Marikina'),(9,'hanggang'),(10,'Galing'),(12,'EDSA!'),(12,'Cubao'),(12,'Ortigas'),(12,'Guadalupe'),(12,'Ayala'),(12,'hanggang')): add('pop',L(i,w0)-.04,.36)
for i,w0 in((2,'papuntang'),(3,'lampas'),(4,'Taft'),(5,'Aabot'),(5,'PITX'),(7,'U-Belt'),(9,'Marikina'),(12,'Ortigas'),(12,'Guadalupe'),(12,'Ayala')): add('grow',L(i,w0)+.02,.26)
add('stamp',T[5],.42)
for i,w0 in((5,'Parañaque!'),(9,'Antipolo!'),(12,'Pasay!')): add('ding',L(i,w0)+.5,.46)
for i in(6,8,11): add('riser',T[i]-.35,.24); add('ding',T[i],.42)
add('whoosh_long',T[6]-.2,.42); add('stamp',L(6,'unang')-.06,.44); add('ding',L(6,'Southeast'),.4)
for x in('LRT','sa','buong'): add('pop',L(6,x)+.05,.26)
add('whoosh_long',T[8]+.75,.4); add('drag',T[8]+1.05,.3); add('stamp',L(8,'Katipunan')-.02,.42); add('boom',L(8,'ilalim'),.38)
add('grow',T[10]+.35,.34); add('drag',L(11,'ilalim')-.1,.36); add('whoosh_fast',L(11,'ilalim')-.05,.4); add('ding',L(11,'garahe'),.44)
add('whoosh_long',T[13]-.28,.44); add('stamp',T[13],.42)
for x in('Doroteo','Cubao!','EDSA'): add('pop',L(13,x)-.04,.42); add('ding',L(13,x)+.05,.26)
for i in range(3): add('whoosh_fast',L(13,'Tatsulok')-.05+i*.22,.36)
add('ding',L(13,'Tatsulok')+.8,.46)
add('whoosh_long',T[14]-.25,.4); add('stamp',T[14]+.05,.38); add('riser',L(14,'umabot')-.55,.26); add('boom',L(14,'Antipolo!'),.4); add('stamp',L(14,'Antipolo!')-.03,.44)
add('whoosh_long',T[15]-.25,.44); add('stamp',T[15]+.05,.42)
for i in range(17): add('pop',T[15]+.35+i*.084,.2)
add('ding',L(15,'bumababa?')+.1,.48)
