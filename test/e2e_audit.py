"""Regression checks from the 2.19.1 audit: saving, flashcards, reviews and lesson flow.
Starts its own preview server. Run: python3 test/e2e_audit.py [name ...]   (exits 1 when a check fails)"""
import base64, json, multiprocessing, os, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = ''  # set per check: each has its own preview server
BIO, CALC = 'ev.biology2', 'engram.calculus-first-look'
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==')
HIDE = "h => { Object.defineProperty(document, 'hidden', { value: h, configurable: true }); document.dispatchEvent(new Event('visibilitychange')); }"
CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


def st(pg, js='S'):
    return pg.evaluate('() => { const S = Engram.state(); return JSON.parse(JSON.stringify(%s === undefined ? null : %s)); }' % (js, js))


def deck(pg, cards, title='Dinosaurs'):
    return pg.evaluate('''([t, cards]) => { const id = Engram.Decks.create(t), S = Engram.state();
      cards.forEach((c, i) => { const card = Object.assign({ id: 'c' + i }, c); Engram.courses()[id].cards.push(card); });
      Engram.Decks.plan(id); Engram.Bridge.call('saveDeck', { deck: JSON.stringify(Engram.courses()[id]) }); Engram.save(true); return id; }''', [title, cards])


@check
def card_kept_while_picking_a_picture(pg):
    d = deck(pg, [])
    pg.evaluate("d => Engram.go('card', d + '|')", d); pg.wait_for_timeout(400)
    pg.fill('#view [data-f=front]', 'Trilobite')
    with pg.expect_file_chooser() as fc:
        pg.click('#view [data-pic]')
    pg.evaluate(HIDE, True); pg.wait_for_timeout(50); pg.evaluate(HIDE, False)  # the picker covers the app
    fc.value.set_files({'name': 'a.png', 'mimeType': 'image/png', 'buffer': PNG}); pg.wait_for_timeout(500)
    assert pg.input_value('#view [data-f=front]') == 'Trilobite', 'the name was cleared'
    assert pg.locator('#view .dpic.has').count() == 1, 'the picture is not on screen'
    pg.fill('#view [data-f=back]', 'Old sea animal'); pg.click('#view [data-next]'); pg.wait_for_timeout(200)
    cards = json.loads(urllib.request.urlopen(URL + 'courses/%s/course.json' % d).read())['cards']
    assert len(cards) == 1 and cards[0]['img'] and cards[0]['back'] == 'Old sea animal', cards
    assert pg.input_value('#view [data-f=front]') == '', 'the next card should start empty'


@check
def picture_saved_even_if_app_dies(pg):
    d = deck(pg, [{'front': 'Fern', 'back': 'A plant'}])
    pg.evaluate("d => Engram.go('card', d + '|c0')", d); pg.wait_for_timeout(400)
    with pg.expect_file_chooser() as fc:
        pg.click('#view [data-pic]')
    fc.value.set_files({'name': 'a.png', 'mimeType': 'image/png', 'buffer': PNG}); pg.wait_for_timeout(400)
    cards = json.loads(urllib.request.urlopen(URL + 'courses/%s/course.json' % d).read())['cards']
    assert cards[0].get('img'), 'the picture was only on screen, not saved'


@check
def typed_list_survives_leaving(pg):
    d = deck(pg, [])
    pg.evaluate("d => Engram.go('cardlist', d)", d); pg.wait_for_timeout(400)
    pg.fill('#view textarea', 'Fern - A plant\nMoss'); pg.evaluate('document.activeElement.setSelectionRange(3, 3)')
    pg.evaluate(HIDE, True); pg.evaluate(HIDE, False); pg.wait_for_timeout(100)
    assert pg.evaluate("document.activeElement.tagName + ':' + document.activeElement.selectionStart") == 'TEXTAREA:3', 'the cursor was lost'


@check
def undo_delete_after_refresh(pg):
    d = deck(pg, [{'front': 'Fern', 'back': 'A plant'}, {'front': 'Moss', 'back': 'Small plant'}])
    pg.evaluate("d => { Engram.go('deck', d); Engram.go('card', d + '|c0'); }", d); pg.wait_for_timeout(400)
    pg.click('#view [data-del]'); pg.wait_for_timeout(300)
    pg.evaluate("Engram.afterImport({ ok: true, id: 'x' })"); pg.wait_for_timeout(100)  # rereads every course from disk
    pg.click('#atoast button'); pg.wait_for_timeout(200)
    assert [c['id'] for c in pg.evaluate("d => Engram.courses()[d].cards", d)] == ['c0', 'c1']


