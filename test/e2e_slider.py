"""2.3: precise sliders — magnetic snap to the goal and to round numbers, ± nudges, typed values, relative point drag."""
import asyncio
from playwright.async_api import async_playwright
SPEC = "{plots:[{expr:'x^2-5x+6'}], x:[0,5], y:[-1,5], params:[{name:'a',label:'x',min:0,max:5,value:1}], points:[{x:'a',y:'a^2-5a+6',drag:'a'}], readouts:[{label:'y',expr:'a^2-5a+6'}], goal:{expr:'a^2-5a+6',equals:0,tolerance:0.03,text:'right zero'}}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width': 412, 'height': 900}, device_scale_factor=2)).new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(600)
        await pg.evaluate(f"(() => {{ const d = document.createElement('div'); d.id='gt'; d.style.cssText='position:fixed;inset:0;z-index:999;background:#172136;padding:20px;overflow:auto'; document.body.appendChild(d); window.__g = EngramGraph.mount(d, {SPEC}, {{}}); }})()")
        await pg.wait_for_timeout(300)
        val = lambda: pg.evaluate("+document.querySelector('#gt [data-p]').value")
        # slider set near (but not on) the zero at 3 → snaps exactly onto it
        await pg.evaluate("(() => { const el = document.querySelector('#gt [data-p]'); el.value = 3.05; el.dispatchEvent(new Event('input', {bubbles:true})); })()")
        print('3.05 snaps to', await val(), '| goal met:', await pg.evaluate('__g.goalMet()'))
        await pg.evaluate("(() => { const el = document.querySelector('#gt [data-p]'); el.value = 1.47; el.dispatchEvent(new Event('input', {bubbles:true})); })()")
        print('1.47 snaps to', await val())
        await pg.evaluate("(() => { const el = document.querySelector('#gt [data-p]'); el.value = 1.31; el.dispatchEvent(new Event('input', {bubbles:true})); })()")
        print('1.31 stays', await val())
        await pg.click('#gt [data-nd="0|1"]'); await pg.wait_for_timeout(100); print('+ nudge →', await val())
        await pg.click('#gt [data-nd="0|-1"]'); await pg.click('#gt [data-nd="0|-1"]'); await pg.wait_for_timeout(100); print('− − →', await val())
        await pg.click('#gt .pout'); await pg.keyboard.press('Control+A'); await pg.keyboard.type('2.5'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(100)
        print('typed 2.5 →', await val(), '| shown:', await pg.inner_text('#gt .pout'))
        # relative drag: grab the dot, move right by ~0.5 units of x
        box = await pg.locator('#gt canvas').bounding_box(); W = box['width']
        x0 = box['x'] + 2.5 / 5 * W; dot_y = await pg.evaluate("(() => { const c = document.querySelector('#gt canvas'); return 0; })()")
        y = box['y'] + (5 - 0.25 + 0) / 6 * box['height']  # y = -0.25 at x=2.5 → (5-(-0.25))/6 of the height
        await pg.mouse.move(x0 + 8, y); await pg.mouse.down(); await pg.mouse.move(x0 + 8 + 0.47 / 5 * W, y, steps=6); await pg.mouse.up()
        print('dragged ~+0.47 from 2.5 →', await val())
        await pg.screenshot(path='/home/claude/engram/test/shots/v23-slider.png')
        print('errors:', errs)
        await b.close()
asyncio.run(main())
