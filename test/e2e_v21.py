"""2.1 features: Sampler course (label, periodic table, balancing, words, audio, gloss), vocabulary reviews,
formula answers, and the personal scheduler."""
import asyncio, json, re
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
STEP = "(() => { const c = Engram.Player._cur(); if (!c) return null; if (c.finished) return {finished:true}; const e = c.queue[c.index]; return e.card ? {card:true} : {step: Object.assign({}, e.step, {_vocab: undefined, _optionAudio: undefined}), retry: !!e.retry, kind: c.kind}; })()"
errs=[]; shots=set()
async def shot(pg, name):
    if name not in shots: shots.add(name); await pg.wait_for_timeout(300); await pg.screenshot(path=OUT+name+'.png')
async def fbc(pg):
    await pg.wait_for_selector('.fb.on .btn.primary', timeout=6000); await pg.wait_for_timeout(380); await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(450)
async def click_pct(pg, sel, x, y):
    b = await pg.locator(sel).bounding_box(); await pg.mouse.click(b['x'] + b['width'] * x / 100, b['y'] + b['height'] * y / 100)
async def answer(pg, s, wrong=False):
    t = s['type']
    if t == 'choice':
        ans = s['answer'] if isinstance(s['answer'], list) else [s['answer']]
        for i in ([j for j in range(len(s['options'])) if j not in ans][:1] if wrong else ans): await pg.click(f'.opt[data-o="{i}"]')
    elif t == 'truefalse': await pg.click(f'.opt[data-v="{1 if (s["answer"] != wrong) else 0}"]')
    elif t == 'input':
        if s.get('math'):
            await pg.fill('.sbody input', '3x^2 + 2x' if wrong else '2 + 3*x^2'); await pg.wait_for_timeout(200); await shot(pg, 'v21-formula' + ('-bad' if wrong else ''))
        else:
            m = (s.get('mistakes') or [{}])[0].get('answer')
            await pg.fill('.sbody input', str(m if (wrong and m is not None) else 999 if wrong else s['answer']))
    elif t in ('order', 'build'):
        for i in range(len(s['items']) if t == 'order' else len(s['answer'])): await pg.click(f'.bank .chip[data-b="{i}"]')
    elif t == 'cloze':
        for i in range(len(re.findall(r'\{\{', s['text']))): await pg.click(f'.bank .chip[data-b="{i}"]')
    elif t == 'match':
        for i in range(len(s['pairs'])): await pg.click(f'.opt[data-l="{i}"]'); await pg.click(f'.opt[data-r="{i}"]'); await pg.wait_for_timeout(120)
        return 'auto'
    elif t == 'label' and s.get('mode') != 'name':
        for k in range(s.get('ask') or len(s['targets'])):
            name = await pg.inner_text('.lbl-ask b')
            tg = next(x for x in s['targets'] if x['label'] == name)
            if wrong and k == 0: await click_pct(pg, '.lblimg', 50, 50 if tg['y'] < 40 else 3.5)
            else: await click_pct(pg, '.lblimg', tg['x'], tg['y'])
            await pg.wait_for_timeout(1000 if (wrong and k == 0) else 350)
            if k == 1: await shot(pg, 'v21-label-tap')
        return 'auto'
    elif t == 'label':
        for i, tg in enumerate(s['targets']):
            await pg.click(f'.pin[data-t="{i}"]'); await pg.click(f'.bank .chip:text-is("{tg["label"]}")')
        await shot(pg, 'v21-label-name')
    elif t == 'element':
        if not s.get('answer'):
            await pg.click('.el[data-z="8"]'); await shot(pg, 'v21-element-explore'); return 'continue'
        z = await pg.evaluate(f"EngramChem.element({json.dumps(s['answer'])}).z")
        await pg.click(f'.el[data-z="{1 if wrong else z}"]'); await shot(pg, 'v21-element')
    elif t == 'balance':
        if wrong:
            await pg.click('[data-d="1"][data-i="0"]')
        else:
            sol = await pg.evaluate(f"EngramChem.solveBalance({json.dumps(s['reactants'])}, {json.dumps(s['products'])})")
            for i, k in enumerate(sol):
                for _ in range(k - 1): await pg.click(f'[data-d="1"][data-i="{i}"]')
            if sol == [1] * len(sol): await pg.click('[data-d="1"][data-i="0"]'); await pg.click('[data-d="-1"][data-i="0"]')
        await shot(pg, 'v21-balance' + ('-bad' if wrong else ''))