@check
def unfinished_or_missing_cards_are_not_due(pg):
    d = deck(pg, [{'front': 'Fern', 'back': 'A plant'}, {'front': 'Moss', 'back': 'Small plant'}])
    assert pg.evaluate('d => Engram.dueCount(d)', d) == 2
    pg.evaluate("d => { const c = Engram.courses()[d].cards; c[0].back = ''; Engram.state().srs[d + '|card|gone'] = { due: Engram.today(), new: 1 }; Engram.state().srs[d + '|card|gone2'] = { due: Engram.today(), new: 1, suspended: true }; Engram.go('review'); }", d)
    pg.wait_for_timeout(1200)  # numbers count up
    assert pg.evaluate('d => Engram.dueCount(d)', d) == 1
    assert pg.inner_text('#view .ring .val') == '1'
    assert pg.locator('#view .statgrid b').nth(1).inner_text() == '1', 'in memory counts cards that are never shown'


@check
def by_course_leaves_out_archived_and_removed(pg):
    pg.evaluate('''([a, b]) => { const S = Engram.state(), t = Engram.today(); const add = (k, o) => S.srs[k] = Object.assign({ due: t, new: 1 }, o);
      const L = Engram.courses(), ids = c => L[c].units[0].lessons[0].id;
      add(a + '|' + ids(a) + '|x1'); add(a + '|' + ids(a) + '|x2', { suspended: true, removed: t }); add(b + '|' + ids(b) + '|y1'); S.meta[b].archived = true; Engram.go('review'); }''', [BIO, CALC])
    pg.wait_for_timeout(300)
    assert pg.locator('#view .statgrid b').nth(1).inner_text() == '1'
    assert pg.locator('#view .rowlist [data-review]').count() == 0


@check
def removed_cards_leave_weak_spots(pg):
    n = pg.evaluate('''c => { const S = Engram.state(), k = c + '|' + Engram.courses()[c].units[0].lessons[0].id + '|q'; S.srs[k] = { due: Engram.today(), new: 1, suspended: true, removed: Engram.today() }; S.miss[k] = 3; return Engram.weakKeys().length; }''', BIO)
    assert n == 0


@check
def flag_hold_in_a_first_lesson(pg):
    r = pg.evaluate('''async c => { const S = Engram.state(), lid = Engram.courses()[c].units[0].lessons[0].id, les = await Engram.loadLesson(c, lid);
      const q = les.steps.filter(s => Engram.Player.isGraded(s) && !s.predict && !s.pool && s.review !== false)[0], k = c + '|' + lid + '|' + q._key;
      S.flags.push({ k: k, hold: true, day: Engram.today(), prompt: '', reason: 'wrong' });
      const first = {}; first[q._key] = 3; Engram.addLessonToSrs(c, les, first); return S.srs[k]; }''', CALC)
    assert r and r.get('suspended') and r.get('flagHeld'), r


@check
def audio_buttons_keep_their_word(pg):
    r = pg.evaluate('''() => { const said = []; Engram.Audio.play = s => said.push(s.text); const host = document.createElement('div'); document.body.appendChild(host);
      for (let i = 0; i < 400; i++) Engram.Audio.html({ text: 'w' + i, lang: 'es' }, 'x');
      host.innerHTML = Engram.Audio.html({ text: 'A', lang: 'es' }, 'x') + Engram.Audio.html({ text: 'B', lang: 'es' }, 'x');
      host.querySelectorAll('.audbtn:not(.slow)').forEach(b => b.click()); return said; }''')
    assert r == ['A', 'B'], r


@check
def leaving_with_the_answer_showing(pg):
    pg.evaluate('''c => { const m = Engram.courses()[c]; Engram.Player.startLesson(c, m.units[0].lessons[0].id); }''', CALC); pg.wait_for_timeout(700)
    # stand on a question the learner has just answered
    pg.evaluate('''() => { const c = Engram.Player._cur(); const at = c.queue.findIndex(e => e.step.type === 'choice' && !e.step.predict); c.queue.splice(0, at); c.done = at; c.index = 0; Engram.Player.rerender(); }''')
    pg.wait_for_timeout(500); key = pg.evaluate('Engram.Player._cur().queue[0].src._key'); left = pg.evaluate('Engram.Player._cur().queue.length'); done = pg.evaluate('Engram.Player._cur().done')
    pg.click('#player .opt[data-o="0"]'); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(400)
    more = pg.evaluate('Engram.Player._cur().queue.length') - left  # a missed question comes back at the end
    pg.click('#player [data-x]'); pg.wait_for_timeout(300)
    r = st(pg, 'S.resume')
    assert r['rest'][0]['k'] != key, 'the answered question would be asked and counted again'
    assert len(r['rest']) == left - 1 + more and r['done'] == done + 1, (r, left, done)


