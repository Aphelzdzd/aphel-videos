import kit from './kit.js';import CT from './city.js';import PR from './cityprops.js';
// SIDEWALK O OBSTACLE COURSE (sample without voice): streets modelled and lit in Blender, standing on the real 3D map.
export const cfg={flags:['ph'],lifts:[],nest:{B:['P'],P:['M1'],M1:['M2','M5'],M2:['M5'],M5:['M3']}};
export default async A=>{const X=kit(A),{T,S,P,W,H,cl,lerp,sm,eo,back,win,w,g,rr,big,pr,st,ground,RAD,txt,orientAt,cam}=A,{chip,WT,RD,GR,BL,V3,rnd,canvasTex}=X,PL=await(await fetch('places.json')).json(),GE=await(await fetch('data/geo.json')).json();
const off=(c,x,z)=>[c[0]-z/110.6,c[1]+x/(111.32*Math.cos(c[0]*RAD))],CI={};
for(const k of['ust','ort']){const c=await CT(A,k);CI[k]={c,z:PR(A,X,c),on:(x,z)=>off(PL[k],x,z)}}
const MC=[14.6085,121.0355],mG=new T.Group;S.add(mG);orientAt(mG,...MC,.012);mG.updateMatrixWorld();const KX=111.32*Math.cos(MC[0]*RAD),mlc=(a,o,h=0)=>V3((o-MC[1])*KX,h,-(a-MC[0])*110.6),MM={c:{G:mG,lc:mlc,wp:(a,o,h=0)=>mlc(a,o,h).applyMatrix4(mG.matrixWorld),U:{ni:{value:0}}},on:(x,z)=>off(MC,x,z)};MM.z=PR(A,X,MM.c);
const U=CI.ust,O=CI.ort,RM=.0015,GY=.0004;
const DP=w('Dapat,'),MT=w('metro'),DN=w('daan!'),L1=w('Level'),ES=w('España!'),PO=w('poste!'),MO=w('motor!'),TG=w('Tagilid'),
 FB=w('Final'),OR=w('Ortigas'),HA=w('haligi!'),TP=w('Tapos'),EC=w('escalator!'),IS=w('Isa-isa'),IK=w('Ikaw,'),SN=w('saan'),PK=w('pinakamahirap'),LK=w('lakaran?');
// ---- streets from Blender in metres: x = across the sidewalk, +z = to the camera. They lie along the real road.
const SP={ust:{ll:[14.60775,120.99075],he:47},ort:{ll:[14.58745,121.05705],he:15}},SW=.165;
const strip=async(I,k,nm,list)=>{const{ll,he}=SP[k],a=he*RAD,o=I.z.grp(...ll,-a,1),M={};o.scale.setScalar(RM);o.position.y=GY;await Promise.all(list.map(async n=>{const v=new T.InterleavedBuffer(new Float32Array(await(await fetch(`bl/${nm}_${n}.bin`)).arrayBuffer()),5),q=new T.BufferGeometry;q.setAttribute('position',new T.InterleavedBufferAttribute(v,3,0));q.setAttribute('uv',new T.InterleavedBufferAttribute(v,2,3));let m;if(n=='wire')m=new T.MeshBasicMaterial({color:0x1b1b20,side:T.DoubleSide});else{const t=await A.tex(`bl/${nm}_${n}.jpg`);t.anisotropy=16;m=new T.MeshBasicMaterial({map:t,side:T.DoubleSide})}const e=new T.Mesh(q,m);e.frustumCulled=false;o.add(e);M[n]=e}));
 return{o,he,M,lp:(x,q)=>{const c=Math.cos(a),s=Math.sin(a);return off(ll,(x*c-q*s)*RM,(q*c+x*s)*RM)},P:(x,y,q)=>{o.updateWorldMatrix(true,false);return V3(x,y,q).applyMatrix4(o.matrixWorld)}}};
const[A1,A2]=await Promise.all([strip(U,'ust','espana',['gnd','road','bld','prop','far','wire','jeep']),strip(O,'ort','ortigas',['gndA','gndB','road','col','esc','far','bus'])]);
A2.M.gndB.material.transparent=true;A2.M.gndB.material.polygonOffset=true;A2.M.gndB.material.polygonOffsetFactor=-1;A2.M.gndB.material.polygonOffsetUnits=-4;A2.M.gndB.renderOrder=14;
for(const Q_ of[A1,A2]){const m=new T.Mesh(new T.PlaneGeometry(3.3,24),new T.MeshBasicMaterial({color:0x4a443b}));m.rotation.x=-Math.PI/2;m.position.set(0,.118,-4);m.frustumCulled=false;Q_.o.add(m)}
const shd=(z,o,w,d)=>{const m=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map:canvasTex(128,256,(x,a,b)=>{x.filter='blur(12px)';x.fillStyle='#000';x.fillRect(20,20,a-40,b-40)}),transparent:true,opacity:.62,depthWrite:false}));m.rotation.x=-Math.PI/2;m.renderOrder=15;o.add(m);return m},JS=shd(0,A1.o,3.0,6.6),BS=shd(0,A2.o,3.8,13);
// ruler of 1.20 m on the ground
const ruler=(()=>{const z=U.z,p=new T.Group,t=canvasTex(1024,256,(x,a,b)=>{x.fillStyle='#ffd21f';x.fillRect(0,0,a,b);x.strokeStyle='#17120a';x.lineWidth=14;x.strokeRect(7,7,a-14,b-14);x.fillStyle='#17120a';for(let i=1;i<24;i++)x.fillRect(i*a/24-3,0,7,i%2?46:80);x.font='900 128px Mont';x.textAlign='center';x.textBaseline='middle';x.fillText('1.20 m',a/2,b*.66)});z.add(p,new T.BoxGeometry(1.2,.05,.34),new T.MeshBasicMaterial({map:t}),0,0,0);for(const e of[-1,1])z.box(p,z.glow(0xe8202c),.05,.5,.36,e*.62,.22,0);p.position.set(-.0,SW+.03,4.75);A1.o.add(p);return p})();
// blue sky for the shots at street level
const SKY=new T.Mesh(new T.SphereGeometry(30000,32,20),new T.ShaderMaterial({side:T.BackSide,transparent:false,blending:T.CustomBlending,blendSrc:T.SrcAlphaFactor,blendDst:T.OneMinusSrcAlphaFactor,depthWrite:false,depthTest:false,uniforms:{o:{value:0},u:{value:V3(0,1,0)}},vertexShader:`varying vec3 q;void main(){q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 q;uniform vec3 u;uniform float o;void main(){float y=dot(normalize(q),u);gl_FragColor=vec4(mix(vec3(.80,.90,.97),vec3(.30,.60,.93),smoothstep(-.02,.45,y)),o);}`}));SKY.renderOrder=-2;SKY.frustumCulled=false;S.add(SKY);
// ---- people
const SKN=[0xe0a878,0xc98a5a,0xf0c49a,0xb9794a],kitOn=(z,m)=>{const L=z.L,b=new T.Group,um=new T.Group,t=canvasTex(128,128,(x,a)=>{x.fillStyle='#2f9e57';x.fillRect(0,0,a,a);x.fillStyle='#ffd75a';for(let i=0;i<4;i++)for(let j=0;j<4;j++)if((i+j)%2)x.fillRect(i*32,j*32,32,32)}),bm=new T.MeshLambertMaterial({map:t,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.3});z.add(b,new T.BoxGeometry(.5,.42,.26),bm,0,-.24,0);z.add(b,new T.TorusGeometry(.15,.03,8,18,Math.PI),L(0x7a4a26,.3),0,-.03,0);b.position.set(-.34,-.02,.12);m.hip.add(b);
 for(let i=0;i<8;i++){const c=z.add(um,new T.SphereGeometry(.78,6,8,i*Math.PI/4,Math.PI/4,0,1.15),L(i%2?0xffffff:0xe8202c,.42),0,0,0);c.material.side=T.DoubleSide;c.scale.y=.62}z.cyl(um,L(0x3a3f4a,.2),.022,1.15,0,-.12,0);um.position.set(.42,1.25,.05);m.hip.add(um);m.um=um;m.by=b;return m};
