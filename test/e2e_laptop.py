"""Engram in a laptop window under Waydroid: mouse, keyboard, window sizes, a window left open for days.
The browser is set up the way Waydroid looks to a page: a touch device whose media queries deny any mouse or hover.
Starts its own preview server. Run: python3 test/e2e_laptop.py [name ...]   (exits 1 when a check fails)"""
import json, multiprocessing, os, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = ''  # set per check: each has its own preview server
BIO, CALC, SAMPLER = 'ev.biology2', 'engram.calculus-first-look', 'engram.sampler'
CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


def deck(pg, n=4):
    return pg.evaluate('''n => { const id = Engram.Decks.create('Dinosaurs');
      for (let i = 0; i < n; i++) Engram.courses()[id].cards.push({ id: 'c' + i, front: ['Fern', 'Moss', 'Mantle', 'Crust', 'Trilobite'][i % 5] + (i > 4 ? i : ''), back: 'Thing number ' + i });
      Engram.Decks.plan(id); Engram.Bridge.call('saveDeck', { deck: JSON.stringify(Engram.courses()[id]) }); Engram.save(true); return id; }''', n)


def step(pg, kind, course=None, extra='true'):
    """Open a lesson at its first step of this kind."""
    ok = pg.evaluate('''async ([kind, course]) => { for (const c of course ? [course] : Object.keys(Engram.courses())) for (const u of Engram.courses()[c].units) for (const l of u.lessons) {
        const s = (await Engram.loadLesson(c, l.id)).steps, i = s.findIndex(x => x.type === kind && (%s)); if (i < 0) continue;
        Engram.Player.startLesson(c, l.id, { fresh: true }); await new Promise(r => setTimeout(r, 400));
        const q = Engram.Player._cur(), at = q.queue.findIndex(e => e.src === s[i]); if (at < 0) { Engram.Player.requestClose(); await new Promise(r => setTimeout(r, 400)); continue; }
        q.queue.splice(0, at); q.index = 0; Engram.Player.rerender(); return true; } return false; }''' % extra, [kind, course])
    assert ok, 'no ' + kind + ' step to test with'
    pg.wait_for_timeout(500)


def go(pg, name, arg=None):
    pg.evaluate('([n, a]) => Engram.go(n, a)', [name, arg]); pg.wait_for_timeout(350)


@check
def the_test_browser_denies_the_mouse(pg):
    assert pg.evaluate("[matchMedia('(hover: hover)').matches, matchMedia('(pointer: fine)').matches]") == [False, False], 'this is not what Waydroid looks like'


@check
def mouse_is_noticed_and_remembered(pg):
    assert not pg.evaluate("document.documentElement.classList.contains('mouse')")
    pg.mouse.move(300, 300); pg.mouse.move(320, 320)
    assert pg.evaluate("document.documentElement.classList.contains('mouse')"), 'a moving mouse was not noticed'
    assert pg.evaluate("getComputedStyle(document.querySelector('#tabs button')).cursor") == 'pointer'
    pg.reload(); pg.wait_for_timeout(700)
    assert pg.evaluate("document.documentElement.classList.contains('mouse')"), 'forgotten after reopening'
    pg.touchscreen.tap(600, 300); pg.wait_for_timeout(100)
    assert not pg.evaluate("document.documentElement.classList.contains('mouse')"), 'a finger brings the phone behaviour back'


@check
def scrollbar_can_be_dragged(pg):
    pg.mouse.move(300, 300); pg.mouse.move(310, 300); go(pg, 'settings')
    w = pg.evaluate("(() => { const v = document.querySelector('#view'); return [v.offsetWidth - v.clientWidth, v.getBoundingClientRect().top]; })()")
    assert w[0] == 12, w
    pg.mouse.move(1208, w[1] + 20); pg.mouse.down(); pg.mouse.move(1208, w[1] + 220, steps=5); pg.mouse.up()
    assert pg.evaluate("document.querySelector('#view').scrollTop") > 150


