"""2.3: checkpoints, milestones + credit equivalence, per-course stats, reminder settings, handwriting."""
import asyncio, json
from playwright.async_api import async_playwright
OUT = '/home/claude/engram/test/shots/'
CAL = 'engram.calculus-first-look'
exec(open('/home/claude/engram/test/e2e_full.py').read().split('async def main')[0])  # play()/answer() helpers
async def cont(pg):
    await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(380)
async def main():
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width': 412, 'height': 900}, device_scale_factor=2); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(800)
        print('msInit after first render:', await pg.evaluate('Engram.state().msInit'))
        # ---------- checkpoints: automatic every 3 screens
        await pg.evaluate("Engram.state().settings.checkpointEvery = 3")
        await pg.evaluate(f"Engram.Player.startLesson('{CAL}','what-is-calculus')"); await pg.wait_for_timeout(700)
        seen = False
        for i in range(14):
            if await pg.locator('.cpwrap').count():
                seen = True; break
            if await pg.locator('.sbody .opt').count():
                await pg.click('.sbody .opt >> nth=0'); await cont(pg)
                await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(330); await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(400)
            else:
                await cont(pg)
        cur = await pg.evaluate("(() => { const c = Engram.Player._cur(); return {i: c.index, since: c.sinceCp}; })()")
        print('checkpoint shown:', seen, cur); await pg.screenshot(path=OUT + 'v23-checkpoint.png')
        await pg.click('.cpstop'); await pg.wait_for_timeout(500)
        print('stop here saved resume:', await pg.evaluate("!!Engram.state().resume"), '| player closed:', not await pg.evaluate("Engram.Player.isOpen()"))
        # ---------- milestones: finish lessons and see a toast
        await pg.evaluate(f"Engram.Player.startLesson('{CAL}','what-is-calculus')"); await pg.wait_for_timeout(700)
        await pg.evaluate("Engram.state().settings.checkpointEvery = 0")
        await play(pg)
        await pg.wait_for_timeout(1100)
        print('toast after first lesson:', await pg.locator('.mstoast').all_inner_texts())
        await pg.screenshot(path=OUT + 'v23-toast.png')
        await close_done(pg)
        print('cstats:', await pg.evaluate(f"JSON.stringify(Engram.state().cstats['{CAL}'])"))
        # credits: fake a big biology load and check the subject milestone copy
        out = await pg.evaluate("""(() => { const C = Engram.courses(), m = C['engram.calculus-first-look']; m.credits = 30; m.subject = 'Biology';
          const S = Engram.state(); Engram.h.allLessons(m).forEach(x => { S.progress[m.id] = S.progress[m.id] || {}; S.progress[m.id][x.lesson.id] = {done: true, best: 0.7}; });
          return Engram.Milestones.check().map(x => x.title); })()""")
        print('milestones after finishing a 30-credit biology course:', out)
        await pg.wait_for_timeout(600); await pg.screenshot(path=OUT + 'v23-toast-credit.png')
        # ---------- course stats card
        await pg.evaluate(f"Engram.go('course','{CAL}')"); await pg.wait_for_timeout(600)
        print('course stats cells:', await pg.locator('.cstats .glass').count(), '| weakest row:', await pg.locator('[data-lesson]:has-text("Weakest")').count())
        await pg.screenshot(path=OUT + 'v23-course-stats.png', full_page=True)
        # ---------- stats page
        await pg.evaluate("Engram.go('stats')"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('#view').scrollTop = 99999"); await pg.wait_for_timeout(200)
        print('equivalence rows:', await pg.locator('.eqrow').count()); await pg.screenshot(path=OUT + 'v23-stats.png')
        # ---------- settings
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(500)
        await pg.click('[data-act=remind]'); await pg.wait_for_timeout(400)
        print('remind on:', await pg.evaluate("Engram.state().settings.remind"), '| time input:', await pg.locator('[data-remat]').count())
        await pg.click('[data-set=checkpointEvery][data-v="5"]'); await pg.wait_for_timeout(300)
        print('checkpointEvery:', await pg.evaluate("Engram.state().settings.checkpointEvery"))
        await pg.locator('[data-remat]').scroll_into_view_if_needed(); await pg.screenshot(path=OUT + 'v23-settings.png')
        # ---------- handwriting
        await pg.evaluate("Engram.Player.startLesson('engram.sampler','mandarin')"); await pg.wait_for_timeout(800)
        for i in range(12):
            if await pg.locator('.hzbox').count(): break
            if await pg.locator('.sbody .opt').count():
                await pg.click('.sbody .opt >> nth=0'); await cont(pg)
                await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(330); await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(400)
            else: await cont(pg)
        await pg.wait_for_timeout(900)
        print('writing box:', await pg.locator('.hzbox svg').count(), 'svgs | dots:', await pg.locator('.hzdot').count())
        await pg.screenshot(path=OUT + 'v23-write.png')
        # draw the strokes of 你 and 好 from the stroke data's medians (the real user path)
        box = await pg.locator('.hzw svg').first.bounding_box()
        for ch in ['你', '好']:
            data = json.loads(await pg.evaluate(f"fetch(Engram.url('engram.sampler','strokes/{ch}.json')).then(r=>r.text())"))
            await pg.wait_for_timeout(500)
            box = await pg.locator('.hzw svg').first.bounding_box()
            size, pad = box['width'], 14
            sc = (size - 2 * pad) / 1024
            for med in data['medians']:
                pts = [(box['x'] + pad + x * sc, box['y'] + pad + (900 - y) * sc) for x, y in med]
                await pg.mouse.move(*pts[0]); await pg.mouse.down()
                for q in pts[1:]: await pg.mouse.move(*q, steps=4)
                await pg.mouse.up(); await pg.wait_for_timeout(260)
            await pg.wait_for_timeout(900)
        await pg.wait_for_timeout(700)
        print('write feedback:', (await pg.locator('.fb.on .fbh').all_inner_texts()))
        await pg.screenshot(path=OUT + 'v23-write-done.png')
        print('errors:', errs[:5])
        await b.close()
asyncio.run(main())
