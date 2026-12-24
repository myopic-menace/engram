"""Unit 6 · Curves: functions, parabolas, growth and decay, logarithms and sequences."""
import math
from kit import *


# ------------------------------------------------------------------ 1. functions
def braking(C):
    FT = 1.4
    p = Scene("road", "Brake!", "Two cars braking. From 30 miles per hour the car needs 45 feet. From 60 it needs 180 feet, not 90.")
    for i, (mph, ft) in enumerate([(30, 45), (60, 180)]):
        y = 64 + i * 92
        p.rect("car%d" % i, 18, y, 30, 16, "sky", r=5)
        p.text("sp%d" % i, 18, y - 10, "%d mph" % mph, 14, anchor="start")
        p.rect("bar%d" % i, 58, y + 1, ft * FT, 14, "mint", r=5, o=(None if i == 0 else 0))
    p.text("ft0", 58 + 45 * FT + 8, 77, "45 feet", 14, "mint", anchor="start")
    p.path("gs", "M{} 144V184".format(f1(58 + 90 * FT)), "amber", line=2.5, o=0)
    p.text("gt", 58 + 90 * FT, 136, "90?", 14, "amber", o=0)
    p.text("ft1", 58 + 180 * FT, 198, "180 feet", 14, "mint", anchor="end", o=0)
    p.frame("You're doing 30 miles per hour and brake hard. On a dry road, a typical car needs about **45 feet** to stop.")
    p.frame("At 60, double the speed, you might guess double the distance: 90 feet. It's really about **180 feet**: four times as far. Why?", show("gs", "gt", "bar1", "ft1"))

    r = Scene("formula", "A rule with a square in it", "A table of speeds and braking distances: 20 mph needs 20 feet, 30 needs 45, 40 needs 80 and 60 needs 180. The rule is the speed squared, divided by 20.")
    cols = [62, 128, 180, 232, 284]
    for j, (ta, tb) in enumerate([("mph", "feet"), ("20", "20"), ("30", "45"), ("40", "80"), ("60", "180")]):
        r.text("ta%d" % j, cols[j], 50, ta, 18, ("mint" if j == 0 else None))
        r.text("tb%d" % j, cols[j], 90, tb, 18, ("mint" if j == 0 else None))
    r.text("f1", 170, 152, "", 24, "amber")
    r.text("f2", 170, 200, "", 17, "mint")
    r.frame("Typical braking distances on a dry road, the figures Britain's Highway Code uses: 20 feet from 20 mph, 45 from 30, 80 from 40, and 180 from 60.")
    r.frame("They follow one rule: square the speed, then divide by 20. From 40: 40 × 40 = 1,600, and 1,600 ÷ 20 = **80** feet.", {"f1": {"text": "d = v² ÷ 20"}})
    r.frame("A rule like this, which turns each input into exactly one output, is called a **function**. Speed goes in. Braking distance comes out.", {"f2": {"text": "speed in → distance out"}})
    r.frame("It's written **d(v)**, said “d of v”: the braking distance at speed v. So d(40) = 80 and d(60) = 180. These brackets don't mean multiply.",
            {"f1": {"text": "d(v) = v² ÷ 20"}, "f2": {"text": "d(40) = 80 · d(60) = 180"}})

    q1 = inp("eval", "d(v) = v² ÷ 20. What is d({=v})?", "=v*v/20", "{=v} × {=v} = {=v*v}. Then {=v*v} ÷ 20 = {=v*v/20}.", vars={"v": [10, 20, 30, 60]}, unit="feet",
             mistakes=[{"answer": "=v/10", "feedback": "v² means v × v, not v × 2. Square the speed first."}])
    q2 = choice("notation", "What does d(50) mean?", ["The braking distance at 50 miles per hour", "d multiplied by 50", "A braking distance of 50 feet"],
                "The number in the brackets is the input: the speed. d(50) is the output that goes with it.",
                ["In function notation the brackets hold the input. Nothing is being multiplied.", "50 is what goes in, the speed. The distance is what comes out."])

    w = Scene("why4", "Why four times?", "A 3 by 3 block of 9 cells beside a 6 by 6 block of 36 cells: double the side, four times the cells.")
    w.path("sa", "".join(cells(52, 112, 60, 60, 3, 3, gap=3, r=4)), "mint")
    w.path("sb", "".join(cells(170, 52, 120, 120, 6, 6, gap=3, r=4)), "mint", o=0)
    w.path("sc", "".join(cells(170, 52, 120, 120, 9, 9, gap=2, r=3)), "mint", o=0)
    w.text("la", 82, 200, "3 × 3 = 9", 16)
    w.text("lb", 230, 200, "6 × 6 = 36", 16, o=0)
    w.text("r", 170, 30, "", 17, "amber")
    w.frame("The reason is the square. Here is 3 squared: a 3-by-3 block, 9 cells.")
    w.frame("Double the side to 6 and you get 36 cells: **four** times as many, because both directions doubled. 2 × 2 = 4. It's the 16-inch pizza again.",
            mg(show("sb", "lb"), {"r": {"text": "double the side: × 4"}}))
    w.frame("Triple the side to 9 and there are 81 cells: 3 × 3 = **9 times** as many. Triple a speed, and the braking distance is 9 times as long.",
            mg(hide("sb"), show("sc"), {"lb": {"text": "9 × 9 = 81"}, "r": {"text": "triple the side: × 9"}}))

    q3 = choice("triple", "A car's speed triples, from 20 to 60 miles per hour. Its braking distance becomes…", ["9 times as long", "3 times as long", "6 times as long"],
                "The distance goes with the speed squared, and 3 × 3 = 9. Check: 20 feet becomes 180 feet.",
                ["That would be true if distance went up in step with speed. It goes with the square.", "Squaring triples it twice over: 3 × 3, not 3 + 3."])

    d = lambda v: v * v / 20
    c = Scene("curve", "A function that isn't a line", "A graph of braking distance against speed. The points bend upward into a curve that gets steeper and steeper.")
    X, Y = c.axes("a", (0, 70), (0, 250), range(0, 71, 10), range(0, 251, 50), xname="speed in mph", yname="braking distance in feet")
    c.path("cv", curve(X, Y, d, 0, 70), "mint", line=3.5, o=0)
    c.path("s1", "M{} {}H{}V{}".format(f1(X(20)), f1(Y(20)), f1(X(30)), f1(Y(45))), "white", line=2.5, o=0)
    c.path("s2", "M{} {}H{}V{}".format(f1(X(60)), f1(Y(180)), f1(X(70)), f1(Y(245))), "white", line=2.5, o=0)
    for i, v in enumerate((20, 30, 40, 50, 60, 70)): c.ball("d%d" % i, X(v), Y(d(v)), 6, "mint")
    c.text("s1t", X(30) + 8, Y(32) + 5, "+25", 13, "amber", anchor="start", o=0)
    c.text("s2t", X(70) - 8, Y(180) + 22, "+65", 13, "amber", anchor="end", o=0)
    # for the question under this picture
    c.path("qg", guide(X, Y, 50, 125), "amber", line=2, o=0)
    c.frame("Plot the function: speed across, braking distance up. This time the points don't line up.")
    c.frame("Join them and you get a **curve**. It starts out nearly flat, then gets steeper and steeper.", show("cv"))
    c.frame("A straight line has one slope. A curve's slope keeps changing: going from 20 to 30 mph costs 25 more feet, but going from 60 to 70 costs 65 more.", show("s1", "s1t", "s2", "s2t"))

    q4 = choice("read", "Use the graph. About how far does the car need to brake from 50 miles per hour?", ["125 feet", "100 feet", "175 feet"],
                "From 50 on the speed axis, go up to the curve, then across: halfway between 100 and 150. Check: 50 × 50 ÷ 20 = 125.",
                ["100 feet would be a point below the curve at 50.", "175 feet is close to where the curve is at 60, not 50."], pic=pic("curve", 1), after=show("qg"))
    brake = graph("brake", "A deer steps out **125 feet** ahead, and your foot is already on the brake. Slide the speed, or drag the dot. **What is the fastest speed you could stop from in time?**",
                  x=[-7, 86], y=[-36, 345], gridX=10, gridY=50, xLabel="mph", yLabel="feet",
                  params=[{"name": "v", "label": "speed", "min": 0, "max": 80, "value": 30}],
                  plots=[{"name": "d", "expr": "x^2/20", "color": MINT, "domain": ["0", "86"]}],
                  points=[{"x": "v", "y": "d(v)", "color": AMBER, "drag": "v", "guides": True}],
                  readouts=[{"label": "braking distance", "expr": "d(v)", "digits": 0, "unit": "feet"}],
                  goal={"expr": "d(v)", "equals": 125, "tolerance": 2, "text": "Stop in exactly 125 feet"},
                  explain="From 50 miles per hour: 50 × 50 = 2,500, and 2,500 ÷ 20 = 125 feet. Any faster and you don't stop in time.")
    q5 = inp("fx", "Functions are often named f, with x for the input. If f(x) = x² + 1, what is f(3)?", 10, "Put 3 in place of x: 3 × 3 + 1 = 10.",
             mistakes=[{"answer": 7, "feedback": "x² is 3 × 3 = 9, not 3 × 2."}, {"answer": 16, "feedback": "Square first, then add 1: 9 + 1."}])
    rule = cloze("rule", "A {{function}} is a rule that gives exactly one output for each {{input}}. If the rule squares its input, doubling the input makes the output {{four}} times as big.",
                 ["two", "equation"], "One input in, one output out. And squaring turns × 2 into × 4.")
    back = choice("answer", "From 30 miles per hour a car brakes in 45 feet. Why does it need 180 feet from 60?",
                  ["Braking distance goes with the speed squared, and doubling a number makes its square 4 times as big", "Brakes work only half as well at high speed", "The driver takes twice as long to react"],
                  "d(v) = v² ÷ 20. Double v, and v² is 2 × 2 = 4 times as big.",
                  ["The brakes push back just as hard as before. It's the squared speed that grows.", "Reaction time adds a separate distance before braking even starts."], label="Back to the road", review=False)
    pool = [
        inp("p1", "f(x) = 2x + 3. What is f(4)?", 11, "Put 4 in place of x: 2 × 4 + 3 = 11.", pool=True, review=False),
        inp("p2", "g(x) = x². What is g(5)?", 25, "5 × 5 = 25.", pool=True, review=False, mistakes=[{"answer": 10, "feedback": "x² means x × x, not x × 2."}]),
        choice("p3", "The area of a square with side s is A(s) = s². If the side doubles, the area…", ["becomes 4 times as big", "doubles", "becomes 8 times as big"], "2 × 2 = 4.",
               ["That's what would happen to the distance around it.", "That's what happens to a cube's volume: 2 × 2 × 2."], pool=True, review=False),
        tf("p4", "In a function, one input can give two different outputs.", False, "Each input gives exactly one output. That's what makes it a function.", pool=True, review=False),
        inp("p5", "d(v) = v² ÷ 20. What is d(40)?", 80, "40 × 40 = 1,600. Then 1,600 ÷ 20 = 80.", unit="feet", pool=True, review=False),
        choice("p6", "A taxi fare is f(m) = 3 + 2m dollars for m miles. What does f(5) = 13 tell you?", ["A 5-mile ride costs \\$13", "A 13-mile ride costs \\$5", "The fare is \\$5 a mile"],
               "5 is the input, the miles. 13 is the output, the fare.", ["The input sits in the brackets: 5 miles.", "The rate is the 2 in the formula: \\$2 a mile."], pool=True, review=False),
        choice("p7", "Which of these draws a curve rather than a straight line?", ["y = x²", "y = 2x", "y = x + 2"], "A squared input makes the slope keep changing.",
               ["That's a straight line through the origin with slope 2.", "That's a straight line with slope 1."], pool=True, review=False),
    ]
    C.lesson("braking", "Why does double the speed need four times the road?", 9, "🛑",
             "After this you can read function notation like d(40), work a function out, and say why squaring makes a curve.",
             [p, r, q1, q2, w, q3, c, q4, brake, q5, rule, back] + pool,
             cards=[("function", "What is a function?", "A rule that turns each input into **exactly one** output. f(x) is the output that goes with the input x."),
                    ("square-doubling", "A quantity goes with the square of another. What happens when the input doubles?", "The output becomes **4 times** as big, because 2 × 2 = 4. Braking distance and speed work this way.")])


