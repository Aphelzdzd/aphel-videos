import kit from './kit.js';import CT from './city.js';import PR from './cityprops.js';
// Study cafe: map scenes (213 cafes around UST, then the pin of Coffeepages). The people scenes are in film.html.
export const cfg={flags:['ph'],lifts:[],nest:{B:['M'],M:['L'],L:['N']}};
export default async A=>{const X=kit(A),Y=await CT(A),Z=PR(A,X,Y),{T,W,H,cl,lerp,sm,eo,back,win,w,g,rr,txt,big,pr,RAD,st}=A,{chip,GR,BL,WT,RD}=X,{U,wp,G}=Y,geo=await(await fetch('data/geo.json')).json(),CF=await(await fetch('data/cafes.json')).json();
const UST=[14.6097,120.9894],CP=[14.60884,120.98724],ui=geo.campus.findIndex(c=>c.s=='UST'),MH=w('Mahigit'),US=w('UST!'),IT=w('Ito'),PT=w('patok'),CO=w('COLLEGE!'),ND=w('Nandito'),CG=w('Coffeepages,'),SM=w('Sampaloc!');
const P5=[['Yeoubi Cafe',14.61142,120.98785,-215,-30],['Coffeepages',14.60884,120.98724,-225,-25],['Midnight Coffee',14.60779,120.9873,-235,30],['Springboard Cafe',14.60608,120.98869,-250,5],['Coffee Project España',14.60614,120.98909,225,-95]];
const D=CF.map(c=>Math.hypot((c[0]-UST[0])*110.6,(c[1]-UST[1])*107.7)),od=D.map((d,i)=>[d,i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
const T0=MH+.05,T1=w('ang')+.35;
const cupi=(x,y,s,a=1)=>{g.save();g.globalAlpha=cl(a);g.translate(x,y);g.scale(s,s);g.fillStyle='#5a2e16';g.strokeStyle='#ffd21f';g.lineWidth=5;g.beginPath();g.arc(0,0,19,0,7);g.fill();g.stroke();g.fillStyle='#fff';g.beginPath();g.moveTo(-9,-6);g.lineTo(7,-6);g.lineTo(5,8);g.lineTo(-7,8);g.fill();g.strokeStyle='#fff';g.lineWidth=2.5;g.beginPath();g.arc(8,0,4,0,7);g.stroke();g.restore()};
const pin=(x,y,k,c)=>{if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(0,0,30,11,0,0,7);g.fill();g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=9;g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-34,-52,-66,-78,-66,-122);g.arc(0,-122,66,Math.PI,0);g.bezierCurveTo(66,-78,34,-52,0,0);g.fill();g.stroke();cupi(0,-122,1.75);g.restore()};
const note=(s,a,y)=>{if(a<.02)return;g.save();g.globalAlpha=cl(a);g.font='700 31px Mont';const q=g.measureText(s).width+56;g.fillStyle='rgba(11,13,28,.82)';rr(W/2-q/2,y-30,q,60,30);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(s,W/2,y+2);g.restore()};
const C=[[-1,.1,14.6094,120.9885,3.4,30,0,0],[MH-.1,1.9,14.6096,120.9886,2.75,34,-4,2],[IT-.15,1.1,14.6084,120.9879,1.62,36,2,2],[CO-.05,.9,14.6084,120.9879,1.66,38,4,3],[ND-.1,.05,14.6086,120.9886,1.75,36,-10,0],[ND,1.35,14.60905,120.9873,.46,54,12,5]];
return{K:[[0,14.6,120.97,null]],C,SH:[US+.02,CG],clouds:.2,
pre(t){st.t=t;Y.show(t,1);Z.night(0);U.gr.value=1;U.hc.value.forEach(v=>v.w=0);const k=t>12?.95*sm((t-ND)/.3):.95*back((t-US+.12)/.3);U.hc.value[ui+1].set(1,.78,.16,cl(k));const c=Y.lc(...CP);U.cx.value.set(c.x,c.z,.012,0);U.cy.value.set(c.x,c.z,.02,0)},
post(t){
 if(t<12){const n=Math.round(213*eo((t-T0)/(T1-T0))),dim=t>IT+.1?1-sm((t-IT-.1)/.4)*.62:1;let last=null;od.forEach((i,j)=>{if(j>=n)return;const[x,y,v]=pr(wp(...CF[i],.03));if(!v||x<-30||x>W+30||y<480||y>1440)return;const a=t-(T0+(T1-T0)*(1-Math.pow(1-j/213,1/3)));cupi(x,y,(t>IT?.8:1)*(1+.8*Math.exp(-a*7)),dim)});
  big(`${n} KAPEHAN`,t,T0-.05,IT-.05,355,{sz:t>US-.05?150:205});big('SA PALIGID NG UST!',t,US-.06,IT-.05,520,{sz:150,...RD});
  const[ux,uy]=pr(wp(...UST,.09));chip('UST',ux,uy,win(t,US-.1,CO+2,.25,.15),62,'#c98a00');
  note('213 sa loob ng 1 km, bilang sa Overture Maps',win(t,T1,IT-.05,.2,.15),t>US-.05?655:480);
  const cc=['#e8202c','#ff7a1a','#8a3fd0','#12924a','#2f6ad0'];P5.map((p,i)=>[p,i,PT-.75+i*.17]).forEach(([p,i,a])=>{const[x,y]=pr(wp(p[1],p[2],.012));pin(x,y,.78*back((t-a)/.26),cc[i]);const k=back((t-a-.05)/.24);if(k>.02){const lx=x+p[3],ly=y-60+p[4];g.strokeStyle='#fff';g.lineWidth=5;g.globalAlpha=cl(k);g.beginPath();g.moveTo(x,y-60);g.lineTo(cl(lx,190,W-230),ly);g.stroke();g.globalAlpha=1;chip(p[0],lx,ly,k,36,cc[i],'#fff')}});
  big('ILAN SA MGA',t,IT-.03,CO-.06,345,{sz:150,...WT});big('PATOK SA COLLEGE!',t,CO-.06,99,355,{sz:160});note('hindi ito opisyal na ranking',win(t,PT-.2,99,.2),1412)}
 else{const[x,y]=pr(wp(...CP,.012)),k=back((t-ND-.25)/.3);const[ux,uy]=pr(wp(...UST,.09));if(uy>420)chip('UST',ux,uy,win(t,ND,99,.25),56,'#c98a00');
  g.save();g.globalAlpha=1-(t*1.3%1);g.strokeStyle='#ffd21f';g.lineWidth=9;g.beginPath();g.ellipse(x,y,30+110*(t*1.3%1),18+66*(t*1.3%1),0,0,7);g.stroke();g.restore();pin(x,y,1.35*k,'#e8202c');
  const q=back((t-CG+.05)/.25);if(q>.02){g.save();g.translate(x,y+95);g.scale(q,q);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=24;g.fillStyle='#fff';g.strokeStyle='#e8202c';g.lineWidth=9;rr(-300,-60,600,124,26);g.fill();g.shadowColor='transparent';g.stroke();g.font='400 92px Anton';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#17120a';g.fillText('COFFEEPAGES',0,6);g.restore()}
  note('J. Barlin St., kanto ng P. Noval',win(t,CG+.25,99,.2),y+205);
  big('NANDITO SILA!',t,ND+.02,SM-.06,355,{sz:180});big('SA SAMPALOC!',t,SM-.05,99,355,{sz:190,...RD})}}}};