async def draw_chars(pg, chars):  # 2.3 write steps: trace each stroke along its median
    for ch in chars:
        await pg.wait_for_timeout(600)
        data = json.loads(await pg.evaluate(f"fetch(Engram.url('engram.sampler','strokes/{ch}.json')).then(r=>r.text())"))
        box = await pg.locator('.hzw svg').first.bounding_box(); sc = (box['width'] - 28) / 1024
        for med in data['medians']:
            pts = [(box['x'] + 14 + x * sc, box['y'] + 14 + (900 - y) * sc) for x, y in med]
            await pg.mouse.move(*pts[0]); await pg.mouse.down()
            for q in pts[1:]: await pg.mouse.move(*q, steps=4)
            await pg.mouse.up(); await pg.wait_for_timeout(260)
async def play(pg, wrong_ids=()):
    done=set(); n=0
    for _ in range(80):
        if await pg.locator('.cpwrap').count():  # 2.3 checkpoint pause: keep going
            await shot(pg, 'checkpoint') if 'shot' in globals() else None; await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(420); continue
        info = await pg.evaluate(STEP)
        if info is None or info.get('finished'): return n
        n += 1
        if info.get('card'):
            await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(650); await pg.click('.grades [data-g="3"]'); await pg.wait_for_timeout(420); continue
        s = info['step']; t = s['type']
        await shot(pg, 'v21-step-' + t + ('-' + s['label'].split()[0].lower() if s.get('label') else ''))
        if t in ('text', 'words') or (t == 'graph' and 'goal' not in s) or (t == 'page' and not s.get('graded')):
            if t == 'words':
                await pg.click('.audbtn >> nth=0'); await pg.wait_for_timeout(200)
            await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450); continue
        wrong = s['id'] in wrong_ids and s['id'] not in done and not info['retry']
        if wrong: done.add(s['id'])
        if t == 'write':
            await draw_chars(pg, [c for c in (s.get('chars') or '') if '\u3400' <= c <= '\u9fff']); r = 'auto'
        else: r = await answer(pg, s, wrong)
        if r == 'continue': await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450); continue
        if r != 'auto':
            if await pg.evaluate("document.querySelector('#player .pfoot .btn').disabled"): errs.append('check disabled at ' + s['id'])
            await pg.click('#player .pfoot .btn')
        await pg.wait_for_selector('.fb.on .btn.primary', timeout=6000)
        await shot(pg, 'v21-fb-' + t + ('-bad' if wrong else '') + ('-' + info['kind']))
        await fbc(pg)
    errs.append('play() did not finish')
