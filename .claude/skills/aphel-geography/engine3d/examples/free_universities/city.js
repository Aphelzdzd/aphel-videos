// real 3D city on the satellite map, made by city_prep.py. Units are km. Everything hangs in C.G (x east, y up, z south).
export default async function(A){const{T,S,P,cl,lerp,sm,back,lam,cam,img,orientAt,pr}=A;
const M=await(await fetch('data/city.json')).json(),[la0,lo0]=M.c,G=new T.Group;S.add(G);orientAt(G,la0,lo0,.012);G.updateMatrixWorld();
const lc=(la,lo,h=0)=>new T.Vector3((lo-lo0)*M.kx,h,-(la-la0)*M.ky),wp=(la,lo,h=0)=>lc(la,lo,h).applyMatrix4(G.matrixWorld);
const tx=async(u,lin)=>{const t=new T.Texture(await img(u));t.anisotropy=8;t.needsUpdate=true;return t},gm=await tx('data/ct.jpg'),mk=await tx('data/cm.png');
const NI=26,U={t:{value:0},ni:{value:0},on:{value:1},old:{value:0},isl:{value:0},wg:{value:0},dim:{value:0},gr:{value:1},gc:{value:new T.Vector2(0,0)},gw:{value:9},hc:{value:Array.from({length:NI},()=>new T.Vector4(1,1,1,0))},cx:{value:new T.Vector4(0,0,0,0)},cy:{value:new T.Vector4(0,0,0,0)},road:{value:0},ex:{value:new T.Vector4(0,0,0,0)},ey:{value:new T.Vector4(0,0,0,0)}};
const NO=`float h1(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float v1(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}`;
// ground: streets, water that moves, lamps at night; old = land before the city; wg = glowing water; isl = glowing island
const gG=new T.PlaneGeometry(M.hx*2,M.hz*2,8,8);gG.rotateX(-Math.PI/2);
const ground=new T.Mesh(gG,new T.ShaderMaterial({transparent:true,depthWrite:true,uniforms:{m:{value:gm},k:{value:mk},...U},vertexShader:`varying vec2 u;varying vec2 q;varying float d;void main(){u=uv;q=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);d=length(p.xyz);gl_Position=projectionMatrix*p;}`,
 fragmentShader:`uniform sampler2D m,k;uniform float t,ni,on,old,isl,wg,dim,road;varying vec2 u,q;varying float d;${NO}
void main(){vec3 c=texture2D(m,u).rgb,s=texture2D(k,u).rgb;float w=smoothstep(mix(.62,.12,old),mix(.88,.38,old),s.r);
 vec3 fld=mix(vec3(.42,.58,.30),vec3(.58,.66,.36),v1(q*26.))*(.86+.2*v1(q*120.)+.1*v1(q*420.));fld=mix(fld,vec3(.26,.45,.22),smoothstep(.45,.95,v1(q*34.+9.))*.5);c=mix(c,fld,old);
 c=mix(c,vec3(dot(c,vec3(.33)))*.62,dim*.75);
 float n=v1(q*150.+t*vec2(1.6,.5)),n2=v1(q*420.-t*vec2(1.2,2.));vec3 wa=mix(vec3(.10,.42,.52),vec3(.22,.62,.70),n*.6+n2*.3);wa+=smoothstep(.72,.9,n2*.6+n*.5)*.22;
 wa=mix(wa,mix(vec3(.05,.45,1.),vec3(.45,.92,1.),n*.7+.3*sin(t*5.)*.5+.15),wg*.85);c=mix(c,wa,w);
 c=mix(c,mix(c,vec3(1.,.80,.22),.55)+vec3(.05,.04,0.),isl*s.b*(1.-w));
 float L=smoothstep(.02,.8,s.g)*(1.-old);vec3 nc=c*vec3(.15,.19,.36)+vec3(1.,.62,.24)*L*(.55+.35*v1(q*90.))*(1.-w*.6);nc=mix(nc,vec3(.03,.08,.18)+vec3(1.,.7,.35)*(smoothstep(.60,.95,n)*.10+smoothstep(.70,.95,v1(q*vec2(700.,1500.)+t*vec2(2.,3.)))*.30*smoothstep(1.6,.2,d)+smoothstep(.62,.95,n)*.22*smoothstep(.3,1.2,d))+vec3(.02,.05,.09)*n2+mix(vec3(0.),vec3(.0,.35,.8),wg),w);
 nc=mix(nc,mix(nc,vec3(1.,.72,.2),.35),isl*s.b*(1.-w));c=mix(c,nc,ni);
 vec2 e=smoothstep(vec2(0.),vec2(.09),u)*smoothstep(vec2(0.),vec2(.09),1.-u);gl_FragColor=vec4(c,on*e.x*e.y);}`}));ground.renderOrder=12;ground.frustumCulled=false;G.add(ground);
// buildings: every one grows from the ground; hc[id] = colour and strength for marked ones
const V=new Float32Array(await(await fetch('data/cv.bin')).arrayBuffer()),B=new T.BufferGeometry,I=new T.InterleavedBuffer(V,10),C8=new Uint8Array(await(await fetch('data/cc.bin')).arrayBuffer());
for(const[n,s,o]of[['position',3,0],['w',2,3],['nn',2,5],['id',1,7],['cc',2,8]])B.setAttribute(n,new T.InterleavedBufferAttribute(I,s,o));B.setAttribute('col',new T.BufferAttribute(C8,4,true));
const bm=new T.ShaderMaterial({side:T.DoubleSide,uniforms:U,vertexShader:`attribute vec2 w,nn,cc;attribute float id;attribute vec4 col;uniform float gr,gw,on;uniform vec2 gc;uniform vec4 hc[${NI}],cx,cy,ex,ey;varying vec2 vw;varying vec3 vc,vn;varying float vr,vg,vd,vH;varying vec4 vh;
void main(){vh=hc[int(id+.5)];float a=clamp((gr*(1.+gw)-length(cc-gc)*gw*.40-col.a*.25)*3.,0.,1.);a=a*a*(3.-2.*a);a=max(a,clamp(vh.a-1.,0.,1.));vh.a=min(vh.a,1.)*step(.001,vh.a);float up=vh.a*.0;vec3 p=position;vg=a;p.y*=a*on*(1.+vh.a*.5);
 if(cx.w>.0){vec2 sg=cy.xy-cx.xy;float sk=clamp(dot(cc-cx.xy,sg)/dot(sg,sg),0.,1.),sq=length(cc-cx.xy-sg*sk);if(sq<cx.z)p.y=-.02;else if(sq<cy.z)p.y=min(p.y,.011);}
 if(ex.w>.0){vec2 sg=ey.xy-ex.xy;float sk=clamp(dot(cc-ex.xy,sg)/dot(sg,sg),0.,1.),sq=length(cc-ex.xy-sg*sk);if(sq<ex.z)p.y=-.02;else if(sq<ey.z)p.y=min(p.y,.011);}
 vw=vec2(w.x,position.y*1000.);vH=w.y;vc=col.rgb;vr=col.a;vn=dot(nn,nn)<.1?vec3(0.,1.,0.):vec3(nn.x,0.,nn.y);vec4 q=modelViewMatrix*vec4(p,1.);vd=length(q.xyz);gl_Position=a*on<.004?vec4(2.,2.,2.,1.):projectionMatrix*q;}`,
fragmentShader:`uniform float ni,dim,t;varying vec2 vw;varying vec3 vc,vn;varying float vr,vg,vd,vH;varying vec4 vh;${NO}
void main(){vec3 L=normalize(vec3(-.45,.75,.52));float wall=1.-step(.5,vn.y),df=max(dot(vn,L),0.);vec3 c=vc;
 vec2 g=vec2(vw.x/3.2,vw.y/3.9),f=fract(g),i=floor(g);float far=smoothstep(2.6,.7,vd),wi=step(.24,f.x)*step(f.x,.78)*step(.30,f.y)*step(f.y,.78)*wall*step(1.,vw.y);
 float shop=wall*step(vw.y,3.2);c=mix(c,vec3(.20,.27,.36),wi*.72*far+wi*.0);c=mix(c,mix(vec3(.72,.25,.2),vec3(.2,.45,.6),step(.5,h1(vec2(i.x,vr*90.)))),shop*.35*far);
 c=mix(c,vec3(dot(c,vec3(.33)))*.78,dim*.8*(1.-vh.a));c=mix(c,vh.rgb*(wall>.5?mix(1.,.62,wi*far):1.08),vh.a*.86);
 vec3 d=c*(.50+.62*df)*mix(1.,.72+.28*smoothstep(0.,9.,vw.y),wall);
 float on=step(.44,h1(i+vr*77.));vec3 lit=mix(vec3(1.,.74,.36),vec3(1.,.9,.66),h1(i.yx+vr*13.));vec3 n=c*vec3(.13,.16,.30)*(.7+.6*df)+vh.rgb*vh.a*.35+lit*wi*on*.95+lit*shop*.40+wall*vec3(1.,.5,.18)*.20*smoothstep(9.,0.,vw.y);
 c=mix(d,n,ni);c=mix(c,mix(vec3(.72,.83,.93),vec3(.05,.07,.16),ni),smoothstep(1.8,6.5,vd)*.45);gl_FragColor=vec4(c,1.);}`});
const city=new T.Mesh(B,bm);city.frustumCulled=false;G.add(city);
// night also falls on the satellite map around the city
const n2=await tx('data/N2.jpg');
S.traverse(m=>{const q=m.material;if(q&&q.uniforms&&q.uniforms.f0&&q.uniforms.m&&!q.fragmentShader.includes('uni_ni')){q.uniforms.uni_ni=U.ni;q.uniforms.uni_old=U.old;q.uniforms.uni_m2={value:n2};q.uniforms.uni_k={value:q.uniforms.m.value.image.width==4268?1:0};q.uniforms.uni_gi={value:G.matrixWorld.clone().invert()};q.uniforms.uni_gs={value:new T.Vector2(M.hx*.905,M.hz*.905)};q.vertexShader='varying vec3 wq;'+q.vertexShader.replace('void main(){','void main(){wq=position;');q.fragmentShader='uniform float uni_ni,uni_old;uniform mat4 uni_gi;uniform sampler2D uni_m2;uniform float uni_k;uniform vec2 uni_gs;varying vec3 wq;'+q.fragmentShader.replace('gl_FragColor=vec4(c,al);','if(uni_k>.5)c=mix(c,texture2D(uni_m2,u).rgb,smoothstep(7.,19.,d));vec3 lq=(uni_gi*vec4(wq,1.)).xyz;if(lq.y>-3.&&abs(lq.x)<uni_gs.x&&abs(lq.z)<uni_gs.y)discard;c=mix(c,vec3(.50,.62,.34)*(.55+.5*dot(c,vec3(.33))),uni_old*.92*(1.-smoothstep(.0,.07,c.b-c.r)));c=mix(c,c*vec3(.16,.20,.38),uni_ni);gl_FragColor=vec4(c,al);')}});
// path helpers
const path=n=>(M.roads[n]||[]).map(l=>l.map(([x,z])=>new T.Vector3(x,0,z)));
const tubeOn=(pts,col,r=.004,h=.012,closed=false,N=500)=>{const c=new T.CatmullRomCurve3(pts.map(p=>{const q=p.clone();q.y=h;return q}),closed,'catmullrom',.02);const o={c,ms:[]};for(const[k,op,add]of[[1,1,0],[2.6,.40,1]]){const m=new T.Mesh(new T.TubeGeometry(c,N,r*k,6,closed),new T.MeshBasicMaterial({color:col,transparent:true,opacity:op,depthWrite:false,blending:add?T.AdditiveBlending:T.NormalBlending}));m.renderOrder=26;m.frustumCulled=false;G.add(m);o.ms.push([m,op])}o.set=(u,k)=>o.ms.forEach(([m,op])=>{m.visible=u>.004&&k>.01;m.geometry.setDrawRange(0,Math.floor(N*cl(u))*36);m.material.opacity=op*k});o.set(0,0);return o};
return{G,M,U,lc,wp,ground,city,path,tubeOn,show(t,k){U.t.value=t;U.on.value=k;G.visible=k>.005}}}
