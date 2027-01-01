"""Regression checks from the 2.19.1, 2.26.1 and 2.32.2 audits: saving, flashcards, reviews and lesson flow.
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
    pg.evaluate("d => { const c = Engram.courses()[d].cards; c[0].back = ''; for (const x of c) Object.assign(Engram.state().srs[d + '|card|' + x.id], { new: 0, s: 5, d: 5, last: '2026-01-02' }); Engram.state().srs[d + '|card|gone'] = { due: Engram.today(), new: 1 }; Engram.state().srs[d + '|card|gone2'] = { due: Engram.today(), new: 1, suspended: true }; Engram.go('review'); }", d)
    pg.wait_for_timeout(1200)  # numbers count up
    assert pg.evaluate('d => Engram.dueCount(d)', d) == 1
    assert pg.inner_text('#view .ring .val') == '1'
    assert pg.locator('#view [data-stat="in memory"] .v').inner_text() == '1', 'in memory counts cards that are never shown'


@check
def by_course_leaves_out_archived_and_removed(pg):
    pg.evaluate('''([a, b]) => { const S = Engram.state(), t = Engram.today(); const add = (k, o) => S.srs[k] = Object.assign({ due: t, s: 5, d: 5, last: '2026-01-02' }, o);
      const L = Engram.courses(), ids = c => L[c].units[0].lessons[0].id;
      add(a + '|' + ids(a) + '|x1'); add(a + '|' + ids(a) + '|x2', { suspended: true, removed: t }); add(b + '|' + ids(b) + '|y1'); S.meta[b].archived = true; Engram.go('review'); }''', [BIO, CALC])
    pg.wait_for_timeout(300)
    assert pg.locator('#view [data-stat="in memory"] .v').inner_text() == '1'
    assert pg.locator('#view .bycourse').count() == 0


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


# ---- Whole-app audit after 2.26: one check for each thing that was wrong ----
def review(pg, n=3, ids=('which-question', 'warm-integral', 'more-rects', 'transfer-battery', 'mr-peak', 'mr-tank'), start=True, **item):
    """Puts n multiple-choice questions of the calculus course into memory, due today, and opens their review. Returns their keys in order."""
    return pg.evaluate('''async ([c, ids, n, start, item]) => { const S = Engram.state(), L = EngramLogic, t = Engram.today(), keys = []; S.settings.reviewBatch = 50;
      for (const u of Engram.courses()[c].units) for (const l of u.lessons) { const les = await Engram.loadLesson(c, l.id);
        S.progress[c] = S.progress[c] || {}; S.progress[c][l.id] = { done: 1, last: 1, best: 1, runs: 1 };
        les.steps.forEach(s => { if (ids.includes(s.id) && keys.length < n) { const k = c + '|' + l.id + '|' + s._key; keys.push(k); S.srs[k] = Object.assign({ due: t, s: 5, d: 5, last: L.addDays(t, -5), reps: 3, lapses: 0 }, item); } }); }
      if (!start) return keys;
      Engram.Player.startReview(c); await new Promise(r => setTimeout(r, 700)); return Engram.Player._cur().queue.map(e => e.srsKey); }''', [CALC, list(ids), n, start, item])


def answer(pg, right=True, go=True):
    """Answers the multiple-choice question on screen, and continues."""
    pg.wait_for_timeout(320)
    a = pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].step.answer")
    pg.click('#player .opt[data-o="%d"]' % (a if right else (a + 1) % 2)); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(400)
    if go: pg.click('#player .fb .btn.primary'); pg.wait_for_timeout(350)


@check
def how_sure_only_changes_its_own_card(pg):
    a, b, _ = review(pg); answer(pg)
    before = st(pg, "S.srs['%s']" % a)
    answer(pg, go=False); pg.click('#player .fb [data-conf="4"]')
    assert st(pg, "S.srs['%s']" % a) == before, 'Easy on the second card also rescheduled the first'
    assert st(pg, "S.revlog.slice(-2).map(r => r[2])") == [3, 4]


@check
def skipping_in_practice_keeps_the_later_date(pg):
    keys = review(pg, 2, start=False); far = pg.evaluate("EngramLogic.addDays(Engram.today(), 40)")
    pg.evaluate("([k, d]) => { k.forEach(x => Engram.state().srs[x].due = d); Engram.Player.startPractice(k); }", [keys, far]); pg.wait_for_timeout(600)
    pg.evaluate("Engram.Player.buryCurrent()")
    assert st(pg, "Object.keys(S.srs).map(k => S.srs[k].due)") == [far, far], 'practice pulled a card forward to tomorrow'


@check
def a_card_put_on_hold_stays_on_hold(pg):
    a = review(pg)[0]; answer(pg, go=False)
    pg.click('#player [data-flag]'); pg.wait_for_timeout(300); pg.click('.sheet.on .mopt:has-text("Flag")'); pg.wait_for_timeout(500); pg.click('.sheet.on [data-a=ok]'); pg.wait_for_timeout(600)
    assert st(pg, "S.srs['%s'].suspended" % a)
    pg.click('#player .fb [data-conf="2"]')
    it = st(pg, "S.srs['%s']" % a); assert it.get('suspended') and it.get('flagHeld'), 'saying Unsure put it back into reviews'
    pg.click('#player .fb .btn.primary'); pg.wait_for_timeout(350); assert pg.evaluate('Engram.Player.undoLast()')
    assert st(pg, "S.srs['%s'].suspended" % a), 'undoing the answer put it back into reviews'


@check
def removing_a_flag_leaves_a_deleted_card_deleted(pg):
    a = review(pg, 1, start=False)[0]
    pg.evaluate('''k => { const S = Engram.state(); Object.assign(S.srs[k], { suspended: true, flagHeld: true, removed: Engram.today() });
      S.flags = [{ k, cid: k.split('|')[0], hold: true, day: Engram.today(), prompt: 'q', reason: 'wrong' }]; Engram.Flags.manage(); }''', a); pg.wait_for_timeout(500)
    pg.click('.sheet.on [data-del]'); it = st(pg, "S.srs['%s']" % a)
    assert it.get('suspended') and not it.get('flagHeld'), it


@check
def a_double_tap_opens_one_session(pg):
    review(pg, 2, start=False)
    pg.evaluate("c => { Engram.Player.startReview(c); Engram.Player.startReview(c); }", CALC); pg.wait_for_timeout(3300)
    ms = pg.evaluate("Engram.Player._cur().ms"); assert 2000 <= ms <= 4000, 'time counts double: %s' % ms


@check
def undo_a_skip_after_moving_on(pg):
    keys = review(pg, 4); pg.evaluate("Engram.Player.buryCurrent()"); pg.wait_for_timeout(300)
    answer(pg); pg.click('#atoast button'); pg.wait_for_timeout(300)
    c = pg.evaluate("(() => { const c = Engram.Player._cur(); return [c.index, c.queue.map(e => e.srsKey), c.answered]; })()")
    assert c[1][c[0]] == keys[2], 'jumped back to a question already answered'
    assert c[1][c[0] + 1] == keys[0], 'the skipped card did not come back: %s' % c
    while pg.evaluate("!Engram.Player._cur().finished"): answer(pg)
    assert pg.evaluate("Engram.Player._cur().answered") == 4


@check
def undo_after_a_removed_card(pg):
    keys = review(pg, 3); answer(pg); pg.evaluate("Engram.Player.removeCurrent(false)"); pg.wait_for_timeout(300)
    assert pg.evaluate('Engram.Player.undoLast()'); pg.wait_for_timeout(300)
    assert pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey") == keys[0]
    answer(pg); assert pg.evaluate("Engram.Player._cur().queue[Engram.Player._cur().index].srsKey") == keys[2], 'the removed card was asked again'


def step(pg, cid, sid):
    """Opens the lesson that has a step and stands on it, as the only one left."""
    pg.evaluate('''async ([c, sid]) => { for (const u of Engram.courses()[c].units) for (const l of u.lessons) { const les = await Engram.loadLesson(c, l.id); if (!les.steps.some(s => s.id === sid)) continue;
      Engram.Player.startLesson(c, l.id, { fresh: true }); await new Promise(r => setTimeout(r, 400)); const p = Engram.Player._cur(); p.queue = p.queue.filter(e => e.src.id === sid); p.index = 0; Engram.Player.rerender(); return; } }''', [cid, sid]); pg.wait_for_timeout(600)


@check
def quick_taps_on_a_picture(pg):
    step(pg, 'engram.sampler', 'layers-tap')
    pg.evaluate('''() => { const b = document.querySelector('#player .lblimg'), r = b.getBoundingClientRect(); for (let i = 0; i < 6; i++) b.dispatchEvent(new MouseEvent('click', { bubbles: true, clientX: r.left + 2, clientY: r.top + 2 })); }''')
    assert pg.locator('#player .pins .pin.show, #player .pins .pin.right').count() == 1, 'later taps answered parts nobody had been asked for'
    pg.evaluate('Engram.Player.requestClose()'); pg.wait_for_timeout(1300)


@check
def quick_taps_while_matching(pg):
    step(pg, CALC, 'limit-match')
    r = pg.evaluate('''() => { const $ = s => document.querySelector('#player ' + s), n = Engram.Player._cur().queue[0].step.pairs.length;
      $('[data-l="0"]').click(); $('[data-r="1"]').click(); $('[data-l="1"]').click(); return [document.querySelectorAll('#player .opt.sel').length, $('[data-l="1"]').classList.contains('sel'), n]; }'''); pg.wait_for_timeout(600)
    assert pg.evaluate("document.querySelector('#player [data-l=\"1\"]').classList.contains('sel')"), 'the tap after a mismatch was lost'
    pg.evaluate("n => { const $ = s => document.querySelector('#player ' + s); $('[data-r=\"1\"]').click(); for (let i = 0; i < n; i++) if (i !== 1) { $('[data-l=\"' + i + '\"]').click(); $('[data-r=\"' + i + '\"]').click(); } }", r[2]); pg.wait_for_timeout(900)
    assert '1 mismatch ' in pg.inner_text('#player .fb'), pg.inner_text('#player .fb')


@check
def pairs_that_share_a_side(pg):
    pg.evaluate('''async c => { const les = await Engram.loadLesson(c, Engram.courses()[c].units.flatMap(u => u.lessons).filter(l => /limit/i.test(l.id + l.title))[0].id); const s = les.steps.filter(x => x.id === 'limit-match')[0]; s.pairs = [['a', 'warm'], ['b', 'warm'], ['c', 'cold']]; }''', CALC)
    step(pg, CALC, 'limit-match')
    pg.evaluate("[[0, 1], [1, 0], [2, 2]].forEach(p => { document.querySelector('#player [data-l=\"' + p[0] + '\"]').click(); document.querySelector('#player [data-r=\"' + p[1] + '\"]').click(); })"); pg.wait_for_timeout(900)
    assert 'mismatch' not in pg.inner_text('#player .fb') and pg.evaluate('Engram.Player._cur().correct') == 1


@check
def editing_a_question_with_changing_numbers(pg):
    r = pg.evaluate('''async c => { const S = Engram.state(), L = EngramLogic; let out = null;
      for (const u of Engram.courses()[c].units) for (const l of u.lessons) { const les = await Engram.loadLesson(c, l.id), s = les.steps.filter(x => x.id === 'pr-input')[0]; if (!s) continue;
        const k = c + '|' + l.id + '|' + s._key; S.progress[c] = {}; S.progress[c][l.id] = { done: 1 }; S.srs[k] = { due: Engram.today(), s: 5, d: 5, last: L.addDays(Engram.today(), -5), reps: 3 }; out = k; } return out; }''', CALC)
    pg.evaluate("c => Engram.Player.startReview(c)", CALC); pg.wait_for_timeout(700); pg.evaluate("Engram.Player.editCurrent()"); pg.wait_for_timeout(500)
    q = pg.input_value('.sheet.on [data-ed=prompt]'); assert '{=' in q, 'shows one set of numbers as if it were the question: ' + q
    pg.fill('.sheet.on [data-ed=prompt]', 'Hey. ' + q); pg.click('.sheet.on [data-a=save]'); pg.wait_for_timeout(700)
    seen = set()
    for _ in range(12):
        pg.evaluate("Engram.Player.rerender()"); s = pg.evaluate("(() => { const s = Engram.Player._cur().queue[0].step; return [s.prompt, EngramLogic.fill(Engram.Player._cur().queue[0].src.prompt, s._vals)]; })()")
        assert s[0] == 'Hey. ' + s[1], s; seen.add(s[0])
    assert len(seen) > 1, 'the numbers stopped changing'


@check
def a_second_tap_on_a_closing_menu(pg):
    pg.evaluate("() => { window._n = 0; Engram.ui.menu('x', [{ label: 'One', icon: 'flag', go: () => window._n++ }]); }"); pg.wait_for_timeout(500)
    b = pg.locator('.sheet.on .mopt').bounding_box(); pg.mouse.dblclick(b['x'] + 60, b['y'] + 20); pg.wait_for_timeout(300)
    assert pg.evaluate('window._n') == 1


@check
def course_page_keeps_its_order_when_units_are_done(pg):
    review(pg, 1, start=False); pg.evaluate("c => Engram.go('course', c)", CALC); pg.wait_for_timeout(500)
    t = pg.evaluate("document.querySelector('#view .cstats').compareDocumentPosition(document.querySelector('#view .unit')) & 4")
    assert t, 'the numbers are not above the lessons'


@check
def balance_answer_reads_as_an_equation(pg):
    step(pg, 'engram.sampler', 'balance-water'); pg.click('#player [data-d="1"][data-i="2"]'); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(400)
    got = pg.evaluate('''() => { const b = document.querySelector('#player .fb .correct b').cloneNode(true); b.querySelectorAll('.katex').forEach(k => k.replaceWith('X')); return b.textContent; }''')
    assert got == '2 X + X → 2 X', got


@check
def leaving_stops_the_voice(pg):
    pg.evaluate("window._stops = 0; const s = Engram.Audio.stop; Engram.Audio.stop = function () { window._stops++; return s.apply(this, arguments); }")
    pg.evaluate("window._plays = 0; Engram.Audio.play = () => { window._plays++; }"); step(pg, 'engram.sampler', 'words-1')
    n = pg.evaluate('window._stops'); pg.evaluate('window._plays = 0; Engram.Player.rerender(); Engram.Player.requestClose()'); pg.wait_for_timeout(700)
    assert pg.evaluate('window._stops') > n and pg.evaluate('window._plays') == 0, 'it kept talking after the lesson closed'


@check
def today_after_back_scrolls_up(pg):
    pg.evaluate("Engram.go('library'); Engram.back()"); pg.wait_for_timeout(400)
    pg.evaluate("window._v = document.querySelector('#view'); Engram.go('today')")
    assert pg.evaluate("window._v === document.querySelector('#view')"), 'Today was drawn again instead of scrolling up'


@check
def a_pasted_list_belongs_to_its_deck(pg):
    a = deck(pg, [], 'A'); b = deck(pg, [], 'B'); pg.evaluate("d => Engram.go('cardlist', d)", a); pg.wait_for_timeout(300); pg.fill('#view textarea', 'Fern - A plant')
    pg.evaluate("d => Engram.go('cardlist', d)", b); pg.wait_for_timeout(300); assert pg.input_value('#view textarea') == ''
    pg.evaluate("d => Engram.go('cardlist', d)", a); pg.wait_for_timeout(300); assert pg.input_value('#view textarea') == 'Fern - A plant'
    pg.evaluate("window._c = Engram.Bridge.call; Engram.Bridge.call = (m, x) => m === 'saveDeck' ? { ok: false, error: 'full' } : window._c.call(Engram.Bridge, m, x)"); pg.click('#view [data-make]')
    pg.evaluate("Engram.Bridge.call = window._c; 0"); pg.click('#view [data-make]'); pg.wait_for_timeout(300)
    assert pg.evaluate("d => Engram.courses()[d].cards.length", a) == 1, 'cards were added twice after a failed save'


@check
def notebook_search_belongs_to_its_course(pg):
    pg.evaluate("c => Engram.go('notebook', c)", CALC); pg.wait_for_timeout(800); pg.fill('#view input[type=search]', 'area'); pg.wait_for_timeout(300)
    pg.evaluate("c => Engram.go('notebook', c)", BIO); pg.wait_for_timeout(500); assert pg.input_value('#view input[type=search]') == ''


@check
def closing_a_game_right_after_an_answer(pg):
    d = deck(pg, [{'front': n, 'back': 'About ' + str(i)} for i, n in enumerate(['Fern', 'Moss', 'Pine', 'Oak', 'Elm'])])
    pg.evaluate("d => Engram.Player.startReview(d, 'rocks')", d); pg.wait_for_timeout(900)
    pg.evaluate('''() => { const c = Engram.Player._cur(), f = c.queue[0].card.front; [...document.querySelectorAll('#player .opt')].filter(o => o.textContent.includes(f))[0].click(); setTimeout(() => Engram.Player.requestClose(), 600); }'''); pg.wait_for_timeout(1500)
    assert not pg.evaluate('Engram.Player.isOpen()')


@check
def backup_notices_every_kind_of_change(pg):
    r = pg.evaluate('''async () => { const S = Engram.state(), id = Engram.Decks.create('x'), sent = [], a = Engram.Bridge.async; Engram.courses()[id].cards.push({ id: 'a', front: 'A', back: 'aa' });
      Engram.Bridge.async = (m, x) => { sent.push(m); return new Promise(r => setTimeout(() => r({ ok: true }), 30)); };
      const day = async f => { f(); S.autoAt = null; const n = sent.length; await Promise.all([Engram.autoBackup(), Engram.autoBackup()]); return sent.length - n; };
      const out = [await day(() => {}), await day(() => {}), await day(() => { Engram.courses()[id].cards[0].back = 'ab'; }), await day(() => { S.edits = { k: { note: 'n' } }; }), await day(() => { S.pauses = [Engram.today()]; }), await day(() => {})]; Engram.Bridge.async = a; return out; }''')
    assert r == [1, 0, 1, 1, 1, 0], r


@check
def the_chosen_sky_is_there_at_once(pg):
    pg.add_init_script("window._sky = 0; new MutationObserver(() => { const v = document.querySelector('#view'); if (v && v.children.length && !window._sky) window._sky = document.documentElement.className + ' '; }).observe(document, { childList: true, subtree: true });")
    pg.evaluate("Engram.save(true)"); pg.reload(); pg.wait_for_function('window.Engram && Engram.state && Engram.state()'); pg.wait_for_timeout(500)
    assert 'flame-' in pg.evaluate('window._sky'), pg.evaluate('window._sky')


@check
def undo_brings_back_the_place_in_a_lesson(pg):
    pg.evaluate("c => { const S = Engram.state(); S.progress[c] = { x: { done: 1 } }; S.resume = { cid: c, lid: 'x', rest: [], done: 2 }; Engram.toBin(c); }", BIO); pg.wait_for_timeout(300)
    assert st(pg, 'S.resume') is None
    pg.click('#atoast button'); pg.wait_for_timeout(300); assert st(pg, 'S.resume')['done'] == 2


@check
def course_numbers_leave_out_what_is_gone(pg):
    review(pg, 2, start=False); pg.evaluate("c => { Engram.state().srs[c + '|gone-lesson|x'] = { due: Engram.today(), new: 1 }; Engram.go('course', c); }", CALC); pg.wait_for_timeout(500)
    pg.click('#view [data-fold="course.stats"]')
    assert pg.locator('#view .cstats > div', has_text='in memory').locator('b').inner_text() == '2'


@check
def graph_buttons_let_go_and_work_from_the_keyboard(pg):
    r = pg.evaluate('''async () => { const h = document.createElement('div'); document.body.appendChild(h); EngramGraph.mount(h, { type: 'graph', x: [0, 10], y: [0, 10], plots: [{ name: 'f', expr: 'a*x' }], params: [{ name: 'a', min: 1, max: 20, step: 2, value: 1 }] }, { base: '' });
      const plus = h.querySelector('[data-nd="0|1"]'), val = () => +h.querySelector('.pout').textContent, out = [];
      plus.click(); out.push(val());
      plus.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, pointerType: 'mouse' })); out.push(val()); document.body.dispatchEvent(new PointerEvent('pointerup', { bubbles: true })); await new Promise(r => setTimeout(r, 700)); out.push(val());
      h.remove(); return out.concat(EngramGraph.fmt(-0.001), EngramGraph.fmt(-1.5)); }''')
    assert r == [3, 5, 5, '0', '−1.5'], r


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


def open_lesson(pg, cid, n=0):
    """Opens the course's n-th lesson the way its page does. Returns its id."""
    lid = pg.evaluate("([c, n]) => [].concat(...Engram.courses()[c].units.map(u => u.lessons))[n].id", [cid, n])
    pg.evaluate("([c, l]) => Engram.Player.startLesson(c, l)", [cid, lid]); pg.wait_for_timeout(700)
    return lid


