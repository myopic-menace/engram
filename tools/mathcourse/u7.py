"""Unit 7 · Triangles and waves: Pythagoras, similar triangles, sine, cosine, tangent, radians and waves."""
from kit import *

D = math.radians


def tilted(a, b, n, gap=1.6):
    """The n × n little squares of a square built on the segment a→b, on its left side."""
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    vx, vy = uy, -ux
    L = math.hypot(ux, uy); g = gap / L
    pt = lambda i, j: (a[0] + ux * i + vx * j, a[1] + uy * i + vy * j)
    return "".join(poly(pt(i + g, j + g), pt(i + 1 - g, j + g), pt(i + 1 - g, j + 1 - g), pt(i + g, j + 1 - g)) for i in range(n) for j in range(n))


# ------------------------------------------------------------------ 1. Pythagoras
def tv(C):
    p = Scene("screen", "65 inches of what?", "A wide TV with a line from corner to corner marked 65 inches.")
    p.rect("fr", 52, 42, 236, 136, "slate", r=8)
    p.rect("sc", 58, 48, 224, 124, "ink", r=4)
    p.path("dg", "M60 170L280 50", "amber", line=3)
    p.text("dt", 150, 96, "65 inches", 16, "amber")
    p.path("ft", "M120 178V196M220 178V196", "white", line=4)
    p.text("wt", 170, 226, "", 17, "mint")
    p.frame("A “65-inch” TV isn't 65 inches wide. The number is its **diagonal**, corner to corner.")
    p.frame("Your shelf is 60 inches wide. Will the TV fit? You need the width, and the box only gives you the diagonal.", {"wt": {"text": "how wide?"}})

    u = 17
    A, O, B = (140, 150 - 3 * u), (140, 150), (140 + 4 * u, 150)
    s = Scene("squares", "Squares on the sides", "A right triangle with sides 3, 4 and 5. The squares on the short sides hold 9 and 16 cells, and the square on the long side holds 25.")
    s.path("s3", "".join(cells(140 - 3 * u, 150 - 3 * u, 3 * u, 3 * u, 3, 3, gap=2, r=2)), "sky", o=0)
    s.path("s4", "".join(cells(140, 150, 4 * u, 4 * u, 4, 4, gap=2, r=2)), "sand", o=0)
    s.path("s5", tilted(A, B, 5), "mint", o=0)
    s.path("tr", poly(A, O, B), "white", line=3.5)
    s.path("ra", "M140 139H151V150", "white", line=1.5)
    s.text("t3", 128, 129, "3", 15); s.text("t4", 174, 167, "4", 15); s.text("t5", 184, 118, "5", 15, anchor="start")
    s.text("n3", 80, 129, "9", 16, "sky", anchor="end", o=0); s.text("n4", 218, 190, "16", 16, "sand", anchor="start", o=0); s.text("n5", 264, 62, "25", 16, "mint", anchor="start", o=0)
    s.text("r", 170, 246, "", 17, "amber")
    s.frame("Cut the screen along its diagonal and you get a **right triangle**: one corner is square, 90°. Here's a small one, with sides 3, 4 and 5.")
    s.frame("Build a square on each short side. They hold 3 × 3 = 9 cells and 4 × 4 = 16 cells.", mg(show("s3", "s4", "n3", "n4"), hide("t3", "t4")))
    s.frame("Now the long side: 5 × 5 = 25 cells. And 9 + 16 = **25**. The two small squares exactly fill the big one.", mg(show("s5", "n5"), hide("t5"), {"r": {"text": "9 + 16 = 25"}}))
    s.frame("That works for **every** right triangle. It's the **Pythagorean theorem**: a² + b² = c², where c is the longest side, opposite the square corner.", {"r": {"text": "a² + b² = c²"}},
            ask="Why does it always work?", more="Put four copies of the triangle inside a square whose side is a + b. Arranged one way they leave a tilted square, c². Slide them another way and they leave two squares, a² and b². Same big square, same four triangles, so the leftovers are equal.")

    q1 = inp("hyp", "A right triangle has short sides of 6 and 8. How long is its longest side?", 10, "6² + 8² = 36 + 64 = 100, and 10 × 10 = 100.",
             mistakes=[{"answer": 14, "feedback": "That adds the sides. Add their **squares**, then find the number whose square that is."}, {"answer": 100, "feedback": "That's c². Which number times itself makes 100?"}])
    q2 = choice("where-c", "In a² + b² = c², which side is c?", ["The one opposite the square corner", "The one along the bottom", "Either of the short ones"],
                "c is always the longest side, across from the 90° corner. It's called the **hypotenuse**.", ["The triangle can be turned any way up. c is set by the square corner.", "The short sides are a and b, in either order."], review=False)

    w = working("missing", "Working back to a short side", "Working for a 50-inch TV that is 30 inches tall: w squared is 2,500 minus 900, which is 1,600, so w is 40.", "30^2 + w^2 = 50^2",
                [("900 + w^2", "2,500"), ("w^2", "1,600"), ("w", "40")],
                [("Start with an older, squarer 50-inch TV that's 30 inches tall. The diagonal is the longest side, so 30² + w² = 50².", 1),
                 ("Take 900 from both sides: w² = **1,600**.", 2),
                 ("Which number times itself makes 1,600? That's its **square root**: 40 × 40 = 1,600. The old TV is **40 inches** wide.", 3)], x=165)
    q3 = inp("leg", "A right triangle's longest side is 13, and one short side is 5. How long is the other short side?", 12, "13² − 5² = 169 − 25 = 144, and 12 × 12 = 144.",
             mistakes=[{"answer": 8, "feedback": "Subtract the squares, not the sides: 169 − 25."}, {"answer": 144, "feedback": "That's the square. Take its square root."}])

    k = Scene("wide", "Back to the shelf", "The 65-inch TV drawn to scale: 57 inches wide and 32 inches tall, on a 60-inch shelf.")
    k.rect("fr", 56, 52, 228, 128, "slate", r=8)
    k.rect("sc", 61, 57, 218, 118, "ink", r=4)
    k.path("dg", "M63 173L277 59", "amber", line=2.5)
    k.text("dt", 150, 100, "65", 16, "amber")
    k.text("wt", 170, 170, "about 57", 15, "mint"); k.text("ht", 276, 122, "about 32", 15, "mint", anchor="end")
    k.rect("sh", 50, 184, 240, 10, "sand", r=3, o=0)
    k.text("st", 170, 216, "60-inch shelf", 14, "sand", o=0)
    k.text("r", 170, 34, "3,249 + 1,024 = 4,273 ≈ 65²", 16)
    k.frame("Today's TVs are wider: 16 across for every 9 up. For a 65-inch screen that's about **57 by 32** inches. Check: 57² + 32² is 4,273, and 65² is 4,225.")
    k.frame("So the screen fits your 60-inch shelf, with an inch and a half to spare at each end.", show("sh", "st"))
    ladder = graph("ladder", "A 13-foot ladder leans on a wall. Slide its foot out from the wall. **Set it so the top touches exactly 12 feet up.**",
                   x=[-1.4, 15.4], y=[-1.6, 14.6], gridX=2, gridY=2, xLabel="feet", yLabel="feet",
                   params=[{"name": "d", "label": "foot", "min": 1, "max": 12, "value": 9}],
                   plots=[{"expr": "sqrt(169-d^2)*(1-x/d)", "color": MINT, "domain": ["0", "d"], "width": 4}],
                   points=[{"x": "0", "y": "sqrt(169-d^2)", "color": AMBER, "label": "top"}, {"x": "d", "y": "0", "color": AMBER, "drag": "d"}],
                   readouts=[{"label": "foot out", "expr": "d", "digits": 1, "unit": "ft"}, {"label": "top", "expr": "sqrt(169-d^2)", "digits": 1, "unit": "ft"}],
                   goal={"expr": "sqrt(169-d^2)", "equals": 12, "tolerance": 0.05, "text": "Top at 12 feet"},
                   explain="With the foot 5 feet out: 5² + 12² = 25 + 144 = 169 = 13².")
    rule = cloze("rule", "In a right triangle, the squares of the two {{short}} sides add up to the square of the {{longest}} side. To get back from a square to a length, take the {{square root}}.",
                 ["half", "equal"], "a² + b² = c².")
    back = choice("answer", "Why does a 65-inch TV fit on a 60-inch shelf?", ["65 is the diagonal; the width is only about 57 inches", "The frame isn't counted, so it's 5 inches smaller", "Makers round the size up"],
                  "The diagonal is always longer than either side.", ["A thin frame adds a little. The big difference is diagonal against width.", "It's measured honestly, but corner to corner."], label="Back to the shelf", review=False)
    pool = last(
        inp("p1", "A right triangle has short sides 3 and 4. How long is the longest side?", 5, "9 + 16 = 25 = 5²."),
        inp("p2", "You walk 9 blocks east and 12 blocks north. How many blocks is it back in a straight line?", 15, "81 + 144 = 225, and 15 × 15 = 225.", unit="blocks", mistakes=[{"answer": 21, "feedback": "That's the walk along the streets. Straight across: add the squares."}]),
        choice("p3", "A carpenter marks 3 feet along one wall and 4 feet along the next. The marks are exactly 5 feet apart. What does that prove?", ["The corner is a true 90°", "The walls are the same length", "The floor is level"],
               "3² + 4² = 5² only happens when the corner is square.", ["The marks say nothing about where the walls end.", "Level is a different question. This tests the corner."]),
        inp("p4", "A right triangle's longest side is 10 and one short side is 6. How long is the other?", 8, "100 − 36 = 64 = 8²."),
        tf("p5", "In a right triangle, the longest side equals the two short sides added together.", False, "The **squares** add. 3 + 4 is 7, but the long side is 5: cutting the corner is shorter."),
        inp("p6", "How far is the point (8, 6) from the origin?", 10, "8 across and 6 up are the short sides: 64 + 36 = 100 = 10²."),
        choice("p7", "Which of these could be the sides of a right triangle?", ["5, 12, 13", "4, 5, 6", "5, 5, 10"], "25 + 144 = 169 = 13².", ["16 + 25 = 41, and 6² is 36.", "25 + 25 = 50, and 10² is 100."]))
    C.lesson("tv", "Will a 65-inch TV fit on a 60-inch shelf?", 9, "📺", "After this you can find any side of a right triangle from the other two.",
             [p, s, q1, q2, w, q3, k, ladder, rule, back] + pool,
             cards=[("pythagoras", "What does the Pythagorean theorem say?", "In a right triangle, **a² + b² = c²**: the squares of the two short sides add up to the square of the longest side."),
                    ("find-leg", "You know a right triangle's longest side and one short side. How do you find the other?", "**Subtract** the squares, then take the square root. 13 and 5: 169 − 25 = 144, so 12.")])


