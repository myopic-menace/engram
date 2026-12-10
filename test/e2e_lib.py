import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(500)
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(300)
        for name in ['Work','Interests']:
            await pg.click('[data-act=newfolder]'); await pg.wait_for_timeout(400); await pg.fill('.sheet.on input', name); await pg.click('.sheet.on [data-a="1"]'); await pg.wait_for_timeout(450)
        await pg.click('[data-cmenu]'); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+'lib-menu.png')
        await pg.click('.sheet.on [data-i="0"]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'lib-move.png')
        await pg.click('.sheet.on .mopt:has-text("Work")'); await pg.wait_for_timeout(500)
        await pg.click('[data-fmenu]'); await pg.wait_for_timeout(400); await pg.click('.sheet.on .mopt:has-text("Rename")'); await pg.wait_for_timeout(450)
        await pg.fill('.sheet.on input','Work stuff'); await pg.click('.sheet.on [data-a="1"]'); await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT+'lib-folders.png')
        S=await pg.evaluate('JSON.stringify(Engram.state().folders)'); print(S)
        # import via preview api (simulate)
        r=await pg.evaluate("fetch('/courses/engram.calculus-first-look/course.json').then(r=>r.ok)"); print('serve ok', r)
        print(errs or 'no errors'); await b.close()
asyncio.run(main())
