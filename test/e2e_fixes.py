import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(500)
        step="(()=>{const c=Engram.Player._cur(); if(!c||c.finished) return null; return c.queue[c.index].step.id;})()"
        await pg.evaluate("Engram.Player.startLesson('ev.fixtest','l')"); await pg.wait_for_timeout(700)
        txt = await pg.inner_text('.step .md'); print('money text:', txt.replace('\n',' ')[:90]); await pg.screenshot(path=OUT+'fix-money.png')
        await pg.evaluate("(()=>{const b=document.querySelector('#player .pfoot .btn'); b.click(); b.click(); b.click();})()"); await pg.wait_for_timeout(500)
        print('after triple tap:', await pg.evaluate(step), '(expect t2)')
        await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(500)
        await pg.fill('.sbody input','3'); await pg.click('.pm'); print('± gives:', await pg.input_value('.sbody input')); await pg.screenshot(path=OUT+'fix-pm.png')
        seen=0
        for _ in range(10):
            s = await pg.evaluate(step)
            if s is None: break
            if s=='n1':
                seen+=1; await pg.fill('.sbody input','999'); await pg.click('#player .pfoot .btn')
            else:
                print('figure canvas present:', await pg.evaluate("!!document.querySelector('.sctx canvas')")); await pg.screenshot(path=OUT+'fix-figure.png')
                await pg.click('.opt[data-o="1"]'); await pg.click('#player .pfoot .btn')
            await pg.wait_for_selector('.fb.on .btn'); await pg.wait_for_timeout(400); await pg.click('.fb.on .btn'); await pg.wait_for_timeout(450)
        fin = await pg.evaluate("Engram.Player._cur() && Engram.Player._cur().finished")
        print('n1 asked', seen, 'times (expect 3); lesson finished:', fin)
        print(errs or 'no errors'); await b.close()
asyncio.run(main())