# ------------------------------------------------------------------ 2. similar triangles
def tree(C):
    G = 206
    p = Scene("sun", "Too tall to measure", "A tall tree and a person on flat ground, each with a shadow. The person is 6 feet tall with a 4-foot shadow. The tree's shadow is 20 feet.")
    p.path("gr", "M12 {}H328".format(G), "white", line=2.5)
    p.rect("tk", 66, 120, 8, 86, "sand", r=3)
    p.path("lf", circle(70, 92, 36), "leaf")
    p.path("sh", "M70 {}H170".format(G + 4), "slate", line=6)
    p.text("tt", 122, 98, "?", 22, "amber")
    p.text("ts", 120, G + 28, "shadow 20 ft", 14)
    p.ball("hd", 240, 182, 6, "sky"); p.rect("bd", 235, 188, 10, 18, "sky", r=4)
    p.path("s2", "M240 {}H260".format(G + 4), "slate", line=6)
    p.text("pt", 240, 166, "6 ft", 14, "sky"); p.text("ps", 258, G + 28, "shadow 4 ft", 14)
    p.frame("You want to know how tall a tree is, without climbing it. It's a sunny day, and its shadow is **20 feet** long.")
    p.frame("Next to it stands someone **6 feet** tall, with a **4-foot** shadow. That's everything you need.")

    s = Scene("rays", "The same sun, the same shape", "Two right triangles made by the sun's rays. The small one is 6 up and 4 along, the big one 20 along. Both have the same angles.")
    s.path("gr", "M12 {}H328".format(G), "white", line=2.5)
    s.path("t1", poly((50, 56), (50, G), (150, G)), "mint", line=3.5)
    s.path("t2", poly((236, 176), (236, G), (256, G)), "sky", line=3.5)
    s.path("r1", "M{} {}L50 56".format(50 - 26, 56 - 39), "amber", line=2, o=.7); s.path("r2", "M{} {}L236 176".format(236 - 40, 176 - 60), "amber", line=2, o=.7)
    s.text("a", 34, 136, "?", 18, "mint"); s.text("b", 100, G + 22, "20", 15)
    s.text("c", 224, 196, "6", 15, "sky"); s.text("d", 247, G + 22, "4", 15)
    s.text("r", 214, 58, "", 17, "amber"); s.text("r2t", 214, 86, "", 17, "mint")
    s.frame("The sun is so far away that its rays arrive side by side, at the same slant. So the tree and the person make triangles with the **same angles**.")
    s.frame("Triangles with the same angles are the same **shape**, just bigger or smaller. They're called **similar**. Every side is scaled by the same number.")
    s.frame("The tree's shadow is 20 and the person's is 4: 20 ÷ 4 = **5 times** as long.", {"r": {"text": "shadow: 4 × 5 = 20"}})
    s.frame("So the tree is 5 times as tall as the person: 6 × 5 = **30 feet**.", {"r2t": {"text": "height: 6 × 5 = 30"}, "a": {"text": "30"}})
    q1 = inp("pole", "A 6-foot person has a 4-foot shadow. At the same moment a flagpole's shadow is **12 feet**. How tall is the pole?", 18, "12 ÷ 4 = 3 times the shadow, so 3 times the height: 6 × 3 = 18.", unit="feet",
             mistakes=[{"answer": 14, "feedback": "That adds the 8-foot difference. Similar shapes **multiply**: the shadow is 3 times as long."}])
    q2 = choice("same-time", "Why do both shadows have to be measured at the same moment?", ["The sun moves, and the slant of its rays changes", "Shadows get darker during the day", "The tree grows"],
                "The triangles are similar only when the rays hit at the same slant.", ["Darkness doesn't change a length.", "Not in an afternoon. The sun's angle is what changes."], review=False)
    t = Scene("ratio", "Two ways to use it", "The same answer two ways: compare the two shadows, times 5, or compare height with shadow, times 1.5.")
    ids = table(t, "a", [70, 170, 270], [("", "shadow", "height"), ("person", "4", "6"), ("tree", "20", "30")], y=58, gap=44)
    t.text("d", 170, 192, "", 17, "amber"); t.text("e", 170, 224, "", 17, "amber")
    t.frame("You can compare **downward**: from person to tree, everything is × 5.", {"d": {"text": "down: × 5 and × 5"}})
    t.frame("Or **across**: a height is 6 ÷ 4 = 1.5 times its shadow. The tree is too: 20 × 1.5 = 30. Same answer, so pick whichever is easier.", {"e": {"text": "across: × 1.5 and × 1.5"}})
    q3 = inp("across", "At this time of day, every height is 1.5 times its shadow. A building's shadow is **60 feet**. How tall is it?", 90, "60 × 1.5 = 90. Sixty, plus half of sixty.", unit="feet")
    sun = graph("sunline", "Every upright thing puts a point on this line: shadow across, height up. **Slide to the shadow a 45-foot pole would have.**",
                x=[-4, 44], y=[-7, 66], gridX=10, gridY=10, xLabel="shadow", yLabel="height",
                params=[{"name": "s", "label": "shadow", "min": 0, "max": 40, "value": 4}],
                plots=[{"name": "h", "expr": "1.5x", "color": MINT, "domain": ["0", "44"]}],
                points=[{"x": "s", "y": "h(s)", "color": AMBER, "drag": "s", "guides": True}],
                readouts=[{"label": "height", "expr": "h(s)", "digits": 1, "unit": "ft"}],
                goal={"expr": "h(s)", "equals": 45, "tolerance": 0.4, "text": "A height of 45 feet"}, explain="45 ÷ 1.5 = 30 feet of shadow.")
    b = Scene("bigger", "Sides and areas scale differently", "A small triangle 3 by 4 and one twice its size, 6 by 8. The big one is made of four small ones.")
    X0, Y0, U = 60, 210, 26
    b.path("sm", poly((X0, Y0 - 3 * U), (X0, Y0), (X0 + 4 * U, Y0)), "sky")
    T = [((0, 0), (0, 3), (4, 0)), ((0, 3), (0, 6), (4, 3)), ((4, 0), (4, 3), (8, 0)), ((4, 3), (0, 3), (4, 0))]
    for i, tr in enumerate(T[1:]): b.path("x%d" % i, poly(*[(X0 + x * U, Y0 - y * U) for x, y in tr]), ("mint", "mint", "sand")[i], o=0)
    b.text("r", 216, 60, "", 17, "amber"); b.text("rb", 216, 88, "", 17, "amber")
    b.frame("Here's a triangle 4 along and 3 up.")
    b.frame("Double both sides and the shape stays the same. But it takes **four** small triangles to fill the big one. Sides × 2, area × 4: the pizza rule again.",
            mg(show("x0", "x1", "x2"), {"r": {"text": "sides × 2"}, "rb": {"text": "area × 4"}}))
    q4 = choice("print", "You enlarge a photo so each side is 3 times as long. How much more paper does it use?", ["9 times as much", "3 times as much", "6 times as much"], "Area grows with the square of the scale: 3 × 3.",
                ["That's how the sides grow. Area grows in both directions.", "Multiply the two 3s, don't add them."])
    rule = cloze("rule", "Triangles with the same {{angles}} are {{similar}}: every side of one is the matching side of the other, {{multiplied}} by the same number.", ["areas", "added"], "Same shape, different size.")
    back = choice("answer", "The person is 6 feet tall with a 4-foot shadow. The tree's shadow is 20 feet. How tall is the tree?", ["30 feet", "22 feet", "24 feet"], "The shadow is 5 times as long, so the height is too: 6 × 5.",
                  ["That adds 2 feet to the shadow. Similar shapes multiply.", "That's 20 + 4. Find how many times longer the shadow is."], label="Back to the tree", review=False)
    pool = last(
        inp("p1", "A 5-foot child has a 2-foot shadow. A lamp post's shadow is 8 feet. How tall is the post?", 20, "8 ÷ 2 = 4 times, and 5 × 4 = 20.", unit="feet"),
        inp("p2", "Two similar triangles: one has sides 3, 5 and 7. The other's shortest side is 6. What is its longest side?", 14, "6 is 3 × 2, so every side doubles: 7 × 2 = 14."),
        choice("p3", "A map uses 1 inch for 10 miles. Two towns are 4.5 inches apart. How far is that?", ["45 miles", "14.5 miles", "40 miles"], "A map is a similar shape: every inch is × 10 miles.", ["Multiply by 10, don't add it.", "Don't drop the half inch: it's 5 miles."]),
        tf("p4", "Two right triangles are always similar.", False, "They share one angle, 90°. The other angles have to match too: a long thin one and a stubby one don't."),
        inp("p5", "A model car is built at 1/20 of full size. The model is 9 inches long. How many inches long is the real car?", 180, "9 × 20 = 180 inches, which is 15 feet.", unit="inches"),
        choice("p6", "A logo is doubled in height and width. The ink it needs…", ["goes up 4 times", "doubles", "goes up 8 times"], "Ink covers area: 2 × 2.", ["Only the sides double.", "8 would be for something solid: 2 × 2 × 2."]),
        inp("p7", "Your shadow is exactly as long as you are tall. At that moment a tower's shadow is 85 feet. How tall is the tower?", 85, "Every height equals its shadow right then: a ratio of 1.", unit="feet"))
    C.lesson("tree", "How tall is that tree?", 8, "🌳", "After this you can use similar triangles to find a length you can't reach.",
             [p, s, q1, q2, t, q3, sun, b, q4, rule, back] + pool,
             cards=[("similar", "What does it mean for two triangles to be similar?", "They have the **same angles**, so the same shape. Every side of one is the matching side of the other times the same number."),
                    ("area-scale", "A shape is enlarged so every length is 3 times as long. What happens to its area?", "It becomes **9 times** as big: 3 × 3.")])


