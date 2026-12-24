"""Unit 8 · How fast?: limits, derivatives and their rules, biggest and smallest, and e."""
from kit import *


# ------------------------------------------------------------------ 1. limits and instantaneous speed
def speedometer(C):
    p = Scene("dash", "How fast, right now?", "A car's speedometer needle pointing between 40 and 60 miles per hour.")
    p.path("d", arc(170, 170, 110, 0, 180), "white", line=3)
    for i in range(7):
        a = math.radians(180 - 30 * i)
        p.path("t%d" % i, seg((170 + 100 * math.cos(a), 170 - 100 * math.sin(a)), (170 + 110 * math.cos(a), 170 - 110 * math.sin(a))), "white", line=3)
        p.text("n%d" % i, 170 + 84 * math.cos(a), 175 - 84 * math.sin(a), str(20 * i), 14)
    p.path("nd", seg((170, 170), (170 - 24, 170 - 60)), "amber", line=5); p.ball("pv", 170, 170, 8, "amber")
    p.text("r", 170, 226, "", 16, "mint")
    p.frame("Speed is distance ÷ time. Drive 100 miles in 2 hours and you averaged 50 miles an hour.")
    p.frame("But the speedometer says how fast you're going **right now**. In an instant, no time passes and you cover no distance. That's 0 ÷ 0. So what is it telling you?", {"r": {"text": "right now = 0 miles ÷ 0 hours?"}})

    r = working("average", "Average speed over a stretch", "Working: a car starting from a stop has gone 5t squared feet after t seconds. At 2 seconds it is at 20 feet and at 4 seconds 80 feet. The average speed between is 30 feet a second.", "distance = 5t^2",
                [("t = 2", "5 × 4 = 20 ft"), ("t = 4", "5 × 16 = 80 ft"), ("average", "60 ÷ 2 = 30 ft/s")],
                [("A car pulls away from a light. After t seconds it has gone **5t²** feet. At 2 seconds: 5 × 2 × 2 = 20 feet.", 1), ("At 4 seconds: 5 × 16 = 80 feet.", 2),
                 ("Between those moments it covered 60 feet in 2 seconds: an average of **30 feet a second**. But it was speeding up the whole time, so at t = 2 itself it was slower than that.", 3)], x=112, size=19, sign="→")
    q1 = inp("avg1", "distance = 5t². After 1 second the car has gone 5 feet, and after 3 seconds 45 feet. What is its average speed between those moments?", 20, "It covers 45 − 5 = 40 feet in 2 seconds: 40 ÷ 2 = 20.", unit="feet per second", mistakes=[{"answer": 15, "feedback": "That's 45 ÷ 3, from the very start. Use the change in distance and the change in time."}])
    s = Scene("shrink", "Make the stretch shorter", "A table of average speeds starting from 2 seconds: over 2 seconds 30, over 1 second 25, over a tenth 20.5, over a hundredth 20.05. They close in on 20.")
    t = table(s, "a", [100, 240], [("starting at 2 s, for", "average speed"), ("2 seconds", "30"), ("1 second", "25"), ("0.1 second", "20.5"), ("0.01 second", "20.05")], y=44, gap=34, size=17, shown=3)
    s.text("r", 170, 222, "", 18, "amber")
    s.frame("To get closer to “right now”, use a shorter stretch. From 2 to 3 seconds: 45 − 20 = 25 feet in 1 second. An average of 25.")
    s.frame("A tenth of a second: 20.5. A hundredth: 20.05. The stretch keeps shrinking, but the averages don't shrink to nothing.", show(t[3], t[4]))
    s.frame("They close in on **20**. That's the speed at that instant: 20 feet a second. The number a list closes in on is called its **limit**.", {"r": {"text": "limit: 20 feet a second"}})
    q2 = choice("limit1", "Average speeds over shorter and shorter stretches come out as 13, 12.1, 12.01, 12.001. What is the speed at that instant?", ["12", "12.001", "0"], "The numbers close in on 12, as near as you like.", ["The next one would be nearer still: 12.0001. The limit is where they're heading.", "The time shrinks to 0, but the speed closes in on 12."])
    a = working("why", "Why it lands exactly on 20", "Working: the average speed over a stretch of h seconds from t = 2 is 20 plus 5h. As h shrinks to zero that becomes 20.", "from t = 2, for h seconds",
                [("5(2 + h)^2", "20 + 20h + 5h^2"), ("covered", "20h + 5h^2"), ("÷ h", "20 + 5h")],
                [("Do every stretch at once. Call its length **h**. The car ends up at 5(2 + h)², which multiplies out to 20 + 20h + 5h².", 1, None, "(2 + h)² = (2 + h)(2 + h) = 4 + 4h + h². Then times 5: 20 + 20h + 5h².", "How does it multiply out?"),
                 ("It started at 20 feet, so it **covered** 20h + 5h². Divide by the time, h: the average speed is **20 + 5h**.", 3),
                 ("Check: h = 1 gives 25, and h = 0.1 gives 20.5. Now let h shrink to nothing. The 5h goes with it, and **20** is left.", 3)], x=128, size=19)
    q3 = inp("h0", "For a different car, the average speed over a stretch of h seconds is 14 + 3h. What is its speed at the instant the stretch begins?", 14, "Let h shrink to 0: the 3h vanishes and 14 is left.", unit="feet per second", mistakes=[{"answer": 17, "feedback": "That's the average over a whole second, h = 1. Let h go to 0."}])
    g = graph("secant", "The curve is the car's distance. The amber line joins t = 2 to a moment h seconds later, and its slope is the average speed. **Shrink h until the average speed is about 20.**",
              x=[-0.5, 5.4], y=[-14, 136], gridX=1, gridY=20, xLabel="seconds", yLabel="feet", params=[{"name": "h", "label": "h", "min": 0.02, "max": 3, "value": 2.5}],
              plots=[{"name": "d", "expr": "5x^2", "color": MINT, "domain": ["0", "5.4"]}, {"expr": "20+(20+5*h)*(x-2)", "color": AMBER, "dashed": True}],
              points=[{"x": "2", "y": "20", "color": AMBER}, {"x": "2+h", "y": "d(2+h)", "color": AMBER}],
              readouts=[{"label": "average speed", "expr": "20+5*h", "digits": 1, "unit": "ft/s"}], goal={"expr": "20+5*h", "below": 20.6, "text": "Within 0.6 of 20"},
              explain="As the two points come together, the line settles onto the curve's own direction at t = 2. Its slope there is 20.")
    rule = cloze("rule", "Speed at an instant is a {{limit}}: the number that {{average}} speeds close in on as the stretch of time shrinks toward {{zero}}.", ["total", "one"], "Never 0 ÷ 0. Always a real stretch, getting shorter.")
    back = choice("answer", "What does a speedometer tell you?", ["What your average speed closes in on over shorter and shorter moments", "Your average speed over the whole time since you set off", "The distance you cover in exactly zero seconds of driving"], "It measures over a very short moment, close enough to the limit.",
                  ["That's the trip computer's average.", "In zero seconds you cover nothing. The limit avoids ever dividing by zero."], label="Back to the dashboard", review=False)
    pool = last(
        inp("p1", "A cyclist rides 90 feet in 3 seconds. What is the average speed?", 30, "90 ÷ 3 = 30.", unit="feet per second"),
        choice("p2", "What number do 0.9, 0.99, 0.999, … close in on?", ["1", "0.999", "10"], "Each is ten times nearer to 1 than the one before.", ["The next is 0.9999, nearer still.", "They never pass 1."]),
        inp("p3", "An average over a stretch of h seconds is 8 + h. What is the limit as h shrinks to 0?", 8, "The h vanishes and 8 is left."),
        tf("p4", "To find the speed at an instant, you divide 0 by 0.", False, "0 ÷ 0 has no answer. You divide small by small, and see where the results are heading."),
        inp("p5", "A ball has rolled t² feet after t seconds. What is its average speed from t = 3 to t = 5?", 8, "25 − 9 = 16 feet in 2 seconds: 16 ÷ 2 = 8.", unit="feet per second"),
        choice("p6", "A speed trap times you over 100 feet of road. What does it measure?", ["An average, over that short stretch", "Your speed at one instant", "Your top speed"], "Short, but still a stretch: 100 feet ÷ the time.", ["It needs two moments, so it's an average between them.", "You could have gone faster anywhere else, or even between the marks."]),
        choice("p7", "1, 1/2, 1/4, 1/8, … What is the limit of this list?", ["0", "1/8", "It has no limit"], "Each is half the last, so they get as near to 0 as you like.", ["They keep going past 1/8.", "They do close in on one number: 0."]))
    C.lesson("speedometer", "What does a speedometer measure?", 9, "🚗", "After this you can find an average speed, and say what a limit is and how it gives the speed at one instant.",
             [p, r, q1, s, q2, a, q3, g, rule, back] + pool,
             cards=[("limit", "What is a limit?", "The number that a list of values **closes in on**, as near as you like. 25, 20.5, 20.05, 20.005 … has the limit 20."),
                    ("instant-speed", "How can something have a speed at a single instant, when no time passes?", "It's the **limit** of its average speeds over shorter and shorter stretches of time.")])


