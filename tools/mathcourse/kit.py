"""Authoring kit for the Engram Mathematics course (ev.mathematics2).

Lessons are written as short Python and come out as the lesson JSON that Engram reads.
The JSON in course-src/mathematics is the source of truth once it is committed.

House look for this course (same thing, same look, everywhere):
  mint   = the amount we are following (filled parts, the answer, a marker)
  slate  = what is empty, a container, an axis block
  sand   = everyday objects (pizza, paper, money)
  sky    = a second amount, when two are compared
  amber  = the unknown (x), and anything to notice
  coral  = a debt or a loss (never used to mean "wrong")
  lav    = a third thing, rarely
"""
import json, math, os, re

W, H = 340, 260
COLORS = ['mint', 'lav', 'white', 'sky', 'deep', 'sand', 'amber', 'coral', 'leaf', 'slate', 'pink', 'ink']
PROPS = ['x', 'y', 's', 'o', 'r', 'wr', 'n', 'rot', 'text', 'v', 'bw', 'bh']


def f1(v):
    v = round(float(v), 1)
    return int(v) if v == int(v) else v


def rr(x, y, w, h, r=8):
    """Rounded rectangle path."""
    r = min(r, w / 2, h / 2)
    a = [f1(t) for t in (x + r, y, x + w - r, x + w, y, x + w, y + r, y + h - r, x + w, y + h, x + w - r, y + h,
                         x + r, x, y + h, x, y + h - r, y + r, x, y, x + r, y)]
    return "M{} {}H{}Q{} {} {} {}V{}Q{} {} {} {}H{}Q{} {} {} {}V{}Q{} {} {} {}Z".format(*a)


def poly(*pts, close=True):
    return "M" + "L".join("{} {}".format(f1(x), f1(y)) for x, y in pts) + ("Z" if close else "")


def seg(*pts):
    """Open line through points."""
    return poly(*pts, close=False)


def wedge(cx, cy, r, a0, a1):
    """Pie slice from angle a0 to a1, degrees, 0 = up, clockwise."""
    p = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    x0, y0 = p(a0); x1, y1 = p(a1)
    return "M{} {}L{} {}A{} {} 0 {} 1 {} {}Z".format(f1(cx), f1(cy), f1(x0), f1(y0), r, r, 1 if a1 - a0 > 180 else 0, f1(x1), f1(y1))


def hop(xa, xb, y, h=34):
    """An arc from xa to xb above y, ending in a small arrowhead."""
    xm = (xa + xb) / 2
    cx, cy = xm, y - 2 * h
    # direction of travel at the end of the curve
    dx, dy = xb - cx, y - cy
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    ang = math.atan2(uy, ux)
    hd = lambda o: (xb - 9 * math.cos(ang + o), y - 9 * math.sin(ang + o))
    a, b = hd(.55), hd(-.55)
    return "M{} {}Q{} {} {} {}M{} {}L{} {}L{} {}".format(f1(xa), f1(y), f1(cx), f1(cy), f1(xb), f1(y), f1(a[0]), f1(a[1]), f1(xb), f1(y), f1(b[0]), f1(b[1]))


def cells(x, y, w, h, cols, rows, gap=3, r=5):
    """Paths of a cols × rows grid of rounded cells filling w × h, row by row."""
    cw, ch = (w - gap * (cols - 1)) / cols, (h - gap * (rows - 1)) / rows
    return [rr(x + c * (cw + gap), y + q * (ch + gap), cw, ch, r) for q in range(rows) for c in range(cols)]


def F(a, b):
    """A stacked fraction for prose."""
    return "$\\frac{" + str(a) + "}{" + str(b) + "}$"


def grid_at(x, y, cols, rows, dx, dy=None):
    dy = dx if dy is None else dy
    return [[f1(x + c * dx), f1(y + r * dy)] for r in range(rows) for c in range(cols)]


_W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jost500.json"), encoding="utf-8"))


def tw(text, size):
    """Width of a piece of text in the picture font."""
    return sum(_W.get(ch, .56) for ch in text) * size


