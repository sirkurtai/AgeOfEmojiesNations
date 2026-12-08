import asyncio
from playwright.async_api import async_playwright
import os
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
URL=BASE+'index.html?net=bc'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':402,'height':800}); P=[await ctx.new_page() for _ in range(3)]; errs=[]
        for i,pg in enumerate(P): pg.on('pageerror',lambda e,i=i:errs.append(f'{i}: {e}')); await pg.goto(URL)
        await P[0].evaluate('localStorage.clear()')
        H=P[0]; await H.click('#mpBtn'); await H.click('#mpHost'); await H.click('#hostBtn'); await H.wait_for_timeout(300); code=await H.evaluate('ROOMCODE')
        for i,G in enumerate(P[1:]): await G.click('#mpBtn'); await G.click('#mpCode'); await G.evaluate(f"joinRoom('{code}','t{i}z')"); await G.wait_for_timeout(300)
        await H.evaluate("()=>{LOBBY.slots.forEach((s,i)=>{s.team=i;s.col=i;}); broadcastLobby(); showLobby();}")
        await H.select_option('#gSize','L'); await H.wait_for_timeout(300); await H.click('#lobStart'); await H.wait_for_timeout(2500)
        print('başladı',[await pg.evaluate('started') for pg in P])
        G=P[1]; await G.evaluate('window.__bcOff=true'); await H.wait_for_timeout(5000)
        print('kopuk iken son snap',await G.evaluate('Math.round(performance.now()-lastSnapAt)'))
        await G.evaluate('window.__bcOff=false'); await H.wait_for_timeout(5000)
        print('dönünce son snap ms',await G.evaluate('Math.round(performance.now()-lastSnapAt)'),'TER',await G.evaluate('TER.length'))
        G2=P[2]; await G2.reload(); await G2.wait_for_timeout(800); await G2.click('#resumeBtn'); await G2.wait_for_timeout(4000)
        print('sayfa yenileyen geri geldi mi',await G2.evaluate('started'), await G2.evaluate("typeof lastSnapAt!=='undefined'?Math.round(performance.now()-lastSnapAt):-1"))
        print('hatalar',errs); await b.close()
asyncio.run(main())