# ------------------------------------------------------------------ 2. parabolas
def ball(C):
    h = lambda t: 64 * t - 16 * t * t
    p = Scene("throw", "Straight up", "A ball thrown straight up from the ground, then shown at the top of its flight beside a height ruler.")
    p.path("gr", "M40 210H300", "white", line=2.5)
    p.path("ru", "M250 210V54M244 210H256M244 54H256", "white", line=1.5, o=0)
    p.text("rt", 264, 136, "? feet", 15, "amber", anchor="start", o=0)
    p.arrow("ar", 170, 178, 0, -44, "amber")
    p.ball("b", 170, 199, 11, "sand")
    p.text("r", 170, 240, "64 feet per second", 16)
    p.frame("Throw a ball straight up at 64 feet per second, about 44 miles per hour. It slows, stops for an instant, and falls back to your hand.")
    p.frame("How high does it get, and when? Gravity gives its height after t seconds: **h = 64t − 16t²**.", mg(hide("ar"), show("ru", "rt"), {"b": {"y": 65}, "r": {"text": "h = 64t − 16t²"}}),
            ask="Where does that formula come from?", more="64t is how high it would be with no gravity: 64 feet for every second. Gravity pulls it back by 16t² feet, a drop that grows with the **square** of the time. The calculus units show why.")

    t = Scene("table", "Second by second", "Working: at 1 second the height is 48 feet, at 2 seconds 64, at 3 seconds 48, and at 4 seconds 0.")
    t.rich("f", 170, 38, "h = 64t − 16t^2", 21, "amber")
    ids = t.eqlines("l", 122, 88, [("t = 1", "64 − 16 = 48"), ("t = 2", "128 − 64 = 64"), ("t = 3", "192 − 144 = 48"), ("t = 4", "256 − 256 = 0")], size=19, gap=38, shown=1, sign="→")
    t.frame("Work it out one second at a time. At t = 1: 64 × 1 is 64, and 16 × 1² is 16. So h = 64 − 16 = **48 feet**.")
    t.frame("At t = 2: 128 − 64 = **64 feet**. At t = 3: 192 − 144 = **48 feet**. It's on its way down.", show(ids[1], ids[2]))
    t.frame("At t = 4: 256 − 256 = **0**. Four seconds after the throw, it's back in your hand.", show(ids[3]))

    q1 = inp("eval", "Another formula of the same kind: h = 30t − 5t². What is h when t = 2?", 40, "30 × 2 = 60, and 5 × 2² = 5 × 4 = 20. So h = 60 − 20 = 40.",
             mistakes=[{"answer": 50, "feedback": "Square the 2 first: 5 × 2 × 2 = 20, not 5 × 2."}])

    a = Scene("arc", "The shape is a parabola", "A graph of height against time: an arch that rises from 0, peaks at 64 feet after 2 seconds, and returns to 0 at 4 seconds.")
    X, Y = a.axes("a", (0, 4), (0, 80), range(5), range(0, 81, 16), xname="seconds", yname="height in feet")
    a.path("cv", curve(X, Y, h, 0, 4), "mint", line=3.5, o=0)
    a.path("md", "M{} {}V{}".format(f1(X(2)), f1(Y(0)), f1(Y(76))), "white", line=1.5, o=0)
    a.path("lv", "M{} {}H{}".format(f1(X(1)), f1(Y(48)), f1(X(3))), "amber", line=2, o=0)
    a.text("lt", X(1.5), Y(48) + 17, "48 feet", 13, "amber", o=0)
    a.text("lu", X(2.5), Y(48) + 17, "48 feet", 13, "amber", o=0)
    for i in range(5): a.ball("d%d" % i, X(i), Y(h(i)), 6.5, "mint")
    a.ball("r0", X(0), Y(0), 6.5, "amber", o=0)
    a.ball("r4", X(4), Y(0), 6.5, "amber", o=0)
    a.ball("vx", X(2), Y(64), 7, "amber", o=0)
    a.text("vt", X(2) + 12, Y(64) - 12, "vertex", 13, "amber", anchor="start", o=0)
    a.frame("Plot height against time. The points rise, level off, and fall.")
    a.frame("Join them. This arch is a **parabola**. Any formula whose highest power is a square, called a **quadratic**, draws one.", show("cv"),
            ask="Is this the path of the ball?", more="No. The ball goes straight up and straight down. This graph shows its height against **time**, so the clock spreads the arch out sideways.")
    a.frame("It is a mirror image of itself. The way up matches the way down: 48 feet at 1 second, and 48 feet again at 3.", show("md", "lv", "lt", "lu"))
    a.frame("The top is the **vertex**. It sits exactly halfway between the two places where the curve is at zero. Halfway between 0 and 4 is **2 seconds**, 64 feet up.",
            mg(hide("lv", "lt", "lu"), show("vx", "vt", "r0", "r4")))

    q2 = choice("mirror", "Use the graph. The ball is 48 feet up at 1 second. When is it 48 feet up again?", ["At 3 seconds", "At 2 seconds", "At 4 seconds"],
                "The arch is symmetric about its top at 2 seconds. One second before the top matches one second after.",
                ["At 2 seconds it's at the top: 64 feet.", "At 4 seconds it's back at 0."], pic=pic("arc", 1), after=show("md", "lv"))
    q3 = inp("halfway", "A parabola is at zero when x = 2 and when x = 10. At what x is its vertex?", 6, "Halfway between them: (2 + 10) ÷ 2 = 6.",
             mistakes=[{"answer": 8, "feedback": "That's the distance between them. The vertex is at the midpoint: 6."}, {"answer": 12, "feedback": "Halve the sum: 12 ÷ 2 = 6."}])

    f = Scene("factor", "Where it lands, from the formula", "Working: 64t − 16t² is rewritten as 16t(4 − t), which is zero at t = 0 and t = 4. Halfway is t = 2, where the height is 64.")
    ids = f.eqlines("l", 84, 52, [("h", "64t − 16t^2"), ("h", "16t(4 − t)")], size=22, gap=46, shown=1)
    note(f, "s1", 232, 78, "take out 16t", o=0, color="amber")
    f.text("z", 170, 160, "", 18, "mint")
    f.text("v", 170, 206, "", 18, "amber")
    f.frame("You can find the landing time without a table. Look at 64t − 16t²: both parts contain 16t.")
    f.frame("Take it out in front: h = **16t(4 − t)**. That's multiplying out a bracket, run backward. It's called **factoring**.", show(ids[1], "s1"))
    f.frame("A product is zero only when one of its pieces is zero. So h = 0 when t = 0, the throw, or when 4 − t = 0: **t = 4**, the catch. These are the **roots**.", {"z": {"text": "zero at t = 0 and t = 4"}})
    f.frame("The vertex is halfway between the roots: t = 2. Put it in: 16 × 2 × (4 − 2) = **64 feet**.", {"v": {"text": "top: t = 2, h = 64"}})

    q4 = choice("roots", "16t(4 − t) = 0. Which values of t make that true?", ["t = 0 or t = 4", "t = 16 or t = 4", "Only t = 4"],
                "Either 16t is zero, so t = 0, or 4 − t is zero, so t = 4.", ["16t is zero when t is 0, not 16.", "t = 0 works too: the first piece is zero."])
    q5 = inp("land", "Another throw: h = 16t(6 − t). After how many seconds is the ball back at zero?", 6, "The second piece, 6 − t, is zero when t = 6.", unit="seconds", review=False)
    q6 = inp("top", "h = 16t(6 − t) is zero at t = 0 and at t = 6. At what time is the ball highest?", 3, "The vertex is halfway between the roots: 3 seconds.", unit="seconds",
             mistakes=[{"answer": 6, "feedback": "At 6 seconds it has landed. The top is halfway there."}])
    harder = graph("harder", "Throw harder and the whole arch grows. The slider is the speed of the throw. **Throw the ball so that it peaks at exactly 100 feet.**",
                   x=[-0.6, 7.6], y=[-22, 215], gridX=1, gridY=50, xLabel="seconds", yLabel="feet",
                   params=[{"name": "v", "label": "throw", "min": 32, "max": 112, "value": 64}],
                   plots=[{"expr": "v*x - 16x^2", "color": MINT, "domain": ["0", "v/16"]}],
                   points=[{"x": "v/32", "y": "v^2/64", "color": AMBER, "label": "top"}],
                   readouts=[{"label": "peak", "expr": "v^2/64", "digits": 0, "unit": "feet"}, {"label": "in the air", "expr": "v/16", "digits": 1, "unit": "seconds"}],
                   goal={"expr": "v^2/64", "equals": 100, "tolerance": 1.5, "text": "Peak at exactly 100 feet"},
                   explain="At 80 feet per second, h = 80t − 16t² = 16t(5 − t). It lands at 5 seconds, so it peaks at 2.5 seconds: 16 × 2.5 × 2.5 = 100 feet.")
    rule = cloze("rule", "A quadratic's graph is a {{parabola}}. Its turning point is the {{vertex}}, which lies {{halfway}} between the two roots.",
                 ["line", "outside"], "An arch, a top, and the top is in the middle.")
    back = choice("answer", "A ball thrown up at 64 feet per second has height h = 64t − 16t². How high does it go?", ["64 feet, after 2 seconds", "64 feet, after 4 seconds", "128 feet, after 2 seconds"],
                  "It's at zero at t = 0 and t = 4, so the top is at t = 2: 128 − 64 = 64 feet.", ["At 4 seconds it's back in your hand.", "That's only the 64t part. Gravity has taken 64 feet back by then."],
                  label="Back to the throw", review=False)
    pool = [
        inp("p1", "h = 16t(4 − t). What is h at t = 1?", 48, "16 × 1 × (4 − 1) = 16 × 3 = 48.", pool=True, review=False),
        inp("p2", "A parabola is at zero when x = 0 and when x = 8. At what x is its vertex?", 4, "Halfway between 0 and 8.", pool=True, review=False),
        choice("p3", "x(x − 5) = 0. Which values of x make that true?", ["x = 0 or x = 5", "x = 0 or x = −5", "Only x = 5"], "Either x is zero, or x − 5 is zero.",
               ["x − 5 is zero when x is 5.", "x = 0 works too."], pool=True, review=False),
        tf("p4", "A parabola is a mirror image of itself on either side of its vertex.", True, "That symmetry is why the vertex sits halfway between the roots.", pool=True, review=False),
        choice("p5", "Which of these is a quadratic?", ["y = x² + 3x", "y = 3x + 2", "y = 10 − x"], "Its highest power of x is a square.", ["Its highest power of x is 1: a straight line.", "Its highest power of x is 1: a straight line."], pool=True, review=False),
        inp("p6", "A fountain's jet is h = 4x(6 − x) feet high, x feet from the nozzle. It lands 6 feet away, so its top is at x = 3. How high is the top?", 36, "4 × 3 × (6 − 3) = 4 × 3 × 3 = 36.", unit="feet", pool=True, review=False),
        choice("p7", "Factor 10t − 5t².", ["5t(2 − t)", "5t(10 − t)", "10t(1 − 5t)"], "Both parts contain 5t: 5t × 2 = 10t and 5t × t = 5t².",
               ["Multiply it back out: 5t × 10 would give 50t.", "Multiply it back out: 10t × 5t would give 50t²."], pool=True, review=False),
    ]
    C.lesson("ball", "How high does a thrown ball go?", 9, "⚾",
             "After this you can recognize a parabola, find its roots from a factored formula, and find its top halfway between them.",
             [p, t, q1, a, q2, q3, f, q4, q5, q6, harder, rule, back] + pool,
             cards=[("parabola", "What shape is the graph of a quadratic such as h = 64t − 16t²?", "A **parabola**: a symmetric arch (or bowl). Its turning point is the **vertex**."),
                    ("vertex-halfway", "How do you find a parabola's vertex from its two roots?", "It lies **halfway between them**. Roots at 0 and 4 put the vertex at 2.")])


