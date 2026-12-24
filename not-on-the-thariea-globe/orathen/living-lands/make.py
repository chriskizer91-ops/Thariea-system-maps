"""python3 make.py base.html out.html kit.js:id:job:fn:scene ..."""
import sys,re
s=open(sys.argv[1],encoding='utf-8').read(); out=sys.argv[2]
def rep(a,b,n=1):
    global s
    k=s.count(a)
    if k!=n: raise SystemExit(f'expected {n} found {k}: {a[:90]}')
    s=s.replace(a,b)
k=s.count("A.use('settlements')?.clear(x,z)"); s=s.replace("A.use('settlements')?.clear(x,z)","A.cleared(x,z)"); print('clearings respected in',k,'places')
rep("if(village?.clearTrees?.(x,z)??village?.clear(x,z))return null;","if(A.cleared(x,z))return null;")
rep("slots=272;","slots=430;")
rep("(g.index?.count??g.attributes.position.count)-g.drawRange.start","(g.index?.count??g.attributes.position?.count??0)-g.drawRange.start")
# distant flowers were drawn from 32-dot pictures: use 96 dots
rep("  const side=32,cols=16,rows=24,","  const side=96,half=side/2,cols=16,rows=24,")
rep("V[j]=15.5+16*(x*cy-z*sy);V[j+1]=15.5+16*(y*ct-v*st);","V[j]=half-.5+half*(x*cy-z*sy);V[j+1]=half-.5+half*(y*ct-v*st);")
rep("x1=min(31,floor(x+max(0,u,p)));\n     const y0=max(0,Math.ceil(y+min(0,v,q))),y1=min(31,","x1=min(side-1,floor(x+max(0,u,p)));\n     const y0=max(0,Math.ceil(y+min(0,v,q))),y1=min(side-1,")
rep("const nx=(v*ez-dz*q)*16,ny=(dz*p-u*ez)*16;","const nx=(v*ez-dz*q)*half,ny=(dz*p-u*ez)*half;")
rep("clamp(log2(16./max(.1,pixels)),0.,2.55)","clamp(log2(48./max(.1,pixels)),0.,4.13)")
# the painted flower cards: twice as sharp, foxgloves and bluebells as hanging bells, daisies with separate petals
rep("const canvas=document.createElement('canvas');canvas.width=1024;canvas.height=1280;\n   const g=canvas.getContext('2d'),r=A.rng(59103);","const canvas=document.createElement('canvas');canvas.width=2048;canvas.height=2560;\n    const g=canvas.getContext('2d'),r=A.rng(59103);g.scale(2,2);\n    const mixed=(h,t,k)=>{const f=q=>[(q>>16)&255,(q>>8)&255,q&255],a=f(parseInt(h.slice(1),16)),b=f(parseInt(t.slice(1),16));return '#'+a.map((v,i)=>Math.round(v+(b[i]-v)*k).toString(16).padStart(2,'0')).join('')};\n    const bell=(x,y,s,side,c)=>{g.save();g.translate(x,y);g.rotate(-side*.62);const q=g.createLinearGradient(0,0,0,12*s);q.addColorStop(0,mixed(c,'#5a2a6a',.12));q.addColorStop(.4,mixed(c,'#ffffff',.2));q.addColorStop(1,mixed(c,'#fff4fb',.68));g.fillStyle=q;g.beginPath();g.moveTo(-1.5*s,0);g.bezierCurveTo(-3.8*s,3*s,-3*s,8*s,-5*s,11.2*s);g.quadraticCurveTo(-2.4*s,13.2*s,0,11.9*s);g.quadraticCurveTo(2.6*s,13.4*s,5*s,11.2*s);g.bezierCurveTo(3*s,8*s,3.8*s,3*s,1.5*s,0);g.fill();g.fillStyle=mixed(c,'#2a0f33',.4);g.beginPath();g.ellipse(0,11.6*s,2.4*s,.8*s,0,0,circle);g.fill();g.restore()};")
rep("clamp(log2(max(dist*470./pixelFocus,.7)),.0,3.15)","clamp(log2(max(dist*940./pixelFocus,.7)),.0,4.15)")
rep("     }else if(kind===6||kind===16){\n","     }else if(kind===6||kind===16){\n       const fox=kind===16,rows=fox?10:5,c=col[kind];\n       for(let j=0;j<rows;j++){const t=j/(rows-1),y=(fox?9:13)+(fox?74:42)*Math.pow(t,1.12),s=(fox?.62+.72*t:.85+.35*t),ax=tx+(64-tx)*(y-18)/108;for(const e of fox&&t>.2?[-1,1]:[j%2?1:-1])bell(ax+e*(fox?1.6+2*t:2.2),y+(e>0?2.6:0),s,e,mixed(c,j%3?'#ffffff':'#a04fd0',j%3?.08*(j%3):.14))}\n     }else if(kind<0){\n")
rep("const a=n*circle/8;g.beginPath();g.ellipse(tx+8*cos(a),22+4*sin(a),9,3,.51*sin(2*a),0,circle);g.fill()","const a=n*circle/8+.2;g.fillStyle=mixed(col[kind],'#8a6a78',.1+.22*(sin(a)<0)+.07*(n%2));g.save();g.translate(tx+9*cos(a),22+5*sin(a));g.scale(1,.58);g.rotate(a);g.beginPath();g.ellipse(0,0,8.4,2.9,0,0,circle);g.fill();g.restore()")
# big boulders: keep their whole width out of the scenes, and stop stretching the stone pattern over them
rep("const radius=level===2?5+10*rand()**2:level===3?.5+2.5*rand()**2:level===4?.05+.45*rand()**3:.009+.036*rand()**3;","const radius=level===2?5+10*rand()**2:level===3?.5+2.5*rand()**2:level===4?.05+.45*rand()**3:.009+.036*rand()**3;if(level<4&&A.clearedWide?.(x,z,radius))return;")
rep("let ax,az,begin=0,kind='litter';","let ax,az,begin=0,kind='litter',grit=1;")
rep("pin();ax=x;az=z;kind=tag;","pin();ax=x;az=z;kind=tag;grit=tag==='rock'?max(1,r/1.1):1;")
rep("L[i]=x;L[i+1]=y;L[i+2]=z;\n   i=nv*4;C[i]=min(255,(color>>16)*bright)","L[i]=x*grit;L[i+1]=y*grit;L[i+2]=z*grit;\n   i=nv*4;C[i]=min(255,(color>>16)*bright)")
rep("add('Waterfalls',name","add('Falls',name")
# the old crag boulders: out of the scenes, no square lichen, no green flaps
rep("if(id===undefined||die>density*c||places?.clear(x,z))continue;","if(id===undefined||die>density*c||places?.clear(x,z)||r>.42&&(id<8||id===15)&&A.clearedWide?.(x,z,.78*r))continue;")
rep("vec3 stone=texture2D(hRock,p*.42).rgb;\n        vec3 bevel","p+=.13*sin(p.yx*vec2(7.1,8.3)+2.*sin(p*3.1))+.045*sin(p.yx*vec2(29.,23.)+p*11.);\n        vec3 stone=.45*texture2D(hRock,p*.42).rgb+.55*texture2D(hRock,p.yx*1.31+.37).rgb;\n        vec3 bevel")
rep("vec4 f=texture2D(hPatina,p*.95);\n          float moss=","vec4 f=.42*texture2D(hPatina,p*.95)+.33*texture2D(hPatina,p.yx*2.3+.31)+.25*texture2D(hPatina,p*5.1);f=clamp(.5+(f-.5)*1.7,0.,1.);\n          float moss=")
rep("if(l>1)for(let i=0;i<12;i++)sphere(go(O,i*2.4,.38,.14+.047*cos(i)),.136,.092,.133,0x848345,9,0,5,8,.23);break}","break}")
# leafy crowns: real leaves instead of soft ovals, twice as sharp
rep(open('crown_old.txt',encoding='utf-8').read(),open('crown_new.txt',encoding='utf-8').read())
# flat fern pictures are 192 dots tall: melt them away before the dots show
rep('    op=1.-veil;\n    gl_Position=projectionMatrix*v;','    op=1.-veil;\n    if(shrub>.5||kind>6.5)op*=1.-smoothstep(230.,430.,1.37*pixels);\n    gl_Position=projectionMatrix*v;')
m="\n// Aethermoor · smaller landforms between the survey points."
i=s.index(m); i=s.rindex('<script',0,i)
kits=''
for a in sys.argv[3:]:
    if a.endswith('.html'): kits+=open(a,encoding='utf-8').read().strip()+'\n'; continue
    f,id_,job,fn,scene=a.split(':'); extra=',extra:true' if id_.startswith('example') else ''; body=open(f,encoding='utf-8').read()
    kits+=f'<script data-kit="{id_}">\n(window.ORATHEN_KITS=window.ORATHEN_KITS||[]).push({{id:"{id_}",job:{job},scene:{scene}{extra},make:(function(){{\n{body}\nreturn {fn};\n}})()}});\n</script>\n'