# ------------------------------------------------------------------ 2. the derivative as slope
def skate(C):
    f = lambda x: x * x / 4
    p = Scene("ramp", "How steep, right here?", "A skate ramp that curves up like a bowl, flat at the bottom and steep at the top. A skater is part of the way up.")
    P_ = lambda x: (40 + x * 38, 206 - f(x) * 11)
    p.path("rp", "M40 206L" + "L".join("%s %s" % (f1(P_(i / 5)[0]), f1(P_(i / 5)[1])) for i in range(36)) + "L306 206Z", "slate")
    p.path("cv", seg(*[P_(i / 5) for i in range(36)]), "white", line=3)
    p.ball("sk", P_(4)[0] - 3, P_(4)[1] - 9, 9, "amber"); p.text("a", 74, 190, "flat", 14); p.text("b", 262, 58, "steep", 14, anchor="end")
    p.text("r", 170, 240, "", 16, "mint")
    p.frame("A straight ramp has one slope. A skate ramp curves: flat at the bottom, nearly a wall at the top.")
    p.frame("So how steep is it exactly where the skater is? Slope needs two points, a rise and a run, and this is only one.", {"r": {"text": "the slope at one point?"}})

    z = Scene("zoom", "Zoom in", "A curve seen at three zooms around the point (2, 4) of y = x squared. The closer you look, the straighter it gets, until it matches a line of slope 4.")
    for i, (h, lab) in enumerate(((1.4, "wide view"), (.5, "4 times closer"), (.1, "20 times closer"))):
        k = 80 / h
        z.path("c%d" % i, seg(*[(170 + (t - 2) * k, 130 - (t * t - 4) * k / 4) for t in [2 + h * (j / 20 - 1) for j in range(41)]]), "mint", line=5, o=(None if i == 0 else 0))
    z.path("tl", seg((90, 210), (250, 50)), "amber", line=2, o=0)
    z.ball("pt", 170, 130, 7, "amber"); z.rect("bx", 70, 30, 200, 200, "slate", r=12, line=2); z.text("l", 170, 22, "", 14)
    z.frame("Here's y = x² around the point where x = 2. It clearly bends.", {"l": {"text": "wide view"}})
    z.frame("Zoom in on the point. The bend is still there, but it's getting hard to see.", mg(hide("c0"), show("c1"), {"l": {"text": "closer"}}))
    z.frame("Closer still, and the curve is almost a straight line. **That** line has a slope: the slope of the curve at that point. It's called the **tangent line**.", mg(hide("c1"), show("c2", "tl"), {"l": {"text": "much closer"}}))
    q1 = choice("zoomq", "Why can a curve have a slope at a single point?", ["Close up, it looks like a straight line, and that line has a slope", "Because every curve is made of short straight pieces", "Because the slope is the same all along it"],
                "The closer you zoom, the better the line fits.", ["Smooth curves have no straight pieces at all. They only get closer and closer to straight.", "The slope changes from point to point. That's what makes it a curve."], review=False)
    w = working("sq", "The slope of x², everywhere at once", "Working: from x to x + h, the rise of x squared is 2xh + h squared. Divided by h that is 2x + h, which closes in on 2x.", "slope of y = x^2 at x",
                [("rise", "(x + h)^2 − x^2"), ("", "2xh + h^2"), ("rise ÷ run", "2x + h"), ("h → 0", "2x")],
                [("Same trick as the speedometer. Step a little way along, from x to x + h, and see how far the curve rises.", 1), ("(x + h)² is x² + 2xh + h². Take away x² and the rise is **2xh + h²**.", 2),
                 ("Divide by the run, h: the slope is **2x + h**.", 3), ("Shrink h to nothing, and the slope of x² at any point is **2x**. At x = 2 it's 4. At x = 5 it's 10.", 4)], x=136, size=19, gap=36)
    q2 = inp("at", "The slope of y = x² at any point is 2x. What is its slope at x = {=a}?", "=2*a", "2 × {=a} = {=2*a}.", vars={"a": [3, 6, 7, -1]}, mistakes=[{"answer": "=a*a", "feedback": "That's the **height** of the curve there. The slope is 2x."}])
    d = Scene("two", "A function that gives slopes", "Two graphs: y = x squared, and its slope 2x, a straight line that is negative on the left, zero in the middle and positive on the right.")
    X, Y = plane(d, 3, cx=92, cy=150, px=72, m=1.2, labels=False)
    # left: the curve; right: the slope line
    d.path("cv", curve(lambda v: 92 + 24 * v, lambda v: 150 - 12 * v, lambda v: v * v, -2.9, 2.9), "mint", line=3.5)
    plane(d, 3, p="b", cx=252, cy=130, px=66, m=3, labels=False)
    d.path("sl", seg((252 - 22 * 2.8, 130 + 11 * 5.6), (252 + 22 * 2.8, 130 - 11 * 5.6)), "sky", line=3.5, o=0)
    d.ball("m1", 92 - 48, 150 - 48, 6, "amber"); d.ball("m2", 252 - 44, 130 + 44, 6, "amber", o=0)
    d.text("t1", 92, 30, "height: x²", 15, "mint"); d.text("t2", 252, 30, "slope: 2x", 15, "sky", o=0); d.text("r", 170, 236, "", 16, "amber")
    d.frame("At x = −2 the curve is heading **down**: its slope is 2 × −2 = −4.", {"r": {"text": "x = −2: slope −4, falling"}})
    d.frame("The rule 2x is a new function. Give it an x and it returns the slope there. It's called the **derivative** of x².", show("sl", "m2", "t2"))
    d.frame("At the bottom, x = 0, the slope is **0**: flat. The derivative crosses zero exactly where the curve turns.", {"m1": {"x": 92, "y": 150}, "m2": {"x": 252, "y": 130}, "r": {"text": "x = 0: slope 0, flat"}})
    d.frame("It's written **f′(x)**, said “f prime of x”. If f(x) = x², then f′(x) = 2x.", {"m1": {"x": 92 + 48, "y": 150 - 48}, "m2": {"x": 252 + 44, "y": 130 - 44}, "r": {"text": "f′(2) = 4, rising"}})
    q3 = choice("neg", "At some point f′(x) = −3. What is the curve doing there?", ["Falling, 3 down for each 1 along", "Sitting 3 below zero", "Turning around"], "The derivative is the slope, and a negative slope falls.", ["That would be its height, f(x). f′(x) is the slope.", "It turns where the slope is 0."])
    q4 = choice("read", "f(x) = x², f′(x) = 2x. What do f(5) = 25 and f′(5) = 10 tell you?", ["At x = 5 the curve is 25 high and climbing at 10 per step", "The curve is 10 high and climbing at 25", "The curve rises 10 between 0 and 5"], "f gives the height, f′ the slope.", ["Those are swapped: f is the height.", "It rises 25 between 0 and 5. 10 is how steep it is at the end."], review=False)
    g = graph("tangent", "Slide the point along y = x². The amber line is the tangent. **Find the point where the slope is exactly 3.**", x=[-3.4, 3.4], y=[-2.4, 9.4], gridX=1, gridY=1,
              params=[{"name": "p", "label": "x", "min": -2.8, "max": 2.8, "value": -1}], plots=[{"name": "f", "expr": "x^2", "color": MINT}, {"expr": "p^2+2*p*(x-p)", "color": AMBER, "dashed": True}],
              points=[{"x": "p", "y": "f(p)", "color": AMBER, "drag": "p"}], readouts=[{"label": "slope", "expr": "2*p", "digits": 1}], goal={"expr": "2*p", "equals": 3, "tolerance": 0.06, "text": "A slope of 3"}, explain="The slope is 2x, and 2x = 3 when x = 1.5.")
    rule = cloze("rule", "The {{derivative}} of a function gives its {{slope}} at every point. For x² it is {{2x}}. Where the curve is flat, it is zero.", ["height", "x²"], "One function for how high, another for how steep.")
    back = choice("answer", "How do you find how steep a curved ramp is at one spot?", ["Take a short step along it, and see what rise ÷ run closes in on as the step shrinks", "Divide its height there by its distance from the start", "Take the average of its flattest and steepest parts"], "That limit is the derivative.",
                  ["That's the slope of a straight line from the start, not of the ramp itself there.", "Two far-away places say nothing about this one."], label="Back to the ramp", review=False)
    pool = last(
        inp("p1", "f′(x) = 2x. What is f′(10)?", 20, "2 × 10."), inp("p2", "The slope of y = x² is 2x. At what x is the slope 8?", 4, "2x = 8, so x = 4."),
        choice("p3", "A hiking trail's height has derivative 0 at a certain spot. There, the trail is…", ["level", "at sea level", "at its start"], "Slope 0: neither climbing nor falling.", ["That's its height being 0, not its slope.", "The slope says nothing about where the trail starts."]),
        tf("p4", "The derivative of a straight line y = 5x is 5 everywhere.", True, "A line has the same slope at every point."),
        choice("p5", "f(t) is how many miles you've driven after t hours. What is f′(t)?", ["Your speed at that moment", "Your distance so far", "Your arrival time"], "Miles per hour: how fast the distance is changing.", ["That's f(t) itself.", "Neither function tells you that directly."]),
        inp("p6", "What is the slope of y = x² at x = −3?", -6, "2 × −3 = −6: heading down."),
        choice("p7", "f is a town's population. f′ is negative this year. The population is…", ["shrinking", "below zero", "very small"], "A negative rate of change.", ["A population can't be. It's the change that's negative.", "A huge city can shrink too."]))
    C.lesson("skate", "How steep is a curve at one point?", 9, "🛹", "After this you can say what a derivative is, find the slope of x² anywhere, and read what its sign means.",
             [p, z, q1, w, q2, d, q3, q4, g, rule, back] + pool,
             cards=[("derivative", "What does a function's derivative tell you?", "Its **slope at every point**: how fast it's changing there. Positive means rising, negative falling, 0 flat."),
                    ("derivative-square", "What is the derivative of x²?", "**2x**. At x = 3 the curve is climbing at 6 for each 1 along.")])