def leave_at(pg, done):
    """Leaves the open lesson after `done` steps. Returns the keys that are left."""
    rest = pg.evaluate("n => { const c = Engram.Player._cur(); c.queue.splice(0, n); c.done = n; c.index = c.maxIndex = 0; Engram.Player.rerender(); return c.queue.map(e => e.src._key); }", done)
    pg.wait_for_timeout(300); pg.click('#player [data-x]'); pg.wait_for_timeout(500)
    return rest


QUEUE = "Engram.Player._cur().queue.map(e => e.src._key)"


@check
def each_lesson_keeps_its_own_place(pg):
    open_lesson(pg, BIO); a = leave_at(pg, 3)
    open_lesson(pg, CALC); b = leave_at(pg, 2)
    open_lesson(pg, BIO); assert pg.evaluate(QUEUE) == a, 'a lesson in another course took this one\'s place'
    leave_at(pg, 0); open_lesson(pg, CALC); assert pg.evaluate(QUEUE) == b
    pg.click('#player [data-x]'); pg.wait_for_timeout(400)
    pg.evaluate("c => Engram.toBin(c)", BIO); pg.wait_for_timeout(300); pg.click('#atoast button'); pg.wait_for_timeout(300)
    open_lesson(pg, BIO); assert pg.evaluate(QUEUE) == a, 'Undo after deleting a course lost the place in it'


