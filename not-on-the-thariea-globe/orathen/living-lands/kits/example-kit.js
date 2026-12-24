// EXAMPLE KIT for Orathen: small things that fly, fall and glow. A complete, tiny kit to copy the format from.
// Metres. Y is up. Each piece stands on y = 0 with its base at the origin. Colours are linear, 0 to 1.
function makeKit(THREE){
 const roles=['leaf','needle','bark','wood','stone','moss','fungus','flower','soil','water','creature','glow'];
 const ROLE=Object.fromEntries(roles.map((n,i)=>[n,i])),kit={roles,pieces:{},placements:[]};
 const rng=seed=>{let x=seed|0;return ()=>{let t=x=(x+0x6D2B79F5)|0;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}};
 // Collects triangles, then returns the one kind of geometry the planter accepts.
 function pen(){
  const pos=[],col=[],uv=[],role=[],idx=[];
  return {v(x,y,z,c,r,u=0,w=0){pos.push(x,y,z);col.push(c[0],c[1],c[2]);uv.push(u,w);role.push(ROLE[r]);return role.length-1},
   tri(a,b,c){idx.push(a,b,c)},
   done(){const g=new THREE.BufferGeometry();
    g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
    g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setAttribute('role',new THREE.Float32BufferAttribute(role,1));
    g.setIndex(idx);g.computeVertexNormals();return g}};
 }
 const add=(id,p)=>{kit.pieces[id]={id,...p}};
 const WINGS=[[[.85,.27,.02],[.10,.02,.01]],[[.05,.34,.80],[.01,.03,.12]],[[.95,.72,.10],[.35,.10,.01]],[[.62,.18,.62],[.12,.02,.16]]];
 // move:'flutter' beats everything with x away from 0 like a wing and flies it round a loop. rise is the loop's height.
 add('butterfly',{name:'Wood butterfly',layer:'floor',moisture:'either',light:'sun',slope:60,per100:6,move:'flutter',rise:.85,beside:[],
  build(seed,detail){
   const r=rng(seed),p=pen(),[hue,dark]=WINGS[Math.floor(r()*WINGS.length)],S=.036+.014*r(),n=[2,5,11,24][detail],rings=[1,2,4,8][detail];
   for(const side of [-1,1])for(const hind of [0,1]){
    const base=hind?2.05:.52,open=hind?1.05:1.12,L=S*(hind?.86:1.16);let last=null;
    for(let i=0;i<=rings;i++){
     const f=i/rings,row=[];
     for(let j=0;j<=n;j++){
      const t=j/n,a=base+open*t,edge=.70+.30*Math.sin(Math.PI*Math.min(1,t*1.12))+.035*Math.sin(t*22)*f,R=.004+L*edge*f;
      const vein=Math.abs(((t*7)%1)-.5)<.07?.55:1,rim=f>.84?0:1,spot=Math.hypot(t-.55,f-.66)<.10?1:0;
      const c=[0,1,2].map(k=>spot?[.95,.93,.80][k]:(dark[k]+(hue[k]-dark[k])*rim*(.55+.45*f))*vein);
      row.push(p.v(side*Math.sin(a)*R,.004,Math.cos(a)*R,c,'flower',t,f));
     }
     if(last)for(let j=0;j<n;j++){p.tri(last[j],row[j],row[j+1]);p.tri(last[j],row[j+1],last[j+1])}last=row;
    }
   }
   const m=[3,4,6,9][detail],B=[1,3,7,14][detail];let last=null;
   for(let i=0;i<=B;i++){const z=S*(.62-1.45*i/B),R=S*.075*(.35+Math.sin(Math.PI*Math.min(1,(i+.6)/(B+.9)))),row=[];for(let j=0;j<m;j++){const a=j/m*6.2832;row.push(p.v(Math.cos(a)*R,.004+Math.sin(a)*R,z,[.035,.026,.022],'creature',j/m,i/B))}
    if(last)for(let j=0;j<m;j++){const k=(j+1)%m;p.tri(last[j],row[j],row[k]);p.tri(last[j],row[k],last[k])}last=row}
   return p.done();
  }});
 // move:'drift' falls from its height, turning, and starts again at the top.
 add('petal',{name:'Falling petal',layer:'floor',moisture:'either',light:'either',slope:90,per100:12,move:'drift',rise:2.7,beside:[],
  build(seed,detail){
   const r=rng(seed),p=pen(),S=.013+.009*r(),n=[1,2,5,9][detail],tone=r(),c=tone<.5?[.80,.30,.52]:tone<.8?[.62,.36,.80]:[.92,.78,.62];let last=null;
   for(let i=0;i<=n;i++){const t=i/n,w=S*.62*Math.sin(Math.PI*(.10+.86*t)),row=[];for(let k=-1;k<=1;k++)row.push(p.v(k*w,S*.22*(k*k-.5)+S*.3*t*t,S*(t-.5)*1.7,c.map(q=>q*(.7+.4*t-(k?0:.12))),'flower',k/2+.5,t));if(last)for(let k=0;k<2;k++){p.tri(last[k],row[k],row[k+1]);p.tri(last[k],row[k+1],last[k+1])}last=row}
   return p.done();
  }});
 // role 'glow' gives its own light and ignores the sun.
 add('mote',{name:'Glow mote',layer:'floor',moisture:'wet',light:'shade',slope:90,per100:6,move:'flutter',rise:.55,beside:[],
  build(seed,detail){
   const r=rng(seed),p=pen(),R=.0045+.003*r(),n=[3,4,6,10][detail],m=[2,2,4,7][detail],c=r()<.6?[1,.82,.32]:[.55,1,.72],rows=[];
   for(let i=0;i<=m;i++){const b=i/m*Math.PI,row=[];for(let j=0;j<n;j++){const a=j/n*6.2832;row.push(p.v(Math.sin(b)*Math.cos(a)*R,Math.cos(b)*R,Math.sin(b)*Math.sin(a)*R,c,'glow',j/n,i/m))}rows.push(row)}
   for(let i=0;i<m;i++)for(let j=0;j<n;j++){const k=(j+1)%n;p.tri(rows[i][j],rows[i+1][j],rows[i+1][k]);p.tri(rows[i][j],rows[i+1][k],rows[i][k])}
   return p.done();
  }});
 return kit;
}