# ------------------------------------------------------------------ 3. the most of something
def fence(C):
    S = 7
    p = Scene("fence", "One roll of fence", "A long thin garden, 18 feet by 2 feet, then a wider one, 15 feet by 5. Both use 40 feet of fence.")
    for i, (L, Wd) in enumerate([(18, 2), (15, 5)]):
        o, x, y = (None if i == 0 else 0), 170 - L * S / 2, 112 - Wd * S / 2
        p.rect("g%d" % i, x, y, L * S, Wd * S, "leaf", r=4, o=o)
        p.rect("f%d" % i, x, y, L * S, Wd * S, "sand", r=4, line=3, o=o)
    p.text("dm", 170, 46, "18 feet by 2 feet", 16)
    p.text("ar", 170, 196, "36 square feet", 18, "mint")
    p.text("r", 170, 236, "40 feet of fence", 15, "amber")
    p.frame("You have **40 feet** of fence for a rectangular garden. Make it 18 feet by 2 and it uses every foot, but holds just 36 square feet.")
    p.frame("Make it 15 by 5 instead: the same 40 feet of fence, but 75 square feet of garden. Which rectangle holds the **most**?",
            mg(hide("g0", "f0"), show("g1", "f1"), {"dm": {"text": "15 feet by 5 feet"}, "ar": {"text": "75 square feet"}}))

    a = Scene("area", "One letter is enough", "A rectangle with width w and length 20 − w. Its area is w(20 − w). A table of widths and areas peaks at 100 when w is 10.")
    a.rect("g", 84, 40, 150, 60, "leaf", r=4)
    a.rect("f", 84, 40, 150, 60, "sand", r=4, line=3)
    a.text("w", 72, 76, "w", 18, "amber", anchor="end")
    a.text("l", 159, 30, "20 − w", 18, "amber")
    a.text("fm", 170, 142, "", 22)
    cols = [30, 80, 124, 168, 212, 258, 304]
    tab = []
    for j, (tw_, ta) in enumerate([("w", "A"), ("2", "36"), ("5", "75"), ("8", "96"), ("10", "100"), ("12", "96"), ("15", "75")]):
        tab.append(a.text("tw%d" % j, cols[j], 192, tw_, 16, ("mint" if j == 0 else None), o=0))
        tab.append(a.text("ta%d" % j, cols[j], 226, ta, 16, ("mint" if j == 0 else "amber" if ta == "100" else None), o=0))
    a.frame("Call the width **w**. Two widths and two lengths make 40 feet, so one width plus one length is 20. That makes the length **20 − w**.")
    a.frame("Area is width times length: **A = w(20 − w)**. Multiplied out, that's 20w − w²: a quadratic.", {"fm": {"text": "A = w(20 − w)"}})
    a.frame("Try some widths. The area climbs to 100, then comes back down the same way it went up. A parabola again.", show(tab))

    q1 = inp("eval", "A = w(20 − w). What is the area when w = {=w}?", "=w*(20-w)", "The length is 20 − {=w} = {=20-w}. Then {=w} × {=20-w} = {=w*(20-w)}.", vars={"w": [3, 4, 6]}, unit="square feet")

    A = lambda w_: w_ * (20 - w_)
    k = Scene("peak", "The top of the arch", "A graph of area against width: an arch from 0 to 20 that peaks at a width of 10, where the area is 100 square feet.")
    X, Y = k.axes("a", (0, 20), (0, 100), range(0, 21, 5), range(0, 101, 20), xname="width in feet", yname="area in square feet")
    k.path("cv", curve(X, Y, A, 0, 20), "mint", line=3.5)
    k.path("md", "M{} {}V{}".format(f1(X(10)), f1(Y(0)), f1(Y(100))), "white", line=1.5, o=0)
    k.ball("r0", X(0), Y(0), 6.5, "amber", o=0)
    k.ball("r1", X(20), Y(0), 6.5, "amber", o=0)
    k.text("rt", X(10), Y(8), "no garden at 0 or at 20", 13, "amber", o=0)
    k.ball("vx", X(10), Y(100), 7, "amber", o=0)
    k.text("v1", X(10) + 9, Y(70), "10 by 10", 13, "amber", anchor="start", o=0)
    k.text("v2", X(10) + 9, Y(70) + 18, "100 sq ft", 13, "amber", anchor="start", o=0)
    k.frame("Plot area against width. It's an arch: a parabola that opens downward.")
    k.frame("Its roots are w = 0 and w = 20. No width, or no length: either way there's no garden.", show("r0", "r1", "rt"))
    k.frame("The vertex is halfway between the roots: **w = 10**. Then the length is 10 too. The best rectangle is a **square**: 100 square feet.", mg(hide("rt"), show("md", "vx", "v1", "v2")))
    k.frame("Finding the top of a curve is how you find the **most** of something: the biggest area, the best price, the longest throw. Calculus is built on that idea.")

    q2 = inp("sixty", "You have 60 feet of fence for all four sides, so width + length = 30 and A = w(30 − w). Which width gives the biggest area?", 15,
             "The roots are w = 0 and w = 30. The vertex is halfway: w = 15.", unit="feet", mistakes=[{"answer": 30, "feedback": "At w = 30 the length is 0, and so is the area. Go halfway."}])
    q3 = inp("sixty-area", "With 60 feet of fence the best garden is 15 feet by 15 feet. What is its area?", 225, "15 × 15 = 225.", unit="square feet", review=False)
    wall = graph("wall", "Build against the house and the wall is a free side: three sides of fence, so the area is w(40 − 2w). **Slide the width to get the biggest garden you can.**",
                 x=[-1.6, 21.6], y=[-22, 225], gridX=5, gridY=50, yLabel="sq ft",
                 params=[{"name": "w", "label": "width", "min": 0, "max": 20, "value": 4}],
                 plots=[{"name": "a", "expr": "x*(40-2x)", "color": MINT, "domain": ["0", "20"]}],
                 points=[{"x": "w", "y": "a(w)", "color": AMBER, "drag": "w", "guides": True}],
                 readouts=[{"label": "area", "expr": "a(w)", "digits": 0, "unit": "sq ft"}, {"label": "along the wall", "expr": "40-2w", "digits": 0, "unit": "ft"}],
                 goal={"expr": "a(w)", "above": 199.9, "text": "Reach the biggest area"},
                 explain="w(40 − 2w) is zero at w = 0 and w = 20, so its top is at w = 10: a 10 by 20 garden, 200 square feet. The free wall doubles the garden.")
    q4 = choice("why", "Why does a quadratic have a biggest value, when a rising straight line doesn't?", ["A parabola turns around at its vertex; a line keeps going", "A quadratic has bigger numbers in it", "A line has no roots"],
                "The arch climbs, tops out and comes back down. The top is the biggest value.", ["Size of the numbers isn't it. The shape turns around.", "Lines usually do have a root. What they lack is a turning point."], review=False)
    q5 = inp("price", "A lemonade stand takes in x(12 − x) dollars a day when it charges x dollars a cup. What price brings in the most money?", 6,
             "x(12 − x) is zero at x = 0 and x = 12. The most is halfway between: \\$6.", unit="dollars")
    rule = cloze("rule", "To find the most of a quadratic like w(20 − w), find its two {{roots}}, then go {{halfway}} between them to the {{vertex}}.",
                 ["slopes", "origin"], "Zero at both ends, the most in the middle.")
    back = choice("answer", "With 40 feet of fence, which rectangle holds the most garden?", ["A 10 by 10 square: 100 square feet", "A 15 by 5 rectangle: 75 square feet", "They all hold the same"],
                  "A = w(20 − w) peaks halfway between its roots, at w = 10.", ["That one uses the same fence but holds 25 square feet less.", "Same fence, different areas: 36, 75, 96, 100."], label="Back to the garden", review=False)
    pool = [
        inp("p1", "A = w(10 − w). Which w gives the biggest A?", 5, "The roots are 0 and 10. Halfway is 5.", pool=True, review=False),
        inp("p2", "y = x(8 − x) is zero at x = 0 and at x = ?", 8, "The second piece, 8 − x, is zero when x = 8.", pool=True, review=False),
        choice("p3", "You have 20 feet of fence for a rectangle. What is the biggest area you can enclose?", ["25 square feet, from a 5 by 5 square", "24 square feet, from a 6 by 4", "16 square feet, from an 8 by 2"],
               "Width + length = 10, so A = w(10 − w), which peaks at w = 5.", ["Close, but the square beats it by 1.", "Long and thin wastes the fence."], pool=True, review=False),
        tf("p4", "Two rectangles with the same distance around always have the same area.", False, "18 by 2 and 10 by 10 both use 40 feet of fence, but hold 36 and 100 square feet.", pool=True, review=False),
        choice("p5", "A ball's height is 16t(3 − t). When is it highest?", ["At 1.5 seconds", "At 3 seconds", "At 16 seconds"], "Halfway between the roots, 0 and 3.",
               ["At 3 seconds it lands.", "16 is a multiplier in the formula, not a time."], pool=True, review=False),
        inp("p6", "Against a wall, 20 feet of fence covers three sides: A = w(20 − 2w), which is zero at w = 0 and w = 10. Which w gives the most area?", 5, "Halfway between 0 and 10.", pool=True, review=False),
        inp("p7", "A = w(10 − w) is biggest at w = 5. What is that biggest area?", 25, "5 × (10 − 5) = 25.", pool=True, review=False),
    ]
    C.lesson("fence", "What's the biggest garden one roll of fence can make?", 9, "🌱",
             "After this you can turn a “most” question into a quadratic and find its top halfway between the roots.",
             [p, a, q1, k, q2, q3, wall, q4, q5, rule, back] + pool,
             cards=[("max-vertex", "How do you find the biggest value of a quadratic like w(20 − w)?", "Find its roots (0 and 20). The biggest value is at the **vertex, halfway between**: w = 10."),
                    ("square-best", "Of all rectangles with the same distance around, which holds the most area?", "The **square**. With 40 feet of fence: 10 × 10 = 100 square feet.")])