# ------------------------------------------------------------------ 3. sine and cosine
def tri(s, p, ox, oy, L, deg, col="mint", o=None, w=3.5):
    """A right triangle with its angle at (ox, oy) and a slanted side of length L."""
    x, y = ox + L * math.cos(D(deg)), oy - L * math.sin(D(deg))
    s.path(p + "l", "M{} {}H{}V{}".format(f1(ox), f1(oy), f1(x), f1(y)), "white", line=2.5, o=o)
    s.path(p + "h", seg((ox, oy), (x, y)), col, line=w, o=o)
    return x, y


def kite(C):
    p = Scene("kite", "Up there somewhere", "A kite on 100 feet of straight string, at an angle of 30 degrees to the ground.")
    p.path("gr", "M20 206H322", "white", line=2.5)
    x, y = 50 + 230 * math.cos(D(30)), 206 - 230 * math.sin(D(30))
    p.path("st", seg((50, 206), (x, y)), "sand", line=2.5)
    p.path("kt", poly((x + 20, y - 24), (x + 18, y + 4), (x - 6, y + 14), (x - 4, y - 14)), "sky")
    p.text("sl", 128, 134, "100 ft", 16, "sand"); p.path("an", arc(50, 206, 46, 0, 30), "amber", line=2.5); p.text("at", 116, 196, "30°", 15, "amber")
    p.path("hh", "M{} 206V{}".format(f1(x), f1(y + 14)), "mint", line=2, o=0); p.text("ht", x + 10, 160, "how high?", 14, "mint", anchor="start", o=0)
    p.frame("Your kite is out on **100 feet** of string, pulled tight. The string makes an angle of **30°** with the ground.")
    p.frame("You can't hang a tape measure from a kite. But the angle and the string are enough to know its height.", show("hh", "ht"))

    s = Scene("half", "The angle decides the ratio", "Two right triangles with a 30 degree angle. In one the slanted side is 100 and the height 50, in the other 60 and 30. Both heights are half.")
    x1, y1 = tri(s, "a", 24, 206, 180, 30)
    x2, y2 = tri(s, "b", 206, 206, 108, 30, "sky", o=0)
    s.text("a1", 84, 146, "100", 16, "mint"); s.text("a2", x1 + 8, 166, "50", 16, anchor="start"); s.text("a3", 70, 200, "30°", 13, "amber")
    s.text("b1", 240, 172, "60", 16, "sky", o=0); s.text("b2", x2 + 6, 184, "30", 16, anchor="start", o=0); s.text("b3", 248, 201, "30°", 12, "amber", o=0)
    s.text("r", 170, 40, "", 18, "amber"); s.text("r2", 170, 70, "", 18, "amber")
    s.frame("Draw it as a right triangle. With a 30° angle, the height is exactly **half** the slanted side. 100 feet of string: 50 feet up.",
            ask="Why exactly half?", more="Flip the triangle over its bottom side and join the two copies. You get a triangle with three 60° corners, so all its sides are equal. The height is half of one side.")
    s.frame("Let the string be 60 feet instead. Same angles, so a similar triangle: the height is still half, 30 feet.", mg(show("al", "bl", "bh", "b1", "b2", "b3"), {"r": {"text": "50 ÷ 100 = 0.5"}, "r2": {"text": "30 ÷ 60 = 0.5"}}))
    s.frame("So the ratio depends only on the **angle**. It has a name: the **sine** of 30°, written sin 30° = 0.5.", {"r": {"text": "sine = height ÷ slanted side"}, "r2": {"text": "sin 30° = 0.5"}})
    q1 = inp("s80", "A kite string is {=L} feet long, at an angle of 30°. How high is the kite? (sin 30° = 0.5)", "=L/2", "Height = string × sine = {=L} × 0.5 = {=L/2}.", vars={"L": [40, 80, 120, 200]}, unit="feet")

    t = Scene("table", "One number for every angle", "A table. Sine: 0 at 0 degrees, 0.5 at 30, 0.71 at 45, 0.87 at 60 and 1 at 90. Cosine runs the same numbers backward.")
    xs = [52, 112, 164, 216, 266, 312]
    r = table(t, "a", xs, [("angle", "0°", "30°", "45°", "60°", "90°"), ("sin", "0", "0.5", "0.71", "0.87", "1"), ("cos", "1", "0.87", "0.71", "0.5", "0")], y=52, gap=44, size=17, shown=2)
    t.text("n", 170, 190, "height = string × sin", 17, "mint"); t.text("n2", 170, 222, "", 17, "sky")
    t.frame("Every angle has its sine. Lying flat, 0°, the kite has no height: sin 0° = 0. Straight up, 90°, it's the whole string: sin 90° = 1.")
    t.frame("The distance along the ground has its own ratio, the **cosine**: ground ÷ slanted side. Flat out, it's the whole string: cos 0° = 1.", mg(show(r[2]), {"n2": {"text": "ground = string × cos"}}))
    t.frame("The two rows are mirror images. What the height gains as the angle grows, the ground distance loses.")
    q2 = inp("ground", "100 feet of string at **60°**. cos 60° = 0.5. How far along the ground is the spot under the kite?", 50, "Ground = string × cosine = 100 × 0.5 = 50.", unit="feet", mistakes=[{"answer": 87, "feedback": "That's the height, from the sine. The ground distance uses the cosine."}])
    q3 = choice("which", "You know the slanted side and the angle, and you want the **height**. Which do you use?", ["Sine", "Cosine", "Neither: you need the ground distance first"], "Sine gives the side **opposite** the angle, here the height. Cosine gives the side **next to** it.",
                ["Cosine gives the side next to the angle: the ground.", "One side and one angle are enough."])
    fly = graph("fly", "The string is 100 feet. Slide the angle and watch the height. **Fly the kite at about 87 feet.**",
                x=[-9, 118], y=[-11, 112], gridX=20, gridY=20, xLabel="feet", yLabel="feet",
                params=[{"name": "a", "label": "angle°", "min": 0, "max": 89, "value": 30, "step": 1, "digits": 0}],
                plots=[{"expr": "tan(a*pi/180)*x", "color": MINT, "domain": ["0", "100*cos(a*pi/180)"]}],
                points=[{"x": "100*cos(a*pi/180)", "y": "100*sin(a*pi/180)", "color": AMBER, "guides": True, "label": "kite"}],
                readouts=[{"label": "height", "expr": "100*sin(a*pi/180)", "digits": 0, "unit": "ft"}, {"label": "along", "expr": "100*cos(a*pi/180)", "digits": 0, "unit": "ft"}],
                goal={"expr": "100*sin(a*pi/180)", "equals": 87, "tolerance": 0.6, "text": "About 87 feet up"}, explain="At 60°: 100 × 0.87 = 87 feet.")
    q4 = inp("ladder", "A 20-foot ladder leans at 60°. sin 60° ≈ 0.87. How high up the wall does it reach, in feet?", 17.4, "20 × 0.87 = 17.4 feet.", tolerance=0.05, unit="feet", review=False)
    rule = cloze("rule", "In a right triangle, {{sine}} = the side opposite the angle ÷ the longest side, and {{cosine}} = the side next to the angle ÷ the longest side. Both depend only on the {{angle}}.", ["size", "slope"], "Opposite for sine, next to for cosine.")
    back = choice("answer", "100 feet of string at 30°. How high is the kite?", ["50 feet", "87 feet", "30 feet"], "100 × sin 30° = 100 × 0.5.", ["That's how far away it is along the ground: 100 × cos 30°.", "30 is the angle, not a height."], label="Back to the kite", review=False)
    pool = last(
        inp("p1", "A 12-foot ramp makes a 30° angle with the ground. How high does it rise? (sin 30° = 0.5)", 6, "12 × 0.5 = 6.", unit="feet"),
        choice("p2", "What is sin 90°?", ["1", "0", "0.5"], "Straight up, all of the length is height.", ["That's sin 0°, lying flat.", "That's sin 30°."]),
        inp("p3", "A plane climbs at 30° and has flown 4 miles along its path. How many miles high is it?", 2, "4 × sin 30° = 4 × 0.5.", unit="miles"),
        tf("p4", "Doubling the size of a right triangle doubles the sine of its angle.", False, "Both sides double, so their ratio stays the same."),
        inp("p5", "A 40-foot rope is staked at 60°. cos 60° = 0.5. How far is the stake from the foot of the pole?", 20, "40 × 0.5 = 20.", unit="feet"),
        choice("p6", "As a ladder is moved closer to upright, what happens to the sine and cosine of its angle?", ["Sine goes up, cosine goes down", "Both go up", "Sine goes down, cosine goes up"], "It reaches higher, and its foot moves in.", ["The foot comes closer to the wall, so the cosine falls.", "Upright means more height, and height is the sine."]),
        choice("p7", "A slope is 10 feet long at 45°. sin 45° ≈ 0.71. How high is its top?", ["About 7.1 feet", "5 feet", "4.5 feet"], "10 × 0.71.", ["Half would be right at 30°, not 45°.", "45 is the angle. Multiply the length by its sine."]))
    C.lesson("kite", "How high is your kite?", 9, "🪁", "After this you can use sine and cosine to turn a length and an angle into a height and a distance.",
             [p, s, q1, t, q2, q3, fly, q4, rule, back] + pool,
             cards=[("sine", "What is the sine of an angle in a right triangle?", "The side **opposite** the angle ÷ the longest side. sin 30° = 0.5: the height is half the slanted side."),
                    ("cosine", "What is the cosine of an angle in a right triangle?", "The side **next to** the angle ÷ the longest side. cos 60° = 0.5.")])