@check
def skip_until_tomorrow_follows_the_day_start(pg):
    r = pg.evaluate('''async c => { const S = Engram.state(), t0 = new Date(); t0.setHours(1, 30, 0, 0); const real = Date.now; const D = Date;
      S.settings.dayStart = 4; window.Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(t0.getTime()); } static now() { return t0.getTime(); } };
      try { const id = Engram.Decks.create('x'); Engram.courses()[id].cards.push({ id: 'a', front: 'A', back: 'aa' }, { id: 'b', front: 'B', back: 'bb' }); Engram.Decks.plan(id);
        Engram.Player.startReview(id); await new Promise(r => setTimeout(r, 300)); const k = Engram.Player._cur().queue[0].srsKey; Engram.Player.buryCurrent(); return [S.srs[k].due, EngramLogic.addDays(Engram.today(), 1)]; }
      finally { window.Date = D; } }''', BIO)
    assert r[0] == r[1], r


@check
def library_filter_on_a_deleted_folder(pg):
    pg.evaluate("Engram.state().settings.libView = 'cards'; Engram.state().settings.libFolder = 'gone'; Engram.go('library')"); pg.wait_for_timeout(300)
    assert pg.locator('#view .lcard').count() >= 2
    pg.evaluate("Engram.state().settings.libFolder = '_arch'; Engram.refresh()"); pg.wait_for_timeout(100)
    assert pg.locator('#view .lcard').count() >= 2


@check
def restore_waits_for_the_safety_copy(pg):
    pg.evaluate('''() => { const S = Engram.state(); S.progress['%s'] = { x: { done: 1 } }; window._asked = 0; const a = Engram.Bridge.async;
      Engram.Bridge.async = (m, x) => m === 'autoBackup' ? Promise.resolve({ ok: false, error: 'No space left' }) : m === 'importBackup' ? (window._asked++, Promise.resolve({ ok: false, cancelled: true })) : a.call(Engram.Bridge, m, x); Engram.ACTIONS.restore(); }''' % BIO)
    pg.wait_for_timeout(500); pg.click('.sheet.on [data-a="1"]'); pg.wait_for_timeout(900)
    assert pg.evaluate('window._asked') == 0, 'went on without the copy it promised'
    pg.click('.sheet.on [data-a="1"]'); pg.wait_for_timeout(400)
    assert pg.evaluate('window._asked') == 1


@check
def native_refusal_ends_the_wait(pg):
    r = pg.evaluate('''() => { const B = Engram.Bridge, n = B.native; window.EngramNative = { call: () => JSON.stringify({ ok: false, error: 'Bad request' }) }; B.native = true;
      return Promise.race([B.async('exportDeck', {}), new Promise(r => setTimeout(() => r('hung'), 400))]).finally(() => { B.native = n; delete window.EngramNative; }); }''')
    assert r != 'hung' and r['ok'] is False, r


@check
def due_forecast_for_widget_and_reminder(pg):
    r = pg.evaluate('''() => { const sent = [], B = Engram.Bridge, id = Engram.Decks.create('x'), S = Engram.state(), t = Engram.today(), L = EngramLogic;
      Engram.courses()[id].cards.push({ id: 'a', front: 'A', back: 'aa' }, { id: 'b', front: 'B', back: 'bb' }, { id: 'c', front: 'C', back: 'cc' });
      S.srs[id + '|card|a'] = { due: t, new: 1 }; S.srs[id + '|card|b'] = { due: L.addDays(t, 1), new: 1 }; S.srs[id + '|card|c'] = { due: L.addDays(t, 3), new: 1 };
      window.EngramNative = { call: (tok, m, a) => { sent.push([m, JSON.parse(a)]); return '{"ok":true}'; } }; B.native = true; Engram.save(true); B.native = false; delete window.EngramNative;
      const w = sent.filter(x => x[0] === 'updateWidget')[0][1]; return [w.due, w.dueOn[t], w.dueOn[L.addDays(t, 1)], w.dueOn[L.addDays(t, 3)], w.dueOn[L.addDays(t, 9)]]; }''')
    assert r == [1, 1, 2, 3, 3], r


@check
def only_decks_in_the_library(pg):
    pg.evaluate("c => c.forEach(x => Engram.Bridge.call('deleteCourse', { id: x }))", [BIO, CALC, 'engram.sampler']); deck(pg, [{'front': 'A', 'back': 'b'}])
    pg.evaluate("Engram.afterImport({ ok: true, id: 'x' }); Engram.go('library')"); pg.wait_for_timeout(300)
    assert 'library is empty' not in pg.inner_text('#view'), 'says the library is empty under a deck'


