import{lomi,batchoy,kinalas,chich}from'./food.js';
// Which food owns your province: map scenes. Dishes and people are in film.html.
export const cfg={flags:['ph'],lifts:[],nest:{B:['C'],C:['L']}};
export default async A=>{const{T,S,P,R,W,H,cl,lerp,sm,eo,back,win,w,g,rr,txt,big,pr,ground,img,st}=A,{pts:D,poly:PL}=await(await fetch('data/pts.json')).json();
const pic=(b)=>img('data:image/svg+xml;charset=utf8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="460" viewBox="-320 -210 640 460">${b}</svg>`));
const IM=[await pic(lomi()),await pic(batchoy()),await pic(kinalas()),await pic(chich())];
const RDT={fill:['#fff','#ffe9e9'],st:'#d3122a',exc:'#7c0717'},WT={fill:['#fff','#e8eefc'],st:'#17120a',exc:'#3a2a10'};
const NS=w('nasa')-.08,IS=w('ISANG'),TG=w('Tingnan'),BT=w('BATANGAS!'),HA=w('Halos',1),AP=w('apat'),IL=w('Iloilo')-.1,PE=w('Pero'),CB=w('CEBU!'),K2=w('Halos',2)-.08,BI=w('BICOL!'),BU=w('BULACAN')-.1,PM=w('pinakamarami!');
const dm=new T.Mesh(new T.SphereGeometry(R+38,200,140),new T.MeshBasicMaterial({color:0x0a0f2c,transparent:true,opacity:.42,depthWrite:false,depthTest:false}));dm.renderOrder=20;S.add(dm);
// glowing points; q = [order, kind]; hi = which kind is lit
const cloud=(L,base,c1,c2,ord)=>{const N=L.length,pos=new Float32Array(N*3),q=new Float32Array(N*2),o=L.map((p,i)=>[ord(p),i]).sort((a,b)=>a[0]-b[0]);o.forEach(([,i],k)=>q[i*2]=k/N);L.forEach(([a,b,z],i)=>{const p=P(a,b,ground(a,b)+3);pos.set([p.x,p.y,p.z],i*3);q[i*2+1]=z});const G=new T.BufferGeometry;G.setAttribute('position',new T.BufferAttribute(pos,3));G.setAttribute('q',new T.BufferAttribute(q,2));
 const U={u:{value:0},h1:{value:0},h2:{value:0},s:{value:1},t:{value:0},o:{value:0},c1:{value:new T.Color(c1)},c2:{value:new T.Color(c2)}},ms=[1,0].map(halo=>{const m=new T.Points(G,new T.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,blending:halo?T.AdditiveBlending:T.NormalBlending,uniforms:U,vertexShader:`attribute vec2 q;uniform float u,h1,h2,s,t;varying float k,z,h;void main(){float a=clamp((u-q.x)/.05,0.,1.);k=a;z=q.y;h=z>1.5?h2:z>.5?h1:0.;float an=max(h1,h2);float b=1.+1.4*(1.-smoothstep(0.,.09,abs(u-q.x-.06)));float tw=1.+.14*sin(t*7.+q.x*400.);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=a*b*tw*s*${halo?(base*2.9).toFixed(1):base.toFixed(1)}*mix(1.,mix(.7,1.45,h),an);}`,fragmentShader:`uniform float o,h1,h2;uniform vec3 c1,c2;varying float k,z,h;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;float an=max(h1,h2);vec3 d=mix(vec3(1.,.70,.2),vec3(.6,.66,.88),an);vec3 c=mix(d,z>1.5?c2:c1,h);${halo?'gl_FragColor=vec4(c*pow(1.-r,2.2)*.55*o*mix(1.,mix(.25,1.,h),an),1.);':'gl_FragColor=vec4(mix(vec3(1.,.98,.86),c,smoothstep(.2,.8,r)),k*o*(1.-smoothstep(.75,1.,r))*mix(1.,mix(.55,1.,h),an));'}}`}));m.renderOrder=halo?31:32;m.frustumCulled=false;S.add(m);return m});return{U,ms}};