def _parts(spec):
    """'10^-1 ÷ 10^-4' -> [('n', '10'), ('e', '−1'), ('n', ' ÷ 10'), ('e', '−4')]"""
    out, i = [], 0
    for m in re.finditer(r"\^(-?[0-9a-z]+(?:\.[0-9]+)?)", spec):
        if m.start() > i: out.append(("n", spec[i:m.start()]))
        out.append(("e", m.group(1).replace("-", "−")))
        i = m.end()
    if i < len(spec): out.append(("n", spec[i:]))
    return out


def words(md):
    return len([w for w in md.split() if w])


class Scene:
    def __init__(s, id, title, alt, w=None, h=None):
        s.d = {"id": id, "type": "scene", "title": title, "alt": alt, "items": [], "frames": []}
        if w: s.d["w"] = w
        if h: s.d["h"] = h
        s.ids = {}

    # ---- items
    def add(self, id, shape, **kw):
        assert id not in self.ids, "duplicate item " + id + " in " + self.d["id"]
        it = {"id": id, "shape": shape}
        for k, v in kw.items():
            if v is None: continue
            if k in ("x", "y") and v == 0 and shape == "path": continue
            if k == "scale": k = "s"
            it[k] = f1(v) if isinstance(v, float) else v
        if "color" in it: assert it["color"] in COLORS, it["color"]
        self.ids[id] = it
        self.d["items"].append(it)
        return id

    def path(s, id, d, color="slate", line=None, o=None, x=0, y=0, rot=None, scale=None):
        return s.add(id, "path", x=x, y=y, d=d, color=color, line=line, o=o, rot=rot, scale=scale)

    def rect(s, id, x, y, w, h, color="slate", r=8, o=None, line=None):
        return s.path(id, rr(x, y, w, h, r), color, line=line, o=o)

    def text(s, id, x, y, text, size=16, color=None, anchor=None, o=None):
        return s.add(id, "text", x=x, y=y, text=text, size=size, color=color, anchor=anchor, o=o)

    def ball(s, id, x, y, r=10, color="mint", text=None, size=None, o=None):
        return s.add(id, "ball", x=x, y=y, r=r, color=color, text=text, size=size, o=o)

    def arrow(s, id, x, y, dx, dy, color=None, o=None):
        return s.add(id, "arrow", x=x, y=y, to=[f1(dx), f1(dy)], color=color, o=o)

    def dots(s, id, at, n, r=6, color="mint", text=None, o=None):
        return s.add(id, "dots", at=at, n=n, r=r, color=color, text=text, o=o)

    # ---- composites
    def chip(s, id, x, y, w, h, text, color="slate", size=15, o=None, r=10):
        """A rounded card with a word on it. Two items: id and id+'t'."""
        s.rect(id, x, y, w, h, color, r=r, o=o)
        s.text(id + "t", x + w / 2, y + h / 2 + size * .36, text, size, color=("ink" if color not in ("slate", "deep") else None), o=o)
        return id

    def frac(s, id, x, y, num, den, size=20, color=None, o=None):
        """A stacked fraction centered on x, bar at y. Items: id+'n', id+'b', id+'d'."""
        wd = max(len(str(num)), len(str(den))) * size * .62 + 6
        s.text(id + "n", x, y - 7, str(num), size, color, o=o)
        s.path(id + "b", "M{} {}H{}".format(f1(x - wd / 2), f1(y), f1(x + wd / 2)), color or "white", line=2.5, o=o)
        s.text(id + "d", x, y + size * .78 + 4, str(den), size, color, o=o)
        return id

    def numline(s, p, lo, hi, x0=26, x1=314, y=150, step=1, every=1, fmt=None, size=14, zero=True, label_dy=29, tick=7, skip=()):
        """A number line. Returns X(v) -> x. Items: p+'ax', p+'tk', labels p+'l<i>'."""
        fmt = fmt or (lambda v: ("−" + str(abs(f1(v))) if v < 0 else str(f1(v))))
        X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
        s.path(p + "ax", "M{} {}H{}".format(f1(x0 - 10), f1(y), f1(x1 + 10)), "white", line=3)
        n = int(round((hi - lo) / step))
        vals = [lo + i * step for i in range(n + 1)]
        s.path(p + "tk", "".join("M{} {}V{}".format(f1(X(v)), f1(y - tick), f1(y + tick)) for v in vals), "white", line=2)
        for i, v in enumerate(vals):
            if i % every == 0 and v not in skip:
                s.text(p + "l%d" % i, X(v), y + label_dy, fmt(v), size, color=("amber" if (zero and abs(v) < 1e-9) else None))
        return X

    def bar(s, p, x, y, w, h, n, k=0, color="mint", base="slate", gap=3, r=5, o=None, base_o=.8):
        """A bar cut into n equal parts with the first k filled. Items p+'b' and p+'f'. Returns the part width."""
        sw = (w - gap * (n - 1)) / n
        s.path(p + "b", "".join(rr(x + i * (sw + gap) + 1, y + 1, sw - 2, h - 2, r) for i in range(n)), base, line=2, o=(base_o if o is None else o))
        if k:
            s.path(p + "f", "".join(rr(x + i * (sw + gap), y, sw, h, r) for i in range(k)), color, o=o)
        return sw

    def pie(s, p, cx, cy, r, n, k=0, color="sand", base="slate", gap=1.8, o=None, base_o=.55, start=0):
        """A round thing cut into n equal slices with the first k filled. Items p+'b' and p+'f'."""
        st = 360 / n
        sl = lambda i: wedge(cx, cy, r, start + i * st + gap, start + (i + 1) * st - gap)
        s.path(p + "b", "".join(sl(i) for i in range(n)), base, o=(base_o if o is None else o))
        if k: s.path(p + "f", "".join(sl(i) for i in range(k)), color, o=o)

    def lines(s, p, x, y, texts, size=17, gap=27, anchor="start", color=None, shown=0):
        """Lines of working, the first `shown` visible. Items p+'0', p+'1', …"""
        for i, t in enumerate(texts):
            s.text(p + str(i), x, y + i * gap, t, size, color=color, anchor=anchor, o=(None if i < shown else 0))
        return [p + str(i) for i in range(len(texts))]

    def rich(s, id, x, y, spec, size=20, color=None, anchor="middle", o=None):
        """Words with real raised exponents: "10^2 × 10^3 = 10^5". Returns the ids of the pieces."""
        parts = _parts(spec)
        es = size * .62
        width = sum(tw(t, size) if kind == "n" else tw(t, es) + size * .05 for kind, t in parts)
        cx = x - (width if anchor == "end" else width / 2 if anchor == "middle" else 0)
        ids = []
        for i, (kind, t) in enumerate(parts):
            pid = "%s%d" % (id, i)
            if kind == "n":
                lead = len(t) - len(t.lstrip(" "))
                if t.strip(): s.text(pid, cx + lead * _W[" "] * size, y, t.strip(), size, color=color, anchor="start", o=o); ids.append(pid)
                cx += tw(t, size)
            else:
                s.text(pid, cx + size * .03, y - size * .4, t, f1(es), color=color, anchor="start", o=o); ids.append(pid)
                cx += tw(t, es) + size * .05
        return ids

    def eqlines(s, p, x, y, pairs, size=20, gap=34, color=None, shown=0, sign="="):
        """Lines of working lined up on their equals signs. pairs are (left, right). Returns the ids to show, line by line."""
        out = []
        for i, (l, r) in enumerate(pairs):
            o = None if i < shown else 0
            a = s.rich("%s%dl" % (p, i), x, y + i * gap, l, size, color=color, anchor="end", o=o)
            b = s.rich("%s%dr" % (p, i), x + size * .32, y + i * gap, sign + " " + r, size, color=color, anchor="start", o=o)
            out.append(a + b)
        return out

    def axes(s, p, xr, yr, xt, yt, x0=50, x1=326, y0=220, y1=16, xfmt=None, yfmt=None, xname=None, yname=None, size=12, xl=None, yl=None):
        """Axes that meet at the bottom left, with a faint grid, drawn to look like the app's own graphs.

        xr, yr: the ranges (both start at 0). xt, yt: where the grid lines go. xl, yl: which of those get a number (default: all).
        xname sits under the numbers; yname runs up the left edge. Items: p+'gd', p+'ax', p+'x<i>', p+'y<i>', p+'xn', p+'yn'.
        Returns X(v), Y(v)."""
        fm = lambda v: ("−" + str(abs(f1(v))) if v < 0 else "{:,}".format(f1(v)))
        xfmt, yfmt = xfmt or fm, yfmt or fm
        X = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
        Y = lambda v: y0 - (y0 - y1) * (v - yr[0]) / (yr[1] - yr[0])
        grid = "".join("M{} {}V{}".format(f1(X(v)), y0, y1) for v in xt if v != xr[0]) + "".join("M{} {}H{}".format(x0, f1(Y(v)), x1) for v in yt if v != yr[0])
        s.path(p + "gd", grid, "slate", line=1, o=.45)
        s.path(p + "ax", "M{} {}V{}H{}".format(x0, y1 - 6, y0, x1 + 6), "white", line=2)
        for i, v in enumerate(xt):
            if xl is None or v in xl: s.text("%sx%d" % (p, i), X(v), y0 + 16, xfmt(v), size)
        for i, v in enumerate(yt):
            if v == yr[0] == 0 and xr[0] == 0: continue          # one 0 at the corner is enough
            if yl is None or v in yl: s.text("%sy%d" % (p, i), x0 - 7, Y(v) + size * .35, yfmt(v), size, anchor="end")
        if xname: s.text(p + "xn", (x0 + x1) / 2, y0 + 34, xname, size + 1, "mint")
        if yname: s.add(p + "yn", "text", x=16, y=(y0 + y1) / 2, text=yname, size=size + 1, color="mint", rot=-90)
        return X, Y

    # ---- frames
    def frame(s, md, set=None, ask=None, more=None):
        assert words(md) <= 45, "frame too long (%d words): %s" % (words(md), md)
        f = {"md": md}
        if set:
            for i, ch in set.items():
                assert i in s.ids, "frame sets unknown item %s in %s" % (i, s.d["id"])
                for k in ch: assert k in PROPS, k
            f["set"] = set
        if more: f["more"] = more
        if ask: f["ask"] = ask
        s.d["frames"].append(f)
        return s

    def step(s):
        assert s.d["frames"], "scene without frames: " + s.d["id"]
        assert len(s.d["frames"]) <= 6
        return s.d


