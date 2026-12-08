import asyncio
from playwright.async_api import async_playwright
import os
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
NATS=['english','french','german','spanish','greek','arab','egypt']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        pg=await (await b.new_context(viewport={'width':402,'height':500},device_scale_factor=2)).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(BASE+'index.html'); await pg.wait_for_timeout(800)
        await pg.click('#soloBtn'); await pg.wait_for_timeout(200); await pg.click('#lobStart'); await pg.wait_for_timeout(2000)
        await pg.evaluate("""()=>{const b=BASES()[ME]; for(let r=0;r<6;r++){for(let a=0;a<12;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){exec(ME,{t:'deploy',tx:sp.tx,ty:sp.ty}); placing=null; break;}} if(!tcPend[ME]) break;} cdT=0;}""")
        await pg.wait_for_timeout(1500)
        await pg.evaluate("""()=>{const tc=E.find(e=>e.kind==='tc'&&e.team===ME); const x0=tc.x+4,y0=tc.y+4; window._U=[];
          ['villager','soldier','archer','cavalry'].forEach((k,i)=>{for(let j=0;j<3;j++){const u=mk({kind:k,team:ME,x:x0+i*1.3,y:y0+j*1.6}); _U.push(u);}});
          camTo(x0+2,y0+1.5);}""")
        for n in NATS:
            await pg.evaluate("(n)=>{PL[ME].nat=n; _U.forEach((u,i)=>{if(i%3===1){u.cmd={type:'move',x:u.x+(i%2?3:-3),y:u.y+2}; u.path=null;}});}",n)
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=os.environ.get('OUT','/tmp')+f'/nat_{n}.png')
        print('hatalar',errs, await pg.evaluate("()=>Object.keys(BYUNIT)"))
        await b.close()
asyncio.run(main())
