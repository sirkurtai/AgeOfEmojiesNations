# Oyuna geri dönme testi (2.02): tek oyunculu kayıt/devam; kurucu sayfası kapanıp açılınca oda aynı kodla sürer, misafir kendiliğinden döner
import asyncio, os
from playwright.async_api import async_playwright
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
MQ='index.html?net=mq&mqb=ws://127.0.0.1:9001/mqtt,ws://127.0.0.1:9002/mqtt'
DEP="""()=>{const b=BASES()[ME]; for(let r=0;r<8;r++){for(let a=0;a<16;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){exec(ME,{t:'deploy',tx:sp.tx,ty:sp.ty}); placing=null; return sp;}}} return null;}"""
SIM="()=>{for(let k=0;k<300;k++){gt+=0.05; update(0.05); for(let p=0;p<NP;p++) if(PL[p].kind==='ai') ai(0.05,p);}}"
ST="()=>({n:E.length,gt:Math.round(gt),r:JSON.stringify(res[ME]),tc:E.filter(e=>e.kind==='tc').length,started,mode:MODE})"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox']); errs=[]
        # 1) tek oyunculu
        ctx=await b.new_context(viewport={'width':402,'height':800}); pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append('tek: '+str(e)))
        await pg.goto(BASE+'index.html'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(500)
        await pg.click('#soloBtn'); await pg.wait_for_timeout(300); await pg.click('#lobStart'); await pg.wait_for_timeout(1200)
        await pg.evaluate(DEP); await pg.wait_for_timeout(4000); await pg.evaluate(SIM); await pg.evaluate('hostSave(true)'); a=await pg.evaluate(ST)
        await pg.reload(); await pg.wait_for_timeout(800)
        print('tek: düğme',await pg.evaluate("$('resumeBtn').style.display!=='none'&&$('resumeBtn').textContent"))
        await pg.click('#resumeBtn'); await pg.wait_for_timeout(1500); c=await pg.evaluate(ST)
        print('tek: önce',a); print('tek: sonra',c); print('tek: kaldığı yerden mi', c['gt']>=a['gt'] and c['gt']-a['gt']<=4 and a['tc']==c['tc'] and abs(a['n']-c['n'])<=3)
        await pg.evaluate(SIM); print('tek: devam ediyor mu (gt)', await pg.evaluate('Math.round(gt)'))
        await ctx.close()
        # 2) kurucu + misafir (sunucu aktarması)
        cH=await b.new_context(viewport={'width':402,'height':800}); cG=await b.new_context(viewport={'width':402,'height':800})
        H=await cH.new_page(); G=await cG.new_page(); H.on('pageerror',lambda e:errs.append('H: '+str(e))); G.on('pageerror',lambda e:errs.append('G: '+str(e)))
        for x in (H,G): await x.goto(BASE+MQ); await x.evaluate('localStorage.clear()'); await x.reload(); await x.wait_for_timeout(400)
        await H.click('#mpBtn'); await H.click('#mpHost'); await H.click('#hostBtn'); await H.wait_for_timeout(800); code=await H.evaluate('ROOMCODE')
        await G.click('#mpBtn'); await G.click('#mpCode'); await G.evaluate(f"joinRoom('{code}','gz1')"); await H.wait_for_timeout(2500)
        await H.evaluate("()=>{LOBBY.slots.forEach((s,i)=>{s.team=i;s.col=i;}); broadcastLobby(); showLobby();}"); await H.click('#lobStart'); await H.wait_for_timeout(2500)
        await H.evaluate(DEP); await G.evaluate("()=>{const b=BASES()[ME]; for(let r=0;r<8;r++) for(let a=0;a<16;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){act({t:'deploy',tx:sp.tx,ty:sp.ty}); placing=null; return;}}}")
        await H.wait_for_timeout(6000); await H.evaluate('hostSave(true)'); a=await H.evaluate(ST)
        print('çok: kurucu önce',a, 'misafir merkez',await G.evaluate("E.filter(e=>e.kind==='tc'&&e.team===ME).length"))
        await H.close(); await G.wait_for_timeout(9000)
        print('çok: kurucu yokken misafir son snap ms',await G.evaluate('Math.round(performance.now()-lastSnapAt)'))
        H=await cH.new_page(); H.on('pageerror',lambda e:errs.append('H2: '+str(e))); await H.goto(BASE+MQ); await H.wait_for_timeout(800)
        print('çok: kurucu düğme',await H.evaluate("$('resumeBtn').style.display!=='none'&&$('resumeBtn').textContent"))
        await H.click('#resumeBtn'); await H.wait_for_timeout(14000)
        c=await H.evaluate(ST); print('çok: kurucu sonra',c)
        print('çok: misafir döndü mü (son snap ms)',await G.evaluate('Math.round(performance.now()-lastSnapAt)'),'çevrimiçi',await H.evaluate("[...GUESTS.values()].map(g=>g.online)"))
        await G.evaluate("()=>{const v=E.find(e=>e.team===ME&&e.kind==='villager'); act({t:'move',ids:[v.id],x:v.x+2,y:v.y});}"); await H.wait_for_timeout(1500)
        print('hatalar',errs[:6]); await b.close()
asyncio.run(main())
