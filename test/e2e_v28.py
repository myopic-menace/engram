"""2.8: sounds, combo meter, finish chips + confetti, league, chests, course map crowns/trail."""
import asyncio, json, sys
sys.path.insert(0, '/home/claude/engram/test')
import e2e_full as F
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
CID='engram.calculus-first-look'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.evaluate(r"""window.__snd=[]; const s=Engram.Fun.sound; Engram.Fun.sound=function(k,n,x){__snd.push(k||('?'+String(new Error().stack).split('\n').slice(1,4).join(' / '))); return s.apply(this,arguments)}; 0""")
        print('welcome chest on Today:', await pg.locator('.chestcard').count(), '| league row:', await pg.locator('.leaguemini').count())
        # play lesson 1 all correct, stop before the end to look at the combo meter
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','what-is-calculus')"); await pg.wait_for_timeout(700)
        await F.play(pg, stop_after=99)
        await pg.wait_for_timeout(1200)
        print('finish chips:', await pg.evaluate("[...document.querySelectorAll('.dchip')].map(x=>x.textContent)"))
        print('confetti canvas:', await pg.locator('canvas.confetti').count())
        await pg.screenshot(path=OUT+'v28-done.png')
        print('sounds:', await pg.evaluate('__snd'), '| best combo', await pg.evaluate("Engram.state().fun.bestCombo||0"), '| flawless', await pg.evaluate("Engram.state().fun.flawless||0"))
        await F.close_done(pg)
        # combo meter mid-lesson: a wrong answer breaks it
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','limits')"); await pg.wait_for_timeout(700)
        await F.play(pg, wrong_ids=('hole-limit',), stop_after=99)
        await pg.wait_for_timeout(900); await F.close_done(pg)
        cur = await pg.evaluate("Engram.state().fun")
        print('after lesson 2: bestCombo', cur.get('bestCombo'), 'flawless', cur.get('flawless'))
        # map
        await pg.evaluate(f"Engram.go('course','{CID}')"); await pg.wait_for_timeout(1000)
        print('crown nodes', await pg.locator('[data-crown]').count(), '| won', await pg.locator('.node.crown.won').count(), '| perfect', await pg.locator('.node.perfect').count(), '| trails', await pg.locator('svg.trail').count(), '| lit', await pg.locator('svg.trail .lit').count())
        await pg.evaluate("document.querySelector('.view').scrollTop=900"); await pg.wait_for_timeout(300); await pg.screenshot(path=OUT+'v28-map.png')
        # chests
        await pg.evaluate("Engram.go('today')"); await pg.wait_for_timeout(700)
        n0 = await pg.evaluate("Engram.state().fun.chests.pending"); print('chests pending', n0)
        await pg.click('.chestcard'); await pg.wait_for_timeout(400); await pg.click('.sheet.on [data-a=open]'); await pg.wait_for_timeout(1200)
        print('reward:', await pg.inner_text('.sheet.on .chestmsg h3'))
        await pg.click('.sheet.on [data-a=use], .sheet.on [data-a=done], .sheet.on [data-a=keep]'); await pg.wait_for_timeout(500)  # 2.9: shields/boosts have their own buttons
        print('owned:', len(await pg.evaluate("Object.keys(Engram.state().fun.owned)")), 'items')
        # settings
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(600)
        print('collection row in settings:', await pg.locator('[data-go=collection]').count())  # 2.9: picks moved to the Collection
        await pg.click('[data-tog=sounds]'); await pg.wait_for_timeout(400); print('sounds now', await pg.evaluate("Engram.state().settings.sounds"))
        # league maths: promotion, demotion, rest-week protection
        L = await pg.evaluate("""(() => { const d={}, P={}; const put=(k,les)=>d[k]={lessons:les,correct:0,reviews:0};
          put('2026-10-05',3); put('2026-10-12',5); put('2026-10-19',1); put('2026-10-26',0.5); [27,28,29,30].forEach(x=>P['2026-10-'+x]=1); put('2026-11-02',4);
          const r=Engram.Fun.league(d,P,'2026-11-11'); return r.hist.map(h=>h.wk+':'+h.total+':'+h.change+':'+h.div).join(' ')+' | now div '+r.divName; })()""")
        print('league walk:', L)
        print('errors:', errs[:5]); await b.close()
asyncio.run(main())