# ------------------------------------------------------------------ 4. tangent and working back to an angle
def roof(C):
    p = Scene("house", "6 in 12", "A house whose roof rises 6 feet for every 12 feet across.")
    p.path("gr", "M16 214H324", "white", line=2.5)
    p.rect("wl", 80, 134, 180, 80, "slate", r=3)
    p.path("rf", poly((64, 134), (170, 81), (276, 134)), "sand")
    p.rect("dr", 156, 168, 28, 46, "deep", r=3)
    p.path("ln", "M170 128H276M170 128V84", "white", line=2, o=0)
    p.text("rn", 222, 150, "12 across", 13, o=0); p.text("rs", 162, 112, "6", 14, "ink", anchor="end", o=0)
    p.text("r", 170, 44, "", 17, "amber")
    p.frame("A roofer calls this roof “6 in 12”: it goes up 6 inches for every 12 inches across.", show("ln", "rn", "rs"))
    p.frame("But the solar panel's instructions want the angle in **degrees**. How do you get from a slope to an angle?", {"r": {"text": "how many degrees?"}})

    s = Scene("tan", "The third ratio", "A right triangle with a rise of 6 and a run of 12. Tangent is rise over run, 0.5. At 45 degrees the rise equals the run and the tangent is 1.")
    s.path("a", "M60 196H260V96", "white", line=2.5); s.path("ah", "M60 196L260 96", "mint", line=4)
    s.path("b", "M100 196H220V76", "white", line=2.5, o=0); s.path("bh", "M100 196L220 76", "mint", line=4, o=0)
    s.text("rn", 160, 218, "12", 16); s.text("rs", 272, 150, "6", 16, anchor="start"); s.text("an", 110, 190, "?", 15, "amber")
    s.text("r", 170, 40, "", 18, "amber")
    s.frame("Sine and cosine need the slanted side. Here you have the other two: the rise and the run.")
    s.frame("Their ratio is the **tangent**: opposite ÷ next to. That's rise ÷ run, so the tangent of a line's angle is just its **slope**. Here, 6 ÷ 12 = 0.5.", {"r": {"text": "tangent = rise ÷ run = 0.5"}})
    s.frame("One tangent you can see: at 45° the rise equals the run, so tan 45° = **1**.", mg(hide("a", "ah"), show("b", "bh"), {"rn": {"text": "12"}, "rs": {"text": "12", "x": 232}, "an": {"text": "45°", "x": 140}, "r": {"text": "tan 45° = 12 ÷ 12 = 1"}}))
    q1 = inp("tan1", "A right triangle has 9 opposite the angle and 3 next to it. What is the tangent of the angle?", 3, "Opposite ÷ next to = 9 ÷ 3 = 3.", mistakes=[{"answer": 1/3, "feedback": "That's upside down: opposite goes on top."}], review=False)

    t = Scene("back", "Read the table backward", "A table of tangents: 0.09 at 5 degrees, 0.5 at 27, 1 at 45, 2 at 63. Looking up 0.5 gives about 27 degrees.")
    r = table(t, "a", [60, 120, 176, 232, 288], [("angle", "5°", "27°", "45°", "63°"), ("tan", "0.09", "0.5", "1", "2")], y=58, gap=42)
    t.rect("hl", 150, 34, 52, 80, "amber", r=8, o=0, line=2.5)
    t.text("n", 170, 164, "", 18, "amber"); t.text("m", 170, 200, "", 17, "mint")
    t.frame("Each angle has its own tangent. So if you know the tangent, you can look up the **angle**.")
    t.frame("The roof's tangent is 0.5. The angle with that tangent is about **27°**.", mg(show("hl"), {"n": {"text": "tan 27° ≈ 0.5"}}))
    t.frame("Going backward is called the **inverse tangent**. A calculator writes it tan⁻¹: put in a slope, get out an angle.", {"m": {"text": "tan⁻¹(0.5) ≈ 27°"}},
            ask="Does the −1 mean 1 over it?", more="Not here. It's the same sign used for a different job: “undo this function”. sin⁻¹ and cos⁻¹ work the same way. sin 30° = 0.5, so sin⁻¹(0.5) = 30°.")
    q2 = choice("what-inv", "What does tan⁻¹(1) ask?", ["Which angle has a tangent of 1?", "What is 1 ÷ tan 1°?", "What is the tangent of 1°?"], "Its answer is 45°, where rise and run are equal.", ["The ⁻¹ means “undo”, not “one over”.", "That goes forward. The ⁻¹ goes back from a ratio to an angle."])
    q3 = inp("inv-sin", "sin 30° = 0.5. What is sin⁻¹(0.5), in degrees?", 30, "The inverse sine asks which angle has a sine of 0.5.", unit="degrees")
    pitch = graph("pitch", "The run is fixed at 12. Slide the rise and watch the angle. **Build a roof at exactly 45°.**",
                  x=[-1.4, 14.6], y=[-2, 19.5], gridX=2, gridY=3, xLabel="run", yLabel="rise",
                  params=[{"name": "r", "label": "rise", "min": 0, "max": 18, "value": 6}],
                  plots=[{"expr": "r/12*x", "color": MINT, "domain": ["0", "12"], "width": 4}],
                  points=[{"x": "12", "y": "r", "color": AMBER, "guides": True}],
                  readouts=[{"label": "slope", "expr": "r/12", "digits": 2}, {"label": "angle", "expr": "atan(r/12)*180/pi", "digits": 0, "unit": "°"}],
                  goal={"expr": "r", "equals": 12, "tolerance": 0.1, "text": "A 45° roof"}, explain="At 12 in 12, rise equals run: slope 1, angle 45°. Doubling the rise from 6 didn't double the angle: it went from 27° to 45°.")
    b = Scene("tower", "Measure a tower with your eyes", "You stand 200 feet from a tower and look up at 45 degrees. The tower is 200 feet above your eyes.")
    b.path("gr", "M16 206H324", "white", line=2.5); b.path("tw", poly((226, 206), (232, 50), (252, 50), (258, 206)), "sand")
    b.ball("me", 74, 198, 7, "sky"); b.path("lk", "M74 198L230 50", "amber", line=2.5); b.text("an", 116, 192, "45°", 15, "amber"); b.text("ds", 150, 230, "200 feet", 15); b.text("ht", 268, 130, "?", 18, "mint", anchor="start")
    b.frame("Stand 200 feet from a tower. You have to look up at **45°** to see its top.")
    b.frame("Height = distance × tangent. tan 45° = 1, so the top is **200 feet** above your eyes. Add your own eye height and you're done.", {"ht": {"text": "200 ft"}})
    q4 = inp("tower2", "You stand **50 feet** from a tree and look up at an angle of about 63°. The tangent of 63° is 2. How much higher than your eyes is the top?", 100, "50 × 2 = 100.", unit="feet", mistakes=[{"answer": 25, "feedback": "A tangent of 2 means the height is twice the distance, not half."}])
    rule = cloze("rule", "The {{tangent}} of an angle is the opposite side ÷ the side next to it: the {{slope}}. To get from a tangent back to the angle, use the {{inverse}} tangent.", ["cosine", "square"], "Rise over run, and its undo button.")
    back = choice("answer", "A roof rises 6 for every 12 across. About what angle is that?", ["27°, because its tangent is 0.5", "50°, because its slope is 0.5", "22.5°, half of 45°, because its slope is half"], "tan 27° ≈ 0.5. Slopes and angles don't go up in step, so you look it up.",
                  ["A slope of 0.5 is a 50% grade, not 50 degrees.", "Tempting, but halving the slope doesn't halve the angle. It's about 27°."], label="Back to the roof", review=False)
    pool = last(
        inp("p1", "A path climbs 30 feet over 60 feet along. What is the tangent of its angle?", 0.5, "30 ÷ 60 = 0.5."),
        inp("p2", "A hillside has a slope of 1. What angle does it make with level ground?", 45, "tan 45° = 1.", unit="degrees"),
        choice("p3", "Which ratio do you use when you know the height and the distance along the ground?", ["Tangent", "Sine", "Cosine"], "Opposite ÷ next to, with no slanted side needed.", ["Sine needs the slanted side.", "Cosine needs the slanted side."]),
        inp("p4", "You look up at 45° to the top of a building 80 feet away. How much higher than your eyes is the top?", 80, "tan 45° = 1, so height = distance.", unit="feet"),
        tf("p5", "A wheelchair ramp, 1 up for every 12 along, makes an angle of about 5°.", True, "Its tangent is 1 ÷ 12 ≈ 0.08, close to tan 5° ≈ 0.09."),
        choice("p6", "cos 60° = 0.5. So cos⁻¹(0.5) is…", ["60°", "2", "0.5°"], "The inverse cosine goes from the ratio back to the angle.", ["That's 1 ÷ 0.5. The ⁻¹ means “undo”.", "0.5 is the ratio. The answer is an angle: 60°."]),
        inp("p7", "A road sign says 100% grade: a slope of 1. How many degrees is that?", 45, "Up 100 for every 100 along: 45°. Vertical would be endless percent.", unit="degrees"))
    C.lesson("roof", "What angle is that roof?", 8, "🏠", "After this you can use the tangent, and work back from a ratio to an angle.",
             [p, s, q1, t, q2, q3, pitch, b, q4, rule, back] + pool,
             cards=[("tangent", "What is the tangent of an angle, and what else is it?", "Opposite ÷ next to: rise ÷ run, so it's the **slope**. tan 45° = 1."),
                    ("inverse-trig", "What does sin⁻¹(0.5) mean?", "**Which angle has a sine of 0.5?** 30°. The ⁻¹ means “undo”, not “one over”.")])