# ------------------------------------------------------------------ 3. power rule, sums, constants
def landing(C):
    p = Scene("throw", "The ball again", "A ball thrown straight up at 64 feet per second; its height is 64t minus 16t squared.")
    p.path("gr", "M40 206H300", "white", line=2.5); p.path("up", "M150 194V66", "slate", line=2); p.path("dn", "M190 66V194", "slate", line=2)
    p.arrow("a1", 150, 180, 0, -50, "mint"); p.arrow("a2", 190, 90, 0, 60, "coral"); p.ball("b", 170, 58, 11, "sand")
    p.text("f", 170, 32, "h = 64t − 16t²", 18, "amber"); p.text("r", 170, 236, "", 16, "mint")
    p.frame("Remember the ball thrown straight up at 64 feet a second? Its height after t seconds is h = 64t − 16t².")
    p.frame("It lands after 4 seconds. How **fast** is it going when it hits your hand? Speed is the slope of height, so you need a derivative.", {"r": {"text": "how fast at t = 4?"}})

    s = Scene("pattern", "Spot the pattern", "A table of derivatives: x gives 1, x squared gives 2x, x cubed gives 3x squared, x to the fourth gives 4x cubed.")
    ids = s.eqlines("l", 130, 88, [("x", "1"), ("x^2", "2x"), ("x^3", "3x^2"), ("x^4", "4x^3")], size=22, gap=38, shown=2, sign="→")
    s.text("h", 170, 42, "function → its slope", 16, "mint"); s.text("r", 170, 244, "", 16, "amber")
    s.frame("Working out a limit every time would be slow. The line y = x has slope 1, and x² has slope 2x.")
    s.frame("Do the same shrinking-step work for x³ and x⁴ and you get **3x²** and **4x³**.", show(ids[2], ids[3]))
    s.frame("The pattern: the power comes **down in front**, and the power drops by **one**. That's the **power rule**.", {"r": {"text": "bring the power down, then take 1 off it"}},
            ask="Why does it work?", more="(x + h)³ is three (x + h)s multiplied. To get one h you pick it from one of the three brackets and x from the other two: three ways, so 3x²h. Every other piece has h² or more, and vanishes as h shrinks.")
    q1 = choice("pow5", "What is the derivative of " + P("x", 5) + "?", ["$5x^{4}$", "$5x^{5}$", "$4x^{5}$"], "Bring the 5 down in front, then lower the power by one.", ["The power also drops by one: 5 becomes 4.", "The 5 goes in front, and the power becomes 4."])
    q2 = inp("cube", "The derivative of x³ is 3x². What is the slope of x³ at x = 2?", 12, "3 × 2² = 3 × 4 = 12.", mistakes=[{"answer": 8, "feedback": "That's the height, 2³. The slope is 3x²."}, {"answer": 36, "feedback": "Square the 2 first, then times 3."}])
    w = working("parts", "One piece at a time", "Working: the derivative of 7x squared is 14x. The derivative of 5x is 5. The derivative of 9 is 0. So 7x squared + 5x + 9 has derivative 14x + 5.", "7x^2 + 5x + 9",
                [("7x^2", "7 × 2x = 14x"), ("5x", "5"), ("9", "0"), ("all of it", "14x + 5")],
                [("A number in front just waits: 7x² is seven times as steep as x². So 7 × 2x = **14x**.", 1), ("5x is a line with slope **5**.", 2), ("9 never changes, so its slope is **0**. Lifting a whole curve 9 higher doesn't make it any steeper.", 3),
                 ("Then add the pieces: **14x + 5**.", 4)], x=140, sign="→")
    q3 = inp("poly", "Find the derivative of 3x² + 4x + 10.", "6x + 4", "3 × 2x = 6x, then 4, and the 10 drops out.", math=True, mistakes=[{"answer": "6x + 14", "feedback": "The 10 never changes, so its slope is 0."}, {"answer": "3x + 4", "feedback": "Bring the 2 down: 3 × 2 = 6."}])
    q4 = choice("const", "Why does the + 10 vanish from a derivative?", ["Lifting a curve doesn't make it steeper", "10 is too small to matter for the slope", "Only squares and cubes have derivatives"], "A slope compares heights, and both move up by the same 10.", ["+ 1,000,000 would vanish too.", "Any plain number vanishes, whatever it is."], review=False)
    v = working("ball", "How fast is the ball?", "Working: h = 64t − 16t squared, so its speed is 64 − 32t. At 0 seconds that is 64, at 2 seconds 0, and at 4 seconds −64.", "h = 64t − 16t^2",
                [("speed", "64 − 32t"), ("t = 0", "64"), ("t = 2", "0"), ("t = 4", "64 − 128 = −64")],
                [("Take the derivative of the height: 64 − 16 × 2t. The ball's speed is **64 − 32t**.", 1), ("At the start it's 64 feet a second, as thrown. At t = 2 it's **0**: the top, where it hangs for an instant.", 3),
                 ("At t = 4: 64 − 128 = **−64**. The minus sign means downward. It lands exactly as fast as it left.", 4), ("Every second takes off 32. That's gravity: speed changes by **32 feet a second, every second**. The derivative of speed is **acceleration**.", 4)], x=130, sign="→")
    q5 = inp("rocket", "A toy rocket's height is h = 96t − 16t², so its speed is 96 − 32t. At what time does it reach the top?", 3, "At the top the speed is 0: 32t = 96, so t = 3.", unit="seconds")
    rule = cloze("rule", "Power rule: bring the {{power}} down in front, then lower it by {{one}}. Plain numbers have a slope of {{zero}}.", ["two", "x"], "x³ → 3x², 5x → 5, 9 → 0.")
    back = choice("answer", "The ball's height is 64t − 16t². How fast is it going at t = 4, when it lands?", ["64 feet a second, downward", "0, because its height is 0", "128 feet a second, downward"], "64 − 32 × 4 = −64.", ["Height 0 isn't speed 0. Your hand would disagree.", "128 is only the part gravity adds. Take away the 64 it started with."], label="Back to the ball", review=False)
    pool = last(
        inp("p1", "What is the derivative of x³?", "3x^2", "Power down in front, then one off it.", math=True), inp("p2", "What is the derivative of 8x?", 8, "A line with slope 8."),
        inp("p3", "What is the derivative of 5x²?", "10x", "5 × 2x.", math=True), inp("p4", "What is the slope of y = 7 anywhere?", 0, "A flat line."),
        inp("p5", "A car has gone t² + 3t feet after t seconds, so its speed is 2t + 3. How fast is it going at t = 5?", 13, "2 × 5 + 3 = 13.", unit="feet per second"),
        choice("p6", "Speed is the derivative of distance. What is the derivative of speed?", ["Acceleration", "Distance", "Time"], "How fast the speed is changing.", ["That's going the other way.", "Time is what everything is measured against."]),
        inp("p7", "A ball's speed is 40 − 32t feet per second. How much speed does it lose each second?", 32, "The slope of 40 − 32t is −32.", unit="feet per second"))
    C.lesson("landing", "How fast is a ball when it lands?", 9, "🧤", "After this you can take the derivative of things like 3x² + 4x + 10 in one line, and turn a height into a speed.",
             [p, s, q1, q2, w, q3, q4, v, q5, rule, back] + pool,
             cards=[("power-rule", "What is the power rule for derivatives?", "Bring the power down in front and lower it by one: x³ → **3x²**, x⁴ → **4x³**."),
                    ("dist-speed-acc", "How are distance, speed and acceleration related?", "Each is the **derivative** of the one before: speed is how fast distance changes, acceleration how fast speed changes.")])