@check
def wide_rows_follow_the_mouse(pg):
    pg.set_viewport_size({'width': 380, 'height': 620})
    pg.evaluate("() => { const S = Engram.state(); S.settings.libView = 'compact'; for (let i = 0; i < 9; i++) S.folders.push({ id: 'f' + i, name: 'A long folder name ' + i }); }")
    go(pg, 'library'); r = pg.locator('.lchips').bounding_box(); before = pg.evaluate("document.querySelector('.lchips').innerHTML.match(/class=\"[^\"]*on[^\"]*\"[^>]*/)?.[0]")
    pg.mouse.move(r['x'] + 250, r['y'] + 15); pg.mouse.down(); pg.mouse.move(r['x'] + 60, r['y'] + 15, steps=6); pg.mouse.up(); pg.wait_for_timeout(200)
    assert pg.evaluate("document.querySelector('.lchips').scrollLeft") > 120, 'the row did not move'
    assert pg.evaluate("document.querySelector('.lchips').innerHTML.match(/class=\"[^\"]*on[^\"]*\"[^>]*/)?.[0]") == before, 'letting go chose a folder'


@check
def swipe_a_picture_card_with_the_mouse(pg):
    d = deck(pg); pg.evaluate("d => Engram.Player.startReview(d, 'cards')", d); pg.wait_for_timeout(500)
    pg.keyboard.press('Space'); pg.wait_for_timeout(600)
    b = pg.locator('.flash').bounding_box(); x, y = b['x'] + b['width'] / 2, b['y'] + b['height'] / 2
    pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x + 200, y, steps=8); pg.mouse.up(); pg.wait_for_timeout(400)
    assert pg.evaluate('Engram.Player._cur().index') == 1


@check
def lesson_by_keyboard(pg):
    pg.evaluate("c => { const m = Engram.courses()[c]; Engram.Player.startLesson(c, m.units[0].lessons[0].id, { fresh: true }); }", BIO); pg.wait_for_timeout(800)
    dots = "document.querySelectorAll('#player .scdots .on').length"
    assert pg.evaluate(dots) == 1; pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(400)
    assert pg.evaluate(dots) == 2, 'the right arrow should move the picture on'
    pg.keyboard.press('ArrowLeft'); pg.wait_for_timeout(400); assert pg.evaluate(dots) == 1, 'the left arrow should go back'


@check
def choice_by_keyboard(pg):
    step(pg, 'choice', CALC); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(100)
    assert pg.evaluate('Engram.Player._cur().index') == 0 and not pg.locator('.fb.on').count(), 'the right arrow must not pass a question'
    pg.keyboard.press('2'); assert pg.locator('#player .opt.sel').count() == 1
    pg.wait_for_timeout(300); pg.keyboard.press('Enter'); pg.wait_for_timeout(500); assert pg.locator('.fb.on').count() == 1
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400); assert pg.evaluate('Engram.Player._cur().index') == 1


@check
def click_an_answer_then_enter(pg):
    step(pg, 'choice', CALC); pg.click('#player .opt >> nth=0'); pg.wait_for_timeout(300); pg.keyboard.press('Enter'); pg.wait_for_timeout(500)
    assert pg.locator('.fb.on').count() == 1, 'Enter should check the answer that was clicked'


@check
def true_false_by_letter(pg):
    step(pg, 'truefalse'); pg.keyboard.press('f'); assert pg.locator('.tf [data-v="0"].sel').count() == 1
    pg.keyboard.press('t'); assert pg.locator('.tf [data-v="1"].sel').count() == 1


@check
def tiles_by_keyboard(pg):
    step(pg, 'order'); n = pg.locator('.bank .chip').count()
    for k in range(n):
        pg.keyboard.press(str(k + 1)); pg.keyboard.press(str(k + 1))  # the second press must not add it again
    assert pg.locator('.answer-line [data-p]').count() == n
    pg.keyboard.press('Backspace'); assert pg.locator('.answer-line [data-p]').count() == n - 1
    pg.locator('.bank .chip:not(.used)').focus(); pg.keyboard.press('Tab'); pg.keyboard.press('Shift+Tab'); pg.keyboard.press('Enter'); pg.keyboard.press('Enter')
    assert pg.locator('.answer-line [data-p]').count() == n, 'Enter twice on one tile added it twice'


@check
def blanks_take_a_tile_once(pg):
    step(pg, 'cloze'); pg.evaluate("() => { const b = document.querySelector('.bank .chip'); b.click(); b.click(); }")
    assert pg.locator('.blank.filled').count() == 1, 'one tile filled two blanks'


@check
def number_tiles_are_not_picked_by_number(pg):
    step(pg, 'cloze'); pg.evaluate("() => { document.querySelectorAll('.bank .chip')[1].textContent = '2'; }"); pg.keyboard.press('3')
    assert pg.locator('.blank.filled').count() == 0