# ------------------------------------------------------------------ 5. circular motion makes a sine wave
def ferris(C):
    cx, cy, R = 118, 122, 84
    pos = lambda a, r=R, x=cx, y=cy: (f1(x + r * math.cos(D(a))), f1(y - r * math.sin(D(a))))
    p = Scene("wheel", "Where are you now?", "A Ferris wheel. Its center is 50 feet up and its radius is 40 feet.")
    p.path("gr", "M16 232H324", "white", line=2.5)
    p.path("lg", "M{} {}L70 232M{} {}L166 232".format(cx, cy, cx, cy), "slate", line=5)
    p.path("rm", circle(cx, cy, R), "white", line=3)
    p.path("sp", "".join(seg((cx, cy), pos(a)) for a in range(0, 360, 45)), "slate", line=2)
    for i, a in enumerate(range(0, 360, 45)): p.ball("c%d" % i, *pos(a), r=9, color=("amber" if a == 0 else "sky"))
    p.text("t1", 226, 84, "radius 40 ft", 15, anchor="start"); p.text("t2", 226, 110, "center 50 ft up", 15, anchor="start"); p.text("t3", 226, 150, "", 15, "amber", anchor="start")
    p.frame("A Ferris wheel has a radius of **40 feet**, and its center is **50 feet** up. You're in the amber seat.")
    p.frame("As the wheel turns, your height rises and falls. How high are you at any moment?", {"t3": {"text": "your height?"}})

    s = Scene("circle", "Sine, all the way around", "A circle with a radius line at an angle. Its height above the center is radius times sine. Past 180 degrees the point is below the center and the sine is negative.")
    s.path("rm", circle(cx, cy, R), "slate", line=2.5); s.path("ax", "M22 {}H214M{} 26V218".format(cy, cx), "white", line=1.5, o=.7)
    P1 = [30, 90, 150, 210]
    for i, a in enumerate(P1):
        x, y = pos(a); o = None if i == 0 else 0
        s.path("r%d" % i, seg((cx, cy), (x, y)), "mint", line=3.5, o=o)
        if a != 90: s.path("h%d" % i, "M{} {}V{}".format(x, cy, y), "amber", line=3, o=o)
    s.ball("pt", *pos(30), r=8, color="amber")
    s.text("a1", 226, 60, "turned 30°", 16, anchor="start"); s.text("a2", 226, 90, "sin 30° = 0.5", 16, "amber", anchor="start"); s.text("a3", 226, 120, "up 40 × 0.5 = 20", 14, "mint", anchor="start")
    st = lambda i, a, t1, t2, t3: mg(hide(*["r%d" % j for j in range(4) if j != i], *["h%d" % j for j in (0, 2, 3) if j != i]), show("r%d" % i), ({} if i == 1 else show("h%d" % i)),
                                     {"pt": {"x": pos(a)[0], "y": pos(a)[1]}, "a1": {"text": t1}, "a2": {"text": t2}, "a3": {"text": t3}})
    s.frame("Measure the turn from the three o'clock position. After 30°, there's a right triangle: you're 40 × sin 30° = **20 feet** above the center.")
    s.frame("At 90° you're at the top. sin 90° = 1, so you're the full 40 feet above the center.", st(1, 90, "turned 90°", "sin 90° = 1", "up 40"))
    s.frame("Past the top the triangle flips over, but the height still counts. At 150° you're as high as you were at 30°: sin 150° = 0.5.", st(2, 150, "turned 150°", "sin 150° = 0.5", "up 20"))
    s.frame("Below the center, the sine goes **negative**. At 210°, sin 210° = −0.5: you're 20 feet below the center.", st(3, 210, "turned 210°", "sin 210° = −0.5", "down 20"))
    q1 = choice("sign", "You've turned 270°, straight down from the center. What is sin 270°?", ["−1", "0", "1"], "You're a full radius **below** the center.", ["Zero would be level with the center, at 0° or 180°.", "That's the top, at 90°."])
    f = working("formula", "One formula for the whole ride", "Working: height = 50 + 40 sin(angle). At 90 degrees it is 90, at 30 degrees 70, at 210 degrees 30 and at 270 degrees 10.", "height = 50 + 40 × sin(angle)",
                [("90°", "50 + 40 = 90 ft"), ("30°", "50 + 20 = 70 ft"), ("210°", "50 − 20 = 30 ft"), ("270°", "50 − 40 = 10 ft")],
                [("Your height is the center's 50 feet, plus or minus how far you are from it. At the top: 50 + 40 = **90 feet**.", 1),
                 ("At 30° the sine is 0.5, so you're at 50 + 20 = **70 feet**. At 210° it's −0.5: 50 − 20 = **30**.", 3),
                 ("At the bottom, 270°, the sine is −1: 50 − 40 = **10 feet**, right at the boarding platform.", 4)], x=100, size=18, sign="→")
    q2 = inp("height30", "A smaller wheel: radius 20 feet, center 25 feet up. How high are you after turning 30°? (sin 30° = 0.5)", 35, "25 + 20 × 0.5 = 25 + 10 = 35.", unit="feet", mistakes=[{"answer": 10, "feedback": "That's how far above the **center** you are. Add the center's height."}])
    q3 = inp("lowest", "Radius 20 feet, center 25 feet up. What is the lowest you ever get?", 5, "The sine goes down to −1: 25 − 20 = 5.", unit="feet", review=False)

    w = Scene("wave", "Unroll the ride", "A graph of height against angle turned: a smooth wave that starts at 50, peaks at 90 feet, falls to 10 and returns to 50 after 360 degrees.")
    X, Y = w.axes("a", (0, 720), (0, 100), range(0, 721, 90), range(0, 101, 10), xname="angle turned (degrees)", yname="height in feet", xl=(0, 180, 360, 540, 720), yl=(10, 50, 90))
    H = lambda v: 50 + 40 * math.sin(D(v))
    w.path("md", "M{} {}H{}".format(f1(X(0)), f1(Y(50)), f1(X(720))), "white", line=1.5, o=0)
    w.path("c1", curve(X, Y, H, 0, 360, 60), "mint", line=3.5, o=0); w.path("c2", curve(X, Y, H, 360, 720, 60), "mint", line=3.5, o=0)
    for i, v in enumerate((0, 90, 180, 270, 360)): w.ball("d%d" % i, X(v), Y(H(v)), 6, "amber")
    w.path("am", "M{} {}V{}".format(f1(X(90)), f1(Y(50)), f1(Y(88))), "amber", line=2.5, o=0); w.text("at", X(90) + 8, Y(64), "40", 14, "amber", anchor="start", o=0)
    w.path("pr", "M{} {}H{}".format(f1(X(90)), f1(Y(96)), f1(X(450))), "sky", line=2.5, o=0); w.text("pt", X(270), Y(83), "one full turn", 13, "sky", o=0)
    w.frame("Plot your height against how far the wheel has turned. Start level with the center, up to the top, back through the middle, down, and back.")
    w.frame("Join them: a smooth **sine wave**. Keep turning and it repeats, turn after turn.", show("c1", "c2"))
    w.frame("How far it swings from the middle is its **amplitude**: 40, the radius. How long before it repeats is its **period**: one full turn, 360°.", show("md", "am", "at", "pr", "pt"))
    q4 = choice("amp", "The tide at a dock rises to 9 feet and falls to 1 foot, in a smooth wave around 5 feet. What is the wave's amplitude?", ["4 feet", "8 feet", "5 feet"], "From the middle, 5, up to 9.", ["That's from bottom to top. Amplitude is measured from the middle.", "That's the middle level, not the swing."])
    ride = graph("ride", "One turn of the wheel. **Slide to a moment when you're exactly 70 feet up.** There are two.",
                 x=[-24, 384], y=[-14, 106], gridX=90, gridY=20, xLabel="degrees", yLabel="feet",
                 params=[{"name": "a", "label": "angle", "min": 0, "max": 360, "value": 90, "snap": 10}],
                 plots=[{"name": "h", "expr": "50+40*sin(x*pi/180)", "color": MINT, "domain": ["0", "360"]}],
                 points=[{"x": "a", "y": "h(a)", "color": AMBER, "drag": "a", "guides": True}],
                 readouts=[{"label": "height", "expr": "h(a)", "digits": 0, "unit": "ft"}],
                 goal={"expr": "h(a)", "equals": 70, "tolerance": 0.7, "text": "70 feet up"}, explain="70 is 50 + 20, so the sine must be 0.5: at 30° on the way up, and at 150° on the way down.")
    rule = cloze("rule", "Anything that turns in a circle at a steady speed goes up and down in a {{sine}} wave. The {{amplitude}} is how far it swings from the middle. The {{period}} is how long until it repeats.", ["slope", "center"], "A circle, unrolled.")
    back = choice("answer", "Radius 40 feet, center 50 feet up. What does 50 + 40 × sin(angle) give you?", ["Your height at any point of the ride", "How far you've traveled along the rim", "How fast you're moving"], "Center height, plus how far above or below it you are.", ["That needs the distance around the circle. This is only up and down.", "Speed is a different question. This says where, not how fast."], label="Back to the wheel", review=False)
    pool = last(
        choice("p1", "What is sin 180°?", ["0", "1", "−1"], "Half a turn: level with the center again.", ["That's 90°, the top.", "That's 270°, the bottom."]),
        inp("p2", "A wheel with radius 30 feet and center 35 feet up. What's the highest you get?", 65, "35 + 30 = 65.", unit="feet"),
        inp("p3", "A wheel turns once every 6 minutes. After how many minutes have you gone around 3 times?", 18, "The period is 6 minutes: 3 × 6 = 18.", unit="minutes"),
        tf("p4", "sin 150° is the same as sin 30°.", True, "Both points are the same height on the circle, one on each side."),
        choice("p5", "Which of these follows a sine wave most closely?", ["Hours of daylight through the year", "Your age through the year", "Water in a draining tub"], "It swings above and below 12 hours and repeats every year.", ["That only goes up.", "That only goes down."]),
        inp("p6", "A wave swings between 2 and 10. What is its amplitude?", 4, "The middle is 6, and it swings 4 each way."),
        choice("p7", "h = 30 + 25 × sin(angle). What does the 30 tell you?", ["The height of the center", "The radius", "The highest point"], "When the sine is 0, you're level with the center: 30.", ["The radius is the 25 that multiplies the sine.", "The highest is 30 + 25 = 55."]))
    C.lesson("ferris", "How high are you on a Ferris wheel?", 9, "🎡", "After this you can use sine for any angle and read a wave's amplitude and period.",
             [p, s, q1, f, q2, q3, w, q4, ride, rule, back] + pool,
             cards=[("sine-circle", "A point goes around a circle. What does the sine of its angle tell you?", "How far it is **above or below the center**, as a fraction of the radius. 1 at the top, 0 level with the center, −1 at the bottom."),
                    ("amplitude-period", "What are a wave's amplitude and period?", "**Amplitude**: how far it swings from the middle. **Period**: how long before it repeats.")])