async def close_done(pg):
    await pg.wait_for_timeout(700)
    await pg.evaluate("(() => { const b = document.querySelectorAll('#player .pfoot .btn'); if (b.length) b[b.length-1].click(); })()"); await pg.wait_for_timeout(500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
        pg.on('console', lambda msg: errs.append('console.'+msg.type+': '+msg.text) if msg.type in ('error','warning') else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(700)
        folders = await pg.evaluate("JSON.stringify(Engram.state().folders.map(f => f.name))"); print('folders:', folders)
        for lid in ['earth', 'chem', 'mandarin']:
            await pg.evaluate(f"Engram.Player.startLesson('engram.sampler','{lid}')"); await pg.wait_for_timeout(800)
            await play(pg, {'layers-tap', 'balance-water', 'find-number', 'liquid-layer'}); await close_done(pg)
        # formula question in the calculus course
        await pg.evaluate("Engram.Player.startLesson('engram.calculus-first-look','power-rule')"); await pg.wait_for_timeout(800)
        await play(pg, {'pr-formula'}); await close_done(pg)
        S = json.loads(await pg.evaluate("JSON.stringify(Engram.state())"))
        vk = [k for k in S['srs'] if '|vocab|' in k]
        print('sampler lessons done:', sorted(S['progress']['engram.sampler'])); print('vocab items:', len(vk), sorted(set(k.split('|')[-1] for k in vk)))
        print('revlog entries:', len(S['revlog']), S['revlog'][:2])
        # gloss in the notebook + vocab list
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(300)
        await pg.click('[data-course="engram.sampler"]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'v21-course.png')
        await pg.click('[data-nb]'); await pg.wait_for_timeout(800); await pg.screenshot(path=OUT+'v21-notebook-vocab.png', full_page=True)
        await pg.click('details.nb >> nth=2'); await pg.wait_for_timeout(500)
        n_gl = await pg.locator('.nbbody .gl').count(); print('glossed words in notebook lesson:', n_gl)
        if n_gl: await pg.locator('.nbbody .gl').first.click(); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+'v21-gloss.png')
        # vocabulary review: make all due
        await pg.evaluate("(() => { const S = Engram.state(), t = Engram.today(); Object.keys(S.srs).forEach(k => { if (k.includes('|vocab|')) S.srs[k].due = t; else S.srs[k].due = EngramLogic.addDays(t, 30); }); Engram.save(true); Engram.refresh(); })()")
        await pg.click('[data-tab=review]'); await pg.wait_for_timeout(400); await pg.click('button[data-review=""]'); await pg.wait_for_timeout(900)
        kinds = await pg.evaluate("Engram.Player._cur().queue.map(e => e.step ? e.step.label : 'card')"); print('vocab review kinds:', sorted(set(kinds)), len(kinds))
        await play(pg, set()); await pg.wait_for_timeout(500); await close_done(pg)
        # personal scheduler: synthetic history
        await pg.evaluate("""(() => { const S = Engram.state(), L = EngramLogic, T = L.makeFsrs(L.fsrs.W.map((w,i) => i===20 ? 0.3 : i===8 ? 1.2 : w)), rnd = L.seeded(3); S.revlog = [];
          for (let i = 0; i < 160; i++) { let day = L.addDays('2026-01-01', i % 40), st = null; const g0 = rnd() < .2 ? 1 : 3; S.revlog.push(['x'+i, day, g0]); st = T.next(null, 0, g0);
            for (let r = 0; r < 4; r++) { const gap = L.fsrs.interval(L.fsrs.next(null,0,3).s * (r+1) * 2, .9); day = L.addDays(day, gap); const g = rnd() < T.retr(gap, st.s) ? 3 : 1; S.revlog.push(['x'+i, day, g]); st = T.next(st, gap, g); } }
          Engram.save(true); })()""")
        await pg.click('[data-tab=today]'); await pg.wait_for_timeout(300); await pg.click('[data-go=settings]'); await pg.wait_for_timeout(400)
        await pg.locator('[data-act=personal]').scroll_into_view_if_needed(); await pg.screenshot(path=OUT+'v21-personal-before.png')
        await pg.click('[data-act=personal]'); await pg.wait_for_selector('.sheet.on [data-x]', timeout=60000); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT+'v21-personal-result.png'); print('personal result:', (await pg.inner_text('.sheet.on .pres'))[:160].replace('\n', ' '))
        print('fitted params stored:', await pg.evaluate("!!Engram.state().settings.fsrsW"), '| active W0:', await pg.evaluate("EngramLogic.fsrs.W[0]"))
        await pg.click('.sheet.on [data-x]'); await pg.wait_for_timeout(400)
        await pg.reload(); await pg.wait_for_timeout(700); print('params survive reload:', await pg.evaluate("EngramLogic.fsrs.W[0] === Engram.state().settings.fsrsW[0]"))
        print('\n'.join(errs) or 'no errors')
        await b.close()
asyncio.run(main())