class Scale:
    """A balance: a beam on a stand with a pan at each end. Things sit on the pans and move with them.

    sc: Scene. cx, cy: the pivot. arm: half the beam's length.
    put(side, id, dx, dy) registers an item (already added to the scene) as sitting on a pan,
    at dx, dy from the middle of the pan's top. tilt(deg) gives the `set` for that tilt (positive: right side down).
    """
    def __init__(s, sc, p="sc", cx=170, cy=96, arm=104, drop=44, pan=74):
        s.sc, s.p, s.cx, s.cy, s.arm, s.drop, s.pan = sc, p, cx, cy, arm, drop, pan
        s.on = {"L": [], "R": []}
        sc.path(p + "st", poly((cx - 26, cy + 118), (cx + 26, cy + 118), (cx + 5, cy), (cx - 5, cy)), "slate")
        sc.path(p + "bm", "M{} 0H{}".format(-arm, arm), "white", line=5, x=cx, y=cy)
        hang = "M0 0L{} {}M0 0L{} {}".format(-pan / 2 + 6, drop, pan / 2 - 6, drop)
        plate = rr(-pan / 2, drop, pan, 7, 3.5)
        for side in "LR":
            x = cx + (-arm if side == "L" else arm)
            sc.path(p + side + "h", hang, "white", line=1.5, x=x, y=cy, o=.7)
            sc.path(p + side + "p", plate, "slate", x=x, y=cy)
        sc.ball(p + "pv", cx, cy, 6, "white")

    def top(s, side):
        """Middle of the top of a pan when level."""
        return (s.cx + (-s.arm if side == "L" else s.arm), s.cy + s.drop)

    def put(s, side, id, dx=0, dy=0):
        it = s.sc.ids[id]
        x, y = s.top(side)
        it["x"], it["y"] = f1(x + dx), f1(y + dy)
        s.on[side].append((id, dx, dy))
        return id

    def tilt(s, deg):
        t = math.radians(deg)
        out = {s.p + "bm": {"rot": deg}}
        for side in "LR":
            a = -s.arm if side == "L" else s.arm
            ex, ey = s.cx + a * math.cos(t), s.cy + a * math.sin(t)
            for part in ("h", "p"):
                out[s.p + side + part] = {"x": f1(ex), "y": f1(ey)}
            for id, dx, dy in s.on[side]:
                out[id] = {"x": f1(ex + dx), "y": f1(ey + s.drop + dy)}
        return out


