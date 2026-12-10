"""2.8: the lesson progress bar keeps one length on every screen (buttons beside it only fade in and out)."""
import asyncio, sys
sys.path.insert(0, '/home/claude/engram/test')
import e2e_full as F
from playwright.async_api import async_playwright
CID='engram.calculus-first-look'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await (await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.evaluate("window.__w=[]; new MutationObserver(()=>{const b=document.querySelector('#player .ptop .bar'); if(b) __w.push(b.offsetWidth)}).observe(document.body,{subtree:true,childList:true,attributes:true})")
        for lid in ['what-is-calculus','limits','tangent']:
            await pg.evaluate(f"Engram.Player.startLesson('{CID}','{lid}')"); await pg.wait_for_timeout(700)
            await F.play(pg, wrong_ids=('hole-limit','limit-tf')); await pg.wait_for_timeout(500); await F.close_done(pg)
        w = await pg.evaluate("[...new Set(__w)]"); print('lesson bar widths seen:', w)
        await pg.evaluate("__w=[]; Engram.state().settings.newPerDay=0; for (const k in Engram.state().srs) Engram.state().srs[k].due='2000-01-01'; Engram.Player.startReview()"); await pg.wait_for_timeout(800)
        await F.play(pg); await pg.wait_for_timeout(400)
        w2 = await pg.evaluate("[...new Set(__w)]"); print('review bar widths seen:', w2)
        assert len(w) == 1 and len(w2) == 1, 'bar changed length'
        print('errors:', errs[:3]); await b.close()
asyncio.run(main())
