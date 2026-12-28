import kit from './kit.js';import lib from './lib.js';import CT from './city.js';
// Aurum: map scenes only (hook 0-4.6 s, the twist 23.4-29.6 s). The people scenes are film.html; join.py puts them together.
export const cfg={flags:['ph'],lifts:[],nest:{B:['M'],M:['L'],L:['K']}};
export default async A=>{const X=kit(A),Y=await CT(A),Z=lib(A,X),{T,S,P,W,H,cl,lerp,sm,eo,back,win,w,g,rr,txt,big,pr,hook,RAD}=A,{chip,V3}=X,{QM,chat}=Z,{U,lc,wp,G}=Y;
const BLA=14.63367,BLO=121.07389,AU=w('AURUM'),PK=w('pinakasikat'),ST=w('studyante!'),EH=w('Eh'),LU=w('lumipat'),HI=w('Hindi'),LY=w('lumayo!'),NA=w('Nasa'),LO=w('LOOB'),PU=w('Pop'),A2=w('Aurum!'),CUT=4.62,B0=23.40;
const SC=[['UP',14.6549,121.0645,'#a3173c',[-60,-66]],['ATENEO',14.6396,121.0777,'#1f4fd8',[40,-74]],['UST',14.6097,120.9894,'#c98a00',[40,-62]],['FEU',14.6040,120.9865,'#0a6b34',[-6,64]],['LA SALLE',14.5647,120.9932,'#0b8a4a',[165,0]]];
let sky=null;S.traverse(o=>{if(o.material&&o.material.uniforms&&o.material.uniforms.c&&o.renderOrder==-4)sky=o});const nf={value:1};if(sky){sky.material.uniforms.nf=nf;sky.material.fragmentShader='uniform float nf;'+sky.material.fragmentShader.replace('*1.5,1.)','*1.5*nf,1.)')}
const night=k=>U.ni.value=k;
// school lines
const v0=lc(BLA,BLO),AG=new T.Group;AG.position.copy(G.position);AG.quaternion.copy(G.quaternion);S.add(AG);const arcs=SC.map(s=>{const a=lc(s[1],s[2]),d=a.distanceTo(v0),c=new T.CatmullRomCurve3(Array.from({length:40},(_,k)=>{const u=k/39,p=a.clone().lerp(v0,u);p.y=.15+d*.16*Math.sin(Math.PI*u);return p})),ms=[[.06,1,0],[.14,.35,1]].map(([r,op,ad])=>{const m=new T.Mesh(new T.TubeGeometry(c,160,r,6,false),new T.MeshBasicMaterial({color:0xffd04a,transparent:true,opacity:op,depthTest:false,depthWrite:false,blending:ad?T.AdditiveBlending:T.NormalBlending}));m.renderOrder=26;m.frustumCulled=false;AG.add(m);return[m,op]});return(u,k)=>ms.forEach(([m,op])=>{m.visible=u>.005&&k>.01;m.geometry.setDrawRange(0,Math.floor(160*cl(u))*36);m.material.opacity=op*k})});
const C=[[-1,.1,14.600,121.031,33,18,0,0],[0,3.4,14.603,121.0335,29,24,-2,0],[ST-.1,1.05,BLA,BLO,5.5,42,-4,0],[B0-1,.1,14.6305,BLO,2.3,55,14,0],[B0,6,14.6305,BLO,1.7,58,-4,0]];
const K=[QM(0,490,1400,'cheer','happy',0,.085),QM(PK,490,1400,'point','happy',0,.085),QM(ST+.3,150,1400,'think','eyes',0,.085),QM(B0,150,1440,'think','eyes'),QM(HI,150,1440,'cheer','happy'),QM(LO-.05,150,1440,'shock','shock','Ha?!')];
const LK={u:0};
// signs
const neon=(s,x,y,k,{W0=560,h=130,sz=92,c='#ff4f9a',bg='#1a0a16',f='#ffe680',o=1}={})=>{if(k<.02||o<.02)return;g.save();g.globalAlpha=cl(o)*cl(k*2);g.translate(x,y);g.scale(k,k);g.shadowColor=c;g.shadowBlur=36;g.fillStyle=bg;g.strokeStyle=c;g.lineWidth=9;rr(-W0/2,-h/2,W0,h,24);g.fill();g.stroke();g.shadowBlur=0;g.font=`400 ${sz}px Anton`;g.textAlign='center';g.textBaseline='middle';const q=g.createLinearGradient(0,-sz/2,0,sz/2);if(f=='gold'){q.addColorStop(0,'#fff8c8');q.addColorStop(.5,'#ffcf3a');q.addColorStop(1,'#c98212')}g.fillStyle=f=='gold'?q:f;g.fillText(s,0,4);g.restore()};
const gold=(x,y,k,o=1,z=1)=>neon('AURUM',x,y,k*z,{W0:440,h:160,sz:124,c:'#ffc531',bg:'#1c1204',f:'gold',o});
const pinAt=(x,y,k,c='#ff3f5e')=>{if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=9;g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-34,-52,-66,-78,-66,-122);g.arc(0,-122,66,Math.PI,0);g.bezierCurveTo(66,-78,34,-52,0,0);g.fill();g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(0,-122,24,0,7);g.fill();g.restore()};
const glow=(x,y,r,o,c='255,190,60')=>{g.save();g.globalAlpha=o;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${c},.8)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.beginPath();g.ellipse(x,y,r,r*.58,0,0,7);g.fill();g.restore()};
return{K,C,SH:[LO+.02],clouds:.3,
pre(t){Y.show(t,sm((t-ST+.1)/.6));U.gr.value=1;U.gc.value.set(0,0);const n=t>10?1:sm((t-ST+.2)/.8);night(n*.86);nf.value=lerp(1,.16,n);U.cx.value.set(0,0,0,0);arcs.forEach((f,i)=>f(eo((t-PK-.05-i*.12)/.6),t<CUT?1-sm((t-ST+.05)/.5):0))},
post(t){
 if(t<CUT+.1){const[x,y]=pr(wp(BLA,BLO,.05)),dv=sm((t-ST+.05)/.7);
  SC.forEach((s,i)=>{const[a,b]=pr(wp(s[1],s[2],.05)),k=back((t-PK+.1-i*.12)/.28)*(1-dv);if(k<.02)return;g.save();g.globalAlpha=cl(k);g.fillStyle='#fff';g.beginPath();g.arc(a,b,17*k,0,7);g.fill();g.fillStyle=s[3];g.beginPath();g.arc(a,b,11*k,0,7);g.fill();g.restore();chip(s[0],a+s[4][0],b+s[4][1],k,42,s[3],'#fff')});
  const pu=1+.06*Math.sin(t*9);glow(x,y,300,.75*(.8+.2*Math.sin(t*6)));const hit=t<AU?1:1+.35*(1-eo((t-AU)/.3));pinAt(x,y,.95*pu*(t<PK?1-sm((t-PK+.2)/.2):back((t-ST+.05)/.3)),'#f0a713');gold(cl(x,250,W-30-226*hit),y+105,hit*(1+.1*dv),1);
  // the comments that asked for it
  const cm=[['AURUM!',240,700,.45],['AURUM po!',300,840,.80],['Sa AURUM!',235,980,1.12]];cm.forEach(([s,X0,Y0,a],i)=>{const k=back((t-a)/.25)*(1-sm((t-PK+.15)/.25));chat(s,X0,Y0-10*Math.sin(t*3+i),k,{sz:50,side:-40})});
  hook('THE NEW NO. 1','STUDENT BAR?!',t,CUT+.2,{s1:158,s2:196,y:330})}
 else{const[x,y]=pr(wp(BLA,BLO,.012)),dn=sm((t-NA+.05)/.45),ok=t>=LO-.02;
  glow(x,y,360,.6,'255,150,60');
  // POP UP sign grows into a frame, and AURUM drops inside
  const bx=lerp(Math.max(x,470),W/2+40,dn),by=lerp(y+90,y-180,dn),o=back((t-B0+.2)/.25);if(dn<.02)pinAt(x,y,1);
  if(dn>.01){g.save();g.globalAlpha=dn;const w2=lerp(560,790,dn),h2=lerp(120,410,dn);g.shadowColor='#ff4f9a';g.shadowBlur=40;g.fillStyle='rgba(26,10,22,.86)';g.strokeStyle='#ff4f9a';g.lineWidth=11;rr(bx-w2/2,by-66,w2,h2,34);g.fill();g.stroke();g.restore()}
  neon('POP UP KATIPUNAN',bx,by,lerp(1,1.04,dn),{W0:690,h:130,sz:92,o});
  const u=eo((t-EH-.35)/.5),fx=lerp(x,770,u),fy=lerp(y+90,y+400,u),v=eo((t-LO+.14)/.16),ax=lerp(fx,bx,v),ay=lerp(fy,by+205,v),ak=t<EH+.35?0:back((t-EH-.35)/.3);
  if(!ok&&u>.1&&dn<.5){g.save();g.globalAlpha=1-dn;g.setLineDash([26,20]);g.lineDashOffset=-t*90;g.lineWidth=12;g.strokeStyle='#ffd83c';g.beginPath();g.moveTo(x,y+160);g.quadraticCurveTo(x,fy,fx-235,fy);g.stroke();g.restore()}
  gold(ax,ay,ak*(ok?1.18+.25*(1-eo((t-LO)/.25)):1));
  if(t>LU-.05&&t<HI)chip('LUMIPAT?',fx,fy-130,back((t-LU+.05)/.25),44,'#c21f3c','#fff');
  if(t>HI&&t<NA-.02)chip('LAYO: 0 KM!',fx,fy-130,back((t-LY+.25)/.25),52,'#0b8a4a','#fff');
    if(t<HI-.1){big('BAKIT SILA',t,EH,HI-.1,320,{sz:150,fill:['#fff','#ffe9e9'],exc:'#7c0717'});big('LUMIPAT DITO?',t,LU-.05,HI-.1,490,{sz:164})}
  else if(t<NA-.05)big('HINDI SILA LUMAYO!',t,HI,NA-.05,400,{sz:150});
  else big('NASA LOOB DIN PALA!',t,LO-.05,29.75,400,{sz:150})}
}}}
