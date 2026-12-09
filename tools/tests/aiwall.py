import asyncio, sys
from playwright.async_api import async_playwright
import os
BASE=os.environ.get('BASE','http://localhost:8766/')
CH=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
DEP="""()=>{const b=BASES()[ME]; for(let r=0;r<8;r++){for(let a=0;a<16;a++){const sp={tx:Math.round(b.x-1.5+Math.cos(a)*r),ty:Math.round(b.y-1.5+Math.sin(a)*r)}; if(validTC(ME,sp)){exec(ME,{t:'deploy',tx:sp.tx,ty:sp.ty}); placing=null; return sp;}}} return null;}"""
RING="""()=>{const tc=E.find(e=>e.team===ME&&e.kind==='tc'); const R=6, cx=tc.tx+1, cy=tc.ty+1; let n=0;
 for(let y=cy-R;y<=cy+R;y++) for(let x=cx-R;x<=cx+R;x++){ if(Math.max(Math.abs(x-cx),Math.abs(y-cy))!==R) continue; if(x<0||y<0||x>=MW||y>=MH) continue;
   mk({kind:'wall',team:ME,tx:x,ty:y,x:x+0.5,y:y+0.5,built:true,prog:1}); n++;}
 for(const e of E) if(e.team===ME&&e.kind==='villager'){e.x=cx+0.5; e.y=cy+3.5;} buildBlocked(); return n;}"""
DBG="""(T)=>{const c={}; for(const e of E) if(e.team===T&&!e.dead){const k=e.kind+(isB(e)&&!e.built?'*':''); c[k]=(c[k]||0)+1;}
 const mil=E.filter(e=>e.team===T&&isMil(e)&&!e.dead); const cm={}; for(const m of mil){const k=m.cmd?(m.cmd.type+(byId(m.cmd.id)&&isWall(byId(m.cmd.id))?'-sur':'')):'yok'; cm[k]=(cm[k]||0)+1;}
 const wl=E.filter(e=>e.team===ME&&isWall(e)); const hurt=wl.filter(w=>w.dead||w.hp<w.maxhp).length;
 return 't='+Math.round(gt)+' pop='+popUsed(T)+'/'+popCap(T)+' mil='+mil.length+' cmds='+JSON.stringify(cm)+' surHasar='+hurt+'/'+wl.length+' benimTC='+(E.some(e=>e.team===ME&&e.kind==='tc'&&!e.dead))+' AIbina='+Object.entries(c).filter(([k])=>!['villager','soldier','archer','cavalry','horsearcher','catapult','artillery','sahi','priest','shaman'].includes(k)).map(([k,v])=>k+v).join(',');}"""
async def main(diff):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        pg=await (await b.new_context(viewport={'width':402,'height':780})).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(BASE+'index.html'); await pg.wait_for_timeout(800)
        await pg.click('#soloBtn'); await pg.wait_for_timeout(300)
        await pg.evaluate(f"()=>{{LOBBY.slots.forEach(s=>{{if(s.type==='ai') s.diff='{diff}';}});}}")
        await pg.click('#lobStart'); await pg.wait_for_timeout(1500)
        await pg.evaluate(DEP); await pg.wait_for_timeout(300)
        print('sur sayısı',await pg.evaluate(RING))
        AI=await pg.evaluate("PL.findIndex((p,i)=>i!==ME)")
        async def run(sec): await pg.evaluate(f"()=>{{for(let i=0;i<{int(sec*10)};i++){{gt+=0.1; update(0.1); for(let p=0;p<NP;p++) if(PL[p].kind==='ai') ai(0.1,p);}}}}")
        for k in range(12):
            await run(90); print(await pg.evaluate(DBG,AI))
        print('hatalar',errs[:5]); await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else 'zor'))
