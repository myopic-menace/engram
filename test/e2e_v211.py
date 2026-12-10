"""2.11: the ⋯ menu on review cards: edit (wording, explanation, note; flashcard front/back), undo edits, flag, skip until tomorrow, card info, delete."""
import asyncio, sys
sys.path.insert(0, '/home/claude/engram/test')
import e2e_full as F
from playwright.async_api import async_playwright
CID='engram.calculus-first-look'; OUT='/home/claude/engram/test/shots/'; FAILS=[]
def ok(c, m):
    print(('ok   ' if c else 'FAIL ') + m)
    if not c: FAILS.append(m)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await (await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        for lid in ['what-is-calculus','limits']:
            await pg.evaluate(f"Engram.Player.startLesson('{CID}','{lid}')"); await pg.wait_for_timeout(600); await F.play(pg); await pg.wait_for_timeout(300); await F.close_done(pg)
        # lessons keep the flag
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','tangent')"); await pg.wait_for_timeout(600)
        await F.play(pg, stop_after=1); await pg.wait_for_timeout(300)
        ok(await pg.evaluate("document.querySelector('#player [data-flag]').dataset.mode") in (None,'flag'), 'lessons still show the flag')
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(400)
        await pg.evaluate("(()=>{const S=Engram.state(); for (const k in S.srs){ S.srs[k].due='2000-01-01'; delete S.srs[k]['new']; if(!S.srs[k].s) S.srs[k].s=4; S.srs[k].reps=S.srs[k].reps||2; S.srs[k].last='2026-11-01'; } Engram.save();})()")
        await pg.evaluate("Engram.Player.startReview()"); await pg.wait_for_timeout(800)
        # get to a question (not a card) whose text we can edit
        mode = await pg.evaluate("document.querySelector('#player [data-flag]').dataset.mode")
        ok(mode == 'menu', 'reviews show the ⋯ button')
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400)
        labels = await pg.evaluate("[...document.querySelectorAll('.sheet.on .mopt')].map(x=>x.textContent)")
        print('   menu:', labels)
        ok(labels == ['Edit card','Flag for fixing','Skip until tomorrow','Card info','Delete card'], 'menu has the five options')
        await pg.screenshot(path=OUT+'v211-menu.png')
        await pg.click('.sheet.on .mopt >> nth=0'); await pg.wait_for_timeout(500)
        key = await pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey")
        typ = await pg.evaluate("(()=>{const e=Engram.Player._cur().queue[Engram.Player._cur().index]; return e.card?'card':e.step.type})()")
        print('   editing', key, typ)
        await pg.screenshot(path=OUT+'v211-edit.png')
        if typ == 'card':
            await pg.fill('[data-ed=front]', 'My own front'); 
        else:
            await pg.fill('[data-ed=prompt]', 'My clearer wording of this question?' if typ!='cloze' else (await pg.input_value('[data-ed=prompt]')) + ' (edited)')
        await pg.fill('[data-ed=note]', 'Remember: think of the speedometer.')
        await pg.click('.sheet.on [data-a=save]'); await pg.wait_for_timeout(700)
        ed = await pg.evaluate(f"Engram.state().edits['{key}']"); ok(ed and ed.get('note','').startswith('Remember'), 'edit saved with note')
        body = await pg.inner_text('#player .pbody')
        ok(('My clearer wording' in body) or ('My own front' in body) or ('(edited)' in body), 'card shows the new wording right away')
        ok(await pg.evaluate("(()=>{const e=Engram.Player._cur().queue[Engram.Player._cur().index]; return ((e.step&&e.step.explain)||(e.card&&e.card.back)||'').indexOf('think of the speedometer')>=0})()"), 'note is attached to what shows after answering')
        await F.play(pg, stop_after=1); await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT+'v211-note.png')
        # reload state → edits apply in a fresh session too
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(400)
        await pg.evaluate(f"Engram.state().srs['{key}'].due='2000-01-01'; Engram.save()")
        txt = await pg.evaluate(f"(async()=>{{ return null }})()")
        # undo edits from the menu
        await pg.evaluate("Engram.Player.startReview()"); await pg.wait_for_timeout(800)
        for i in range(12):
            if await pg.evaluate(f"Engram.Player._cur().queue[Engram.Player._cur().index].srsKey") == key: break
            await F.play(pg, stop_after=1); await pg.wait_for_timeout(300)
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400)
        labels2 = await pg.evaluate("[...document.querySelectorAll('.sheet.on .mopt')].map(x=>x.textContent)")
        ok('Undo my edits' in labels2, 'edited card offers Undo my edits')
        await pg.click('.sheet.on .mopt >> text=Undo my edits'); await pg.wait_for_timeout(500)
        ok(await pg.evaluate(f"!Engram.state().edits['{key}']"), 'edits cleared')
        await pg.click('#atoast button'); await pg.wait_for_timeout(400)
        ok(await pg.evaluate(f"!!Engram.state().edits['{key}']"), 'toast Undo brings the edits back')
        # card info
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400); await pg.click('.sheet.on .mopt >> text=Card info'); await pg.wait_for_timeout(400)
        info = await pg.inner_text('.sheet.on'); ok('Next due' in info and 'Reviews' in info and 'Edited by you' in info, 'card info sheet')
        await pg.screenshot(path=OUT+'v211-info.png')
        await pg.evaluate("Engram.ui.closeSheet()"); await pg.wait_for_timeout(400)
        # skip until tomorrow
        k2 = await pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey")
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400); await pg.click('.sheet.on .mopt >> text=Skip until tomorrow'); await pg.wait_for_timeout(500)
        due = await pg.evaluate(f"Engram.state().srs['{k2}'].due"); tom = await pg.evaluate("(()=>{const d=new Date(); d.setDate(d.getDate()+1); return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()")
        ok(due == tom, 'skip sets it due tomorrow')
        ok(await pg.evaluate(f"!Engram.Player._cur().queue.slice(Engram.Player._cur().index).some(e=>e.srsKey==='{k2}')") or await pg.evaluate("!!Engram.Player._cur().finished"), 'skipped card leaves this session')
        await pg.click('#atoast button'); await pg.wait_for_timeout(400)
        ok(await pg.evaluate(f"Engram.state().srs['{k2}'].due") == '2000-01-01', 'Undo puts it back')
        # delete (start a fresh review if this one ran out of cards)
        if await pg.evaluate("!Engram.Player._cur() || Engram.Player._cur().finished || !Engram.Player._cur().queue[Engram.Player._cur().index]"):
            await pg.evaluate("Engram.Player.requestClose(); (()=>{const S=Engram.state(); for (const k in S.srs) if(!S.srs[k].removed) S.srs[k].due='2000-01-01'; Engram.save();})(); Engram.Player.startReview()"); await pg.wait_for_timeout(900)
        k3 = await pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey")
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400); await pg.click('.sheet.on .mopt.danger'); await pg.wait_for_timeout(500)
        ok(await pg.evaluate(f"!!Engram.state().srs['{k3}'].removed"), 'Delete card removes it (restorable in Settings)')
        # flag still works from the menu
        if await pg.evaluate("!Engram.Player._cur() || Engram.Player._cur().finished || !Engram.Player._cur().queue[Engram.Player._cur().index]"):
            await pg.evaluate("Engram.Player.requestClose(); (()=>{const S=Engram.state(); for (const k in S.srs) if(!S.srs[k].removed) S.srs[k].due='2000-01-01'; Engram.save();})(); Engram.Player.startReview()"); await pg.wait_for_timeout(900)
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400); await pg.click('.sheet.on .mopt >> text=Flag for fixing'); await pg.wait_for_timeout(500)
        ok(await pg.locator('.sheet.on .flagr, .sheet.on [data-reason]').count() > 0, 'Flag for fixing opens the flag sheet')
        print('errors:', errs[:5]); await b.close()
    if FAILS: print('FAILED:', FAILS); sys.exit(1)
asyncio.run(main())
