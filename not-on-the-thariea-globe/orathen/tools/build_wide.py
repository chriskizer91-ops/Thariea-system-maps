"""Wide-map build: take a land file made by tools/build.py and let the Tidemark engine hold a bigger map.
Usage: python3 build_wide.py <built.html> <land.json> <out.html>
land.json: {"w","h" squares of 40 m, both multiples of 64; "fen":[x0,x1,z0,z1]; "name","world","size","spots" file, "dive":[x,z], "snowline_z"}
Every replacement is counted, so an engine update that moves something stops the build instead of breaking quietly."""
import sys,re,json
src,cfg,out=sys.argv[1:4]; s=open(src,encoding='utf-8').read(); c=json.load(open(cfg))
w,h=c['w'],c['h']; W,D=w*40,h*40; f=W/46080
def rep(a,b,n=1):
    global s
    k=s.count(a)
    if k!=n: raise SystemExit(f'expected {n} found {k}: {a[:90]}')
    s=s.replace(a,b)
def rx(a,b,n):
    global s
    s,k=re.subn(a,b,s)
    if k!=n: raise SystemExit(f'expected {n} found {k}: {a[:90]}')
# --- size of the world
rep("const W=46080,D=30720,w=1152,h=768,",f"const W={W},D={D},w={w},h={h},")
rep("T=THREE,W=1152,D=768,H=A.textures",f"T=THREE,W={w},D={h},H=A.textures")
rep("vec2(46080.,30720.)",f"vec2({W}.,{D}.)",7)
rx(r"\*1152(?=\])",f"*{w}",7)
rx(r"\b1152\*\(z/40\|0\)",f"{w}*(z/40|0)",2)
rep("vec2(1152.,768.)",f"vec2({w}.,{h}.)",5)
rep("144+2*pad:side,nz=j===21?96+2*pad",f"{w//16}+2*pad:side,nz=j===22?{h//16}+2*pad")
rep("x<46080;x+=10",f"x<{W};x+=10"); rep("z<30720;z+=10",f"z<{D};z+=10")
rep("t.x<46080&&t.z<30720",f"t.x<{W}&&t.z<{D}")
rep("min(46080/size-1",f"min({W}/size-1"); rep("min(30720/size-1",f"min({D}/size-1")
rep("min(6143,tz+span)",f"min({D//5-1},tz+span)"); rep("min(9215,tx+span)",f"min({W//5-1},tx+span)"); rep("X+Z*9216",f"X+Z*{W//5}")
rx(r"\*144\)",f"*{w//8})",6)
rep("j<=min(307,floor((p.z+span)/100))",f"j<=min({D//100},floor((p.z+span)/100))"); rep("i<=min(460,floor((p.x+span)/100))",f"i<=min({W//100},floor((p.x+span)/100))"); rep("const id=i+j*512;\n","const id=i+j*4096;\n")  # the mid-distance forest, in 100 m blocks
rep("if(x<0||z<0||x>=480||z>=320)continue;",f"if(x<0||z<0||x>={W//96}||z>={D//96})continue;"); rep("const key=z*480+x;let e=pages.get(key);",f"const key=z*{W//96}+x;let e=pages.get(key);")  # small life along the water, in 96 m pages
# --- the outermost ground ring: one more step (640 m), so a big land costs few extra triangles
a=s.index("function clipmap(T,A){"); b=s.index("function streamer(T,A,parts){"); g=s[a:b]
assert g.count("320*2**(j-21)")==1
g=g.replace("320*2**(j-21)","@@"); g,k=re.subn(r"\b21\b","22",g); print('ring edits',k)
g=g.replace("@@","320*2**(j-21)").replace("for(let j=20;j>=0;j--)","for(let j=21;j>=0;j--)").replace(",0,14);",",0,15);")
s=s[:a]+g+s[b:]
# --- tile numbers that would collide on a wider world
rep("const key=i+j*8192, a=","const key=i+j*32768, a="); rep("const k=i+j*8192;","const k=i+j*32768;"); rep("inTown.add(a+b*8192)","inTown.add(a+b*32768)")
rep("inTown.has(ix+iz*8192)","inTown.has(ix+iz*32768)"); rep("places.get(i+8192*j)","places.get(i+32768*j)")
rep("const key=x+z*5000;","const key=x+z*200000;")
rep("const key=i+j*16384;","const key=i+j*1048576;"); rep("i=k%16384,j=(k-i)/16384","i=k%1048576,j=(k-i)/1048576")
rep("(i+j*65536)*8+id","(i+j*1048576)*8+id"); rep("gx*65536+gz","gx*1048576+gz"); rep("lv*4194304+i*2048+j","lv*268435456+i*8192+j")
# --- seeing the whole land from above
rep("min=.0001,max=60000",f"min=.0001,max={round(60000*f)}")
rep("view(W/2,D/2+11920,60000,-1.375,0);p.y=60000",f"view(W/2,D/2+{round(11920*f)},{round(52000*f)},-1.375,0);p.y={round(52000*f)}")
rep("1/(1190+height*(3.1+sky*5))","1/(1190+height*(7.5+sky*3))")  # thinner haze when high up, unchanged on the ground
rep("Math.min(210000,13200+height*5)",f"Math.min({round(210000*f)},13200+height*5)")
rep("PlaneGeometry(520000,520000)",f"PlaneGeometry({round(520000*f)},{round(520000*f)})"); rep("288000*Math.pow(a/42,58)",f"{round(288000*f)}*Math.pow(a/42,58)")
rep(".000024*(cameraPosition.xz-vec2(15400.,14900.))",f"{.000024/f:.7f}*(cameraPosition.xz-vec2({W/3:.0f}.,{D/2:.0f}.))",2)
rep("glide(13480,18430,35,-.58,23,4.5)","glide(%d,%d,%d,%s,24,4.5,%s)"%tuple(c['dive']))
# --- the in-game map page
rep("ctx.putImageData(art,0,0); A.mapCanvas=map;","ctx.putImageData(art,0,0);{const small=document.createElement('canvas');small.width=1152;small.height=768;const q=small.getContext('2d');q.imageSmoothingQuality='high';q.drawImage(map,0,0,1152,768);map.width=map.height=1;A.mapCanvas=small}")
rep("g.arc(x/40,z/40,6",f"g.arc(x/{40*f:g},z/{40*f:g},6"); rep("g.translate(p.x/40,p.z/40)",f"g.translate(p.x/{40*f:g},p.z/{40*f:g})")
rep("r.width*46080,(e.clientY-r.top)/r.height*30720",f"r.width*{W},(e.clientY-r.top)/r.height*{D}")
rep("46 × 31 km",c['size']); rep("<small>Two Ages</small><h2>Aethermoor</h2>",f"<small>{c['world']}</small><h2>{c['name']}</h2>")
# --- the big marsh: the engine's fen water works inside one box, so put it on this land's delta
x0,x1,z0,z1=c['fen']
for o,n,k in (('15180',x0,10),('30110',x1,10),('21350',z0,10),('29030',z1,10)): rx(r"(?<![\d.])%s(?!\d)"%o,str(n),k+c.get('fen_extra',0))
rep("x<14500||z<21000||x>31000||z>30000",f"x<{x0-680}||z<{z0-350}||x>{x1+890}||z>{z1+970}")
rep("Math.min(x-15050,30240-x,z-21220,29160-z)",f"Math.min(x-{x0-130},{x1+130}-x,z-{z0-130},{z1+130}-z)")
rep("eye.x<14800||eye.x>30500||eye.z<21100||eye.z>29400",f"eye.x<{x0-380}||eye.x>{x1+390}||eye.z<{z0-250}||eye.z>{z1+370}")
rep("x>370&&x<760&&z>524&&z<735",f"x>{x0//40-9}&&x<{x1//40+7}&&z>{z0//40-9}&&z<{z1//40+9}")
# --- things that only made sense on Aethermoor
rx(r"sites=\[\[8231,777\].*?\]\];","sites=[];",1); rep("\n   stair();","\n   ")
rep("if(broad&&x0+size<20600&&z0>7500)return;",""); rep("if(dx>131||dz>126)return 1;","return 1;")
rep("sat(2.-world.z/8000.)",f"sat(2.-world.z/{c['snowline_z']}.)")
rep("arid=c.x>29800&&c.z>11530?1:.04","arid=[[500,0],[-500,0],[0,500],[0,-500]].some(([u,v])=>{const q=A.kindAt(c.x+u,c.z+v);return q===9||q===10})?1:.04")
a=s.index("const lanes=[\n"); b=s.index("\n ];",a); s=s[:a]+"const lanes=["+s[b+2:]
rep('<div class="full" id="aeRecord">','<div class="full" id="aeRecord" style="display:none">')
rep('<canvas id="aether" aria-label="Aethermoor">',f'<canvas id="aether" aria-label="{c["name"]}">'); rep("Unable to start Aethermoor.",f"Unable to start {c['name']}."); rep("Following the light to a new shore…",f"Following the light to {c['name']}…",s.count("Following the light to a new shore…"))
rep('Walk test and Zoom test record stills and frame counts. Save the ZIP when the run finishes. ','')
# --- memory: a phone should not keep two copies of the big ground texture, nor whole-map work arrays
rep("const raw=new Uint8Array(N*28)","let raw=new Uint8Array(N*28)")
rep("grid.magFilter=grid.minFilter=THREE.LinearFilter;grid.needsUpdate=true;","grid.magFilter=grid.minFilter=THREE.LinearFilter;grid.needsUpdate=true;\n   grid.onUpdate=()=>{raw=null;grid.image.data=null;grid.onUpdate=null};")
rep("""     const i=a|0,j=b|0,u=curve(a-i),v=curve(b-j),start=(i+j*W)*4;
     let total=0;
     for(let k=1;k<=12;k++){
       const l=start+bank[k],r=l+4*W;
       out[k]=((raw[l]*(1-u)+raw[l+4]*u)*(1-v)+(raw[r]*(1-u)+raw[r+4]*u)*v)/255;
       total+=out[k]
     }
     out[0]=Math.max(0,1-total);return out""","""     // Same tent weights as the texture, worked out on the spot from the kinds.
     const i=a|0,j=b|0,u=curve(a-i),v=curve(b-j);
     out.fill(0);
     for(let q=0;q<4;q++){
       const f=(q&1?u:1-u)*(q>1?v:1-v)/255,ci=i+(q&1),cj=j+(q>>1);
       for(let y=-1;y<2;y++)for(let x=-1;x<2;x++){
         const id=ids[Math.max(0,Math.min(H-1,cj+y))*W+Math.max(0,Math.min(W-1,ci+x))];
         out[id]+=f*(x&&y?4:x||y?24:143)
       }
     }
     return out""")