rep("go('Wilds','Pine undergrowth',pine,1.6,.03,.47);","go('Wilds','Pine undergrowth',pine,1.6,.03,.47);\n const by=(name,id,x,z,back,h,pitch,scene,side=.9,tab='Wilds')=>add(tab,name,()=>{const s=A.gardens?.find(id,x,z,scene);if(!s)return A.view(x,z,h,pitch,0);const c=Math.cos(s.turn),d=Math.sin(s.turn);A.view(s.x+back*d-side*c,s.z+back*c+side*d,h,pitch,s.turn);A.fieldOfView(60)});\n by('The fallen giant','pine-giant',43159.3,41207.6,5.2,1.5,-.18);by('The ant hill in the gap','pine-gap',43137.3,41062.8,4.7,1.4,-.15);\n go('Wilds','Between the old pines',[43220,41340],1.6,-.12,2.6);\n for(const k of window.ORATHEN_KITS||[])for(const q of k.stops||[])by(({leafy:'Leafy wood',meadow:'Meadow',crag:'Crag',desert:'Desert',fen:'Fen',fields:'Fields',snow:'Snow',shore:'Shore',mesa:'Mesa',pine:'Pine wood'}[k.id]||k.id)+' · '+q.name,k.id,q.x,q.z,q.back??5.35,q.eye??1.6,q.pitch??-.09,q.scene,q.side??0,'Scenes');")
i=s.index(m); i=s.rindex('<script',0,i)
s=s[:i]+'<!-- ORATHEN KITS START HERE. Add each new kit as its own script, right after this line. -->\n'+kits+'<script>'+open('gardens.js',encoding='utf-8').read()+'</script>\n'+s[i:]
open(out,'w',encoding='utf-8').write(s); print(out,round(len(s)/1e6,1),'MB')
