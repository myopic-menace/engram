"""Plays the whole sample course in the preview (some answers wrong on purpose), then a review session, weak-spot practice,
resume, rest days and the notebook. Answers are taken from the step the app actually shows (variants / random numbers)."""
import asyncio, json, re
from playwright.async_api import async_playwright
OUT='/home/claude/engram/test/shots/'
CID='engram.calculus-first-look'
GOAL_SET = {'hole-explore': ('a', 1.03), 'flat-tangent': ('p', 1), 'riemann': ('n', 60)}
WRONG_ONCE = {'which-question', 'limit-tf', 'pr-input', 'hole-limit'}
STEP = "(() => { const c = Engram.Player._cur(); if (!c) return null; if (c.finished) return {finished:true}; const e = c.queue[c.index]; return e.card ? {card:true, retry: !!e.retry} : {step: e.step, retry: !!e.retry, kind: c.kind}; })()"
shots=set(); errs=[]
async def shot(pg, name):
    if name not in shots: shots.add(name); await pg.wait_for_timeout(250); await pg.screenshot(path=OUT+name+'.png')
async def fb_continue(pg):
    await pg.wait_for_selector('.fb.on .btn.primary', timeout=5000); await pg.wait_for_timeout(380)
    await pg.click('.fb.on .btn.primary'); await pg.wait_for_timeout(450)
async def answer(pg, s, wrong=False):
    t = s['type']
    if t == 'choice':
        ans = s['answer'] if isinstance(s['answer'], list) else [s['answer']]
        picks = [i for i in range(len(s['options'])) if i not in ans][:1] if wrong else ans
        for i in picks: await pg.click(f'.opt[data-o="{i}"]')
    elif t == 'truefalse':
        v = (not s['answer']) if wrong else s['answer']; await pg.click(f'.opt[data-v="{1 if v else 0}"]')
    elif t == 'input':
        m = (s.get('mistakes') or [{}])[0].get('answer')
        await pg.fill('.sbody input', str(m if (wrong and m is not None) else 999 if wrong else s['answer']))
    elif t in ('order', 'build'):
        for i in range(len(s['items']) if t == 'order' else len(s['answer'])): await pg.click(f'.bank .chip[data-b="{i}"]')
    elif t == 'cloze':
        for i in range(len(re.findall(r'\{\{', s['text']))): await pg.click(f'.bank .chip[data-b="{i}"]')
    elif t == 'match':
        for i in range(len(s['pairs'])):
            await pg.click(f'.opt[data-l="{i}"]'); await pg.click(f'.opt[data-r="{i}"]'); await pg.wait_for_timeout(120)
        return 'auto'
    elif t == 'explain':
        await pg.fill('.sbody textarea', 'Speed times a little time is a thin rectangle; add them all up.')
        await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450); await shot(pg, 'step-explain-compare')
        for i in range(len(s.get('points', []))): await pg.click(f'[data-pt="{i}"]')
        await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450)
        return 'done'
    elif t == 'graph':
        name, val = GOAL_SET[s['id']]; idx = [p['name'] for p in s['params']].index(name)
        await pg.evaluate(f'''() => {{ const el = document.querySelector('.sbody [data-p="{idx}"]'); el.value = {val}; el.dispatchEvent(new Event('input', {{bubbles:true}})); }}''')
    elif t == 'page':
        fr = pg.frame_locator('iframe.pageframe')
        for a in [-1.8, 0.6, 2.1]:
            await fr.locator('#s').evaluate(f'(el) => {{ el.value = {a*a-1}; el.dispatchEvent(new Event("input")); }}')
            await fr.locator('#go').click(); await pg.wait_for_timeout(150)
        return 'auto'
async def play(pg, wrong_ids=(), stop_after=None):
    done_wrong=set(); n=0
    for _ in range(60):
        if await pg.locator('.cpwrap').count():  # 2.3 checkpoint pause: keep going
            await shot(pg, 'checkpoint') if 'shot' in globals() else None; await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(420); continue
        info = await pg.evaluate(STEP)
        if info is None or info.get('finished'): return n
        if stop_after is not None and n >= stop_after: return n
        n += 1
        if info.get('card'):
            await shot(pg, 'card-front'); await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(650); await shot(pg, 'card-back')
            await pg.click('.grades [data-g="3"]'); await pg.wait_for_timeout(420); continue
        s = info['step']; t = s['type']
        await shot(pg, 'step-' + t + ('-predict' if s.get('predict') else ''))
        if t == 'text' or (t == 'graph' and 'goal' not in s) or (t == 'page' and not s.get('graded')):
            if t == 'page': await pg.wait_for_timeout(700)
            await pg.click('#player .pfoot .btn'); await pg.wait_for_timeout(450); continue
        wrong = s['id'] in wrong_ids and s['id'] not in done_wrong and not info['retry']
        if wrong: done_wrong.add(s['id'])
        r = await answer(pg, s, wrong)
        if r == 'done': continue
        if r != 'auto':
            if await pg.evaluate("document.querySelector('#player .pfoot .btn').disabled"): errs.append('check disabled at ' + s['id'])
            await pg.click('#player .pfoot .btn')
        await pg.wait_for_selector('.fb.on .btn.primary', timeout=5000)
        await shot(pg, 'fb-' + t + ('-bad' if wrong else '') + ('-predict' if s.get('predict') else '') + ('-review' if info['kind'] == 'review' else ''))
        await fb_continue(pg)
    errs.append('play() did not finish'); return n