# ---------------------------------------------------------------- questions
def _q(d, kw):
    for k in ("pool", "review", "pic", "shows", "after", "hint", "label", "variants", "vars", "require", "unit", "mistakes", "accept",
              "tolerance", "display", "placeholder", "shuffle", "figure", "ref", "math", "positive"):
        if kw.get(k) is not None: d[k] = kw.pop(k)
    kw = {k: v for k, v in kw.items() if v is not None}
    assert not kw, "unknown field(s) %s" % list(kw)
    return d


def choice(id, prompt, options, explain, feedback=None, answer=0, **kw):
    assert len(options) >= 3, id + ": choice needs 3 or more options"
    options = [o.replace("\\frac", "\\dfrac") for o in options]   # fractions in answers at full size
    d = {"id": id, "type": "choice", "prompt": prompt, "options": options, "answer": answer, "explain": explain}
    if feedback is not None:
        if len(feedback) == len(options) - 1 and answer == 0: feedback = [None] + list(feedback)
        assert len(feedback) == len(options), id + ": feedback needs one entry per option"
        d["feedback"] = feedback
    return _q(d, kw)


def tf(id, prompt, answer, explain, **kw):
    return _q({"id": id, "type": "truefalse", "prompt": prompt, "answer": answer, "explain": explain}, kw)