# ------------------------------------------------------------------ 4. maxima
def box(C):
    U = 12
    def sheet(sc, p, x0, y0, k, o=None):
        pts = [(x0, y0, k), (x0 + (12 - k) * U, y0, k), (x0, y0 + (12 - k) * U, k), (x0 + (12 - k) * U, y0 + (12 - k) * U, k)]
        sc.path(p + "c", "".join(rr(x, y, q * U, q * U, 2) for x, y, q in pts), "coral", o=o)
    p = Scene("sheet", "One sheet, one box", "A square of cardboard 12 inches on a side, with a small square marked in each corner. Cut them out and fold up the sides to make an open box.")
    p.rect("sh", 98, 34, 144, 144, "sand", r=2); sheet(p, "a", 98, 34, 1)
    p.path("fd", "M110 34V178M230 34V178M98 46H242M98 166H242", "ink", line=1.2, o=.6)
    p.text("d", 170, 204, "12 inches", 14); p.text("r", 170, 238, "", 16, "mint")
    p.frame("Take a 12-inch square of cardboard. Cut a small square out of each corner, fold up the sides, and you have an open box.")
    p.frame("Small corners make a wide, shallow tray. Big corners make a tall, skinny one. Which cut holds the **most**?", {"r": {"text": "how big should the corners be?"}})
    s = Scene("vol", "Build the formula", "The sheet with corner cuts of x. The base is 12 minus 2x on each side and the height is x. Volumes: 1 gives 100, 2 gives 128, 3 gives 108, 4 gives 64.")
    s.rect("sh", 20, 40, 144, 144, "sand", r=2); sheet(s, "a", 20, 40, 2)
    s.text("bx", 92, 118, "12 − 2x", 16, "ink"); s.text("cx", 32, 57, "x", 14, "ink")
    s.text("f", 170, 222, "", 18, "amber")
    t = table(s, "t", [216, 288], [("cut x", "holds"), ("1", "100"), ("2", "128"), ("3", "108"), ("4", "64")], y=58, gap=32, size=17, shown=0)
    s.frame("Call the cut **x**. Each side of the base loses two cuts, so the base is 12 − 2x by 12 − 2x. The height is x.")
    s.frame("Volume = base × base × height: **V = x(12 − 2x)²**.", {"f": {"text": "V = x(12 − 2x)²"}})
    s.frame("Try some. x = 1: 1 × 10 × 10 = 100. x = 2: 2 × 8 × 8 = 128. x = 3: 3 × 6 × 6 = 108. The best is somewhere near **2**. Exactly 2, or 1.9, or 2.1?", show(*t))
    q1 = inp("v4", "V = x(12 − 2x)². How many cubic inches does the box hold when x = 4?", 64, "12 − 8 = 4, so 4 × 4 × 4 = 64.", unit="cubic inches", review=False)
    V = lambda x: x * (12 - 2 * x) ** 2
    k = Scene("peak", "At the top, the slope is zero", "A graph of volume against the size of the cut. It rises to a peak at 2 and falls to zero at 6. A flat tangent line touches the peak.")
    X, Y = k.axes("a", (0, 6), (0, 160), range(7), range(0, 161, 40), xname="cut in inches", yname="cubic inches")
    k.path("cv", curve(X, Y, V, 0, 6), "mint", line=3.5)
    k.path("up", seg((X(.35), Y(V(1) - .65 * 60)), (X(1.65), Y(V(1) + .65 * 60))), "white", line=2.5, o=0); k.path("dn", seg((X(3.3), Y(V(4) + .7 * 48)), (X(4.7), Y(V(4) - .7 * 48))), "white", line=2.5, o=0)
    k.path("fl", seg((X(1.1), Y(128)), (X(2.9), Y(128))), "amber", line=3, o=0); k.ball("tp", X(2), Y(128), 7, "amber", o=0)
    k.text("ut", X(1.2) + 10, Y(80), "slope +", 14, anchor="start", o=0); k.text("dt", X(4) + 12, Y(74), "slope −", 14, anchor="start", o=0); k.text("ft", X(2) + 2, Y(142), "slope 0", 14, "amber", o=0)
    k.frame("Plot the volume. It isn't a parabola, so “halfway between the roots” won't find the top.")
    k.frame("But look at the slope. Climbing, it's positive. Coming down, it's negative.", show("up", "dn", "ut", "dt"))
    k.frame("In between, right at the top, it has to be **zero**. So to find a top, find where the **derivative is 0**.", show("fl", "tp", "ft"))
    q2 = choice("flat", "Why is the slope zero at the top of a smooth hill?", ["It has stopped rising but isn't falling yet", "The height of the curve is zero there", "The curve is at its very steepest there"], "Positive before, negative after, so zero in between.", ["The height is at its greatest. It's the slope that is 0.", "It's the flattest spot."])
    w = working("solve", "Find it exactly", "Working: V = 144x − 48x squared + 4x cubed. Its derivative is 144 − 96x + 12x squared, which factors into 12 times (x − 2)(x − 6), and is zero at 2 and 6.", "V = 144x − 48x^2 + 4x^3",
                [("slope", "144 − 96x + 12x^2"), ("", "12(x − 2)(x − 6)"), ("x", "2 or 6")],
                [("Multiply V out: (12 − 2x)² is 144 − 48x + 4x², and times x gives this.", 0), ("Power rule, piece by piece: **144 − 96x + 12x²**.", 1), ("That factors into 12(x − 2)(x − 6). Check: (x − 2)(x − 6) = x² − 8x + 12, and 12 times that matches.", 2),
                 ("A product is 0 when a piece is 0: at x = 2 or x = 6. Cutting 6 leaves no base at all, so the answer is **2 inches**, exactly.", 3)], x=122, size=18)
    q3 = inp("best", "A shop's daily profit at a price of x dollars has slope 40 − 4x. At what price is the profit greatest?", 10, "The slope is 0 when 4x = 40, so x = 10.", unit="dollars", mistakes=[{"answer": 40, "feedback": "Set the whole slope to 0: 40 − 4x = 0, so x = 10."}])
    m = Scene("minmax", "Top, bottom or neither", "Three curves with a flat spot: a hilltop, the bottom of a bowl, and a rising curve that pauses.")
    for i, (fn, c) in enumerate(((lambda v: -v * v, "mint"), (lambda v: v * v, "sky"), (lambda v: v ** 3, "sand"))):
        x0 = 66 + 104 * i
        m.path("c%d" % i, seg(*[(x0 + 34 * v, 120 - 42 * fn(v)) for v in [j / 12 - 1 for j in range(25)]]), c, line=4, o=(None if i == 0 else 0))
        m.ball("b%d" % i, x0, 120, 6, "amber", o=(None if i == 0 else 0))
        m.text("t%d" % i, x0, 204, ("a top", "a bottom", "neither")[i], 15, o=(None if i == 0 else 0)); m.text("s%d" % i, x0, 228, ("+ then −", "− then +", "+ then +")[i], 14, "amber", o=(None if i == 0 else 0))
    m.frame("A slope of 0 means “flat here”. If the slope goes from + to −, it's a **top**.")
    m.frame("From − to + is a **bottom**: the least of something, like the cheapest route or the lowest cost.", show("c1", "b1", "t1", "s1"))
    m.frame("From + to + it only paused. So after finding where the slope is 0, check each side.", show("c2", "b2", "t2", "s2"))
    q4 = choice("bottom", "A delivery route's cost has slope −5 just before a certain speed, 0 at it and +5 just after. At that speed the cost is…", ["at its lowest", "at its highest", "zero"], "Falling, flat, rising: the bottom.", ["That would be + then −.", "The slope is zero, not the cost."])
    g = graph("boxg", "Slide the cut and watch both the volume and the slope. **Find the biggest box.**", x=[-0.6, 6.6], y=[-18, 152], gridX=1, gridY=20, xLabel="cut", yLabel="holds",
              params=[{"name": "c", "label": "cut", "min": 0, "max": 6, "value": 4}], plots=[{"name": "v", "expr": "x*(12-2x)^2", "color": MINT, "domain": ["0", "6"]}, {"expr": "v(c)+12*(c-2)*(c-6)*(x-c)", "color": AMBER, "dashed": True}],
              points=[{"x": "c", "y": "v(c)", "color": AMBER, "drag": "c"}], readouts=[{"label": "holds", "expr": "v(c)", "digits": 0, "unit": "cu in"}, {"label": "slope", "expr": "12*(c-2)*(c-6)", "digits": 0}],
              goal={"expr": "abs(c-2)", "below": 0.02, "text": "The biggest box"}, explain="At a cut of 2 inches the slope is 0 and the box holds 2 × 8 × 8 = 128 cubic inches.")
    rule = cloze("rule", "To find the most or least of something, find where its derivative is {{zero}}. If the slope goes from + to −, it's a {{top}}. From − to +, a {{bottom}}.", ["one", "root"], "Flat, then check both sides.")
    back = choice("answer", "How do you know 2 inches is exactly the best cut, not just near it?", ["The slope of the volume is exactly 0 there", "It beat 1 and 3 in the table", "It's a sixth of 12"], "The derivative found it without trying every size.", ["That only shows it's near the top. 2.1 might have been better.", "True, but that's a result, not a reason."], label="Back to the box", review=False)
    pool = last(
        inp("p1", "A curve's slope is 2x − 10. At what x is it flat?", 5, "2x = 10."), inp("p2", "y = 12x − x². Its slope is 12 − 2x. What x gives the biggest y?", 6, "12 − 2x = 0 at x = 6."),
        choice("p3", "The slope goes from − to 0 to +. That spot is…", ["a bottom", "a top", "neither"], "Falling, then rising.", ["A top is + then −.", "The slope changed sign, so it did turn."]),
        tf("p4", "Wherever the slope is 0, the curve is at its highest.", False, "It could be a bottom, or just a pause in a climb."),
        inp("p5", "What is the slope of x³ − 12x at x = 2? (Its derivative is 3x² − 12.)", 0, "3 × 4 − 12 = 0: a flat spot."),
        choice("p6", "Fuel used per mile falls as you speed up, then rises again. To find the thriftiest speed, look for where…", ["its slope is 0", "it is 0", "its slope is greatest"], "The bottom of the curve is flat.", ["A car always uses some fuel.", "That's where it's getting worse fastest."]),
        inp("p7", "Profit is 60x − 3x², so its slope is 60 − 6x. Which x makes the most?", 10, "6x = 60."))
    C.lesson("box", "What's the biggest box you can fold from one sheet?", 10, "📦", "After this you can find the most or least of something by finding where its derivative is zero.",
             [p, s, q1, k, q2, w, q3, m, q4, g, rule, back] + pool,
             cards=[("optimize", "How does a derivative find the biggest or smallest value?", "At a smooth top or bottom the curve is flat, so the **derivative is 0**. Solve for that, then check each side."),
                    ("top-or-bottom", "The slope is 0 at a point. How do you tell a top from a bottom?", "**+ then −** is a top. **− then +** is a bottom. No change of sign: neither.")])


