import asyncio
from playwright.async_api import async_playwright
import os
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
DEP="""()=>{const b=BASES()[ME]; for(let r=0;r<8;r++){for(let a=0;a<16;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){exec(ME,{t:'deploy',tx:sp.tx,ty:sp.ty}); placing=null; return sp;}}} return null;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        pg=await (await b.new_context(viewport={'width':402,'height':780},device_scale_factor=2)).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(BASE+'index.html?test=1'); await pg.wait_for_timeout(800)
        await pg.click('#soloBtn'); await pg.wait_for_timeout(300); await pg.click('#lobStart'); await pg.wait_for_timeout(1500)
        await pg.evaluate(DEP); await pg.wait_for_timeout(500)
        ids=await pg.evaluate("""()=>{const tc=E.find(e=>e.team===ME&&e.kind==='tc'); const x0=tc.tx+5,y0=tc.ty;
          const W=[]; for(let i=0;i<4;i++) W.push(mk({kind:'wall',team:ME,tx:x0+i,ty:y0-3,x:x0+i+0.5,y:y0-2.5,built:true,prog:1}).id);
          const h=mk({kind:'house',team:ME,tx:x0,ty:y0+2,x:x0+1,y:y0+3,built:true,prog:1}); const h2=mk({kind:'house',team:ME,tx:x0+3,ty:y0+2,x:x0+4,y:y0+3,built:true,prog:1}); buildBlocked();
          const U=[]; for(const k of ['soldier','archer','cavalry','artillery']) for(let j=0;j<2;j++) U.push(mk({kind:k,team:ME,x:x0+j,y:y0,built:true}));
          sel=U; buildPanel(true); camTo(x0+2,y0); return {W,h:h.id,h2:h2.id};}""")
        await pg.wait_for_timeout(600)
        print('ateş düğmesi görünür:',await pg.is_visible('#fireB'))
        await pg.click('#fireB'); await pg.wait_for_timeout(200)
        print('mod:',await pg.evaluate('fireMode'), await pg.evaluate("document.getElementById('fireB').className"))
        # evin üstüne dokun (ekran koordinatı)
        xy=await pg.evaluate("(id)=>{const h=byId(id); const c=document.querySelector('canvas'); const r=c.getBoundingClientRect(); return {x:r.left+(WXs(h.x,h.y)-cam.x)*Z, y:r.top+(WYs(h.x,h.y)-cam.y)*Z};}",ids['h'])
        await pg.evaluate("(p)=>{const W_=s2w(p.x,p.y); click(p.x,p.y);}",xy)
        print('komutlar:',await pg.evaluate("()=>sel.map(u=>u.cmd&&u.cmd.type+':'+u.cmd.id+(u.cmd.raze?'R':'')).join(' ')"), 'hedef',ids['h'])
        await pg.evaluate("()=>{for(let i=0;i<300;i++){gt+=0.1; update(0.1);}}")
        print('ev yıkıldı:',await pg.evaluate("(id)=>!byId(id)||byId(id).dead",ids['h']),' diğer ev sağlam:',await pg.evaluate("(id)=>{const h=byId(id); return h&&!h.dead&&h.hp===h.maxhp}",ids['h2']))
        # duvar: exec ile
        await pg.evaluate("(w)=>exec(ME,{t:'raze',ids:sel.filter(s=>!s.dead).map(s=>s.id),tid:w})",ids['W'][1])
        await pg.evaluate("()=>{for(let i=0;i<400;i++){gt+=0.1; update(0.1);}}")
        print('duvarlar:',await pg.evaluate("(W)=>W.map(id=>{const w=byId(id); return !w||w.dead?'YIKIK':Math.round(w.hp)+'/'+w.maxhp})",ids['W']))
        # merkez reddedilir
        await pg.evaluate("()=>{const tc=E.find(e=>e.team===ME&&e.kind==='tc'); exec(ME,{t:'raze',ids:sel.map(s=>s.id),tid:tc.id});}")
        print('merkeze ateş komutu:',await pg.evaluate("()=>{const tc=E.find(e=>e.team===ME&&e.kind==='tc'); return sel.filter(u=>u.cmd&&u.cmd.id===tc.id).length}"))
        print('hatalar',errs[:5]); await b.close()
asyncio.run(main())
