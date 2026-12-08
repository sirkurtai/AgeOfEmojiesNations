import asyncio, time
from playwright.async_api import async_playwright
import os
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
URL=BASE+'index.html?net=bc'
DEP="""()=>{const b=BASES()[ME]; for(let r=0;r<8;r++){for(let a=0;a<16;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){const c={t:'deploy',tx:sp.tx,ty:sp.ty}; if(MODE==='guest') netSend({type:'cmd',c}); else exec(ME,c); placing=null; return sp;}}} return null;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':402,'height':800})
        P=[await ctx.new_page() for _ in range(8)]; errs=[]; warns=[]
        for i,pg in enumerate(P):
            pg.on('pageerror',lambda e,i=i:errs.append(f'{i}: {e}'))
            pg.on('console',lambda m,i=i:warns.append(f'{i}: {m.text}') if m.type in('warning','error') else None)
            await pg.goto(URL); await pg.evaluate('localStorage.clear()')
        H=P[0]
        await H.click('#mpBtn'); await H.click('#mpHost'); await H.click('#hostBtn'); await H.wait_for_timeout(300)
        code=await H.evaluate('window.ROOMCODE')
        for i,G in enumerate(P[1:]):
            await G.click('#mpBtn'); await G.click('#mpCode'); await G.evaluate(f"joinRoom('{code}','tok{i}x')"); await G.wait_for_timeout(300)
        await H.wait_for_timeout(500)
        print('lobi:',await H.evaluate("LOBBY.slots.map(s=>s.type).join(',')"))
        # her slot farklı takım ve millet
        await H.evaluate("""()=>{const N=['ottoman','english','french','german','spanish','greek','arab','egypt']; LOBBY.slots.forEach((s,i)=>{s.team=i; s.col=i; s.nat=N[i];}); broadcastLobby(); showLobby();}""")
        await H.select_option('#gSize','XL'); await H.wait_for_timeout(400)
        print('düğme:',await H.inner_text('#lobStart'))
        await H.click('#lobStart'); await H.wait_for_timeout(3000)
        print('init boyu:',await H.evaluate("JSON.stringify(initMsg(1)).length"))
        st=[await pg.evaluate("started") for pg in P]; print('oyuna girenler:',st)
        for pg in P: print(' ME',await pg.evaluate('ME'),'nat',await pg.evaluate('natOf(ME)'),'TERok',await pg.evaluate('TER&&TER.length'))
        for pg in P: await pg.evaluate(DEP)
        await H.wait_for_timeout(4000)
        print('merkezler:',await H.evaluate("E.filter(e=>e.kind==='tc').length"),' bekleyen:',await H.evaluate("JSON.stringify(tcPend)"))
        # yük: her oyuncuya 80 birim ekle, bir kısmını yürüt
        await H.evaluate("""()=>{for(let p=0;p<NP;p++){const tc=E.find(e=>e.kind==='tc'&&e.team===p); if(!tc) continue; for(let j=0;j<80;j++){const k=['villager','soldier','archer','cavalry'][j%4]; const u=mk({kind:k,team:p,x:tc.x+3+(j%10)*0.8,y:tc.y+3+Math.floor(j/10)*0.8}); if(j%2) {u.cmd={type:'move',x:u.x+8,y:u.y+6}; u.path=null;}}}}""")
        # guest komutları: herkes köylü üretsin
        for pg in P[1:]: await pg.evaluate("()=>{const tc=E.find(e=>e.kind==='tc'&&e.team===ME); if(tc) netSend({type:'cmd',c:{t:'train',id:tc.id,k:'villager'}});}")
        t0=time.time(); 
        await H.evaluate("window.__fr=0; (function f(){window.__fr++; requestAnimationFrame(f)})()")
        for pg in P[1:]: await pg.evaluate("window.__fr=0; (function f(){window.__fr++; requestAnimationFrame(f)})()")
        await H.wait_for_timeout(20000); dt=time.time()-t0
        print('ünite sayısı host:',await H.evaluate("E.length"),' snap boyu (oyuncu1):',await H.evaluate("JSON.stringify(snapFor([...GUESTS.values()][0])).length"))
        for i,pg in enumerate(P): print(i,'fps~',round(await pg.evaluate('__fr')/dt),'E',await pg.evaluate('E.length'),'son snap ms önce',await pg.evaluate("MODE==='guest'?Math.round(performance.now()-lastSnapAt):0"))
        print('sendSnaps ms:',await H.evaluate("()=>{const t=performance.now(); for(let i=0;i<10;i++) sendSnaps(); return ((performance.now()-t)/10).toFixed(1)}"))
        print('snapFor x7 ms:',await H.evaluate("()=>{const G=[...GUESTS.values()]; const t=performance.now(); for(let i=0;i<10;i++) G.forEach(g=>snapFor(g)); return ((performance.now()-t)/10).toFixed(1)}"))
        print('stringify x7 ms:',await H.evaluate("()=>{const S=[...GUESTS.values()].map(g=>snapFor(g)); const t=performance.now(); for(let i=0;i<10;i++) S.forEach(o=>JSON.stringify(o)); return ((performance.now()-t)/10).toFixed(2)}"))
        print('update ms:',await H.evaluate("()=>{const f=window.update||window.step||window.tick; if(!f) return 'yok'; const t=performance.now(); for(let i=0;i<5;i++) f(0.05); return ((performance.now()-t)/5).toFixed(1)}"))
        for pg in P[1:]: await pg.close()
        await H.evaluate("window.__fr=0"); await H.wait_for_timeout(5000); print('host tek başına fps~',round(await H.evaluate('__fr')/5))
        print('hatalar',errs[:10]); print('uyarılar',[w for w in warns if 'düştü' in w][:10], len(warns))
        await b.close()
asyncio.run(main())