async def close_done(pg):
    await pg.wait_for_timeout(700)
    await pg.evaluate("(() => { const b = document.querySelectorAll('#player .pfoot .btn'); if (b.length) b[b.length-1].click(); })()"); await pg.wait_for_timeout(500)
async def main():
    m = json.load(open('/home/claude/engram/course-src/calculus-first-look/course.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width':412,'height':900}, device_scale_factor=2); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
        pg.on('console', lambda msg: errs.append('console.'+msg.type+': '+msg.text) if msg.type in ('error','warning') else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(600)
        await pg.screenshot(path=OUT+'today-plan.png')
        # ---- resume: leave lesson 1 after 3 steps, come back
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','what-is-calculus')"); await pg.wait_for_timeout(700)
        await play(pg, stop_after=3)
        await pg.click('#player [data-x]'); await pg.wait_for_timeout(500)
        r = json.loads(await pg.evaluate("JSON.stringify(Engram.state().resume)")); print('resume saved:', r['lid'], 'left', len(r['rest']), 'done', r['done'])
        await pg.screenshot(path=OUT+'today-resume.png')
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','what-is-calculus')"); await pg.wait_for_timeout(700)
        s = await pg.evaluate(STEP); print('resumed at:', s['step']['id'])
        # ---- play everything
        first = True
        for u in m['units']:
            for les in u['lessons']:
                if not first: await pg.evaluate(f"Engram.Player.startLesson('{CID}','{les['id']}')"); await pg.wait_for_timeout(700)
                first = False
                await play(pg, WRONG_ONCE); await pg.wait_for_timeout(600)
                if les['id'] == 'what-is-calculus': await pg.screenshot(path=OUT+'lesson-done.png')
                await close_done(pg)
        S = json.loads(await pg.evaluate("JSON.stringify(Engram.state())"))
        srs = S['srs']; new = [k for k,v in srs.items() if v.get('new')]
        print('lessons done', len(S['progress'][CID]), '| review items', len(srs), '| new (cards / over cap)', len(new), '| miss', S['miss'], '| resume', S['resume'])
        print('sample items:', {k.split('|')[-1]: (v.get('due'), round(v.get('s',0),2)) for k,v in list(srs.items())[:4]}, '| intro', S['intro'])
        assert not any('predict-speed' in k for k in srs), 'predict step must not enter review'
        # ---- review: make everything due
        await pg.evaluate("(() => { const S = Engram.state(), t = Engram.today(); Object.values(S.srs).forEach(it => { it.due = t; if (it.last) it.last = EngramLogic.addDays(t, -3); }); Engram.save(true); Engram.refresh(); })()")
        await pg.click('[data-tab=review]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'review-tab.png', full_page=True)
        await pg.click('button[data-review=""]'); await pg.wait_for_timeout(800)
        v = await pg.evaluate("(() => { const c = Engram.Player._cur(); const e = c.queue.find(e => e.step && e.step.id === 'hole-limit'); return e ? e.step._vi + ': ' + e.step.prompt.slice(0, 60) : 'not in this batch'; })()"); print('hole-limit variant in review:', v)
        await play(pg, {'limit-tf'}); await pg.wait_for_timeout(600); await pg.screenshot(path=OUT+'review-done.png'); await close_done(pg)
        S = json.loads(await pg.evaluate("JSON.stringify(Engram.state())")); d = list(S['days'].values())[0]
        print('after review: reviews', d['reviews'], 'rv', d.get('rv'), 'rvOk', d.get('rvOk'), '| miss', S['miss'])
        # ---- weak spots practice
        await pg.click('[data-tab=review]'); await pg.wait_for_timeout(400)
        if await pg.query_selector('[data-act=weak]'):
            await pg.click('[data-act=weak]'); await pg.wait_for_timeout(800); await pg.screenshot(path=OUT+'weak-practice.png'); await play(pg); await close_done(pg)
            print('miss after practice:', json.loads(await pg.evaluate("JSON.stringify(Engram.state().miss)")))
        # ---- rest days
        await pg.click('[data-tab=today]'); await pg.wait_for_timeout(300); await pg.click('[data-go=settings]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'settings.png', full_page=True)
        await pg.click('[data-act=pause]'); await pg.wait_for_timeout(450); await pg.screenshot(path=OUT+'pause-menu.png'); await pg.click('.sheet.on .mopt >> nth=1'); await pg.wait_for_timeout(500)
        print('pauses:', await pg.evaluate("JSON.stringify(Engram.state().pauses)"))
        await pg.click('[data-set=retention][data-v="0.85"]'); await pg.wait_for_timeout(300); print('retention:', await pg.evaluate("Engram.state().settings.retention"))
        # ---- notebook
        await pg.click('[data-tab=library]'); await pg.wait_for_timeout(300); await pg.click('[data-course]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'course-after.png')
        await pg.click('[data-nb]'); await pg.wait_for_timeout(700); await pg.click('details.nb >> nth=0'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'notebook.png')
        await pg.fill('.search input', 'tangent'); await pg.wait_for_timeout(500); print('notebook matches for "tangent":', await pg.locator('details.nb').count()); await pg.screenshot(path=OUT+'notebook-search.png')
        await pg.click('[data-tab=stats]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'stats.png', full_page=True)
        await pg.click('[data-tab=today]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'today-after.png')
        print('\n'.join(errs) or 'no errors')
        await b.close()
if __name__ == "__main__": asyncio.run(main())
