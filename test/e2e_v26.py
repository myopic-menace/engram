"""2.6: voice setup help when a language course has no voice on the phone."""
import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
MOCK = """(() => { window.__calls = []; window.__voice = false; const real = Engram.Bridge.call;
  Engram.Bridge.native = true;
  Engram.Bridge.call = function (m, a) { __calls.push(m);
    if (m === 'ttsInfo') return { ready: a.lang === 'en' || __voice, starting: false, engines: [{ pkg: 'org.woheller69.ttsengine', label: 'SherpaTTS' }] };
    if (m === 'speak') return __voice ? { ok: true } : { ok: false, reason: 'no-voice' };
    if (['openStore','openApp','ttsSettings','ttsRefresh','stopSpeech'].includes(m)) return m === 'openApp' ? { ok: true } : null;
    return null; }; })()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await (await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.evaluate(MOCK)
        await pg.evaluate("Engram.go('course','engram.sampler')"); await pg.wait_for_timeout(600)
        print('course banner:', await pg.locator('.voicewarn').count(), '|', (await pg.inner_text('.voicewarn')).split('\n')[0] if await pg.locator('.voicewarn').count() else '')
        await pg.screenshot(path=OUT+'v26-banner.png')
        await pg.click('.voicewarn'); await pg.wait_for_timeout(500)
        print('sheet:', await pg.inner_text('.sheet.on h3'), '| options:', await pg.locator('.sheet.on .voiceopt').count(), '| installed marks:', await pg.locator('.sheet.on [data-open]').count(), '| store buttons:', await pg.locator('.sheet.on [data-store]').count())
        await pg.screenshot(path=OUT+'v26-sheet.png', full_page=False)
        await pg.click('.sheet.on [data-store]'); await pg.wait_for_timeout(200)
        print('calls after store tap:', [c for c in await pg.evaluate('__calls') if c != 'ttsInfo'])
        # voice gets installed → Check again
        await pg.evaluate("window.__voice = true"); await pg.click('.sheet.on [data-a=again]'); await pg.wait_for_timeout(3200)
        print('after check again: sheet open', await pg.locator('.sheet.on').count(), '| banner', await pg.locator('.voicewarn').count())
        # play audio with no voice → sheet once, then toast
        await pg.evaluate("window.__voice = false"); await pg.evaluate("Engram.Audio.play({ text: '你好', lang: 'zh-CN' }, 'engram.sampler')"); await pg.wait_for_timeout(500)
        print('play with no voice → sheet:', await pg.locator('.sheet.on').count())
        await pg.evaluate("Engram.ui.closeSheet()"); await pg.wait_for_timeout(400)
        await pg.evaluate("Engram.Audio.play({ text: '你好', lang: 'zh-CN' }, 'engram.sampler')"); await pg.wait_for_timeout(300)
        print('second time → sheet:', await pg.locator('.sheet.on').count(), '| toast:', await pg.evaluate("(document.querySelector('#toast')||{}).textContent"))
        # settings entry
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(500); await pg.click('[data-act=voices]'); await pg.wait_for_timeout(500)
        print('settings → voices:', await pg.inner_text('.sheet.on h3'))
        print('errors:', errs[:5]); await b.close()
asyncio.run(main())
