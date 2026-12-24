
// Orathen · the planter. Takes kits of small pieces and grows them around the walker, anywhere on the land.
//
// A kit is added before the world opens:
//   (window.ORATHEN_KITS=window.ORATHEN_KITS||[]).push({id:'pine-gap',job:3,make:THREE=>kit,scene:true});
// job (one number or a list) is the map colour it belongs to: 3 pine, 4 leafy wood, 5 meadow, 6 field, 7 fen, 8 shore, 9 desert, 10 mesa, 11 crag, 12 snow.
// make returns {roles, pieces, placements, ground, sprig?}. A piece is {id,name,layer,moisture,light,slope,per100,build(seed,detail)}.
// A piece may also say move:'flutter' (flies loops near the ground), 'drift' (falls slowly and starts again), 'hang' (swings below
// its base) or 'crawl'. Role 11, glow, gives its own light. rise lifts a flying piece's loop above the ground, in metres.
// Two things happen with a kit. Its pieces are sown across every place of that colour by slope, wetness and light. If scene is
// true, its whole 10 x 10 m layout is also set down as a composed place, about every SITE metres, with the wood cleared for it.
// A kit with several places lists them as scenes:[{name,placements,ground}] in place of the single placements and ground.
(window.AETHER_PARTS=window.AETHER_PARTS||[]).push(function gardens(T,A){
 'use strict';
 const {floor,ceil,min,max,abs,sin,cos,sqrt,hypot,PI}=Math,TAU=2*PI,U32=1/4294967296,DEG=PI/180;
 const kits=[...(window.ORATHEN_KITS||[])],hash=A.hash,clamp=(x,a,b)=>min(b,max(a,x)),ease=(a,b,t)=>(t=clamp((t-a)/(b-a),0,1),t*t*(3-2*t));
 const SITE=19,CLEAR=5.3;let blocks=[];
 const jobs=new Map();for(const k of kits)for(const j of [].concat(k.job)){if(!jobs.has(j))jobs.set(j,[]);jobs.get(j).push(k)}
 const service=A.gardens={stats:{},kits,sites:[],bias:1,enabled:true};
 A.provide('gardens',service);
 // ---- Composed places. Decided from the map alone, so trees near and far agree about the clearing.
 const siteCache=new Map();
 function site(i,j){
  const key=i+j*1048576;let s=siteCache.get(key);if(s!==undefined)return s;
  s=null;const h=hash(i,j,40417),x=(i+.5+.34*((h&1023)/1023-.5)*2)*SITE,z=(j+.5+.34*(((h>>>10)&1023)/1023-.5)*2)*SITE,k=A.kindAt(x,z);
  const set=(jobs.get(k)||[]).filter(q=>q.scene);
  if(set.length&&((h>>>20)&255)<205){
   let ok=true;for(let a=0;a<6&&ok;a++)ok=A.kindAt(x+8*cos(a*TAU/6),z+8*sin(a*TAU/6))===k;
   const gx=(A.baseHeight(x+6,z)-A.baseHeight(x-6,z))/12,gz=(A.baseHeight(x,z+6)-A.baseHeight(x,z-6))/12;
   if(ok&&hypot(gx,gz)<.36&&A.baseHeight(x,z)>.7)s={x,z,job:k,kit:set[hash(i,j,911)%set.length],turn:hash(i,j,77)*U32*TAU,pick:(((i+2*j)%3+3)%3)+3*(hash(i,j,1203)%97),key,i,j};
  }
  if(siteCache.size>6000)siteCache.clear();
  siteCache.set(key,s);return s;
 }
 function siteNear(x,z,r){
  const a=floor(x/SITE),b=floor(z/SITE);
  for(let j=b-1;j<=b+1;j++)for(let i=a-1;i<=a+1;i++){const s=site(i,j);if(s&&(s.x-x)**2+(s.z-z)**2<r*r)return s}
  return null;
 }
 service.siteNear=siteNear;
 const planOf=s=>{prepare(s.job);const n=s.kit.kit?.scenes;return n&&n[n.length%3?s.pick%n.length:s.pick%3+3*(((s.pick/3)|0)%(n.length/3))]};
 service.find=(id,x,z,scene)=>{const a=floor(x/SITE),b=floor(z/SITE);let best=null,d=1e9;for(let j=b-22;j<=b+22;j++)for(let i=a-22;i<=a+22;i++){const s=site(i,j);if(s&&s.kit.id===id&&(!scene||planOf(s)?.name===scene)){const e=hypot(s.x-x,s.z-z);if(e<d){d=e;best=s}}}return best};service.nearest=(x,z,r=2)=>{const o=[];for(const b of blocks)for(const q of b.list){const d=hypot(q.x-x,q.z-z);if(d<r&&q.def.layer!=='tiny')o.push([q.def.key,+d.toFixed(2),+q.size.toFixed(2),+(q.def.radius||0).toFixed(2),!!q.exact,q.seed])}return o.sort((a,b)=>a[1]-b[1]).slice(0,14)};
 A.clearedWide=(x,z,r)=>!!(kits.length&&jobs.has(A.kindAt(x,z))&&siteNear(x,z,CLEAR+.85*r));
 A.cleared=(x,z)=>!!(kits.length&&jobs.has(A.kindAt(x,z))&&siteNear(x,z,CLEAR));
 const go=()=>{const m=/#at=([-\d.,]+)/.exec(location.hash);if(!m)return;const v=m[1].split(',').map(Number);if(!A.ready){setTimeout(go,200);return}A.view(v[0],v[1],v[2]??1.6,v[3]??-.12,v[4]??0);A.fieldOfView?.(60)};go();addEventListener('hashchange',go);
 if(!kits.length)return;

 // ---- Paint shared by every kit
 const rnd0=A.rng(728);
 function art(n,fn){const c=document.createElement('canvas');c.width=c.height=n;fn(c.getContext('2d'),n);const t=new T.CanvasTexture(c);t.flipY=false;t.anisotropy=4;t.wrapS=t.wrapT=T.RepeatWrapping;return t}
 const grain=art(512,(ctx,n)=>{
  const p=ctx.createImageData(n,n),v=p.data,src=new Float32Array(n*n);for(let i=0;i<src.length;i++)src[i]=rnd0();
  const field=(x,y,m)=>{const i=x|0,j=y|0,u=x-i,w=y-j,a=u*u*(3-2*u),b=w*w*(3-2*w),k=m-1;return((1-a)*src[i+n*j]+a*src[((i+1)&k)+n*j])*(1-b)+((1-a)*src[i+n*((j+1)&k)]+a*src[((i+1)&k)+n*((j+1)&k)])*b};
  for(let j=0,i=0;j<n;j++)for(let x=0;x<n;x++,i+=4){let a=0,f=0;for(const k of[4,8,16,32,64,128,256,512]){const q=field(x/n*k,j/n*k,k)-.5;a+=q*Math.pow(4/k,.56);if(k>=64)f+=q*Math.pow(64/k,.32)}v[i]=127+a*167;v[i+1]=127+f*168;v[i+2]=src[i/4]*255;v[i+3]=255}
  ctx.putImageData(p,0,0);
 });
 const MOVES={flutter:1,drift:2,hang:3,crawl:4};
 const material=(sprig,move=0)=>new T.ShaderMaterial({side:T.DoubleSide,defines:{MOVE:move},uniforms:{...A.uniforms,grain:{value:grain},sprig:{value:sprig||grain}},
 vertexShader:`
 attribute vec4 dye;attribute vec4 root,basisA,basisB,basisC;
 uniform vec2 shadeCenter;uniform float aetherTime;
 varying vec3 E,G,N,C;varying vec2 U,sunUV;varying float K,visibility,share,rise;
 void main(){
  K=floor(dye.w*255.+.5);C=dye.rgb*dye.rgb*basisC.w;U=uv;
  mat3 m=mat3(basisA.xyz,basisB.xyz,basisC.xyz);
  vec3 p=m*position;rise=p.y;
  G=position*length(basisB.xyz)+vec3(basisB.w*7.3,0.,basisB.w*3.1);
  N=m*normal;vec2 at=modelMatrix[3].xz+root.xz;
  if(K<1.5||K==7.){float t=sin(dot(at,vec2(.62,.43))+aetherTime*1.5)+.5*sin(dot(at,vec2(1.7,-1.1))+aetherTime*2.7);p.xz+=vec2(.021,.011)*t*min(.9,max(0.,p.y));}
  #if MOVE==1
   float t0=basisB.w*6.283,q=aetherTime,hop=q*.62+t0;
   vec3 path=vec3(sin(hop)*1.1+.35*sin(hop*2.3+t0),.16*sin(hop*3.1+t0)+.30*sin(hop*.71),cos(hop*.83+t0)*1.1),ahead=vec3(cos(hop)*1.1,0.,-sin(hop*.83+t0)*.9);
   float yaw=atan(ahead.x,ahead.z),flap=1.15*sin(q*17.+t0*5.)+.35,side=abs(position.x)*length(basisB.xyz),sg=sign(position.x);
   vec3 w=vec3(sg*side*cos(flap),position.y*length(basisB.xyz)+side*sin(flap),position.z*length(basisB.xyz));
   p=vec3(w.x*cos(yaw)+w.z*sin(yaw),w.y,-w.x*sin(yaw)+w.z*cos(yaw))+path;N=vec3(-sg*sin(flap)*.6,cos(flap),.2);rise=1.;
  #elif MOVE==2
   float t0=basisB.w*6.283,life=fract(aetherTime*.052+basisB.w*1.7),a2=aetherTime*1.3+t0;
   vec3 q=position*length(basisB.xyz);float c2=cos(a2),s2=sin(a2);q=vec3(q.x*c2+q.y*s2,q.y*c2-q.x*s2,q.z);
   p=q+vec3(.55*sin(aetherTime*.7+t0),-life,.45*cos(aetherTime*.53+t0));p.y=q.y-life*basisC.w*2.6;rise=1.;C=dye.rgb*dye.rgb;
  #elif MOVE==3
   float sw=max(0.,-p.y);p.xz+=vec2(.055,.034)*sw*(sin(aetherTime*.9+dot(at,vec2(.5,.7)))+.4*sin(aetherTime*2.1+at.x));
  #elif MOVE==4
   float t0=basisB.w*6.283,cy=aetherTime*.05+t0;p.xz+=.10*vec2(sin(cy),cos(cy*.8));
  #endif
  p+=root.xyz;visibility=root.w;share=basisA.w;
  #if MOVE==2
   visibility*=smoothstep(0.,.08,life)*(1.-smoothstep(.9,1.,life));
  #endif
  sunUV=(modelMatrix[3].xz+p.xz-shadeCenter)/128.+.5;
  E=(modelViewMatrix*vec4(p,1.)).xyz;gl_Position=projectionMatrix*vec4(E,1.);
 }`,
 fragmentShader:`
 varying vec3 E,G,N,C;varying vec2 U,sunUV;varying float K,visibility,share,rise;
 uniform sampler2D grain,sprig,shadeMap;uniform vec3 sunDir,fogColor;uniform float fogDensity,probeMode;
 float sat(float a){return clamp(a,0.,1.);}
 void main(){
  float seed=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  if(visibility<=seed)discard;
  float mixRank=fract(seed*17.381+gl_FragCoord.y*.371);
  if(share>=0.?mixRank>=share:mixRank<(-1.-share))discard;
  float K0=floor(K+.5),dist=length(E);vec3 V=-E/max(dist,1e-6);
  if(K0<1.5&&U.x<-1.5){vec4 s=texture2D(sprig,vec2(U.x+3.,U.y));if(s.a<.39)discard;}
  if(probeMode>.5){gl_FragColor=vec4(vec3(3.,4.,237.)/255.,1.);return;}
  vec3 up=viewMatrix[1].xyz,n=normalize(mat3(viewMatrix)*N+1e-6);if(dot(n,V)<0.)n=-n;
  vec2 p=vec2(G.x+.212*G.z+.37*G.y,G.z-.17*G.x+G.y*.85),p2=vec2(G.y-.67*G.x,G.z*.73-G.x*.67+G.y*.18);
  vec3 a=texture2D(grain,p*.47).rgb,b=texture2D(grain,p*4.08).rgb,c=texture2D(grain,p*49.7).rgb,g=texture2D(grain,p2*8.13).rgb;
  float near=1.-smoothstep(2.,14.,dist);
  float fine=(.36*(b.g-.5)+.31*(c.r-.5)+.34*(c.g-.5)+.23*(g.g-.5));
  if(dist<1.6){vec3 q=texture2D(grain,p*511.).rgb;fine+=(.25*(q.r-.5)+.2*(q.g-.5))*(1.-smoothstep(.4,1.6,dist));}
  vec3 base=C;float shine=.067,scatter=0.,gloss=33.;
  if(K0==2.||K0==3.){
   vec2 s=vec2(G.x*.85+G.z*.72,G.y);if(abs(normalize(N).y)>.67)s=G.xz;
   vec3 bark=texture2D(grain,s*vec2(.61,3.3)+.043*a.r).rgb,gr=texture2D(grain,s*vec2(6.,35.)+.21*b.r).rgb;
   float layer=.38*bark.r+.26*a.g+.21*bark.g+.15*b.r,crack=smoothstep(.18,.36,layer);
   base*=mix(1.,(.23+layer*1.47)*(.48+.72*crack),K0==2.?.77:.39)*(1.+(gr.r-.5)*.51+(gr.g-.5)*.39);
   if(K0==2.)base=mix(base,vec3(.184,.211,.063),.78*smoothstep(.665,.81,a.r*.39+b.r*.24+a.g*.25+c.r*.172));
   fine*=1.73;shine=.042;
  }else if(K0<1.5){
   if(U.x<-1.5)base*=.56+.92*texture2D(sprig,vec2(U.x+3.,U.y)).r;
   float u=abs(U.x-.5),v=U.y,mid=1.-smoothstep(.002,.012+fwidth(u),u),br=abs(fract((v-u*.39+.079*u*u)*12.+.5)-.5);
   float rib=K0==0.?mid*.46+(1.-smoothstep(.001,.054+fwidth(br),br))*(1.-smoothstep(.032,.117,fwidth(v)))*.225:.18*sin(26.*u);
   base*=vec3(1.+rib,.99+rib*.76,.92+rib*.32);fine*=.61;shine=.099;scatter=.51;gloss=48.;
  }else if(K0==5.){
   float tip=.25*c.r+.27*b.g+.24*g.g+.24*c.b;base*=vec3(.62,.74,.52)*(.30+.49*b.r+.19*(b.g-.5)+tip*.92);
   base+=smoothstep(.6,.77,tip)*vec3(.062,.092,.018)*near;fine*=1.78;shine=.06;scatter=.32;
  }else if(K0==4.){base*=.63+.77*a.g+.76*(b.r-.5);fine*=1.55;shine=.116;}
  else if(K0==9.){base*=.87;shine=1.1;gloss=143.;scatter=.37;}
  else if(K0==6.){fine*=.58;shine=.106;scatter=.23;}
  else if(K0==7.){fine*=.5;scatter=.6;shine=.09;}
  else if(K0==10.){fine*=.71;base*=.91+texture2D(grain,p*vec2(46.,8.)).g*.18;}
  base*=max(.24,1.+fine);
  n=normalize(n+(vec3(c.r+b.g,g.g+c.g,b.r+c.b)-1.)*(K0==4.||K0==2.?.39:.145)*near);
  vec3 L=mat3(viewMatrix)*sunDir;float face=dot(L,n),sky=dot(n,up);
  vec2 edge=abs(sunUV-.5);float s=mix(texture2D(shadeMap,sunUV).r,1.,smoothstep(.398,.49,max(edge.x,edge.y)));
  // Sun flecks move with the ground, so a clearing glows and the wood behind it stays cool.
  float fleck=smoothstep(.40,.66,texture2D(grain,sunUV*128.*.083).r);
  float light=mix(.10+.62*fleck,1.12,s);
  float ao=mix(.42,1.,smoothstep(-.02,.30,rise))*mix(.72,1.,s);if(K0==10.)ao=mix(ao,1.,.6);
  vec3 ambient=mix(vec3(.150,.155,.200),vec3(.50,.60,.70),sat(sky*.54+.5)),rim=vec3(.95,1.04,.74)*pow(1.-sat(dot(n,V)),3.)*.35;
  vec3 direct=vec3(2.45,1.96,1.18)*light*(.09+.89*sat(face)+scatter*sat(-face));
  vec3 col=base*((ambient+rim)*ao+direct)+vec3(1.,.922,.671)*shine*pow(sat(dot(n,normalize(L+V))),gloss)*(light+.12);
  col*=1.19;col=col*(1.+.085*col)/(1.+.46*col);
  if(K0>10.5)col=C*(1.1+.5*b.r);
  float fog=dist*fogDensity;
  gl_FragColor=vec4(mix(fogColor,col,exp(-fog*fog)),1.);
  #include <colorspace_fragment>
 }`});

 // ---- Kits open the first time their colour comes near
 const open=new Map(),stock=new Map(),queue=[];
 let paints=null,cut=null;const coats=new Map();const coat=def=>{const k=MOVES[def.p.move]||0;if(!coats.has(k))coats.set(k,k?material(cut,k):paints);return coats.get(k)};
 function prepare(job){
  if(open.has(job))return open.get(job);
  const pool={job,pieces:new Map(),byLayer:{tiny:[],floor:[],middle:[]},scenes:new Map()};open.set(job,pool);
  const list=jobs.get(job);
  for(const entry of list){
   let kit;try{kit=entry.make(T)}catch(e){A.fault('kit '+entry.id,e);continue}
   entry.kit=kit;if(!cut&&kit.sprig){try{cut=kit.sprig()}catch(e){A.fault('kit '+entry.id+' sprig',e)}if(cut)for(const m of coats.values())m.uniforms.sprig.value=cut;if(cut&&paints)paints.uniforms.sprig.value=cut}
   paints??=material(cut);
   const free={},hosted={},hosts=new Set();
   const plans=kit.scenes||(kit.placements?.length?[{placements:kit.placements,ground:kit.ground}]:[]);
   for(const plan of plans)for(const p of plan.placements){(p.host?hosted:free)[p.piece]=((p.host?hosted:free)[p.piece]||0)+1;if(p.host)hosts.add(p.host)}
   for(const [id,p] of Object.entries(kit.pieces)){
    const own=entry.id+'/'+id;pool.pieces.set(own,{key:own,p,id,layer:p.layer,host:hosts.has(id)});
    const share=(free[id]||0)/max(1,plans.length),own100=p.per100||0,rate=(plans.length?(share||(p.move?own100:0)):own100)*(p.move?1:1/max(1,list.filter(k=>k.scene!==undefined&&!k.extra).length));
    if(!pool.byLayer[p.layer]||rate<.34||(hosted[id]||0)>share*1.5||p.sow===false)continue;
    const twin=pool.byLayer[p.layer].find(q=>q.id===id);
    if(twin)twin.rate+=rate;else pool.byLayer[p.layer].push({def:pool.pieces.get(own),id,rate});
   }
   if(entry.scene)pool.scenes.set(entry,plans);
  }
  for(const l of Object.values(pool.byLayer))l.total=l.reduce((s,q)=>s+q.rate,0);
  return pool;
 }
 // Geometry is built in the background, cheapest detail first. A missing detail borrows the next one down.
 function model(def,seed,detail){
  const key=def.key+'|'+seed+'|'+detail;let m=stock.get(key);
  if(!m){m={key,def,seed,detail,ready:false,n:0,cap:0,gain:0};stock.set(key,m);queue.push(m)}
  return m;
 }
 function build(m){
  const g=m.def.p.build(m.seed,m.detail),a=g.attributes,n=a.position.count,dye=new Uint8Array(n*4),nor=new Int8Array(n*4);
  for(let i=0;i<n;i++){for(let k=0;k<3;k++){dye[i*4+k]=min(255,Math.round(255*sqrt(max(0,a.color.getComponent(i,k)))));nor[i*4+k]=Math.round(127*a.normal.getComponent(i,k))}dye[i*4+3]=a.role.getX(i)}
  const out=new T.InstancedBufferGeometry();
  out.setAttribute('position',a.position);out.setAttribute('uv',a.uv);out.setAttribute('dye',new T.BufferAttribute(dye,4,true));out.setAttribute('normal',new T.BufferAttribute(nor,4,true));
  out.setIndex(n<65536&&g.index.array instanceof Uint32Array?new T.BufferAttribute(new Uint16Array(g.index.array),1):g.index);
  g.computeBoundingBox();const b=g.boundingBox;
  m.def.radius??=max(.004,.5*b.getSize(new T.Vector3()).length());
  m.tris=out.index.count/3;m.g=out;m.mesh=new T.Mesh(out,coat(m.def));m.mesh.frustumCulled=false;m.mesh.visible=false;m.mesh.name=m.key;A.scene.add(m.mesh);m.ready=true;grow(m,16);
 }
 function grow(m,cap){
  const old=m.stream?.array;if(old){m.g.dispose();delete m.g._maxInstanceCount}
  m.cap=cap;const s=m.stream=new T.InstancedInterleavedBuffer(new Float32Array(cap*16),16).setUsage(T.DynamicDrawUsage);if(old)s.array.set(old);
  ['root','basisA','basisB','basisC'].forEach((n,i)=>m.g.setAttribute(n,new T.InterleavedBufferAttribute(s,4,i*4)));
 }
 // ---- What grows where
 const Y=new T.Vector3(0,1,0),nrm=new T.Vector3(),Q=new T.Quaternion(),R=new T.Quaternion(),M=new T.Matrix4(),S=new T.Vector3(),P=new T.Vector3(),EU=new T.Euler();
 const LAYERS={tiny:{cell:1.5,reach:5.2},floor:{cell:3,reach:17},middle:{cell:9,reach:62}};
 const cells=new Map();blocks=[];let waiting=[];
 const block=(list,layer,reach)=>{let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const q of list){x0=min(x0,q.x);x1=max(x1,q.x);z0=min(z0,q.z);z1=max(z1,q.z)}return {list,layer,reach,x:(x0+x1)/2,z:(z0+z1)/2,r:hypot(x1-x0,z1-z0)/2}};
 const patch=(x,z,k)=>{const f=(u,v)=>{const i=floor(u),j=floor(v),a=u-i,b=v-j,s=a*a*(3-2*a),t=b*b*(3-2*b),h=(p,q)=>hash(p,q,k)*U32;return(h(i,j)*(1-s)+h(i+1,j)*s)*(1-t)+(h(i,j+1)*(1-s)+h(i+1,j+1)*s)*t};return .62*f(x*.21,z*.21)+.38*f(x*.83,z*.83)};
 function put(out,def,seed,x,y,z,quat,size,rise,exact){
  M.compose(P.set(0,0,0),quat,S.setScalar(size));const e=M.elements,h=hash(floor(x*97),floor(z*97),seed&65535);
  out.push({def,exact,seed:exact?seed:247+746*(seed&1),x,y,z,lift:rise,size,m:[e[0],e[1],e[2],e[4],e[5],e[6],e[8],e[9],e[10]],phase:(h&1023)/64,tint:.84+.34*((h>>>10)&1023)/1023,epoch:A.epoch});
 }
 function sow(layer,i,j){
  const out=[],L=LAYERS[layer],r=A.rng(hash(i,j,layer.length*977+31)),cx=(i+.5)*L.cell,cz=(j+.5)*L.cell,job=A.kindAt(cx,cz);
  if(!jobs.has(job))return out;
  const pool=prepare(job),list=pool.byLayer[layer];if(!list.length)return out;
  const trees=A.use('treeSlots'),e=L.cell*.34;
  const gx=(A.groundY(cx+e,cz)-A.groundY(cx-e,cz))/(2*e),gz=(A.groundY(cx,cz+e)-A.groundY(cx,cz-e))/(2*e),steep=Math.atan(hypot(gx,gz))/DEG;
  nrm.set(-gx,1,-gz).normalize();R.setFromUnitVectors(Y,nrm);
  const flat=(a)=>a;let count=list.total*L.cell*L.cell/100*(layer==='floor'?2.1:layer==='tiny'?1.9:1.35);count=floor(count+r());
  for(let k=0;k<count;k++){
   const x=(i+r())*L.cell,z=(j+r())*L.cell,wet=patch(x,z,611),open=patch(x+400,z,233);
   let t=r()*list.total,q=list[0];for(const c of list){t-=c.rate;if(t<=0){q=c;break}}
   const p=q.def.p,seed=(r()*4294967296)>>>0,dice=r(),spin=r()*TAU,big=.78+.5*r();
   // Drifts, not an even scatter: each kind has its own favourite patches.
   const own=patch(x*1.7,z*1.7,q.id.length*131+q.id.charCodeAt(0)*7+q.id.charCodeAt(1));
   let like=ease(.30,.62,own)*1.5;if(p.moisture==='wet')like*=.35+1.3*ease(.36,.62,wet);if(p.moisture==='dry')like*=.35+1.3*(1-ease(.38,.62,wet));
   if(p.light==='sun')like*=.3+1.4*ease(.4,.65,open);
   if(dice>like||steep>(p.slope||40)||A.kindAt(x,z)!==job||siteNear(x,z,layer==='middle'?5.6:4.9))continue;
   const y=A.surfaceY(x,z);if(y<A.waterY(x,z)+.05)continue;
   const tr=trees?.near(x,z),room=layer==='middle'?.55:layer==='floor'?.10:.0;if(tr&&(tr.x-x)**2+(tr.z-z)**2<(tr.radius*1.15+room)**2)continue;
   Q.setFromAxisAngle(Y,spin);if(layer==='middle')Q.premultiply(new T.Quaternion().slerp(R,.35));else Q.premultiply(R);
   const air=(p.rise||0)*(.6+.8*r());put(out,q.def,seed,x,y+air,z,Q,big,air,false);
  }
  return out;
 }
 // Set a whole designed place down. Things that sit on a log or a boulder travel with it as one body.
 function compose(s){
  const out=[],job=s.job,pool=prepare(job),kit=s.kit.kit,plans=pool.scenes.get(s.kit);if(!plans?.length)return out;
  const plan=plans[plans.length%3?s.pick%plans.length:s.pick%3+3*(((s.pick/3)|0)%(plans.length/3))],rows=plan.placements,relief=plan.ground||kit.ground;s.scene=plan.name;
  const c=cos(s.turn),d=sin(s.turn),spin=new T.Quaternion().setFromAxisAngle(Y,s.turn),kg=(x,z)=>relief?relief(x,z):0;
  const at=(x,z)=>[s.x+x*c+z*d,s.z-x*d+z*c];
  const frames=[];
  const frameOf=p=>{let best=null,b=1e9;for(const f of frames)if(f.p.piece===p.host){const e=(f.p.x-p.x)**2+(f.p.z-p.z)**2;if(e<b){b=e;best=f}}return best};
  for(const pass of [0,1])for(const p of rows){
   const def=pool.pieces.get(s.kit.id+'/'+p.piece);if(!def||(!!p.host)!==!!pass)continue;
   const [x,z]=at(p.x,p.z);
   if(!pass){
    const wide=def.layer==='giant'&&p.piece!=='pine'&&p.piece!=='lean'?3.2:def.layer==='middle'?.5:.12;
    const gx=(A.surfaceY(x+wide,z)-A.surfaceY(x-wide,z))/(2*wide),gz=(A.surfaceY(x,z+wide)-A.surfaceY(x,z-wide))/(2*wide);
    let y=A.surfaceY(x,z);if(wide>3)y=min(y,(A.surfaceY(x+wide,z)+A.surfaceY(x-wide,z)+A.surfaceY(x,z+wide)+A.surfaceY(x,z-wide))/4);
    R.setFromUnitVectors(Y,nrm.set(-gx,1,-gz).normalize());if(def.id==='pine'||def.id==='lean'||def.id==='snag')R.slerp(new T.Quaternion(),.9);
    const lift=p.y!=null?p.y-kg(p.x,p.z):0,tilt=R.clone();
    Q.copy(tilt).multiply(spin).multiply(new T.Quaternion().setFromEuler(EU.set(p.rx||0,p.turn||0,0,'XYZ')));
    put(out,def,p.seed,x,y+lift,z,Q,p.scale,lift,def.layer==='giant'||def.host);
    if(def.host)frames.push({p,x,y:y+lift,z,tilt,y0:p.y??kg(p.x,p.z)});
   }else{
    const f=frameOf(p);if(!f)continue;
    const v=new T.Vector3(p.x-f.p.x,(p.y??kg(p.x,p.z))-f.y0,p.z-f.p.z).applyQuaternion(spin).applyQuaternion(f.tilt);
    Q.copy(f.tilt).multiply(spin);
    if(p.normal)Q.multiply(new T.Quaternion().setFromUnitVectors(Y,nrm.fromArray(p.normal).normalize())).multiply(new T.Quaternion().setFromAxisAngle(Y,p.turn||0));
    else Q.multiply(new T.Quaternion().setFromEuler(EU.set(p.rx||0,p.turn||0,0,'XYZ')));
    put(out,def,p.seed,f.x+v.x,f.y+v.y,f.z+v.z,Q,p.scale,null,def.layer==='giant');out[out.length-1].rider=f;
   }
  }
  return out;
 }
 // ---- Each frame
 const last=new T.Vector3(1e9,0,0),drawn=new T.Vector3(1e9,0,0),look=new T.Quaternion(),stamp=new T.Vector3(),planes=new T.Frustum(),ball=new T.Sphere();
 function gather(x,z){
  last.set(x,0,z);const want=new Map(),list=[];
  for(const [layer,L] of Object.entries(LAYERS)){
   const R0=L.reach+L.cell;for(let j=floor((z-R0)/L.cell);j<=floor((z+R0)/L.cell);j++)for(let i=floor((x-R0)/L.cell);i<=floor((x+R0)/L.cell);i++){
    const d=hypot((i+.5)*L.cell-x,(j+.5)*L.cell-z);if(d>R0)continue;list.push([layer+i+','+j,d*(layer==='middle'?.25:1),()=>[block(sow(layer,i,j),layer,L.reach)]])}
  }
  const G=150;service.sites.length=0;
  for(let j=floor((z-G)/SITE);j<=floor((z+G)/SITE);j++)for(let i=floor((x-G)/SITE);i<=floor((x+G)/SITE);i++){const s=site(i,j);if(!s)continue;const d=hypot(s.x-x,s.z-z);if(d>G)continue;service.sites.push(s);if(d<46)list.push(['full'+s.key,d*.3,()=>shelve(compose(s))]);list.push(['tall'+s.key,d*.2,()=>null,s])}
  waiting=[];
  for(const [k,d,make,s] of list){const old=cells.get(k);if(old)want.set(k,old);else waiting.push({k,d,make,s})}
  cells.clear();for(const [k,v] of want)cells.set(k,v);
  waiting.sort((a,b)=>a.d-b.d);collect();
 }
 function collect(){blocks=[];for(const v of cells.values())if(v)for(const b of v)if(b.list.length)blocks.push(b)}
 // Sort a composed place into small neighbourhoods, so a frame only visits the ones in reach.
 function shelve(all){
  const groups=new Map();
  for(const q of all){const layer=q.def.layer,w=layer==='giant'?1e6:layer==='middle'?6:layer==='floor'?4:2,k=layer+floor(q.x/w)+','+floor(q.z/w);let g=groups.get(k);if(!g)groups.set(k,g={layer,list:[]});g.list.push(q)}
  return [...groups.values()].map(g=>block(g.list,g.layer,g.layer==='giant'?46:LAYERS[g.layer].reach*1.15));
 }
 function tall(s){ // trunks and other giants of a far place, without its small things
  const all=compose(s);return [block(all.filter(q=>q.def.layer==='giant').map(q=>(q.far=true,q)),'giant',150)];
 }
 function hide(){for(const m of stock.values())if(m.mesh)m.mesh.visible=false}
 // AETHER.gardens.check() reads every kit piece by piece. AETHER.gardens.report() counts what is around the walker.
 service.check=()=>kits.map(entry=>{
  const kit=entry.kit||entry.make(T),bad=[],rows=[];const ids=new Set(Object.keys(kit.pieces||{}));
  if((kit.roles||[]).slice(0,11).join()!=='leaf,needle,bark,wood,stone,moss,fungus,flower,soil,water,creature')bad.push('roles must be the 11 names in order, with glow as an optional 12th');
  const top={tiny:2000,floor:6500,middle:20000,giant:180000};
  for(const [id,p] of Object.entries(kit.pieces||{})){
   if(!LAYERS[p.layer]&&p.layer!=='giant')bad.push(id+': unknown layer '+p.layer);
   const tris=[],box=new T.Box3();let ms=0,empty=false;
   for(let d=0;d<4;d++){const t=performance.now();let g;try{g=p.build(247,d)}catch(e){bad.push(id+' detail '+d+': '+e.message);empty=true;break}ms=max(ms,performance.now()-t);
    if(!g.index||!g.attributes.color||!g.attributes.uv||!g.attributes.role||!g.attributes.normal){bad.push(id+': needs index, position, normal, color, uv and role');empty=true;break}
    if(g.attributes.position.array.some(v=>!Number.isFinite(v)))bad.push(id+' detail '+d+': broken number in position');
    tris.push(g.index.count/3);g.computeBoundingBox();if(d===3)box.copy(g.boundingBox);g.dispose()}
   if(empty)continue;
   if(tris[3]>top[p.layer])bad.push(id+': '+tris[3]+' triangles, limit for '+p.layer+' is '+top[p.layer]);
   if(tris[3]>150&&(tris[2]>tris[3]*.45||tris[1]>tris[3]*.16&&tris[1]>40||tris[0]>max(60,tris[3]*.05)))bad.push(id+': detail steps too heavy '+tris.join('/'));
   const a=p.build(247,3),b=p.build(1013,3);if(a.attributes.position.count===b.attributes.position.count&&a.attributes.position.array.slice(0,3000).every((v,i)=>v===b.attributes.position.array[i])&&p.layer!=='tiny')bad.push(id+': two seeds give the same plant');
   rows.push({id,layer:p.layer,tris:tris.join('/'),height:+(box.max.y-box.min.y).toFixed(3),ms:+ms.toFixed(0)});
  }
  for(const p of (kit.scenes||[{placements:kit.placements||[]}]).flatMap(q=>q.placements))if(!ids.has(p.piece)){bad.push('placements name a missing piece '+p.piece);break}
  const n=l=>rows.filter(r=>r.layer===l).length;
  return {kit:entry.id,pieces:rows.length,giant:n('giant'),middle:n('middle'),floor:n('floor'),tiny:n('tiny'),problems:bad,rows};
 });
 service.report=()=>({...service.stats,within5m:service.within5m,view:A.budget});
 const CUT=[2.2,3.6],STEP=[13,46,150];
 A.register({name:'gardens',levels:[],update(f){
  const p=f.camera.position,t0=performance.now();
  if(!service.enabled||f.height>260||p.y<A.waterY(p.x,p.z)-.3){if(cells.size){hide();cells.clear();blocks=[];waiting=[];last.x=1e9}service.stats={off:true};return}
  if(abs(p.x-last.x)>1.4||abs(p.z-last.z)>1.4)gather(p.x,p.z);
  let fresh=false;const slow=A.checking?40:f.dt>.05?4:2.6;
  while(waiting.length&&performance.now()-t0<slow){const w=waiting.shift();cells.set(w.k,w.s?tall(w.s):w.make());fresh=true}
  if(fresh)collect();
  if(queue.length){queue.sort((a,b)=>(a.detail>0)-(b.detail>0)||b.gain-a.gain||a.detail-b.detail);for(const m of queue)m.gain*=.5;const t1=performance.now();do{const m=queue.shift();try{build(m)}catch(e){m.failed=true;A.fault('piece '+m.def.key,e)}fresh=true}while(queue.length&&performance.now()-t1<slow)}
  if(waiting.length||queue.length)A.pending++;
  const settling=service.stats.goal&&service.stats.tris<service.stats.goal*.86&&service.bias<2.4;if(!fresh&&!settling&&drawn.distanceToSquared(p)<.0004&&look.angleTo(f.camera.quaternion)<.004&&service.epoch===A.epoch&&abs(service.fov-f.camera.fov)<.05)return;
  drawn.copy(p);look.copy(f.camera.quaternion);service.epoch=A.epoch;service.fov=f.camera.fov;
  const px=min(900,.5*min(innerHeight,950)/Math.tan(f.camera.fov*PI/360))*service.bias;
  stamp.set(Math.round(p.x),0,Math.round(p.z));f.camera.updateMatrixWorld();planes.setFromProjectionMatrix(M.multiplyMatrices(f.camera.projectionMatrix,f.camera.matrixWorldInverse));
  for(const m of stock.values())m.n=0;
  let tris=0,count=0,close=0;
  let near5=false,step0=0;const emit=(q,seed,detail,vis,share)=>{
   let m=null;for(let d=detail;d>=0;d--){const c=model(q.def,d>=2?seed:(q.def.layer==='giant'?seed:247),d);if(!c.ready&&step0>c.gain)c.gain=step0;if(c.ready){m=c;break}}
   if(!m)for(let d=detail+1;d<4;d++){const c=stock.get(q.def.key+'|'+seed+'|'+d);if(c?.ready){m=c;break}}
   if(!m)return;if(m.n>=m.cap)grow(m,m.cap*2);
   const a=m.stream.array,k=16*m.n++,b=q.m;
   a[k]=q.x-stamp.x;a[k+1]=q.y;a[k+2]=q.z-stamp.z;a[k+3]=vis;a[k+4]=b[0];a[k+5]=b[1];a[k+6]=b[2];a[k+7]=share;a[k+8]=b[3];a[k+9]=b[4];a[k+10]=b[5];a[k+11]=q.phase;a[k+12]=b[6];a[k+13]=b[7];a[k+14]=b[8];a[k+15]=q.tint;
   tris+=m.tris;count++;if(near5)close+=m.tris;
  };
  let seen=0;
  for(const bl of blocks){const away=hypot(bl.x-p.x,bl.z-p.z)-bl.r;if(away>bl.reach)continue;
   ball.center.set(bl.x,bl.list[0].y+1,bl.z);ball.radius=bl.r+(bl.layer==='giant'?16:bl.layer==='middle'?4:2.5);if(!planes.intersectsSphere(ball))continue;
   for(const q of bl.list){seen++;
   const dx=q.x-p.x,dz=q.z-p.z,flat=dx*dx+dz*dz,L=LAYERS[q.def.layer],reach=q.def.layer==='giant'?150:L.reach*(q.lift===null?1.15:1);
   if(flat>reach*reach)continue;near5=flat<25;
   if(q.far&&flat<44*44)continue; if(!q.far&&q.def.layer==='giant'&&flat>=44*44)continue;
   if(q.epoch!==A.epoch){if(q.lift!==null&&!q.rider)q.y=A.surfaceY(q.x,q.z)+q.lift;q.epoch=A.epoch}
   const r=(q.def.radius??(q.def.radius=void 0,.2))*q.size,dist=sqrt(flat+(q.y-p.y)**2),size=r*2*px/max(.02,dist-r*.5);
   if(size<CUT[0])continue;
   const step=size/(q.def.layer==='giant'?5.2:q.def.layer==='middle'?1.9:1);const vis=ease(CUT[0],CUT[1],size)*(1-ease(reach*.78,reach*.99,sqrt(flat)));if(vis<.01)continue;
   ball.center.set(q.x,q.y+r*.4,q.z);ball.radius=r*1.7+(q.def.p.move==='flutter'?1.7:q.def.p.move==='drift'?2.8:0);if(!planes.intersectsSphere(ball))continue;
   const seed=q.seed;step0=size;let d=step<STEP[0]?0:step<STEP[1]?1:step<STEP[2]?2:3,w=1;
   if(d<3)w=1-ease(STEP[d]*.8,STEP[d],step);
   if(w>=.999)emit(q,seed,d,vis,1);else{emit(q,seed,d,vis,w);emit(q,seed,d+1,vis,-1-w)}
  }}
  let calls=0;
  for(const m of stock.values()){if(!m.mesh)continue;const on=m.n>0;m.mesh.visible=on;if(!on)continue;calls++;m.g.instanceCount=m.n;m.mesh.position.copy(stamp);m.stream.clearUpdateRanges();m.stream.addUpdateRange(0,m.n*16);m.stream.needsUpdate=true}
  // Spend what the rest of the view leaves over. The size scale drifts slowly, so detail never jumps.
  const cap=A.quality==='high'?1880000:A.quality==='medium'?1150000:700000,rest=max(0,(A.budget?.demand||600000)-(service.stats.tris||0)),goal=max(180000,cap-rest);
  if(tris>goal)service.bias=max(.28,service.bias*max(.9,Math.pow(goal/tris,.5)));else if(tris<goal*.86&&service.bias<2.4&&!queue.length)service.bias=min(2.4,service.bias*(1+min(.08,f.dt*.8)));
  service.within5m=Math.round(close);service.stats={tris:Math.round(tris),goal:Math.round(goal),pieces:count,calls,seen,models:stock.size,bias:+service.bias.toFixed(2),waiting:waiting.length,queue:queue.length,ms:+(performance.now()-t0).toFixed(1)};
 }});
});
