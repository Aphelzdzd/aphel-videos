import kit from './kit.js';
export const cfg={flags:['ph','us'],lifts:[],nest:{B:['D'],D:['L']}};
export default async function(A){const X=kit(A),{T,S,cam,P,W,H,RAD,cl,lerp,sm,eo,back,win,w,mk,lam,st,g,txt,rr,label,big,pr,hook,flash}=A,{rnd,V3,world,camJ,shake,puffs,boom,splash,man,canvasTex,chip,arrow,RD,GR,BL,WT}=X;
const PG=w('Pero'),GN=w('ginawa'),BK=w('barkong'),PD=w('pandigma!'),IT=w('Ito'),FR=w('Fraile'),BU=w('bunganga'),N1=w('Noong'),Y9=w('1909'),PI=w('pinatag'),HG=w('hanggang'),TU=w('tubig'),TA=w('Tapos'),BI=w('binuhusan'),SE=w('semento'),MH=w('mahigit'),ME=w('metro'),AP=w('apat'),KY=w('kanyon!'),B2=w('Barkong'),HI=w('hindi',1),AA=w('aandar!'),N2=w('Noong',1),Y4=w('1942'),HA=w('halos'),TN=w('tinamaan'),P2=w('Pero',1),HU=w('huling'),MI=w('minuto'),BB=w('bumabaril'),KN=w('kanyon'),NY=w('niya!'),ND=w('Nandoon'),NG=w('ngayon'),KK=w('kinakalawang'),IK=w('Ikaw'),PP=w('papasok'),LO=w('loob?');
const Pa=(la,lo,h=.05)=>P(la,lo,h).toArray(),WD=world(),{J}=WD,sm_=puffs(J,150),fi=puffs(J,26,1);
// far shores of the bay
{const mt=(x,z,w_,h_,c)=>{const G=new T.PlaneGeometry(w_,h_,120,8),p=G.attributes.position;for(let i=0;i<p.count;i++){const u=(p.getX(i)/w_+.5),v=p.getY(i)/h_+.5;p.setY(i,v*h_*(.25+.75*Math.pow(Math.sin(Math.PI*u),1.2))*(.62+.24*Math.sin(u*17+z)+.14*Math.sin(u*41)))}const m=new T.Mesh(G,new T.MeshBasicMaterial({color:c}));m.position.set(x,-.2,z);J.add(m)};mt(-50,-190,210,26,0x6fa6b8);mt(95,-175,160,16,0x7db4c0)}
// the rock islet
const RG=new T.CylinderGeometry(1,1,1,120,26),rk=new T.Mesh(RG,new T.MeshLambertMaterial({vertexColors:true,emissive:0x2a2a22,emissiveIntensity:.5}));{const p=RG.attributes.position,c=[];for(let i=0;i<p.count;i++){const v=p.getY(i)+.5,x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z),a=Math.atan2(z,x);const nr=(1+.14*Math.sin(a*3+1)+.09*Math.sin(a*7)+.05*Math.sin(a*15+v*9)),tp=1-.72*Math.pow(v,1.25);const pk=1+.35*Math.sin(a*2+.7)*v;const X_=x*4.6*nr*tp,Z_=z*2.1*nr*tp;let Y=v*3.5*pk;if(r<.98&&v>.9)Y=3.4+.9*(1-r)+.3*Math.sin(a*2);Y+=.16*Math.sin(X_*5+Z_*4)*Math.sin(Y*6+X_*3);p.setXYZ(i,X_,Y-.1,Z_);const n=.5+.5*Math.sin(X_*6+Y*9)*Math.sin(Z_*7),gr=cl((Y-1.5)/1.6)*(.45+.55*n);c.push(lerp(.42+.12*n,.24,gr),lerp(.38+.11*n,.45,gr),lerp(.32+.10*n,.18,gr))}RG.setAttribute('color',new T.Float32BufferAttribute(c,3));RG.computeVertexNormals();J.add(rk)}
// ---- Fort Drum: 107 x 44 m, about 12 m above the water. 1 unit = 10 m
const FT=new T.Group;J.add(FT);const con=canvasTex(1024,256,(x,w_,h_)=>{x.fillStyle='#b6b4aa';x.fillRect(0,0,w_,h_);for(let i=0;i<900;i++){x.fillStyle=`rgba(${rnd()<.5?'70,68,60':'235,232,220'},${rnd()*.13})`;const s=8+rnd()*40;x.fillRect(rnd()*w_,rnd()*h_,s,s*.4)}x.strokeStyle='rgba(70,68,60,.35)';x.lineWidth=2;for(let i=1;i<5;i++){x.beginPath();x.moveTo(0,i*52);x.lineTo(w_,i*52);x.stroke()}for(let i=0;i<16;i++){x.beginPath();x.moveTo(i*64,0);x.lineTo(i*64,h_);x.stroke()}});con.wrapS=con.wrapT=T.RepeatWrapping;con.repeat.set(.18,.6);
const rst=canvasTex(1024,256,(x,w_,h_)=>{x.fillStyle='#a08a72';x.fillRect(0,0,w_,h_);for(let i=0;i<700;i++){x.fillStyle=['rgba(120,58,24,.22)','rgba(60,48,38,.22)','rgba(196,176,150,.2)','rgba(70,90,50,.16)'][i%4];const s=10+rnd()*46;x.fillRect(rnd()*w_,rnd()*h_,s*.35,s*1.5)}});rst.wrapS=rst.wrapT=T.RepeatWrapping;rst.repeat.set(.18,.6);
const cm=new T.MeshLambertMaterial({map:con,emissive:0x55544e,emissiveIntensity:.35}),stl=lam(0x7e8a92,.25),stl2=lam(0x5f6a72,.22),drk=new T.MeshBasicMaterial({color:0x0c0d12});
const hullS=new T.Shape;hullS.moveTo(-5.3,-1.2);hullS.quadraticCurveTo(-5.35,-1.9,-4.4,-2.05);hullS.lineTo(1.4,-2.2);hullS.quadraticCurveTo(4.0,-1.9,5.4,0);hullS.quadraticCurveTo(4.0,1.9,1.4,2.2);hullS.lineTo(-4.4,2.05);hullS.quadraticCurveTo(-5.35,1.9,-5.3,1.2);hullS.closePath();
const hG=new T.ExtrudeGeometry(hullS,{depth:1.5,bevelEnabled:true,bevelSize:.10,bevelThickness:.06,bevelSegments:2,curveSegments:20});hG.rotateX(-Math.PI/2);const hull=new T.Mesh(hG,cm);FT.add(hull);
const top=new T.Group;FT.add(top);const add=(p,G,m,x,y,z,rx=0,ry=0,rz=0)=>{const q=new T.Mesh(G,m);q.position.set(x,y,z);q.rotation.set(rx,ry,rz);p.add(q);return q};
add(top,new T.BoxGeometry(4.2,.55,2.6),cm,-1.0,1.6,0);add(top,new T.BoxGeometry(2.2,.5,3.0),cm,-3.7,1.65,0);for(let i=0;i<4;i++)for(const s of[-1,1])add(top,new T.BoxGeometry(.24,.2,.03),drk,-4.4+i*.45,1.7,s*1.51);
for(const s of[-1,1])for(const x of[-.6,-2.0]){add(top,new T.CylinderGeometry(.34,.38,.5,20),cm,x,.75,s*2.15);add(top,new T.CylinderGeometry(.055,.07,1.1,12),stl2,x+.25,.8,s*2.75,Math.PI/2*s*.95)}
// cage mast
const mast=new T.Group;top.add(mast);mast.position.set(-2.4,1.85,0);{const n=14,h_=3.2,lnk=(a,b,r=.018)=>{const d=b.clone().sub(a),q=new T.Mesh(new T.CylinderGeometry(r,r,d.length(),5),stl2);q.position.copy(a).add(b).multiplyScalar(.5);q.quaternion.setFromUnitVectors(V3(0,1,0),d.normalize());mast.add(q)};for(let i=0;i<n;i++)for(const s of[1,-1]){const a=i/n*6.283,b=a+s*1.9;lnk(V3(Math.cos(a)*.62,0,Math.sin(a)*.62),V3(Math.cos(b)*.3,h_,Math.sin(b)*.3))}for(let k=1;k<6;k++){const u=k/6,r=lerp(.62,.3,u)*(1-.35*Math.sin(Math.PI*u));add(mast,new T.TorusGeometry(r,.016,6,28),stl2,0,u*h_,0,Math.PI/2)}add(mast,new T.CylinderGeometry(.46,.42,.1,20),stl,0,h_,0);add(mast,new T.CylinderGeometry(.34,.36,.34,20),stl,0,h_+.24,0);add(mast,new T.CylinderGeometry(.42,.42,.06,20),stl,0,h_+.44,0)}
const flg=add(top,new T.PlaneGeometry(1.1,.62,10,4),new T.MeshBasicMaterial({map:null,side:T.DoubleSide}),-4.55,3.2,0);{const im=A.FL.us;flg.material.map=new T.CanvasTexture(im);flg.material.needsUpdate=true}add(top,new T.CylinderGeometry(.03,.04,2.0,8),stl2,-5.1,2.7,0);
const mkT=(x,y)=>{const o=new T.Group,b=new T.Mesh(new T.CylinderGeometry(.86,.92,.62,40),cm);b.position.y=-.2;o.add(b);const r=new T.Group;o.add(r);const s=new T.Shape;s.moveTo(-.95,-.62);s.lineTo(.45,-.72);s.lineTo(1.0,-.45);s.lineTo(1.0,.45);s.lineTo(.45,.72);s.lineTo(-.95,.62);s.closePath();const G=new T.ExtrudeGeometry(s,{depth:.5,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2});G.rotateX(-Math.PI/2);const m=new T.Mesh(G,stl);m.position.y=.14;r.add(m);const gs=[-.28,.28].map(z=>{const k=new T.Group;k.position.set(.9,.42,z);const c=new T.Mesh(new T.CylinderGeometry(.085,.13,2.3,18),stl2);c.rotation.z=-Math.PI/2;c.position.x=1.1;k.add(c);const e=new T.Mesh(new T.CylinderGeometry(.115,.115,.16,18),stl2);e.rotation.z=-Math.PI/2;e.position.x=2.2;k.add(e);const h=new T.Mesh(new T.CircleGeometry(.07,16),drk);h.rotation.y=Math.PI/2;h.position.x=2.29;k.add(h);r.add(k);return k});o.position.set(x,y,0);top.add(o);return{o,r,gs}};
const T1=mkT(2.75,1.75),T2=mkT(.55,2.35);
const door=new T.Group;FT.add(door);add(door,new T.PlaneGeometry(.9,1.05),drk,0,0,0);{const fr=lam(0x6b4a34,.2);for(const s of[-1,1])add(door,new T.BoxGeometry(.12,1.2,.14),fr,s*.5,0,.02);add(door,new T.BoxGeometry(1.12,.12,.14),fr,0,.58,.02)}door.position.set(1.0,.72,2.40);
FT.traverse(m=>m.frustumCulled=false);
// foam ring, wooden forms, cement chute
const foam=new T.Mesh(new T.ShapeGeometry(hullS,20),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.35,depthWrite:false}));foam.rotation.x=-Math.PI/2;foam.position.y=.04;J.add(foam);
const wd=lam(0xc08a4a,.3),forms=new T.Group;J.add(forms);for(let i=0;i<13;i++)for(const s of[-1,1]){const x=-4.6+i*.62,q=new T.Mesh(new T.BoxGeometry(.09,2.2,.09),wd);q.position.set(x,.95,s*2.42);forms.add(q)}for(const y of[.5,1.1,1.7])for(const s of[-1,1]){const q=new T.Mesh(new T.BoxGeometry(7.8,.08,.07),wd);q.position.set(-.9,y,s*2.47);forms.add(q)}
const mix=new T.Group;J.add(mix);{const y=lam(0xf2a71b,.35),d=add(mix,new T.CylinderGeometry(.5,.75,1.3,24),y,0,0,0,0,0,1.05);add(mix,new T.TorusGeometry(.5,.07,10,28),stl2,.56,.32,0,0,Math.PI/2,1.05-Math.PI/2);mix.d=d}
const pour=new T.Mesh(new T.CylinderGeometry(.26,.34,1,16),lam(0xaaa89e,.35));J.add(pour);
const mn=[0,1,2,3].map(i=>man(J,{limb:0xd9c8a0,torso:i%2?0xb99a5e:0xe8dcc0,hat:'cap',c1:0xc8b27a,c2:0x8a7440}));
// planes 1942
const pls=[0,1,2,3].map(()=>{const o=new T.Group,m=lam(0x59645a,.2),r=new T.MeshBasicMaterial({color:0xc41e2a});add(o,new T.CapsuleGeometry(.16,1.5,6,14),m,0,0,0,0,0,Math.PI/2);add(o,new T.BoxGeometry(.42,.05,2.7),m,.15,0,0);add(o,new T.BoxGeometry(.25,.04,.95),m,-.8,.05,0);add(o,new T.BoxGeometry(.28,.4,.04),m,-.82,.22,0);for(const s of[-1,1])add(o,new T.CircleGeometry(.14,20),r,.15,-.03,s*.95,Math.PI/2);J.add(o);return o});
const LM=IT-.1,L2=N1-.12,GU=[[BB-.05,0],[KN-.08,1],[NY+.25,0]],HT=[[HA-.1,-3,1.7,1.6,1],[HA+.22,4.4,.2,3.2,0],[HA+.5,-1,2,0,1],[HA+.78,2.0,.2,-3.4,0],[HA+1.0,-4,1.6,-.6,1],[HA+1.22,.2,.2,3.6,0],[HA+1.45,3.4,1.5,.9,1],[TN,-2,1.8,1.2,1],[TN+.28,5.6,.2,2.6,0],[TN+.5,1,1.9,1.3,1]];
const FX=TA-.05;
function local(t){if(t>=LM&&t<L2)return null;
 const hk=t<LM,war=t>=N2-.1&&t<ND-.1,now=t>=ND-.1;let r=0;if(war)r=sm((t-N2)/.7);sm_.begin();fi.begin();
 // state of the island
 const mor=hk?sm((t-PG-.05)/.95):0,flat=hk?mor:t<HG+.7?sm((t-PI-.1)/(TU+.1-PI)):1,rise=hk?back((t-GN-.15)/.75):t<FX?0:sm((t-BI+.05)/(MH-BI)),k=cl(rise,0,1.12);
 rk.visible=flat<.99||k<.05;rk.scale.set(1+.08*flat,lerp(1,.045,flat),1+.08*flat);
 FT.visible=k>.01;hull.scale.y=Math.max(.01,k);hull.position.y=-.12;
 const tk=hk?back((t-BK+.12)/.5):t<MH?0:t<AP-.2?0:1;top.visible=(hk?t>BK-.12:t>ME-.4);top.position.y=0;top.scale.y=hk?Math.max(.01,tk):Math.max(.01,back((t-ME+.4)/.45));
 [T1,T2].forEach((q,i)=>{const a=hk?1:back((t-AP-.02-i*.42)/.38),y0=i?2.35:1.75;q.o.position.y=y0+(hk?0:(1-cl(a))*7);q.o.visible=hk||t>AP-.02-i*-.42;q.o.scale.setScalar(1);q.r.rotation.y=now?(i?.5:-.28):hk?-.1:(t>B2?.35*Math.sin(t*.9+i):0)+(war?.55-.25*i:0);q.gs.forEach((c,j)=>{let rc=0,f=0;for(const[g0,n]of GU)if(n==i&&t>=g0+j*.07){const a=t-g0-j*.07;rc=Math.max(rc,Math.exp(-a*5)*cl(a*30));f=a}c.position.x=.9-.5*rc;c.rotation.z=now?(i?-.06:.0):.16})});
 cm.map=now?rst:con;stl.color.set(now?0x8a5030:0x7e8a92);stl.emissive.set(now?0x5a2c14:0x7e8a92);stl2.color.set(now?0x6e3c22:0x5f6a72);stl2.emissive.set(now?0x401c0c:0x5f6a72);mast.visible=flg.visible=!now;flg.visible=!now&&!hk?t>ME:!now;door.visible=now;{const p=flg.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.09*Math.sin(p.getX(i)*6-t*8)*(p.getX(i)+.55));p.needsUpdate=true}
 foam.visible=true;foam.scale.setScalar(1.06+.02*Math.sin(t*2.4));foam.material.opacity=k>.1?.35:.12;
 if(hk&&t>PG){const a=t-PG-.05;for(let i=0;i<26;i++){const an=i/26*6.28,q=cl(a/1.4),e=eo(q);sm_.add(Math.cos(an)*(4.4+2*e),.5+1.6*e*(.5+.5*Math.sin(i*5)),Math.sin(an)*(2.2+2*e),1.6+2.2*e,(1-q)*.85,0xd8cdb8)}}
 // 1909: crew, blasting, flattening
 const job=!hk&&t<MH-.1;mn.forEach((m,i)=>{const x=[-2.6,-.7,1.2,2.9][i],top_=lerp([2.5,3.3,3.0,1.9][i],.12,flat);const sh=t>=FX;m.set(t,sh?[-6.6,-5.9,6.5,7.0][i]*0+x:x,sh?.12+1.32*k:top_,sh?1.2:lerp(.7,1.0,flat),.72,t<PI-.1?(i%2?'point':'stand'):t<TU?['up','shock','up','shock'][i]:t<BI?'stand':(i%2?'point':'think'),t<PI?'happy':t<TU?'wide':'happy',job&&t<ME-.5?1:0,0,t>PI-.1&&t<TU?Math.abs(Math.sin(t*9+i))*.25:0)});
 if(!hk&&t<TA)for(let i=0;i<5;i++)boom(sm_,fi,PI+i*.42,t,[-2.4,1.8,-.4,3.0,-1.6][i],lerp(2.6,.4,i/4),[.9,1,.6,.8,1.1][i],1.5,i+1);
 forms.visible=job&&t>FX;forms.scale.y=Math.max(.01,back((t-FX)/.4));mix.visible=forms.visible;mix.position.set(-3.6,4.4+.08*Math.sin(t*9),1.2);mix.rotation.x=t*3;pour.visible=mix.visible&&t>BI-.1&&t<MH-.15;if(pour.visible){const y1=3.9,y0=k*1.4;pour.position.set(-2.75,(y1+y0)/2,1.2);pour.scale.set(1+.12*Math.sin(t*20),y1-y0,1+.12*Math.cos(t*23));for(let i=0;i<5;i++)sm_.add(-2.75+Math.sin(t*9+i*2)*.7,y0+.15,1.2+Math.cos(t*8+i)*.6,.8,.5,0xc9c7bd)}
 // 1942
 pls.forEach((o,i)=>{o.visible=war&&t<P2+.2;const u=(t-N2-.1-i*.18)/3.4;o.position.set(lerp(-26,24,u),6.4+.7*(i%2)+i*.35,-7+i*2.6);o.rotation.set(.12*Math.sin(t+i),-.15,0)});
 if(war){for(const[i,q]of HT.entries())q[4]?boom(sm_,fi,q[0],t,q[1],q[2],q[3],1.25,i+2):splash(sm_,q[0],t,q[1],q[3],1.7,i+2);for(let i=0;i<14;i++){const u=((t*.35+i/14)%1);sm_.add(-3.4+u*-2.6+.5*Math.sin(i*3),2+u*5.5,-.6+.5*Math.cos(i*4),1.1+3*u,(1-u)*.6*r*cl((t-HA)/.6),i%3?0x3b3436:0x5b4a44)}
  for(const[g0,n]of GU){const a=t-g0;if(a<0||a>1.5)continue;const q=n?T2:T1;for(const z of[-.28,.28]){const v=V3(3.35,.95,z).applyAxisAngle(V3(0,1,0),q.r.rotation.y).add(q.o.position);fi.add(v.x,v.y,v.z,3.8*(1+a*2),1-a*5,0xffc060);fi.add(v.x,v.y,v.z,1.9,1-a*4,0xffffff);const d=V3(1,.16,0).applyAxisAngle(V3(0,1,0),q.r.rotation.y);for(let i=0;i<8;i++){const e=eo(a*1.2)*(.4+i*.32);sm_.add(v.x+d.x*e,v.y+.3*a+d.y*e,v.z+d.z*e,.9+1.6*eo(a)+.1*i,(1-a/1.5)*.8,a<.12?0xffb050:0xb9b0a8)}}}}
 if(now)for(let i=0;i<0;i++);
 sm_.end();fi.end();
 // camera
 let c;if(hk)c=[lerp(.4,.2,t/4.5),1.2,0,lerp(23,25,sm((t-PG)/1.5)),lerp(34,48,sm(t/4.5)),lerp(13,15,t/4.5)];
 else if(t<FX)c=[0,1.4,0,lerp(23.5,21.5,(t-L2)/(FX-L2)),lerp(20,34,(t-L2)/(FX-L2)),lerp(12,17,sm((t-PI)/2))];
 else if(t<MH-.1)c=[-.4,1.5,0,lerp(22,23,(t-FX)/2),lerp(34,28,(t-FX)/2),16];
 else if(t<AP-.25)c=[0,1.1,0,lerp(29.5,30.5,(t-MH)/2),lerp(4,-2,(t-MH)/2),13];
 else if(t<N2-.1){const u=sm((t-AP+.25)/.7),v=(t-B2)/(N2-B2);c=[lerp(0,1.0,u),1.6,0,lerp(25,t<B2?20.5:lerp(23,25,cl(v)),u),lerp(0,t<B2?42:lerp(38,54,cl(v)),u),14]}
 else if(war){const v=(t-N2)/(ND-N2),u=sm((t-P2)/.8);c=[lerp(0,1.2,u),lerp(2.2,2.0,u),0,lerp(28,21.5,u),lerp(30,56,sm(v)),lerp(10,8,u)]}
 else{const u=sm((t-IK+.15)/.9);c=[lerp(0,1.0,u),lerp(1.2,1.0,u),lerp(0,1.8,u),lerp(24,12.5,u),lerp(-32+(t-ND)*4,2,u),lerp(13,7,u)]}
 camJ(...c,t,shake(t,[BK-.05,...HT.filter(q=>q[4]).map(q=>q[0]),...GU.map(q=>q[0])],7)*(war?.65:1.1));WD.mood(t,0,r);return J}
