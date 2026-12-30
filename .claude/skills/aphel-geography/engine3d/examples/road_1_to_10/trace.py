# re-trace R-5 (Ortigas from EDSA) and R-8 (to the edge of Bulacan) on the real road lines; the other eight come from the C1-C5 video
import re,json,os
s=open('SKILL/engine3d/examples/nasaan_c1_c4/rings.py').read().replace("'segment.parquet'","'../c5src/segment.parquet'")
a=s.index('Q={'); exec(s[:a])
o=json.load(open('../c5src/rings.json'))
Q={'R5':([(14.5925,121.0585),(14.5905,121.0790),(14.5875,121.1010),(14.5860,121.1200)],['N60','Ortigas Avenue','Ortigas Avenue Extension']),
'R8':([(14.6170,120.9880),(14.6560,121.0000),(14.7300,120.9900),(14.7850,120.9560)],['N160','E1','NE1','NE5','North Luzon Expressway','A. Bonifacio Avenue','Dimasalang Street','Blumentritt Road']),
'R7':([(14.6040,120.9860),(14.6470,121.0480),(14.6900,121.0870),(14.7050,121.0700)],['R7','N170','Commonwealth Avenue','España Boulevard','Quezon Avenue'])}
for k,v in Q.items(): o[k]=dict(zip(('p','km'),path(*v)))
R={f'R{i}':o[f'R{i}'] for i in range(1,11)}
for k,v in R.items(): print(k,v['km'],len(v['p']),v['p'][0],v['p'][-1])
json.dump(R,open('data/roads.json','w'))
