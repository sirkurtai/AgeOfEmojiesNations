# Sunucu aktarması (MQTT) testi: kurucu + 2 misafir yalnız aktarma üzerinden; lobi, oyun başlangıcı, snap akışı, misafir yenileyip dönme
import asyncio, os
from playwright.async_api import async_playwright
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
URL=BASE+'index.html?net=mq&mqb=ws://127.0.0.1:9001/mqtt,ws://127.0.0.1:9002/mqtt'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        P=[]; errs=[]
        for i in range(3):
            ctx=await b.new_context(viewport={'width':402,'height':800}); pg=await ctx.new_page(); pg.on('pageerror',lambda e,i=i:errs.append(f'{i}: {e}')); await pg.goto(URL); P.append(pg)
        H=P[0]; await H.click('#mpBtn'); await H.click('#mpHost'); await H.click('#hostBtn'); await H.wait_for_timeout(800); code=await H.evaluate('ROOMCODE')
        for i,G in enumerate(P[1:]): await G.click('#mpBtn'); await G.click('#mpCode'); await G.evaluate(f"joinRoom('{code}','m{i}q')")
        await H.wait_for_timeout(2500)
        print('lobide misafir',await H.evaluate("LOBBY.slots.filter(s=>s.type==='guest').length"))
        await H.evaluate("()=>{LOBBY.slots.forEach((s,i)=>{s.team=i;s.col=i;}); broadcastLobby(); showLobby();}")
        await H.select_option('#gSize','XL'); await H.wait_for_timeout(300); await H.click('#lobStart'); await H.wait_for_timeout(5000)
        print('başladı',[await pg.evaluate('started') for pg in P])
        print('son snap ms',[await G.evaluate('Math.round(performance.now()-lastSnapAt)') for G in P[1:]])
        G=P[1]; await G.evaluate("hostConn.send({type:'cmd',c:{t:'noop'}})")
        G2=P[2]; await G2.reload(); await G2.wait_for_timeout(1000); await G2.click('#resumeBtn'); await G2.wait_for_timeout(5000)
        print('yenileyen döndü',await G2.evaluate('started'), await G2.evaluate('Math.round(performance.now()-lastSnapAt)'))
        print('hatalar',errs[:5]); await b.close()
asyncio.run(main())