# ------------------------------------------------------------------ 5. product rule
def raise_price(C):
    p = Scene("cafe", "Dearer coffee, fewer customers", "A café sign: 4 dollars a cup, 100 cups a day, 400 dollars.")
    p.rect("c", 60, 40, 220, 120, "sand", r=14); p.text("a", 170, 82, "$4 a cup", 22, "ink"); p.text("b", 170, 114, "100 cups a day", 18, "ink"); p.text("r", 170, 200, "$400 a day", 19, "mint"); p.text("q", 170, 236, "", 16, "amber")
    p.frame("A café sells **100 cups** a day at **\\$4**. That's \\$400 a day.")
    p.frame("Prices go up a little every month, and a few customers drift away. Is the café taking in more, or less? Two things are changing at once.", {"q": {"text": "price up, customers down"}})
    s = Scene("rect", "Takings are a rectangle", "A rectangle 100 cups wide and 4 dollars tall. Raising the price adds a strip along the top; losing customers removes a strip from the side.")
    x0, y0, w, h = 60, 190, 200, 110
    s.rect("m", x0, y0 - h, w, h, "sand", r=3); s.rect("t", x0, y0 - h - 22, w, 20, "mint", r=3, o=0); s.rect("l", x0 + w - 24, y0 - h, 24, h, "coral", r=3, o=0)
    s.text("wl", x0 + w / 2, y0 + 22, "100 cups", 15); s.text("hl", x0 - 10, y0 - h / 2 + 5, "$4", 15, anchor="end")
    s.text("tt", x0 + w / 2, y0 - h - 32, "gain: 100 cups × the raise", 14, "mint", o=0); s.text("lt", 170, 240, "loss: $4 × the cups lost", 14, "coral", o=0)
    s.frame("Takings = cups × price: the area of a rectangle, 100 wide and 4 tall.")
    s.frame("Raise the price a little and you add a thin strip on top: 100 cups × the raise.", show("t", "tt"))
    s.frame("Lose a few customers and you lose a strip at the side: \\$4 × the cups lost.", show("l", "lt"))
    s.frame("The tiny corner where the strips would meet is a small change times a small change. As the changes shrink, it shrinks to nothing far faster, so ignore it.")
    q1 = inp("strip", "100 cups at \\$4. The price is going up by \\$0.10 a month. How many dollars a day does that add to takings each month, before losing any customers?", 10, "The top strip: 100 × 0.10 = 10.", unit="dollars")
    q2 = inp("side", "100 cups at \\$4. The café is losing 2 cups a day, every month. How many dollars a day does that cost each month?", 8, "The side strip: 4 × 2 = 8.", unit="dollars", review=False)
    w_ = working("rule1", "Add the two strips", "Working: takings T = price times cups. Its rate of change is price rate times cups plus price times cup rate: 0.10 times 100 plus 4 times minus 2, which is plus 2.", "takings = p × c",
                 [("change", "p′ × c + p × c′"), ("", "0.10 × 100 + 4 × (−2)"), ("", "10 − 8 = 2")],
                 [("Write p′ for how fast the price is changing, and c′ for the cups. The change in takings is **p′ × c + p × c′**: one strip plus the other.", 1), ("The price rises 0.10 a month and the cups fall by 2.", 2),
                  ("10 − 8 = **+2**. Takings are growing by \\$2 a day each month. This is the **product rule**: each part takes its turn to change while the other holds still.", 3)], x=110, size=19)
    q3 = choice("turns", "f and g are both changing. How fast does f × g change?", ["f′ × g + f × g′", "f′ × g′", "f′ + g′"], "Two strips: one for each part's change.", ["That's only the tiny corner, the part that vanishes.", "That's how a **sum** changes. A product's strips are as long as the other side."])
    v = working("check", "Check it on x³", "Working: x cubed is x squared times x. The product rule gives 2x times x plus x squared times 1, which is 3x squared, matching the power rule.", "x^3 = x^2 × x",
                [("change", "2x × x + x^2 × 1"), ("", "2x^2 + x^2"), ("", "3x^2")],
                [("Test it on something you know. x³ is x² × x. The parts change at 2x and at 1.", 1), ("The product rule gives 2x × x + x² × 1.", 2), ("That's **3x²**, just as the power rule says.", 3)], x=124)
    q4 = inp("garden", "A garden is 10 feet by 6. Its length grows 2 feet a year and its width 1 foot a year. How fast is its area growing right now?", 22, "2 × 6 + 10 × 1 = 12 + 10 = 22.", unit="square feet a year", mistakes=[{"answer": 2, "feedback": "That multiplies the two rates: only the tiny corner. Each strip is a rate times the **other** side."}, {"answer": 3, "feedback": "Each foot gained runs the whole length of the other side."}])
    q5 = choice("later", "The café now sells 80 cups a day at \\$5. The price still rises \\$0.10 a month, and it still loses 2 cups a day every month. Takings are now…", ["shrinking by \\$2 a day each month", "still growing by \\$2 a day each month", "holding steady"], "0.10 × 80 = 8 gained, 5 × 2 = 10 lost.", ["The strips changed: fewer cups gain less, dearer cups lose more.", "8 gained and 10 lost don't balance."])
    rule = cloze("rule", "Product rule: (f × g)′ = {{f′}} × g + f × {{g′}}. Each part takes a turn to change while the other {{holds still}}.", ["vanishes", "f"], "Two strips.")
    back = choice("answer", "100 cups at \\$4, price rising \\$0.10 a month, losing 2 cups a month. Are takings going up?", ["Yes, by about \\$2 a day each month", "No, because customers are leaving", "Yes, by \\$10 a day each month"], "+10 from the price, −8 from the lost cups.", ["They cost \\$8, but the raise brings in \\$10.", "That forgets the \\$8 lost with the customers."], label="Back to the café", review=False)
    pool = last(
        inp("p1", "A rectangle is 5 by 8. Only the 5 side is growing, by 1 a second. How fast is the area growing?", 8, "1 × 8 = 8: one strip, 8 long."),
        inp("p2", "f = 3, f′ = 2, g = 5, g′ = 4. How fast is f × g changing?", 22, "2 × 5 + 3 × 4 = 10 + 12."),
        choice("p3", "A farm's harvest is acres × bushels per acre. Acres are shrinking, yield is rising. The harvest…", ["could go either way", "must shrink", "must grow"], "One strip is lost and one gained.", ["A rising yield might more than make up for it.", "Losing enough land would outweigh the better yield."]),
        tf("p4", "The derivative of f × g is f′ × g′.", False, "x × x would then have slope 1 × 1 = 1, but the slope of x² is 2x."),
        inp("p5", "You earn \\$20 an hour for 40 hours. Your rate rises \\$1 a year and your hours stay the same. How much more do you earn each week, each year?", 40, "1 × 40 + 20 × 0.", unit="dollars"),
        inp("p6", "A square's sides are 10 and each grows by 1 a second. How fast is its area growing?", 20, "1 × 10 + 10 × 1. It's 2x with x = 10."),
        choice("p7", "Why can you ignore the little corner between the strips?", ["It's a tiny change times a tiny change", "It's always negative, so it cancels", "It isn't part of the new rectangle"], "0.01 × 0.01 is only 0.0001.", ["Its sign doesn't matter. Its size does.", "It's real, just far too small to count in the limit."]))
    C.lesson("raise-price", "Does raising the price bring in more?", 9, "☕", "After this you can find how fast a product changes when both its parts are changing.",
             [p, s, q1, q2, w_, q3, v, q4, q5, rule, back] + pool,
             cards=[("product-rule", "What is the product rule?", "**(f × g)′ = f′ × g + f × g′.** Picture a rectangle: each side's growth adds a strip as long as the other side."),
                    ("product-trap", "Why isn't the derivative of f × g just f′ × g′?", "f′ × g′ is only the tiny corner where the strips meet, and it vanishes. The change is the two **strips**.")])


