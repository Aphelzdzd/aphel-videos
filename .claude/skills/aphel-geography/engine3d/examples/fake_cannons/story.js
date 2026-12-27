import kit from './kit.js';import sets from './sets.js';
export const cfg={flags:['ph','es'],lifts:[['ng','N']],nest:{B:['N']}};
export default async function(A){const X=kit(A),Z=sets(A,X),{T,P,W,cl,lerp,sm,eo,back,win,w,mk,lam,st,g,txt,rr,label,big,pr,hook,flash,lifts}=A,{Q,rnd,V3,world,camJ,puffs,man,chip,arrow,RD,GR,BL,WT}=X,{add,box,cyl,ground,mts,palm,salakot,rifle,wood,dkw,blk,matM,roll,cannon,coco,cloth,slipper,walis,confetti}=Z;
const PK=w('pekeng'),NB=w('Nobyembre'),NG=w('Negros'),ES=w('Espanya!'),PE=w('Pero'),AR=w('armas'),KA=w('Kaya'),NI=w('nirolyo'),PT=w('pininturahan'),K2=w('kanyon'),PA=w('Pati'),BA=w('bala!'),TA=w('Tapos'),BC_=w('Bacolod'),HI=w('hilaga'),TI=w('timog'),NK=w('Nakita'),K3=w('kanyon',1),LL=w('Lalaban'),HD=w('Hindi!'),SU=w('Sumuko'),AG=w('agad!'),DA=w('Dalawang'),NT=w('Natakot'),BG=w('banig!'),IK=w('Ikaw'),WL=w('walis'),TS=w('tsinelas?');
const L=[0,NB-.1,PE-.12,KA-.1,PT-.08,PA-.1,TA-.1,BC_-.1,NK-.08,HD-.08,NT-.1,IK-.12],scn=t=>{let i=0;while(i<L.length-1&&t>=L[i+1])i++;return i};
const wT=[0,.12,.25,.38,.5,.62,.75,.88,1.1].map(matM),wN=wT[0],wB=matM(.70),wF=wT[8];
const N=world({dry:1}),J=N.J,pf=puffs(J,70);ground(J,0xb99a62);mts(J,[[-14,-38,60,13,0x3d7a48,2],[24,-46,60,10,0x55917a,5]]);
const tr=[[-8,-9,6],[8.5,-10,6.6],[-11,-13,7],[4,-15,6]].map(([x,z,h],i)=>palm(J,x,0,z,h,i%2?-.9:.9));
const G_=()=>{const o=new T.Group;J.add(o);return o},hero=G_(),arms=G_(),rol=G_(),pai=G_(),nut=G_(),mar=G_(),hou=G_(),end=G_(),all=[hero,arms,rol,pai,nut,mar,hou,end];
const FM=i=>({limb:0xb87c4c,torso:[0xe9dcc2,0x3f7a5a,0xb5432f,0xe0b34a,0x4a6a9a][i%5]}),SP={limb:0xe8b98c,torso:0xaebfdc,hat:'hat'};
const sheetG=(()=>{const G=new T.PlaneGeometry(4.2,2.6,30,30),p=G.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.05*Math.sin(p.getX(i)*2));G.translate(0,-1.3,0);G.computeVertexNormals();return G})();
// 0 hero cannon that turns out to be a mat
const hc=cannon(hero,wF,1.45);hc.position.set(.7,0,0);hc.rotation.y=-.5;const hs=add(hero,sheetG,wN,1.7,.1,2.0,-Math.PI/2,0,.25);[[-1.35,2.7,.33],[-.75,3.0,.33],[-1.05,2.8,.82]].forEach(([x,z,y])=>{const c=coco(hero,1.15);c.paint(1);c.position.set(x,y,z)});
// 2 not enough weapons
const spa=[0,1,2,3,4].map(()=>rifle(man(arms,SP))),bol=[0,1].map(i=>salakot(man(arms,FM(i+1)))),bolo=(()=>{const o=new T.Group;box(o,wood,.1,.3,.08,0,-.1,0);const s=new T.Shape([[-.05,0],[.06,0],[.16,.65],[.02,.9],[-.05,.8]].map(q=>new T.Vector2(...q)));add(o,new T.ExtrudeGeometry(s,{depth:.03,bevelEnabled:false}),lam(0xd4dde6,.45),0,.05,-.015);arms.add(o);return o})();
// 3 rolling the mat
const flat=add(rol,(()=>{const G=new T.PlaneGeometry(4.8,1,20,1);G.translate(0,-.5,0);return G})(),wN,.7,.07,-1.2,-Math.PI/2),ro=add(rol,roll(1,1,4.8,1.9),wN,.7,.5,0),rm=[0,1].map(i=>salakot(man(rol,FM(i))));
// 4 painting
const pc=cannon(pai,wN,1.35);pc.position.set(1.0,.0,-.3);pc.rotation.y=-.22;const stnd=[-1.4,1.7].map(x=>box(pai,dkw,.3,.9,1.3,1.0+x,.45,-.3)),pm=[0,1].map(i=>salakot(man(pai,FM(i+2)))),br=[0,1].map(()=>{const o=new T.Group;cyl(o,wood,.04,.8,0,0,0);cyl(o,blk,.1,.24,0,-.48,0);pai.add(o);return o});for(const x of[-1.2,3.4]){cyl(pai,lam(0x7d858f,.25),.34,.55,x,.28,2.0,0,0,0,.4);cyl(pai,blk,.36,.03,x,.55,2.0)}
// 5 coconuts
const co=[[-.9,.33,2.2],[-.2,.33,2.4],[.5,.33,2.2],[1.2,.33,2.4],[-.55,.88,2.3],[.15,.88,2.3],[.85,.88,2.3],[-.2,1.43,2.3],[.5,1.43,2.3],[.15,1.98,2.3]].map(([x,y,z],i)=>{const c=coco(nut,1.15);Object.assign(c,{x:x+1.2,y,z:z-1.6,i});return c}),nm=salakot(man(nut,FM(3)));cyl(nut,lam(0x7d858f,.25),.6,.9,3.6,.45,1.2,0,0,0,.72);cyl(nut,blk,.68,.04,3.6,.9,1.2);
// 6 the march
const mc=[0,1].map(()=>cannon(mar,wF,.95)),mm=[0,1,2,3].map(i=>salakot(man(mar,FM(i))));
// 8-10 the governor's house
{const a=lam(0xf1e3c4,.28),r=lam(0xa8483a,.25),k=lam(0x3a2a22,.15),s=lam(0x9a8a74,.2);box(hou,s,8.6,2.2,3,.8,1.1,-6);box(hou,a,8.6,2.1,3,.8,3.25,-6);const sh=new T.Shape([[-2,0],[2,0],[0,1.6]].map(q=>new T.Vector2(...q))),G=new T.ExtrudeGeometry(sh,{depth:9.4,bevelEnabled:false});G.translate(0,0,-4.7);add(hou,G,r,.8,4.3,-6,0,Math.PI/2);for(let i=0;i<5;i++){box(hou,k,.9,1.1,.05,-2.4+i*1.6,3.3,-4.48);if(i!=2)box(hou,k,.7,.9,.05,-2.4+i*1.6,1.2,-4.48)}box(hou,k,1.2,1.7,.05,.8,.85,-4.48)}
const sol=[0,1,2,3].map(()=>rifle(man(hou,SP))),wfp=cyl(hou,wood,.05,3.4,0,0,0),wfl=cloth(hou,1.6,1.05,new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide})),hC=[[2.9,3.2],[5.0,2.4]].map(([x,z])=>{const c=cannon(hou,wF,.72);c.position.set(x,0,z);c.rotation.y=2.0;return c}),rev=salakot(man(hou,FM(2))),hsh=add(hou,sheetG,wN,2.0,.1,3.2,-Math.PI/2,0,-.3);
// 11 broom or slipper
const wa=walis(end),sl=slipper(end);
function local(t){const s=scn(t);if(s==1||s==7)return null;const a=L[s],b=L[s+1]??38.9,u=(t-a)/(b-a);all.forEach((o,i)=>o.visible=i==[0,,1,2,3,4,5,,6,6,6,7][s]);tr.forEach((o,i)=>o.visible=s!=6||i<4);pf.begin();let c,red=0;
 if(s==0){const k=sm((t-PK)/.5);hc.mat.material=t>PK+.12?wB:wF;hs.visible=k>.01;hs.scale.set(1,Math.max(.01,k),1);hc.b.rotation.x=-k*1.2;if(t>PK&&t<PK+1)for(let i=0;i<9;i++)pf.add(.2+Math.cos(i*2.4)*2.2,1+((i*7)%5)*.35+(t-PK),1.2+Math.sin(i)*.8,.7+(t-PK)*1.6,.75*(1-(t-PK)),0xe8d6b0);c=[-.1,1.7,.5,lerp(19.5,17.3,sm(t/1.2)),lerp(-12,4,u),15]}
 if(s==2){spa.forEach((m,i)=>m.set(t,.0+i*1.05,0,-2.4-(i%2)*.7,1.25,'guard',['no','ok','no','ok','no'][i],1));bol.forEach((m,i)=>m.set(t,[1.4,3.2][i],0,[1.9,2.3][i],1.2,i?'shock':'look',i?'wide':'sad',t>PE+.3?1:0));bolo.visible=t>PE+.3;bolo.position.set(.6,2.15,2.05);bolo.rotation.z=.3+.12*Math.sin(t*9);c=[1.0,1.7,-.5,lerp(16.5,15,u),lerp(-8,5,u),12]}
 if(s==3){const k=sm((t-KA-.7)/2.0),Lz=3.6*(1-k),r=.13+.42*Math.sqrt(k),zf=-1.2+Lz;flat.scale.y=Math.max(.01,Lz);ro.scale.set(1,r,r);ro.position.set(.7,r+.03,zf+.05);ro.rotation.x=-k*11;rm.forEach((m,i)=>m.set(t,i?2.5:-.35,0,zf+1.05,1.15,i?'no':'think','happy',1,Math.PI*0));rm.forEach(m=>m.o.rotation.y=0);c=[.6,1.2,.6,lerp(15,13.6,u),lerp(-8,4,u),24]}
 if(s==4){const k=cl((t-PT)/(K2-PT-.1)),i=Math.min(8,Math.floor(k*8.99)),wk=back((t-K2)/.35);pc.mat.material=wT[i];pc.c.scale.setScalar(Math.max(.001,wk));stnd.forEach(q=>q.visible=t<K2);pc.b.position.y=1.35;const px=lerp(-2.0,2.6,k);pm.forEach((m,i)=>m.set(t,i?3.3:px+.1,0,i?1.6:1.7,1.1,t>K2?'up':i?'point':'point','happy',1));br.forEach((q,i)=>{q.visible=t<K2&&!i;q.position.set(px+1.2+.15*Math.sin(t*16),1.95+.2*Math.sin(t*16),1.4);q.rotation.set(-.7,0,-.6)});if(t>K2&&t<K2+.8)for(let i=0;i<8;i++)pf.add(1+Math.cos(i*.8)*(1.6+2*(t-K2)),.4+(t-K2),.8+Math.sin(i*.8),.8+(t-K2)*1.5,.7*(1-(t-K2)/.8),0xd9c090);c=[.8,1.6,.2,lerp(16,14.6,u),lerp(-8,5,u),14]}
 if(s==5){const n=(t-PA-.35)/.115;co.forEach(o=>{const k=cl((t-L[5]-.02*o.i)/.22);o.position.set(o.x,o.y+(1-back(k))*1.6,o.z);o.visible=k>0;o.paint(n>o.i);o.rotation.y=o.i;const q=n-o.i;if(q>0&&q<2.6)pf.add(o.x,o.y+.1,o.z+.5,.7+q*.25,.8*(1-q/2.6),0x33343c)});nm.set(t,3.2,0,-.4,1.2,t>BA-.05?'up':'point','happy',1);c=[1.2,1.5,.5,lerp(12.5,11.4,u),lerp(-8,5,u),13]}
 if(s==6){const q=(t-L[6]);mc.forEach((o,i)=>{const x=-3.6+q*1.5+i*4.6;o.position.set(x,.05*Math.abs(Math.sin(t*9+i)),-1.2-i*.3);o.rotation.y=0;o.wh.forEach(k=>k.rotation.z=-q*2.2)});mm.forEach((m,i)=>m.set(t,-1.2+q*1.5+[0,1.4,4.8,-3.4][i],0,[.6,.9,.5,.4][i],1.15,'walk','happy',1));for(let i=0;i<10;i++){const v=(t*.9+i/10)%1;pf.add(-3.4+q*1.5+i*.9-v,.2+v*.5,.2+(i%3)*.4,.4+v*1.1,.5*(1-v),0xd9c090)}c=[1.0,1.7,-.4,16,lerp(-10,2,u),11]}
 if(s>=8&&s<=10){const sur=t>HD,un=t>BG-.05;const fk=back((t-HD-.35)/.4)*(sur?1:0);wfp.position.set(1.15,lerp(-2.4,1.75,cl(fk)),-1.0);wfp.visible=wfl.visible=fk>.02;wfl.position.set(1.98,lerp(-1.4,2.9,cl(fk)),-1.0);wfl.wave(t);sol.forEach((m,i)=>{const j=s==10&&un;m.gun.visible=!sur;m.set(t,[-.7,.6,2.0,3.3][i],0,[-1.8,-1.2,-1.7,-2.4][i],1.25,sur?(j?'shock':'up'):t>K3?'shock':'guard',sur?(j?'wide':['sad','sad','wide','sad'][i]):t>K3?'wide':'no',1)});const kk=sm((t-BG+.05)/.45);hC[0].mat.material=un?wB:wF;hsh.visible=kk>.01;hsh.scale.y=Math.max(.01,kk);if(un&&t<BG+.8)for(let i=0;i<8;i++)pf.add(2.9+Math.cos(i*.8)*1.2,.8+(t-BG),3.4+Math.sin(i),.5+(t-BG)*1.2,.7*(1-(t-BG)/.8),0xe8d6b0);rev.set(t,.9,0,2.9,1.05,s==8?'no':'point',s==8?'ok':'happy',1);
  c=s==8?[lerp(.9,.7,u),2.0,-.8,lerp(19,14.5,sm((t-K3+.5)/1.6)),lerp(-14,4,u),lerp(17,11,u)]:s==9?[.5,2.0,-.6,lerp(16.5,15.4,u),lerp(-6,6,u),13]:[1.2,1.6,.6,lerp(15.5,12.8,sm(u*1.3)),lerp(6,-6,u),15]}
 if(s==11){const b=(o,k,x,y,r)=>{const q=back((t-k)/.35);o.visible=t>k;o.position.set(x,y+.12*Math.sin(t*3+x),.4);o.scale.setScalar(Math.max(.01,q)*(1+.10*Math.exp(-Math.pow((t-(x<1.6?WL:TS)-.1)/.2,2))));o.rotation.set(-.1,.25*Math.sin(t*1.6+x),r+.1*Math.sin(t*4+x))};b(wa,L[11]+.1,.85,2.6,-.22);b(sl,L[11]+.3,3.05,2.75,.25);c=[.9,2.0,0,lerp(13.6,12.8,u),lerp(-5,4,u),8]}
 pf.end();camJ(...c,t,s==2?0:0);N.mood(t,0,s==10?.1:0);if(s==8)N.sun.intensity*=.9;return J}
