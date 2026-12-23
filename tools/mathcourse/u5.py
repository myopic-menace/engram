"""Unit 5 · Straight lines: coordinates, slope, y = mx + b, falling lines, and where two lines cross."""
from kit import *

# graph colours that match the pictures (mint = the line we follow, sky = a second line, amber = what to notice)
MINT, SKY, AMBER = "#9FE9DC", "#A9D8F5", "#FFD98F"


def ln(X, Y, a, b, f):
    """A straight stroke of y = f(x) from x = a to x = b."""
    return seg((X(a), Y(f(a))), (X(b), Y(f(b))))


def guide(X, Y, x, y):
    """Up from the x-axis to a point, then across to the y-axis."""
    return "M{} {}V{}H{}".format(f1(X(x)), f1(Y(0)), f1(Y(y)), f1(X(0)))


def note(sc, id, x, y, text, o=None, color="mint", size=13, anchor="start"):
    return sc.text(id, x, y, text, size, color, anchor=anchor, o=o)


def small(alt, n=10, every=2):
    """A square grid from 0 to n, for a question's own picture. Returns the scene and X, Y."""
    sc = Scene("pic", "", alt)
    X, Y = sc.axes("a", (0, n), (0, n), range(n + 1), range(n + 1), x0=84, x1=276, y0=222, y1=30,
                   xl=range(0, n + 1, every), yl=range(0, n + 1, every))
    sc.text("xn", 294, 227, "x", 15, "mint")
    sc.text("yn", 84, 17, "y", 15, "mint")
    return sc, X, Y


def walk(sc, X, Y, x, y, across=True):
    """Hidden until asked for: the path to a point, across then up, with its two lengths. Returns the ids."""
    sc.path("wk", "M{} {}H{}V{}".format(f1(X(0)), f1(Y(0)), f1(X(x)), f1(Y(y))), "amber", line=3, o=0)
    sc.text("wa", X(x / 2), Y(0) - 9, "%d across" % x, 13, "amber", o=0)
    sc.text("wu", X(x) + 9, Y(y / 2) + 5, "%d up" % y, 13, "amber", anchor="start", o=0)
    return ["wk", "wa", "wu"]


PLUMBER = lambda h: 50 + 40 * h


def plumber_plane(sc):
    """Hours across (0 to 6), dollars up (0 to 300): the plumber's prices."""
    return sc.axes("a", (0, 6), (0, 300), range(7), range(0, 301, 50), xname="hours", yname="cost in dollars")


# ------------------------------------------------------------------ 1. a formula as a picture
def formula_picture(C):
    p = Scene("list", "A list of prices", "Four jobs and their prices: 1 hour is 90 dollars, 2 hours 130, 3 hours 170 and 4 hours 210.")
    p.eqlines("l", 158, 54, [("1 hour", "$90"), ("2 hours", "$130"), ("3 hours", "$170"), ("4 hours", "$210")], size=20, gap=37, shown=4, sign="→")
    p.text("r", 170, 226, "cost = 50 + 40h", 20, "amber")
    p.frame("The plumber's formula, cost = 50 + 40h, gives a price for every job. Here are four of them.")
    p.frame("A list of numbers hides the pattern. Is there a way to **see** the whole formula at once, every job in one picture?", {"r": {"text": "what does it look like?"}})

    g = Scene("grid", "Two numbers, one point", "A grid with an x-axis across and a y-axis up. The point (3, 2) is three across and two up. The point (2, 3) is somewhere else.")
    X, Y = g.axes("a", (0, 5), (0, 5), range(6), range(6), x0=84, x1=276, y0=222, y1=30)
    g.text("xn", 294, 227, "x", 16, "mint")
    g.text("yn", 84, 17, "y", 16, "mint")
    g.ball("og", X(0), Y(0), 6.5, "amber")
    g.text("ot", X(0) - 13, Y(0) + 5, "origin", 13, "amber", anchor="end")
    g.path("ag", "M{} {}H{}V{}".format(f1(X(0)), f1(Y(0)), f1(X(3)), f1(Y(2))), "amber", line=3, o=0)
    g.text("a1", X(1.5), Y(0) - 9, "3 across", 13, "amber", o=0)
    g.text("a2", X(3) + 9, Y(1) + 5, "2 up", 13, "amber", anchor="start", o=0)
    g.ball("ap", X(3), Y(2), 7, "mint", o=0)
    g.text("at", X(3) + 11, Y(2) - 10, "(3, 2)", 15, "mint", anchor="start", o=0)
    g.path("bg", "M{} {}V{}".format(f1(X(2)), f1(Y(0)), f1(Y(3))), "sky", line=2, o=0)
    g.ball("bp", X(2), Y(3), 7, "sky", o=0)
    g.text("bt", X(2) - 11, Y(3) - 10, "(2, 3)", 15, "sky", anchor="end", o=0)
    g.frame("Draw two number lines that cross at zero. The one going across is the **x-axis**. The one going up is the **y-axis**. Where they cross is the **origin**.")
    g.frame("Any point can be named with two numbers. Go 3 across, then 2 up: this is the point **(3, 2)**. The two numbers are its **coordinates**.",
            mg(show("ag", "a1", "a2", "ap", "at"), hide("ot")))
    g.frame("The order matters: **across first, then up**. So (2, 3) is a different point from (3, 2).", mg(show("bg", "bp", "bt"), hide("a1", "a2")))

    m1, X1, Y1 = small("A grid with one point marked, four across and one up.", n=5, every=1)
    w1 = walk(m1, X1, Y1, 4, 1)
    m1.ball("pt", X1(4), Y1(1), 7, "mint")
    q1 = choice("which", "Which point is marked?", ["(4, 1)", "(1, 4)", "(4, 4)"], "It's 4 across, then 1 up: (4, 1).",
                ["That would be 1 across and 4 up. Across comes first.", "It is 4 across, but only 1 up."], pic=own(m1), after=show(w1))
    q2 = choice("how", "To plot the point (2, 5), you go…", ["2 across, then 5 up", "5 across, then 2 up", "2 across, then 5 down"],
                "The first number is how far across. The second is how far up.", ["That lands on (5, 2). The first number is the across one.", "A positive second number means up."])

    t = Scene("plot", "From a list to a picture", "A graph with hours across and cost up. The four jobs are points in a straight line. The line meets the cost axis at 50 dollars.")
    X, Y = plumber_plane(t)
    t.path("ln", ln(X, Y, 0, 6, PLUMBER), "mint", line=3.5, o=0)
    for i, h in enumerate((1, 2, 3, 4)):
        t.ball("d%d" % i, X(h), Y(PLUMBER(h)), 6.5, "mint", o=(None if i == 0 else 0))
    t.text("t0", X(1) + 11, Y(90) + 17, "(1, 90)", 13, "mint", anchor="start")
    t.path("rg", guide(X, Y, 2.5, 150), "amber", line=2, o=0)
    t.ball("rd", X(2.5), Y(150), 6.5, "amber", o=0)
    t.text("rt", X(2.5) + 11, Y(150) + 18, "(2.5, 150)", 13, "amber", anchor="start", o=0)
    t.ball("ic", X(0), Y(50), 6.5, "amber", o=0)
    t.text("it", X(0) + 12, Y(50) + 21, "starts at $50", 13, "amber", anchor="start", o=0)
    # only for the question under this picture: the true reading, and each wrong one played out
    t.path("qg", guide(X, Y, 5, 250), "amber", line=2, o=0)
    t.ball("qd", X(5), Y(250), 6.5, "amber", o=0)
    t.text("qt", X(5) - 10, Y(250) - 10, "(5, 250)", 13, "amber", anchor="end", o=0)
    for h in (4, 6):
        t.path("w%d" % h, guide(X, Y, h, PLUMBER(h)), "white", line=2, o=0)
        t.text("w%dt" % h, X(h / 2), Y(PLUMBER(h)) - 7, "$%d" % PLUMBER(h), 13, o=0)       # mid-guide, clear of the "Your answer" tag
    t.frame("Now the plumber. Put **hours** across and **cost** up. A 1-hour job costs \\$90, so it gets a point at (1, 90).")
    t.frame("Add the 2-, 3- and 4-hour jobs: (2, 130), (3, 170) and (4, 210).", mg(show("d1", "d2", "d3"), hide("t0")))
    t.frame("The points line up. Join them, and every job in between is on the line too: half hours, quarter hours, all of them. This picture is the **graph** of the formula.", show("ln"))
    t.frame("Read it like a map. From 2.5 hours, go up to the line, then across to the cost axis: **\\$150**. No arithmetic needed.", show("rg", "rd", "rt"))
    t.frame("Follow the line back to 0 hours. It meets the y-axis at **\\$50**: the call-out fee, owed before any work is done.", mg(hide("rg", "rd", "rt"), show("ic", "it")))

    q3 = choice("read", "Use the graph. Which job costs \\$250?", ["5 hours", "4 hours", "6 hours"],
                "From \\$250 on the cost axis, go across to the line, then down: 5 hours. Check: 50 + 40 × 5 = 250.",
                ["At 4 hours the line is at \\$210.", "At 6 hours the line is at \\$290."], pic=pic("plot", 2),
                shows={"1": {"set": show("w4", "w4t"), "note": "From 4 hours, the line only reaches **\\$210**."},
                       "2": {"set": show("w6", "w6t"), "note": "From 6 hours, the line is up at **\\$290**."}},
                after=mg(hide("w4", "w4t", "w6", "w6t"), show("qg", "qd", "qt")))
    q4 = choice("start", "The plumber's line passes through the point (0, 50). What does that point say?",
                ["For 0 hours of work, you already owe \\$50", "After 50 hours, the job is free", "The plumber charges \\$50 an hour"],
                "x = 0 means no hours yet, and y = 50 is the cost: the call-out fee.",
                ["The first number is the hours, and it's 0.", "The hourly rate is how fast the line climbs, not where it starts."])

    drag = graph("drag", "Here is the same line, live. Drag the dot along it, or use the slider, and watch the cost change. **Find the job that costs \\$190.**",
                 x=[-0.8, 6.4], y=[-40, 320], gridX=1, gridY=50, xLabel="hours", yLabel="dollars",
                 params=[{"name": "h", "label": "hours", "min": 0, "max": 6, "value": 1}],
                 plots=[{"name": "c", "expr": "50 + 40x", "color": MINT, "domain": ["0", "6.4"]}],
                 points=[{"x": "h", "y": "c(h)", "color": AMBER, "drag": "h", "guides": True}],
                 readouts=[{"label": "cost", "expr": "c(h)", "digits": 0, "unit": "dollars"}],
                 goal={"expr": "c(h)", "equals": 190, "tolerance": 0.5, "text": "Land on the \\$190 job"},
                 explain="It takes 3.5 hours. Check with the formula: 50 + 40 × 3.5 = 190.")
    q5 = inp("solve", "Cost = 50 + 40h. Reading a graph and solving an equation are the same question. Solve **50 + 40h = 190**.", 3.5,
             "Subtract 50: 40h = 140. Divide by 40: h = 3.5. The graph and the algebra agree.", unit="hours", review=False,
             mistakes=[{"answer": 4.75, "feedback": "Take off the 50 before dividing by 40."}])
    rule = cloze("rule", "A point is written (x, y): how far {{across}}, then how far {{up}}. A formula's graph is every point that fits it. For 50 + 40h, those points make a straight {{line}}.",
                 ["down", "curve"], "Across first, then up. And a formula with a fixed fee and a steady rate always draws a straight line.")
    back = choice("answer", "What does the formula cost = 50 + 40h look like as a picture?", ["A straight line that starts at \\$50 and climbs steadily", "A single point", "A curve that gets steeper and steeper"],
                  "Every job is a point, and together they make one straight line.",
                  ["Each job is one point, but the formula covers every job.", "Each extra hour adds the same \\$40, so the climb never gets steeper."], label="Back to the plumber", review=False)

    m2, X2, Y2 = small("A grid with one point marked, two across and four up.", n=5, every=1)
    w2 = walk(m2, X2, Y2, 2, 4)
    m2.ball("pt", X2(2), Y2(4), 7, "mint")
    m3, X3, Y3 = small("A straight line from the corner of a grid, passing through (1, 2), (2, 4), (3, 6) and (4, 8).")
    m3.path("ln", ln(X3, Y3, 0, 5, lambda x: 2 * x), "mint", line=3.5)
    m3.path("rg", guide(X3, Y3, 3, 6), "amber", line=2, o=0)
    m3.ball("rd", X3(3), Y3(6), 6, "amber", o=0)
    pool = [
        choice("p1", "Which point is marked?", ["(2, 4)", "(4, 2)", "(2, 2)"], "2 across, then 4 up.", ["That would be 4 across and 2 up.", "It is 2 across, but 4 up."], pic=own(m2), after=show(w2), pool=True, review=False),
        choice("p2", "Where is the origin?", ["At (0, 0), where the two axes cross", "At (1, 1)", "At the top of the y-axis"], "The origin is the starting corner: 0 across and 0 up.",
               ["(1, 1) is one step across and one up from it.", "The origin is where both axes read 0."], pool=True, review=False),
        inp("p3", "A taxi fare is 3 + 2m dollars for m miles. Its graph passes through the point (4, ?).", 11, "Put m = 4 into the formula: 3 + 2 × 4 = 11. So (4, 11) is on the graph.", pool=True, review=False),
        tf("p4", "(2, 5) and (5, 2) are the same point.", False, "(2, 5) is 2 across and 5 up. (5, 2) is 5 across and 2 up.", pool=True, review=False),
        inp("p5", "Pay = 15h. On that formula's graph, what is the y-value of the point where h = 2?", 30, "15 × 2 = 30, so the point is (2, 30).", pool=True, review=False),
        inp("p6", "Use the graph. What is y when x = 3?", 6, "From 3 on the x-axis, go up to the line, then across: 6.", pic=own(m3), after=show("rg", "rd"), pool=True, review=False),
        choice("p7", "A gym's cost after m months is a line through the point (0, 20). What does that tell you?", ["It costs \\$20 before the first month: a joining fee", "Each month costs \\$20", "After 20 months it's free"],
               "At 0 months the cost is already \\$20.", ["The monthly cost is how fast the line climbs.", "The first number is the months, and it's 0."], pool=True, review=False),
    ]
    C.lesson("formula-picture", "What does a formula look like?", 9, "📍",
             "After this you can plot points, read a value off a graph, and say what the graph of a formula is.",
             [p, g, q1, q2, t, q3, q4, drag, q5, rule, back] + pool,
             cards=[("coordinates", "What does (3, 2) mean on a graph?", "**3 across, then 2 up**, starting from the origin (0, 0). The x comes first, the y second."),
                    ("graph-of-formula", "What is the graph of a formula?", "Every pair of numbers that fits the formula, drawn as points. For a formula like 50 + 40h they make a **straight line**.")])


