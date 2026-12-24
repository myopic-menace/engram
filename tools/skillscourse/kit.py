"""Authoring kit for the hands-on courses: Home repair (ev.home-repair) and Outdoors (ev.outdoors).

Lessons are written as short Python and come out as the lesson JSON that Engram reads. Edit the Python and rebuild.

House look (same thing, same look, everywhere):
  sand  = wood            white = drywall, ice, snow, plain metal    lav  = filler, compound, glue, caulk
  mint  = water you want, the right way, the answer                  sky  = other water, cold, air
  slate = metal, rock, containers                                    amber = heat, fire, light, anything to notice
  coral = the hot wire, danger, blood (never used to mean "wrong")   leaf = the ground wire, plants
"""
import json, math, os

COLORS = {'mint', 'lav', 'white', 'sky', 'deep', 'sand', 'amber', 'coral', 'leaf', 'slate', 'pink', 'ink'}
PROPS = {'x', 'y', 's', 'o', 'r', 'wr', 'n', 'rot', 'text', 'v', 'bw', 'bh'}
GRADED = {'choice', 'truefalse', 'input', 'match', 'order', 'build', 'cloze'}


def f1(v):
    v = round(float(v), 1)
    return int(v) if v == int(v) else v


# ---------------------------------------------------------------- shapes
def it(i, shape, x=0, y=0, **k): return dict({"id": i, "shape": shape, "x": f1(x), "y": f1(y)}, **k)
def ball(i, x, y, r, c='white', **k): return it(i, 'ball', x, y, r=r, color=c, **k)
def path(i, d, c='white', x=0, y=0, **k): return it(i, 'path', x, y, d=d, color=c, **k)
def line(i, d, c='white', w=3, x=0, y=0, **k): return it(i, 'path', x, y, d=d, color=c, line=w, **k)
def t(i, x, y, tx, c=None, size=15, **k):
    if c: k['color'] = c
    return it(i, 'text', x, y, text=tx, size=size, **k)
def dots(i, n, box, c='white', r=5, mx=None, **k): return dict({"id": i, "shape": "dots", "color": c, "r": r, "n": n, "max": mx or max(n, 8), "box": box}, **k)
def flow(i, x, y, to, c='mint', **k): return dict(it(i, 'flow', x, y, to=to, color=c, size=6), **k)
def arrow(i, x, y, to, c='mint', **k): return it(i, 'arrow', x, y, to=to, color=c, **k)
def drop(i, x, y, r=9, c='mint', **k): return it(i, 'drop', x, y, r=r, color=c, **k)


def box(x, y, w, h, r=8):
    r = min(r, w / 2, h / 2)
    a = [f1(v) for v in (x + r, y, x + w - r, x + w, y, x + w, y + r, y + h - r, x + w, y + h, x + w - r, y + h, x + r, x, y + h, x, y + h - r, y + r, x, y, x + r, y)]
    return "M{} {}H{}Q{} {} {} {}V{}Q{} {} {} {}H{}Q{} {} {} {}V{}Q{} {} {} {}Z".format(*a)
def rect(i, x, y, w, h, c='slate', r=8, **k): return path(i, box(x, y, w, h, r), c, **k)
def rectc(i, cx, cy, w, h, c='slate', r=8, **k):
    """A rounded box placed by its middle, so it can be moved, turned and scaled."""
    return path(i, box(-w / 2, -h / 2, w, h, r), c, cx, cy, **k)
def pts(p, close=True): return "M" + "L".join("{} {}".format(f1(a), f1(b)) for a, b in p) + ("Z" if close else "")
def poly(i, p, c='slate', x=0, y=0, **k): return path(i, pts(p), c, x, y, **k)
def sp(p, close=True, k=.9):
    """A smooth curve through points."""
    n = len(p); g = lambda j: p[j % n] if close else p[max(0, min(n - 1, j))]
    d = "M{} {}".format(f1(p[0][0]), f1(p[0][1]))
    for j in range(n if close else n - 1):
        a, b, c, e = g(j - 1), g(j), g(j + 1), g(j + 2)
        d += "C{} {} {} {} {} {}".format(*[f1(v) for v in (b[0] + (c[0] - a[0]) * k / 6, b[1] + (c[1] - a[1]) * k / 6, c[0] - (e[0] - b[0]) * k / 6, c[1] - (e[1] - b[1]) * k / 6, c[0], c[1])])
    return d + ("Z" if close else "")
