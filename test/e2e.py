import asyncio, json, sys
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)
        pg = await ctx.new_page()
        errs=[]
        pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
        pg.on('console', lambda m: errs.append('console.'+m.type+': '+m.text) if m.type in ('error','warning') else None)
        await pg.goto('http://localhost:8765/')
        await pg.wait_for_timeout(800)
        await pg.screenshot(path=OUT+'01-today.png')
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT+'02-library.png')
        await pg.click('[data-course]'); await pg.wait_for_timeout(600)
        await pg.screenshot(path=OUT+'03-course.png', full_page=False)
        await pg.click('[data-play]'); await pg.wait_for_timeout(700)
        await pg.screenshot(path=OUT+'04-l1-text.png')
        print('\n'.join(errs) or 'no errors')
        await b.close()
asyncio.run(main())