@check
def a_course_update_keeps_the_place(pg):
    open_lesson(pg, BIO); a = leave_at(pg, 3)
    pg.evaluate("c => { Engram.courses()[c].version = '99.0.0'; Engram.syncCards(c); }", BIO)
    open_lesson(pg, BIO); assert pg.evaluate(QUEUE) == a, 'the update sent the learner back to the start'
    leave_at(pg, 0); pg.evaluate("c => { Engram.courses()[c].version = '99.0.1'; Engram.state().resume.rest[0].k = 'gone'; }", BIO)
    open_lesson(pg, BIO); assert len(pg.evaluate(QUEUE)) > len(a), 'a place that points to a missing question should start over'


@check
def a_number_may_carry_its_unit(pg):
    step(pg, BIO, 'beats'); a, unit = pg.evaluate("(() => { const s = Engram.Player._cur().queue[0].step; return [s.answer, s.unit]; })()")
    pg.fill('#player input', 'a few'); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(400)
    assert pg.locator('#player .fb.show, #player .fb.on').count() == 0 and pg.evaluate("Engram.Player._cur().answered") == 0, 'letters were marked wrong'
    assert pg.is_enabled('#player input')
    pg.fill('#player input', 'about %s %s' % (a, unit)); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(500)
    assert pg.evaluate("[Engram.Player._cur().answered, Engram.Player._cur().correct]") == [1, 1], 'the right number with its unit was marked wrong'


