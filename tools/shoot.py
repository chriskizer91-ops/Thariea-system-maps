"""Open a built land file in headless Chrome (phone-sized, 412 x 860), count waterfalls, and photograph
the overview plus the biggest waterfalls from downstream looking back up.
Usage: python3 shoot.py <built.html> <outdir>
Needs: pip install playwright, and Chrome at /usr/bin/google-chrome. Frame rate in this browser is meaningless.
Camera note: AETHER.view(x, z, heightAboveGround, pitch, yaw) puts the camera AT (x, z) and looks along yaw.
To see a waterfall, stand ~170 m downstream (x + 170*dx, z + 170*dz) and look back with yaw = atan2(dx, dz)."""
import asyncio,sys,math,json
from playwright.async_api import async_playwright
path,out=sys.argv[1:3]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':412,'height':860})
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:200]))
    await pg.goto('file://'+path,timeout=180000)
    await pg.wait_for_function('window.AETHER&&AETHER.ready&&AETHER.spots&&AETHER.spots.length',timeout=300000)
    await pg.wait_for_timeout(4000)
    count=await pg.evaluate("()=>AETHER.falls.count")
    top=await pg.evaluate("()=>AETHER.use('water').drops.map(c=>({x:c.x,z:c.z,dx:c.dx,dz:c.dz,H:c.top-c.bottom,w:c.width})).sort((a,b)=>b.H*b.w-a.H*a.w).slice(0,3)")
    poses=[[round(c['x']+170*c['dx'],1),round(c['z']+170*c['dz'],1),45,-.08,round(math.atan2(c['dx'],c['dz']),3)] for c in top]
    print('waterfalls',count); json.dump(poses,open(out+'/waterfall-poses.json','w'))
    views=[('overview',"AETHER.spots.find(s=>/60 km/.test(s.name)).go()")]
    views+=[(f'fall{i}',"AETHER.view(%f,%f,%f,%f,%f);AETHER.fieldOfView(60)"%tuple(ps)) for i,ps in enumerate(poses)]
    for n,js in views:
      await pg.evaluate("()=>{"+js+"}"); await pg.wait_for_timeout(20000)
      await pg.screenshot(path=f'{out}/shot-{n}.png'); print('shot',n)
    print('page errors',errs[:3]); await b.close()
asyncio.run(main())