# ------------------------------------------------------------------ 6. radians and arc length
def track(C):
    def lane(x0, x1, cy, r): return "M{} {}H{}A{} {} 0 0 1 {} {}H{}A{} {} 0 0 1 {} {}Z".format(x0, f1(cy - r), x1, f1(r), f1(r), x1, f1(cy + r), x0, f1(r), f1(r), x0, f1(cy - r))
    p = Scene("track", "An unfair start?", "A running track with lanes. The runners start at staggered marks, the outside ones further forward.")
    for i, r in enumerate((50, 62, 74, 86)): p.path("l%d" % i, lane(110, 230, 118, r), "slate", line=2)
    for i, (r, dx) in enumerate(((56, 0), (68, 26), (80, 52))): p.ball("r%d" % i, 126 + dx, 118 + r, 6, ("mint", "sky", "amber")[i])
    p.text("t", 170, 122, "one lap", 16); p.text("r", 170, 240, "", 16, "amber")
    p.frame("In a one-lap race, the runners start at different marks. The outside lanes get a head start.")
    p.frame("Each lane is about 4 feet further out than the one inside it. How big should the head start be?", {"r": {"text": "how far ahead?"}})

    cx, cy, R = 120, 124, 82
    s = Scene("radian", "Wrap the radius around", "A circle. A piece of string as long as the radius, laid along the rim, marks out an angle of one radian, about 57 degrees. About 6.28 of them go all the way around.")
    s.path("c", circle(cx, cy, R), "slate", line=2.5)
    s.path("ra", "M{} {}H{}".format(cx, cy, cx + R), "mint", line=4)
    one = 180 / math.pi
    s.path("a1", arc(cx, cy, R, 0, one), "mint", line=5, o=0)
    s.path("r1", seg((cx, cy), (cx + R * math.cos(1), cy - R * math.sin(1))), "white", line=2, o=0)
    s.path("a3", arc(cx, cy, R, one, 180), "sky", line=5, o=0)
    s.path("a6", arc(cx, cy, R, 180, 360), "amber", line=5, o=0)
    s.text("t1", 160, 144, "radius", 14, "mint")
    s.text("n1", 226, 66, "", 16, anchor="start"); s.text("n2", 226, 98, "", 16, "sky", anchor="start"); s.text("n3", 226, 130, "", 16, "amber", anchor="start")
    s.frame("Degrees cut a circle into 360 parts, a number someone picked long ago. There's a more natural way: use the circle's own **radius**.")
    s.frame("Lay a piece of string as long as the radius along the rim. The angle it covers is **1 radian**, about 57°.", mg(show("a1", "r1"), {"n1": {"text": "1 radian"}}))
    s.frame("Half the circle takes a bit more than three radii: 3.14 of them. That's **π**, pi. So 180° is π radians.", mg(show("a3"), {"n2": {"text": "half: π ≈ 3.14"}}))
    s.frame("All the way around is twice that, **2π**, about 6.28 radii. That's why the distance around a circle is 2πr.", mg(show("a6"), {"n3": {"text": "full: 2π ≈ 6.28"}}))
    q1 = choice("quarter", "180° is π radians. How many radians is 90°?", ["π ÷ 2", "2π", "π ÷ 4"], "90° is half of 180°, so half of π.", ["That's a full turn, 360°.", "That's 45°, half of 90°."])
    a = working("arc", "Angle × radius = distance", "Working: distance along the rim is radius times angle in radians. Radius 10 and 2 radians gives 20.", "distance = radius × angle",
                [("1 radian", "1 radius of rim"), ("2 radians", "2 radii of rim"), ("r = 10, 2 radians", "10 × 2 = 20")],
                [("This is what radians are for. One radian covers one radius of rim.", 1), ("Two radians cover two radii. So the distance along the rim is just **radius × angle**.", 2),
                 ("On a circle of radius 10, turning 2 radians moves you 10 × 2 = **20**. No 360 anywhere.", 3)], x=158, size=18, sign="→")
    q2 = inp("arc1", "A circle has a radius of {=r} feet. You go around it through {=a} radians. How far do you travel?", "=r*a", "Radius × angle = {=r} × {=a} = {=r*a}.", vars={"r": [5, 8, 20], "a": [2, 3]}, unit="feet")
    q3 = inp("arc2", "You ride 30 feet along a circle of radius 10 feet. Through how many radians did you turn?", 3, "30 feet is 3 radii, so 3 radians: 30 ÷ 10.", unit="radians", mistakes=[{"answer": 300, "feedback": "Divide: how many 10-foot radii fit in 30 feet?"}])
    t = Scene("stagger", "Only the gap matters", "Two half-circles at the ends of the track, one 4 feet further out. Around a full turn the outer one is 2 pi times 4 feet longer: about 25 feet.")
    t.path("i", arc(170, 176, 80, 0, 180), "mint", line=4); t.path("o", arc(170, 176, 112, 0, 180), "sky", line=4)
    t.path("g", "M250 176H282", "amber", line=4); t.text("gt", 266, 198, "4 ft", 14, "amber")
    t.text("a", 170, 150, "2π × r", 16, "mint"); t.text("b", 170, 48, "2π × (r + 4)", 16, "sky"); t.text("c", 170, 236, "", 18, "amber")
    t.frame("The straights are the same length in every lane. Only the two bends differ, and together they make one **full turn**: 2π radians.")
    t.frame("The inside runner covers 2π × r on the bends. One lane out, it's 2π × (r + 4).")
    t.frame("Multiply out: 2π × r + 2π × 4. The extra is 2π × 4, about 6.28 × 4 ≈ **25 feet**. The radius has dropped out completely.", {"c": {"text": "extra = 2π × 4 ≈ 25 ft"}})
    q4 = choice("dropout", "A track with bends twice as wide also has 4-foot lanes. How does its head start per lane compare?", ["It's the same, about 25 feet", "Twice as big", "Half as big"], "The extra distance is 2π × 4, and the bend's radius isn't in it.", ["The bends are longer, but for both runners. Only the 4-foot gap counts.", "The radius cancels out completely."])
    arcg = graph("arcwalk", "Half of a circle with a radius of 5. The angle is in radians. **Walk exactly 10 along the rim.**",
                 x=[-6.6, 6.6], y=[-1.4, 6.4], gridX=1, gridY=1, params=[{"name": "t", "label": "angle", "min": 0, "max": 3.1, "value": 0.5}],
                 plots=[{"expr": "sqrt(25-x^2)", "color": "mist", "domain": ["-5", "5"]}, {"expr": "sqrt(25-x^2)", "color": MINT, "domain": ["5*cos(t)", "5"], "width": 5}],
                 points=[{"x": "5*cos(t)", "y": "5*sin(t)", "color": AMBER}, {"x": "0", "y": "0", "color": "mist"}],
                 readouts=[{"label": "walked", "expr": "5*t", "digits": 1}, {"label": "in degrees", "expr": "t*180/pi", "digits": 0, "unit": "°"}],
                 goal={"expr": "5*t", "equals": 10, "tolerance": 0.06, "text": "Walk 10"}, explain="10 is two radii, so 2 radians: about 115°.")
    rule = cloze("rule", "An angle in {{radians}} counts how many radii fit along the rim. A full turn is {{2π}} of them. Distance along the rim = {{radius}} × angle.", ["degrees", "π"], "The circle measures itself.")
    back = choice("answer", "Each lane is 4 feet further out. Why is the head start about 25 feet a lane?", ["Going around a full turn 4 feet further out adds 2π × 4 feet", "The outside runner has to run 4 extra feet, times 6 lanes", "It makes up for wind on the outside"], "2π × 4 ≈ 6.28 × 4 ≈ 25.",
                  ["The extra comes from the full turn: 2π, about 6.28, times 4.", "It's pure geometry: it makes every lane the same length."], label="Back to the track", review=False)
    pool = last(
        choice("p1", "How many degrees is π radians?", ["180°", "360°", "90°"], "Half a turn.", ["That's 2π.", "That's π ÷ 2."]),
        inp("p2", "A wheel of radius 2 feet turns through 5 radians. How far does it roll?", 10, "2 × 5 = 10.", unit="feet"),
        choice("p3", "A rope fits snugly around a basketball. You want it to float 1 foot off the ball all the way around. How much rope must you add?", ["About 6.3 feet", "About 1 foot", "About 3 feet"], "2π × 1 ≈ 6.28. It would be the same 6.3 feet for a rope around the Earth.", ["1 foot further out all the way around: 2π × 1.", "That's π. A full turn is 2π."]),
        inp("p4", "Take π as 3. About how far is it around a circle with a radius of 10 feet?", 60, "2 × 3 × 10 = 60.", unit="feet", mistakes=[{"answer": 30, "feedback": "That uses π once. The distance around is **2**πr."}]),
        tf("p5", "1 radian is the same size of angle on a small circle and a large one.", True, "It's always one radius of rim, whatever the radius: about 57°."),
        inp("p6", "A circular path has a radius of 50 feet. You walk 100 feet along it. How many radians is that?", 2, "100 ÷ 50 = 2.", unit="radians"),
        choice("p7", "Which is the bigger angle?", ["2 radians", "90°", "1 radian"], "2 radians is about 115°.", ["90° is π ÷ 2, about 1.57 radians.", "1 radian is about 57°."]))
    C.lesson("track", "Why do outside runners start ahead?", 9, "🏃", "After this you can measure angles in radians and find distances around a circle.",
             [p, s, q1, a, q2, q3, t, q4, arcg, rule, back] + pool,
             cards=[("radian", "What is 1 radian?", "The angle that covers **one radius** of rim: about 57°. A full turn is 2π radians, and 180° is π."),
                    ("arc-length", "How far do you travel along a circle's rim?", "**Radius × angle**, with the angle in radians. Radius 10, 2 radians: 20.")])


