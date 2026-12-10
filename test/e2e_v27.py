"""2.7: dice button on Today picks a random course's next lesson."""
import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        print('options:', await pg.evaluate("Engram.diceOptions().map(o=>o.cid+':'+o.lesson.id)"))
        print('dice button:', await pg.locator('.hdr [data-act=dice]').count())
        await pg.click('.hdr [data-act=dice]'); await pg.wait_for_timeout(800)
        await pg.screenshot(path=OUT+'v27-dice.png')
        seen=set()
        for i in range(8):
            cid = await pg.get_attribute('.sheet.on [data-a=go]', 'data-cid'); seen.add(cid)
            prev = cid
            await pg.click('.sheet.on [data-a=again]'); await pg.wait_for_timeout(700)
            nxt = await pg.get_attribute('.sheet.on [data-a=go]', 'data-cid')
            assert nxt != prev, 'repeat'
        print('courses seen across rolls:', sorted(seen))
        lid = await pg.get_attribute('.sheet.on [data-a=go]', 'data-lid')
        await pg.click('.sheet.on [data-a=go]'); await pg.wait_for_timeout(900)
        print('player open:', await pg.locator('#player.on, .player.on').count(), '| expected lesson', lid)
        await pg.screenshot(path=OUT+'v27-started.png')
        print('errors:', errs[:5]); await b.close()
asyncio.run(main())
