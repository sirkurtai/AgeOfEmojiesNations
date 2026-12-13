# Açık oyunlar listesi (2.03): açık oda listede, gizli oda yok, parolalı oda 🔒; listeden katılma; oyun başlayınca listeden kalkma
import asyncio, os
from playwright.async_api import async_playwright
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
URL=BASE+'index.html?net=mq&mqb=ws://127.0.0.1:9001/mqtt,ws://127.0.0.1:9002/mqtt'
async def page(b,errs,tag):
    pg=await (await b.new_context(viewport={'width':402,'height':800})).new_page(); pg.on('pageerror',lambda e:errs.append(tag+': '+str(e))); await pg.goto(URL); await pg.wait_for_timeout(300); return pg
async def host(pg,hidden=False,pw=''):
    await pg.click('#mpBtn'); await pg.click('#mpHost')
    if hidden: await pg.evaluate("$('hostHidden').checked=true")
    if pw: await pg.fill('#hostPw',pw)
    await pg.click('#hostBtn'); await pg.wait_for_timeout(600); return await pg.evaluate('ROOMCODE')
async def lst(pg): return await pg.evaluate("[...$('lanList').children].map(x=>x.tagName==='BUTTON'?'  '+x.textContent:x.textContent)")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox']); errs=[]
        A=await page(b,errs,'A'); B=await page(b,errs,'B'); C=await page(b,errs,'C'); D=await page(b,errs,'D')
        for x in (A,D): await x.evaluate("lanKeyP=Promise.resolve('ag1')")   # A ile D aynı ağda
        ca=await host(A); cb=await host(B,hidden=True); cc=await host(C,pw='kedi'); print('kodlar açık/gizli/parolalı',ca,cb,cc)
        await D.click('#mpBtn'); await D.click('#mpLan'); await D.wait_for_timeout(4500)
        L=await lst(D); print('liste:'); [print('  ',x) for x in L]
        txt=' '.join(L); print('aynı ağ üstte',L[0].startswith('📶') and ca in L[1],'açık var',ca in txt,'gizli yok',cb not in txt,'parolalı 🔒',('🔒' in txt and cc in txt))
        await D.evaluate(f"[...$('lanList').querySelectorAll('button')].find(x=>x.textContent.includes('{ca}')).click()"); await D.wait_for_timeout(2500)
        print('listeden katıldı (kurucu lobide misafir)',await A.evaluate("LOBBY.slots.filter(s=>s.type==='guest').length"))
        await A.evaluate("()=>{LOBBY.slots.forEach((s,i)=>{s.team=i;s.col=i;}); broadcastLobby(); showLobby();}"); await A.click('#lobStart'); await A.wait_for_timeout(1500)
        E2=await page(b,errs,'E'); await E2.click('#mpBtn'); await E2.click('#mpLan'); await E2.wait_for_timeout(4500)
        t2=' '.join(await lst(E2)); print('başlayan oda listeden kalktı',ca not in t2,'parolalı hâlâ var',cc in t2)
        print('hatalar',errs[:5]); await b.close()
asyncio.run(main())
