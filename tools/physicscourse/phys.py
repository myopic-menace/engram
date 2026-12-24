"""Authoring kit for the Engram Physics course (ev.physics): the Mathematics kit plus things that move, push and carry.

House look for this course (same thing, same look, everywhere):
  mint   = the force or amount we are following, and answers
  amber  = motion: velocity arrows, and anything to notice
  coral  = what works against it: friction, drag, losses; also heat
  sky    = water, air, cold, and a second amount being compared
  sand   = everyday objects (crates, cars, people)
  slate  = ground, walls, structure
  lav    = a third thing: magnets' north, electronics
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mathcourse"))
from kit import *            # noqa: F401,F403
from kit import _flat        # noqa: F401
import kit, math, re


class G:
    """A few items that move, turn, show and hide together. at(x, y, …) gives the `set` for a new place."""
    def __init__(s, *ids): s.ids = list(ids)
    def at(s, x=None, y=None, **k):
        d = dict(k)
        if x is not None: d["x"] = f1(x)
        if y is not None: d["y"] = f1(y)
        return {i: dict(d) for i in s.ids}
    def on(s): return s.at(o=1)
    def off(s): return s.at(o=0)


def circ(x, y, r): return "M{} {}a{} {} 0 1 0 {} 0a{} {} 0 1 0 {} 0Z".format(f1(x - r), f1(y), f1(r), f1(r), f1(2 * r), f1(r), f1(r), f1(-2 * r))
def arc(x, y, r, a0, a1):
    """Open arc, degrees, 0 = up, clockwise."""
    p = lambda a: (x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return "M{} {}A{} {} 0 {} {} {} {}".format(f1(x0), f1(y0), f1(r), f1(r), 1 if abs(a1 - a0) > 180 else 0, 1 if a1 > a0 else 0, f1(x1), f1(y1))
def turn(x, y, r, a0, a1):
    """An arc with an arrowhead at its end."""
    q = math.radians(a1); ex, ey = x + r * math.sin(q), y - r * math.cos(q)
    t = math.atan2(math.sin(q), math.cos(q)) + (0 if a1 > a0 else math.pi)     # direction of travel
    h = lambda o: (ex - 9 * math.cos(t + o), ey - 9 * math.sin(t + o))
    a, b = h(.6), h(-.6)
    return arc(x, y, r, a0, a1) + "M{} {}L{} {}L{} {}".format(*[f1(v) for v in (a[0], a[1], ex, ey, b[0], b[1])])
def coil(w, h, n):
    """A spring lying along +x, starting at 0,0: length w, height h, n turns."""
    pts = [(0, 0), (6, 0)] + [(6 + (w - 12) * (i + .5) / (2 * n), (h / 2) * (-1 if i % 2 == 0 else 1)) for i in range(2 * n)] + [(w - 6, 0), (w, 0)]
    return seg(*pts)
def wave(x0, x1, y, amp, lam, ph=0, n=None):
    n = n or max(24, int((x1 - x0) / 3))
    return seg(*[(x0 + (x1 - x0) * i / n, y - amp * math.sin(2 * math.pi * ((x1 - x0) * i / n / lam + ph))) for i in range(n + 1)])
def gear(r, teeth, d=7):
    pts = []
    for i in range(teeth):
        a = 2 * math.pi * i / teeth; w = 2 * math.pi / teeth
        for k, rr_ in ((-.28, r), (-.16, r + d), (.16, r + d), (.28, r)): pts.append((rr_ * math.cos(a + k * w), rr_ * math.sin(a + k * w)))
    return poly(*pts)

def mirror(d):
    """The same path, facing the other way (left-right flip about x = 0). Knows M L H V Q C A and Z."""
    out, cmd, nums = [], None, []
    def flush():
        if cmd is None: return
        n = list(nums)
        if cmd in "MLQCHlmqch":
            step = 1 if cmd in "Hh" else 2
            n = [-v if i % step == 0 else v for i, v in enumerate(n)]
        elif cmd in "Aa":
            for i in range(0, len(n), 7): n[i + 4] = 1 - n[i + 4]; n[i + 5] = -n[i + 5]
        out.append(cmd + " ".join(str(f1(v)) for v in n))
    for t in re.findall(r"[A-Za-z]|-?\d*\.?\d+", d):
        if t.isalpha(): flush(); cmd, nums = t, []
        else: nums.append(float(t))
    flush(); return "".join(out)

CAR = "M-32 6Q-33 -4 -21 -5L-13 -16Q-11 -18 -7 -18H9Q13 -18 15 -16L23 -5Q33 -4 33 5V8Q33 11 29 11H-28Q-32 11 -32 8Z"
TRUCK = rr(-44, -30, 56, 40, 5) + "M15 -20H28Q31 -20 33 -17L42 -5Q44 -3 44 0V7Q44 10 41 10H15Z"
MAN = circ(0, -31, 8) + rr(-9, -21, 18, 25, 7) + rr(-8, -2, 7, 24, 3) + rr(1, -2, 7, 24, 3)         # stands with feet at y = 22
SIT = circ(-4, -26, 8) + rr(-12, -16, 16, 24, 7) + rr(-10, 0, 27, 8, 4) + rr(10, 0, 7, 17, 3)
PLANE = "M-44 0Q-44 -7 -30 -7H26Q44 -7 44 1Q44 7 26 7H-28Q-44 7 -44 0ZM-44 -4L-52 -24H-42L-30 -5ZM-8 2L-24 24H-14L14 2Z"
ROCKET = "M0 -40Q13 -26 13 -4V22H-13V-4Q-13 -26 0 -40ZM-13 6L-24 26H-13ZM13 6L24 26H13Z"
FLAME = "M0 0C-13 7 -9 22 0 34C9 22 13 7 0 0Z"                    # hangs down from 0,0
FIRE = "M0 0C-26 -14 -18 -46 0 -70C18 -46 26 -14 0 0Z"            # stands on 0,0
HOUSE = "M-40 0V-34L0 -64L40 -34V0Z"
BULB = circ(0, -8, 16) + rr(-7, 6, 14, 12, 3)
BOAT = "M-60 0H60L46 24Q44 28 38 28H-38Q-44 28 -46 24Z"
TREE = circ(0, -34, 20) + rr(-4, -18, 8, 18, 2)


class Sc(kit.Scene):
    """A picture. Shapes with their own middle (car, man, crate …) take x, y and return a G."""
    def ground(s, y=214, x0=14, x1=326, id="gr", color="slate"): s.path(id, "M{} {}H{}".format(x0, y, x1), color, line=4); return id
    def thing(s, id, d, x, y, color="sand", **k): s.path(id, d, color, x=x, y=y, **k); return G(id)
    def car(s, id, x, y, color="sand", o=None, scale=None):
        """Wheels touch the ground at y + 18."""
        s.path(id, CAR, color, x=x, y=y, o=o, scale=scale); s.path(id + "w", circ(-19, 11, 7) + circ(19, 11, 7), "slate", x=x, y=y, o=o, scale=scale)
        return G(id, id + "w")
    def truck(s, id, x, y, color="sand", o=None, scale=None):
        s.path(id, TRUCK, color, x=x, y=y, o=o, scale=scale); s.path(id + "w", circ(-30, 10, 8) + circ(-10, 10, 8) + circ(29, 10, 8), "slate", x=x, y=y, o=o, scale=scale)
        return G(id, id + "w")
    def man(s, id, x, y, color="sand", o=None, scale=None): s.path(id, MAN, color, x=x, y=y, o=o, scale=scale); return G(id)
    def crate(s, id, x, y, w=44, h=None, color="sand", text=None, o=None, size=14, r=6):
        """Middle at x, y."""
        h = h or w
        s.path(id, rr(-w / 2, -h / 2, w, h, r), color, x=x, y=y, o=o)
        if text is None: return G(id)
        s.text(id + "t", x, y, text, size, "ink" if color not in ("slate", "deep") else None, o=o); s.ids[id + "t"]["y"] = f1(y + size * .35)
        return Lab(id, id + "t", size * .35)
    def wheel(s, id, x, y, r=26, color="slate", spokes=5, o=None):
        s.path(id, circ(0, 0, r), "white", x=x, y=y, line=5, o=o)
        s.path(id + "s", "".join("M0 0L{} {}".format(f1((r - 3) * math.cos(2 * math.pi * k / spokes)), f1((r - 3) * math.sin(2 * math.pi * k / spokes))) for k in range(spokes)), color, x=x, y=y, line=3, o=o)
        return G(id, id + "s")
    def gearw(s, id, x, y, r, teeth, color="slate", o=None):
        s.path(id, gear(r, teeth), color, x=x, y=y, o=o); s.ball(id + "h", x, y, max(3, r * .16), "ink", o=o); return G(id, id + "h")
    def force(s, id, x, y, dx, dy, label=None, color="mint", o=None, lx=None, ly=None, size=14, anchor=None):
        """A force arrow with its size beside the tip. Items id and id+'l'."""
        s.arrow(id, x, y, dx, dy, color, o=o)
        if label is None: return G(id)
        tx, ty = x + dx, y + dy
        if lx is None:
            if abs(dx) > abs(dy): lx, ly, anchor = x + dx / 2, y - 12, anchor or "middle"
            else: lx, ly, anchor = x + 10, y + dy / 2 + 5, anchor or "start"
        elif abs(dy) > abs(dx): anchor = anchor or "start"
        s.text(id + "l", lx, ly, label, size, color, anchor=anchor, o=o); return G(id, id + "l")
    def wires(s, id, *pts, color="white", w=3, close=False, o=None): s.path(id, poly(*pts, close=close), color, line=w, o=o); return id
    def cell(s, id, x, y, text=None, o=None):
        """A battery standing up, plus on top. 26 × 46, middle at x, y."""
        s.path(id, rr(x - 13, y - 20, 26, 43, 5) + rr(x - 5, y - 26, 10, 7, 2), "leaf", o=o)
        s.text(id + "p", x, y - 5, "+", 16, "ink", o=o); s.text(id + "m", x, y + 17, "−", 16, "ink", o=o)
        if text: s.text(id + "v", x - 20, y + 5, text, 14, anchor="end", o=o)
        return id
    def bulb(s, id, x, y, lit=True, color="amber", o=None, r=15):
        s.ball(id + "g", x, y, r + 9, color, o=(.28 if lit else 0)); s.ball(id, x, y, r, color if lit else "slate", o=o)
        s.path(id + "f", "M{0} {1}L{2} {3}M{0} {3}L{2} {1}".format(f1(x - r * .6), f1(y - r * .6), f1(x + r * .6), f1(y + r * .6)), "ink" if lit else "white", line=2.5, o=o); return id
    def resistor(s, id, x, y, text=None, color="sand", w=48, o=None):
        s.path(id, rr(x - w / 2, y - 9, w, 18, 6), color, o=o)
        if text: s.text(id + "t", x, y + 5, text, 13, "ink", o=o)
        return id
    def magnet(s, id, x, y, w=70, h=26, o=None, rot=None):
        s.path(id + "n", rr(-w / 2, -h / 2, w / 2 + 4, h, 5), "coral", x=x, y=y, o=o, rot=rot); s.path(id + "s", rr(0, -h / 2, w / 2, h, 5), "sky", x=x, y=y, o=o, rot=rot)
        s.text(id + "nt", x - w / 4, y + 5, "N", 15, "ink", o=o); s.text(id + "st", x + w / 4, y + 5, "S", 15, "ink", o=o); return Mag(id, w)
    def bars(s, p, x, y, vals, h=100, w=34, gap=16, names=None, colors=None, size=13):
        """Upright bars standing on y whose height can change with `s`-free frames: use bar(i, frac) for the set."""
        return Bars(s, p, x, y, vals, h, w, gap, names, colors or ["sky", "amber", "coral"], size)


class Lab(G):
    def __init__(s, a, b, dy): s.ids = [a, b]; s.dy = dy
    def at(s, x=None, y=None, **k):
        d = G.at(s, x, y, **k)
        if y is not None: d[s.ids[1]]["y"] = f1(y + s.dy)
        return d
class Mag(G):
    def __init__(s, id, w): s.id, s.w = id, w; s.ids = [id + "n", id + "s", id + "nt", id + "st"]
    def at(s, x=None, y=None, **k):
        d = G.at(s, x, y, **k)
        if x is not None: d[s.id + "nt"]["x"] = f1(x - s.w / 4); d[s.id + "st"]["x"] = f1(x + s.w / 4)
        if y is not None: d[s.id + "nt"]["y"] = d[s.id + "st"]["y"] = f1(y + 5)
        return d
class Bars:
    """Energy bars. Each bar slides up from behind a base line; what is below the line is cut into 10 blocks, so a bar is n blocks tall."""
    def __init__(s, sc, p, x, y, vals, h, w, gap, names, colors, size):
        s.sc, s.p, s.n = sc, p, len(vals); bh = h / 10
        for i, v in enumerate(vals):
            bx = x + i * (w + gap); sc.path(p + "e%d" % i, rr(bx, y - h, w, h, 6), "slate", o=.35)
            sc.add(p + "b%d" % i, "dots", at=[[f1(bx + w / 2), f1(y - bh * (k + .5))] for k in range(10)], n=v, r=f1(bh * .42), color=colors[i])
            if names: sc.text(p + "n%d" % i, bx + w / 2, y + size + 5, names[i], size, colors[i])
    def to(s, *vals): return {s.p + "b%d" % i: {"n": v} for i, v in enumerate(vals)}


# ---- short names, since every lesson uses them dozens of times
def Ch(id, prompt, options, explain, fb=None, **k): return choice(id, prompt, options, explain, fb, **k)
def N(id, prompt, ans, unit, explain, wrong=(), **k):
    return inp(id, prompt, ans, explain, unit=unit, mistakes=[{"answer": a, "feedback": f} for a, f in wrong] or None, **k)
TF, Z, Or, Ma = tf, cloze, order, match
def no(q): q["review"] = False; return q
def pool(*qs):
    for q in qs: q["pool"] = True; q.setdefault("review", False)
    return list(qs)
def tx(**k): return {i: {"text": v} for i, v in k.items()}
def L(C, id, title, mins, icon, desc, steps, closing, *cards):
    C.lesson(id, title, mins, icon, desc if desc.startswith("A mixed") else "After this you can " + desc, steps + pool(*closing), cards=cards)
def sq(n): return str(n) + "²"
