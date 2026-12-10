import asyncio, json
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(500)
        await pg.evaluate("Engram.Player.startLesson('engram.calculus-first-look','what-is-calculus')"); await pg.wait_for_timeout(600)
        lb = await pg.evaluate("getComputedStyle(document.querySelector('[data-lb]')).display"); print('lookback on first step:', lb)
        # jump to the secant-limit step
        await pg.click('.opt[data-o="0"]'); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn'); await pg.wait_for_timeout(400)
        await pg.evaluate("(()=>{const c=Engram.Player._cur(); c.index=c.queue.findIndex(e=>e.step.id==='secant-limit')-1;})()")
        await pg.click('.fb.on .btn'); await pg.wait_for_timeout(700)
        print('lookback now:', await pg.evaluate("getComputedStyle(document.querySelector('[data-lb]')).display"))
        await pg.screenshot(path=OUT+'ctx-question.png')
        await pg.click('[data-lb]'); await pg.wait_for_timeout(900); await pg.screenshot(path=OUT+'ctx-lookback.png')
        await pg.click('.sheet.on [data-x]'); await pg.wait_for_timeout(500)
        # review mode: make the item due and run review of it alone
        await pg.evaluate("(()=>{const S=Engram.state(); S.srs={'engram.calculus-first-look|what-is-calculus|secant-limit':{due:Engram.today(),ivl:1,ease:2.5,reps:1,lapses:0}}; document.querySelector('[data-x]').click();})()")
        await pg.wait_for_timeout(400)
        if await pg.query_selector('.sheet.on [data-a="1"]'): await pg.click('.sheet.on [data-a="1"]'); await pg.wait_for_timeout(500)
        await pg.evaluate("Engram.Player.startReview(null)"); await pg.wait_for_timeout(900)
        await pg.screenshot(path=OUT+'ctx-review.png')
        print('review has graph:', await pg.evaluate("!!document.querySelector('.sctx canvas')"))
        print(errs or 'no errors'); await b.close()
asyncio.run(main())