const Q=[cloud(D.lomi,10,0xffc81f,0xffc81f,p=>-p[0]),cloud(D.batchoy,14,0x4ad0ff,0xff5a9a,p=>-p[0]),cloud(D.kinalas,20,0xff7a3a,0xff7a3a,p=>-p[0]),cloud(D.chicharon,20,0x5ae08a,0x5ae08a,p=>-p[0])];
const C=[[-1,.05,12.6,122.4,3300,6,0,0],[NS,1.7,12.5,122.3,2950,8,0,1],[TG,1.2,13.6,121.4,1500,14,-2,1],[BT-.22,1.0,13.86,121.04,265,34,5,3],
 [IL-.06,.03,11.6,122.6,900,14,0,0],[IL,1.0,10.95,122.62,420,26,-4,2],[PE,1.0,10.7,123.2,560,24,2,2],[CB-.35,.75,10.45,123.85,520,26,6,2],
 [K2-.06,.03,13.2,122.6,1300,12,0,0],[K2+.02,1.4,13.35,123.55,520,28,5,2],
 [BU-.06,.03,14.4,121.2,700,14,0,0],[BU+.02,1.1,14.98,121.02,230,32,-5,3]];
const area=(n,c,k)=>{if(k<.02)return;for(const L of PL[n]){g.beginPath();let on=0;L.forEach(([a,b])=>{const[x,y,v]=pr(P(a,b,ground(a,b)+1));if(!v)return;on++?g.lineTo(x,y):g.moveTo(x,y)});if(on<4)continue;g.closePath();g.globalAlpha=.30*k;g.fillStyle=c;g.fill();g.globalAlpha=k;g.lineJoin='round';g.lineWidth=13;g.strokeStyle='rgba(10,12,28,.75)';g.stroke();g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.lineWidth=3;g.strokeStyle=c;g.stroke();g.globalAlpha=1}};
const note=(s,k,y)=>{if(k<.02)return;g.save();g.globalAlpha=cl(k);g.font='700 31px Mont';const m=g.measureText(s).width;g.fillStyle='rgba(11,13,28,.82)';rr(W/2-m/2-28,y-30,m+56,60,30);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(s,W/2,y+1);g.restore()};
const tag=(s,n,ll,k,c,dx,dy)=>{if(k<.02)return;const[x,y]=pr(P(...ll,ground(...ll)+1)),X=x+dx,Y=y+dy;g.save();g.globalAlpha=cl(k*2);g.strokeStyle='#fff';g.lineWidth=6;g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);g.stroke();g.beginPath();g.arc(x,y,12,0,7);g.fillStyle='#fff';g.fill();g.translate(X,Y);g.scale(k,k);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=20;g.fillStyle=c;rr(-165,-92,330,184,34);g.fill();g.shadowColor='transparent';g.lineWidth=8;g.strokeStyle='#fff';g.stroke();g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='400 56px Anton';g.fillText(s,0,-46);g.font='400 104px Anton';g.fillText(n,0,36);g.restore()};
const dish=(i,k,x=880,y=720,s=.5)=>{if(k<.02)return;g.save();g.translate(x,y+7*Math.sin(st.t*4));g.scale(k*s,k*s);g.fillStyle='rgba(255,200,58,.95)';g.strokeStyle='#fff';g.lineWidth=16;g.beginPath();g.arc(0,20,330,0,7);g.fill();g.stroke();g.scale(.92,.92);g.drawImage(IM[i],-320,-210);g.restore()};
const cnt=(n,t,a,d)=>Math.round(n*eo((t-a)/d));
return{K:[[0,14.6,120.97,null]],C,SH:[BT],clouds:.1,
pre(t){st.t=t;const s=t<IL-.3?0:t<K2-.3?1:t<BU-.3?2:3;Q.forEach((q,i)=>{q.ms.forEach(m=>m.visible=i==s);q.U.o.value=1;q.U.t.value=t});
 Q[0].U.u.value=1.08*sm((t-NS+.1)/1.3);Q[0].U.h1.value=sm((t-BT+.1)/.3);Q[0].U.s.value=t>BT-.2?1+.9*sm((t-BT+.2)/.8):1;
 Q[1].U.u.value=1.08*sm((t-IL+.3)/.6);Q[1].U.h1.value=sm((t-IL-.1)/.25);Q[1].U.h2.value=sm((t-CB+.1)/.25);
 Q[2].U.u.value=1.08*sm((t-K2+.2)/.9);Q[2].U.h1.value=sm((t-BI+.1)/.25);Q[3].U.u.value=1.08*sm((t-BU+.3)/.6);Q[3].U.h1.value=sm((t-BU-.05)/.25)},
post(t){
 if(t<IL-.3){area('Batangas','#ffc81f',sm((t-BT+.08)/.25));
  big(`${cnt(798,t,NS,1.15)} LOMIHAN`,t,NS+.05,IS+.55,350,{sz:200});note('798 sa buong Pilipinas, bilang sa Overture Maps',win(t,NS+.5,IS+.55,.2,.12),495);
  big('1 PROBINSYA LANG?!',t,IS+.6,TG-.03,350,{sz:148,...RDT});big('TINGNAN MO…',t,TG,BT-.1,350,{sz:170,...WT});
  if(t<BT-.1)dish(0,back((t-NS-.1)/.3)*(1-sm((t-BT+.35)/.2)),850,1235,.36);
  big('BATANGAS!',t,BT-.03,99,350,{sz:240});if(t>HA-.1)big(`${cnt(393,t,HA-.05,.9)} SA 798`,t,HA-.1,99,565,{sz:170,...RDT});note('halos kalahati, 49%',win(t,w('lomihan!')-.1,99,.2),700);return}
 if(t<K2-.3){const a=sm((t-IL-.08)/.25),b=sm((t-CB+.1)/.25);area('Iloilo','#4ad0ff',a);area('Cebu','#ff5a9a',b);dish(1,back((t-IL)/.3),900,640,.36);
  tag('ILOILO',cnt(88,t,IL+.05,.5),[10.98,122.62],back((t-IL-.1)/.28)*(1-sm((t-CB+.35)/.2)),'#1f7ab8',-20,t>PE?-230:-250);tag('CEBU',cnt(52,t,CB-.02,.35),[10.35,123.9],back((t-CB+.08)/.26),'#d8306a',30,-260);
  big('#1 ILOILO!',t,IL+.05,PE-.03,340,{sz:215});big('ANG PANGALAWA…',t,PE,CB-.08,340,{sz:152,...WT});big('#2 CEBU!',t,CB-.04,99,340,{sz:230,...RDT});note('bilang ng lugar na may “batchoy” sa pangalan',win(t,IL+.4,99,.2),1395);return}
 if(t<BU-.3){const a=sm((t-BI+.1)/.25);for(const n of['Camarines Sur','Albay','Sorsogon','Camarines Norte','Masbate','Catanduanes'])area(n,'#ff7a3a',a);dish(2,back((t-K2)/.3),190,660,.36);
  big('HALOS LAHAT…',t,K2+.05,BI-.08,340,{sz:180,...WT});big('NASA BICOL!',t,BI-.04,99,340,{sz:200});if(t>BI+.05)big('42 SA 46',t,BI+.08,99,520,{sz:140,...RDT});note('bilang ng lugar na may “kinalas” sa pangalan',win(t,K2+.3,99,.2),1395);return}
 area('Bulacan','#5ae08a',sm((t-BU-.02)/.25));dish(3,back((t-BU)/.3),190,700,.36);tag('BULACAN',`${cnt(23,t,PM-.05,.5)} / 60`,[14.99,121.05],back((t-PM+.1)/.28),'#12924a',150,-250);
 big('BULACAN!',t,BU+.04,99,345,{sz:240,...RDT});big('PINAKAMARAMI!',t,PM-.06,99,540,{sz:145});note('bilang ng lugar na may “chicharon” sa pangalan',win(t,BU+.4,99,.2),1395)}}}
