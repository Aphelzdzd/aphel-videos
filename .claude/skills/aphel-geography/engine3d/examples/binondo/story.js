import kit from './kit.js';import CT from './city.js';import PR from './cityprops.js';
export const cfg={flags:['ph'],lifts:[],nest:{B:['M'],M:['L'],L:['N']}};
export default async A=>{const X=kit(A),Y=await CT(A),Z=PR(A,X,Y),{T,P,W,H,cl,lerp,sm,eo,back,win,w,g,txt,label,big,pr,hook,flash,st,mk,RAD,S}=A,{chip,arrow,GR,BL,WT,RD,V3,rnd,puffs}=X,{U,lc,wp,G}=Y,{say,heart}=Z,geo=await(await fetch('data/geo.json')).json();
const N0=w('Noong'),Y4=w('1594'),IB=w('ibinigay'),LU=w('lupang'),KT=w('Katolikong'),TS=w('Tsino'),TP=w('tapat'),IN=w('Intramuros'),MA=w('Marami'),NP=w('nagpakasal'),PI=w('Pilipina'),DI=w('Dito'),PK=w('pinakamatandang'),CH=w('Chinatown'),FU=w('Fun'),IS=w('isla'),IL=w('Ilog'),ES=w('estero'),NK=w('nakapaligid'),D2=w('Dito',1),UN=w('unang'),SN=w('santong'),N2=w('Noong',1),Y9=w('2019'),LI=w('inilawan'),JO=w('Jones'),MY=w('May'),PN=w('nag-prenup'),AK=w('akala'),PA=w('Paris'),NG=w('Ngayon'),US=w('uso'),BD=w('Binondo',1),TU=w('tulay'),PL=w('parol'),FO=w('food'),OG=w('Ongpin'),IK=w('Ikaw'),DD=w('dadalhin'),PT=w('partner');
const CB=[14.6002,120.9747],BR=[14.59573,120.97738],ON=[14.60075,120.97583];
// ---- models
const church=Z.church(...CB,-58*RAD,1.25),bridge=Z.bridge([14.59655,120.9769],[14.59492,120.97785],1.5),arch=Z.arch(14.59875,120.97547,30.5*RAD,1.25,'BINONDO CHINATOWN');
const walls=geo.walls.slice(2,6).map(q=>Z.wall(q,.034,.018));
const oL=[[120.97474,14.59996],[120.97552,14.60051],[120.97572,14.60066],[120.97593,14.60083],[120.97609,14.60098],[120.9763,14.60123],[120.97656,14.60151],[120.97669,14.60163],[120.97695,14.60179],[120.97734,14.60177],[120.97789,14.60162],[120.97867,14.60142],[120.97957,14.60121]].map(([o,a])=>lc(a,o)),lan=Z.lanterns(oL,{h:.0165,wide:.012,r:.0016,step:.012}),lan2=Z.lanterns([[120.97646,14.60141],[120.97656,14.60151],[120.97665,14.6016],[120.97695,14.60179],[120.97734,14.60177]].map(([o,a])=>lc(a,o)),{h:.0135,wide:.013,r:.0011,step:.009,n:6}),lan4=Z.lanterns([[120.97534,14.59897],[120.97511,14.59935]].map(([o,a])=>lc(a,o)),{h:.024,wide:.019,r:.0013,step:.012,n:7}),lan5=Z.lanterns([[120.97616,14.59761],[120.97574,14.59831]].map(([o,a])=>lc(a,o)),{h:.009,wide:.019,r:.0013,step:.018,n:7}),lan3=Z.lanterns([[120.97612,14.60102],[120.97634,14.60127]].map(([o,a])=>lc(a,o)),{h:.0270,wide:.030,r:.0010,step:.011,n:9});
const st1=Z.stall(14.60130,120.97631,-45*RAD+.30,1.05,'SIOPAO',0xd8232f,'steam'),st2=Z.stall(14.60127,120.97645,-45*RAD-.40,1.05,'HOPIA',0x1f7a55,'steam');
const ring=Y.tubeOn([...geo.isle].map(([o,a])=>lc(a,o)),0x4fe0ff,.006,.02,true,900);
// old houses: Binondo side and inside the walls
const inP=(p,x,y)=>{let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const[a,b]=p[i],[d,e]=p[j];if((b>y)!=(e>y)&&x<(d-a)*(y-b)/(e-b)+a)c=!c}return c},IP=(()=>{const p=geo.walls.slice(2,6).flat().sort((a,b)=>a[0]-b[0]||a[1]-b[1]),cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),h=q=>{const s=[];for(const v of q){while(s.length>1&&cr(s.at(-2),s.at(-1),v)<=0)s.pop();s.push(v)}s.pop();return s};return[...h(p),...h([...p].reverse())]})(),hp=[];for(let i=0;i<60;i++)for(let j=0;j<60;j++){const o=120.969+i*.00022,a=14.5862+j*.00029,q=lc(a+(rnd()-.5)*.0001,o+(rnd()-.5)*.0001);if(inP(IP,o,a)&&rnd()<.55)hp.push([q.x,q.z,.020+rnd()*.012,.6+Math.floor(rnd()*2)*1.57,0,0]);else if(inP(geo.isle,o,a)&&rnd()<.16&&Math.hypot(o-120.9757,a-14.5987)>.0009)hp.push([q.x,q.z,.017+rnd()*.010,rnd()*3,1,rnd()])}
const old=Z.houses(hp),smoke=puffs(G,30);
// ---- people
const juan=Z.person({hat2:'salakot',shorts:0x2459b8}),jowa=Z.person({limb:0xf0b48c,torso:0xff5f9a,hair:0x2a1712,skirt:0xff5f9a,bow:0xffd21f}),tsino=Z.person({limb:0xf0c9a0,torso:0x2459b8,hat2:'ming',skirt:0x2459b8,long:1}),pinay=Z.person({limb:0xc98a5a,torso:0xfff3dc,hair:0x1c1210,skirt:0xc8372f,long:1}),bride=Z.person({limb:0xe8b48a,torso:0xffffff,hair:0x2a1712,skirt:0xffffff,long:1,veil:1}),groom=Z.person({limb:0x2b3550,torso:0x2b3550,hat2:'',tie:0xd8232f}),cam1=Z.person({limb:0x7fb4e8,torso:0x3f4a5e,hat:'cap'});
{const b=new T.Group,k=Z.L(0x22242c,.15);Z.box(b,k,.34,.22,.2,0,0,0);Z.cyl(b,k,.09,.16,0,0,.16).rotation.x=Math.PI/2;b.position.set(0,1.0,.42);cam1.o.add(b)}
const halo=(()=>{const m=new T.Mesh(new T.CylinderGeometry(.030,.052,.34,32,1,true),new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{o:{value:0}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 u;uniform float o;void main(){gl_FragColor=vec4(1.,.82,.38,1.)*o*pow(1.-u.y,.7)*smoothstep(0.,.1,u.y+.1)*(.55+.18*sin(u.x*37.));}`}));m.position.copy(lc(...CB,.17));m.renderOrder=28;G.add(m);return m})();
// ---- camera
const C=[[-1,.1,14.47,120.93,300,20,-14,0],[0,1.6,14.5982,120.9760,1.12,54,10,5],
[N0-.1,1.5,14.5945,120.9751,2.5,44,4,2],[MA-.15,1.0,14.5989,120.9757,.66,55,16,4],[DI-.05,1.5,14.5992,120.9756,.90,56,-10,3],[CH-.55,1.25,14.59912,120.97526,.205,66,-30.5,0],
[FU-.08,.01,14.5992,120.9757,2.0,12,0,0],[FU-.07,4.6,14.5992,120.9757,1.72,16,0,-2],[D2-.08,.01,14.6004,120.9750,.44,60,72,0],[D2-.07,2.6,14.6003,120.9749,.30,62,52,-3],
[N2-.1,1.5,14.59585,120.97735,.36,69,50,4,.75],[MY-.1,1.1,14.59614,120.97801,.260,71,58,1.5],[NG-.06,1.3,14.5985,120.9760,.95,58,12,6],[TU-.1,.01,14.5961,120.9772,.50,62,-10,0],[TU-.09,.9,14.5959,120.9773,.36,65,4,3],
[PL-.09,.01,14.60141,120.97649,.125,66,43,0],[PL-.08,2.4,14.60138,120.97646,.088,68,43,0],[IK-.08,.01,14.5973,120.9765,.92,56,12,0],[IK-.07,3.6,14.5973,120.9765,.80,58,4,0]];
const cut=[FU-.08,D2-.08,TU-.1,PL-.09,IK-.08];
const he=()=>st.he||0;
return{K:[[0,14.6,120.97,null]],C,SH:[Y4+.03,CH+.02],clouds:.4,
pre(t){Y.show(t,1);let c=C[0];for(const k of C)if(t>=k[0])c=k;st.he=c[6];
 const olden=sm((t-N0+.1)/.55)*(1-sm((t-DI+.05)/1.0));U.old.value=olden;U.gr.value=t<DI?1-sm((t-N0+.12)/.5):t<DI+3.2?1.0*eo((t-DI)/2.6)*.999+.001:1;U.gc.value.set(...(t<DI-.5?[0,0]:[lc(...CB).x,lc(...CB).z]));
 const ng=t<NG?sm((t-N2+.05)/1.2):1;Z.night(ng);
 const f1=win(t,FU,D2-.05,.3,.15);U.isl.value=t<DI?sm((t-LU+.1)/.35)*(1-sm((t-MA)/.5))*.95:t>IS-.1&&t<D2?.55*sm((t-IS+.1)/.3):0;U.wg.value=t>IS&&t<D2-.05?sm((t-IL+.15)/.5):0;U.dim.value=t>IS-.05&&t<D2-.08?sm((t-IS)/.3):0;
 U.hc.value[1].set(1,.80,.30,t>IS-.05&&t<D2-.08?.42*sm((t-IS)/.3):0);
 const cv=lc(14.6000,120.9745);U.cx.value.set(cv.x,cv.z,.062,1);const ca=lc(14.59875,120.97547);U.cy.value.set(ca.x,ca.z,.030,1);
 church.grow(t<N0?1:t<DI?0.0001+(1-sm((t-N0+.12)/.4))*(t<N0+.5?1:0):back((t-DI-.15)/.6));arch.grow(t<DI?0:back((t-CH+.12)/.5));
 bridge.visible=t<N0+.3||t>DI+.6;bridge.light(i=>t>NG?1:t<LI?0:cl((t-LI-i*.085)/.12));
 for(const o of walls)o.grow(t<DI+.4?back((t-IN+.75)/.5)*(1-sm((t-MA-1.2)/.6)):0);
 old.set(i=>{const q=hp[i];if(t<N0-.1||t>DI+1)return 0;return(q[4]?back((t-KT+.2-q[5]*1.6)/.4):back((t-N0-.1-(i%9)*.05)/.4))*(1-sm((t-DI)/.5))});
 const so=t>PL-.09&&t<IK-.08;lan.set(so||t<DI?0:t<N2?sm((t-CH)/.9):1,ng);lan2.set(so?1:0,ng);lan4.set(t<DI?0:t<FU?sm((t-CH+.35)/.6):0,ng);lan5.set(t<DI?0:t<FU?sm((t-CH+.35)/.6):0,ng);lan3.set(so?1:0,ng);if(so){church.visible=false;const c=lc(14.6005,120.9756);U.cx.value.set(c.x,c.z,.075,1);const e=lc(14.60128,120.97638);U.cy.value.set(e.x,e.z,.034,1)}st1.visible=st2.visible=so;
 const ru=t>IS&&t<D2-.08;ring.set(ru?cl((t-IL+.1)/1.5):0,ru?1:0);halo.material.uniforms.o.value=win(t,UN-.15,N2+.2,.5,.4)*.8;halo.visible=halo.material.uniforms.o.value>.01;
 // couples
 const h=he(),o1={he:h,lean:.42},q=win(t,.0,N0-.02,.35,.12);
 if(t<N0)juan.put(t,14.5963,120.97560,.160,t<2.4?'think':'up','happy',{...o1,op:q,turn:.25}),jowa.put(t,14.5963,120.97668,.152,t<1.9?'stand':'give','happy',{...o1,op:q,turn:-.25});
 else if(t>PL-.1&&t<IK-.08){const s=.0096;juan.put(t,14.60114,120.97616,s,t>FO?'up':'point','happy',{he:45,lean:.25,turn:.25});jowa.put(t,14.60109,120.976225,s*.96,t>FO?[-92,-62,12,8,-10,-6,10,6]:'up','happy',{he:45,lean:.25,turn:-.25})}
 else if(t>=IK-.08){const j=back((t-IK+.05)/.35),b=Math.abs(Math.sin(t*5))*.0;juan.put(t,14.5959,120.97588,.135*j,t<PT?'give':'up','happy',{he:h,lean:.42,turn:.3});jowa.put(t,14.5959,120.97702,.130*j,t<PT?'think':'up','happy',{he:h,lean:.42,turn:-.3})}
 else{juan.put(t,0,0,1,'stand','ok',{op:0});jowa.put(t,0,0,1,'stand','ok',{op:0})}
 {const u=sm((t-MA)/(PI-MA+.05)),dr=1-eo((t-KT+.1)/.4),lk=back((t-KT+.1)/.4)*(1-sm((t-DI+.1)/.3)),s=t<MA?.21:lerp(.21,.105,sm((t-MA+.15)/1.0));tsino.put(t,14.5985,t<MA?120.9757:lerp(120.9757,120.97535,sm((t-MA+.15)/1)),s*Math.max(.01,lk),t<TP?'salute':t<NP?'stand':'give','happy',{op:t>KT-.1&&t<DI+.3?1:0,he:h,lean:.42,y:.25*Math.max(0,dr),turn:t>MA?.35:0});
 pinay.put(t,14.5985,lerp(120.97695,120.97605,u),.101*(1-sm((t-DI+.1)/.3)),t<PI?'walk':[-92,-62,12,8,-10,-6,10,6],'happy',{op:t>MA-.05&&t<DI+.3?1:0,he:h,lean:.42,turn:-.45})}
 {const on=t>MY-.35&&t<NG+.15,k=on?back((t-MY+.3)/.35)*(1-sm((t-NG)/.15)):0,y=.0118;bride.put(t,14.59586,120.97726,.0310*k,t>PA?'salute':'stand','happy',{op:on?1:0,he:58,lean:.25,y,turn:.35});groom.put(t,14.59572,120.97734,.0318*k,t>PA?'shrug':'give','happy',{op:on?1:0,he:58,lean:.25,y,turn:-.35});
 cam1.put(t,14.59553,120.97738,.0225*k,'guard','ok',{op:on?1:0,he:58,lean:.15,y,turn:-1.75})}
 smoke.begin();if(t>FO-.5&&t<IK)for(let i=0;i<16;i++){const v=(t*.7+i/16)%1,p=i%2?st1:st2;smoke.add(p.position.x+Math.sin(i*4+t)*.0012,.0065+v*.010,p.position.z+Math.cos(i*3)*.0010,.0028+v*.006,(1-v)*.55,0xffffff)}
 smoke.end()},
post(t){
 hook('WHY DO COUPLES','DATE IN BINONDO?!',t,w('love')-.1,{s1:150,s2:150,y:370});if(t<N0){big('LOVE STORY',t,w('love')-.05,N0-.12,430,{sz:190,...RD});say('Date tayo?',juan.pos,back((t-1.7)/.2)*cl((3.5-t)/.15),-40);if(t>w('love')-.05){const[x,y]=pr(wp(14.5963,120.97614,.215));heart(x,y-30,130*back((t-w('love')+.05)/.25)*(1+.08*Math.sin(t*9)),cl((N0-.1-t)/.2))}}
 big('1594',t,Y4-.05,IB-.08,380,{sz:250});big('PARA SA MGA TSINO',t,KT-.05,TP-.08,380,{sz:130,...BL});big('KATAPAT LANG!',t,TP-.03,MA-.08,380,{sz:150,...WT});
 label('BINONDO',[14.6012,120.9762],win(t,LU-.05,MA-.1,.25),'',70,270);label('INTRAMUROS',[14.5905,120.9755],win(t,IN-.4,MA-.1,.25),'',150,150);
 {const a=win(t,IN-.2,MA-.1,.25);if(a>.02){const p=pr(wp(14.5937,120.9752,.03)),q=pr(wp(14.5968,120.9757,.02));g.save();g.globalAlpha=cl(a);arrow(p[0],p[1],q[0],q[1],eo((t-IN+.2)/.4),'#ffd21f',15,1);g.restore()}}
 big('IKINASAL SA PILIPINA',t,NP-.05,DI-.08,330,{sz:122,...RD});if(t>PI-.1&&t<DI+.3){const[x,y]=pr(wp(14.5985,120.9757,.128));heart(x,y-20,150*back((t-PI+.1)/.25)*(1+.08*Math.sin(t*9)),cl((DI+.25-t)/.2))}
 big('PINAKAMATANDANG',t,PK-.05,FU-.12,340,{sz:140,...WT});big('CHINATOWN SA MUNDO!',t,CH-.05,FU-.12,490,{sz:136});
 big('FUN FACT!',t,FU-.05,IS-.08,380,{sz:190,...GR});big('ISLA ANG BINONDO!',t,IS-.05,D2-.12,360,{sz:142});
 label('ILOG PASIG',[14.5951,120.9772],win(t,IL-.03,D2-.12,.2),'',-90,40);label('ESTERO DE BINONDO',[14.5988,120.9728],win(t,ES-.05,D2-.12,.2),'',110,-10);label('ESTERO DE LA REINA',[14.6022,120.9789],win(t,ES+.35,D2-.12,.2),'',110,0);
 big('DITO IPINANGANAK',t,D2+.0,UN-.08,360,{sz:142,...WT});big('UNANG SANTONG PILIPINO',t,UN-.04,N2-.12,340,{sz:112,...WT});big('SAN LORENZO RUIZ',t,SN+.02,N2-.12,480,{sz:148});
 big('2019',t,Y9-.05,LI-.08,380,{sz:250});big('JONES BRIDGE',t,JO-.05,MY-.1,380,{sz:180});
 big('PRENUP SA TULAY',t,PN-.05,AK-.08,330,{sz:146,...WT});big('PARIS?!',t,PA-.05,NG-.1,330,{sz:210,...BL});say('Bonjour!',cam1.pos,back((t-PA-.1)/.2)*cl((NG-.15-t)/.12),0);
 for(const f of[PN+.18,PN+.62,AK-.1])flash(t,f,.55);
 big('BINONDO DATE',t,US-.03,TU-.12,380,{sz:180,...RD});
 {const a=win(t,TU-.08,IK-.12,.2,.15),L=[[TU,'1  TULAY'],[PL,'2  PAROL'],[FO,'3  FOOD TRIP']];if(a>.02)L.forEach(([q,s],i)=>chip(s,[185,470,815][i],330,a*back((t-q+.05)/.22),42,t>=q-.05&&(!L[i+1]||t<L[i+1][0]-.05)?'rgba(190,20,40,.96)':'rgba(8,12,30,.9)'))}
 big('DADALHIN MO BA RITO',t,DD-.08,99,340,{sz:128,rot:-.03});big('ANG PARTNER MO?!',t,PT-.38,99,485,{sz:156,rot:-.03,...RD});
 if(t>IK){const[x,y]=pr(wp(14.5959,120.97645,.16));heart(x,y-10,140*back((t-PT)/.25)*(1+.08*Math.sin(t*9)));for(const[a,s,X_,Y_]of[[PT+.25,'OO, TARA!',230,1390],[PT+.5,'SOLO MUNA',545,1390],[PT+.75,'WALA PA!',850,1390]])chip(s,X_,Y_,back((t-a)/.25),42)}
 for(const q of cut)flash(t,q,.35)}}}