# ------------------------------------------------------------------ 7. waves
def notes(C):
    X0, X1, MID = 30, 310, 120
    wave = lambda n, a, mid=MID, ph=0: seg(*[(X0 + (X1 - X0) * i / 160, mid - a * math.sin(2 * math.pi * n * i / 160 + ph)) for i in range(161)])
    p = Scene("string", "Two strings", "Two guitar strings shown as waves over the same hundredth of a second. The low one makes one wave, the high one four.")
    p.path("a", wave(1, 26, 74), "sky", line=3.5); p.path("b", wave(4, 26, 174), "mint", line=3.5)
    p.text("at", 30, 34, "low string", 15, "sky", anchor="start"); p.text("bt", 30, 136, "high string", 15, "mint", anchor="start")
    p.text("r", 170, 236, "the same moment, about 1/100 of a second", 13)
    p.frame("Pluck two guitar strings. One sounds low, the other high. Both just shake the air back and forth.")
    p.frame("Here's the air's push over the same tiny moment. What makes one of them **higher**?")

    s = Scene("freq", "Pitch is how often", "A wave with its frequency and amplitude marked. More waves a second sound higher; taller waves sound louder.")
    s.path("w1", wave(2, 40), "mint", line=3.5); s.path("w2", wave(4, 40), "mint", line=3.5, o=0); s.path("w3", wave(4, 74), "mint", line=3.5, o=0)
    s.path("md", "M{} {}H{}".format(X0, MID, X1), "white", line=1.2, o=.6)
    s.text("t", 170, 30, "220 waves a second", 17, "amber"); s.text("u", 170, 226, "", 17)
    s.frame("A sound is a wave: push, pull, push. How many waves reach you each second is the **frequency**, counted in **hertz**, Hz.", {"u": {"text": "220 Hz: the note A"}})
    s.frame("Twice as many waves a second sounds higher. Exactly double is the same note, one **octave** up: 440 Hz, the note orchestras tune to.", mg(hide("w1"), show("w2"), {"t": {"text": "440 waves a second"}, "u": {"text": "440 Hz: A, one octave up"}}))
    s.frame("Make the wave **taller** and nothing happens to the pitch. It gets louder. Amplitude is loudness, frequency is pitch.", mg(hide("w2"), show("w3"), {"u": {"text": "still 440 Hz, but louder"}}))
    q1 = inp("octave", "An A is 440 Hz. What is the frequency of the A two octaves **higher**?", 1760, "Each octave doubles: 440 → 880 → 1,760.", unit="Hz", mistakes=[{"answer": 1320, "feedback": "Each octave doubles the last one. It doesn't add 440."}, {"answer": 880, "feedback": "That's one octave up. Double once more."}])
    q2 = choice("louder", "You turn up the volume on a song. What changes in its waves?", ["Their height", "How many arrive each second", "How fast they travel"], "Taller waves, same frequency: the same notes, louder.", ["That would change the pitch, like a sped-up tape.", "All sound crosses the room at the same speed."])

    l = Scene("length", "How long is a note?", "Working: wavelength is speed divided by frequency. At 1,100 feet a second, a 110 hertz note is 10 feet long and a 1,100 hertz note 1 foot.")
    l.path("w", wave(2, 28, 70), "mint", line=3.5); l.path("br", "M{} 112H{}M{} 106V118M{} 106V118".format(X0, 170, X0, 170), "amber", line=2); l.text("bt", 100, 134, "one wavelength", 14, "amber")
    ids = l.eqlines("q", 116, 176, [("110 Hz", "1,100 ÷ 110 = 10 feet"), ("1,100 Hz", "1,100 ÷ 1,100 = 1 foot")], size=17, gap=36, sign="→")
    l.frame("Sound travels about **1,100 feet** a second. The distance from one wave to the next is its **wavelength**.")
    l.frame("A low 110 Hz note sends 110 waves in a second, spread over 1,100 feet. So each is 1,100 ÷ 110 = **10 feet** long.", show(ids[0]))
    l.frame("A high 1,100 Hz note packs in ten times as many: each wave is **1 foot**. That's why low notes need long pipes, and big speakers.", show(ids[1]))
    q3 = inp("wl", "Sound goes 1,100 feet a second. How long is one wave of a 550 Hz note?", 2, "1,100 ÷ 550 = 2.", unit="feet")
    match_ = graph("tune", "The dashed wave is the note you want, over 1/100 of a second. **Match it with the two sliders:** how many waves, and how tall.",
                   x=[-0.05, 1.05], y=[-3.6, 3.6], gridX=0.25, gridY=1,
                   params=[{"name": "f", "label": "waves", "min": 1, "max": 5, "value": 1}, {"name": "a", "label": "height", "min": 0, "max": 3, "value": 1}],
                   plots=[{"expr": "2*sin(2*pi*3*x)", "color": SKY, "dashed": True, "domain": ["0", "1"]}, {"expr": "a*sin(2*pi*f*x)", "color": MINT, "domain": ["0", "1"]}],
                   goal={"expr": "abs(f-3)+abs(a-2)", "below": 0.05, "text": "Match the dashed wave"}, explain="Three waves, 2 tall: y = 2 sin(2π × 3x). The number inside sets the pitch, the number in front the loudness. The 2π is one full turn, in radians.")
    n = Scene("cancel", "Silence from two sounds", "A noise wave, and its exact opposite. Added together they make a flat line.")
    n.path("a", wave(3, 22, 60), "sky", line=3.5); n.path("b", wave(3, 22, 136, math.pi), "amber", line=3.5, o=0)
    n.path("c", "M{} 206H{}".format(X0, X1), "mint", line=3.5, o=0)
    n.text("at", 30, 22, "engine noise", 14, "sky", anchor="start"); n.text("bt", 30, 98, "its opposite", 14, "amber", anchor="start", o=0); n.text("ct", 30, 190, "added together", 14, "mint", anchor="start", o=0)
    n.frame("Waves **add**. Where two pushes meet you get a bigger push. Where a push meets a pull, they cancel.")
    n.frame("Noise-canceling headphones listen to the noise and play its exact opposite: a push for every pull.", show("b", "bt"))
    n.frame("Added together, almost nothing is left. You hear quiet, made out of two sounds.", show("c", "ct"))
    q4 = choice("add", "At one instant, one wave is at +3 and another is at −3. What reaches your ear?", ["0", "6", "3"], "Waves add: 3 + (−3) = 0.", ["That would be two pushes. One of these is a pull.", "They add, and opposites cancel completely."])
    rule = cloze("rule", "A wave's {{frequency}} is how many arrive each second: for sound, the pitch. Its {{amplitude}} is how tall it is: the loudness. Wavelength = speed {{÷}} frequency.", ["×", "octave"], "How often, and how big.")
    back = choice("answer", "Why does one string sound higher than the other?", ["It shakes the air more times each second", "It shakes the air harder", "Its sound travels faster"], "Pitch is frequency. A thinner, tighter or shorter string shakes faster.", ["Harder is louder, not higher.", "High and low notes cross the room together."], label="Back to the strings", review=False)
    pool = last(
        inp("p1", "A note is 300 Hz. What frequency is one octave higher?", 600, "Double it.", unit="Hz"),
        inp("p2", "Your heart beats 60 times a minute. What is its frequency in hertz, beats a second?", 1, "60 beats in 60 seconds: 1 a second.", unit="Hz"),
        choice("p3", "A wave repeats 5 times a second. What is its period, the time for one wave?", ["0.2 seconds", "5 seconds", "0.5 seconds"], "1 ÷ 5 = 0.2.", ["That's the frequency turned into the wrong thing: 5 waves fit in one second.", "Five of those would take 2.5 seconds."]),
        inp("p4", "Ocean waves are 60 feet apart, and one passes the pier every 6 seconds. How many feet a second are they moving?", 10, "60 feet in 6 seconds.", unit="feet per second"),
        tf("p5", "High notes travel through air faster than low notes.", False, "Otherwise a band would sound scrambled from the back row."),
        choice("p6", "y = 3 sin(x) and y = 5 sin(x). What's different about the second one?", ["It's taller", "It repeats more often", "It starts later"], "The number in front is the amplitude.", ["That would need a number inside, next to the x.", "Both start at 0."]),
        inp("p7", "Sound goes 1,100 feet a second. You see lightning and hear the thunder 5 seconds later. How many feet away was it?", 5500, "1,100 × 5 = 5,500 feet, about a mile.", unit="feet"))
    C.lesson("notes", "Why does a note have a pitch?", 9, "🎸", "After this you can read a wave's frequency, amplitude and wavelength, and say what adding two waves does.",
             [p, s, q1, q2, l, q3, match_, n, q4, rule, back] + pool,
             cards=[("frequency", "What is frequency, and what does it sound like?", "How many waves arrive **each second**, in hertz. For sound it's the **pitch**. Doubling it goes up one octave."),
                    ("wavelength", "How do you find a wave's length from its speed and frequency?", "**Speed ÷ frequency.** Sound at 1,100 feet a second and 110 Hz: 10 feet.")])