const JU=kitOn(U.z,U.z.person({hat2:'salakot',shorts:0x2459b8})),JO=kitOn(O.z,O.z.person({hat2:'salakot',shorts:0x2459b8})),JE=MM.z.person({hat2:'salakot',shorts:0x2459b8}),
 PP=[0,1,2,3,4,5].map(i=>O.z.person({limb:SKN[i%4],torso:[0x3a9bff,0xffc21e,0xff5a6e,0x35c06a,0x9a5cff,0xff8a3a][i],hair:i%2?0x1f1512:0,skirt:i==3?0x27324a:0,shorts:i==3?0:0x27324a,bag:i%3==0?0x2b3a5c:0})),WK=[0,1].map(i=>U.z.person({limb:SKN[i+1],torso:[0x35c06a,0x9a5cff][i],hair:i?0x1f1512:0,shorts:0x27324a}));
const ln=(I,k,c,r)=>I.c.tubeOn(GE[k].map(p=>I.c.lc(...p)).filter(p=>Math.abs(p.x)<1.2&&Math.abs(p.z)<1.3),c,r,.012,false,300),E1=ln(U,'espana',0xffd21f,.0062),E2=ln(O,'mrt',0xffd21f,.0062);
const RGS=['ust','ort'].map(()=>A.mk(0xffd21f)),QS=[[14.6245,121.0520],[14.5800,121.0180],[14.5830,120.9960],[14.6300,120.9930],[14.6440,121.0290],[14.6080,121.0760],[14.5730,121.0720]];
// ---- camera: C flies over the map, VP = eye and target in metres inside a street
const lk=(k,x,z)=>(k=='ust'?A1:A2).lp(x,z),C=[[-1,.05,...lk('ust',2,-9),.036,62,47,0],[L1-.30,1.15,...U.on(.10,.10),2.0,50,40,3,0],[ES+.62,1.05,...lk('ust',2,-9),.034,62,47,0,0],
 [FB-.42,1.25,...O.on(.02,.02),1.85,52,8,3,2.05],[HA-1.0,1.0,...lk('ort',2,-9),.034,62,15,0,0],
 [IK-.45,1.25,...MM.on(-.3,.9),21.5,36,0,0,0]];