# ------------------------------------------------------------------ 4. exponential growth
def doubling(C):
    p = Scene("start", "Seven percent a year", "1,000 dollars growing 7 percent a year. Adding 70 dollars a year would take over 14 years to double. It really takes about 10.")
    p.chip("m", 40, 36, 120, 50, "$1,000", "sand", 20)
    p.chip("g", 180, 36, 120, 50, "+7% a year", "mint", 17)
    p.text("a", 170, 136, "", 17)
    p.text("b", 170, 176, "", 17, "amber")
    p.frame("Put **\\$1,000** into something that grows **7% a year**. The first year adds \\$70.")
    p.frame("If it added \\$70 every year, doubling would take more than 14 years. It takes about **10**. Where do the missing years go?",
            {"a": {"text": "+$70 a year: over 14 years"}, "b": {"text": "really: about 10 years"}})

    c = Scene("compound", "Growth on the growth", "Working, year by year: 1,000 becomes 1,070, then about 1,145, then about 1,225. Each year multiplies by 1.07.")
    ids = c.eqlines("l", 112, 56, [("year 1", "1,000 + 70 = 1,070"), ("year 2", "1,070 + 75 = 1,145"), ("year 3", "1,145 + 80 = 1,225")], size=18, gap=40, shown=1, sign="→")
    fid = c.rich("f", 170, 214, "after n years: 1,000 × 1.07^n", 19, "amber", o=0)
    c.frame("Year 1: 7% of \\$1,000 is \\$70. Now you have \\$1,070.")
    c.frame("Year 2: 7% of **\\$1,070**, about \\$75. Year 3: about \\$80. The growth itself is growing. That's **compounding**.", show(ids[1], ids[2]))
    c.frame("Each year multiplies what you have by **1.07**, the multiplier from the percents unit. After n years: 1,000 × " + P(1.07, "n") + ". The letter is up in the exponent, so this is **exponential** growth.", show(fid))

    q1 = choice("mult", "An amount grows 5% a year. Each year it is multiplied by…", ["1.05", "0.05", "5"], "All of it, plus 5% more: 1 + 0.05 = 1.05.",
                ["Multiplying by 0.05 would leave only 5% of it.", "Multiplying by 5 would be 400% growth."])
    q2 = inp("two-years", "\\$200 grows 10% a year. How much is there after 2 years?", 242, "Year 1: 200 + 20 = 220. Year 2: 10% of 220 is 22, so 220 + 22 = 242.", unit="dollars",
             mistakes=[{"answer": 240, "feedback": "That adds \\$20 twice. The second year's 10% is taken on \\$220."}])

    lin, ex = (lambda x: 1000 + 70 * x), (lambda x: 1000 * 1.07 ** x)
    r = Scene("race", "A line against a curve", "A graph over 30 years. Adding 70 dollars a year is a straight line reaching 3,100. Growing 7 percent a year is a curve reaching about 7,600.")
    X, Y = r.axes("a", (0, 30), (0, 8000), range(0, 31, 5), range(0, 8001, 2000), x0=58, xl=range(0, 31, 10), xname="years", yname="dollars")
    r.path("ln", ln(X, Y, 0, 30, lin), "sky", line=3.5)
    r.path("cv", curve(X, Y, ex, 0, 30), "mint", line=3.5)
    r.text("lnt", X(29.5), Y(3100) + 37, "+$70 a year", 13, "sky", anchor="end")
    r.text("cvt", X(22.5), Y(6100), "× 1.07 a year", 13, "mint", anchor="end")
    for i, (n, lab) in enumerate([(10, "$1,970"), (20, "$3,870"), (30, "$7,610")]):
        r.ball("d%d" % i, X(n), Y(ex(n)), 6.5, "amber", o=0)
        r.text("t%d" % i, X(n) - 9, Y(ex(n)) - 9, lab, 13, "amber", anchor="end", o=0)
    r.frame("Adding \\$70 a year draws a straight line. Multiplying by 1.07 a year draws a curve that bends upward.")
    r.frame("For the first few years you can hardly tell them apart. But by year 10 the curve has nearly doubled, to about \\$1,970.", show("d0", "t0"))
    r.frame("It roughly doubles again by year 20, and again by year 30. Equal stretches of time, equal **multiplying**. That is what exponential means.", show("d1", "t1", "d2", "t2"))

    q3 = choice("three", "Something doubles every 10 years. After 30 years, how many times its starting size is it?", ["8 times", "6 times", "30 times"],
                "Three doublings: 2 × 2 × 2 = 8.", ["Doublings multiply: 2 × 2 × 2, not 2 + 2 + 2.", "It doubles three times. It isn't multiplied by the number of years."])

    s = Scene("rule72", "A shortcut: the rule of 72", "The rule of 72: years to double is about 72 divided by the percent rate. At 6 percent that is 12 years, at 9 percent 8 years, at 3 percent 24 years.")
    s.text("h", 170, 46, "years to double ≈ 72 ÷ rate", 20, "amber")
    rows = s.eqlines("l", 132, 98, [("7%", "about 10 years"), ("6%", "12 years"), ("9%", "8 years"), ("3%", "24 years")], size=18, gap=36, shown=1, sign="→")
    s.frame("How long does doubling take? A handy shortcut: divide **72** by the percent growth rate. At 7%: 72 ÷ 7 is about 10 years.",
            ask="Why 72?", more="The exact figure comes from logarithms, two lessons on, and is nearer 69 or 70 for small rates. People use 72 because it's close, and it divides evenly by 2, 3, 4, 6, 8, 9 and 12.")
    s.frame("At 6%: 72 ÷ 6 = 12 years. At 9%: 8 years. At 3%: 24 years. It's a rule of thumb, but a good one for everyday rates.", show(rows[1], rows[2], rows[3]))

    q4 = inp("r72", "Rule of 72: about how many years does money take to double at {=r}% a year?", "=72/r", "72 ÷ {=r} = {=72/r}.", vars={"r": [4, 8, 12]}, unit="years")
    q5 = choice("prices", "Prices rise 3% a year. By the rule of 72, about when will they have doubled?", ["In about 24 years", "In about 33 years", "In about 3 years"],
                "72 ÷ 3 = 24.", ["That's 100 ÷ 3. It ignores the compounding, which gets there sooner.", "3 is the rate, not the time."], review=False)
    grow = graph("grow", "Here is \\$1,000 growing at a rate you choose. The dot marks the moment it doubles. **Find the rate that doubles your money in 12 years.**",
                 x=[-5.6, 42], y=[-700, 8600], gridX=10, gridY=2000, xLabel="years", yLabel="dollars",
                 params=[{"name": "r", "label": "rate", "min": 1, "max": 12, "value": 3, "digits": 1}],
                 plots=[{"expr": "2000", "color": "mist", "dashed": True}, {"expr": "1000*(1+r/100)^x", "color": MINT, "domain": ["0", "42"]}],
                 points=[{"x": "ln(2)/ln(1+r/100)", "y": "2000", "color": AMBER, "guides": True}],
                 readouts=[{"label": "rate", "expr": "r", "digits": 1, "unit": "% a year"}, {"label": "doubles in", "expr": "ln(2)/ln(1+r/100)", "digits": 1, "unit": "years"}],
                 goal={"expr": "ln(2)/ln(1+r/100)", "equals": 12, "tolerance": 0.25, "text": "Double in 12 years"},
                 explain="At 6% a year, money doubles in about 12 years, just as the rule says: 72 ÷ 6 = 12.")
    rule = cloze("rule", "Growing by a percent each year means {{multiplying}} by the same number each year. That is {{exponential}} growth. Rule of 72: years to double ≈ 72 ÷ the {{rate}}.",
                 ["adding", "linear"], "Equal times, equal multiplying.")
    back = choice("answer", "\\$1,000 grows 7% a year. About how long until it's \\$2,000?", ["About 10 years", "About 14 years", "About 7 years"],
                  "72 ÷ 7 is about 10. The growth compounds, so it beats \\$70 a year.", ["That's adding a flat \\$70 a year, with no growth on the growth.", "7 is the rate. Divide 72 by it."], label="Back to the money", review=False)
    pool = [
        inp("p1", "\\$100 grows 10% a year. How much is there after 2 years?", 121, "100 → 110 → 121. The second year's 10% is \\$11.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 120, "feedback": "The second year's 10% is taken on \\$110, so it adds \\$11."}]),
        inp("p2", "Rule of 72: about how many years to double at 9% a year?", 8, "72 ÷ 9 = 8.", unit="years", pool=True, review=False),
        choice("p3", "A town of 10,000 people doubles every 20 years. How many people after 60 years?", ["80,000", "60,000", "30,000"], "Three doublings: 10,000 → 20,000 → 40,000 → 80,000.",
               ["Doubling three times multiplies by 8, not 6.", "That adds 10,000 each time instead of doubling."], pool=True, review=False),
        tf("p4", "Growing 7% a year adds the same number of dollars every year.", False, "Each year's 7% is taken on a bigger amount, so the dollars added keep growing.", pool=True, review=False),
        choice("p5", "Which of these grows exponentially?", ["A balance multiplied by 1.05 every year", "A balance that gains \\$50 every year", "A balance that never changes"],
               "The same multiplier every year is exponential growth.", ["The same amount added every year is a straight line.", "That's a flat line."], pool=True, review=False),
        inp("p6", "A city's water use grows 4% a year. By the rule of 72, in about how many years will it double?", 18, "72 ÷ 4 = 18.", unit="years", pool=True, review=False),
        choice("p7", "At 7% a year, money doubles about every 10 years. \\$5,000 left alone for 20 years becomes about…", ["\\$20,000", "\\$10,000", "\\$12,000"],
               "Two doublings: 5,000 → 10,000 → 20,000.", ["That's only one doubling. Twenty years is two.", "That adds a flat \\$350 a year. Compounding does far better."], pool=True, review=False),
    ]
    C.lesson("doubling", "How long does money take to double?", 9, "📈",
             "After this you can spot exponential growth, work out a few steps of it, and estimate a doubling time with the rule of 72.",
             [p, c, q1, q2, r, q3, s, q4, q5, grow, rule, back] + pool,
             cards=[("exponential-growth", "What makes growth exponential?", "The amount is **multiplied** by the same number in each equal step of time, like × 1.07 every year."),
                    ("rule-72", "What is the rule of 72?", "Years to double ≈ **72 ÷ the percent growth rate**. At 6% a year: about 12 years.")])


# ------------------------------------------------------------------ 5. exponential decay
def caffeine(C):
    p = Scene("cup", "A coffee at noon", "A clock line from noon to 10 pm. A coffee with 200 milligrams of caffeine at noon, and a question mark at bedtime.")
    p.chip("c", 96, 34, 148, 50, "200 mg at noon", "sand", 17)
    p.path("ln", "M40 150H300", "white", line=2.5)
    for i, (x, lab) in enumerate([(40, "noon"), (170, "5 pm"), (300, "10 pm")]):
        p.path("tk%d" % i, "M{} 142V158".format(x), "white", line=2.5)
        p.text("tl%d" % i, x, 180, lab, 14)
    p.text("q", 300, 128, "?", 22, "amber", o=0)
    p.text("r", 170, 226, "", 17)
    p.frame("A big coffee at noon puts about **200 mg** of caffeine into you. Your body clears it, but slowly.")
    p.frame("Bedtime is 10 pm. How much of that coffee is still in you? The answer isn't found by subtracting.", mg(show("q"), {"r": {"text": "how much is left at bedtime?"}}))

    K = .7
    hl = Scene("half", "Half, then half again", "Four bars: 200 milligrams at noon, 100 at 5 pm, 50 at 10 pm and 25 at 3 am. Each bar is half the one before.")
    hl.path("gr", "M30 196H310", "white", line=2.5)
    for i, (mg_, lab) in enumerate([(200, "noon"), (100, "5 pm"), (50, "10 pm"), (25, "3 am")]):
        x, o = 48 + i * 68, (None if i == 0 else 0)
        hl.rect("b%d" % i, x, 196 - mg_ * K, 44, mg_ * K, "mint", r=5, o=o)
        hl.text("v%d" % i, x + 22, 196 - mg_ * K - 9, "%d mg" % mg_, 14, o=o)
        hl.text("t%d" % i, x + 22, 218, lab, 14, o=o)
    hl.text("r", 204, 44, "", 16, "amber")
    hl.frame("Caffeine has a **half-life** of about 5 hours in a typical adult: every 5 hours, half of what's left is gone.",
             ask="Is it 5 hours for everyone?", more="No. Five hours is an average. It runs from under 2 hours to more than 9, and things such as pregnancy or smoking shift it.")
    hl.frame("Noon: 200 mg. 5 pm: 100 mg. 10 pm: **50 mg**, a quarter of the coffee, still in you at bedtime.", show("b1", "v1", "t1", "b2", "v2", "t2"))
    hl.frame("It never drops by a fixed amount. Each half-life **multiplies** what's left by ½. That's exponential growth run backward: **exponential decay**.",
             mg(show("b3", "v3", "t3"), {"r": {"text": "× ½ every 5 hours"}}))

    q1 = inp("two-lives", "A medicine has a half-life of 5 hours. You take {=a} mg. How much is left after 10 hours?", "=a/4", "After 5 hours: {=a/2} mg. After 10 hours, half of that: {=a/4} mg.", vars={"a": [80, 200, 400]}, unit="mg",
             mistakes=[{"answer": 0, "feedback": "It doesn't lose the same amount twice. Half goes, then half of what's left."}, {"answer": "=a/2", "feedback": "That's after one half-life. Ten hours is two."}])
    q2 = choice("three-lives", "After 3 half-lives, what fraction of the starting amount is left?", [F(1, 8), F(1, 6), F(1, 3)],
                "Half, then half of that, then half again: ½ × ½ × ½ = " + F(1, 8) + ".", ["Halving three times multiplies the bottom number: 2 × 2 × 2, not 2 + 2 + 2.", "A third would be one step of dividing by 3. Each half-life divides by 2."])

    dec = lambda x: 200 * .5 ** (x / 5)
    c = Scene("curve", "A curve that never quite lands", "A graph of caffeine against hours. It falls steeply from 200, halving every 5 hours, and flattens toward zero without reaching it.")
    X, Y = c.axes("a", (0, 25), (0, 200), range(0, 26, 5), range(0, 201, 50), xname="hours since the coffee", yname="mg of caffeine")
    c.path("ln", ln(X, Y, 0, 10, lambda x: 200 - 20 * x), "sky", line=3, o=0)
    c.text("lnt", X(8.4), Y(118), "losing 20 mg an hour", 13, "sky", anchor="start", o=0)
    c.path("cv", curve(X, Y, dec, 0, 25), "mint", line=3.5, o=0)
    for i in range(5): c.ball("d%d" % i, X(5 * i), Y(dec(5 * i)), 6.5, "mint")
    c.path("qg", guide(X, Y, 15, 25), "amber", line=2, o=0)
    c.frame("Plot it. A steep drop at first, then slower and slower.")
    c.frame("Join the points. Every 5 hours along, the height halves. The curve creeps closer and closer to zero but never touches it.", show("cv"))
    c.frame("Compare a straight line. Losing a steady 20 mg an hour, you'd be clear by 10 pm. Decay doesn't work like that: the less there is, the less you lose.", show("ln", "lnt"))

    q3 = choice("read", "Use the graph. About how much caffeine is left after 15 hours?", ["25 mg", "50 mg", "0 mg"], "Three half-lives: 200 → 100 → 50 → 25.",
                ["50 mg is the level after 10 hours.", "The curve gets close to zero but doesn't reach it."], pic=pic("curve", 1), after=show("qg"))

    f = Scene("factor", "The multiplier is below 1", "Growth multiplies by more than 1 each step. Decay multiplies by less than 1. A 20,000 dollar car that loses 20 percent a year is worth 16,000, then 12,800.")
    f.chip("g", 28, 26, 134, 50, "growth: × 1.07", "mint", 16)
    f.chip("d", 178, 26, 134, 50, "decay: × 0.5", "coral", 16)
    car = f.eqlines("l", 116, 128, [("new", "$20,000"), ("1 year", "$16,000"), ("2 years", "$12,800")], size=19, gap=36, shown=0, sign="→")
    note(f, "s1", 236, 150, "× 0.8", o=0, color="amber")
    note(f, "s2", 236, 186, "× 0.8", o=0, color="amber")
    f.frame("Growth multiplies by a number **above 1** each step: × 1.07. Decay multiplies by a number **below 1**: × 0.5 for every half-life.")
    f.frame("A car that loses 20% of its value a year keeps 80% of it: multiply by **0.8** each year. \\$20,000 becomes \\$16,000, then \\$12,800.", show(car, "s1", "s2"))

    q4 = inp("car", "A \\$10,000 car loses 10% of its value every year. What is it worth after 2 years?", 8100, "It keeps 90% each year: 10,000 → 9,000 → 8,100.", unit="dollars",
             mistakes=[{"answer": 8000, "feedback": "That takes off \\$1,000 twice. The second year's 10% is taken on \\$9,000."}])
    q5 = choice("which", "Which multiplier means decay?", ["× 0.9", "× 1.1", "× 1"], "Below 1, so each step leaves less than before.", ["Above 1: that's growth.", "Multiplying by 1 changes nothing."], review=False)
    late = graph("late", "Here is the coffee, hour by hour. Drag the dot along the curve. **How long until only 25 mg is left?**",
                 x=[-2.4, 31.5], y=[-24, 216], gridX=5, gridY=50, xLabel="hours", yLabel="mg",
                 params=[{"name": "t", "label": "hours", "min": 0, "max": 30, "value": 2}],
                 plots=[{"name": "c", "expr": "200*0.5^(x/5)", "color": MINT, "domain": ["0", "31.5"]}],
                 points=[{"x": "t", "y": "c(t)", "color": AMBER, "drag": "t", "guides": True}],
                 readouts=[{"label": "caffeine left", "expr": "c(t)", "digits": 0, "unit": "mg"}],
                 goal={"expr": "c(t)", "equals": 25, "tolerance": 0.6, "text": "Find the moment 25 mg is left"},
                 explain="15 hours: three half-lives. 200 → 100 → 50 → 25. A noon coffee is still at 25 mg at 3 in the morning.")
    rule = cloze("rule", "A half-life is the time it takes for {{half}} of what's left to go. After two half-lives a {{quarter}} is left. Shrinking by the same multiplier each step is exponential {{decay}}.",
                 ["all", "growth"], "Half, then half of the half.")
    back = choice("answer", "200 mg of caffeine at noon, with a 5-hour half-life. How much is left at 10 pm?", ["50 mg", "0 mg", "100 mg"],
                  "Ten hours is two half-lives: 200 → 100 → 50.", ["It halves twice. It doesn't lose 100 mg twice.", "That's 5 pm, after one half-life."], label="Back to the coffee", review=False)
    pool = [
        inp("p1", "A 400 mg dose has a half-life of 6 hours. How much is left after 12 hours?", 100, "Two half-lives: 400 → 200 → 100.", unit="mg", pool=True, review=False),
        choice("p2", "After 4 half-lives, what fraction is left?", [F(1, 16), F(1, 8), F(1, 4)], "2 × 2 × 2 × 2 = 16 on the bottom.", ["That's after three half-lives.", "That's after two half-lives."], pool=True, review=False),
        inp("p3", "A \\$1,000 phone loses half its value every 2 years. What is it worth after 6 years?", 125, "Three halvings: 1,000 → 500 → 250 → 125.", unit="dollars", pool=True, review=False),
        tf("p4", "With a 5-hour half-life, all of it is gone after 10 hours.", False, "After 10 hours a quarter is still there: half, then half of that.", pool=True, review=False),
        choice("p5", "After treatment, the algae in a pond is multiplied by 0.5 every week. That is…", ["exponential decay", "exponential growth", "a straight-line drop"],
               "The same multiplier, below 1, every week.", ["Growth needs a multiplier above 1.", "A straight-line drop loses the same amount each week, not the same fraction."], pool=True, review=False),
        inp("p6", "A hot drink starts 80 degrees warmer than the room, and that gap halves every 10 minutes. How many degrees warmer than the room is it after 30 minutes?", 10,
            "Three halvings: 80 → 40 → 20 → 10.", unit="degrees", pool=True, review=False),
        choice("p7", "Carbon-14 has a half-life of about 5,700 years. A bone has a quarter of the carbon-14 it started with. About how old is it?", ["About 11,400 years", "About 5,700 years", "About 22,800 years"],
               "A quarter left means two half-lives: 2 × 5,700.", ["One half-life would leave a half.", "Four half-lives would leave a sixteenth."], pool=True, review=False),
    ]
    C.lesson("caffeine", "When does the coffee wear off?", 9, "☕",
             "After this you can work with a half-life, read a decay curve, and tell growth from decay by the multiplier.",
             [p, hl, q1, q2, c, q3, f, q4, q5, late, rule, back] + pool,
             cards=[("half-life", "What is a half-life?", "The time for **half of what's left** to go. After two half-lives a quarter remains; after three, an eighth."),
                    ("decay-multiplier", "How can you tell growth from decay by the multiplier?", "A multiplier **above 1** is growth (× 1.07). **Below 1** is decay (× 0.5, × 0.9).")])


# ------------------------------------------------------------------ 6. logarithms
def louder(C):
    p = Scene("sounds", "Two sounds", "Two cards: talking, about 60 decibels, and a rock concert, about 110 decibels.")
    for i, (name, db, col) in enumerate([("talking", "about 60 dB", "sky"), ("rock concert", "about 110 dB", "mint")]):
        x = 28 + i * 152
        p.rect("c%d" % i, x, 44, 132, 88, col, r=14)
        p.text("n%d" % i, x + 66, 82, name, 18, "ink")
        p.text("d%d" % i, x + 66, 112, db, 16, "ink")
    p.text("r", 170, 190, "", 18)
    p.text("r2", 170, 222, "", 16, "amber")
    p.frame("Talking is about **60 decibels**. A rock concert is about **110**. So the concert is a bit under twice as loud?", {"r": {"text": "110 is not quite twice 60…"}})
    p.frame("Not even close. The concert's sound carries about **100,000 times** the energy. Decibels aren't counting the amount. They count something else.",
            {"r": {"text": "the concert: × 100,000"}, "r2": {"text": "what are decibels counting?"}})

    c = Scene("count", "Counting the multiplying", "A table: 10 has logarithm 1, 100 has 2, 1,000 has 3 and 1,000,000 has 6. The logarithm counts how many tens were multiplied.")
    c.rich("h", 170, 40, "1,000 = 10 × 10 × 10 = 10^3", 19)
    c.text("hd", 170, 84, "number → its log", 14, "mint", o=0)
    rows = c.eqlines("l", 176, 118, [("10", "1"), ("100", "2"), ("1,000", "3"), ("1,000,000", "6")], size=19, gap=34, shown=0, sign="→")
    c.frame("Some things range so widely that plain numbers stop being useful. So instead of the number, count **how many times you multiplied by 10** to reach it.")
    c.frame("1,000 is 10 × 10 × 10: three tens. That count is the **logarithm**: log 1,000 = 3. A million is six tens: log 1,000,000 = 6.", show("hd", rows))
    c.frame("A logarithm is an exponent, found backward. " + P(10, 3) + " = 1,000 asks “what do three tens make?” log 1,000 = 3 asks “how many tens make 1,000?”")

    q1 = inp("log1", "What is log 10,000? Count the tens that multiply to make it.", 4, "10 × 10 × 10 × 10 = 10,000: four tens.", mistakes=[{"answer": 5, "feedback": "Count the zeros: 10,000 has four, so it's four tens multiplied."}])
    q2 = inp("unlog", "log x = 3. What is x?", 1000, "Three tens multiplied: 10 × 10 × 10 = 1,000.", mistakes=[{"answer": 30, "feedback": "The log counts tens **multiplied**, not added: 10 × 10 × 10."}])

    d = Scene("decibels", "Decibels count tens", "A scale from 60 to 110 decibels in steps of 10. Each step multiplies the sound's intensity by 10, five steps in all.")
    X = d.numline("n", 60, 110, x0=40, x1=300, y=150, step=10, size=14, zero=False, fmt=lambda v: str(int(v)))
    hops = []
    for i in range(5):
        hops.append(d.path("h%d" % i, hop(X(60 + 10 * i), X(70 + 10 * i), 138, 22), "amber", line=2.5, o=(None if i == 0 else 0)))
        hops.append(d.text("x%d" % i, X(65 + 10 * i), 86, "× 10", 13, "amber", o=(None if i == 0 else 0)))
    d.text("u", 170, 206, "decibels", 13, "mint")
    d.text("r", 170, 40, "+10 dB = × 10", 20)
    d.text("r2", 170, 240, "", 15, "mint")
    d.frame("Decibels work this way. Every **+10 decibels** means the sound's intensity, the energy it carries, has been multiplied by **10**.")
    d.frame("From 60 to 110 is five steps of ten. So the concert's intensity is 10 × 10 × 10 × 10 × 10 = **100,000** times that of talking.", mg(show(hops), {"r": {"text": "five steps: × 100,000"}}))
    d.frame("Your ears squash the scale too. As a rule of thumb, each +10 dB sounds about **twice** as loud. So the concert sounds roughly 32 times as loud, on 100,000 times the energy.",
            {"r2": {"text": "to the ear: about 32 times as loud"}})

    q3 = choice("vacuum", "A vacuum cleaner is about 70 dB and a quiet library about 40 dB. How many times as intense is the vacuum's sound?", ["1,000 times", "30 times", "3 times"],
                "30 dB is three steps of ten: 10 × 10 × 10 = 1,000.", ["The 30 is three steps of **× 10**, not a multiplier itself.", "Three steps, each multiplying by 10."])
    q4 = inp("hundred", "A sound's intensity is multiplied by 100. By how many decibels does its level rise?", 20, "100 is two tens multiplied, and each ten is +10 dB.", unit="dB",
             mistakes=[{"answer": 100, "feedback": "Decibels count the tens. 100 = 10 × 10, so two steps of 10 dB."}, {"answer": 2, "feedback": "Two tens, and each one is worth 10 dB."}])

    s = Scene("scales", "Other scales that count tens", "Three facts: one step up in earthquake magnitude is ten times the shaking; one step down in pH is ten times as acidic; and the log of 100 times 1,000 is 2 plus 3.")
    s.chip("e", 28, 22, 284, 46, "earthquakes: +1 magnitude = × 10 shaking", "sand", 14)
    s.chip("a", 28, 82, 284, 46, "acids: −1 on the pH scale = × 10 acidity", "sand", 14, o=0)
    s.text("m", 170, 180, "", 19)
    s.text("m2", 170, 216, "", 15, "amber")
    s.frame("Earthquake magnitudes count tens as well. Each whole number up is 10 times the ground shaking, so a magnitude 7 shakes 100 times as hard as a 5.")
    s.frame("So does the pH scale for acids: each step down is 10 times as acidic. Any time a scale has to cover a huge range, logarithms are behind it.", show("a", "at"))
    s.frame("Logarithms turn multiplying into adding. 100 × 1,000 is two tens times three tens: five tens. So log (100 × 1,000) = 2 + 3 = 5.",
            {"m": {"text": "log (100 × 1,000) = 2 + 3 = 5"}, "m2": {"text": "multiply the numbers, add the logs"}})

    q5 = choice("quake", "How does the ground shaking of a magnitude 6 earthquake compare with a magnitude 4?", ["100 times as hard", "2 times as hard", "20 times as hard"],
                "Two steps up, each one × 10: 10 × 10 = 100.", ["Each step multiplies by 10. It doesn't add 1.", "Two steps of × 10 multiply together: 10 × 10."], review=False)
    q6 = inp("add", "log 100 = 2 and log 1,000 = 3. What is log (100 × 1,000)?", 5, "Multiplying the numbers adds their logs: 2 + 3 = 5. And 100 × 1,000 = 100,000, which is five tens.",
             mistakes=[{"answer": 6, "feedback": "Add the logs, don't multiply them: 2 + 3."}])
    pow2 = graph("pow2", "Logs can count any multiplier, not only tens. This is y = " + P(2, "x") + ": doubling, x times. **Slide x until the height is 32.** The x you land on is the number of doublings that make 32.",
                 x=[-0.55, 6.6], y=[-7, 70], gridX=1, gridY=16,
                 params=[{"name": "k", "label": "x", "min": 0, "max": 6, "value": 1}],
                 plots=[{"name": "p", "expr": "2^x", "color": MINT, "domain": ["0", "6.15"]}],
                 points=[{"x": "k", "y": "p(k)", "color": AMBER, "drag": "k", "guides": True}],
                 readouts=[{"label": "height", "expr": "p(k)", "digits": 1}],
                 goal={"expr": "p(k)", "equals": 32, "tolerance": 0.4, "text": "Reach a height of 32"},
                 explain="Five doublings: 2 × 2 × 2 × 2 × 2 = 32. In log language, $\\log_2 32 = 5$: the log “to base 2” counts doublings.")
    rule = cloze("rule", "A logarithm is an {{exponent}}: log 1,000 = 3 because 10³ = 1,000. On a scale like decibels, each equal step up means {{multiplying}} by the same amount. Logs turn multiplying into {{adding}}.",
                 ["base", "dividing"], "Count the tens instead of writing the number.")
    back = choice("answer", "A concert at 110 dB, talking at 60 dB. How many times as intense is the concert's sound?", ["100,000 times", "50 times", "About twice"],
                  "50 dB is five steps of ten: 10 × 10 × 10 × 10 × 10.", ["50 is the gap in decibels. Each 10 of it multiplies the intensity by 10.", "Decibels count tens, so the numbers themselves can't be compared like that."],
                  label="Back to the concert", review=False)
    pool = [
        inp("p1", "What is log 1,000,000?", 6, "A million is six tens multiplied together.", pool=True, review=False),
        inp("p2", "log x = 2. What is x?", 100, "Two tens multiplied: 10 × 10.", pool=True, review=False, mistakes=[{"answer": 20, "feedback": "Multiply the tens, don't add them: 10 × 10."}]),
        choice("p3", "A sound's level rises by 30 dB. Its intensity has been multiplied by…", ["1,000", "30", "300"], "Three steps of ten: 10 × 10 × 10.", ["30 is the gap in decibels, not the multiplier.", "Three tens multiplied, not 3 × 100."], pool=True, review=False),
        tf("p4", "A 20 dB sound has twice the intensity of a 10 dB sound.", False, "+10 dB means 10 times the intensity, not twice.", pool=True, review=False),
        choice("p5", "How does the ground shaking of a magnitude 8 earthquake compare with a magnitude 5?", ["1,000 times as hard", "3 times as hard", "30 times as hard"], "Three steps up: 10 × 10 × 10.",
               ["Each step multiplies by 10.", "Three steps of × 10 multiply together."], pool=True, review=False),
        inp("p6", "2 × 2 × 2 × 2 = 16. How many doublings does it take to reach 16? (That number is $\\log_2 16$.)", 4, "Four 2s multiplied make 16.", pool=True, review=False),
        choice("p7", "Why are loudness, earthquakes and acidity all measured on log scales?", ["Their values span a huge range, and counting tens keeps the numbers small", "They can't be measured exactly", "They only come in whole numbers"],
               "From the faintest sound to a painful one is a factor of trillions. On a log scale that's 0 to about 130.", ["They can be measured well. The range is the issue.", "Magnitudes and decibels have decimals too."], pool=True, review=False),
    ]
    C.lesson("louder", "What does “ten times louder” mean?", 9, "🔊",
             "After this you can say what a logarithm is, work out simple ones, and read scales such as decibels that count in tens.",
             [p, c, q1, q2, d, q3, q4, s, q5, q6, pow2, rule, back] + pool,
             cards=[("logarithm", "What is log 1,000, and why?", "**3**, because 10³ = 1,000. A logarithm is the exponent: how many tens multiply to make the number."),
                    ("decibel-step", "What does +10 decibels mean?", "The sound's intensity is **10 times** as great. +20 dB is × 100. It sounds roughly twice as loud for each +10.")])


# ------------------------------------------------------------------ 7. sequences
def penny(C):
    p = Scene("offer", "Pick one", "Two cards: one million dollars today, or one cent on day 1 that doubles every day until day 30.")
    for i, (l1, l2, col) in enumerate([("$1,000,000", "today", "sand"), ("1¢ on day 1", "doubling to day 30", "mint")]):
        x = 28 + i * 152
        p.rect("c%d" % i, x, 50, 132, 96, col, r=14)
        p.text("a%d" % i, x + 66, 92, l1, 18, "ink")
        p.text("b%d" % i, x + 66, 122, l2, 13, "ink")
    p.text("r", 170, 204, "", 18)
    p.frame("Pick one. **\\$1 million** today, or a single **penny** on day 1 that doubles every day until day 30.")
    p.frame("Most people grab the million. Should they? To find out, you need to know how a doubling list grows.", {"r": {"text": "which is worth more?"}})

    t = Scene("kinds", "Two ways a list can grow", "Two lists. 5, 8, 11, 14 adds 3 each step: arithmetic. 1, 2, 4, 8, 16 doubles each step: geometric.")
    xs = [56, 116, 176, 236, 296]
    for i, v in enumerate(("5", "8", "11", "14")):
        t.text("a%d" % i, xs[i], 82, v, 22)
        if i: t.text("ap%d" % i, (xs[i - 1] + xs[i]) / 2, 54, "+3", 13, "sky")
    t.text("an", 28, 116, "arithmetic: add the same amount", 13, "sky", anchor="start")
    geo = []
    for i, v in enumerate(("1", "2", "4", "8", "16")):
        geo.append(t.text("g%d" % i, xs[i], 186, v, 22, o=0))
        if i: geo.append(t.text("gp%d" % i, (xs[i - 1] + xs[i]) / 2, 158, "× 2", 13, "mint", o=0))
    geo.append(t.text("gn", 28, 220, "geometric: multiply by the same amount", 13, "mint", anchor="start", o=0))
    t.frame("A list of numbers that follows a rule is a **sequence**. Add the same amount each step, as in 5, 8, 11, 14, and it's an **arithmetic** sequence.")
    t.frame("Multiply by the same amount each step, as in 1, 2, 4, 8, 16, and it's a **geometric** sequence.", show(geo))
    t.frame("An arithmetic sequence is a straight line taken one step at a time. To jump to its 10th term, start at 5 and add nine 3s: 5 + 27 = **32**.")
    t.frame("A geometric sequence is an exponential curve taken one step at a time. It's the same race as before: adding against multiplying.")

    q1 = choice("which", "Which of these is a geometric sequence?", ["3, 6, 12, 24", "3, 6, 9, 12", "3, 5, 8, 12"], "Each term is the one before times 2.",
                ["That adds 3 each time: arithmetic.", "The steps are +2, +3, +4: neither kind."])
    q2 = inp("next-a", "An arithmetic sequence starts 7, 11, 15. What comes next?", 19, "It adds 4 each step: 15 + 4 = 19.", review=False)
    q3 = inp("next-g", "A geometric sequence starts 2, 6, 18. What comes next?", 54, "It multiplies by 3 each step: 18 × 3 = 54.", mistakes=[{"answer": 30, "feedback": "That adds 12. This one multiplies: each term is 3 times the one before."}])
    q4 = inp("tenth", "An arithmetic sequence starts at 4 and adds 5 each step: 4, 9, 14, … What is its 10th term?", 49, "Start at 4 and add nine 5s: 4 + 45 = 49.",
             mistakes=[{"answer": 54, "feedback": "The 10th term is nine steps from the first, not ten: 4 + 9 × 5."}])

    n = Scene("pennies", "The penny, day by day", "The penny's value: 1 cent on day 1, about 10 dollars on day 11, about 10,000 dollars on day 21 and over 5 million dollars on day 30.")
    first = n.eqlines("l", 96, 44, [("day 1", "1¢"), ("day 2", "2¢"), ("day 3", "4¢")], size=18, gap=30, shown=3, sign="→")
    big = n.eqlines("m", 96, 150, [("day 11", "2^10 ¢ ≈ $10"), ("day 21", "2^20 ¢ ≈ $10,000"), ("day 30", "2^29 ¢ ≈ $5 million")], size=18, gap=34, shown=0, sign="→")
    n.frame("The penny: 1 cent, 2 cents, 4 cents. Each day is one more doubling, so day 11 has had ten doublings: " + P(2, 10) + " cents.")
    n.frame("From the paper-folding lesson, " + P(2, 10) + " is about a **thousand**. So day 11 is about 1,000 cents: \\$10. Not impressive yet.", show(big[0]))
    n.frame("Ten more doublings multiply by a thousand again. Day 21: about a million cents, **\\$10,000**.", show(big[1]))
    n.frame("Day 31 would be a billion cents, \\$10 million. Day 30 is half of that: over **\\$5 million**. Take the penny.", show(big[2]))

    q5 = inp("day6", "The penny sequence runs 1, 2, 4, 8, … cents. How many cents on day 6?", 32, "Day 5 is 16, and day 6 doubles it: 32.", unit="cents", mistakes=[{"answer": 12, "feedback": "It doubles each day. It doesn't add 2."}])
    q6 = choice("day11", P(2, 10) + " is about 1,000. On day 11 the penny is worth " + P(2, 10) + " cents. About how much is that?", ["About \\$10", "About \\$1,000", "About 20 cents"],
                "About 1,000 cents, and 100 cents make a dollar.", ["1,000 is the number of cents, not dollars.", "That's 2 × 10. " + P(2, 10) + " means ten 2s multiplied together."])
    day = graph("day", "Here is the penny for its first 12 days. Step the day along. **Find the day it first passes \\$10: 1,024 cents.**",
                x=[-0.9, 13], y=[-170, 2300], gridX=1, gridY=500, xLabel="day", yLabel="cents",
                params=[{"name": "n", "label": "day", "min": 1, "max": 12, "value": 3, "step": 1, "digits": 0}],
                plots=[{"name": "c", "expr": "2^(x-1)", "color": MINT, "domain": ["1", "12.2"]}],
                points=[{"x": "n", "y": "c(n)", "color": AMBER, "drag": "n", "guides": True}],
                readouts=[{"label": "worth", "expr": "c(n)", "digits": 0, "unit": "cents"}],
                goal={"expr": "c(n)", "equals": 1024, "tolerance": 1, "text": "Reach 1,024 cents"},
                explain="Day 11. For ten days the curve hugs the floor, then it takes off. Each day is worth more than all the days before it added together.")
    rule = cloze("rule", "A sequence that adds the same amount each step is {{arithmetic}}. One that multiplies by the same amount is {{geometric}}. Given enough steps, multiplying always beats {{adding}}.",
                 ["quadratic", "dividing"], "Lines add. Exponentials multiply.")
    back = choice("answer", "\\$1 million today, or a penny on day 1 that doubles every day until day 30?", ["The penny: day 30 alone is worth over \\$5 million", "The million: the penny only reaches about \\$10,000", "They come out about the same"],
                  "Day 30 is " + P(2, 29) + " cents: half a billion cents, more than \\$5 million.", ["\\$10,000 is day 21. Nine more doublings follow.", "The penny ends up more than five times ahead."], label="Back to the offer", review=False)
    pool = [
        inp("p1", "An arithmetic sequence starts 4, 9, 14, 19. What comes next?", 24, "It adds 5 each step.", pool=True, review=False),
        inp("p2", "A geometric sequence starts 5, 10, 20, 40. What comes next?", 80, "It doubles each step.", pool=True, review=False),
        choice("p3", "A sequence starts at 10 and adds 4 each step. What is its 6th term?", ["30", "34", "24"], "Start at 10 and add five 4s: 10 + 20 = 30.",
               ["That adds six 4s. The 6th term is five steps from the first.", "That's 6 × 4. Start from 10 and add five 4s."], pool=True, review=False),
        tf("p4", "1, 3, 9, 27 is an arithmetic sequence.", False, "It multiplies by 3 each step, so it's geometric.", pool=True, review=False),
        choice("p5", "A rumor: each hour, everyone who knows it tells two new people. The number who know goes 1, 3, 9, 27. What kind of sequence is that?", ["Geometric", "Arithmetic", "Neither"],
               "Each term is 3 times the one before.", ["Arithmetic would add the same amount each hour.", "There's a steady rule: × 3."], pool=True, review=False),
        choice("p6", P(2, 10) + " is about a thousand. About how big is " + P(2, 20) + "?", ["About a million", "About two thousand", "About twenty thousand"], "Ten more doublings multiply by about a thousand again: 1,000 × 1,000.",
               ["Twenty doublings, not two thousands added.", "The exponents add, so the thousands multiply."], pool=True, review=False),
        choice("p7", "On a \\$40,000 salary you can have a raise of \\$2,000 every year, or a raise of 5% every year. Over a long career, which pays more?", ["The 5% raises", "The \\$2,000 raises", "They stay equal"],
               "The first raises match, 5% of 40,000 being 2,000. After that each 5% is taken on a bigger salary, and multiplying pulls ahead of adding.",
               ["They match in year one, but the percent raises keep growing.", "Only the first year matches."], pool=True, review=False),
    ]
    C.lesson("penny", "A million dollars, or a penny that doubles?", 9, "🪙",
             "After this you can tell arithmetic from geometric sequences, find later terms, and estimate big powers of 2.",
             [p, t, q1, q2, q3, q4, n, q5, q6, day, rule, back] + pool,
             cards=[("arith-geo", "What's the difference between an arithmetic and a geometric sequence?", "Arithmetic **adds** the same amount each step (5, 8, 11…). Geometric **multiplies** by the same amount (1, 2, 4, 8…)."),
                    ("ten-doublings", "Roughly how big are " + P(2, 10) + ", " + P(2, 20) + " and " + P(2, 30) + "?", "About a **thousand**, a **million** and a **billion**. Every ten doublings multiplies by about 1,000.")])


# ------------------------------------------------------------------ 8. mixed review
def curves_mix(C):
    p = Scene("festival", "A festival weekend", "A stage with a banner.")
    p.path("gr", "M16 196H324", "white", line=2.5)
    p.rect("st", 70, 150, 200, 46, "slate", r=6)
    p.path("pl", "M92 150V70M248 150V70", "white", line=3)
    p.rect("bn", 84, 56, 172, 34, "lav", r=8)
    p.text("bt", 170, 79, "summer festival", 15, "ink")
    for i, x in enumerate((130, 170, 210)): p.ball("l%d" % i, x, 112, 7, ("amber", "mint", "sky")[i])
    p.text("r", 170, 236, "one weekend, eight sums", 15)
    p.frame("A music festival: parking, ticket prices, fireworks, a growing crowd online, an energy drink and a very loud stage.")
    p.frame("Every question uses this unit: functions, parabolas, growth, decay, logarithms and sequences.")
    qs = [
        inp("parking", "Parking costs f(h) = 5 + 2h dollars for h hours. What is f(6)?", 17, "Put 6 in place of h: 5 + 2 × 6 = 17.", unit="dollars", review=False),
        inp("price", "At a ticket price of x dollars, the festival takes in x(40 − x) thousand dollars. Which price brings in the most?", 20,
            "x(40 − x) is zero at x = 0 and x = 40. The most is halfway between: \\$20.", unit="dollars", mistakes=[{"answer": 40, "feedback": "At \\$40 the takings are zero. The top is halfway."}]),
        choice("firework", "A firework shell's height is h = 16t(5 − t) feet. If it failed to burst, when would it be highest?", ["At 2.5 seconds", "At 5 seconds", "At 16 seconds"],
               "It's at zero at t = 0 and t = 5, so the top is halfway: 2.5 seconds.", ["At 5 seconds it's back on the ground.", "16 is a multiplier in the formula, not a time."]),
        inp("followers", "The festival's page has 500 followers, and the number doubles every 3 days. How many after 9 days?", 4000, "Three doublings: 500 → 1,000 → 2,000 → 4,000.",
            mistakes=[{"answer": 1500, "feedback": "It doubles each time. It doesn't add 500."}, {"answer": 3000, "feedback": "Three doublings multiply by 8, not by 6."}]),
        inp("drink", "An energy drink at 2 pm has 160 mg of caffeine, with a half-life of 5 hours. How much is left at midnight?", 40, "Ten hours is two half-lives: 160 → 80 → 40.", unit="mg",
            mistakes=[{"answer": 80, "feedback": "That's 7 pm, after one half-life. Midnight is two."}]),
        choice("stage", "The main stage is about 110 dB and the food court about 80 dB. How many times as intense is the sound at the stage?", ["1,000 times", "30 times", "3 times"],
               "30 dB is three steps of ten: 10 × 10 × 10.", ["30 is the gap in decibels. Each 10 of it multiplies by 10.", "Three steps, each multiplying by 10."]),
        inp("seats", "The seating has 20 seats in row 1 and 4 more in each row behind. How many seats are in row 10?", 56, "Start at 20 and add nine 4s: 20 + 36 = 56.", unit="seats",
            mistakes=[{"answer": 60, "feedback": "Row 10 is nine steps from row 1, not ten: 20 + 9 × 4."}]),
        inp("tickets", "Ticket prices have been rising 8% a year. By the rule of 72, in about how many years do they double?", 9, "72 ÷ 8 = 9.", unit="years", review=False),
    ]
    pool = [
        inp("p1", "g(x) = x² − 1. What is g(4)?", 15, "4 × 4 − 1 = 15.", pool=True, review=False),
        inp("p2", "A parabola is at zero when x = 1 and when x = 7. At what x is its vertex?", 4, "Halfway between: (1 + 7) ÷ 2 = 4.", pool=True, review=False),
        inp("p3", "\\$400 grows 50% a year. How much is there after 2 years?", 900, "400 → 600 → 900. The second year's 50% is taken on \\$600.", unit="dollars", pool=True, review=False),
        choice("p4", "After 2 half-lives, what fraction is left?", [F(1, 4), F(1, 2), "None"], "Half, then half of that.", ["That's after one half-life.", "A quarter is still there."], pool=True, review=False),
        inp("p5", "What is log 100,000?", 5, "Five tens multiplied together.", pool=True, review=False),
        tf("p6", "2, 4, 8, 16 is a geometric sequence.", True, "Each term is the one before times 2.", pool=True, review=False),
        choice("p7", "Which grows fastest in the long run?", ["An amount multiplied by 1.1 each year", "An amount that gains \\$1,000 each year", "An amount that gains \\$5,000 each year"],
               "Given enough time, multiplying overtakes any steady adding.", ["Steady adding is a straight line. An exponential curve eventually passes it.", "Even a steep straight line is passed by an exponential in the end."], pool=True, review=False),
    ]
    C.lesson("curves-mix", "A festival weekend", 7, "🎪",
             "A mixed review. After this you can use functions, parabolas, growth, decay, logarithms and sequences on one weekend.", [p] + qs + pool)


def build(C):
    C.unit("curves", "Curves", "Functions that bend: parabolas, growth and decay, logarithms and sequences, and what each one is good for.")
    for f in (braking, ball, fence, doubling, caffeine, louder, penny, curves_mix):
        f(C)
