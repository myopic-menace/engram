"""2.5: ring-shaped tap targets, forgiving taps, flags, checkpoints off by default."""
import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
exec(open('/home/claude/engram/test/e2e_full.py').read().split('async def main')[0])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        print('checkpoints default:', await pg.evaluate("Engram.state().settings.checkpointEvery"))
        await pg.evaluate("Engram.Player.startLesson('engram.sampler','earth')"); await pg.wait_for_timeout(700)
        for _ in range(20):
            if await pg.locator('.lblimg').count(): break
            if await pg.locator('.sbody .opt').count():
                await pg.click('.sbody .opt >> nth=0'); await pg.wait_for_timeout(300); await pg.click('#player .pfoot .btn'); await pg.wait_for_selector('.fb.on .btn.primary'); await pg.wait_for_timeout(350); await pg.click('.fb.on .btn.primary')
            else: await pg.click('#player .pfoot .btn')
            await pg.wait_for_timeout(450)
        await pg.wait_for_timeout(500)
        print('flag button on a question:', await pg.locator('#player [data-flag]').is_visible())
        box = await pg.locator('.lblimg img').bounding_box()
        # tap each layer off-centre: left side of the mantle, lower right of the outer core, near the centre for the inner core, crust edge
        spots = {'Crust': (0.5, 0.035), 'Mantle': (0.15, 0.5), 'Outer core': (0.68, 0.68), 'Inner core': (0.53, 0.47)}
        for _ in range(4):
            ask = (await pg.inner_text('.lbl-ask b')).strip(); fx, fy = spots[ask]
            await pg.mouse.click(box['x'] + fx * box['width'], box['y'] + fy * box['height']); await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(700)
        print('earth taps:', await pg.locator('.pin.right').count(), 'right,', await pg.locator('.pin.wrong').count(), 'wrong |', await pg.inner_text('.fb.on .fbh'))
        await pg.screenshot(path=OUT+'v25-earth.png')
        # flag it
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400)
        await pg.click('.sheet.on [data-r=picture]'); await pg.fill('.sheet.on textarea', 'test note'); await pg.screenshot(path=OUT+'v25-flag.png')
        await pg.click('.sheet.on [data-a=ok]'); await pg.wait_for_timeout(500)
        print('flags:', await pg.evaluate("JSON.stringify(Engram.state().flags.map(f => [f.cid, f.lid, f.sid, f.reason, f.note]))"), '| button on:', await pg.evaluate("document.querySelector('#player [data-flag]').classList.contains('on')"))
        print(await pg.evaluate("Engram.Flags.report()"))
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(300)
        if await pg.locator('.sheet.on .btn').count(): await pg.click('.sheet.on .btn >> nth=0')
        await pg.wait_for_timeout(500)
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(500)
        await pg.click('[data-act=flags]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'v25-flaglist.png')
        await pg.click('.sheet.on [data-del]'); await pg.wait_for_timeout(400)
        print('after remove:', await pg.evaluate("Engram.state().flags.length"))
        # an existing install that had checkpoints at 4 is switched off once; turning them back on sticks
        await pg.evaluate("(() => { const S = Engram.state(); S.settings.checkpointEvery = 4; delete S.cp0; Engram.save(true); })()"); await pg.wait_for_timeout(400); await pg.reload(); await pg.wait_for_timeout(900)
        print('migrated:', await pg.evaluate("Engram.state().settings.checkpointEvery"))
        await pg.evaluate("(() => { const S = Engram.state(); S.settings.checkpointEvery = 3; Engram.save(true); })()"); await pg.wait_for_timeout(400); await pg.reload(); await pg.wait_for_timeout(900)
        print('kept after turning on:', await pg.evaluate("Engram.state().settings.checkpointEvery"))
        print('errors:', errs[:5]); await b.close()
asyncio.run(main())