# ------------------------------------------------------------------ 8. review
def angles_mix(C):
    p = Scene("cabin", "A weekend at the cabin", "An A-frame cabin beside a lake, with a tall pine.")
    p.path("gr", "M16 200H324", "white", line=2.5)
    p.path("cb", poly((60, 200), (120, 80), (180, 200)), "sand"); p.rect("dr", 106, 158, 28, 42, "deep", r=3)
    p.rect("tk", 238, 160, 8, 40, "sand", r=2); p.path("pn", poly((242, 56), (274, 164), (210, 164)), "leaf")
    p.path("lk", "M196 216C230 208 280 208 322 216", "sky", line=3)
    p.text("r", 170, 244, "one cabin, eight sums", 15)
    p.frame("A weekend of repairs at a lakeside cabin: a ladder, a pine tree, a zip line, a roof, a water wheel and a loon on the lake.")
    p.frame("Every question uses this unit: right triangles, similar triangles, sine, cosine, tangent, radians and waves.")
    qs = [
        inp("ladder2", "The foot of a ladder is 6 feet from the wall and it touches 8 feet up. How long is the ladder?", 10, "36 + 64 = 100 = 10².", unit="feet"),
        inp("pine", "A 3-foot stick has a 2-foot shadow. The pine's shadow is 30 feet. How tall is the pine?", 45, "30 ÷ 2 = 15 times, and 3 × 15 = 45.", unit="feet"),
        inp("zip", "The zip line is 200 feet long, at 30° to the ground. How much higher is its top than its bottom? (sin 30° = 0.5)", 100, "200 × 0.5 = 100.", unit="feet"),
        choice("aframe", "The roof goes up 10 feet for every 10 feet across. What angle is it?", ["45°", "50°", "30°"], "Slope 1, and tan 45° = 1.", ["Rise and run are equal, and that's exactly 45°.", "At 30° the rise is well short of the run."]),
        inp("wheel2", "The old water wheel has a radius of 3 feet. It turns through 4 radians. How far does a point on the rim move?", 12, "Radius × angle = 3 × 4.", unit="feet"),
        choice("wheel3", "The wheel's center is 4 feet higher than the stream, and its radius is 3 feet. How high is a bucket on the rim at its lowest?", ["1 foot", "3 feet", "7 feet"], "The sine is −1 at the bottom: 4 − 3.", ["That's the radius. Take it from the center's height.", "That's the top: 4 + 3."], review=False),
        inp("loon", "Two loons call. One is at 700 Hz, the other an octave higher. What is the higher one's frequency?", 1400, "An octave up doubles the frequency.", unit="Hz", review=False),
        order("height-steps", "Put the steps in order: finding a height from a string and an angle.", ["Draw the right triangle", "Look up the angle's sine", "Multiply the string's length by it", "Check the height is less than the string"], "The slanted side is the longest, so a height bigger than the string means a slip."),
    ]
    pool = last(
        inp("p1", "A right triangle has short sides 5 and 12. How long is the longest side?", 13, "25 + 144 = 169 = 13²."),
        choice("p2", "Which gives the side **next to** the angle, from the slanted side?", ["Cosine", "Sine", "Tangent"], "Next to ÷ slanted side.", ["Sine gives the side opposite.", "Tangent compares the two short sides."]),
        inp("p3", "How many degrees is π ÷ 2 radians?", 90, "π is 180°, and half of that is 90°.", unit="degrees"),
        inp("p4", "A wave swings between −6 and 6. What is its amplitude?", 6, "From the middle, 0, up to 6."),
        choice("p5", "tan⁻¹(1) is…", ["45°", "1°", "90°"], "The angle whose tangent is 1.", ["The answer is an angle whose slope is 1.", "A vertical line has no tangent at all."]),
        inp("p6", "A photo 4 inches wide and 6 inches tall is enlarged to 12 inches wide. How tall is it now?", 18, "12 ÷ 4 = 3 times, and 6 × 3 = 18.", unit="inches"),
        tf("p7", "sin 90° = 1.", True, "Straight up: all height."))
    C.lesson("angles-mix", "A weekend at the cabin", 7, "🛖", "A mixed review. After this you can choose between Pythagoras, similar triangles, the three ratios and radians.", [p] + qs + pool)


def build(C):
    C.unit("angles", "Triangles and waves", "Finding lengths you can't reach, and what circles have to do with sound.")
    for f in (tv, tree, kite, roof, ferris, track, notes, angles_mix): f(C)