# ------------------------------------------------------------------ 6. chain rule
def gears(C):
    def gear(sc, id, x, y, r, n, col, o=None):
        pts = []
        for i in range(n * 4):
            a = 2 * math.pi * i / (n * 4); q = r + (5 if i % 4 in (0, 1) else -2); pts.append((q * math.cos(a), q * math.sin(a)))
        sc.path(id, poly(*pts), col, x=x, y=y, o=o)
    p = Scene("bike", "One turn of the pedals", "A bike's large front gear with 40 teeth, joined by a chain to a small rear gear with 20 teeth, on a wheel.")
    p.path("wh", circle(248, 124, 74), "slate", line=5); p.path("ch", "M92 86L248 103M92 162L248 145", "white", line=2.5)
    gear(p, "g1", 92, 124, 36, 20, "mint"); gear(p, "g2", 248, 124, 18, 10, "sky")
    p.text("t1", 92, 129, "40", 16, "ink"); p.text("t2", 248, 129, "20", 13, "ink"); p.text("r", 170, 236, "", 16, "amber")
    p.frame("On a bike, the front gear has **40 teeth** and the back one **20**. The back wheel is fixed to the back gear.")
    p.frame("Turn the pedals, the chain turns the gear, the gear turns the wheel, and the wheel rolls you along. How far does one turn of the pedals take you?", {"r": {"text": "pedals → gear → road"}})
    s = Scene("chain", "Rates along a chain multiply", "Three boxes in a chain: pedals, wheel, road. Each pedal turn gives 2 wheel turns; each wheel turn gives 7 feet; so each pedal turn gives 14 feet.")
    for i, (t, c) in enumerate((("pedals", "mint"), ("wheel", "sky"), ("road", "sand"))): s.chip("c%d" % i, 14 + 112 * i, 84, 88, 48, t, c, 16)
    s.arrow("a0", 104, 108, 18, 0, "white"); s.arrow("a1", 216, 108, 18, 0, "white")
    s.text("t0", 113, 66, "× 2", 18, "amber", o=0); s.text("t1", 225, 66, "× 7 ft", 18, "amber", o=0); s.text("r", 170, 190, "", 20, "mint")
    s.frame("Each pedal turn pulls 40 teeth of chain. That's two turns of a 20-tooth gear: the wheel turns **2** times per pedal turn.", show("t0"))
    s.frame("Each wheel turn rolls you about **7 feet**.", show("t1"))
    s.frame("So one pedal turn is 2 × 7 = **14 feet**. Rates along a chain don't add. They **multiply**.", {"r": {"text": "2 × 7 = 14 feet per pedal turn"}})
    q1 = inp("bike2", "In a harder gear, each pedal turn gives {=a} wheel turns, and each wheel turn is 7 feet. How far does one pedal turn take you?", "=7*a", "{=a} × 7 = {=7*a}.", vars={"a": [3, 4]}, unit="feet", mistakes=[{"answer": "=7+a", "feedback": "Every one of those wheel turns is worth 7 feet, so multiply."}])
    q2 = inp("money", "A machine makes 5 parts a minute, and each part earns \\$3. How many dollars a minute is that?", 15, "5 × 3 = 15.", unit="dollars", review=False)
    f = Scene("inside", "A function inside a function", "The function (3x + 1) squared, shown as two stages. The inner stage triples x and adds 1; the outer stage squares the result.")
    f.rich("h", 170, 44, "y = (3x + 1)^2", 22, "amber")
    for i, (t, c) in enumerate((("x", "mint"), ("3x + 1", "sky"), ("square it", "sand"))): f.chip("c%d" % i, 14 + 112 * i, 84, 88, 48, t, c, 15)
    f.arrow("a0", 104, 108, 18, 0, "white"); f.arrow("a1", 216, 108, 18, 0, "white")
    f.text("t0", 113, 160, "rate 3", 15, "amber", o=0); f.text("t1", 236, 160, "rate 2 × (inside)", 15, "amber", o=0); f.text("r", 170, 214, "", 19, "mint")
    f.frame("Plenty of functions are chains too. In (3x + 1)², x goes into 3x + 1, and that result gets squared.")
    f.frame("The inside changes at **3** for each 1 of x.", show("t0"))
    f.frame("Squaring something changes at **2 × that something**: 2(3x + 1).", show("t1"))
    f.frame("Multiply along the chain: 2(3x + 1) × 3 = **6(3x + 1)**. This is the **chain rule**: the outside's rate times the inside's rate.", {"r": {"text": "slope = 2(3x + 1) × 3"}})
    q3 = choice("chain1", "What is the derivative of (5x + 2)²?", ["2(5x + 2) × 5", "2(5x + 2)", "2 × 5x"], "Outside: 2 × the inside. Inside: 5. Multiply them.", ["That's only the outside's rate. The inside changes at 5 per x.", "Keep the whole inside, then multiply by its rate, 5."])
    q4 = inp("chain2", "The derivative of (2x + 1)³ is 3(2x + 1)² × 2. What is the slope at x = 1?", 54, "The inside is 3: 3 × 9 × 2 = 54.", mistakes=[{"answer": 27, "feedback": "Don't forget the inside's own rate: times 2."}])
    b = Scene("spill", "Rates you can't see directly", "A round oil slick with its radius growing 2 feet a minute. Its area, pi r squared, grows at 2 pi r times 2.")
    b.ball("b", 96, 124, 56, "slate"); b.path("rd", "M96 124H152", "amber", line=2.5); b.text("rt", 122, 118, "r", 16, "amber")
    ids = b.lines("l", 176, 74, ["area = πr²", "its rate: 2πr × r′", "r = 10, r′ = 2:", "2π × 10 × 2 = 40π"], size=16, gap=32, shown=1)
    b.frame("An oil slick spreads in a circle, its radius growing **2 feet a minute**. How fast is the **area** growing? Area depends on the radius, and the radius on time: a chain.")
    b.frame("Area πr² changes at 2πr per foot of radius. The radius changes at r′ feet a minute. Multiply.", show(ids[1]))
    b.frame("When the radius is 10 feet: 2π × 10 × 2 = 40π, about **126 square feet** a minute. The same steady spread covers more each minute, because the rim is longer.", show(ids[2], ids[3]))
    q5 = choice("slick", "The slick's radius keeps growing 2 feet a minute. When the radius is 20 feet instead of 10, the area is growing…", ["twice as fast", "just as fast", "four times as fast"], "2πr × 2: double r and the rate doubles.", ["The rim is longer now, so each foot outward covers more.", "The area itself is 4 times as big. Its rate goes with r, not r²."])
    rule = cloze("rule", "Chain rule: when one thing drives another, their rates {{multiply}}. For a function inside a function: the {{outside}}'s rate × the {{inside}}'s rate.", ["add", "area"], "Pedals, wheel, road.")
    back = choice("answer", "40 teeth in front, 20 behind, 7 feet per wheel turn. How far does one pedal turn take you?", ["14 feet", "9 feet", "3.5 feet"], "2 wheel turns × 7 feet.", ["Rates along a chain multiply: 2 × 7.", "The small gear turns **more** often than the big one, not less."], label="Back to the bike", review=False)
    pool = last(
        inp("p1", "y grows 4 times as fast as u, and u grows 3 times as fast as x. How many times as fast as x does y grow?", 12, "4 × 3."),
        choice("p2", "What is the derivative of (x + 7)²?", ["2(x + 7)", "2x", "2(x + 7) × 7"], "The inside's rate is 1, so it changes nothing.", ["Keep the inside whole: x + 7.", "The inside changes at 1 per x, not 7."]),
        inp("p3", "It gets 3 °F colder for each 1,000 feet you climb. A balloon climbs 2,000 feet an hour. How many degrees colder does it get each hour?", 6, "3 per thousand × 2 thousand.", unit="°F"),
        inp("p4", "What is the slope of (3x)² at x = 1? (Use the chain rule: 2(3x) × 3.)", 18, "2 × 3 × 3 = 18. Check: (3x)² is 9x², and its slope is 18x."),
        tf("p5", "The derivative of (4x + 1)² is 2(4x + 1).", False, "It's missing the inside's rate: times 4."),
        choice("p6", "A car uses 1 gallon every 30 miles and drives 60 miles an hour. How fast does it burn fuel?", ["2 gallons an hour", "30 gallons an hour", "Half a gallon an hour"], "1/30 gallon a mile × 60 miles an hour.", ["That's 60 − 30. Rates in a chain multiply.", "It covers 60 miles each hour: two gallons' worth."]),
        inp("p7", "Gear A turns twice for each turn of B. B turns 5 times for each turn of C. How many times does A turn for one turn of C?", 10, "2 × 5."))
    C.lesson("gears", "How far does one turn of the pedals take you?", 9, "🚲", "After this you can multiply rates along a chain, and find the slope of a function inside a function.",
             [p, s, q1, q2, f, q3, q4, b, q5, rule, back] + pool,
             cards=[("chain-rule", "What is the chain rule?", "Rates along a chain **multiply**. For a function inside a function: the outside's rate × the inside's rate. (3x + 1)² → 2(3x + 1) × 3."),
                    ("chain-why", "Each pedal turn makes 2 wheel turns, and each wheel turn is 7 feet. Why multiply, not add?", "Every one of the 2 wheel turns brings its own 7 feet: 2 × 7 = **14 feet**.")])


