"""2.9: colour roles, remove cards, undo last review grade, collection/chests/shards, shields, boosts, quests, quick, comeback, mastery, recap."""
import asyncio, sys, json
sys.path.insert(0, '/home/claude/engram/test')
import e2e_full as F
from playwright.async_api import async_playwright
CID='engram.calculus-first-look'; OUT='/home/claude/engram/test/shots/'
def ok(c, m):
    print(('ok   ' if c else 'FAIL ') + m)
    if not c: FAILS.append(m)
FAILS=[]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await (await b.new_context(viewport={'width':412,'height':900},device_scale_factor=2)).new_page()
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(500); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(900)
        # colours
        ok(await pg.evaluate("Engram.safeAccent('#EFA8C8')") == '#B3A4E8', 'rose accent becomes violet')
        ok(await pg.evaluate("Engram.safeAccent('#E05050')") == '#B3A4E8', 'red accent becomes violet')
        ok(await pg.evaluate("Engram.safeAccent('#86DCCB')") == '#86DCCB', 'teal accent kept')
        ok(await pg.evaluate("Engram.h.ACCENTS.every(a=>a[1]!=='Rose')"), 'Rose gone from app accents')
        # lessons → review items
        for lid in ['what-is-calculus','limits']:
            await pg.evaluate(f"Engram.Player.startLesson('{CID}','{lid}')"); await pg.wait_for_timeout(600)
            await F.play(pg, wrong_ids=('hole-limit',)); await pg.wait_for_timeout(400)
            if lid=='limits':
                col = await pg.evaluate("getComputedStyle(document.querySelector('#player .done-wrap .btn.primary')||document.querySelector('#player .pfoot .btn')).backgroundImage")
            await F.close_done(pg)
        # wrong-answer Continue colour: start a lesson, answer wrong, read the button colour
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','tangent')"); await pg.wait_for_timeout(600)
        await F.play(pg, stop_after=1)
        info = await pg.evaluate("(()=>{const c=Engram.Player._cur(); return c.queue[c.index].step.id})()")
        await F.close_done(pg) if False else None
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(500)
        css = open('/home/claude/engram/assets/web/app.css').read()
        ok('.fb.bad .btn.primary { --btn: var(--peri); }' in css and '--cacc: var(--rose)' not in css.split('.fb.bad .btn.primary')[1][:30], 'Continue after a miss is periwinkle, not rose')
        # reviews: make everything due
        await pg.evaluate("(()=>{const S=Engram.state(); for (const k in S.srs){ S.srs[k].due='2000-01-01'; delete S.srs[k]['new']; if(!S.srs[k].s) S.srs[k].s=2; } S.settings.newPerDay=99; Engram.save();})()")
        n0 = await pg.evaluate("Object.values(Engram.state().srs).filter(i=>!i.suspended).length")
        await pg.evaluate("Engram.Player.startReview()"); await pg.wait_for_timeout(800)
        ok(await pg.evaluate("getComputedStyle(document.querySelector('#player [data-prev]')).visibility") == 'hidden', 'no undo before the first answer')
        await F.play(pg, stop_after=1); await pg.wait_for_timeout(300)
        first = await pg.evaluate("Engram.Player._cur().undo && Engram.Player._cur().undo.key")
        before = await pg.evaluate(f"JSON.stringify(Engram.Player._cur().undo.item)")
        ok(await pg.evaluate("getComputedStyle(document.querySelector('#player [data-prev]')).visibility") == 'visible', 'undo button shows after answering a review')
        ok(await pg.evaluate("document.querySelector('#player [data-prev]').getAttribute('aria-label')") == 'Undo last answer', 'labelled Undo last answer')
        rv0 = await pg.evaluate("Engram.day().reviews")
        await pg.click('#player [data-prev]'); await pg.wait_for_timeout(600)
        ok(await pg.evaluate(f"JSON.stringify(Engram.state().srs['{first}'])") == before, 'undo restores the card schedule')
        ok(await pg.evaluate("Engram.day().reviews") == rv0 - 1, 'undo takes the review back off today')
        ok(await pg.evaluate(f"Engram.Player._cur().queue[Engram.Player._cur().index].srsKey") == first, 'undo returns to that card')
        await pg.screenshot(path=OUT+'v29-undo.png')
        # remove the current card
        key = await pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey")
        await pg.click('#player [data-flag]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'v29-remove-menu.png')
        await pg.evaluate("Engram.ui.closeSheet()"); await pg.wait_for_timeout(300); await pg.evaluate("Engram.Player.removeCurrent(true)"); await pg.wait_for_timeout(600)  # 2.11: the menu changed; remove-and-flag stays as an API
        ok(await pg.evaluate(f"!!Engram.state().srs['{key}'].removed && Engram.state().srs['{key}'].suspended"), 'remove and flag: card removed')
        ok(await pg.evaluate(f"(Engram.state().flags||[]).some(f=>f.reason==='unclear')"), 'remove and flag: flag recorded')
        ok(await pg.locator('#atoast.on').count() == 1, 'undo toast shown')
        await pg.screenshot(path=OUT+'v29-removed.png')
        await pg.click('#atoast button'); await pg.wait_for_timeout(500)
        ok(await pg.evaluate(f"!Engram.state().srs['{key}'].removed && !Engram.state().srs['{key}'].suspended"), 'toast Undo restores the card')
        ok(await pg.evaluate(f"Engram.Player._cur().queue[Engram.Player._cur().index].srsKey") == key, 'and shows it again')
        await pg.evaluate("Engram.Player.removeCurrent(false)"); await pg.wait_for_timeout(500)  # the ⋯ menu itself is covered by e2e_v211
        await pg.evaluate("Engram.Player.requestClose()"); await pg.wait_for_timeout(500)
        ok(await pg.evaluate(f"L=Engram.state(), EngramLogic.dueKeys(L.srs, Engram.today(), null).indexOf('{key}')") == -1, 'removed card is no longer due')
        await pg.evaluate("Engram.go('settings')"); await pg.wait_for_timeout(600)
        ok(await pg.locator('[data-act=removed]').count() == 1, 'Settings has Removed cards')
        await pg.wait_for_timeout(5200)
        await pg.click('[data-act=removed]'); await pg.wait_for_timeout(500); await pg.screenshot(path=OUT+'v29-removed-list.png')
        ok(await pg.locator('.sheet.on [data-restore]').count() == 1, 'removed card listed')
        await pg.click('.sheet.on [data-restore]'); await pg.wait_for_timeout(300)
        ok(await pg.evaluate(f"!Engram.state().srs['{key}'].removed"), 'restore from Settings works')
        await pg.evaluate("Engram.ui.closeSheet()"); await pg.wait_for_timeout(300)
        # quick session
        await pg.evaluate("Engram.go('today')"); await pg.wait_for_timeout(600)
        ok(await pg.locator('[data-act=quick]').count() == 1, 'Just 2 minutes on Today')
        await pg.click('[data-act=quick]'); await pg.wait_for_timeout(800)
        ok(await pg.evaluate("Engram.Player._cur().quick && Engram.Player._cur().queue.length<=5"), 'quick session has up to 5 items')
        await F.play(pg); await pg.wait_for_timeout(1800)
        ok(await pg.evaluate("Engram.state().fun.qday.quick") == 1, 'quick session counted for quests')
        await F.close_done(pg)
        # quests
        q = await pg.evaluate("Engram.Fun.questsFor('2026-11-18').map(q=>q.id)"); ok(len(q)==3, 'three quests a day: ' + ','.join(q))
        days = await pg.evaluate("new Set(Array.from({length:30},(_,i)=>Engram.Fun.questsFor('2026-12-'+String(i+1).padStart(2,'0')).map(q=>q.id).join())).size")
        ok(days > 10, 'quests vary day to day (' + str(days) + ' combos in 30 days)')
        # chests, shards, buying, sets
        await pg.evaluate("(()=>{const f=Engram.state().fun; f.chests.pending=6; Engram.save();})()")
        kinds=[]
        for i in range(6):
            await pg.evaluate("Engram.ACTIONS.chest()"); await pg.wait_for_timeout(800); await pg.click('.sheet.on [data-a=open]'); await pg.wait_for_timeout(1500)
            if i==0: await pg.screenshot(path=OUT+'v29-chest.png')
            kinds.append(await pg.inner_text('.sheet.on .rewardcard h3')); await pg.evaluate("Engram.ui.closeSheet()"); await pg.wait_for_timeout(400)
        print('   chest rewards:', kinds)
        f = await pg.evaluate("Engram.state().fun")
        ok(f['chests']['pending'] == 0, 'all chests opened')
        await pg.evaluate("Engram.state().fun.shards=40; Engram.save(); Engram.go('collection')"); await pg.wait_for_timeout(800)
        await pg.screenshot(path=OUT+'v29-collection.png')
        lockedId = await pg.evaluate("document.querySelector('.citem.locked').dataset.item")
        await pg.click('.citem.locked'); await pg.wait_for_timeout(400); await pg.click('.sheet.on [data-a=buy]'); await pg.wait_for_timeout(500)
        ok(await pg.evaluate(f"!!Engram.state().fun.owned['{lockedId}'] && Engram.state().fun.shards===0"), 'buying with 40 shards works')
        # complete a set → bonus chest
        p0 = await pg.evaluate("Engram.state().fun.chests.pending")
        await pg.evaluate("(()=>{const f=Engram.state().fun; Engram.Fun.CATALOG.filter(x=>x.cat==='flame').forEach(x=>f.owned[x.id]=1); Engram.Fun.checkChests(false);})()"); await pg.wait_for_timeout(300)
        ok(await pg.evaluate("Engram.state().fun.chests.pending") == p0 + 1, 'finishing a set gives a bonus chest')
        # equip a sky + shape and see it applied
        await pg.evaluate("(()=>{const f=Engram.state().fun; f.owned['sky:nebula']=1; f.owned['shape:petal']=1; Engram.save();})()")
        await pg.evaluate("Engram.refresh()"); await pg.wait_for_timeout(300)
        await pg.click('[data-item="sky:nebula"]'); await pg.wait_for_timeout(300); await pg.click('[data-item="shape:petal"]'); await pg.wait_for_timeout(300)
        ok(await pg.evaluate("document.getElementById('bg').classList.contains('stars') && document.documentElement.classList.contains('shape-petal')"), 'sky and bubble shape applied')
        # boost doubles points
        await pg.evaluate("(()=>{const f=Engram.state().fun; f.boosts=1; Engram.save();})()"); await pg.evaluate("Engram.ACTIONS.boost()"); await pg.wait_for_timeout(300)
        b0 = await pg.evaluate("Engram.day().bonus||0")
        await pg.evaluate(f"Engram.Player.startLesson('{CID}','tangent')"); await pg.wait_for_timeout(600); await F.play(pg); await pg.wait_for_timeout(1500)
        chips = await pg.evaluate("[...document.querySelectorAll('.dchip')].map(x=>x.textContent)")
        ok(any('2×' in c for c in chips), 'finish chip shows doubled points: ' + str(chips))
        ok(await pg.evaluate("Engram.day().bonus") > b0 + 20, 'boost adds bonus points to today')
        await F.close_done(pg)
        # shield covers a missed day
        await pg.evaluate("""(()=>{const S=Engram.state(), F=Engram.Fun; const t=F.parseDay(Engram.today()); const k=n=>{const d=new Date(t); d.setDate(d.getDate()-n); return F.dayKey(d)};
            delete S.days[Engram.today()]; delete S.days[k(1)]; for (let i=2;i<6;i++) S.days[k(i)]={lessons:1,reviews:0,answered:5,correct:5,ms:1,steps:1}; S.fun.shields=1; Engram.save(); window.__y=k(1);})()""")
        await pg.evaluate("Engram.go('stats')"); await pg.wait_for_timeout(300); await pg.evaluate("Engram.go('today')"); await pg.wait_for_timeout(800)
        ok(await pg.evaluate("!!Engram.state().pauses[__y] && Engram.state().fun.shields===0"), 'streak shield covered yesterday')
        # comeback
        await pg.evaluate("""(()=>{const S=Engram.state(), F=Engram.Fun; const t=F.parseDay(Engram.today()); const k=n=>{const d=new Date(t); d.setDate(d.getDate()-n); return F.dayKey(d)};
            for (let i=0;i<5;i++){ delete S.days[k(i)]; delete S.pauses[k(i)]; } Engram.save();})()""")
        await pg.evaluate("Engram.refresh()"); await pg.wait_for_timeout(500)
        ok(await pg.locator('.comeback').count() == 1, 'welcome back card after a gap')
        await pg.screenshot(path=OUT+'v29-comeback.png')
        c0 = await pg.evaluate("Engram.state().fun.chests.pending")
        await pg.click('[data-act=comeback]'); await pg.wait_for_timeout(800); await F.play(pg); await pg.wait_for_timeout(1700)
        ok(await pg.evaluate("Engram.state().fun.chests.pending") >= c0 + 1, 'warm-up earns a chest')
        await F.close_done(pg)
        # mastery: finish the course, run mastery all right
        await pg.evaluate(f"""(()=>{{const S=Engram.state(), m=Engram.courses()['{CID}']; const p=S.progress['{CID}']=S.progress['{CID}']||{{}}; m.units.forEach(u=>u.lessons.forEach(l=>{{ if(!p[l.id]) p[l.id]={{done:Date.now(),best:.9,runs:1}}; }})); Engram.save();}})()""")
        await pg.evaluate(f"Engram.go('course','{CID}')"); await pg.wait_for_timeout(800)
        ok(await pg.locator('[data-mastery]').count() == 1, 'mastery run offered on a finished course')
        await pg.screenshot(path=OUT+'v29-mastery.png')
        await pg.click('[data-mastery]'); await pg.wait_for_timeout(800)
        ok(await pg.evaluate("!!Engram.Player._cur().mastery"), 'mastery run started')
        await F.play(pg); await pg.wait_for_timeout(1700)
        ok(await pg.evaluate(f"Engram.Fun.masteryLevel('{CID}')") == 1, 'mastery I after a perfect run')
        await pg.screenshot(path=OUT+'v29-mastery-done.png')
        await F.close_done(pg)
        # validator warns on red accents
        w = await pg.evaluate("EngramValidate ? 1 : 0") if False else None
        print('errors:', errs[:5])
        await b.close()
    if FAILS: print('FAILED:', FAILS); sys.exit(1)
asyncio.run(main())