# ------------------------------------------------------------------ 2. slope
def ramp(C):
    p = Scene("door", "A door above the ground", "A library door two feet above the ground, with a short, steep ramp up to it.")
    p.path("gr", "M16 196H324", "white", line=2.5)
    p.rect("porch", 212, 116, 100, 80, "slate", r=4)
    p.rect("dr", 240, 50, 44, 66, "sand", r=4)
    p.text("ht", 262, 162, "2 feet up", 15)
    p.path("rp", poly((112, 196), (212, 196), (212, 116)), "sand")
    p.text("st", 122, 138, "too steep", 14, "amber")
    p.text("rl", 116, 60, "", 16, "amber")
    p.text("ql", 116, 86, "", 16)
    p.frame("A library door is **2 feet** above the ground, and a wheelchair has to get up to it. A short ramp like this one would be far too steep.")
    p.frame("US accessibility rules, the ADA standards, limit a ramp to **1 inch of rise for every 12 inches along**. How long does this ramp have to be?",
            mg(hide("rp", "st"), {"rl": {"text": "1 up for every 12 along"}, "ql": {"text": "how long a ramp?"}}))

    OX, OY, U = 70, 216, 40
    s = Scene("steep", "Steepness has a number", "A ramp on a grid, drawn as a right triangle. It goes 4 along and 2 up, so its slope is 2 divided by 4.")
    s.path("gd", "".join("M{} {}V{}".format(OX + U * i, OY, OY - 3 * U) for i in range(6)) + "".join("M{} {}H{}".format(OX, OY - U * j, OX + 5 * U) for j in range(4)), "slate", line=1, o=.45)
    shapes = [(4, 2), (3, 3), (4, 1), (5, .3)]
    for i, (run, rise) in enumerate(shapes):
        o = None if i == 0 else 0
        s.path("lg%d" % i, "M{} {}H{}V{}".format(OX, OY, OX + run * U, f1(OY - rise * U)), "white", line=3, o=o)
        s.path("sl%d" % i, seg((OX, OY), (OX + run * U, OY - rise * U)), "mint", line=4.5, o=o)
    s.text("run", OX + 2 * U, OY + 22, "run 4", 14)
    s.text("rise", OX + 4 * U + 10, OY - U + 5, "rise 2", 14, anchor="start")
    s.text("r", 170, 38, "", 20)
    s.text("r2", 170, 70, "", 20, "mint")

    def to(i, run_t, rise_t, r, r2):
        run, rise = shapes[i]
        d = mg(hide(*["lg%d" % j for j in range(4) if j != i], *["sl%d" % j for j in range(4) if j != i]), show("lg%d" % i, "sl%d" % i))
        d.update({"run": {"x": f1(OX + run * U / 2), "text": run_t}, "rise": {"x": OX + run * U + 10, "y": f1(OY - rise * U / 2 + 5), "text": rise_t},
                  "r": {"text": r}, "r2": {"text": r2}})
        return d
    s.frame("How steep is a ramp? Measure two things: how far it goes **up**, called the rise, and how far it goes **along**, called the run.")
    s.frame("Divide them: **slope = rise ÷ run**. Up 2 for 4 along is a slope of 2 ÷ 4 = **0.5**: half a step up for every step along.", to(0, "run 4", "rise 2", "slope = rise ÷ run", "2 ÷ 4 = 0.5"))
    s.frame("Up 3 for 3 along: slope = 3 ÷ 3 = **1**. The bigger the slope, the steeper the climb.", to(1, "run 3", "rise 3", "slope = rise ÷ run", "3 ÷ 3 = 1"))
    s.frame("Up 1 for 4 along: slope = 1 ÷ 4 = **0.25**. A flat floor doesn't rise at all, so its slope is 0.", to(2, "run 4", "rise 1", "slope = rise ÷ run", "1 ÷ 4 = 0.25"))
    s.frame("Road signs give slope as a percent, called the **grade**. A 6% grade means 6 feet up for every 100 along: a slope of 0.06.", to(3, "100 along", "6 up", "a 6% grade", "6 ÷ 100 = 0.06"))

    q1 = inp("slope1", "A ramp rises **3 feet** over a run of **6 feet**. What is its slope?", 0.5, "Slope = rise ÷ run = 3 ÷ 6 = 0.5.",
             mistakes=[{"answer": 2, "feedback": "That's run ÷ rise. Slope is rise ÷ run: 3 ÷ 6."}])
    q2 = choice("steepest", "Which ramp is the steepest?", ["Up 3 for every 4 along", "Up 2 for every 4 along", "Up 2 for every 8 along"],
                "3 ÷ 4 = 0.75, the biggest slope. The others are 0.5 and 0.25.", ["2 ÷ 4 = 0.5. One of the others is steeper.", "2 ÷ 8 = 0.25: the gentlest of the three."], review=False)

    a = Scene("scale", "Back to the door", "The ramp drawn to scale: 24 feet along for 2 feet up, a long, shallow wedge.")
    a.path("gr", "M12 176H328", "white", line=2.5)
    a.rect("porch", 262, 160, 62, 16, "slate", r=2)
    a.rect("dr", 282, 104, 24, 56, "sand", r=3)
    a.path("rp", poly((70, 176), (262, 176), (262, 160)), "sand", o=0)
    a.text("t1", 170, 38, "1 up for every 12 along", 18)
    a.text("t2", 170, 70, "2 feet up → 24 feet along", 18, "mint", o=0)
    a.text("la", 166, 200, "24 feet along", 14, o=0)
    a.text("lu", 293, 200, "2 feet up", 14, o=0)
    a.frame("The rule, 1 up for every 12 along, is a slope of 1 ÷ 12. That's about 0.08: very gentle.")
    a.frame("A ratio works in any unit: 1 **foot** up needs 12 **feet** along. The door is 2 feet up, so the ramp needs 2 × 12 = **24 feet** of run.", show("rp", "t2", "la", "lu"))
    a.frame("Here it is to scale: a long, shallow wedge. That's why ramps so often fold back on themselves. 24 feet in a straight line doesn't fit in front of many buildings.")

    q3 = inp("rule12", "Same rule: 1 up for every 12 along. A doorway is **3 feet** off the ground. How many feet of run does its ramp need?", 36,
             "Each foot up needs 12 feet along: 3 × 12 = 36.", unit="feet",
             mistakes=[{"answer": 15, "feedback": "Multiply, don't add: every foot up needs its own 12 feet along."}, {"answer": 4, "feedback": "That divides. Each foot up needs 12 feet along, so multiply."}])

    t = Scene("two-points", "The slope of a line on a graph", "The plumber's line with two points marked, (1, 90) and (3, 170). Between them the line runs 2 along and rises 80.")
    X, Y = plumber_plane(t)
    t.path("ln", ln(X, Y, 0, 6, PLUMBER), "mint", line=3.5)
    t.path("lg", "M{} {}H{}V{}".format(f1(X(1)), f1(Y(90)), f1(X(3)), f1(Y(170))), "white", line=2.5, o=0)
    t.ball("pa", X(1), Y(90), 6.5, "amber")
    t.ball("pb", X(3), Y(170), 6.5, "amber")
    t.text("ta", X(1), Y(90) + 23, "(1, 90)", 13, "amber")
    t.text("tb", X(3) - 10, Y(170) - 10, "(3, 170)", 13, "amber", anchor="end")
    t.text("rn", X(2.25), Y(90) + 18, "run 2", 13, o=0)
    t.text("rs", X(3) + 9, Y(130) + 5, "rise 80", 13, anchor="start", o=0)
    t.text("r", X(0.3), Y(272), "", 17, "mint", anchor="start")
    t.frame("A line on a graph has a slope too. Pick any two points on it. Here: (1, 90) and (3, 170).")
    t.frame("The **run** is the change in x: 3 − 1 = 2 hours. The **rise** is the change in y: 170 − 90 = 80 dollars.", show("lg", "rn", "rs"))
    t.frame("Slope = 80 ÷ 2 = **40**. That's the plumber's \\$40 an hour. On a graph, the slope is the **rate**: how much y changes for each 1 of x.", {"r": {"text": "slope = 80 ÷ 2 = 40"}})

    q4 = inp("two", "A line passes through (1, {=a}) and (3, {=a+2*m}). What is its slope?", "=m",
             "Rise: {=a+2*m} − {=a} = {=2*m}. Run: 3 − 1 = 2. Slope = {=2*m} ÷ 2 = {=m}.", vars={"a": [4, 6, 10], "m": [3, 5, 7]},
             mistakes=[{"answer": "=2*m", "feedback": "That's the rise. Divide it by the run, which is 2."}])
    q5 = choice("rate", "A graph shows your pay against the hours you work. The line's slope is 18. What does that tell you?",
                ["You earn \\$18 for each hour", "You worked 18 hours", "You started with \\$18"], "Slope is the rate: how much the pay rises for each 1 hour along.",
                ["Hours are read along the x-axis. The slope is how fast the pay climbs.", "A starting amount is where the line meets the y-axis, not its slope."])
    tilt = graph("tilt", "This line goes through the origin: y = mx. The slider is its slope, m. **Tilt the line until it passes through the point (4, 6).**",
                 x=[-0.7, 6.4], y=[-0.9, 8.4], gridX=1, gridY=1,
                 params=[{"name": "m", "label": "slope", "min": 0, "max": 3, "value": 0.5}],
                 plots=[{"expr": "m*x", "color": MINT}],
                 points=[{"x": "4", "y": "6", "color": AMBER, "label": "(4, 6)"}],
                 goal={"expr": "4*m", "equals": 6, "tolerance": 0.04, "text": "Pass through (4, 6)"},
                 explain="From the origin to (4, 6) the line rises 6 over a run of 4. Slope = 6 ÷ 4 = 1.5.")
    rule = cloze("rule", "Slope = {{rise}} ÷ {{run}}. On a graph, the rise is the change in y and the run is the change in {{x}}. The slope is the rate.",
                 ["length", "area"], "Up divided by along. Steeper means a bigger number.")
    back = choice("answer", "The door is 2 feet up, and the rule is 1 up for every 12 along. How long must the ramp run?", ["24 feet", "14 feet", "6 feet"],
                  "Each foot up needs 12 feet along: 2 × 12 = 24.", ["That adds 2 and 12. Each foot up needs 12 feet along, so multiply.", "That divides 12 by 2. Multiply instead: 2 × 12."],
                  label="Back to the ramp", review=False)
    pool = [
        inp("p1", "A hill climbs **30 feet** over **100 feet** along. What is its slope, as a decimal?", 0.3, "30 ÷ 100 = 0.3.", pool=True, review=False),
        choice("p2", "Road signs give slope as a percent, the grade. A slope of 0.06 is a grade of…", ["6%", "0.6%", "60%"], "Multiply by 100: 6 feet up for every 100 along.",
               ["0.06 is 6 hundredths, which is 6%.", "60% would be a slope of 0.6: far steeper than any highway."], pool=True, review=False),
        inp("p3", "A line passes through (0, 3) and (2, 11). What is its slope?", 4, "Rise: 11 − 3 = 8. Run: 2 − 0 = 2. Slope = 8 ÷ 2 = 4.", pool=True, review=False,
            mistakes=[{"answer": 8, "feedback": "That's the rise. Divide it by the run, 2."}]),
        tf("p4", "A flat road has a slope of 0.", True, "It doesn't rise at all: 0 ÷ any run is 0.", pool=True, review=False),
        choice("p5", "A line passes through (1, 5) and (4, 5). What is its slope?", ["0", "5", "3"], "The y doesn't change, so the rise is 0. The line is flat.",
               ["5 is the height of the line, not how fast it climbs.", "3 is the run. The rise is 0."], pool=True, review=False),
        inp("p6", "The rule is 1 up for every 12 along. A ramp has **60 feet** of run. How many feet can it rise?", 5, "60 ÷ 12 = 5.", unit="feet", pool=True, review=False),
        choice("p7", "A phone plan's cost line passes through (2, 50) and (5, 80): gigabytes across, dollars up. What does each extra gigabyte cost?", ["\\$10", "\\$30", "\\$16"],
               "Rise: 80 − 50 = 30. Run: 5 − 2 = 3. Slope = 30 ÷ 3 = 10 dollars per gigabyte.", ["That's the rise for 3 gigabytes. Divide by 3.", "That's 80 ÷ 5. Use the change between the two points."], pool=True, review=False),
    ]
    C.lesson("ramp", "How long does a wheelchair ramp have to be?", 9, "⛰️",
             "After this you can work out a slope from a rise and a run, or from two points on a line, and say what it means.",
             [p, s, q1, q2, a, q3, t, q4, q5, tilt, rule, back] + pool,
             cards=[("slope", "What is slope?", "**Rise ÷ run**: how far a line goes up for each 1 it goes along. The steeper the line, the bigger the slope."),
                    ("slope-two-points", "How do you find the slope of a line from two points on it?", "Divide the change in y by the change in x. From (1, 90) to (3, 170): 80 ÷ 2 = **40**.")])