def inp(id, prompt, answer, explain, **kw):
    return _q({"id": id, "type": "input", "prompt": prompt, "answer": answer, "explain": explain}, kw)


def cloze(id, text, distractors, explain, **kw):
    kw.setdefault("label", "The rule")
    return _q({"id": id, "type": "cloze", "text": text, "distractors": distractors, "explain": explain}, kw)


def order(id, prompt, items, explain, **kw):
    return _q({"id": id, "type": "order", "prompt": prompt, "items": items, "explain": explain}, kw)


def match(id, prompt, pairs, explain, **kw):
    return _q({"id": id, "type": "match", "prompt": prompt, "pairs": [list(p) for p in pairs], "explain": explain}, kw)


def build(id, prompt, answer, distractors, explain, **kw):
    return _q({"id": id, "type": "build", "prompt": prompt, "answer": answer, "distractors": distractors, "explain": explain}, kw)


def text(id, md):
    return {"id": id, "type": "text", "md": md}


def graph(id, md, **kw):
    d = {"id": id, "type": "graph", "md": md}
    d.update(kw)
    return d


def pic(scene, frame=0, set=None):
    return {"scene": scene, "frame": frame, "set": set or {}}


def own(sc):
    """A one-off picture for a question, from a Scene builder (no frames)."""
    return {"items": sc.d["items"], "alt": sc.d["alt"]}


GRADED = ('choice', 'truefalse', 'input', 'match', 'order', 'build', 'cloze')


class Course:
    def __init__(s, out):
        s.out, s.units, s.cards, s.lessons, s.n = out, [], [], {}, 0

    def unit(s, id, title, description):
        s.units.append({"id": id, "title": title, "description": description, "lessons": []})

    def lesson(s, id, title, minutes, icon, description, steps, cards=(), finish=(3, 9)):
        assert id not in s.lessons, id
        s.n += 1
        steps = [st.step() if isinstance(st, Scene) else st for st in steps]
        ids = set()
        for st in steps:
            assert st["id"] not in ids, "%s: duplicate step id %s" % (id, st["id"])
            ids.add(st["id"])
            if st["type"] in GRADED:
                assert st.get("explain"), "%s/%s: no explain" % (id, st["id"])
            if st.get("pic") and "scene" in st["pic"]:
                assert st["pic"]["scene"] in ids, "%s/%s: pic names a scene that comes later or is missing" % (id, st["id"])
        core = [st for st in steps if not st.get("pool")]
        pool = [st for st in steps if st.get("pool")]
        assert len(pool) >= 5, "%s: only %d closing questions" % (id, len(pool))
        assert len(core) <= 18, "%s: %d steps" % (id, len(core))
        graded = [st for st in core if st["type"] in GRADED]
        assert any(st["type"] in ("input", "cloze", "order", "build") for st in graded), id + ": nothing he has to produce"
        rev = len([st for st in graded if st.get("review") is not False]) + len(cards)
        assert 3 <= rev <= 8, "%s: %d review items" % (id, rev)
        fn = "lessons/%02d-%s.json" % (s.n, id)
        body = {"finish": {"inARow": finish[0], "max": finish[1]}, "steps": steps}
        os.makedirs(os.path.join(s.out, "lessons"), exist_ok=True)
        with open(os.path.join(s.out, fn), "w", encoding="utf-8") as f:
            json.dump(body, f, ensure_ascii=False, indent=1)
            f.write("\n")
        s.units[-1]["lessons"].append({"id": id, "title": title, "minutes": minutes, "icon": icon, "description": description, "src": fn})
        for c in cards:
            cid, front, back = c
            assert cid not in [x["id"] for x in s.cards], cid
            s.cards.append({"id": cid, "lesson": id, "front": front, "back": back})
        s.lessons[id] = {"steps": len(core), "pool": len(pool), "review": rev}

    def write(s, head):
        m = dict(head)
        m["units"] = s.units
        m["cards"] = s.cards
        with open(os.path.join(s.out, "course.json"), "w", encoding="utf-8") as f:
            json.dump(m, f, ensure_ascii=False, indent=1)
            f.write("\n")