rep("const lake=new Float32Array(W*D),todo=new Int32Array(W*D);","let lake=new Float32Array(W*D),todo=new Int32Array(W*D);")
rep("const hk=new Float64Array(N+8),hi=new Int32Array(N+8);","let wetCount=64;for(let i=0;i<N;i++)if(wetAt(i))wetCount+=2;\n   const hk=new Float64Array(wetCount),hi=new Int32Array(wetCount);")
rep("const stillWater=net.final,downstream=net.down;","const stillWater=net.final,downstream=net.down;lake=todo=null;")
rep("p.y=Math.min(65000,p.y)",f"p.y=Math.min({round(65000*f)},p.y)")
F16="new (window.Float16Array||Float32Array)"
rep("fen=new Float32Array(count),mouth=new Float32Array(count)",f"fen={F16}(count),mouth={F16}(count)")
rep("const flowX=new Float32Array(N),flowZ=new Float32Array(N);",f"const flowX={F16}(N),flowZ={F16}(N);")
rep("running=new Float32Array(N);",f"running={F16}(N);")
rep("const stillWater=net.final,downstream=net.down;lake=todo=null;","const stillWater=net.final;let downstream=net.down;lake=todo=null;net.down=null;")
rep(" for(const c of outlets14){"," downstream=null;\n for(const c of outlets14){"); s=re.sub(r"(network:\{level:stillWater,tiers,pools,)downstream,",r"\1",s); 
# --- this land's own list of places
a=s.index("function spotsFor(A,job='all'){"); b=s.index("let launched=false;"); s=s[:a]+open(c['spots'],encoding='utf-8').read()+"\n"+s[b:]
open(out,'w',encoding='utf-8').write(s); print('wide build',out,round(len(s)/1e6,1),'MB; world',W,'x',D,'m')