# ------------------------------------------------------------------ 3. y = mx + b
def line_equation(C):
    k = lambda x: 5 * x + 10

    def kayak(sc):
        X, Y = sc.axes("a", (0, 5), (0, 35), range(6), range(0, 36, 5), xname="hours", yname="dollars")
        sc.path("ln", ln(X, Y, 0, 5, k), "mint", line=3.5)
        return X, Y

    p = Scene("sign", "A sign with no numbers", "A graph on a kayak rental's sign: a straight line that starts at 10 dollars and reaches 35 dollars at 5 hours.")
    X, Y = kayak(p)
    p.text("r", X(0.3), Y(31.5), "kayak rental", 17, "amber", anchor="start")
    p.frame("A kayak rental's sign shows its prices as a graph: hours across, dollars up. One straight line, and no formula.")
    p.frame("Can you work out the deal just from the line? A fixed fee and an hourly rate are both hiding in it.", {"r": {"text": "what's the deal?"}})

    m = Scene("mb", "Two numbers make a line", "The kayak line. It meets the y-axis at 10 and rises 5 for every 1 hour along, so it is y = 5x + 10.")
    X, Y = kayak(m)
    m.ball("ic", X(0), Y(10), 6.5, "amber")
    m.text("it", X(0) + 12, Y(10) + 20, "starts at 10", 13, "amber", anchor="start")
    m.path("st", "M{} {}H{}V{}M{} {}H{}V{}".format(f1(X(1)), f1(Y(15)), f1(X(2)), f1(Y(20)), f1(X(2)), f1(Y(20)), f1(X(3)), f1(Y(25))), "white", line=2.5, o=0)
    m.text("s1", X(1.5), Y(15) + 15, "1", 13, o=0)
    m.text("s2", X(2) + 8, Y(17.5) + 5, "5", 13, anchor="start", o=0)
    m.text("r", X(0.3), Y(31.5), "", 21, anchor="start")
    m.text("r2", X(0.3), Y(27.4), "", 13, "mint", anchor="start")
    m.frame("Start where the line meets the y-axis. At 0 hours the cost is already \\$10: the fixed fee. That point is called the **y-intercept**.")
    m.frame("Now the slope. For every 1 hour along, the line rises \\$5. So the slope is 5: the hourly rate.", mg(show("st", "s1", "s2"), hide("it")))
    m.frame("So the deal is cost = 10 + 5h. Written slope-first, with x and y, that's **y = 5x + 10**.", {"r": {"text": "y = 5x + 10"}})
    m.frame("Every straight line fits this pattern: **y = mx + b**. The **m** is the slope. The **b** is the y-intercept, where the line starts.",
            {"r": {"text": "y = mx + b"}, "r2": {"text": "slope m, intercept b"}})

    q1 = choice("which-m", "In y = 3x + 7, which number is the slope?", ["3", "7", "10"], "The slope is the number multiplying x.",
                ["7 is the y-intercept: where the line meets the y-axis.", "The two numbers do different jobs. They aren't added."], review=False)
    q2 = inp("which-b", "What is the y-intercept of the line y = {=m}x + {=b}?", "=b", "Put x = 0: y = {=b}. The y-intercept is the number on its own.", vars={"m": [2, 3, 4], "b": [5, 6, 9]},
             mistakes=[{"answer": "=m", "feedback": "{=m} is the slope. The y-intercept is the number on its own."}])
    m3, X3, Y3 = small("A line on a grid. It meets the y-axis at 2 and passes through (1, 5) and (2, 8).")
    m3.path("ln", ln(X3, Y3, 0, 8 / 3, lambda x: 3 * x + 2), "mint", line=3.5)
    m3.path("st", "M{} {}H{}V{}".format(f1(X3(1)), f1(Y3(5)), f1(X3(2)), f1(Y3(8))), "white", line=2.5, o=0)
    m3.text("s1", X3(1.5), Y3(5) + 15, "1", 13, o=0)
    m3.text("s2", X3(2) + 8, Y3(6.5) + 5, "3", 13, anchor="start", o=0)
    for i, x in enumerate((0, 1, 2)): m3.ball("d%d" % i, X3(x), Y3(3 * x + 2), 5.5, "mint")
    m3.ball("ic", X3(0), Y3(2), 6, "amber", o=0)
    m3.text("it", X3(0) + 30, Y3(2) + 5, "starts at 2", 13, "amber", anchor="start", o=0)
    q3 = choice("read-line", "What is the equation of this line?", ["y = 3x + 2", "y = 2x + 3", "y = 3x + 3"],
                "It meets the y-axis at 2, so b = 2. It rises 3 for every 1 along, so m = 3.",
                ["That line would start at 3 and rise only 2 for each 1 along.", "The slope is right, but this line meets the y-axis at 2."], pic=own(m3),
                after=show("st", "s1", "s2", "ic", "it"))

    match_ = graph("match", "Your turn to steer. **b** slides your line up and down. **m** tilts it. **Move your line until it sits exactly on the dashed one.**",
                   x=[-1.2, 6.2], y=[-2.4, 10.4], gridX=1, gridY=2,
                   params=[{"name": "m", "label": "m", "min": -1, "max": 4, "value": 0.5}, {"name": "b", "label": "b", "min": -2, "max": 6, "value": 4}],
                   plots=[{"expr": "2x + 1", "color": "mist", "dashed": True}, {"expr": "m*x + b", "color": MINT}],
                   goal={"expr": "abs(m - 2) + abs(b - 1)", "below": 0.06, "text": "Cover the dashed line"},
                   explain="Your line sits on it with b = 1 and m = 2: it meets the y-axis at 1 and rises 2 for every 1 along.")
    q4 = choice("dashed", "What is the equation of the dashed line?", ["y = 2x + 1", "y = x + 2", "y = 2x − 1"],
                "It meets the y-axis at 1, so b = 1. It rises 2 for every 1 along, so m = 2.",
                ["That line would meet the y-axis at 2 and rise 1 for each 1 along.", "The slope is right, but it meets the y-axis at 1, not −1."], ref="match", review=False)
    q5 = choice("raise-b", "In y = mx + b, what happens to the line if you raise b and leave m alone?", ["It slides straight up, no steeper and no flatter", "It gets steeper", "It tips over to slope downward"],
                "b only moves where the line meets the y-axis. The steepness belongs to m.", ["Steepness is m's job.", "A line only slopes downward when m is negative."], review=False)

    w = Scene("write", "From words to a line", "Two cards: where it starts gives b, and how fast it changes gives m. A plant 4 centimetres tall that grows 3 a week is y = 3x + 4.")
    w.chip("cb", 28, 20, 134, 46, "start → b", "sand", 17)
    w.chip("cm", 178, 20, 134, 46, "rate → m", "mint", 17)
    w.text("ex", 170, 132, "", 16)
    w.text("eq", 170, 232, "", 24, "amber")
    cols = [84, 142, 192, 242, 292]
    tab = []
    for j, (tx, ty) in enumerate([("x", "y"), ("0", "4"), ("1", "7"), ("2", "10"), ("3", "13")]):
        tab += [w.text("tx%d" % j, cols[j], 108, tx, 19, ("mint" if j == 0 else None), o=0), w.text("ty%d" % j, cols[j], 148, ty, 19, ("mint" if j == 0 else None), o=0)]
    for j in range(3): tab.append(w.text("up%d" % j, (cols[j + 1] + cols[j + 2]) / 2, 178, "+3", 13, "amber", o=0))
    w.frame("To write a line from words, find two things. Where does it **start**? That's b. How fast does it **change**? That's m.")
    w.frame("A plant is 4 cm tall and grows 3 cm a week. Start 4, rate 3: **y = 3x + 4**.", {"ex": {"text": "4 cm tall, grows 3 cm a week"}, "eq": {"text": "y = 3x + 4"}})
    w.frame("From a table: the y beside x = 0 is b. The step from each y to the next is m. Here b = 4 and m = 3 again.", mg(show(tab), {"ex": {"text": ""}}))
    w.frame("And the plumber? cost = 50 + 40h is the line y = 40x + 50: slope 40, y-intercept 50.", mg(hide(tab), {"ex": {"text": "cost = 50 + 40h"}, "eq": {"text": "y = 40x + 50"}}))

    q6 = choice("taxi", "A taxi charges \\$5 to get in and \\$2 a mile. Written as a line, y = mx + b, that is…", ["y = 2x + 5", "y = 5x + 2", "y = 7x"],
                "The \\$5 is where it starts, so b = 5. The \\$2 a mile is the rate, so m = 2.", ["That charges \\$5 a mile and \\$2 to get in.", "The \\$5 is charged once, not every mile."])
    q7 = inp("table-m", "A table of a line: x = 0, 1, 2, 3 gives y = 6, 8, 10, 12. Written as y = mx + b, what is m?", 2, "Each step of 1 in x adds 2 to y, so m = 2. And b is the y beside x = 0: 6.",
             mistakes=[{"answer": 6, "feedback": "6 is where it starts: that's b. m is the step from each y to the next."}])
    q8 = inp("type", "A line has slope 4 and y-intercept 1. Type its equation.", "y = 4x + 1", "Slope 4 multiplies x, and the intercept 1 is added on: y = 4x + 1.", math=True, placeholder="y = …")
    q9 = choice("origin", "A line passes through the origin, (0, 0). What must be true of its equation y = mx + b?", ["b = 0", "m = 0", "m = b"],
                "At x = 0 the line is at y = b, and that's 0 here. So the equation is just y = mx.", ["m = 0 would make the line flat.", "m and b are free to differ. Only b is pinned down."], review=False)
    rule = cloze("rule", "Every straight line can be written y = mx + b. The m is the {{slope}}: how steep it is. The b is the {{y-intercept}}: where the line crosses the {{y}}-axis.",
                 ["x", "x-intercept"], "m for the climb, b for the start.")
    back = choice("answer", "The kayak line starts at \\$10 on the y-axis and rises \\$5 for each hour along. What's the deal?", ["\\$10 to rent, plus \\$5 an hour", "\\$5 to rent, plus \\$10 an hour", "\\$15 an hour"],
                  "The y-intercept is the fixed fee and the slope is the hourly rate: y = 5x + 10.", ["That swaps them. Where the line starts is the fee.", "The \\$10 is charged once, not every hour."],
                  label="Back to the sign", review=False)
    m4, X4, Y4 = small("A line on a grid. It meets the y-axis at 3 and passes through (1, 4), (2, 5) and (3, 6).")
    m4.path("ln", ln(X4, Y4, 0, 7, lambda x: x + 3), "mint", line=3.5)
    m4.path("st", "M{} {}H{}V{}".format(f1(X4(2)), f1(Y4(5)), f1(X4(6)), f1(Y4(9))), "white", line=2.5, o=0)
    m4.text("s1", X4(4), Y4(5) + 15, "4", 13, o=0)
    m4.text("s2", X4(6) + 8, Y4(7) + 5, "4", 13, anchor="start", o=0)
    for i, x in enumerate((0, 1, 2, 3)): m4.ball("d%d" % i, X4(x), Y4(x + 3), 5.5, "mint")
    m4.ball("ic", X4(0), Y4(3), 6, "amber", o=0)
    m4.text("it", X4(0) + 12, Y4(3) + 20, "starts at 3", 13, "amber", anchor="start", o=0)
    pool = [
        inp("p1", "What is the slope of the line y = 6x + 2?", 6, "The slope is the number multiplying x.", pool=True, review=False, mistakes=[{"answer": 2, "feedback": "2 is the y-intercept. The slope multiplies x."}]),
        choice("p2", "Which line is the steepest?", ["y = 5x + 1", "y = 2x + 9", "y = x + 20"], "Steepness is the slope, the number multiplying x. 5 is the biggest.",
               ["Its slope is 2. The + 9 only lifts the whole line.", "Its slope is 1. The + 20 only lifts the whole line."], pool=True, review=False),
        choice("p3", "A gym costs \\$30 to join and \\$25 a month. Written as a line, that is…", ["y = 25x + 30", "y = 30x + 25", "y = 55x"], "It starts at 30 and climbs 25 a month.",
               ["That charges \\$30 a month and \\$25 to join.", "The \\$30 is paid once."], pool=True, review=False),
        tf("p4", "The lines y = 2x + 1 and y = 2x + 5 are equally steep.", True, "Both have slope 2. They only start at different heights.", pool=True, review=False),
        inp("p5", "A line has slope 3 and meets the y-axis at 4. What is y when x = 2?", 10, "y = 3x + 4, so y = 3 × 2 + 4 = 10.", pool=True, review=False),
        choice("p6", "What is the equation of this line?", ["y = x + 3", "y = 3x", "y = 3x + 1"], "It meets the y-axis at 3, so b = 3. It rises 1 for every 1 along, so m = 1.",
               ["That line would pass through the origin.", "This line meets the y-axis at 3 and rises only 1 for each 1 along."], pic=own(m4),
               after=show("st", "s1", "s2", "ic", "it"), pool=True, review=False),
        inp("p7", "A table of a line: x = 0, 1, 2 gives y = 5, 9, 13. Written as y = mx + b, what is b?", 5, "b is the y beside x = 0.", pool=True, review=False,
            mistakes=[{"answer": 4, "feedback": "4 is the step from each y to the next: that's m. b is the y beside x = 0."}]),
    ]
    C.lesson("line-equation", "What deal is this line hiding?", 9, "📈",
             "After this you can read a line's equation off its graph, and write y = mx + b from a description or a table.",
             [p, m, q1, q2, q3, match_, q4, q5, w, q6, q7, q8, q9, rule, back] + pool,
             cards=[("y-mx-b", "In y = mx + b, what are m and b?", "**m** is the slope: how much y rises for each 1 of x. **b** is the y-intercept: the value of y when x = 0."),
                    ("y-intercept", "What is a line's y-intercept?", "Where it crosses the y-axis: the value of y when x = 0. In a price, it's the **fixed fee**.")])