def blob(i, p, c='slate', x=0, y=0, **k): return path(i, sp(p), c, x, y, **k)
def curve(i, p, c='white', w=3, x=0, y=0, **k): return line(i, sp(p, False), c, w, x, y, **k)
def circ(r, x=0, y=0): return "M{} {}A{} {} 0 1 0 {} {}A{} {} 0 1 0 {} {}Z".format(f1(x - r), f1(y), r, r, f1(x + r), f1(y), r, r, f1(x - r), f1(y))
def ring(i, x, y, r, c='amber', w=3, **k): return line(i, circ(r), c, w, x, y, **k)
def hole(i, d, x=0, y=0, c='ink', **k):
    """An evenly dark shape. The far-off speck stretches the shading, so the bright spot falls outside the shape."""
    return path(i, "M-900 -900h.01" + d, c, x, y, **k)
def cross(i, x, y, r=12, c='coral', w=6, **k): return line(i, "M{0} {0}L{1} {1}M{0} {1}L{1} {0}".format(-r, r), c, w, x, y, **k)
def tick(i, x, y, s=1, c='mint', w=6, **k): return line(i, pts([(-12 * s, 0), (-3 * s, 9 * s), (13 * s, -10 * s)], False), c, w, x, y, **k)


# ---------------------------------------------------------------- things
def screw(i, x, y, L=60, c='slate', **k):
    """A screw pointing right, its head at x, y. Turn it with rot."""
    d = "M-7 -11Q0 -11 0 -5L4 -4H{0}L{1} 0L{0} 4H4L0 5Q0 11 -7 11Z".format(L - 12, L)
    d += "".join("M{0} -7L{1} 7L{2} 7L{3} -7Z".format(a, a + 4, a + 7, a + 3) for a in range(12, L - 16, 9))
    return path(i, d, c, x, y, **k)
def flame(i, x, y, s=1, c='amber', **k):
    return path(i, "M0 -34C6 -20 22 -12 20 8C19 22 10 28 0 28C-10 28 -19 22 -20 8C-21 -4 -12 -8 -10 -20C-4 -16 -1 -22 0 -34Z", c, x, y, s=s, **k)
def house(i, x, y, w, h, c='slate', roof=None, **k):
    roof = roof or w * .36
    return poly(i, [(x - w / 2, y), (x - w / 2, y - h), (x - w / 2 - 10, y - h), (x, y - h - roof), (x + w / 2 + 10, y - h), (x + w / 2, y - h), (x + w / 2, y)], c, **k)
def person(p, x, y, s=1, c='sky', o=None, lying=False):
    """Head and shoulders-to-feet body. Items p+'h' and p+'b'. y is the feet (or the ground when lying)."""
    kw = {} if o is None else {"o": o}
    if lying:
        return [path(p + 'b', box(-34 * s, -13 * s, 76 * s, 22 * s, 11 * s), c, x, y - 9 * s, **kw), ball(p + 'h', x - 48 * s, y - 13 * s, f1(12 * s), 'sand', **kw)]
    return [path(p + 'b', box(-15 * s, -62 * s, 30 * s, 62 * s, 14 * s), c, x, y, **kw), ball(p + 'h', x, y - 78 * s, f1(13 * s), 'sand', **kw)]
def tree(p, x, y, s=1, o=None):
    kw = {} if o is None else {"o": o}
    return [path(p + 't', box(-5 * s, -30 * s, 10 * s, 30 * s, 3), 'sand', x, y, **kw),
            path(p + 'l', pts([(0, -118 * s), (30 * s, -70 * s), (18 * s, -70 * s), (38 * s, -26 * s), (-38 * s, -26 * s), (-18 * s, -70 * s), (-30 * s, -70 * s)]), 'leaf', x, y, **kw)]