@check
def a_review_says_which_lesson_it_is_from(pg):
    k = review(pg)[0].split('|')
    assert pg.inner_text('#player .qfrom') == pg.evaluate("([c, l]) => Engram.lessonInfo(c, l).lesson.title", k[:2])
    pg.evaluate('Engram.Player.requestClose()'); pg.wait_for_timeout(1300)
    open_lesson(pg, CALC); assert pg.locator('#player .qfrom').count() == 0, 'inside the lesson its title is only noise'


@check
def awards_wait_until_the_lesson_is_over(pg):
    pg.evaluate("['One', 'Two'].forEach(t => Engram.Milestones.toast({ title: t, text: 'x', icon: 'star' }))"); pg.wait_for_timeout(500)
    assert pg.locator('.mstoast.on').count() == 1
    open_lesson(pg, BIO); pg.wait_for_timeout(1200); assert pg.locator('.mstoast').count() == 0, 'an award covers the question'
    pg.evaluate('Engram.Player.requestClose()'); pg.wait_for_timeout(2300); assert 'Two' in pg.inner_text('.mstoast.on')


@check
def labels_on_a_picture_become_cards(pg):
    old = deck(pg, [{'front': 'Trilobite', 'back': 'Old sea animal'}], 'Old deck'); before = st(pg, 'S.srs'); d = deck(pg, [], 'Rock lab')
    pic = pg.evaluate("""() => { const c = document.createElement('canvas'); c.width = 1100; c.height = 700; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 1100, 700); x.fillStyle = '#111'; x.font = '36px Arial, sans-serif';
      [['Crust', 100, 120], ['Magma chamber', 600, 160], ['Outer core', 300, 560]].forEach(w => x.fillText(w[0], w[1], w[2])); return c.toDataURL('image/png').split(',')[1]; }""")
    pg.evaluate("d => Engram.go('card', d + '|')", d); pg.wait_for_timeout(400)
    with pg.expect_file_chooser() as fc:
        pg.click('[data-labels]')
    fc.value.set_files({'name': 'map.png', 'mimeType': 'image/png', 'buffer': base64.b64decode(pic)}); pg.wait_for_selector('.lbrow', timeout=60000); pg.wait_for_timeout(300)
    names = lambda: sorted(pg.eval_on_selector_all('.lbrow input', 'x => x.map(i => i.value)')); assert names() == ['Crust', 'Magma chamber', 'Outer core'], names()
    pg.locator('.lbrow input').first.fill('The crust'); pg.evaluate('Engram.back()'); pg.wait_for_timeout(500)  # Back saves too
    cards = json.loads(urllib.request.urlopen(URL + 'courses/%s/course.json' % d).read())['cards']
    assert len(cards) == 3 and all(len(c['box']) == 4 and c['size'] and c['img'] == cards[0]['img'] for c in cards) and 'The crust' in [c['front'] for c in cards], cards
    now = st(pg, 'S.srs'); assert all(now[k] == before[k] for k in before), 'another deck changed'; assert len([k for k in now if k.startswith(d + '|')]) == 3
    pg.evaluate("d => Engram.Player.startReview(d, 'type')", d); pg.wait_for_timeout(600); q = pg.evaluate("(() => { const c = Engram.Player._cur(), e = c.queue[c.index]; return e.srsKey; })()"); name = next(c['front'] for c in cards if c['id'] in q)
    pg.fill('.dtype', name); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(500); pg.click('#player .pfoot .btn'); pg.wait_for_timeout(400); assert st(pg, "S.days[Engram.today()].correct") == 1


