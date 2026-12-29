import kit from './kit.js';import CT from './city.js';import PR from './cityprops.js';
// BGC: map scenes (hook + pin, old army camp, the 1995 price, the city that grew). The people and the two cutaways are in film.html.
export const cfg={flags:['ph'],lifts:[],nest:{B:['M'],M:['L'],L:['N']}};
export default async A=>{const X=kit(A),Y=await CT(A),Z=PR(A,X,Y),{T,W,H,cl,lerp,sm,eo,back,win,w,g,rr,big,pr,st}=A,{chip,WT,RD}=X,{U,wp,lc,G}=Y,FD=await(await fetch('data/food.json')).json();
const HS=[14.5507,121.0509],BG=w('BGC')-.12,TG=w('Taguig!'),IB=w("Iba't"),PE=w('Pero')-.1,KM=w('KAMPO'),SU=w('SUNDALO'),NO=w('Noong')-.08,Y5=w('1995')-.06,B30=w('₱30 BILYONG')-.05,LU=w('lungsod!'),KA=w('Kaya')-.06,OP=w('opisina')-.06,EM=w('embahada')-.06,K7=w('700+')-.1,KN=w('kainan!'),FU=w('Fun');
U.gc.value.set(lc(...HS).x,lc(...HS).z);U.gw.value=5;
// the camp: rows of barracks, rows of tents, one flag
const c0=lc(14.5497,121.0500),hp=[],tp=[];for(let r=0;r<4;r++)for(let i=0;i<7;i++)hp.push([c0.x-.36+i*.12,c0.z-.30+r*.11,.062,0]);for(let r=0;r<4;r++)for(let i=0;i<9;i++)tp.push([c0.x-.40+i*.10,c0.z+.24+r*.085]);
const hs=Z.houses(hp),tn=new T.InstancedMesh(new T.ConeGeometry(.036,.042,4,1).rotateY(Math.PI/4),new T.MeshLambertMaterial({color:0x7f8a4a,emissive:0x7f8a4a,emissiveIntensity:.18,flatShading:true}),tp.length);tn.frustumCulled=false;G.add(tn);
const pole=Z.grp(14.5486,121.0500,0,1);Z.cyl(pole,Z.L(0xf2f2f2,.4),2.2,120,0,60,0);const fT=new T.Texture(await A.img('data/flag_ph.png'));fT.needsUpdate=true;const fl=Z.add(pole,new T.PlaneGeometry(78,40,16,1),new T.MeshBasicMaterial({map:fT,side:T.DoubleSide}),40,98,0);const f0=fl.geometry.attributes.position.array.slice();
const men=Z.crowd(24,[0x5d6b34,0x6b7a3c]);const M=new T.Matrix4,Q=new T.Quaternion;
const C=[[-1,.05,14.558,121.035,26,8,0,0],[.35,2.0,14.5507,121.0509,3.1,30,4,2],[PE-.05,.03,14.5497,121.0500,2.6,42,-14,0],[PE+.02,1.5,14.5490,121.0500,1.12,56,-4,3],[NO,1.2,14.5500,121.0500,2.9,34,4,2],[KA-.05,1.6,14.5500,121.0502,2.15,52,16,5],[K7-.25,.9,14.5497,121.0505,2.35,38,22,3]];
const pin=(x,y,k,c,s='')=>{if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(0,0,30,11,0,0,7);g.fill();g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=9;g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-34,-52,-66,-78,-66,-122);g.arc(0,-122,66,Math.PI,0);g.bezierCurveTo(66,-78,34,-52,0,0);g.fill();g.stroke();g.fillStyle='#fff';if(s){g.font='400 58px Anton';g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,-118)}else{g.beginPath();g.arc(0,-122,27,0,7);g.fill()}g.restore()};
const note=(s,a,y)=>{if(a<.02)return;g.save();g.globalAlpha=cl(a);g.font='700 31px Mont';const q=g.measureText(s).width+56;g.fillStyle='rgba(11,13,28,.82)';rr(W/2-q/2,y-30,q,60,30);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(s,W/2,y+2);g.restore()};
const EB=[['MOROCCO',14.54948,121.04575,-120,-110],['SINGAPORE',14.54642,121.04676,-190,-70],['PANAMA',14.55577,121.0500,-190,-60],['OMAN',14.55314,121.05159,190,120],['ISRAEL',14.55835,121.05727,60,-120],['KUWAIT',14.56056,121.05618,-60,-150]];
const od=FD.map((f,i)=>[Math.hypot((f[0]-HS[0])*110.6,(f[1]-HS[1])*107.7),i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
return{K:[[0,14.55,121.05,null]],C,SH:[BG+.3,LU],clouds:.25,
pre(t){st.t=t;Y.show(t,1);Z.night(0);const camp=t>PE-.2&&t<OP,k=camp?sm((t-PE-.05)/.5)*(1-sm((t-LU+.25)/.5)):0;
 U.old.value=t>PE-.2?1-sm((t-LU+.30)/.7):0;U.gr.value=t<PE-.2?1:1.0*eo((t-KA)/(EM-KA));
 hs.set(i=>camp?k*back((t-PE-.15-i*.012)/.3):0);tp.forEach(([x,z],i)=>{const s=camp?Math.max(.0001,k*back((t-KM+.25-i*.012)/.3)):.0001;M.compose(X.V3(x,.002+.021*s,z),Q,X.V3(s,s,s));tn.setMatrixAt(i,M)});tn.visible=camp;tn.instanceMatrix.needsUpdate=true;
 pole.grow(camp?k*back((t-KM)/.3):0);const p=fl.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,3.5*Math.sin(f0[i*3]*.12-t*8)*((f0[i*3]+39)/78));p.needsUpdate=true;
 men.set(i=>{const r=Math.floor(i/8),u=(t*.035)%.3;return[c0.x-.17+(i%8)*.034+u*.4-.06,c0.z+.07+r*.034,.011*k]},camp&&k>.02)},
post(t){
 if(t<IB-.05){big('LUGAR NG',t,-1,99,345,{sz:178,...RD});big('MAYAYAMAN',t,-1,99,555,{sz:205});
  const[x,y,v]=pr(wp(...HS,.012));if(v&&t>BG-.05){const q=(t-BG)/.3,k=back(q);const u=t*1.2%1;if(t>BG+.25){g.save();g.globalAlpha=1-u;g.strokeStyle='#ffd21f';g.lineWidth=10;g.beginPath();g.ellipse(x,y,40+180*u,24+100*u,0,0,7);g.stroke();g.restore()}pin(x,y-620*(1-eo(q)),1.5,'#e8202c');
   if(t>BG+.2){const z=back((t-BG-.2)/.25);g.save();g.translate(x,y+110);g.scale(z,z);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=24;g.fillStyle='#fff';g.strokeStyle='#e8202c';g.lineWidth=10;const L=t>TG-.05,wd=L?620:300;rr(-wd/2,-72,wd,144,30);g.fill();g.shadowColor='transparent';g.stroke();g.font='400 108px Anton';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#17120a';g.fillText(L?'BGC, TAGUIG':'BGC',0,6);g.restore()}}return}
 if(t<NO){big('PERO DATI…',t,PE+.05,KM-.05,345,{sz:205,...WT});big('KAMPO NG',t,KM-.04,99,345,{sz:175});big('SUNDALO!',t,SU-.05,99,555,{sz:215,...RD});note('Fort McKinley noon, naging Fort Bonifacio',win(t,SU+.1,99,.2),1392);return}
 if(t<KA){big('1995',t,NO+.05,99,325,{sz:200,...WT});const a=B30,v=30*eo((t-a)/1.0);if(t>a-.05){big(`₱${Math.round(v)} BILYON+`,t,a-.05,99,560,{sz:190})}
  big('NAGING LUNGSOD!',t,LU-.05,99,760,{sz:140,...RD});note('₱30.4 bilyon para sa 55% ng kompanyang magtatayo nito',win(t,a+.35,99,.2),1392);return}
 if(t<K7){big('DUMAMI ANG…',t,KA+.05,OP-.05,345,{sz:180,...WT});big('OPISINA!',t,OP,EM-.05,345,{sz:225});big('EMBAHADA!',t,EM,99,345,{sz:215});
  EB.forEach(([s,a,b,dx,dy],i)=>{const k=back((t-EM-.05-i*.07)/.24);if(k<.02)return;const[x,y,v]=pr(wp(a,b,.08));if(!v)return;const X=cl(x+dx,170,W-190),Yy=Math.max(560,y+dy);g.save();g.globalAlpha=cl(k);g.strokeStyle='#fff';g.lineWidth=5;g.beginPath();g.moveTo(x,y);g.lineTo(X,Yy);g.stroke();g.fillStyle='#e8202c';g.beginPath();g.arc(x,y,13,0,7);g.fill();g.stroke();g.restore();chip(s,X,Yy,k,38,'#1f4fb8','#fff')});return}
 const n=Math.round(FD.length*eo((t-K7+.05)/.75));od.forEach((i,j)=>{if(j>=n)return;const[x,y,v]=pr(wp(...FD[i],.05));if(!v||y<480||y>1440)return;g.beginPath();g.arc(x,y,12,0,7);g.fillStyle='#ff7a1a';g.fill();g.lineWidth=4;g.strokeStyle='#fff';g.stroke()});
 big(`${Math.min(n,700)}${n>=700?'+':''} KAINAN`,t,K7,99,345,{sz:215});note('sa loob ng 1 km, bilang sa Overture Maps',win(t,K7+.35,99,.2),1392)}}};