def fo(id, o):
    """Show or hide a stacked fraction made with Scene.frac."""
    return {id + "n": {"o": o}, id + "b": {"o": o}, id + "d": {"o": o}}


def mg(*ds):
    out = {}
    for d in ds:
        for k, v in d.items(): out.setdefault(k, {}).update(v)
    return out


def _flat(ids):
    for i in ids:
        if isinstance(i, (tuple, list)): yield from _flat(i)
        else: yield i


def show(*ids): return {i: {"o": 1} for i in _flat(ids)}
def hide(*ids): return {i: {"o": 0} for i in _flat(ids)}


def P(b, e):
    """A power for prose: P(2, 5) is 2 to the fifth."""
    return "$" + str(b) + "^{" + str(e) + "}$"


# ---------------------------------------------------------------- graphs
# colours for `graph` steps that match the pictures: mint is the line we follow, sky a second line, amber what to notice
MINT, SKY, AMBER = "#9FE9DC", "#A9D8F5", "#FFD98F"


def ln(X, Y, a, b, f):
    """A straight stroke of y = f(x) from x = a to x = b, on axes made by Scene.axes."""
    return seg((X(a), Y(f(a))), (X(b), Y(f(b))))


def curve(X, Y, f, a, b, n=48):
    """A smooth stroke of y = f(x) from x = a to x = b."""
    return seg(*[(X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)])


def guide(X, Y, x, y):
    """Up from the x-axis to a point, then across to the y-axis."""
    return "M{} {}V{}H{}".format(f1(X(x)), f1(Y(0)), f1(Y(y)), f1(X(0)))


def note(sc, id, x, y, text, o=None, color="mint", size=13, anchor="start"):
    """A small remark beside a picture or a line of working."""
    return sc.text(id, x, y, text, size, color, anchor=anchor, o=o)


SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sup(b, e):
    """A power for words inside a picture, where maths formatting isn't available."""
    return str(b) + str(e).translate(SUP)


# ---------------------------------------------------------------- shorthand for units 7 and later
def last(*qs):
    """Marks questions as closing questions that stay out of review."""
    for q in qs: q["pool"], q["review"] = True, False
    return list(qs)


def working(id, title, alt, head, rows, frames, x=150, y=88, size=20, gap=38, sign="=", foot=None):
    """Working written line by line under an amber heading. frames: (words, lines showing by then[, extra `set`[, more[, ask]]])."""
    s = Scene(id, title, alt)
    if head: s.rich("hd", 170, 40, head, 21, "amber")
    ids = s.eqlines("l", x, y, rows, size=size, gap=gap, shown=frames[0][1], sign=sign)
    if foot is not None: s.text("ft", 170, 240, foot, 15, "mint")
    done = frames[0][1]
    for fr in frames:
        md, n = fr[0], fr[1]
        st = show(*ids[done:n]) if n > done else {}
        if len(fr) > 2 and fr[2]: st = mg(st, fr[2])
        s.frame(md, st or None, more=(fr[3] if len(fr) > 3 else None), ask=(fr[4] if len(fr) > 4 else None))
        done = max(done, n)
    return s