@check
def two_players_leave_reviews_alone(pg):
    review(pg, 3, start=False); before = st(pg, '[S.srs, S.days, S.progress, S.cstats]'); pg.evaluate('Engram.Duel.setup()'); pg.wait_for_timeout(400); pg.click('[data-seg=to] [data-v="5"]'); pg.click('.sheet.on [data-start]')
    pg.click('[data-ready="0"]'); pg.click('[data-ready="1"]')
    for q in range(40):
        pg.wait_for_function("(() => { const g = Engram.Duel._game(); return g.phase === 'over' || g.phase === 'ask' && g.open[0] && g.open[1]; })()", timeout=9000)
        if pg.evaluate("Engram.Duel._game().phase") == 'over':
            break
        right = pg.evaluate("(() => { const g = Engram.Duel._game(); return g.qs[g.at].right; })()")
        if q == 0:  # a wrong answer sits this one out
            pg.locator('.h1 [data-pick]').nth((right + 1) % 2).dispatch_event('pointerdown'); pg.locator('.h1 [data-pick]').nth(right).dispatch_event('pointerdown')
        pg.locator('.h0 [data-pick]').nth(right).dispatch_event('pointerdown'); pg.wait_for_timeout(120)
        if pg.locator('[data-skip]').is_visible():
            pg.click('[data-skip]')
    assert pg.evaluate("Engram.Duel._game().phase") == 'over'; assert list(st(pg, 'S.duel.won').values()) == [1]; pg.evaluate('Engram.Duel.end()')
    assert st(pg, '[S.srs, S.days, S.progress, S.cstats]') == before, 'the game changed reviews or the streak'