@check
def pages_by_keyboard(pg):
    for k, name in (('2', 'library'), ('3', 'review'), ('4', 'stats'), ('1', 'today')):
        pg.keyboard.press('Control+' + k); pg.wait_for_timeout(350); assert pg.evaluate('Engram.route().name') == name, name
    top = "document.querySelector('#view').scrollTop"
    go(pg, 'settings'); pg.keyboard.press('ArrowDown'); a = pg.evaluate(top); pg.keyboard.press('PageDown'); pg.wait_for_timeout(600); b = pg.evaluate(top)
    assert 0 < a < b, [a, b]
    pg.keyboard.press('End'); pg.wait_for_timeout(700); assert pg.evaluate("(() => { const v = document.querySelector('#view'); return v.scrollHeight - v.clientHeight - v.scrollTop; })()") < 3
    pg.keyboard.press('Home'); pg.wait_for_timeout(700); assert pg.evaluate(top) == 0
    pg.keyboard.press('Escape'); pg.wait_for_timeout(350); assert pg.evaluate('Engram.route().name') == 'today'
    pg.click('#tabs [data-tab=stats]'); pg.wait_for_timeout(350); pg.keyboard.press('Space'); pg.wait_for_timeout(600); assert pg.evaluate(top) > 100, 'Space after a click should scroll'


@check
def cards_open_with_tab_and_enter(pg):
    pg.evaluate("Engram.state().settings.libView = 'classic'"); go(pg, 'library')
    for _ in range(40):
        pg.keyboard.press('Tab')
        if pg.evaluate("!!document.activeElement.dataset.course"):
            break
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400); assert pg.evaluate('Engram.route().name') == 'course'


@check
def focus_stays_after_a_setting(pg):
    go(pg, 'settings'); pg.click('[data-fold="set.goals"]'); pg.keyboard.press('Tab')
    pg.evaluate("document.querySelector('[data-set=dailyLessons][data-v=\"3\"]').focus()"); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    assert pg.evaluate("document.activeElement.dataset.set + document.activeElement.dataset.v") == 'dailyLessons3', 'the keyboard lost its place'


@check
def menus_and_help(pg):
    go(pg, 'library'); pg.evaluate("Engram.ACTIONS.add()"); pg.wait_for_timeout(500)
    pg.keyboard.press('ArrowDown'); pg.keyboard.press('ArrowDown'); assert 'Import' in pg.evaluate('document.activeElement.innerText')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(600); assert not pg.locator('.sheet').count() and pg.evaluate('Engram.route().name') == 'library', 'Escape closed more than the menu'
    pg.keyboard.press('Shift+?'); pg.wait_for_timeout(500); assert 'Backspace' in pg.inner_text('.sheet.on'); pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
    go(pg, 'settings'); assert pg.locator('[data-act=keys]').count() == 1


@check
def phones_do_not_see_the_key_list(pg):
    pg.locator('#tabs [data-tab=stats]').tap(); go(pg, 'settings'); assert pg.locator('[data-act=keys]').count() == 0


@check
def text_size_keys(pg):
    pg.keyboard.press('Control+='); assert pg.evaluate("[Engram.state().settings.textScale, document.documentElement.style.getPropertyValue('--ts')]") == [1.15, '1.15']
    pg.keyboard.press('Control+0'); assert pg.evaluate("Engram.state().settings.textScale") == 1


@check
def typing_is_left_alone(pg):
    d = deck(pg); go(pg, 'cardlist', d); pg.click('#view textarea'); pg.keyboard.type('Fern? - 1/2 of it\nT - f 3'); assert pg.input_value('#view textarea') == 'Fern? - 1/2 of it\nT - f 3'
    n = pg.evaluate("d => Engram.courses()[d].cards.length", d); pg.keyboard.press('Control+Enter'); pg.wait_for_timeout(500)
    assert pg.evaluate("d => Engram.courses()[d].cards.length", d) == n + 2, 'Ctrl Enter should add the list'


@check
def a_window_left_open_gets_the_new_day(pg):
    deck(pg); pg.evaluate("Engram.go('today')"); day = pg.evaluate('Engram.today()')
    pg.evaluate("() => { const D = Date, by = 864e5 * 2; window.Date = class extends D { constructor(...a) { a.length ? super(...a) : super(D.now() + by); } static now() { return D.now() + by; } }; Engram.clock(); }"); pg.wait_for_timeout(200)
    now = pg.evaluate('Engram.today()'); assert now != day and pg.evaluate("k => !!Engram.state().days[k]", now), 'no new day'
    want = pg.evaluate("new Date().toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' })"); assert want in pg.inner_text('#view'), 'Today still shows the old date'