def outlet(p, x, y, c='white', o=None):
    kw = {} if o is None else {"o": o}
    f = lambda dy: "M-9 {0}V{1}M9 {0}V{1}M0 {2}V{3}".format(dy - 8, dy + 2, dy + 11, dy + 12)
    return [rectc(p + 'p', x, y, 54, 88, c, 10, **kw), line(p + 's', f(-20) + f(20), 'ink', 4.5, x, y, **kw)]

def rope(i, p, c='sand', w=9, **k):
    """A piece of rope through points. Its dark edge hides what lies under it, so the order of the pieces shows over and under. Items i and i+'_'."""
    d = sp(p, False)
    return [line(i + '_', d, 'ink', w + 6, **k), line(i, d, c, w, **k)]
def ropes(*ids): return [x for i in ids for x in (i + '_', i)]


# ---------------------------------------------------------------- frames
def on(*ids): return {i: {"o": 1} for i in ids}
def off(*ids): return {i: {"o": 0} for i in ids}
def mix(*a):
    o = {}
    for d in a:
        for k, v in d.items(): o.setdefault(k, {}).update(v)
    return o
def F(md, set=None, ask=None, more=None):
    o = {"md": md}
    if ask: o["ask"] = ask
    if more: o["more"] = more
    if set: o["set"] = set
    return o
def flat(items):
    for i in items:
        if isinstance(i, (list, tuple)): yield from flat(i)
        elif i: yield i
def S(i, title, alt, items, *frames, **k): return dict({"id": i, "type": "scene", "title": title, "alt": alt, "items": list(flat(items)), "frames": list(frames)}, **k)


# ---------------------------------------------------------------- questions. The right option always comes first; the app shuffles.
def C(i, prompt, opts, ex, fb=None, pic=None, shows=None, after=None, **k):
    o = {"id": i, "type": "choice", "prompt": prompt, "options": opts, "answer": 0, "explain": ex}
    if fb: o["feedback"] = [None] + fb
    if pic: o["pic"] = pic
    if shows: o["shows"] = {str(n): {"set": s, "note": m} for n, (s, m) in shows.items()}
    if after: o["after"] = after
    o.update(k); return o
def TF(i, prompt, ans, ex, **k): return dict({"id": i, "type": "truefalse", "prompt": prompt, "answer": ans, "explain": ex}, **k)
def Z(i, text, dis, ex, **k): return dict({"id": i, "type": "cloze", "label": "The rule", "text": text, "distractors": dis, "explain": ex}, **k)
def O(i, prompt, items, ex, **k): return dict({"id": i, "type": "order", "prompt": prompt, "items": items, "explain": ex}, **k)
def M(i, prompt, pairs, ex, **k): return dict({"id": i, "type": "match", "prompt": prompt, "pairs": [list(p) for p in pairs], "explain": ex}, **k)
def N(i, prompt, ans, unit, ex, vars=None, mistakes=None, **k):
    o = {"id": i, "type": "input", "prompt": prompt, "answer": ans, "explain": ex}
    if unit: o["unit"] = unit
    if vars: o["vars"] = vars
    if mistakes: o["mistakes"] = [{"answer": a, "feedback": f} for a, f in mistakes]
    o.update(k); return o
def P(q, rev=False): q = dict(q); q["pool"] = True; q.setdefault("review", rev); return q
def Q(q): q = dict(q); q["review"] = False; return q
def back(q): q = dict(q); q["label"] = "Back to the question"; return q


