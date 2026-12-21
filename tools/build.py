"""Build a playable single .html land from the Tidemark engine file and two engine pictures.
Usage: python3 build.py <Aethermoor-Tidemark.html> <engine-height.png> <engine-kinds.png> <out.html> "<page title>" [corner name]
Swaps the two embedded map pictures and removes Aethermoor-only places (towns, castles, altars, two ages)."""
import sys,re,base64
eng,hp,kp,outp,title=sys.argv[1:6]; label=sys.argv[6] if len(sys.argv)>6 else 'Thariea'
s=open(eng,encoding='utf-8',errors='replace').read()
hb=base64.b64encode(open(hp,'rb').read()).decode(); kb=base64.b64encode(open(kp,'rb').read()).decode()
m=list(re.finditer(r"decode\('(iVBORw0KGgo[A-Za-z0-9+/=]+)'\)",s)); assert len(m)==2
a,b=m[0].span(1),m[1].span(1); s=s[:a[0]]+hb+s[a[1]:b[0]]+kb+s[b[1]:]
drop=['// places.js','// Coven: made again','// buildings.js','"aethermoor-building-layers"','Coven of the Moon Faire — the original indexed','The map-only settlements','The walking paintings supply','Sightlines are specified']
out=[];last=0;n=0
for mm in re.finditer(r'<script[^>]*>.*?</script>',s,re.S):
    t=mm.group(0); body=t[t.find('>')+1:t.find('>')+300]
    if any(d in body for d in drop) or body.lstrip().startswith('(window.AETHER_PARTS=window.AETHER_PARTS||[]).push(function twoAges'):
        out.append(s[last:mm.start()]); last=mm.end(); n+=1
out.append(s[last:]); s=''.join(out)
s=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',s,count=1).replace('Following the light to Aethermoor…','Following the light to a new shore…')
fix="<script>(function(){function f(){var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;while(n=w.nextNode()){if(n.nodeValue.trim()==='Aethermoor')n.nodeValue=n.nodeValue.replace('Aethermoor',%r);}}f();setInterval(f,1500);})();</script>"%label
s=s.replace('</body>',fix+'</body>',1) if '</body>' in s else s+fix
open(outp,'w',encoding='utf-8').write(s); print('dropped',n,'scripts; size',len(s))
