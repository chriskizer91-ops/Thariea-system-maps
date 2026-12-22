import re,json,base64,sys
s=open(sys.argv[1]).read()
i=s.index('const tiles=')+12
d,_=json.JSONDecoder().raw_decode(s[i:])
for t in d:
    print({k:v for k,v in t.items() if k!='data'})
    for j,n in enumerate(['relief.jpg','terrain.png','height.png']):
        open(f"tiles/{t['id']}-{n}",'wb').write(base64.b64decode(t['data'][j]))
i=s.index('<details>');print(s[i:s.index('</details>')])
print(s[s.index('const desc='):][:1500])