const BC=[10.676,122.95],b1=mk(0xffe23c);
const JU=(t,...a)=>Q(t,165,1395,...a);
const K=[JU(0,'shock','shock'),JU(PK+.1,'shock','shock','Banig ’to ah!'),[L[1],P(6,117,1100).toArray(),0,null,'eyes',0],[NG-.2,P(9.75,123.75,8).toArray(),0,'point','happy',0],JU(L[2],'think','sad','Patay tayo...'),JU(L[3],'think','eyes'),JU(NI,'point','happy'),JU(L[4],'point','happy'),JU(K2,'cheer','happy'),JU(L[5],'think','eyes','Bala o buko?'),JU(L[6],'point','happy'),[L[7],P(11.0,123.52,8).toArray(),0,'point','happy',0],JU(L[8],'crouch','shock','Shhh...'),JU(LL,'think','eyes'),JU(L[9],'shock','shock','Gumana?!'),JU(DA,'cheer','happy'),JU(L[10],'think','happy'),JU(BG,'cheer','happy','Haha!'),JU(L[11],'think','eyes'),JU(WL,'point','happy')];
const C=[[-1,.1,12,122,9000,0,0,0],[L[1]-.02,.01,12.5,122,7500,0,0,0],[L[1],2.4,10.15,122.9,640,24,-4,2],[L[7]-.02,.01,10.3,122.9,700,24,2,0],[L[7],1.5,10.45,122.95,430,26,-4,2]];
return{K,C,local,SH:[PK,HD+.5,BG],clouds:.4,
pre(t){const s=scn(t),d=st.d,m=s==1||s==7;lifts.ng.set(m?(s==7?1:back((t-NG+.15)/.5)):0,14);b1.set(BC,s==7?back((t-BC_+.05)/.3):0,d*.08,t)},
post(t){const s=scn(t);
 hook('THEY WON A WAR WITH','FAKE CANNONS?!',t,L[1]-.05,{s1:126,s2:168});
 if(s==1)big('NOBYEMBRE',t,NB-.03,w('1898')-.08,370,{sz:150,...WT});big('1898',t,w('1898')-.05,NG-.12,370,{sz:220});if(s==1){big('NEGROS',t,NG-.05,L[2],350,{sz:170,...GR});big('VS. ESPANYA!',t,ES-.05,L[2],520,{sz:140,...RD});label('Negros',[10.0,122.95],win(t,NG+.1,L[2],.3),'ph',-90,-190)}
 big('KULANG SA ARMAS!',t,w('kulang')-.05,L[3],370,{sz:136,...RD});
 if(s==3){chip('Ayon sa kuwento',W/2,300,win(t,w('ayon')-.05,L[4],.25),46);big('NIROLYO ANG BANIG',t,NI-.05,L[4],430,{sz:126})}
 big('PININTURAHAN NG ITIM',t,PT-.05,K2-.06,370,{sz:112,...WT});big('KANYON NA!',t,K2-.03,L[5],370,{sz:180});
 big('NIYOG...',t,w('niyog')-.05,BA-.06,370,{sz:170,...GR});big('GINAWANG BALA!',t,BA-.03,L[6],370,{sz:144,...RD});
 big('MARTSA SA BACOLOD!',t,w('nagmartsa')-.05,L[7],370,{sz:124});
 if(s==7){label('Bacolod',BC,win(t,BC_-.02,L[8],.25),'ph',30,230);const[x,y]=pr(P(...BC,14)),k1=eo((t-HI+.05)/.45),k2=eo((t-TI+.05)/.45);if(t>HI-.05){arrow(x+90,y-330,lerp(x+90,x+18,k1),lerp(y-330,y-58,k1),1,'#ff3b3b',22);chip('HILAGA',x+110,y-385,k1,42)}if(t>TI-.05){arrow(x-210,y+420,lerp(x-210,x-26,k2),lerp(y+420,y+62,k2),1,'#ff3b3b',22);chip('TIMOG',x-215,y+475,k2,42)}big('MULA DALAWANG PANIG!',t,HI-.05,L[8],300,{sz:108,...WT})}
 big('NAKITA NG KASTILA...',t,NK-.03,LL-.06,370,{sz:118,...WT});big('LALABAN BA?!',t,LL-.03,L[9],370,{sz:160,...RD});
 big('HINDI!',t,HD-.03,SU-.05,370,{sz:210,...WT});big('SUMUKO AGAD!',t,SU-.03,DA-.06,370,{sz:160,...GR});big('2 ARAW LANG!',t,DA-.03,L[10],370,{sz:170});
 if(s==9)confetti(t,AG);
 big('NATAKOT SILA...',t,NT-.03,BG-.06,370,{sz:140,...WT});big('SA BANIG!',t,BG-.03,L[11],370,{sz:200,...RD});if(s==10)chip('Ha?! Banig?!',700,840,win(t,BG+.12,L[11],.2),48,'#d3122a','#fff');
 big('ANO’NG PANAKOT MO?',t,w('ano’ng')-.05,99,350,{sz:116,rot:-.03});big('WALIS',t,WL-.03,99,500,{sz:112,dx:275,...GR,rot:-.03});big('O',t,w('o')-.03,99,500,{sz:92,dx:85,...WT,rot:0});big('TSINELAS?',t,TS-.03,99,500,{sz:112,dx:-215,...BL,rot:-.03});
 for(const q of L.slice(1))flash(t,q,.5)}}}