# ------------------------------------------------------------------ 4. falling lines
def tank(C):
    p = Scene("fuel", "The power is out", "A generator's fuel tank holding 12 gallons, drawn as six blocks of 2 gallons each.")
    p.rect("tk", 118, 26, 104, 150, "slate", r=12, line=2.5)
    for i in range(6): p.rect("b%d" % i, 126, 148 - i * 23, 88, 20, "mint", r=5)
    p.text("cap", 170, 208, "12 gallons", 19)
    p.text("rate", 170, 236, "burns 2 gallons an hour", 15)
    p.frame("The power is out. Your generator has **12 gallons** of fuel and burns **2 gallons every hour**.")
    p.frame("An hour in, 10 gallons are left. How long until it runs dry? And what does running out look like on a graph?", mg(hide("b5"), {"cap": {"text": "10 gallons after 1 hour"}}))

    fu = lambda x: 12 - 2 * x
    d = Scene("down", "A line that goes down", "A graph of fuel against hours. The line starts at 12 gallons and falls 2 gallons every hour, reaching zero at 6 hours.")
    X, Y = d.axes("a", (0, 7), (0, 14), range(8), range(0, 15, 2), xname="hours", yname="gallons")
    d.path("ln", ln(X, Y, 0, 6, fu), "mint", line=3.5, o=0)
    for i in range(3): d.ball("d%d" % i, X(i), Y(fu(i)), 6.5, "mint")
    d.path("st", "M{} {}H{}V{}".format(f1(X(1)), f1(Y(10)), f1(X(2)), f1(Y(8))), "white", line=2.5, o=0)
    d.text("s1", X(1.5), Y(10) - 8, "1", 13, o=0)
    d.text("s2", X(2) + 8, Y(9) + 5, "−2", 13, "amber", anchor="start", o=0)
    d.text("r", X(6.9), Y(12.1), "", 20, "amber", anchor="end")
    d.ball("xi", X(6), Y(0), 6.5, "amber", o=0)
    d.text("xt", X(6), Y(2.6), "empty", 13, "amber", o=0)
    d.frame("Plot the fuel. At 0 hours: 12 gallons. After 1 hour: 10. After 2 hours: 8.")
    d.frame("Join the points. For each hour along, the line goes **down** 2. A drop is a negative rise, so the slope is **−2**.", show("ln", "st", "s1", "s2"))
    d.frame("It starts at 12, so b = 12. The line is **y = −2x + 12**. A negative slope means the amount is shrinking.", {"r": {"text": "y = −2x + 12"}})
    d.frame("The tank is empty where the line reaches the x-axis: where y = 0. Solve 12 − 2x = 0, and x = **6 hours**. That crossing is the **x-intercept**.", show("xi", "xt"))

    q1 = choice("falls", "Which line falls as you go to the right?", ["y = −3x + 9", "y = 3x − 9", "y = 9 + 3x"], "A line falls when its slope, the number multiplying x, is negative.",
                ["Its slope is 3, which is positive. The − 9 only moves where it starts.", "That's y = 3x + 9 in a different order. Its slope is 3."], review=False)
    q2 = inp("candle-m", "A candle is 20 cm tall and burns down 4 cm an hour, so its height is 20 − 4h. What is the slope of that line?", -4,
             "The height drops 4 for every hour along, so the slope is −4.", mistakes=[{"answer": 4, "feedback": "It's getting shorter, so the slope is negative: −4."}, {"answer": 20, "feedback": "20 is where it starts: the y-intercept. The slope is the number multiplying h."}])
    q3 = inp("candle-0", "A candle is 20 cm tall and burns down 4 cm an hour: height = 20 − 4h. After how many hours has it burned out?", 5,
             "It's gone when the height is 0. Solve 20 − 4h = 0: 4h = 20, so h = 5.", unit="hours", mistakes=[{"answer": 16, "feedback": "That's the height after 1 hour. Solve 20 − 4h = 0."}])
    last = graph("last", "The outage could last 8 hours. Turn the generator down so it sips its fuel more slowly. **Slide the burn rate until 12 gallons last exactly 8 hours.**",
                 x=[-0.9, 10.5], y=[-1.6, 14.5], gridX=1, gridY=2, yLabel="gallons",
                 params=[{"name": "r", "label": "burn rate", "min": 1, "max": 4, "value": 2}],
                 plots=[{"expr": "12 - r*x", "color": MINT, "domain": ["0", "12/r"]}],
                 points=[{"x": "8", "y": "0", "color": AMBER, "hollow": True, "label": "8 hours"}, {"x": "12/r", "y": "0", "color": MINT}],
                 readouts=[{"label": "runs dry after", "expr": "12/r", "digits": 1, "unit": "hours"}],
                 goal={"expr": "12/r", "equals": 8, "tolerance": 0.05, "text": "Make the fuel last 8 hours"},
                 explain="At 1.5 gallons an hour, 12 gallons last 12 ÷ 1.5 = 8 hours. A flatter line takes longer to reach zero.")

    kd = Scene("kinds", "Three kinds of slope", "Three small graphs: a rising line with a positive slope, a flat line with zero slope, and a falling line with a negative slope.")
    for i, (name, what, col, ya, yb) in enumerate([("positive", "growing", "mint", 136, 80), ("zero", "steady", "sky", 108, 108), ("negative", "shrinking", "coral", 80, 136)]):
        x, o = 24 + i * 104, (None if i == 0 else 0)
        kd.path("ax%d" % i, "M{} 62V150H{}".format(x, x + 84), "white", line=2, o=o)
        kd.path("ln%d" % i, seg((x + 8, ya), (x + 76, yb)), col, line=4.5, o=o)
        kd.text("n%d" % i, x + 42, 182, name, 16, o=o)
        kd.text("w%d" % i, x + 42, 206, what, 13, col, o=o)
    kd.frame("Rising to the right: a **positive** slope. Something is growing, like savings or a plant.")
    kd.frame("Flat: a slope of **zero**. Nothing changes as x grows, like a flat monthly fee.", show("ax1", "ln1", "n1", "w1"))
    kd.frame("Falling to the right: a **negative** slope. Something is being used up, like fuel or a candle.", show("ax2", "ln2", "n2", "w2"))

    q4 = match("kinds-q", "Match each situation to the slope of its line.",
               [("Savings growing by \\$50 a week", "slope 50"), ("A battery losing 10% an hour", "slope −10"), ("A flat \\$60 fee, however much you use", "slope 0")],
               "Growing is positive, shrinking is negative, and no change is zero.")
    q5 = inp("book", "A book has 300 pages and you read 25 a night: pages left = 300 − 25n. After how many nights is it finished?", 12,
             "It's finished when the pages left reach 0. Solve 300 − 25n = 0: 25n = 300, so n = 12.", unit="nights")
    rule = cloze("rule", "A line that falls to the right has a {{negative}} slope. A {{flat}} line has slope 0. The x-intercept is where {{y}} = 0.",
                 ["positive", "x"], "Down means negative, and running out means y has reached 0.")
    back = choice("answer", "12 gallons, burning 2 gallons an hour. When does the generator run dry?", ["After 6 hours", "After 10 hours", "After 24 hours"],
                  "Solve 12 − 2x = 0: 2x = 12, so x = 6.", ["That's 12 − 2. Each hour takes 2 gallons, so divide.", "That multiplies. Divide the 12 gallons by 2 an hour."], label="Back to the generator", review=False)
    pool = [
        inp("p1", "What is the slope of the line y = 30 − 5x?", -5, "The number multiplying x is −5.", pool=True, review=False, mistakes=[{"answer": 5, "feedback": "The 5x is being subtracted, so the slope is −5."}, {"answer": 30, "feedback": "30 is the y-intercept. The slope multiplies x."}]),
        inp("p2", "Where does the line y = 30 − 5x reach the x-axis? Solve 30 − 5x = 0.", 6, "5x = 30, so x = 6.", pool=True, review=False),
        choice("p3", "A pool holds 600 gallons and drains 50 gallons a minute. Which formula gives the water left after t minutes?", ["600 − 50t", "50 − 600t", "600 + 50t"],
               "It starts at 600 and loses 50 each minute.", ["That starts at 50 and loses 600 a minute.", "That pool would be filling, not draining."], pool=True, review=False),
        tf("p4", "A line with a slope of 0 is flat.", True, "It rises 0 for every 1 along.", pool=True, review=False),
        choice("p5", "A line passes through (0, 8) and (4, 0). What is its slope?", ["−2", "2", "−0.5"], "The y drops by 8 while x grows by 4: −8 ÷ 4 = −2.",
               ["It falls from left to right, so the slope is negative.", "That's run ÷ rise. Slope is rise ÷ run: −8 ÷ 4."], pool=True, review=False),
        inp("p6", "A phone is at 80% and loses 10% an hour. After how many hours is it at 0%?", 8, "Solve 80 − 10h = 0: h = 8.", unit="hours", pool=True, review=False),
        choice("p7", "The temperature outside is plotted against time, and the line slopes down. What is happening?", ["It's getting colder", "It's getting warmer", "The temperature is holding steady"],
               "A falling line means the y-value, here the temperature, is shrinking.", ["A warming day would be a rising line.", "A steady temperature would be a flat line."], pool=True, review=False),
    ]
    C.lesson("tank", "When will the tank run dry?", 9, "⛽",
             "After this you can read a falling line, give its negative slope, and find where it reaches zero.",
             [p, d, q1, q2, q3, last, kd, q4, q5, rule, back] + pool,
             cards=[("negative-slope", "What does a negative slope mean?", "The line **falls** as you go right: y shrinks as x grows. Fuel burning down, a candle getting shorter."),
                    ("x-intercept", "How do you find where a line crosses the x-axis?", "Set **y = 0** and solve. For y = 12 − 2x: 2x = 12, so x = 6.")])


