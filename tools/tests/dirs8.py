import asyncio,os,sys
from playwright.async_api import async_playwright
DEP=open('/home/claude/ageofemojiesnations/tools/tests/aiwall.py').read().split('DEP="""')[1].split('"""')[0]
K=sys.argv[1].split(',');OUT=sys.argv[2];ANIM=sys.argv[3] if len(sys.argv)>3 else 'idle'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await (await b.new_context(viewport={'width':1300,'height':900},device_scale_factor=2)).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8766/index.html'); await pg.wait_for_timeout(800); await pg.click('#soloBtn'); await pg.wait_for_timeout(300)
    await pg.evaluate("()=>{LOBBY.slots[0].nat='ottoman';}"); await pg.click('#lobStart'); await pg.wait_for_timeout(1500); await pg.evaluate(DEP); await pg.wait_for_timeout(7000)
    await pg.evaluate("""(K)=>{const v=E.find(e=>e.kind==='villager'&&e.team===ME); const X=v.x+1,Y=v.y+2; for(const e of E) if(Math.hypot(e.x-X-6,e.y-Y-3)<9&&!isB(e)) e.dead=true;
      K.forEach((k,j)=>{for(let d=0;d<8;d++){const u=mk({kind:k,team:ME,x:X+d*1.5,y:Y+j*1.9}); u.npU=1e15; u.cmd={type:'hold'}; u._sd=d; u._psx=undefined;}}); Z=1.9; camTo(X+6,Y+2.2*(K.length-1)/2); }""",K)
    await pg.wait_for_timeout(2500); await pg.screenshot(path=OUT)
    print(errs[:3]); await b.close()
asyncio.run(main())