// ================= the map
const EF=[14.3047,120.6294],CO=[14.385,120.573],MN=[14.585,120.97],b1=mk(0xffe23c);
const {at}=X,Q=(t,x,y,p,f,b,k=.075)=>[t,at(x,y,6),0,p,f,0,b,,,k];
const K=[Q(0,150,1390,'point','happy'),Q(PG,150,1390,'shock','shock'),Q(BK,150,1390,'cheer','happy'),[LM,Pa(14.215,120.47),0,'point','happy',0],[BU,Pa(14.215,120.47),0,'think','eyes',0],[L2,at(905,1390,6),0,'think','eyes',0,,,,.075],Q(PI,905,1390,'shock','shock'),Q(FX,905,1400,'point','happy'),Q(MH-.1,150,1400,'think','eyes'),Q(AP-.25,150,1400,'cheer','happy'),Q(B2,150,1400,'cheer','happy'),Q(HI,150,1400,'shrug','shock','Ayaw umandar!'),Q(N2-.1,905,1400,'shock','shock'),Q(P2,150,1400,'shock','shock'),Q(BB,150,1400,'cheer','happy'),Q(ND-.1,150,1400,'point','eyes'),Q(KK,150,1400,'sad','sad'),Q(IK-.15,170,1390,'think','eyes',undefined,.085),Q(PP,170,1390,'shrug','shock',undefined,.085),Q(LO+.2,170,1390,'think','eyes',undefined,.085)];
const C=[[-1,.1,14.45,120.62,420,20,0,0],[LM-.02,.01,14.42,120.72,520,14,0,0],[LM,1.9,14.315,120.60,112,34,-8,3]];
return{K,C,local,SH:[],clouds:.12,
pre(t){const d=st.d;b1.set(EF,win(t,FR-.3,L2,.3),d*.10,t)},
post(t){const m=t>=LM&&t<L2;
 hook('THIS PHILIPPINE ISLAND','BECAME A BATTLESHIP?!',t,LM-.05,{s1:118,s2:128});
 if(m){label('El Fraile',EF,win(t,FR-.25,L2,.3),'ph',190,40);label('Corregidor',CO,win(t,LM+.5,L2,.3),0,-150,-90);label('Cavite',[14.27,120.72],win(t,LM+.7,L2,.3),0,60,-120);big('EL FRAILE',t,FR-.1,BU-.05,400,{sz:180});big('BUNGANGA NG MANILA BAY',t,BU-.02,L2-.02,400,{sz:104,...BL})}
 big('1909',t,Y9-.02,PI-.08,400,{sz:240});big('PINATAG ANG ISLA!',t,PI-.02,TA-.05,400,{sz:138,...RD});big('BINUHUSAN NG SEMENTO',t,BI-.02,MH-.05,400,{sz:112,...WT});
 {const a=win(t,MH,AP-.25,.25);if(a>.02&&!m){const[x0,y0]=pr(V3(-5.35,.0,2.6)),[x1,y1]=pr(V3(5.4,.0,2.6));arrow(x0,y0+70,x1,y1+70,eo((t-MH)/.5),'#ffd21f',13,1);big('100+ METRO ANG HABA!',t,MH+.05,AP-.27,400,{sz:118})}}
 big('4 NA HIGANTENG KANYON!',t,AP-.05,B2-.35,400,{sz:108,...GR});big('BARKONG DI LULUBOG...',t,B2-.02,HI-.12,400,{sz:114,...BL});big('AT DI RIN AANDAR!',t,HI-.05,N2-.15,400,{sz:140,...RD});
 chip('Fort Drum',W/2,570,win(t,B2,HI-.1,.25),52);{const a=win(t,HI,N2-.15,.25);if(a>.02)chip('Bilis: 0 km/h',W/2,570,a,52)}
 big('1942',t,Y4-.02,HA-.12,400,{sz:240,...RD});{const a=win(t,HA-.08,P2-.05,.2);if(a>.02){const n=Math.round(593*eo((t-HA)/(TN+.45-HA)));txt(n>585?'≈600':String(n),W/2,390,210,{f:'Anton',wt:400,al:cl(a),fill:['#fff','#ffd6da'],st:'#d3122a',lw:.12,ex:14,exc:'#7c0717'});txt('BESES TINAMAAN!',W/2,535,92,{f:'Anton',wt:400,al:cl(a),lw:.14})}}
 big('HANGGANG HULING MINUTO',t,P2-.02,BB-.08,400,{sz:106});big('BUMABARIL PA RIN!',t,BB-.05,ND-.12,400,{sz:140,...RD});
 big('NANDOON PA SIYA!',t,ND-.03,KK-.08,400,{sz:140,...GR});big('KINAKALAWANG NA...',t,KK-.05,IK-.15,400,{sz:130,fill:['#ffe0c0','#e08a4a','#a34a1c'],exc:'#3c1606'});
 big('IKAW, PAPASOK KA BA',t,IK-.05,99,350,{sz:118,rot:-.03});big('SA LOOB?',t,LO-.12,99,500,{sz:170,...GR,rot:-.03});
 if(t>=IK){const[x,y]=pr(V3(1.0,.72,2.3));txt('?',x,y+4,120*(1+.06*Math.sin(t*6)),{f:'Anton',wt:400,al:cl((t-IK-.3)/.3),fill:['#fff6b0','#ffd21f','#ff9d00'],st:'#17120a',lw:.1})}
 for(const q of[LM,L2,N2-.1,ND-.1])flash(t,q,.6)}}}