# ------------------------------------------------------------------ 7. e
def natural(C):
    p = Scene("bank", "100 percent interest", "One dollar at 100 percent a year becomes 2 dollars after a year. Paid twice a year it becomes 2.25.")
    p.chip("a", 40, 60, 110, 60, "$1", "sand", 22); p.arrow("ar", 160, 90, 26, 0); p.chip("b", 200, 60, 110, 60, "$2", "mint", 22)
    p.text("t", 170, 40, "100% a year, paid once", 15, "amber"); p.text("r", 170, 190, "", 16, "mint")
    p.frame("Imagine a bank that pays **100%** interest a year. Your \\$1 becomes \\$2.")
    p.frame("Another bank offers the same 100%, but split up and paid more often: monthly, daily, every second. Interest earns interest. Could \\$1 grow without limit?", {"r": {"text": "pay it more and more often?"}})
    s = Scene("often", "Pay it more often", "A table. Paid once: 2.00. Twice: 2.25. Monthly: 2.61. Daily: 2.71. Every second: 2.718. The totals close in on a number.")
    t = table(s, "t", [100, 246], [("paid", "$1 becomes"), ("once", "2.00"), ("twice", "2.25"), ("monthly", "2.61"), ("daily", "2.71"), ("every second", "2.718…")], y=40, gap=32, size=17, shown=2)
    s.text("r", 170, 242, "", 17, "amber")
    s.frame("Paid once: 1 × 2 = **\\$2**.")
    s.frame("Paid twice, 50% each time: 1 × 1.5 × 1.5 = **\\$2.25**. The second payment is taken on \\$1.50.", show(t[2]))
    s.frame("Monthly gives \\$2.61, daily \\$2.71. More often always helps, but by less and less.", show(t[3], t[4]))
    s.frame("Every second: \\$2.718. It's closing in on a limit: 2.71828… The number is called **e**. Even paid nonstop, \\$1 can't pass \\$2.72.", mg(show(t[5]), {"r": {"text": "the limit: e ≈ 2.718"}}))
    q1 = inp("twice", "\\$100 at 100% a year, paid as 50% twice a year. How much after one year?", 225, "100 → 150 → 225.", unit="dollars", mistakes=[{"answer": 200, "feedback": "The second 50% is taken on \\$150, not \\$100."}])
    q2 = choice("limit-e", "Paying interest more and more often makes the total…", ["close in on about 2.718 times", "grow and grow without any limit", "stay at exactly double"], "Each split helps less than the last.", ["Each step up adds less than the one before, and the total settles.", "Interest on interest adds a bit more than double."], review=False)
    sl = Scene("own", "Its own slope", "A graph of e to the x. At height 1 its slope is 1, at height 2 its slope is 2, and at height 4 its slope is 4.")
    X, Y = sl.axes("a", (0, 2), (0, 8), (0, .5, 1, 1.5, 2), range(0, 9, 2), xname="x", yname="height", xfmt=lambda v: str(v))
    E_ = math.exp
    sl.path("cv", curve(X, Y, E_, 0, 2.05), "mint", line=3.5)
    for i, h in enumerate((1, 2, 4)):
        x = math.log(h); d = .26
        a, b = max(0, x - d), x + d
        sl.path("t%d" % i, seg((X(a), Y(h + h * (a - x))), (X(b), Y(h + h * (b - x)))), "amber", line=3, o=(None if i == 0 else 0)); sl.ball("b%d" % i, X(x), Y(h), 6, "amber", o=(None if i == 0 else 0))
        sl.text("l%d" % i, X(x) + 12, Y(h) + 20, "slope %d" % h, 14, "amber", anchor="start", o=(None if i == 0 else 0))
    sl.frame("Now graph " + P("e", "x") + ": steady, nonstop growth. At the start its height is 1, and its slope is **1**.")
    sl.frame("Where its height is 2, its slope is **2**.", show("t1", "b1", "l1"))
    sl.frame("Where its height is 4, its slope is **4**. The curve is always growing at exactly the rate of what's already there. " + P("e", "x") + " is **its own derivative**.", show("t2", "b2", "l2"))
    sl.frame("That's why it's everywhere. Bacteria, savings, a rumor: the more there is, the faster it grows. Things like that follow e.")
    q3 = inp("ownslope", "At some point the curve " + P("e", "x") + " is 7 high. What is its slope there?", 7, "It's its own derivative: height and slope are always equal.")
    q4 = choice("which-e", "Which of these grows at a rate that matches its own size?", ["A colony of bacteria with plenty of food", "A tank filled by a steady tap", "A child's height"], "Twice the bacteria, twice as many dividing.", ["The tap runs just as fast however full the tank is: a straight line.", "Children don't grow faster the taller they are."])
    r = Scene("rate", "Any rate, any time", "The formula for nonstop growth: start times e to the rate times time. Doubling takes about 0.69 divided by the rate.")
    r.rich("f", 170, 56, "amount = start × e^rt", 21, "amber")
    ids = r.eqlines("l", 128, 112, [("rate 5%", "r = 0.05"), ("e^0.69", "2"), ("rt = 0.69", "doubled"), ("t", "0.69 ÷ 0.05 ≈ 14")], size=18, gap=36, sign="→")
    r.frame("For any rate r and time t, nonstop growth gives **start × e to the power rt**. A 5% yearly rate is r = 0.05.", show(ids[0]))
    r.frame(P("e", "0.69") + " is about 2. So anything growing this way has **doubled** when rt reaches 0.69.", show(ids[1], ids[2]))
    r.frame("At 5%, that's 0.69 ÷ 0.05, about 14 years. It's the **rule of 72** again: 72 is close to 69, and easier to divide.", show(ids[3]))
    r.frame("Asking “what power of e gives 2?” is a logarithm. It's written **ln**, the natural log: ln 2 ≈ 0.69.")
    q5 = choice("ln", "What does ln 10 ask?", ["What power of e makes 10?", "What is e times 10?", "How many tens make e?"], "It's a logarithm that counts in e's instead of tens. ln 10 ≈ 2.3.", ["A logarithm finds a power, not a product.", "It's the other way around: how many e's, multiplied, make 10."])
    g = graph("steps", "The dots show \\$1 at 100% interest, split into n payments. The line is e. **Split it enough times to pass \\$2.70.**", x=[-8, 128], y=[1.85, 2.85], gridX=20, gridY=0.2, xLabel="payments", yLabel="dollars",
              params=[{"name": "n", "label": "splits", "min": 1, "max": 120, "value": 2, "step": 1, "digits": 0}], plots=[{"name": "c", "expr": "(1+1/x)^x", "color": MINT, "domain": ["1", "128"]}, {"expr": "e", "color": AMBER, "dashed": True}],
              points=[{"x": "n", "y": "c(n)", "color": AMBER, "drag": "n"}], readouts=[{"label": "$1 becomes", "expr": "c(n)", "digits": 3}], goal={"expr": "c(n)", "above": 2.7, "text": "Pass 2.70"},
              explain="It takes about 74 payments to pass 2.70. Going on forever only reaches 2.718…")
    rule = cloze("rule", "{{e}} ≈ 2.718 is what nonstop 100% growth turns 1 into. The function $e^{x}$ is its own {{derivative}}: it always grows as fast as it is {{big}}.", ["π", "old"], "The more there is, the faster it grows.")
    back = choice("answer", "Why does e turn up wherever things grow by themselves?", ["It describes growth whose speed matches its size at every moment", "It's the biggest growth rate possible", "It was chosen as a round number for banks"], "Height equals slope: that's $e^{x}$.", ["Any rate is possible. e is about growing nonstop, at whatever rate.", "2.71828… is anything but round. It falls out of the limit."], label="Back to the bank", review=False)
    pool = last(
        inp("p1", "A curve is its own derivative. Its height is 12. What is its slope?", 12, "Height and slope are equal."),
        choice("p2", "About how big is e?", ["2.718", "3.142", "1.618"], "2.71828…", ["That's π.", "That's the golden ratio."]),
        inp("p3", "\\$200 at 100% a year, paid as 50% twice. How much after a year?", 450, "200 → 300 → 450.", unit="dollars"),
        tf("p4", "\\$1 at 100% interest, compounded every single second, becomes thousands of dollars in a year.", False, "It becomes about \\$2.72. The limit is e."),
        choice("p5", "ln is a logarithm that counts…", ["how many e's are multiplied", "how many 10s are multiplied", "how many 2s are multiplied"], "The natural logarithm: base e.", ["That's plain log.", "That's log base 2."]),
        inp("p6", "Something grows nonstop at 10% a year, r = 0.1. Doubling needs rt ≈ 0.7. About how many years is that?", 7, "0.7 ÷ 0.1 = 7.", unit="years"),
        choice("p7", "A population's growth rate is always 3% of its size. Its graph is…", ["an exponential curve", "a straight line", "a parabola"], "Its slope goes with its height.", ["A line's slope never changes.", "A parabola's slope goes with x, not with its own height."]))
    C.lesson("natural", "Why does e turn up in growth?", 10, "🌱", "After this you can say what e is, why $e^{x}$ is its own derivative, and where ln comes from.",
             [p, s, q1, q2, sl, q3, q4, r, q5, g, rule, back] + pool,
             cards=[("e", "What is the number e?", "About **2.718**: what 1 becomes after growing at 100% nonstop. It's the limit of paying interest more and more often."),
                    ("e-derivative", "What is special about the function eˣ?", "It is **its own derivative**: its slope always equals its height. The more there is, the faster it grows.")])