@check
def tapping_while_the_player_closes(pg):
    pg.evaluate('''c => { const m = Engram.courses()[c]; Engram.Player.startLesson(c, m.units[0].lessons[0].id); }''', CALC); pg.wait_for_timeout(700)
    pg.evaluate('''() => { const c = Engram.Player._cur(); c.queue.splice(0, c.queue.findIndex(e => e.step.type === 'choice')); c.index = 0; Engram.Player.rerender(); }'''); pg.wait_for_timeout(500)
    errs = pg.evaluate('''() => { const errs = []; addEventListener('error', e => errs.push(e.message)); const b = document.querySelector('#player .opt');
      if (!b) return ['no answer to tap']; Engram.Player.requestClose(true); if (Engram.Player._cur()) return ['still open']; b.click(); return errs; }''')
    assert errs == [], errs


# Checks named starter_* also load a deck that comes with the app.
FOS = 'deck.fossils'


@check
def starter_deck_waits_until_studied(pg):
    keys = "Object.keys(S.srs).filter(k => k.startsWith('deck.fossils|')).length"
    pg.evaluate("Engram.go('library')"); pg.wait_for_timeout(300)
    assert 'to study' not in pg.inner_text('#view [data-deck="deck.fossils"]'), 'the library asks for cards nobody chose'
    pg.evaluate("d => Engram.go('deck', d)", FOS); pg.wait_for_timeout(400)
    assert st(pg, keys) == 0 and pg.evaluate('Engram.dueCount()') == 0, 'looking at a deck started it'
    n = pg.evaluate("d => Engram.courses()[d].cards.length", FOS)
    assert ('study %d cards' % n) in pg.inner_text('#view [data-study]').lower(), pg.inner_text('#view [data-study]')
    pg.click('#view [data-study]'); pg.wait_for_timeout(700)
    assert st(pg, keys) == n and pg.evaluate("Engram.Player._cur().mode") == 'cards', 'Study did not start it'


@check
def starter_deck_test_date_and_edits(pg):
    keys = "Object.keys(S.srs).filter(k => k.startsWith('deck.fossils|')).length"
    first = pg.evaluate("d => Engram.courses()[d].cards[0].id", FOS)
    pg.evaluate("([d, c]) => { Engram.go('deck', d); Engram.go('card', d + '|' + c); }", [FOS, first]); pg.wait_for_timeout(400)
    pg.fill('#view [data-f=back]', 'My own words'); pg.evaluate('Engram.back()'); pg.wait_for_timeout(400)
    card = pg.evaluate("([d, c]) => Engram.courses()[d].cards.filter(x => x.id === c)[0]", [FOS, first])
    assert card['back'] == 'My own words' and card.get('mine') and st(pg, keys) == 0, card
    pg.click('#view [data-dmenu]'); pg.wait_for_timeout(300); pg.click('text=Set a test date'); pg.wait_for_timeout(300)
    pg.fill('input[type=date]', pg.evaluate("EngramLogic.addDays(Engram.today(), 20)")); pg.click('[data-a="1"]'); pg.wait_for_timeout(300)
    assert st(pg, keys) == pg.evaluate("d => Engram.courses()[d].cards.length", FOS), 'a test date should start the deck'


def run(name):
    global URL
    at = [c.__name__ for c in CHECKS].index(name); f = CHECKS[at]; port = 8800 + at; URL = 'http://localhost:%d/' % port
    srv = subprocess.Popen([sys.executable, ROOT + '/tools/preview.py'] + [ROOT + '/course-src/' + c for c in ('biology', 'calculus-first-look', 'sampler') + (('deck-fossils',) if name.startswith('starter') else ())] + ['--no-open', '--port=%d' % port], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(URL + 'api/courses'); break
            except OSError:
                time.sleep(.1)
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_context(viewport={'width': 393, 'height': 852}, has_touch=True).new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(URL); pg.wait_for_function('window.Engram && Engram.state && Engram.state()'); pg.wait_for_timeout(300)
            f(pg); b.close(); assert not errs, errs
        return name, None
    except Exception as e:
        import traceback; traceback.print_exc() if os.environ.get('TRACE') else None
        return name, str(e).split('\n')[0][:300] or type(e).__name__
    finally:
        srv.terminate(); srv.wait()


if __name__ == '__main__':
    names = sys.argv[1:] or [f.__name__ for f in CHECKS]
    with multiprocessing.get_context('spawn').Pool(min(4, len(names))) as pool:
        bad = 0
        for name, err in pool.imap(run, names):
            bad += bool(err); print('FAIL' if err else 'ok  ', name, '- ' + err if err else '')
    print('%d failed' % bad if bad else 'all passed'); sys.exit(1 if bad else 0)