const VP=[[A1,-1,L1-.30,[[-1,-.25,2.35,6.3,.28,1.55,1.0],[DP-.45,-.30,2.15,6.0,.22,1.5,1.0],[DP+.15,-.05,2.95,11.3,.05,.98,4.3],[L1,-.25,3.0,11.0,.05,.98,4.3]]],
 [A1,ES+1.0,FB-.40,[[ES+1.0,.35,3.7,9.6,.05,1.25,-2.4],[PO+.35,.25,3.25,8.4,.0,1.3,-2.0],[TG-.35,.1,3.0,7.7,.0,1.3,-1.4],[TG+.35,-.35,2.35,6.2,-.02,1.35,1.0],[FB,-.42,2.3,6.0,-.02,1.35,1.2]]],
 [A2,HA-.62,IK-.42,[[HA-.7,-.2,3.6,9.8,.05,1.55,-.8],[HA+.3,-.25,3.25,9.0,.05,1.6,-.6],[IS-.3,-.35,3.1,8.6,.05,1.6,-.4],[IS+.5,-.85,3.0,8.6,-.30,1.45,.4],[IK,-.95,2.9,8.3,-.32,1.45,.6]]]];
const eye=(L,t)=>{let i=0;while(i<L.length-2&&t>=L[i+1][0])i++;const a=L[i],b=L[i+1],u=sm((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],u))},nearK=t=>{let k=0;for(const[,a,b]of VP)k=Math.max(k,sm((t-a)/(a<0?.01:.62))*(1-sm((t-b)/.45)));return k},q0=new T.Quaternion,m4=new T.Matrix4;
const seg=[[U,-1,FB+.55],[O,FB-.1,IK+.45],[MM,IK-.35,99]];
const up=(t,t0,t1=99,d=.3)=>Math.max(0,back((t-t0)/d)*cl((t1-t)/.15)),drop=(o,t,t0,h=9)=>{const u=cl((t-t0+.28)/.28),b=t>t0?Math.exp(-(t-t0)*9)*Math.abs(Math.sin((t-t0)*22))*.25:0;o.visible=u>0;o.position.y=.34+h*(1-u*u)+b};
const il=(t,s,a,b)=>chip(s,W/2,1392,win(t,a,b,.2),27,'rgba(8,12,30,.72)','rgba(255,255,255,.35)');
const tag=(c,s,ll,h,k,bg,sz=46)=>{if(k<.02)return;const[x,y,v]=pr(c.wp(...ll,h));if(!v)return;const[x0,y0]=pr(c.wp(...ll,.012));g.save();g.globalAlpha=cl(k);g.strokeStyle='#ffd83c';g.lineWidth=6;g.beginPath();g.moveTo(x0,y0);g.lineTo(x,y);g.stroke();g.fillStyle='#ffd83c';g.beginPath();g.arc(x0,y0,11,0,7);g.fill();g.restore();chip(s,x,y,k,sz,bg)};
const Y0=GY+SW*RM,hU=1.62*RM;let hit=null;
const go=(m,S_,t,x,q,p,f,k=1,o={})=>{if(k>.03)m.put(t,...S_.lp(x,q),hU*Math.max(.01,k)*(o.s||1),p,f,{he:S_.he,lean:.10,y:Y0,...o}),m.sh.position.y=Y0+.00001},carry=(m,c,b)=>{m.um.scale.set(lerp(.16,1,c),lerp(1.5,1,c),lerp(.16,1,c));m.by.scale.setScalar(Math.max(.01,b))};
const lp1=(P_,u)=>{for(let i=0;i<P_.length-1;i++)if(u<=P_[i+1][0]){const a=P_[i],b=P_[i+1],v=sm((u-a[0])/(b[0]-a[0]));return[lerp(a[1],b[1],v),lerp(a[2],b[2],v)]}const e=P_.at(-1);return[e[1],e[2]]};
return{K:[[0,14.6,121,null]],C,SH:[],clouds:.2,
cam(t){for(const[Q_,a0,b0,L]of VP){const k=sm((t-a0)/(a0<0?.01:.62))*(1-sm((t-b0)/.45));if(k<.001)continue;let sk=0;for(const h of[.03,HA+.02,EC+.02])if(t>=h&&t<h+.5)sk+=Math.exp(-(t-h)*8);const e=eye(L,t),br=.02*Math.sin(t*2.1),a=Q_.P(e[0]+br+.05*sk*Math.sin(t*71),e[1]+.012*Math.sin(t*3.3)+.06*sk*Math.cos(t*83),e[2]),b=Q_.P(e[3],e[4],e[5]),u=V3(0,1,0).transformDirection(Q_.o.matrixWorld);m4.lookAt(a,b,u);q0.setFromRotationMatrix(m4);const d=cam.position.distanceTo(a);cam.position.lerp(a,k);cam.quaternion.slerp(q0,k);cam.near=Math.max(.00025,d*(1-k)*.03);cam.updateProjectionMatrix();cam.updateMatrixWorld()}},
pre(t){st.t=t;const act=new Set(seg.filter(s=>t>s[1]&&t<s[2]).map(s=>s[0]));
 for(const c of[U,O]){const v=act.has(c);c.c.show(t,v?1:0);if(!v)c.c.G.visible=false;const V=c.c.U;V.gr.value=1;V.wg.value=0;V.dim.value=0;V.hc.value.forEach(v=>v.set(0,0,0,0));V.cx.value.set(0,0,0,0)}
 mG.visible=act.has(MM);[JU,JO,JE,...PP,...WK].forEach(m=>m.k());hit=null;
 const nk=nearK(t);SKY.visible=nk>.01;if(SKY.visible){SKY.position.copy(cam.position);SKY.material.uniforms.o.value=nk;SKY.material.uniforms.u.value.copy(cam.position).normalize()}
 const hide=(I,Q_,n)=>{const e=I===U,a=I.c.lc(...Q_.lp(4,e?-24:-48)),b=I.c.lc(...Q_.lp(e?6:34,e?-130:80));I.c.U.cx.value.set(a.x,a.z,e?.085:.095,1);I.c.U.cy.value.set(b.x,b.z,e?.135:.135,n>.02?1:0);I.c.U.hz.value=.25+.6*nk;Q_.o.visible=true};
 // Espana
 if(act.has(U)){const wide=sm((t-L1+.15)/.4)*(1-sm((t-ES-.68)/.35));hide(U,A1,Math.max(nk,t>ES+.8&&t<FB?1:0));E1.set(cl((t-L1-.05)/.6),wide);
  {const k=up(t,DP-.05,L1-.1);ruler.visible=k>.02;ruler.scale.set(Math.max(.01,k)*(t>MT-.2&&t<MT+.4?1+.12*Math.sin((t-MT+.2)/.6*Math.PI):1),1,1)}
  const jz=t<L1?lerp(-19,12,cl(t/6.6)):lerp(-24,10,cl((t-ES-.4)/5.2));A1.M.jeep.position.set(0,0,jz+3.2);JS.position.set(3.75,-.03,jz-.7);
  if(t<DP-.35){const u=eo(cl((t+.02)/.25)),b=t>1.9;carry(JU,1,1);go(JU,A1,t,-.02-.10*u,1.25+.10*(1-u),b?'shrug':'shock',b?'sad':'wide',1,{turn:.35});hit=[.62,1.75,1.45]}
  else if(t<L1+.6){carry(JU,1,1);const u=sm((t-DP+.38)/.62);go(JU,A1,t,lerp(-.12,0,u),lerp(1.25,4.15,u),t<DP+.12?'walk':t<MT?'point':'up',t<DP?'ok':'happy',1,{turn:.35*(1-u)})}
  else{const[x,q]=lp1([[ES+.8,.05,-6.4],[PO+.2,.35,-4.4],[MO,.42,-2.7],[TG-.25,-.02,-.6],[TG+.55,-.24,1.0],[FB+.3,-.12,2.3]],t),sd=sm((t-TG+.35)/.3)*(1-sm((t-TG-1.1)/.3));carry(JU,1-sd,1);go(JU,A1,t,x,q,sd>.5?'up':'walk',t<PO-.1?'happy':sd>.5?'wide':'ok',1,{turn:.95*sd});WK.forEach((m,i)=>go(m,A1,t,lerp(.3,.1,cl((t-MO)/1.5))-.12*i,q-1.9-i*1.2,'walk','ok',t>ES+.8?1:0))}
 }else E1.set(0,0);
 // Ortigas
 if(act.has(O)){const wide=1-sm((t-HA+.98)/.35);hide(O,A2,t>HA-.85&&t<IK+.1?1:0);O.c.U.hc.value[1].set(1,.80,.12,cl((t-OR+.1)/.25)*wide);E2.set(cl((t-FB)/.6),wide);
  const dr=(m,t0,h)=>{const u=cl((t-t0+.30)/.30),b=t>t0?Math.exp(-(t-t0)*9)*Math.abs(Math.sin((t-t0)*22))*.22:0;m.visible=u>0;m.position.y=h*(1-u*u)+b};dr(A2.M.col,HA,11);dr(A2.M.esc,EC,12);A2.M.gndB.visible=t>HA-.15;A2.M.gndB.material.opacity=lerp(0,.5,cl((t-HA+.1)/.1))+.5*cl((t-EC+.1)/.1);
  const bz=lerp(-12,3,cl((t-HA+.6)/6));A2.M.bus.position.set(0,0,bz+5.5);BS.position.set(3.95,-.03,bz-5.5);
  {const sq=sm((t-EC-.10)/.3);carry(JO,1-sq,1);const[x,q]=lp1([[HA-.8,-.1,-1.0],[HA-.05,.0,1.3],[EC-.12,.0,1.3],[EC+.18,-.88,1.55],[IS+.1,-.88,1.6],[IK,-.70,2.5]],t);go(JO,A2,t,x,q,t<HA-.1?'walk':t<IS-.1?'shock':'walk',t<HA-.1?'happy':t<IS-.1?'wide':'ok',t>HA-1.1?1:0,{turn:t<EC?.25*sm((t-HA)/.2):.25*(1-sm((t-IS)/.4))});
   PP.forEach((m,i)=>{const z=lerp(-3.4-i*1.0,.35-i*.98,sm((t-HA)/1.7))+Math.max(0,t-IS-.15)*.80;go(m,A2,t,lerp([.5,-.7,.7,-.5,.3,-.7][i],-.88,sm((t-EC+.65)/.6)),z,t>IS||t<HA?'walk':'stand',i%3==1&&t>EC?'no':'ok',t>HA-1.1?1:0,{})})}
 }else E2.set(0,0);
 // the question on the whole metro
 RGS.forEach((r,i)=>r.set(i?PL.ort:SP.ust.ll,cl((t-IK-.2)/.3),2.0,t));
 if(act.has(MM)&&t>IK)JE.put(t,...MM.on(-.3,4.1),3.7*Math.max(.01,up(t,IK+.3)),'think','happy',{he:0,lean:.5})},
post(t){const ttl=(s,a,b,y,o)=>big(s,t,a,b,y,o),z=(p,h)=>pr(p);
 if(t<DP-.40){A.hook('SIDEWALK O','OBSTACLE COURSE?!',t,DP-.42,{s1:172,s2:152,y:300});if(hit&&t<1.7){const[x,y]=pr(A1.P(...hit)),u=cl(t/.12+.82),q=cl((1.7-t)/.2);g.save();g.translate(x+130,y+30);g.rotate(.12+.02*Math.sin(t*20));g.scale(u,u);g.globalAlpha=q;g.beginPath();for(let i=0;i<24;i++){const a=i*Math.PI/12,r=i%2?118:172;g[i?'lineTo':'moveTo'](Math.cos(a)*r*1.18,Math.sin(a)*r*.82)}g.closePath();g.fillStyle='#ffd21f';g.strokeStyle='#17120a';g.lineWidth=9;g.fill();g.stroke();g.restore();txt('BONK!',x+130,y+32,84*u,{f:'Anton',wt:400,rot:.1,al:q,fill:'#e8202c',st:'#fff',lw:.16})}il(t,'ilustrasyon',.3,DP-.5);return}
 if(t<L1-.05){ttl('DAPAT MAY',DP-.05,L1-.40,285,{sz:140,...WT});ttl('1.20 METRO',DP+.55,L1-.40,460,{sz:205});il(t,'pinakamababang luwag sa pamantayan (BP 344)',MT,L1-.4);return}
 if(t<FB-.1){const e=ES+.72;ttl('LEVEL 1',L1-.05,e,290,{sz:190,...WT});ttl('ESPAÑA',ES-.08,e,475,{sz:215});tag(U.c,'España Blvd., Maynila',[14.6112,120.9946],.17,win(t,ES+.05,e,.2,.12));
  const ar=(Q_,p,dx,dy,a,b)=>{const k=win(t,a,b,.25,.15);if(k<.02)return;const[x,y,v]=pr(Q_.P(...p));if(v)X.arrow(x+dx,y+dy,x+dx*.12,y+dy*.12,cl(k),'#ffd21f',15)};ar(A1,[.42,2.2,1.15],190,-60,PO-.1,MO-.2);ar(A1,[-.62,2.4,-3.4],-150,-110,PO+.08,MO-.2);ar(A1,[-.95,1.1,.35],-60,-190,MO-.12,TG-.2);ar(A1,[1.02,1.1,-2.0],120,-170,MO+.05,TG-.2);
  ttl('MAY POSTE...',PO-.15,MO-.22,300,{sz:175});ttl('MAY MOTOR...',MO-.12,TG-.10,300,{sz:175,...RD});ttl('TAGILID KA NA!',TG-.03,FB-.45,300,{sz:172,...BL});il(t,'ilustrasyon, hindi eksaktong lugar',PO-.1,FB-.45);return}
 if(t<IK-.1){const e=HA-.72;ttl('FINAL BOSS',FB-.05,e,290,{sz:205,...RD});ttl('ORTIGAS STATION',OR-.08,e,475,{sz:150});tag(O.c,'MRT-3 Ortigas',PL.ort,.20,win(t,OR+.05,e,.2,.12));ttl('MGA HALIGI!',HA-.05,TP-.02,300,{sz:185,...WT});ttl('TAPOS... ESCALATOR!',TP+.06,IS-.15,300,{sz:135});ttl('ISA-ISA LANG!',IS-.05,IK-.4,300,{sz:185,...RD});il(t,'ilustrasyon ng makitid na sidewalk',HA-.1,IK-.45);return}
 QS.forEach((p,i)=>{const k=back((t-SN-.05-i*.13)/.22);if(k<.02)return;const[x,y,v]=pr(P(...p,ground(...p)));if(!v)return;const s=k*(1+.06*Math.sin(t*6+i));txt('?',x,y-30,96*s,{f:'Anton',wt:400,fill:['#fff6b0','#ffd21f','#ff9d00'],st:'#17120a',lw:.18})});
 tag(MM.c,'España',SP.ust.ll,1.5,win(t,IK+.35,99,.25),undefined,36);tag(MM.c,'Ortigas',PL.ort,1.5,win(t,IK+.45,99,.25),undefined,36);
 ttl('SAAN ANG PINAKAMAHIRAP',SN-.05,99,285,{sz:112,...WT,rot:-.03});ttl('LAKARAN SA INYO?',PK-.02,99,440,{sz:160,rot:-.03})}}};