# ------------------------------------------------------------------ 5. where two lines cross
def crossing(C):
    p = Scene("machine", "Café or kitchen?", "Two cards. Café: nothing up front and 4 dollars a cup. Home: a 600 dollar machine, then 1 dollar a cup.")
    for i, (name, l1, l2, col) in enumerate([("Café", "nothing up front", "$4 a cup", "sky"), ("Home", "$600 machine", "$1 a cup", "mint")]):
        x = 28 + i * 152
        p.rect("c%d" % i, x, 46, 132, 112, col, r=14)
        p.text("n%d" % i, x + 66, 80, name, 19, "ink")
        p.text("a%d" % i, x + 66, 112, l1, 15, "ink")
        p.text("b%d" % i, x + 66, 136, l2, 15, "ink")
    p.text("r", 170, 210, "", 18)
    p.frame("A café latte costs **\\$4**. A home espresso machine costs **\\$600**, and after that each cup costs about **\\$1** in beans and milk.")
    p.frame("The machine is a lot of money up front. After how many cups has it paid for itself?", {"r": {"text": "paid off after how many cups?"}})

    cafe, home = (lambda x: 4 * x), (lambda x: x + 600)
    t = Scene("two-lines", "Two costs, two lines", "A graph with cups across and dollars up. The café line starts at zero and climbs steeply. The home line starts at 600 and climbs slowly. They cross at 200 cups and 800 dollars.")
    X, Y = t.axes("a", (0, 300), (0, 1200), range(0, 301, 50), range(0, 1201, 200), x0=58, y1=42, xl=range(0, 301, 100), xname="cups", yname="dollars")
    t.path("cf", ln(X, Y, 0, 300, cafe), "sky", line=3.5)
    t.text("cft", X(238), Y(1075), "café", 14, "sky", anchor="end")
    t.path("hm", ln(X, Y, 0, 300, home), "mint", line=3.5, o=0)
    t.text("hmt", X(15), Y(600) + 27, "home", 14, "mint", anchor="start", o=0)
    t.path("cg", guide(X, Y, 200, 800), "amber", line=2, o=0)
    t.ball("cp", X(200), Y(800), 6.5, "amber", o=0)
    t.text("ct", X(200) + 10, Y(800) + 21, "(200, 800)", 13, "amber", anchor="start", o=0)
    t.text("r", 178, 24, "", 15)
    # only for the question under this picture: both costs at 100 cups
    t.path("qv", "M{} {}V{}".format(f1(X(100)), f1(Y(0)), f1(Y(700))), "white", line=2, o=0)
    t.ball("qa", X(100), Y(400), 6, "white", o=0)
    t.ball("qb", X(100), Y(700), 6, "white", o=0)
    t.text("qta", X(100) + 9, Y(400) + 15, "$400", 13, anchor="start", o=0)
    t.text("qtb", X(100) - 9, Y(700) - 9, "$700", 13, anchor="end", o=0)
    t.frame("Write each one as a line. The café: y = 4x. It starts at 0 and climbs \\$4 with every cup.", {"r": {"text": "café: y = 4x"}})
    t.frame("Home: y = x + 600. It starts at \\$600, but climbs just \\$1 a cup.", mg(show("hm", "hmt"), {"r": {"text": "home: y = x + 600"}}))
    t.frame("At first the home line is higher: you've spent more. But the café line is steeper, so it catches up. They **cross** at 200 cups.", mg(show("cg", "cp", "ct"), {"r": {"text": "they cross at 200 cups"}}))
    t.frame("At the crossing, both have cost the same: \\$800. It's the one point on **both** lines, so it fits both formulas at once.", {"r": {"text": "both have cost $800"}})
    t.frame("Past the crossing, the café line is on top. From then on, every cup made at home saves you \\$3.", {"r": {"text": "past 200 cups, home is cheaper"}})

    q1 = choice("at-100", "Use the graph. After 100 cups, which has cost more?", ["Home: \\$700 against \\$400", "The café: \\$700 against \\$400", "They have cost the same"],
                "At 100 cups the home line is at \\$700 and the café line at \\$400. Before the crossing, home has cost more.",
                ["It's the home line that is higher at 100 cups.", "They only match at the crossing, 200 cups."], pic=pic("two-lines", 1, {"r": {"text": ""}}),
                after=show("qv", "qa", "qb", "qta", "qtb"), review=False)
    q2 = inp("solve", "Find the crossing with algebra. Solve **x + 600 = 4x**.", 200, "Take x from both sides: 600 = 3x. Divide by 3: x = 200.",
             mistakes=[{"answer": 150, "feedback": "That's 600 ÷ 4. Take x from both sides first: 600 = 3x."}, {"answer": 120, "feedback": "That's 600 ÷ 5. Subtract the x, don't add it: 600 = 3x."}])

    g = Scene("algebra", "The crossing is an equation", "Working: 4x = x + 600, then 3x = 600, then x = 200. Putting 200 into 4x gives 800.")
    ids = g.eqlines("l", 132, 62, [("4x", "x + 600"), ("3x", "600"), ("x", "200")], size=23, gap=50, shown=1)
    note(g, "s1", 236, 88, "subtract x", o=0, color="amber")
    note(g, "s2", 236, 138, "divide by 3", o=0, color="amber")
    g.text("yl", 170, 226, "", 21, "mint")
    g.frame("At the crossing, the two lines have the same y. So set the two formulas equal: 4x = x + 600.")
    g.frame("Solve it. Subtract x from both sides: 3x = 600. Divide by 3: **x = 200**.", show(ids[1], ids[2], "s1", "s2"))
    g.frame("For the y, put x = 200 into either formula: 4 × 200 = **800**. The crossing is (200, 800). Two equations solved together like this are called a **system**.", {"yl": {"text": "y = 4 × 200 = 800"}})

    q3 = inp("cross-x", "The lines y = 2x + 3 and y = x + 7 cross at one point. What is x there?", 4, "Set them equal: 2x + 3 = x + 7. Take x from both sides: x + 3 = 7. So x = 4.",
             mistakes=[{"answer": 10, "feedback": "Subtract the 3 from 7, don't add it: x + 3 = 7."}])
    q4 = inp("cross-y", "The lines y = 2x + 3 and y = x + 7 cross where x = 4. What is y at the crossing?", 11, "Put x = 4 into either one: 4 + 7 = 11, or 2 × 4 + 3 = 11.")
    price = graph("price", "Now the café raises its prices. A steeper café line catches the home line sooner. **Slide the café's price until the machine pays for itself after just 100 cups.**",
                  x=[-45, 320], y=[-110, 1300], gridX=50, gridY=200, xLabel="cups", yLabel="dollars",
                  params=[{"name": "p", "label": "price", "min": 2, "max": 10, "value": 4}],
                  plots=[{"expr": "x + 600", "color": MINT, "label": "home", "domain": ["0", "320"]}, {"expr": "p*x", "color": SKY, "label": "café", "domain": ["0", "320"]}],
                  points=[{"x": "600/(p-1)", "y": "p*600/(p-1)", "color": AMBER, "guides": True}],
                  readouts=[{"label": "paid off after", "expr": "600/(p-1)", "digits": 0, "unit": "cups"}],
                  goal={"expr": "600/(p-1)", "equals": 100, "tolerance": 1, "text": "Make the lines cross at 100 cups"},
                  explain="At \\$7 a cup, the café line gains \\$6 on the home line with every cup, and 600 ÷ 6 = 100 cups.")

    q = Scene("parallel", "Lines that never meet", "Two lines with the same slope, y = 2x + 1 and y = 2x + 4. The gap between them is 3 everywhere.")
    X, Y = q.axes("a", (0, 5), (0, 14), range(6), range(0, 15, 2))
    q.path("l1", ln(X, Y, 0, 5, lambda x: 2 * x + 1), "mint", line=3.5)
    q.path("l2", ln(X, Y, 0, 5, lambda x: 2 * x + 4), "sky", line=3.5)
    q.text("e1", X(4.9), Y(6.6), "y = 2x + 1", 14, "mint", anchor="end")
    q.text("e2", X(0.2), Y(8.5), "y = 2x + 4", 14, "sky", anchor="start")
    q.path("gp", "M{} {}V{}M{} {}V{}".format(f1(X(1)), f1(Y(3)), f1(Y(6)), f1(X(4)), f1(Y(9)), f1(Y(12))), "amber", line=2.5, o=0)
    q.text("g1", X(1) + 8, Y(4.5) + 5, "3", 14, "amber", anchor="start", o=0)
    q.text("g2", X(4) + 8, Y(10.5) + 5, "3", 14, "amber", anchor="start", o=0)
    q.frame("These two lines have the **same slope**: both rise 2 for every 1 along.")
    q.frame("So the gap between them never changes. Here it is 3 everywhere. Lines like this are **parallel**, and they never cross.", show("gp", "g1", "g2"))
    q.frame("In money terms: if two plans charge the same rate, the one with the smaller fee stays cheaper forever. There is no break-even point.")

    q5 = choice("never", "Which pair of lines never cross?", ["y = 3x + 1 and y = 3x + 5", "y = 3x + 1 and y = 2x + 5", "y = x and y = 4x"],
                "Same slope, different starting points: they're parallel.", ["Their slopes differ, so the steeper one catches the other.", "Both pass through the origin, so they cross right there."])
    rule = cloze("rule", "Where two lines {{cross}}, both formulas give the same y. To find that point, set the formulas {{equal}} and solve. Lines with the same {{slope}} are parallel and never cross.",
                 ["end", "intercept"], "One point on both lines is one answer that fits both formulas.")
    back = choice("answer", "A \\$600 machine and \\$1 a cup, or \\$4 a cup at the café. When has the machine paid for itself?", ["After 200 cups", "After 150 cups", "After 600 cups"],
                  "x + 600 = 4x, so 600 = 3x and x = 200.", ["That's 600 ÷ 4. Each home cup only saves \\$3, not \\$4.", "That's 600 ÷ 1. Each home cup saves \\$3: 600 ÷ 3."], label="Back to the coffee", review=False)
    m5, X5, Y5 = small("Two lines on a grid. One rises from (0, 2). The other falls from (0, 8). They cross at (3, 5).")
    m5.path("l1", ln(X5, Y5, 0, 8, lambda x: x + 2), "mint", line=3.5)
    m5.path("l2", ln(X5, Y5, 0, 8, lambda x: 8 - x), "sky", line=3.5)
    m5.path("cg", guide(X5, Y5, 3, 5), "amber", line=2, o=0)
    m5.ball("cp", X5(3), Y5(5), 6, "amber", o=0)
    pool = [
        inp("p1", "At what x do the lines y = 5x and y = 2x + 12 cross?", 4, "Set them equal: 5x = 2x + 12. Take 2x from both sides: 3x = 12, so x = 4.", pool=True, review=False),
        inp("p2", "The lines y = 3x + 2 and y = x + 10 cross where x = 4. What is y there?", 14, "Put x = 4 into either one: 4 + 10 = 14.", pool=True, review=False),
        tf("p3", "The lines y = 4x + 1 and y = 4x + 9 cross exactly once.", False, "They have the same slope, so they're parallel and never cross.", pool=True, review=False),
        choice("p4", "Movers A charge 100 + 50h dollars and movers B charge 75h. Their lines cross at h = 4. What does the crossing mean?", ["At 4 hours, both cost the same", "After 4 hours, both are free", "A is always the cheaper one"],
               "The crossing is the one point that fits both formulas: \\$300 each at 4 hours.", ["Both lines keep climbing.", "Before 4 hours B is cheaper, and after it A is."], pool=True, review=False),
        choice("p5", "Where do these two lines cross?", ["(3, 5)", "(5, 3)", "(0, 2)"], "They meet 3 across and 5 up.", ["Across comes first: 3 across, 5 up.", "(0, 2) is where one of them starts."], pic=own(m5), after=show("cg", "cp"), pool=True, review=False),
        inp("p6", "An e-reader costs \\$300 and then \\$5 a book. Paper books cost \\$15 each. After how many books has the e-reader paid for itself? Solve 300 + 5b = 15b.", 30,
            "Take 5b from both sides: 300 = 10b. Divide by 10: b = 30.", unit="books", pool=True, review=False),
        choice("p7", "Line A starts lower than line B but is steeper. What happens as x grows?", ["A catches up and crosses B once", "They never cross", "They cross again and again"],
               "The steeper line closes the gap at a steady rate, passes, and then pulls away.", ["Only lines with the same slope never cross.", "Two straight lines can cross once at most."], pool=True, review=False),
    ]
    C.lesson("crossing", "When has the espresso machine paid for itself?", 9, "☕",
             "After this you can find where two lines cross, on a graph and with algebra, and say what the crossing means.",
             [p, t, q1, q2, g, q3, q4, price, q, q5, rule, back] + pool,
             cards=[("crossing", "What does the point where two lines cross tell you?", "The one pair (x, y) that fits **both** formulas. For two costs, it's the break-even point."),
                    ("parallel", "When do two lines never cross?", "When they have the **same slope** and start at different heights. They're **parallel**.")])