@check
def scratch_paper_stays_with_its_question(pg):
    review(pg, 1, ids=('warm-integral',)); pg.evaluate("Engram.Pad.offer({ key: 'k', step: { type: 'input', numeric: true, prompt: '12 x 4' } }, document.querySelector('#player .step'))")
    pg.locator('.padbtn').last.click(); pg.wait_for_timeout(200); r = pg.locator('.pad canvas').bounding_box()
    def line(y):
        pg.mouse.move(r['x'] + 40, r['y'] + y); pg.mouse.down(); pg.mouse.move(r['x'] + 160, r['y'] + y, steps=5); pg.mouse.up()
    ink = lambda: pg.evaluate("(JSON.parse(localStorage.getItem('engram-pad')) || { ink: [] }).ink.length")
    line(30); line(60); assert ink() == 2; pg.click('[data-p=undo]'); assert ink() == 1; pg.click('[data-p=rub]'); pg.mouse.click(r['x'] + 80, r['y'] + 30); assert ink() == 0; pg.click('[data-p=undo]'); assert ink() == 1
    pg.evaluate('Engram.back()'); assert pg.evaluate('!Engram.Pad.isOpen() && Engram.Player.isOpen()'), 'Back should only put the paper away'
    pg.evaluate("Engram.Pad.offer({ key: 'k', step: { type: 'input', numeric: true, prompt: '12 x 4' } }, document.querySelector('#player .step')); Engram.Pad.open()"); pg.click('[data-p=undo]'); assert ink() == 0, 'the ink was not there again'
    assert pg.evaluate("[{type:'input',numeric:true,prompt:'x'},{type:'choice',prompt:'What is $3x=9$?',options:['a']},{type:'choice',prompt:'Who won in 1945?',options:['a']},{type:'choice',prompt:'Which rock floats?',options:['a']}].map(s => Engram.Pad.wants(s))") == [True, True, False, False]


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


