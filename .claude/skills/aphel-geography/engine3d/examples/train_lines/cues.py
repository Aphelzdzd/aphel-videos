L=lambda n,s,k=0:[x['t'] for x in W if x['l']==n and x['w']==s][k]
T=[[x['t'] for x in W if x['l']==n][0] for n in range(11)]
BREATH=[T[1],T[3],T[4],T[6],T[7],T[9],T[10]]
#--
add('stamp',.03,.5); add('whoosh_long',.1,.32); add('ding',L(0,'LRT')+.05,.34); add('ding',L(0,'MRT?!')+.05,.36)
for i in(1,4,7): add('whoosh_long',T[i]-.22,.42); add('stamp',T[i]-.02,.46); add('grow',L(i,'hanggang')+.02,.32)
for i,a,b in((1,'Quezon','Parañaque!'),(4,'Recto','Antipolo!'),(7,'North','Taft')): add('pop',L(i,a)-.04,.36); add('ding',L(i,b)+.03,.42)
for i in(2,5,8): add('whoosh_fast',T[i]-.3,.32)
for i,a in((2,'Monumento'),(2,'Quiapo'),(2,'Taft'),(2,'Baclaran'),(2,'PITX!'),(5,'U-Belt'),(5,'Cubao'),(5,'Katipunan'),(5,'Marikina!'),(8,'EDSA!'),(8,'Cubao'),(8,'Ortigas'),(8,'Guadalupe'),(8,'Ayala!')): add('pop',L(i,a)-.04,.4)
for i in(3,6,9): add('riser',T[i]-.35,.2); add('ding',T[i],.4)
add('whoosh_long',T[3]-.1,.36); add('stamp',L(3,'UNANG')-.06,.44); add('ding',L(3,'Southeast'),.4)
for a in('LRT','sa','buong'): add('pop',L(3,a)+.05,.24)
add('whoosh_long',T[6]+.35,.36); add('stamp',L(6,'Katipunan')-.02,.42); add('boom',L(6,'ilalim'),.36)
add('whoosh_long',T[9]-.1,.32); add('drag',L(9,'ilalim')-.1,.34); add('whoosh_fast',L(9,'ilalim')-.05,.36); add('ding',L(9,'garahe'),.42)
add('whoosh_long',T[10]-.22,.42); add('stamp',T[10]+.05,.42); add('ding',L(10,'bumababa?')+.1,.46)
