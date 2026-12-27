import kit from './kit.js';import lib from './lib.js';
export const cfg={flags:['ph'],lifts:[['ZB','C'],['ZT','C'],['ZL','C'],['ZP','C']],nest:{B:['C'],C:['M','N','Q']}};
export default async function(A){const X=kit(A),Y=lib(A,X),{T,S,P,W,H,R,cl,lerp,sm,eo,back,win,w,D,lam,st,g,txt,rr,label,big,pr,hook,flash,cam,ground,arc,mk,lifts,RAD}=A,{V3,chip,GR,BL,WT,RD,canvasTex}=X,{QM,add,chat,note,pal}=Y;
const KU=w('Kunwari'),TU=w('Tumakbo'),BG=w('Baguio!'),N2=w('200'),K1=w('Kulang!'),CE=w('Cebu?'),N6=w('600!'),K2=w('Kulang'),PL=w('pinakamalayo',1),BA=w('Balut'),DU=w('dulo'),MH=w('Mahigit'),N1=w('1,100'),EH=w('Eh'),TC=w('taga-Cebu'),BT=w('Batanes'),AT=w('At'),NK=w('nakakagulat'),KS=w('kahit'),AP=w('apat'),SG=w('sagot!'),B4=w('Batanes',1),T4=w('Tawi-Tawi'),L4=w('Balut',1),P4=w('Pag-asa!'),NT=w('Nakatakas'),PE=w('Pero'),NO=w('nag-notify'),YO=w('your'),NB=w('nearby!'),IK=w('Ikaw'),TS=w('taga-saan');
const CUB=[14.62,121.05],BAG=[16.41,120.60],CEB=[10.31,123.89],BLT=[5.40,125.40],MAV=[21.0,121.95],BTN=[20.42,121.96],TAW=[4.75,119.45],PAG=[11.053,114.284];
const CN=[['Batanes',[21.12,121.95],'#46c8ff',0x46c8ff],['Tawi-Tawi',[4.6,119.38],'#ff9628',0xff9628],['Balut Island',[5.366,125.42],'#50e178',0x50e178],['Pag-asa',PAG,'#ff5faa',0xff5faa]];
const hav=(a,b)=>{const u=Math.sin((b[0]-a[0])*RAD/2),v=Math.sin((b[1]-a[1])*RAD/2);return 2*R*Math.asin(Math.sqrt(u*u+Math.cos(a[0]*RAD)*Math.cos(b[0]*RAD)*v*v))},far=p=>{let k=0,m=0;CN.forEach((c,i)=>{const d=hav(p,c[1]);if(d>m){m=d;k=i}});return[k,m]};
// ---- the ex: a small stick person with a broken heart
const exG=new T.Group;S.add(exG);const ex=pal(exG,{torso:0xff4f9a,hair:0x2a1a1a,limb:0xd9a066,em:.62});ex.o.traverse(m=>m.renderOrder=36);
const htT=canvasTex(256,256,x=>{x.translate(128,140);x.scale(2.05,2.05);const h=()=>{x.beginPath();x.moveTo(0,46);x.bezierCurveTo(-64,-2,-46,-52,-15,-48);x.bezierCurveTo(-4,-46,0,-36,0,-30);x.bezierCurveTo(0,-36,4,-46,15,-48);x.bezierCurveTo(46,-52,64,-2,0,46)};x.lineJoin='round';x.lineWidth=12;x.strokeStyle='#15131c';h();x.stroke();x.fillStyle='#ff2f56';h();x.fill();x.strokeStyle='#15131c';x.lineWidth=6;x.beginPath();x.moveTo(2,-36);x.lineTo(-12,-12);x.lineTo(11,3);x.lineTo(-3,40);x.stroke()});
const ht=new T.Sprite(new T.SpriteMaterial({map:htT,transparent:true,depthTest:false,depthWrite:false}));ht.renderOrder=38;exG.add(ht);
const PV=[['Baguio',[16.41,120.6]],['Davao',[7.07,125.61]],['Naga',[13.62,123.19]],['Tacloban',[11.24,125.0]],['Zamboanga',[6.92,122.08]],['Ilocos',[18.2,120.6]],['Iloilo',[10.72,122.56]],['Bicol',[13.14,123.74]]],T0=KS-.02,DT=(AP-.05-T0)/PV.length;
// where the ex is
const seq=[[-1,CUB],[EH+.05,CEB],...PV.map((p,i)=>[T0+i*DT,p[1]]),[AP,PV.at(-1)[1]],[NT-.1,[13.6,122.6]],[YO+.28,[20.405,122.045]],[IK-.05,[12.0,122.9]]];
const exAt=t=>{let i=0;while(i<seq.length-1&&t>=seq[i+1][0])i++;const a=seq[Math.max(0,i-1)][1],b=seq[i][1],dur=i>1&&i<2+PV.length?.13:.45,u=i?cl((t-seq[i][0])/dur):1;const p=P(...a,ground(...a)).lerp(P(...b,ground(...b)),sm(u));return[p,Math.sin(Math.PI*u),i,u]};
// ---- lines
const A1=arc(CUB,BAG,0xffd21f,1.5,.22),A2=arc(CUB,CEB,0xffd21f,3.6,.2),A3=arc(CUB,[5.366,125.42],0x50e178,7,.2),A4=arc(CEB,[21.12,121.95],0x46c8ff,7,.2),AV=PV.map(p=>{const[k]=far(p[1]);return arc(p[1],CN[k][1],CN[k][3],7,.2)});
const BC=CN.map(c=>mk(c[3]));
let ring=null;const rm=[new T.MeshBasicMaterial({color:0xffe14a,transparent:true,depthWrite:false}),new T.MeshBasicMaterial({color:0xffc21f,transparent:true,opacity:.3,depthWrite:false,blending:T.AdditiveBlending})];const RG=rm.map(m=>{const q=new T.Mesh(new T.BufferGeometry,m);q.frustumCulled=false;q.renderOrder=29;S.add(q);return q});
const circ=(r,k)=>{RG.forEach(q=>q.visible=k>.02&&r>5);if(!(k>.02&&r>5))return;const c=P(...CUB).normalize(),e=V3(0,1,0).cross(c).normalize(),n=c.clone().cross(e),a=r/R,p=[];for(let i=0;i<120;i++){const o=i/120*Math.PI*2;p.push(c.clone().multiplyScalar(Math.cos(a)).addScaledVector(e,Math.sin(a)*Math.cos(o)).addScaledVector(n,Math.sin(a)*Math.sin(o)).multiplyScalar(R+14))}const cv=new T.CatmullRomCurve3(p,true);RG.forEach((q,i)=>{q.geometry.dispose();q.geometry=new T.TubeGeometry(cv,160,i?16:4.5,6,true);q.material.opacity=k*(i?.3:1)})};
const C=[[-1,.1,12.3,122,5200,0,0,0],[0,1.9,15.5,121.1,600,24,0,3],[KU-.05,1.3,14.66,121.06,72,48,-10,8],[TU-.1,1.3,15.75,120.85,640,28,-4,2],[CE-.15,1.2,12.9,122.5,1520,16,3,1],[PL-.25,1.4,10.6,122.6,3100,10,0,1],[BA-.4,1.05,5.50,125.41,92,48,-14,8],[MH-.2,1.5,11.0,122.9,3000,10,3,1],[EH-.05,1.0,12.2,122.8,3000,10,0,1],[BT-.1,1.1,16.6,122.4,3500,8,-3,1],[AT-.05,1.4,13.7,120.3,4650,6,0,1],[NT-.4,1.05,20.42,121.985,60,56,16,6,-.1],[IK-.15,1.15,15.0,120.3,4700,6,0,1,0]];
const JL=165,JR=905,off=(la,lo,dx)=>[la,lo,dx];
const K=[QM(0,JL,1360,'shock','shock'),QM(KU,JL,1360,'think','eyes','Ex ko ’yan!'),[TU-.12,15.25,120.9,'fly','happy',1],[TU+.42,15.8,120.75,'fly','happy',1],[TU+.96,16.41,120.60,'cheer','happy',1],[K1-.1,16.41,120.60,'shock','shock',0,'Ang lapit!'],[CE-.1,10.31,123.89,'cheer','happy',1],[K2-.05,10.31,123.89,'shock','shock'],[PL-.1,10.31,123.89,'think','eyes'],[BA-.5,5.395,125.375,'cheer','happy',1],[MH-.1,5.4,125.40,'cheer','happy',0,'Ligtas!'],[EH+.1,5.4,125.40,'shock','shock',0,'Lipat?!'],[BT-.25,20.6,121.96,'cheer','happy',1],QM(AT-.05,930,1010,'think','eyes'),QM(KS,930,1010,'shock','shock'),QM(AP,930,1010,'cheer','happy'),QM(T4,930,1010,'cheer','happy'),[NT-.15,20.395,121.945,'cheer','happy',0,'Malaya na!',,,.085],[PE,20.395,121.945,'think','eyes',0,0,,,.085],[YO,20.395,121.945,'shock','shock',0,0,,,.085],QM(IK-.05,930,1010,'shrug','eyes'),QM(TS+.1,930,1010,'cheer','happy')];
const col=c=>({fill:['#ffffff',c,c],exc:'#10131f'}),zc=(i)=>[B4,T4,L4,P4][i];
const km=(t,a,b,v)=>Math.round(v*eo((t-a)/(b-a)));
return{K,C,SH:[K1+.02,BA+.07,YO+.7],clouds:.2,
pre(t){const[p,hop,i,u]=exAt(t),k=t<.01?1:1;const d=st.d,jmp=i>1&&i<2+PV.length?.4:1;const near=d<700;const h=d*(near?.105:.062);exG.visible=!(t>BA-.05&&t<MH-.05)&&!(t>AP+.05&&t<NT+.9)&&!(t>NT-.1&&t<YO+.27);if(exG.visible){const up=V3(0,1,0).applyQuaternion(cam.quaternion),ri=V3(1,0,0).applyQuaternion(cam.quaternion);if(t>IK+.4)p.multiplyScalar(1+80/R);exG.position.copy(p).addScaledVector(up,hop*h*(t>YO&&t<YO+1?2.4:1.3)*jmp);exG.quaternion.copy(cam.quaternion);const sh=t>YO?0:0;ex.set(t,sh,0,0,h/1.65,t>YO&&t<IK?'up':t>IK?'shrug':'stand',t>YO&&t<IK?'happy':t<TU?'ok':'happy',1,0,0,0);ht.position.set(0,h*1.42+Math.sin(t*5)*h*.04,0);ht.scale.setScalar(h*.55*(1+.07*Math.sin(t*9)))}
 A1.set(eo((t-TU)/1.5),t<CE-.05?1:1-sm((t-CE+.05)/.3));A2.set(sm((t-CE+.1)/.75),t<PL-.2?1:1-sm((t-PL+.2)/.4));
 A3.set(sm((t-MH+.1)/1.0),t<EH?1:1-sm((t-EH)/.3));A4.set(sm((t-BT+.2)/.8),t<KS-.1?1:1-sm((t-KS+.1)/.2));
 AV.forEach((a,j)=>{const s=T0+j*DT;a.set(sm((t-s-.02)/.16),t>s&&t<AP?(t<s+DT?1:.16):0)});
 circ(1135*sm((t-PL+.1)/(BA-PL-.1)),t>PL-.1&&t<BA+.1?1:t>MH-.1&&t<EH?.55*win(t,MH-.1,EH):0);
 BC.forEach((b,j)=>{const on=t>AP&&t<NT-.05||t>IK+.4;b.set(CN[j][1],on?back((t-(t>IK?IK+.4:AP+.06+j*.12))/.3):0,420,t)});
 ['ZB','ZT','ZL','ZP'].forEach((z,j)=>{const a=zc(j)-.12;let k=t>a&&t<NT+.15?sm((t-a)/.4)*(1-sm((t-NT)/.15)):t>IK+.5?sm((t-IK-.5-j*.07)/.35):0;const nxt=[T4,L4,P4,99][j];const hl=t>a&&t<nxt&&t<NT?1:.55;lifts[z].set(k,55*(t>IK?.8:lerp(.6,1.3,hl)))})},
post(t){
 hook('FARTHEST PLACE','FROM YOUR EX?!',t,KU-.05,{s1:156,s2:190,y:350});
 if(t<TU){const[x,y]=pr(exG.position);chip('EX MO',x,y+56,win(t,.12,TU-.1,.25,.2),44,'rgba(190,20,70,.95)','#ffd0dc')}
 big('KUNWARI, TAGA-CUBAO',t,KU-.03,TU-.1,360,{sz:122,...WT});
 if(t>TU-.05&&t<K1)big(`${km(t,TU,N2,205)} KM`,t,TU-.03,K1-.06,370,{sz:230});label('Baguio',BAG,win(t,BG-.1,CE-.1,.25),'',60,210);if(t>TU+.2&&t<PL)label('Cubao',CUB,win(t,TU+.2,PL-.2,.25),'',-120,150);
 big('KULANG!',t,K1-.03,CE-.1,370,{sz:250,...RD});if(t>CE-.05&&t<K2)big(`${km(t,CE,N6,569)} KM`,t,CE,K2-.06,370,{sz:230});label('Cebu',CEB,win(t,CE+.25,PL-.2,.25),'',-120,150);
 big('KULANG PA RIN!',t,K2-.03,PL-.2,370,{sz:170,...RD});big('ANG PINAKAMALAYO…',t,PL-.05,BA-.1,370,{sz:124,...WT});
 big('BALUT ISLAND!',t,BA-.02,MH-.15,370,{sz:176,...GR});big('DULO NG MINDANAO',t,DU-.05,MH-.15,520,{sz:112,...WT});
 if(t>MH-.05&&t<EH)big(`${km(t,MH,N1+.5,1135).toLocaleString('en-US')} KM`,t,MH-.03,EH-.06,370,{sz:220,...GR});if(t>MH)label('Balut Island',[5.366,125.42],win(t,MH+.6,EH-.05,.25),'',250,-330);
 big('PAANO KUNG TAGA-CEBU?',t,EH,BT-.1,370,{sz:112,...WT});big('BATANES NAMAN!',t,BT-.03,AT-.06,370,{sz:156,...BL});if(t>BT&&t<AT)chip(`${km(t,BT,BT+.8,1222).toLocaleString('en-US')} km`,250,800,win(t,BT+.1,AT-.05,.25),56,'rgba(6,60,110,.95)','#8fdcff');if(t>EH+.3)label('Cebu',CEB,win(t,EH+.5,KS-.1,.25),'',-110,150);
 big('ITO ANG NAKAKAGULAT…',t,AT-.03,KS-.06,350,{sz:112,...WT});big('KAHIT SAANG PROBINSYA',t,KS-.03,AP-.06,350,{sz:104});
 if(t>T0&&t<AP-.02){const j=Math.min(PV.length-1,Math.floor((t-T0)/DT)),[k]=far(PV[j][1]);chip(`${PV[j][0]} → ${CN[k][0]}`,W/2,500,1,52,'rgba(8,12,30,.92)',CN[k][2])}
 big('4 NA LUGAR LANG!',t,AP-.03,B4-.08,350,{sz:156});
 const nm=['BATANES','TAWI-TAWI','BALUT ISLAND','PAG-ASA'];nm.forEach((n,j)=>big(n,t,zc(j)-.04,[T4,L4,P4,NT-.2][j]-.06,350,{sz:180,...col(CN[j][2])}));
 CN.forEach((c,j)=>{const on=t>AP&&t<NT?win(t,Math.min(zc(j),AP+.25+j*.12)+.0,NT-.2,.25):win(t,IK+.95+j*.08,99,.25);if(on>.02){const[x,y]=pr(P(...c[1],20));const dy=[t>IK?-6:-80,95,95,-85][j],dx=[t>IK?-190:0,-60,60,70][j];chip(c[0],x+dx,y+dy,on,40,'rgba(8,12,30,.93)',c[2])}});
 big('NAKATAKAS NA!',t,NT-.03,PE-.02,370,{sz:176,...GR});if(t>NT)label('Batanes',[20.45,121.975],win(t,NT+.7,PE+.2,.25),'',330,240);
 const nk=t>NO-.05&&t<IK-.05?back((t-NO+.05)/.35)*cl((IK-.05-t)/.15):0;note(nk,262,'LOCATION ALERT','Your ex is nearby!','#ff2f56','ngayon lang');if(t>YO&&t<IK)big('HALA!',t,YO+.6,IK-.08,620,{sz:200,...RD});
 big('IKAW, TAGA-SAAN',t,IK-.03,99,340,{sz:134,rot:-.03});big('ANG EX MO?',t,TS+.3,99,490,{sz:176,rot:-.03,fill:['#ffe3ec','#ff8db2','#ff3f7f'],exc:'#6d1030'});
 for(const q of[K1,BA-.02,YO+.7,IK-.05])flash(t,q,.35)}}}