def plane(sc, n, p="a", cx=170, cy=126, px=106, every=1, labels=True, m=None, size=11):
    """A square grid from −n to n with the axes through the middle. m: half-height in units, if not n. Returns X, Y."""
    u = px / n
    m = n if m is None else m
    X, Y = (lambda v: cx + v * u), (lambda v: cy - v * u)
    vs = [i * every for i in range(-int(n // every), int(n // every) + 1)]
    ws = [i * every for i in range(-int(m // every), int(m // every) + 1)]
    sc.path(p + "gd", "".join("M{} {}V{}".format(f1(X(v)), f1(Y(-m)), f1(Y(m))) for v in vs) + "".join("M{} {}H{}".format(f1(X(-n)), f1(Y(v)), f1(X(n))) for v in ws), "slate", line=1, o=.45)
    sc.path(p + "ax", "M{} {}H{}M{} {}V{}".format(f1(X(-n) - 6), cy, f1(X(n) + 6), cx, f1(Y(m) - 6), f1(Y(-m) + 6)), "white", line=2)
    if labels:
        fm = lambda v: ("−%d" % -v) if v < 0 else str(v)
        for i, v in enumerate(vs):
            if v: sc.text("%sx%d" % (p, i), X(v), cy + 14, fm(v), size)
        for i, v in enumerate(ws):
            if v: sc.text("%sy%d" % (p, i), cx - 6, Y(v) + 4, fm(v), size, anchor="end")
    return X, Y


def arc(cx, cy, r, a0, a1, n=40):
    """An open arc in screen units; degrees counterclockwise from three o'clock, as on a graph."""
    return seg(*[(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)])


def circle(cx, cy, r):
    return "M{} {}A{} {} 0 1 1 {} {}A{} {} 0 1 1 {} {}Z".format(f1(cx - r), f1(cy), f1(r), f1(r), f1(cx + r), f1(cy), f1(r), f1(r), f1(cx - r), f1(cy))


def arrowline(x0, y0, x1, y1, hd=11):
    """A straight arrow as one open path (for arrows that belong to a graph)."""
    a = math.atan2(y1 - y0, x1 - x0)
    h = lambda o: (x1 - hd * math.cos(a + o), y1 - hd * math.sin(a + o))
    return seg((x0, y0), (x1, y1)) + seg(h(.5), (x1, y1), h(-.5))


def table(sc, p, xs, rows, y=60, gap=36, size=18, head="mint", shown=None):
    """Rows of words in columns. Returns the ids, row by row. The first `shown` rows are visible (default all)."""
    out = []
    for i, r in enumerate(rows):
        o = None if shown is None or i < shown else 0
        out.append([sc.text("%s%d_%d" % (p, i, j), xs[j], y + i * gap, t, size, (head if i == 0 else None), o=o) for j, t in enumerate(r) if t != ""])
    return out


def matrix(sc, p, x, y, m, size=22, o=None, colors=("mint", "sky")):
    """A 2 × 2 grid of numbers in square brackets, centered on x, y. m: ((a, b), (c, d)). Each column has its own color. Returns the ids."""
    dx, dy, w, h = size * .8, size * .68, size * 1.65, size * 1.4
    sc.path(p + "k", "M{} {}H{}V{}H{}M{} {}H{}V{}H{}".format(*[f1(v) for v in (x - w + 7, y - h, x - w, y + h, x - w + 7, x + w - 7, y - h, x + w, y + h, x + w - 7)]), "white", line=2.5, o=o)
    ids = [p + "k"]
    for i in range(2):
        for j in range(2):
            v = m[i][j]
            ids.append(sc.text("%s%d%d" % (p, i, j), x + (2 * j - 1) * dx, y + (2 * i - 1) * dy + size * .36, ("−%s" % str(v)[1:]) if str(v)[0] == "-" else str(v), size, colors[j], o=o))
    return ids


def MX(a, b, c, d):
    """A 2 × 2 matrix for prose, row by row."""
    return "$\\begin{bmatrix}%s&%s\\\\%s&%s\\end{bmatrix}$" % (a, b, c, d)