class Course:
    def __init__(s, out, wording=None, replies=None):
        s.replies = replies or {}
        s.out, s.units, s.cards, s.info, s.n, s.wording, s.used = out, [], [], {}, 0, wording or {}, set()

    def unit(s, id, title, description): s.units.append({"id": id, "title": title, "description": description, "lessons": []})

    def lesson(s, id, title, minutes, icon, description, steps, cards=()):
        assert id not in s.info, id
        s.n += 1; seen, scenes = set(), {}
        steps = list(flat(steps))
        for st in steps:
            w = id + "/" + st["id"]
            if st.get("pic"): st["pic"] = dict(zip(("scene", "frame", "set"), tuple(st["pic"]) + ({},)))   # ("scene", frame) or ("scene", frame, changes)
            assert st["id"] not in seen, w + ": duplicate step id"
            seen.add(st["id"])
            if st["type"] == "scene":
                ids = {x["id"] for x in st["items"]}; scenes[st["id"]] = (ids, len(st["frames"]))
                assert len(ids) == len(st["items"]), w + ": duplicate item id"
                assert len(st["frames"]) <= 6, w
                for x in st["items"]: assert x.get("color", "white") in COLORS, w + " " + x["color"]
                for f in st["frames"]:
                    assert len(f["md"].split()) <= 45, "%s: %d words" % (w, len(f["md"].split()))
                    s.known(w, f.get("set"), ids)
            if st["type"] in GRADED: assert st.get("explain"), w + ": no explain"
            if st.get("pic"):
                assert st["pic"]["scene"] in scenes, w + ": unknown scene"
                ids, nf = scenes[st["pic"]["scene"]]; assert st["pic"]["frame"] < nf, w + ": no such frame"
                s.known(w, st["pic"]["set"], ids); s.known(w, st.get("after"), ids)
                for v in st.get("shows", {}).values(): s.known(w, v["set"], ids)
            if st["type"] == "choice":
                better = s.wording.get(id, {}).get(st["id"])
                if better:
                    st["options"] = better if len(better) == len(st["options"]) else st["options"][:1] + better
                    s.used.add((id, st["id"]))
                reply = s.replies.get(id, {}).get(st["id"])
                if reply:
                    assert not st.get("feedback"), w + ": already has replies"
                    st["feedback"] = [None] + reply; s.used.add((id, st["id"], "reply"))
                assert st.get("feedback") and all(st["feedback"][1:]), w + ": a wrong choice without a reply"
                assert 3 <= len(st["options"]) <= 4 and len(st.get("feedback", st["options"])) == len(st["options"]), w
                assert all(int(k) for k in st.get("shows", {})), w + ": shows is for wrong options"
        core = [x for x in steps if not x.get("pool")]; pool = [x for x in steps if x.get("pool")]
        graded = [x for x in core if x["type"] in GRADED]
        assert len(pool) >= 5, "%s: only %d closing questions" % (id, len(pool))
        assert any(x["type"] in ("input", "cloze", "order", "build") for x in graded), id + ": nothing he has to produce"
        rev = len([x for x in steps if x["type"] in GRADED and x.get("review") is not False]) + len(cards)
        assert 3 <= rev <= 8, "%s: %d review items" % (id, rev)
        fn = "lessons/%02d-%s.json" % (s.n, id)
        os.makedirs(os.path.join(s.out, "lessons"), exist_ok=True)
        with open(os.path.join(s.out, fn), "w", encoding="utf-8") as f:
            json.dump({"finish": {"inARow": 3, "max": 9}, "steps": steps}, f, ensure_ascii=False, indent=1); f.write("\n")
        s.units[-1]["lessons"].append({"id": id, "title": title, "minutes": minutes, "icon": icon, "description": description, "src": fn})
        for cid, front, bk in cards:
            assert cid not in [x["id"] for x in s.cards], cid
            s.cards.append({"id": cid, "lesson": id, "front": front, "back": bk})
        s.info[id] = (len(core), len(pool), rev)

    @staticmethod
    def known(w, set, ids):
        for k, v in (set or {}).items():
            assert k in ids, "%s: unknown item %s" % (w, k)
            assert not v.keys() - PROPS, "%s: %s" % (w, v.keys() - PROPS)

    def write(s, head):
        with open(os.path.join(s.out, "course.json"), "w", encoding="utf-8") as f:
            json.dump(dict(head, units=s.units, cards=s.cards), f, ensure_ascii=False, indent=1); f.write("\n")
