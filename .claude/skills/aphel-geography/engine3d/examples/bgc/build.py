# python3 build.py: head + friends + own scenes (scenes.js) + captions -> film.html
import re,sys
s=open('../p6/film.html').read();o=open('scenes.js').read();imp,o=o.split('//---\n',1)
i=s.index('const V={');j=s.index('// invented friends');k=s.index('function shot(t){');l=s.index('const eo2=');m=s.index('const grp=');n=s.index('// karaoke captions')
h=s[:i];h=h.replace("import WD from",imp.strip()+"import WD from");mid=s[j:k]
V,rest=o.split('//===\n',1)
t=s[n:]
E,IM=re.search(r'//END ([\d.]+) (\S+)',V).groups()
t=re.sub(r'window\.END=[\d.]+','window.END='+E,t);t=re.sub(r"for\(const s of\[[^\]]*\]\)",'for(const s of'+str(IM.split(','))+')',t)
open('film.html','w').write(h+V+mid+s[l:m]+rest+t)
s=open('film.html').read();assert s.count('${defs}${smD}')==1;open('film.html','w').write(s.replace('${defs}${smD}','${defs}${bgdef}${smD}'))
