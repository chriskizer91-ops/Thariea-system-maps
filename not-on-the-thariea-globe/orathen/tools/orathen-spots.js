function spotsFor(A,job='all'){
 // Orathen's places. Positions are metres on the land: x runs west to east (0-138,240), z runs north to south (0-92,160).
 const list=[];
 const add=(group,name,go)=>list.push({name,group,go:()=>A.visitSpot?A.visitSpot(go):go()});
 const ground=(x,z)=>Math.max(A.groundY(x,z),A.waterY(x,z));
 // Stand at a, h metres up, and look at b. aim lifts the point looked at above the ground.
 const look=(group,name,a,b,h,aim=0,fov=0)=>add(group,name,()=>{
   const dx=b[0]-a[0],dz=b[1]-a[1],eye=ground(...a)+h;
   A.view(a[0],a[1],h,Math.atan2(ground(...b)+aim-eye,Math.hypot(dx,dz)),Math.atan2(-dx,-dz));
   if(fov)A.fieldOfView(fov)
 });
 const go=(group,name,p,h,pitch,yaw)=>add(group,name,()=>A.view(p[0],p[1],h,pitch,yaw));
 const pine=[43220,41340],wood=[75580,58700],meadow=[82420,74100],field=[59140,41620],fen=[67100,81220],beach=[97140,80020],dunes=[93340,26900],crag=[35620,44140],snow=[58340,21020],bank=[67060,58220];

 add('Views','Orathen · whole land',()=>A.overview());
 add('Views','Dive to the Great Lake',()=>A.dive());
 look('Regions','Frosthorn',[37500,34500],[43500,26000],2600,0);
 look('Regions','Skywater',[66500,30000],[65000,22000],2300,0);
 look('Regions','The Great Lake',[61000,47500],[62500,38000],3600,0);
 look('Regions','The Crater Lake',[105500,34000],[105000,25000],3800,0);
 look('Regions','Ember Rift',[90000,42000],[96500,34500],2700,0);
 look('Regions','Briar Coast',[33000,57500],[23000,67500],4200,0);
 look('Regions','Reedsea',[74500,63500],[73500,75500],4200,0);
 look('Regions','Jade Reach',[105500,67500],[99500,56500],3400,0);
 look('Regions','The Aras reaches the marsh',[74600,69000],[74000,73500],900,0);

 go('Wilds','Beneath the canopy',wood,1.7,.06,-2.6);
 go('Wilds','Pine undergrowth',pine,1.6,.03,.47);
 go('Wilds','Meadow in bloom',meadow,1.2,-.16,-2);
 go('Wilds','Gold fields',field,1.7,-.14,-.94);
 go('Wilds','River bank',bank,2.2,-.12,.6);
 go('Wilds','Through the reeds',fen,1.7,-.12,.58);
 go('Wilds','Shore of the southern gulf',beach,3,-.12,0.26);
 go('Wilds','Desert floor',dunes,1.7,-.1,-2.2);
 go('Wilds','Above the western crags',crag,1100,-.42,6.02);
 go('Wilds','The high snowfields',snow,60,-.2,2.34);

 // The engine surveys the falls itself at load. Take the biggest ones, well apart, seen from downstream.
 const falls=[];
 for(const c of [...(A.use('water')?.drops||[])].sort((a,b)=>(b.top-b.bottom)*b.width-(a.top-a.bottom)*a.width)){
   if(falls.length>=8)break;
   if(falls.every(o=>Math.hypot(o.x-c.x,o.z-c.z)>6000))falls.push(c)
 }
 const side=c=>c.z<30720?(c.x<46080?'Frosthorn':c.x<92160?'Skywater':'Ember Rift'):c.z<61440?(c.x<46080?'Western vales':c.x<88000?'The heartland':'Eastern hills'):(c.x<46080?'Briar Coast':c.x<92160?'Reedsea':'Jade Reach');
 const seen={};
 A.whitewaterViews=falls.map(c=>{
   const n=side(c);seen[n]=(seen[n]||0)+1;
   return [n+' falls'+(seen[n]>1?' '+seen[n]:''),Math.round(c.top-c.bottom)+' m drop',[c.x+150*c.dx,c.z+150*c.dz,38,-.09,Math.atan2(c.dx,c.dz)]]
 });
 for(const [name,note,pose] of A.whitewaterViews)add('Waterfalls',name+' · '+note,()=>{A.view(...pose);A.fieldOfView(60)});

 A.belowViews=[
   ['Under the Aras','Look along the river bed',[70580,63900,.8,-.05,0]],
   ['Under the Great Lake','From the shallows',[62300,38200,.9,-.1,.4]],
   ['The kelp shore','Fish and sunlit sand',[27700,22180,1,-.06,-.2]]
 ];
 A.openWaterView=([x,z,depth,pitch,yaw])=>{
   const floor=A.groundY(x,z),level=A.waterY(x,z);
   A.diveAt(x,z,Math.max(.04,level-floor-depth),pitch,yaw);A.fieldOfView(60)
 };
 for(const [name,,pose] of A.belowViews)add('Under water',name,()=>A.openWaterView(pose));
 return list;
}