@check
def folded_lines_open_and_stay_open(pg):
    def words(): return pg.inner_text('#view')
    pg.evaluate("c => { const S = Engram.state(), u = Engram.courses()[c].units[0]; S.progress[c] = {}; u.lessons.forEach(l => S.progress[c][l.id] = { done: 1, best: 1, runs: 1 }); S.folders.push({ id: 'f1', name: 'Shelf', open: false }); S.meta[c].folder = 'f1'; Engram.go('settings'); }", BIO); pg.wait_for_timeout(300)
    assert 'Daily lessons' not in words(); pg.click('[data-fold="set.goals"]'); pg.click('[data-set=dailyLessons][data-v="3"]'); pg.wait_for_timeout(500)
    assert 'Daily lessons' in words() and '3 lessons' in words(), 'a setting closed its own line'
    for name, has in (('look', 'Lesson text size'), ('sound', 'Haptics'), ('memory', 'Timing made for you'), ('remind', 'Daily reminder'), ('checkpoints', 'Every few screens'), ('fixes', 'Removed cards'), ('backup', 'Restore backup'), ('about', 'Diagnostics')):
        assert has not in words(), has; pg.click('[data-fold="set.%s"]' % name); assert has in words(), has
    pg.wait_for_timeout(700); low = pg.evaluate("document.querySelector('[data-act=diag]').getBoundingClientRect().bottom - document.querySelector('#tabs').getBoundingClientRect().top"); assert low <= 0, 'what opened last is behind the tab bar'
    pg.evaluate("Engram.go('stats')"); pg.wait_for_timeout(300); pg.click('[data-fold="stats.all"]'); assert 'Peak days' in words() and 'Time learning' in words()
    pg.evaluate("Engram.go('library')"); pg.wait_for_timeout(300); assert not pg.locator('#view [data-fmenu=f1]').count() and not pg.locator('#view [data-course="%s"]' % BIO).count()
    pg.click('#view [data-toggle=f1]'); pg.wait_for_timeout(300); assert pg.locator('#view [data-fmenu=f1]').count() == 1; pg.click('#view [data-course="%s"]' % BIO); pg.wait_for_timeout(400)
    first = pg.evaluate("c => Engram.courses()[c].units[0].lessons[0].title", BIO)
    assert first not in words(), 'a finished part is not folded'; pg.click('#view .unit.won'); pg.wait_for_timeout(300)
    assert first in words() and pg.locator('#view .wonunits svg.trail').count() == 1, 'its map is not drawn'
    pg.click('#view .wonunits [data-crown]'); pg.wait_for_timeout(300); assert 'Crown earned' in pg.inner_text('.sheet.on') or 'CROWN EARNED' in pg.inner_text('.sheet.on')