# ------------------------------------------------------------------ 6. mixed review
def lines_mix(C):
    p = Scene("trip", "One road trip", "A car on a road.")
    p.path("gr", "M16 190H324", "white", line=2.5)
    p.rect("cab", 132, 104, 84, 44, "sky", r=14)
    p.rect("body", 96, 136, 156, 40, "sky", r=12)
    p.ball("w1", 134, 178, 14, "deep")
    p.ball("w2", 214, 178, 14, "deep")
    p.text("r", 170, 232, "road trip", 18)
    p.frame("A road trip: a line for the distance, a line for the fuel, a mountain grade and two motels.")
    p.frame("Every question uses this unit: points, slope, y = mx + b, and where lines cross.")

    tg = Scene("pic", "", "A graph with hours across and miles up. A straight line from the corner passes through a marked point at 3 hours and 180 miles.")
    X, Y = tg.axes("a", (0, 5), (0, 300), range(6), range(0, 301, 60), xname="hours", yname="miles")
    tg.path("ln", ln(X, Y, 0, 5, lambda x: 60 * x), "mint", line=3.5)
    tg.path("gd", guide(X, Y, 3, 180), "amber", line=2)
    tg.ball("pt", X(3), Y(180), 6.5, "amber")
    qs = [
        choice("point", "A graph of the trip shows hours across and miles up. What does the marked point say?", ["After 3 hours, you've gone 180 miles", "After 180 hours, you've gone 3 miles", "You're driving at 3 miles per hour"],
               "The point is (3, 180): 3 hours across, 180 miles up.", ["Across comes first, and across is the hours.", "The 3 is the time. The speed is how steep the line is."], pic=own(tg)),
        inp("speed", "The trip line passes through (0, 0) and (3, 180): hours across, miles up. What is its slope?", 60, "Rise 180, run 3: 180 ÷ 3 = 60. The slope is your speed, 60 miles per hour.",
            mistakes=[{"answer": 540, "feedback": "Divide the rise by the run: 180 ÷ 3."}]),
        choice("head-start", "You had already driven 20 miles before you started the clock. Which line gives your miles after x hours at 60 miles per hour?", ["y = 60x + 20", "y = 20x + 60", "y = 80x"],
               "It starts at 20 and climbs 60 an hour.", ["That starts at 60 miles and climbs 20 an hour.", "The 20 miles is a head start, counted once."]),
        inp("fuel", "The tank holds 15 gallons and the car burns 3 gallons an hour: fuel = 15 − 3h. After how many hours is the tank empty?", 5, "Solve 15 − 3h = 0: 3h = 15, so h = 5.", unit="hours",
            mistakes=[{"answer": 12, "feedback": "That's the fuel after 1 hour. Solve 15 − 3h = 0."}]),
        choice("fuel-slope", "What is the slope of the fuel line, fuel = 15 − 3h?", ["−3", "3", "15"], "The fuel drops 3 gallons for every hour along.", ["The fuel is shrinking, so the slope is negative.", "15 is where it starts: the y-intercept."], review=False),
        inp("grade", "A mountain road sign says 6% grade: 6 feet up for every 100 feet along. How many feet does the road climb over 1,000 feet along?", 60, "1,000 feet is ten lots of 100, so it climbs 10 × 6 = 60 feet.", unit="feet", review=False),
        inp("motels", "Motel A charges a \\$40 fee plus \\$60 a night. Motel B charges \\$80 a night with no fee. After how many nights do they cost the same? Solve 60n + 40 = 80n.", 2,
            "Take 60n from both sides: 40 = 20n. Divide by 20: n = 2.", unit="nights"),
        choice("friend", "A friend sets off at the same moment, also at 60 miles per hour, from 30 miles further up the road. Drawn on one graph, your two lines…", ["are parallel and never cross", "cross after half an hour", "cross at the origin"],
               "Same speed means the same slope. The 30-mile gap never closes.", ["You'd only catch up if you were faster.", "Your friend's line starts 30 miles up, not at the origin."], review=False),
    ]
    pool = [
        choice("p1", "Which point is 4 across and 7 up?", ["(4, 7)", "(7, 4)", "(4, 4)"], "Across first, then up.", ["That's 7 across and 4 up.", "That's 4 across and only 4 up."], pool=True, review=False),
        inp("p2", "A line passes through (1, 3) and (3, 11). What is its slope?", 4, "Rise: 11 − 3 = 8. Run: 3 − 1 = 2. Slope = 8 ÷ 2 = 4.", pool=True, review=False),
        inp("p3", "What is the y-intercept of the line y = 9x + 5?", 5, "Put x = 0: y = 5.", pool=True, review=False, mistakes=[{"answer": 9, "feedback": "9 is the slope. The y-intercept is the number on its own."}]),
        tf("p4", "The line y = −2x + 8 falls as you go to the right.", True, "Its slope is −2, which is negative.", pool=True, review=False),
        inp("p5", "Where does the line y = 8 − 2x reach the x-axis? Solve 8 − 2x = 0.", 4, "2x = 8, so x = 4.", pool=True, review=False),
        inp("p6", "At what x do the lines y = 3x and y = x + 10 cross?", 5, "Set them equal: 3x = x + 10. Take x from both sides: 2x = 10, so x = 5.", pool=True, review=False),
        choice("p7", "Renting a bike costs \\$8 to start and \\$3 an hour. Written as a line, that is…", ["y = 3x + 8", "y = 8x + 3", "y = 11x"], "It starts at 8 and climbs 3 an hour.",
               ["That charges \\$8 an hour and \\$3 to start.", "The \\$8 is charged once."], pool=True, review=False),
    ]
    C.lesson("lines-mix", "One road trip", 7, "🚗",
             "A mixed review. After this you can use points, slopes, line equations and crossings together on one trip.", [p] + qs + pool)


def build(C):
    C.unit("lines", "Straight lines", "Graphs, slope and y = mx + b: how a formula becomes a picture, and what the picture tells you.")
    for f in (formula_picture, ramp, line_equation, tank, crossing, lines_mix):
        f(C)