@check
def the_new_day_waits_for_a_writer(pg):
    d = deck(pg); go(pg, 'card', d + '|'); pg.fill('#view [data-f=front]', 'Ammonite')
    pg.evaluate("() => { const D = Date, by = 864e5; window.Date = class extends D { constructor(...a) { a.length ? super(...a) : super(D.now() + by); } static now() { return D.now() + by; } }; Engram.clock(); }"); pg.wait_for_timeout(200)
    assert pg.input_value('#view [data-f=front]') == 'Ammonite'


@check
def closing_the_window_keeps_the_place(pg):
    step(pg, 'choice', CALC, '!x.predict'); pg.keyboard.press('1'); pg.wait_for_timeout(300); pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
    pg.evaluate('Engram.leaving()'); r = pg.evaluate("JSON.parse(localStorage.getItem('engram-state')).resume"); assert r and r['answered'] == 1, r


@check
def every_window_size(pg):
    """Nothing runs off the side, and a game's answers and the way on are on screen in an ordinary laptop window."""
    d = deck(pg, 5)
    for w, h in ((1706, 900), (1214, 620), (853, 860), (607, 620), (360, 420)):
        pg.set_viewport_size({'width': w, 'height': h})
        for r in ('today', 'library', 'review', 'stats', 'settings', 'collection'):
            go(pg, r); assert pg.evaluate("(() => { const v = document.querySelector('#view'); return Math.max(v.scrollWidth - v.clientWidth, document.documentElement.scrollWidth - innerWidth); })()") <= 1, [r, w]
        if h < 600:
            continue
        pg.evaluate("d => Engram.Player.startReview(d, 'dig')", d); pg.wait_for_timeout(600)
        low = pg.evaluate("Math.max(...[...document.querySelectorAll('#player .opt')].map(o => o.getBoundingClientRect().bottom))"); assert low <= h, ['dig answers cut off', w, h, low]
        pg.evaluate("Engram.Player.requestClose()"); pg.wait_for_timeout(400)


@check
def skies_are_small_pictures(pg):
    go(pg, 'collection'); pg.click('[data-fold="coll.sky"]'); b = pg.locator('.citem .pv.sky').first.bounding_box(); assert abs(b['width'] - b['height']) < 2, b


@check
def big_windows_center_the_page(pg):
    d = deck(pg)
    for w, want in ((1920, 1120), (1600, 1120), (1161, 1120), (1159, 1119), (800, 760), (390, 350)):
        pg.set_viewport_size({'width': w, 'height': 800})
        for name, arg in (('today', None), ('library', None), ('review', None), ('stats', None), ('settings', None), ('deck', d)):
            go(pg, name, arg)
            box = pg.evaluate("""() => { const v = document.querySelector('#view'), c = getComputedStyle(v), l = parseFloat(c.paddingLeft), r = parseFloat(c.paddingRight), b = v.getBoundingClientRect();
              return { l, r, b: [b.left, b.width], inner: v.clientWidth - l - r, over: v.scrollWidth - v.clientWidth, art: (document.querySelector('#view > .art') || v).getBoundingClientRect().width } }""")
            assert abs(box['inner'] - want) < 1.5 and abs(box['l'] - box['r']) < 1 and box['b'] == [0, w] and box['over'] <= 0 and box['art'] == w, [w, name, box]


@check
def answer_lines_up_with_its_question(pg):
    step(pg, 'choice', CALC); pg.keyboard.press('1'); pg.wait_for_timeout(300); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    a, b = pg.locator('.fb.on .btn.primary').bounding_box(), pg.locator('#player .opt').first.bounding_box()
    assert abs(a['x'] - b['x']) < 2 and abs(a['width'] - b['width']) < 2, [a, b]


def run(name):
    global URL
    at = [c.__name__ for c in CHECKS].index(name); f = CHECKS[at]; port = 8900 + at; URL = 'http://localhost:%d/' % port
    srv = subprocess.Popen([sys.executable, ROOT + '/tools/preview.py'] + [ROOT + '/course-src/' + c for c in ('biology', 'calculus-first-look', 'sampler')] + ['--no-open', '--port=%d' % port], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(URL + 'api/courses'); break
            except OSError:
                time.sleep(.1)
        with sync_playwright() as p:
            bars = f is scrollbar_can_be_dragged  # the test browser hides every scrollbar otherwise
            b = p.chromium.launch(ignore_default_args=['--hide-scrollbars'] if bars else None); pg = b.new_context(viewport={'width': 1214, 'height': 620}, has_touch=True, is_mobile=not bars).new_page(); errs = []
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