@check
def one_button_looks_back_and_flags(pg):
    pg.evaluate("c => Engram.Player.startLesson(c, Engram.courses()[c].units[0].lessons[0].id, { fresh: true })", BIO); pg.wait_for_timeout(700)
    pg.evaluate("() => { const c = Engram.Player._cur(), n = c.queue.findIndex((e, i) => i && e.src && e.src.type === 'choice'); c.index = c.maxIndex = n; Engram.Player.rerender(); }"); pg.wait_for_timeout(400)
    assert not pg.locator('#player .opt .key').first.is_visible(), 'numbers beside the answers on a phone'
    pg.click('#player [data-flag]'); pg.click('.sheet.on .mopt:has-text("Look back")'); pg.wait_for_timeout(500); assert pg.locator('.sheet.on .lbitem').count() > 0
    pg.evaluate('Engram.ui.closeSheet()'); pg.wait_for_timeout(500); pg.click('#player [data-flag]'); pg.click('.sheet.on .mopt:has-text("Flag")'); pg.wait_for_timeout(300); assert pg.locator('.sheet.on [data-a=ok]').count() == 1


if __name__ == '__main__':
    names = sys.argv[1:] or [f.__name__ for f in CHECKS]
    with multiprocessing.get_context('spawn').Pool(min(4, len(names))) as pool:
        bad = 0
        for name, err in pool.imap(run, names):
            bad += bool(err); print('FAIL' if err else 'ok  ', name, '- ' + err if err else '')
    print('%d failed' % bad if bad else 'all passed'); sys.exit(1 if bad else 0)
