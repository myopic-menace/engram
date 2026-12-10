"""2.2: previous screen in lessons, and archiving courses."""
import asyncio, json
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
CUR="(() => { const c = Engram.Player._cur(); return c ? {i: c.index, max: c.maxIndex || 0, id: c.queue[c.index] && c.queue[c.index].step.id, answered: c.answered, done: c.done, qlen: c.queue.length} : null; })()"
async def main():
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2); pg=await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(700)
        await pg.evaluate("Engram.Player.startLesson('engram.calculus-first-look','what-is-calculus')"); await pg.wait_for_timeout(700)
        print('first step, back button visible:', await pg.is_visible('[data-prev]'))
        # step 1: predict choice — answer it; step 2: text
        await pg.click('.opt[data-o="0"]'); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(350); await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(450)
        await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450)   # past the intro text
        # which-question: answer correctly
        await pg.click('.opt[data-o="0"]'); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(350); await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(450)
        before = await pg.evaluate(CUR); d0 = await pg.evaluate("JSON.stringify(Engram.day())"); print('now at', before)
        await pg.screenshot(path=OUT+'v22-back-button.png')
        await pg.click('[data-prev]'); await pg.wait_for_timeout(450); print('after back:', await pg.evaluate(CUR))
        await pg.evaluate("Engram.back()"); await pg.wait_for_timeout(450); print('after phone back gesture:', await pg.evaluate(CUR))
        await pg.screenshot(path=OUT+'v22-revisit-text.png')
        await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450)   # forward to which-question (revisit)
        # answer it WRONG on the revisit: must not count or requeue
        await pg.click('.opt[data-o="1"]'); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'v22-revisit-feedback.png')
        await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(450)
        after = await pg.evaluate(CUR); d1 = await pg.evaluate("JSON.stringify(Engram.day())")
        print('back where we were:', after, '| queue unchanged:', after['qlen'] == before['qlen'], '| answered unchanged:', after['answered'] == before['answered'])
        print('day stats unchanged:', json.loads(d0)['answered'] == json.loads(d1)['answered'], json.loads(d0)['steps'] == json.loads(d1)['steps'])
        # close mid-lesson and resume: resumes at the furthest point
        await pg.click('[data-prev]'); await pg.wait_for_timeout(300); await pg.click('[data-x]'); await pg.wait_for_timeout(400)
        r = json.loads(await pg.evaluate("JSON.stringify(Engram.state().resume)")); print('resume starts at:', r['rest'][0]['k'])
        # ---- archive
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(300)
        await pg.click('[data-cmenu="engram.calculus-first-look"]'); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+'v22-menu.png')
        await pg.click('.sheet.on .mopt:has-text("Archive")'); await pg.wait_for_timeout(500)
        await pg.click('[data-toggle="_arch"]'); await pg.wait_for_timeout(300); await pg.screenshot(path=OUT+'v22-archived.png')
        print('live courses listed:', await pg.locator('.folder-b [data-cmenu]').count(), '| archived listed:', await pg.locator('.course.archived').count())
        await pg.evaluate("(() => { const S = Engram.state(); Object.keys(S.srs).forEach(k => S.srs[k].due = Engram.today()); S.srs['engram.calculus-first-look|limits|x'] = {due: Engram.today(), new: 1}; })()")
        print('due with calculus archived:', await pg.evaluate("Engram.dueCount()"), '| resume cleared:', await pg.evaluate("Engram.state().resume === null"))
        await pg.click('[data-tab=today]'); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+'v22-today-archived.png')
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(300); await pg.click('[data-unarch]'); await pg.wait_for_timeout(400)
        print('after restore, due:', await pg.evaluate("Engram.dueCount()"), '| archived listed:', await pg.locator('.course.archived').count())
        print(errs or 'no errors'); await b.close()
asyncio.run(main())
