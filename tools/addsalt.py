"""Embed a salt layer in a built land file. Games read it with AETHER.salt(x, z) -> 0 fresh .. 1 sea.
Usage: python3 addsalt.py <built.html> <engine-salt.png>"""
import sys,base64
p,sp=sys.argv[1:3]; s=open(p,encoding='utf-8').read()
b=base64.b64encode(open(sp,'rb').read()).decode()
js="""<script>
// Brackish water layer (from Astra's salt map): 0 = fresh, 1 = sea. One value per 40 m cell, 1152 x 768.
// Use AETHER.salt(x,z) in world metres. For vegetation, fish, water look and drinking water later.
(function(){
 var img=new Image();
 var ready=new Promise(function(done){img.onload=function(){
   var c=document.createElement('canvas');c.width=1152;c.height=768;var g=c.getContext('2d');g.drawImage(img,0,0);
   var px=g.getImageData(0,0,1152,768).data,data=new Uint8Array(1152*768);
   for(var i=0;i<data.length;i++)data[i]=px[i*4];
   done(data)}});
 img.src='data:image/png;base64,%s';
 function attach(){
   if(!window.AETHER){setTimeout(attach,200);return}
   AETHER.saltReady=ready.then(function(data){
     AETHER.saltMap={data:data,width:1152,height:768,cell:40};
     AETHER.salt=function(x,z){
       var a=Math.max(0,Math.min(1150.999,x/40-.5)),b=Math.max(0,Math.min(766.999,z/40-.5)),i=(a|0)+(b|0)*1152;a-=a|0;b-=b|0;
       return ((1-b)*((1-a)*data[i]+a*data[i+1])+b*((1-a)*data[i+1152]+a*data[i+1153]))/255};
     return AETHER.saltMap});
 }
 attach();
})();
</script>"""%b
s=s.replace('</body>',js+'</body>',1) if '</body>' in s else s+js
open(p,'w',encoding='utf-8').write(s); print('salt layer added',len(b))
