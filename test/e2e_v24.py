"""2.4: screen transitions, sliding tab bubble, scroll restore, reduce motion, text size."""
import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        pill = lambda: pg.evaluate("(() => { const p=document.querySelector('#tabs .pill').getBoundingClientRect(), o=document.querySelector('#tabs button.on').getBoundingClientRect(); return [Math.round(p.left-o.left), Math.round(p.width-o.width), document.querySelector('#tabs button.on').dataset.tab]; })()")
        print('pill at start:', await pill())
        await pg.click('#tabs [data-tab=stats]'); await pg.wait_for_timeout(110)
        print('mid-transition views:', await pg.locator('.view').count(), '| leaving:', await pg.locator('.view.leave').count())
        await pg.screenshot(path=OUT+'v24-mid.png')
        await pg.wait_for_timeout(700)
        print('after: views', await pg.locator('.view').count(), 'pill', await pill(), 'tab buttons', await pg.locator('#tabs button').count())
        await pg.screenshot(path=OUT+'v24-stats.png')
        # rapid tab switching must not leave stray screens
        for t in ['today','library','review','stats','library']: await pg.click(f'#tabs [data-tab={t}]')
        await pg.wait_for_timeout(700); print('after rapid switching: views', await pg.locator('.view').count(), 'pill', await pill())
        # push + back restores scroll
        await pg.click('.course >> nth=0'); await pg.wait_for_timeout(600)
        print('course page:', await pg.evaluate("document.querySelector('#view').className"), 'pill', await pill())
        await pg.evaluate("Engram.back()"); await pg.wait_for_timeout(600)
        await pg.set_viewport_size({'width':412,'height':500}); await pg.click('#tabs [data-tab=today]'); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('#view').scrollTop = 120"); top0 = await pg.evaluate("document.querySelector('#view').scrollTop")
        await pg.evaluate("Engram.go('settings', null, {keep: true})"); await pg.wait_for_timeout(500); await pg.evaluate("Engram.back()"); await pg.wait_for_timeout(500)
        print('back: scroll restored', top0, '->', await pg.evaluate("document.querySelector('#view').scrollTop")); await pg.set_viewport_size({'width':412,'height':900})
        # same tab again scrolls to top
        await pg.evaluate("document.querySelector('#view').scrollTop = 80"); await pg.click('#tabs [data-tab=today]'); await pg.wait_for_timeout(900); print('re-tap tab -> top:', await pg.evaluate("document.querySelector('#view').scrollTop"))
        # player: open, step, back, close
        await pg.evaluate("Engram.Player.startLesson('engram.calculus-first-look','what-is-calculus')"); await pg.wait_for_timeout(250); await pg.screenshot(path=OUT+'v24-player-in.png'); await pg.wait_for_timeout(400)
        for _ in range(2):
            if await pg.locator('.sbody .opt').count():
                await pg.click('.sbody .opt >> nth=0'); await pg.wait_for_timeout(350); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(350); await pg.click('.fb.on .btn.primary')
            else: await pg.click('#player .pfoot .btn')
            await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT+'v24-step.png')
        await pg.click('#player [data-prev]'); await pg.wait_for_timeout(100); print('step back class:', await pg.evaluate("document.querySelector('#player .step').className")); await pg.wait_for_timeout(400)
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(300)
        if await pg.locator('.sheet.on .btn').count(): await pg.click('.sheet.on .btn >> nth=0')
        await pg.wait_for_timeout(100); st = await pg.evaluate("[Engram.Player.isOpen(), document.querySelector('#player').className]"); await pg.wait_for_timeout(400)
        print('closing:', st, '-> closed:', await pg.evaluate("document.querySelector('#player').className + '|' + document.querySelector('#player').innerHTML.length"))
        # close then reopen immediately must keep the new session
        await pg.evaluate("Engram.Player.startLesson('engram.calculus-first-look','what-is-calculus')"); await pg.wait_for_timeout(300)
        if await pg.locator('.sheet.on').count(): print('resume sheet shown'); await pg.click('.sheet.on .btn >> nth=0'); await pg.wait_for_timeout(300)
        await pg.evaluate("(() => { Engram.Player.requestClose(); })()"); await pg.wait_for_timeout(250)
        if await pg.locator('.sheet.on .btn').count(): await pg.click('.sheet.on .btn >> nth=0'); await pg.wait_for_timeout(30)
        await pg.evaluate("Engram.Player.startLesson('engram.sampler','earth')"); await pg.wait_for_timeout(700)
        if await pg.locator('.sheet.on').count(): await pg.click('.sheet.on .btn >> nth=0'); await pg.wait_for_timeout(500)
        print('reopen right after close: open', await pg.evaluate("Engram.Player.isOpen()"), 'has content', await pg.evaluate("document.querySelector('#player').innerHTML.length > 100"), await pg.evaluate("document.querySelector('#player').className"))
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(300)
        if await pg.locator('.sheet.on .btn').count(): await pg.click('.sheet.on .btn >> nth=0')
        await pg.wait_for_timeout(500)
        # settings: text size + reduce motion
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(500)
        await pg.click('[data-set=textScale][data-v="1.3"]'); await pg.wait_for_timeout(400)
        print('text scale:', await pg.evaluate("[Engram.state().settings.textScale, getComputedStyle(document.documentElement).getPropertyValue('--ts')]"))
        await pg.click('[data-tog=reduceMotion]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'v24-settings.png')
        await pg.click('#tabs [data-tab=library]'); await pg.wait_for_timeout(30)
        print('reduce motion on: views right after tap =', await pg.locator('.view').count(), '| class', await pg.evaluate("document.documentElement.className"))
        print('errors:', errs[:5]); await b.close()
asyncio.run(main())