# ------------------------------------------------------------------ 8. review
def change_mix(C):
    p = Scene("launch", "Launch day", "A model rocket on a launch pad.")
    p.path("gr", "M16 206H324", "white", line=2.5); p.rect("pad", 130, 196, 80, 10, "slate", r=3)
    p.path("bd", rr(156, 96, 28, 92, 6), "sky"); p.path("ns", poly((156, 100), (184, 100), (170, 58)), "coral"); p.path("fn", poly((156, 160), (138, 192), (156, 188)) + poly((184, 160), (202, 192), (184, 188)), "coral")
    p.text("r", 170, 240, "a school rocket club's launch day", 15)
    p.frame("A school rocket club: rockets, a parachute, a T-shirt stand and a video that takes off.")
    p.frame("Every question uses this unit: limits, slopes, the power, product and chain rules, tops and bottoms, and e.")
    qs = [
        inp("avgr", "A rocket has climbed 4t² feet after t seconds. What is its average speed from t = 1 to t = 3?", 16, "36 − 4 = 32 feet in 2 seconds.", unit="feet per second"),
        inp("instr", "Height 4t² has speed 8t. How fast is the rocket going at t = 3?", 24, "8 × 3.", unit="feet per second"),
        inp("top", "Its engine off, the rocket's height is 160t − 16t², so its speed is 160 − 32t. After how many seconds is it highest?", 5, "The speed is 0 when 32t = 160.", unit="seconds"),
        inp("deriv", "Find the derivative of 2x³ + 6x.", "6x^2 + 6", "2 × 3x² = 6x², and 6x gives 6.", math=True),
        choice("shirts", "The stand's profit has slope +30 at a price of \\$10, 0 at \\$14 and −30 at \\$18. The best price is…", ["\\$14", "\\$10", "\\$18"], "+ then −, so the flat spot is the top.", ["Profit is still climbing at \\$10.", "Profit is already falling by \\$18."]),
        inp("chute", "The parachute slows the rocket by 3 feet a second for each square foot of cloth, and 4 square feet open each second. How much speed does it lose each second?", 12, "3 × 4: rates along a chain multiply.", unit="feet per second", review=False),
        inp("sales", "They sell 50 shirts at \\$10. The price rises \\$1 an hour while sales fall by 3 shirts an hour. How fast are takings changing, in dollars?", 20, "1 × 50 + 10 × (−3) = 50 − 30.", unit="dollars an hour", mistakes=[{"answer": -3, "feedback": "Don't multiply the two rates. Each strip is a rate times the **other** amount."}]),
        choice("video", "The video's views always grow at 20% of the total so far. What kind of curve is that?", ["Exponential, built on e", "A straight line", "A parabola"], "It grows as fast as it is big.", ["A line adds the same amount each hour.", "Its slope goes with its own size, not with time."], review=False),
    ]
    pool = last(
        inp("p1", "What is the derivative of x²?", "2x", "Power down, one off.", math=True), inp("p2", "4.1, 4.01, 4.001, … What is the limit?", 4, "They close in on 4."),
        choice("p3", "f′ = 0 with − before and + after. That's…", ["a bottom", "a top", "a mistake"], "Falling, then rising.", ["A top is + then −.", "It's fine: a flat spot between."]),
        inp("p4", "The slope of a curve is 3x − 12. Where is it flat?", 4, "3x = 12."),
        choice("p5", "The derivative of (2x + 5)² is…", ["2(2x + 5) × 2", "2(2x + 5)", "(2)²"], "Outside's rate times inside's rate.", ["Times the inside's rate, 2.", "The inside stays whole."]),
        tf("p6", "eˣ is its own derivative.", True, "Its slope is always its height."),
        inp("p7", "What is the derivative of 9x + 100?", 9, "A line's slope. The 100 drops out."))
    C.lesson("change-mix", "Launch day", 7, "🚀", "A mixed review. After this you can choose the right rule for a rate, a slope, or the best of something.", [p] + qs + pool)


def build(C):
    C.unit("change", "How fast?", "Calculus, part one: the speed of anything at any instant, and how to find the most and the least.")
    for f in (speedometer, skate, landing, box, raise_price, gears, natural, change_mix): f(C)
