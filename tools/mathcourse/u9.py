"""Unit 9 · How much altogether?: integrals, the fundamental theorem, volumes and endless sums."""
from kit import *


# ------------------------------------------------------------------ 1. area under a speed graph
def trip(C):
    p = Scene("broken", "The odometer is broken", "A car's trip shown as a speed graph; the distance is unknown.")
    p.rect("cd", 40, 40, 260, 74, "slate", r=14); p.text("a", 58, 72, "speed: recorded all day", 16, anchor="start"); p.text("b", 58, 98, "distance: broken", 16, "coral", anchor="start")
    p.text("r", 170, 172, "", 19, "amber")
    p.frame("Your car logged its **speed** all day. But the odometer, which counts the miles, was broken.")
    p.frame("Can you get the distance back from the speeds alone?", {"r": {"text": "speed → distance?"}})
    s = Scene("steady", "Distance is an area", "A graph of speed against time: 60 miles an hour for 2 hours, then 30 for 1 hour. The shaded areas are 120 and 30 miles.")
    X, Y = s.axes("a", (0, 4), (0, 80), range(5), range(0, 81, 20), xname="hours", yname="miles an hour")
    R = lambda a, b, h: poly((X(a), Y(0)), (X(a), Y(h)), (X(b), Y(h)), (X(b), Y(0)))
    s.path("f1", R(0, 2, 60), "sky", o=0); s.path("f2", R(2, 3, 30), "sand", o=0)
    s.path("l1", "M{} {}H{}".format(X(0), f1(Y(60)), f1(X(2))), "mint", line=4); s.path("l2", "M{} {}H{}".format(f1(X(2)), f1(Y(30)), f1(X(3))), "mint", line=4, o=0)
    s.text("t1", X(1), Y(26), "60 × 2 = 120", 16, "ink", o=0); s.text("t2", X(2.5), Y(12), "30", 16, "ink", o=0)
    s.frame("Two hours at a steady 60 miles an hour. Speed is the height, time runs along.")
    s.frame("Distance = speed × time = 60 × 2 = **120 miles**. But height × width is also the **area** of the block under the line.", show("f1", "t1"))
    s.frame("Then one hour at 30: another block, 30 more miles. The whole trip is the whole area: **150 miles**.", show("f2", "l2", "t2"))
    q1 = inp("blocks", "You drive {=a} hours at 50 miles an hour, then 1 hour at 20. How far is that altogether?", "=50*a+20", "50 × {=a} = {=50*a}, plus 20.", vars={"a": [2, 3, 4]}, unit="miles")
    t = Scene("ramp", "Speeding up", "A graph of speed rising in a straight line from 0 to 80 feet a second over 10 seconds. The area under it is a triangle of 400 feet.")
    X, Y = t.axes("a", (0, 10), (0, 100), range(0, 11, 2), range(0, 101, 20), xname="seconds", yname="feet a second")
    t.path("fl", poly((X(0), Y(0)), (X(10), Y(80)), (X(10), Y(0))), "sky", o=0); t.path("bx", "M{} {}V{}H{}".format(X(0), f1(Y(0)), f1(Y(80)), f1(X(10))), "white", line=1.5, o=0)
    t.path("ln", seg((X(0), Y(0)), (X(10), Y(80))), "mint", line=4); t.text("n", X(7), Y(20), "400 ft", 17, "ink", o=0)
    t.frame("Now a car speeds up steadily, from 0 to 80 feet a second in 10 seconds. There's no single speed to multiply by.")
    t.frame("The area still works. It's a triangle: half of the 10 × 80 box, so **400 feet**.", show("fl", "bx", "n"))
    t.frame("Makes sense: its average speed was 40 feet a second, and 40 × 10 = 400.")
    q2 = inp("tri", "A sprinter speeds up steadily from 0 to 30 feet a second over 4 seconds. How far do they run in that time?", 60, "Half of 4 × 30: half of 120.", unit="feet", mistakes=[{"answer": 120, "feedback": "That's the whole box, as if they ran at 30 from the start. The triangle is half."}])
    q3 = choice("units", "A graph shows water flowing from a hose: gallons a minute up, minutes along. What is the area under it?", ["Gallons that came out", "How fast the flow is changing", "Minutes the hose ran"], "Gallons a minute × minutes = gallons.", ["That's the graph's slope.", "That's just the width."])
    b = Scene("neg", "Going backward", "A speed graph that goes above zero and then below it. The area above counts forward and the area below counts backward.")
    b.path("ax", "M40 130H316M40 34V226", "white", line=2); b.path("f1", rr(40, 60, 120, 70, 0.1), "sky"); b.path("f2", rr(160, 130, 80, 35, 0.1), "coral", o=0)
    b.path("l1", "M40 60H160", "mint", line=4); b.path("l2", "M160 165H240", "mint", line=4, o=0); b.text("t1", 100, 100, "+90", 17, "ink"); b.text("t2", 200, 153, "−30", 17, "ink", o=0); b.text("r", 170, 24, "", 16, "amber")
    b.frame("Forward at 30 feet a second for 3 seconds: 90 feet.")
    b.frame("Then reverse at 15 for 2 seconds. Negative speed puts the area **below** the axis, and it counts as −30.", show("f2", "l2", "t2"))
    b.frame("You end up 90 − 30 = **60 feet** from where you started.", {"r": {"text": "90 − 30 = 60 feet away"}})
    q4 = inp("back1", "An elevator rises at 8 feet a second for 5 seconds, then comes down at 8 feet a second for 2 seconds. How far is it from where it started?", 24, "8 × 5 = 40 up, 8 × 2 = 16 down: 40 − 16.", unit="feet", mistakes=[{"answer": 56, "feedback": "That's the total distance traveled. Coming down counts as minus."}])
    g = graph("area", "The car speeds up by 6 feet a second every second. The shaded area is how far it has gone. **Slide the time until it has gone 75 feet.**", x=[-0.7, 8.6], y=[-7, 54], gridX=1, gridY=10, xLabel="seconds", yLabel="ft/s",
              params=[{"name": "t", "label": "time", "min": 0, "max": 8, "value": 1}], plots=[{"name": "v", "expr": "6x", "color": MINT, "domain": ["0", "8.6"]}], shade=[{"fn": "v", "from": "0", "to": "t", "color": "sky"}], points=[{"x": "t", "y": "v(t)", "color": AMBER, "drag": "t"}],
              readouts=[{"label": "distance", "expr": "3*t^2", "digits": 0, "unit": "ft"}], goal={"expr": "3*t^2", "equals": 75, "tolerance": 0.7, "text": "75 feet"}, explain="At 5 seconds the speed is 30, and half of 5 × 30 is 75.")
    rule = cloze("rule", "The {{area}} under a speed graph is the {{distance}} covered. Area below the axis counts as {{negative}}.", ["slope", "time"], "Rate × time, added up.")
    back = choice("answer", "How do you get the miles back from a day's record of speeds?", ["Find the area under the speed graph", "Find the slope of the speed graph", "Take the highest speed times the hours"], "Each stretch of time adds speed × time, and that's area.", ["The slope tells you acceleration.", "You weren't at top speed all day."], label="Back to the car", review=False)
    pool = last(
        inp("p1", "3 hours at 40 miles an hour, then 2 hours at 60. How many miles?", 240, "120 + 120.", unit="miles"), inp("p2", "A car brakes steadily from 60 feet a second to 0 in 4 seconds. How far does it travel?", 120, "Half of 4 × 60.", unit="feet"),
        choice("p3", "A graph shows dollars earned per hour against hours worked. The area under it is…", ["your total pay", "your raise", "your hourly rate"], "Dollars per hour × hours.", ["That's its slope.", "That's its height."]),
        inp("p4", "A tap runs at 2 gallons a minute for 10 minutes, then 5 gallons a minute for 4. How many gallons?", 40, "20 + 20.", unit="gallons"),
        tf("p5", "If a speed graph is flat, the car isn't moving.", False, "Flat means steady speed. Only a line at 0 means parked."),
        inp("p6", "You walk east at 4 feet a second for 10 seconds, then west at 4 feet a second for 10 seconds. How far are you from the start?", 0, "40 − 40.", unit="feet"),
        choice("p7", "Two cars take 10 seconds. One holds 50 feet a second. The other speeds up steadily from 0 to 100. Who goes further?", ["Neither: they tie", "The one that reaches 100", "The steady one"], "50 × 10 = 500, and half of 10 × 100 = 500.", ["It spent the first half going slower than 50.", "The other makes up all the lost ground."]))
    C.lesson("trip", "How far did you go, with a broken odometer?", 8, "🛣️", "After this you can read a total off a graph of a rate, as the area under it.",
             [p, s, q1, t, q2, q3, b, q4, g, rule, back] + pool,
             cards=[("area-total", "What does the area under a rate graph tell you?", "The **total**. Speed against time: distance. Gallons a minute against minutes: gallons."), ("neg-area", "What does area **below** the axis mean on a speed graph?", "Going backward. It counts as **negative**.")])


# ------------------------------------------------------------------ 2. slices
def rain(C):
    f = lambda x: x * x
    p = Scene("storm", "A storm that builds", "A cloud with rain and an empty rain gauge.")
    p.path("cl", circle(120, 72, 30) + circle(158, 58, 38) + circle(200, 74, 30), "slate"); p.dots("dr", [[104, 126], [132, 140], [160, 124], [188, 142], [214, 126], [118, 168], [146, 176], [174, 166], [202, 178]], 9, 4.5, "sky")
    p.rect("gg", 262, 100, 34, 104, "white", r=6, line=2.5); p.text("r", 170, 236, "rate = t² mm an hour", 18, "amber")
    p.frame("A storm keeps getting heavier. After t hours, rain is falling at **t²** millimeters an hour: 1 at one hour, 4 at two, 9 at three.")
    p.frame("How much rain falls in the first 3 hours? It's the area under the graph. But the top is **curved**, and there's no simple formula for that shape.")
    def slices(n, side):
        h = 3 / n
        return "".join(poly((X(i * h) + .4, Y(0)), (X(i * h) + .4, Y(f((i + side) * h))), (X((i + 1) * h) - .4, Y(f((i + side) * h))), (X((i + 1) * h) - .4, Y(0))) for i in range(n) if (i + side) > 0)
    s = Scene("bars", "Cut it into slices", "The area under y = t squared from 0 to 3, filled with bars. Three bars give 5 or 14. Six give about 6.9 or 11.4. Thirty give about 8.6 or 9.5.")
    X, Y = s.axes("a", (0, 3), (0, 10), range(4), range(0, 11, 2), xname="hours", yname="mm an hour")
    s.path("h3", slices(3, 1), "sand", o=0); s.path("l3", slices(3, 0), "sky", o=0); s.path("l6", slices(6, 0), "sky", o=0); s.path("l30", slices(30, 0), "sky", o=0)
    s.path("cv", curve(X, Y, f, 0, 3), "mint", line=3.5); s.text("r", X(.12), Y(9.1), "", 16, "amber", anchor="start"); s.text("r2", X(.12), Y(7.7), "", 16, anchor="start")
    s.frame("You do know rectangles. Cut the 3 hours into three slices, and pretend the rate stays put during each one.")
    s.frame("Use the rate at the **start** of each hour: 0 + 1 + 4 = **5** mm. Too little, because the rain was building the whole time.", mg(show("l3"), {"r": {"text": "too little: 5"}}))
    s.frame("Use the rate at the **end** of each hour: 1 + 4 + 9 = **14**. Too much. The truth is trapped in between.", mg(show("h3"), {"r2": {"text": "too much: 14"}}))
    s.frame("Now use half-hour slices. Too little: about 6.9. Too much: about 11.4. The gap is closing.", mg(hide("h3", "l3"), show("l6"), {"r": {"text": "too little: 6.9"}, "r2": {"text": "too much: 11.4"}}))
    s.frame("Thirty slices: 8.6 and 9.5. The bars hug the curve. Keep going, and both close in on **9 mm**.", mg(hide("l6"), show("l30"), {"r": {"text": "too little: 8.6"}, "r2": {"text": "too much: 9.5"}}))
    q1 = inp("lower", "Water flows at t² gallons an hour. Estimate the total from hour 0 to hour 4 with 1-hour slices, using the rate at the **start** of each hour.", 14, "0 + 1 + 4 + 9 = 14.", unit="gallons", mistakes=[{"answer": 30, "feedback": "That uses the end of each hour: 1 + 4 + 9 + 16."}])
    q2 = choice("thin", "Why do thinner slices give a better answer?", ["The rate barely changes within a thin slice", "Thin slices have less area", "There's less adding up to do"], "So pretending it's constant costs almost nothing.", ["Each has less, but there are more of them.", "There's more adding, not less."])
    n = Scene("sign", "The sign for it", "The integral of t squared from 0 to 3 is 9. The stretched S stands for sum, t squared is the height of a slice, and dt its width.")
    n.text("S", 92, 128, "∫", 84, "mint"); n.text("t", 116, 66, "3", 16); n.text("b", 116, 160, "0", 16); n.rich("h", 128, 118, "t^2", 34, "sky", anchor="start"); n.text("w", 178, 118, "dt", 34, "sand", anchor="start"); n.text("e", 228, 118, "= 9", 34, anchor="start")
    n.text("r", 170, 210, "", 16, "amber")
    n.frame("The answer the slices close in on is called the **integral**. It has its own sign, read “the integral from 0 to 3 of t² dt”.")
    n.frame("The ∫ is a stretched **S**, for sum. It says: add up every slice from 0 to 3.", {"r": {"text": "∫ : add up all the slices"}})
    n.frame("**t²** is a slice's height. **dt** is its width: a tiny bit of t. Height × width, added up.", {"r": {"text": "height × tiny width"}})
    q3 = match("parts", "Match each part of the integral sign to its meaning.", [("∫", "Add up the slices"), ("t²", "Height of a slice"), ("dt", "Width of a slice"), ("0 and 3", "Where to start and stop")], "Sum of heights × tiny widths, from start to stop.")
    g = graph("slices", "The bars sit under y = x². **Add slices until the bars hold more than 8.7 of the 9.**", x=[-0.25, 3.3], y=[-1.3, 10.4], gridX=1, gridY=2, params=[{"name": "n", "label": "slices", "min": 1, "max": 60, "value": 3, "step": 1, "digits": 0}],
              plots=[{"name": "f", "expr": "x^2", "color": MINT, "domain": ["0", "3"]}], riemann=[{"fn": "f", "from": "0", "to": "3", "n": "n", "rule": "left", "color": "sky"}], readouts=[{"label": "bars hold", "expr": "4.5*(n-1)*(2n-1)/n^2", "digits": 2}],
              goal={"expr": "4.5*(n-1)*(2n-1)/n^2", "above": 8.7, "text": "More than 8.7"}, explain="It takes about 45 slices. The gap keeps shrinking, but slicing is slow. The next lesson has the shortcut.")
    q4 = choice("which-int", "A pump's flow is r(t) gallons a minute. What does the integral of r from 0 to 10 tell you?", ["The gallons pumped by minute 10", "The flow at exactly minute 10", "The average flow over 10 minutes"], "Rate × tiny time, added up over 10 minutes.", ["That's r(10), one height.", "You'd get that by dividing the integral by 10."])
    rule = cloze("rule", "An {{integral}} is the limit of adding up thin slices: each one's {{height}} × its tiny {{width}}.", ["derivative", "slope"], "Rectangles, thinner and thinner.")
    back = choice("answer", "How do you measure an area with a curved top?", ["Fill it with thin rectangles, and see what the total closes in on", "Multiply the width by the height at the very middle", "Measure all the way around the edge and square it"], "That limit is the integral.", ["A good guess, but the slices get it exactly.", "The distance around doesn't tell you what's inside."], label="Back to the storm", review=False)
    pool = last(
        inp("p1", "Estimate the area under y = x² from 0 to 3 with three slices, using the right-hand heights 1, 4 and 9.", 14, "1 + 4 + 9."), inp("p2", "Slices are 0.5 wide, with heights 2, 4 and 6. What is their total area?", 6, "0.5 × 12 = 6.", mistakes=[{"answer": 12, "feedback": "Each height is multiplied by the width, 0.5."}]),
        choice("p3", "Your under-estimate is 19.8 and your over-estimate is 20.3. The true area is…", ["between them", "exactly 20", "bigger than both"], "Trapped from both sides.", ["Likely close, but you only know it's between.", "The over-estimate is too big."]),
        tf("p4", "The ∫ sign comes from the letter S, for “sum”.", True, "Leibniz stretched it in the 1670s."),
        choice("p5", "You want the total electricity used in a day from a graph of power against time. You need…", ["the integral", "the slope", "the highest point"], "Power × time, added up.", ["That's how fast the demand is changing.", "That's the peak demand."]),
        inp("p6", "What is the integral of the constant 5 from 0 to 4?", 20, "A 4 by 5 rectangle."),
        choice("p7", "Medical scanners build a 3D picture from thin flat ones. What idea is that?", ["Adding up slices", "Finding a slope", "Taking a limit of speeds"], "Volume from thin slices.", ["Slopes are about change.", "There's no speed here. It's about the whole made of slices."]))
    C.lesson("rain", "How much rain fell in the storm?", 9, "🌧️", "After this you can estimate an area with slices and read the integral sign.",
             [p, s, q1, q2, n, q3, g, q4, rule, back] + pool,
             cards=[("integral", "What is an integral?", "The limit of **adding up thin slices**: height × tiny width. It gives a total, such as the area under a curve."), ("dx", "In ∫ f(x) dx, what are f(x) and dx?", "**f(x)** is a slice's height and **dx** its tiny width. The ∫, a stretched S, says to add them all.")])


# ------------------------------------------------------------------ 3. fundamental theorem
def odometer(C):
    p = Scene("dash", "Two dials", "A dashboard with a speedometer and an odometer.")
    p.chip("a", 24, 66, 136, 80, "speedometer", "sky", 18); p.chip("b", 180, 66, 136, 80, "odometer", "sand", 18); p.text("a2", 92, 170, "how fast", 15); p.text("b2", 248, 170, "how far", 15)
    p.text("r", 170, 222, "", 17, "amber")
    p.frame("Two dials. The speedometer shows how fast. The odometer adds up how far.")
    p.frame("From how far, a **slope** gives you how fast. From how fast, an **area** gives you how far. Are slope and area opposites? If so, you could skip the slices.", {"r": {"text": "slope undoes area?"}})
    s = Scene("grow", "Grow the area a little", "The area under a curve up to x. Moving x along a tiny step adds a thin strip as tall as the curve there.")
    X = lambda v: 40 + v * 44; Y = lambda v: 200 - v * 22; f = lambda x: 1.6 + .75 * x + .5 * math.sin(x)
    reg = lambda a, b: poly((X(a), Y(0)), *[(X(a + (b - a) * i / 20), Y(f(a + (b - a) * i / 20))) for i in range(21)], (X(b), Y(0)))
    s.path("ar", reg(0, 4), "sky"); s.path("st", reg(4.03, 4.35), "amber", o=0); s.path("ax", "M40 24V200H320", "white", line=2); s.path("cv", curve(X, Y, f, 0, 6), "mint", line=3.5)
    s.text("t", X(2), Y(1), "area so far", 16, "ink"); s.text("x", X(4), 218, "x", 15); s.text("h", X(4.55), Y(2.2), "", 15, "amber", anchor="start"); s.text("r", 170, 244, "", 16, "amber")
    s.frame("Shade the area under a curve, from the start up to x. Call it the **area so far**.")
    s.frame("Move x along by a tiny step. The area gains one thin strip: as tall as the curve, and as wide as the step.", mg(show("st"), {"h": {"text": "height f(x)"}}))
    s.frame("So per step of x, the area grows by the curve's **height**. The slope of “area so far” is the curve itself.", {"r": {"text": "slope of the area = the curve's height"}})
    s.frame("That's the **fundamental theorem of calculus**. Slopes and areas undo each other, like multiplying and dividing.")
    q1 = choice("ftc", "A tank is filling at 5 gallons a minute right now. How fast is the “gallons so far” growing right now?", ["5 gallons a minute", "It depends how full the tank is", "5 times the minutes so far"], "The total grows at exactly the current rate.", ["However full it is, this minute adds 5.", "That would be the total at a steady rate, not how fast it grows."])
    a = working("back", "Run the power rule backward", "Working: 2x comes from x squared, 3x squared from x cubed, and x squared from x cubed over 3. Raise the power by one and divide by the new power.", "what has this slope?",
                [("2x", "x^2"), ("3x^2", "x^3"), ("x^2", "x^3 ÷ 3"), ("x^3", "x^4 ÷ 4")],
                [("So to find an area, look for a function whose **slope** is your curve. What has slope 2x? You know that one: **x²**.", 1), ("What has slope 3x²? That's **x³**.", 2), ("What has slope x²? x³ is three times too steep, so take a third of it: **x³ ÷ 3**.", 3),
                 ("The pattern: raise the power by **one**, then divide by the **new** power. It's the power rule in reverse.", 4)], x=128, sign="←")
    q2 = choice("anti", "Which function has the slope 4x³?", ["$x^{4}$", "$12x^{2}$", "$4x^{4}$"], "Bring the 4 down and take one off: 4x³.", ["That's the slope **of** 4x³. Go the other way.", "Its slope is 16x³. Divide by the new power."])
    q3 = inp("six", "Which function has the slope 6x²? (Raise the power by one, then divide by the new power.)", "2x^3", "6x³ ÷ 3 = 2x³. Check: the slope of 2x³ is 6x².", math=True, mistakes=[{"answer": "12x", "feedback": "That's the slope of 6x². Go the other way."}, {"answer": "6x^3", "feedback": "Divide by the new power, 3."}])
    w = working("storm", "The storm, in one line", "Working: the rain is x cubed over 3 at 3 minus x cubed over 3 at 0: 9 minus 0 is 9 millimeters. From hour 1 to hour 3 it is 9 minus one third.", "area under t^2, from 0 to 3",
                [("reverse", "t^3 ÷ 3"), ("at t = 3", "27 ÷ 3 = 9"), ("at t = 0", "0"), ("rain", "9 − 0 = 9 mm")],
                [("Back to the rain, falling at t². Run it backward: t³ ÷ 3 is the rain so far.", 1), ("At 3 hours: 27 ÷ 3 = 9. At 0 hours: 0.", 3), ("Take the end minus the start: **9 mm**. Exactly what all those slices were closing in on.", 4),
                 ("For any stretch it's **end minus start**, like two readings of an odometer.", 4, None, "x² + 7 has slope 2x too, because a plain number has no slope. That's why you subtract the start: whatever was added cancels.", "What if the function had a + 7 on it?")], x=126, sign="→")
    q4 = inp("two4", "What is the area under y = 2x from x = 1 to x = 4? (The function with slope 2x is x².)", 15, "4² − 1² = 16 − 1 = 15.", mistakes=[{"answer": 16, "feedback": "Subtract the start too: 1² = 1."}, {"answer": 9, "feedback": "Square each end first, then subtract."}])
    g = graph("ftcg", "The line is y = 2x, and the shaded area runs from 0 to x. **Slide until the area is 16.**", x=[-0.5, 5.4], y=[-1.3, 10.6], gridX=1, gridY=2, params=[{"name": "p", "label": "x", "min": 0, "max": 5, "value": 1}], plots=[{"name": "f", "expr": "2x", "color": MINT, "domain": ["0", "5.4"]}],
              shade=[{"fn": "f", "from": "0", "to": "p", "color": "sky"}], points=[{"x": "p", "y": "f(p)", "color": AMBER, "drag": "p"}], readouts=[{"label": "area", "expr": "p^2", "digits": 1}, {"label": "height", "expr": "2*p", "digits": 1}], goal={"expr": "p^2", "equals": 16, "tolerance": 0.1, "text": "Area 16"}, explain="The area so far is x², and 4² = 16. Right there it's growing at 8 per step: the height of the line.")
    rule = cloze("rule", "Slopes and areas {{undo}} each other. To find an area, find a function whose {{slope}} is the curve, then take its value at the end {{minus}} its value at the start.", ["plus", "repeat"], "The fundamental theorem of calculus.")
    back = choice("answer", "Why do the speedometer and the odometer undo each other?", ["The miles grow at exactly the rate the speedometer shows", "They're both connected to the wheels", "Because speed is always bigger than distance"], "Total so far has the rate as its slope.", ["True, but so is the ABS light. The reason is slope and area.", "They're different units, so neither is bigger."], label="Back to the dashboard", review=False)
    pool = last(
        inp("p1", "Which function has the slope 2x?", "x^2", "The power rule, backward.", math=True), inp("p2", "What is the area under y = 3x² from 0 to 2? (x³ has the slope 3x².)", 8, "2³ − 0³."),
        inp("p3", "An odometer reads 12,040 at noon and 12,190 at 3 pm. How many miles were driven?", 150, "End minus start.", unit="miles"),
        choice("p4", "Which function has the slope 5?", ["5x", "0", "x + 5"], "A line with slope 5.", ["0 is the slope of 5. Go the other way.", "That line has slope 1."]),
        tf("p5", "x³ and x³ + 100 have the same slope everywhere.", True, "Lifting a curve doesn't make it steeper."),
        inp("p6", "Water flows at 2t gallons a minute, so t² gallons have come out by minute t. How many come out between minutes 3 and 5?", 16, "25 − 9.", unit="gallons"),
        choice("p7", "The reverse of the power rule is…", ["raise the power by one, then divide by it", "lower the power by one, then divide by it", "raise the power by one, then multiply by it"], "x² → x³ ÷ 3.", ["The power has to go back **up**.", "Taking the slope would multiply. Undoing it divides."]))
    C.lesson("odometer", "Why do a speedometer and an odometer undo each other?", 10, "🔁", "After this you can find an area exactly, by running the power rule backward.",
             [p, s, q1, a, q2, q3, w, q4, g, rule, back] + pool,
             cards=[("ftc", "What does the fundamental theorem of calculus say?", "Slopes and areas **undo each other**. The “area so far” under a curve grows at a rate equal to the curve's height."),
                    ("reverse-power", "How do you run the power rule backward?", "Raise the power by one and **divide by the new power**: x² → x³ ÷ 3. An area is its value at the end minus its value at the start.")])


# ------------------------------------------------------------------ 4. volumes
def glass(C):
    def cone(sc, id, cx, top, bot, w, col, o=None, line=None): sc.path(id, poly((cx - w, top), (cx + w, top), (cx, bot)), col, line=line, o=o)
    p = Scene("vee", "Half a glass?", "A cone-shaped cocktail glass filled to half its height.")
    cone(p, "lq", 170, 114, 180, 50, "pink"); cone(p, "gl", 170, 48, 180, 100, "white", line=3); p.path("sm", "M170 180V226M134 226H206", "white", line=3)
    p.path("hf", "M284 48V180M278 48H290M278 114H290M278 180H290", "amber", line=2); p.text("h1", 296, 86, "half", 13, "amber", anchor="start"); p.text("h2", 296, 152, "half", 13, "amber", anchor="start")
    p.frame("A cone-shaped cocktail glass, filled to **half its height**.")
    p.frame("How much of a full drink is that? Not half. Take a guess, then let's find out.", {"h1": {"text": "?"}, "h2": {"text": "?"}})
    s = Scene("shape", "The same shape, smaller", "The drink is a cone with half the height and half the width of the glass, so its volume is one half times one half times one half, an eighth.")
    cone(s, "lq", 96, 122, 200, 38, "pink"); cone(s, "gl", 96, 44, 200, 76, "white", line=3)
    ids = s.lines("l", 190, 84, ["height: × ½", "width: × ½", "depth: × ½", "volume: × ⅛"], size=18, gap=36)
    s.frame("The drink is a small cone inside a big one. Same angles, so they're **similar**: everything about the small one is half as big.", show(ids[0]))
    s.frame("Half as tall, half as wide, and half as deep, front to back.", show(ids[1], ids[2]))
    s.frame("So its volume is ½ × ½ × ½ = **one eighth**. At half height, seven eighths of the drink is missing.", show(ids[3]))
    q1 = inp("cube-scale", "A model car is {=k} times smaller in every direction than the real one. How many times as much space does the real car take up?", "=k^3", "Three directions: {=k} × {=k} × {=k} = {=k^3}.", vars={"k": [2, 3, 10]}, unit="times", mistakes=[{"answer": "=k^2", "feedback": "That's area, two directions. Space has three."}])
    q2 = choice("eighty", "You fill the glass to 0.8 of its height. How full is it, about?", ["Half full", "80% full", "64% full"], "0.8 × 0.8 × 0.8 = 0.512.", ["That would be a straight-sided glass.", "That's 0.8 × 0.8. There are three directions."])
    d = Scene("discs", "Stack it from thin discs", "A cone made of thin round slices. Each slice's area grows with the square of its height, and together they fill a third of the cylinder.")
    n = 13
    for i in range(n):
        y = 206 - (i + 1) * 12; w = 7.2 * (i + .5)
        d.path("d%d" % i, "M{} {}A{} {} 0 1 0 {} {}A{} {} 0 1 0 {} {}Z".format(f1(110 - w), y, f1(w), f1(max(2, w * .2)), f1(110 + w), y, f1(w), f1(max(2, w * .2)), f1(110 - w), y), "pink")
    d.path("cy", "M16 50V206M204 50V206M16 206A94 18 0 0 0 204 206", "white", line=2.5, o=0); d.text("t", 224, 84, "", 15, "mint", anchor="start"); d.text("u", 224, 114, "", 15, anchor="start"); d.text("v", 224, 156, "", 17, "amber", anchor="start")
    d.frame("Now measure the whole cone the calculus way: as a stack of thin round slices.")
    d.frame("Say the glass is as wide on each side as it is tall. At height x, the slice is a circle of radius x, with area **πx²**.", {"t": {"text": "slice: π x²"}})
    d.frame("Add up the slices: an integral. x² runs backward to x³ ÷ 3, so the cone holds **πx³ ÷ 3**.", {"u": {"text": "all: π x³ ÷ 3"}})
    d.frame("A straight-sided glass with the same top holds πx² × x = πx³. So a cone is exactly **one third** of its cylinder. That's where the ⅓ comes from.", mg(show("cy"), {"v": {"text": "a third"}}))
    q3 = inp("third", "A straight-sided glass holds 12 ounces. How much does a cone-shaped one with the same rim and height hold?", 4, "A cone is a third of its cylinder: 12 ÷ 3.", unit="ounces")
    q4 = choice("why-third", "Where does the one third in a cone's volume come from?", ["Adding up slices that grow like x² gives x³ ÷ 3", "A cone has three sides", "It's a rounded guess from pouring water"], "Raise the power by one, divide by the new power.", ["A cone has one curved side and one circle.", "Pouring confirms it, but the third is exact."])
    g = graph("fill", "Across: how high the glass is filled. Up: how much of the full drink that is, x³. **Fill it until it's really half full.**", x=[-0.09, 1.09], y=[-0.13, 1.12], gridX=0.2, gridY=0.2, xLabel="height", yLabel="drink", params=[{"name": "h", "label": "height", "min": 0, "max": 1, "value": 0.5}],
              plots=[{"name": "v", "expr": "x^3", "color": MINT, "domain": ["0", "1"]}], points=[{"x": "h", "y": "v(h)", "color": AMBER, "drag": "h", "guides": True}], readouts=[{"label": "drink", "expr": "100*v(h)", "digits": 0, "unit": "%"}], goal={"expr": "v(h)", "equals": 0.5, "tolerance": 0.016, "text": "Half the drink"}, explain="Half the drink reaches about 79% of the way up. The last fifth of the height holds the other half.")
    rule = cloze("rule", "Scale every length by 2 and area grows {{4}} times, volume {{8}} times. To find a volume, add up thin {{slices}}: a cone comes to a third of its cylinder.", ["2", "6"], "Two directions for area, three for volume.")
    back = choice("answer", "The glass is filled to half its height. How much of a full drink is it?", ["One eighth", "One half", "One quarter"], "½ × ½ × ½.", ["It would be, with straight sides. The bottom of a cone is narrow.", "That's two directions. There's a third."], label="Back to the glass", review=False)
    pool = last(
        inp("p1", "A cube's sides are made 3 times as long. How many times as much does it hold?", 27, "3 × 3 × 3."), inp("p2", "A cylinder holds 30 gallons. What does a cone of the same width and height hold?", 10, "A third.", unit="gallons"),
        choice("p3", "A 12-inch-tall snowman is copied at 24 inches. How much more snow does it need?", ["8 times as much", "2 times as much", "4 times as much"], "2 × 2 × 2.", ["Only the height doubles.", "That's its surface."]),
        choice("p4", "An ice cream scoop has twice the radius of another. How much more ice cream does it hold?", ["8 times as much", "4 times as much", "2 times as much"], "Volume goes with the cube.", ["That's how much more wrapper it needs.", "It's bigger in all three directions."]),
        tf("p5", "Doubling a cube's size doubles its surface.", False, "Surface is area: 2 × 2 = 4 times."), inp("p6", "What does x² run backward to give, at x = 3? (x³ ÷ 3)", 9, "27 ÷ 3."),
        choice("p7", "Why does a small animal lose heat faster for its size than a big one?", ["It has more surface for its volume", "Its blood is colder to begin with", "It has no fat to keep it warm"], "Shrink by half: surface ÷ 4, but volume ÷ 8.", ["Mammals run at much the same temperature.", "Many small animals have plenty. The geometry works against them."]))
    C.lesson("glass", "How full is a glass at half height?", 9, "🍸", "After this you can scale volumes, and see how slices give the third in a cone.",
             [p, s, q1, q2, d, q3, q4, g, rule, back] + pool,
             cards=[("volume-scale", "Every length doubles. What happens to area and to volume?", "Area × **4** (2 × 2). Volume × **8** (2 × 2 × 2)."), ("cone-third", "How does a cone's volume compare with a cylinder of the same width and height?", "Exactly **one third**. Its slices grow like x², and adding them gives x³ ÷ 3.")])


# ------------------------------------------------------------------ 5. infinite sums
def zeno(C):
    p = Scene("room", "Halfway, then halfway again", "A line across a room, with marks at a half, three quarters and seven eighths of the way.")
    X = lambda v: 30 + 280 * v
    p.path("fl", "M30 150H310", "white", line=3); p.path("dr", rr(308, 84, 10, 66, 3), "sand"); cuts = [0, .5, .75, .875, .9375, .96875]
    for i in range(5):
        p.path("h%d" % i, hop(X(cuts[i]), X(cuts[i + 1]), 142, max(8, 30 - 6 * i)), "amber", line=2.5, o=(None if i == 0 else 0))
        if i < 4: p.text("t%d" % i, X((cuts[i] + cuts[i + 1]) / 2), 176, ("½", "¼", "⅛", "")[i], 16, "amber", o=(None if i == 0 else 0))
    p.text("r", 170, 220, "", 16, "mint")
    p.frame("To cross a room you must first get halfway. Then half of what's left. Then half of that.", show("h1", "t1", "h2", "t2"))
    p.frame("There's always another half to go: **endlessly** many steps. So how does anyone ever reach the door? Zeno asked this about 2,450 years ago.", mg(show("h3", "h4"), {"r": {"text": "½ + ¼ + ⅛ + … = ?"}}))
    s = Scene("square", "Fill a square", "A square of area 1, filled by a half, a quarter, an eighth, a sixteenth and so on. The gap keeps halving.")
    x, y, a = 74, 26, 192; pcs = [(x, y, a / 2, a), (x + a / 2, y, a / 2, a / 2), (x + a / 2, y + a / 2, a / 4, a / 2), (x + 3 * a / 4, y + a / 2, a / 4, a / 4), (x + 3 * a / 4, y + 3 * a / 4, a / 8, a / 4), (x + 7 * a / 8, y + 3 * a / 4, a / 8, a / 8)]
    cols = ["mint", "sky", "sand", "lav", "leaf", "pink"]
    for i, (px, py, w, h) in enumerate(pcs):
        s.rect("p%d" % i, px + 1, py + 1, w - 2, h - 2, cols[i], r=3, o=(None if i == 0 else 0))
        if i < 4: s.text("q%d" % i, px + w / 2, py + h / 2 + 6, ("½", "¼", "⅛", "1/16")[i], (24, 20, 16, 13)[i], "ink", o=(None if i == 0 else 0))
    s.rect("bx", x, y, a, a, "white", r=3, line=2); s.text("r", 170, 246, "", 16, "amber")
    s.frame("Let the whole trip be a square of area 1. The first step covers **half**.")
    s.frame("Then a quarter, then an eighth, then a sixteenth. Each step fills half of the gap that's left.", show("p1", "q1", "p2", "q2", "p3", "q3"))
    s.frame("The gap halves every time: it never quite closes, but it gets smaller than anything you can name. The sum's limit is exactly **1**.", mg(show("p4", "p5"), {"r": {"text": "½ + ¼ + ⅛ + … = 1"}}))
    s.frame("Endlessly many numbers can add up to a finite total. And each step takes half as long as the last, so the **times** add up too. You reach the door.")
    q1 = inp("after3", "After ½ + ¼ + ⅛, what fraction of the trip is left? It's 1/?: give the bottom number.", 8, "½ + ¼ + ⅛ = ⅞, so ⅛ is left: the same size as the last step.")
    w = working("trick", "Add up any such list", "Working: let S = 1 + r + r squared and so on. Then S = 1 + rS, so S = 1 over (1 − r). For r = one half, S = 2.", "S = 1 + r + r^2 + r^3 + …",
                [("rS", "r + r^2 + r^3 + …"), ("S", "1 + rS"), ("S − rS", "1"), ("S", "1 ÷ (1 − r)")],
                [("Each term is the one before times r: a geometric list. Multiply it all by r, and it just slides along by one place.", 1), ("So S is 1 plus a copy of itself, shrunk: **S = 1 + rS**.", 2),
                 ("Solve it like any equation: S − rS = 1, so S(1 − r) = 1.", 3), ("**S = 1 ÷ (1 − r)**. With r = ½: 1 ÷ ½ = 2. That's 1 + ½ + ¼ + … = 2. It only works when r is between −1 and 1, so the terms shrink.", 4)], x=110)
    q2 = inp("sum1", "What does 1 + r + r² + … add up to when r = {=r}?", "=1/(1-r)", "1 ÷ (1 − {=r}) = 1 ÷ {=1-r} = {=1/(1-r)}.", vars={"r": [0.5, 0.75, 0.8, 0.9]}, tolerance=0.001)
    m = Scene("dose", "A pill every day", "A column chart of the amount in the body after each daily dose of 100 milligrams, half of which wears off by the next day: 100, 150, 175, 187.5, closing in on 200.")
    X2, Y2 = m.axes("a", (0, 7), (0, 240), (), range(0, 241, 40), xname="day", yname="milligrams")
    v = 0
    for i in range(6):
        v = v / 2 + 100
        m.rect("b%d" % i, X2(i + .6), Y2(v), 26, Y2(0) - Y2(v), "mint", r=4, o=(None if i < 1 else 0)); m.text("d%d" % i, X2(i + .6) + 13, 236, str(i + 1), 12)
        if i < 3: m.text("v%d" % i, X2(i + .6) + 13, Y2(v) - 6, ("100", "150", "175")[i], 13, o=(None if i < 1 else 0))
    m.path("lm", "M{} {}H{}".format(X2(0), f1(Y2(200)), X2(7)), "amber", line=2.5, o=0); m.text("lt", X2(.2), Y2(200) - 8, "200", 14, "amber", anchor="start", o=0)
    m.frame("You take **100 mg** of a medicine every morning. By the next morning, half of what's in you has worn off.")
    m.frame("Day 2: 50 left + 100 new = 150. Day 3: 75 + 100 = 175. Does it build up forever?", show("b1", "v1", "b2", "v2"))
    m.frame("No. It's 100 × (1 + ½ + ¼ + …) = 100 × 2 = **200 mg**. It levels off, because each day you lose exactly what you add.", show("b3", "b4", "b5", "lm", "lt"))
    q3 = inp("dose2", "A daily pill adds **60 mg**, and half wears off by the next day. What level does it settle near, just after a pill?", 120, "60 × 1 ÷ (1 − ½) = 60 × 2.", unit="mg", mistakes=[{"answer": 60, "feedback": "That's day 1. Yesterday's leftovers add to it."}])
    h = Scene("harm", "Shrinking isn't always enough", "One plus a half plus a third plus a quarter and so on. Grouped, each group is at least a half, so the sum grows forever.")
    h.text("t", 170, 46, "1 + ½ + ⅓ + ¼ + ⅕ + ⅙ + …", 20, "amber"); ids = h.lines("l", 50, 104, ["⅓ + ¼  is more than  ¼ + ¼ = ½", "the next 4 make more than ½", "the next 8 make more than ½", "it never stops growing"], size=17, gap=34)
    h.frame("Careful: terms that shrink toward 0 don't always give a finite total. Look at 1 + ½ + ⅓ + ¼ + …")
    h.frame("Group them. ⅓ + ¼ beats ¼ + ¼, a half. The next four beat another half, and the next eight another.", show(ids[0], ids[1], ids[2]))
    h.frame("You can add a half as often as you like, so the sum passes **any** number. The terms shrink too slowly. It takes about 12,000 terms just to pass 10.", show(ids[3]))
    q4 = choice("div", "Which of these endless sums stays finite?", ["1 + ½ + ¼ + ⅛ + …", "1 + ½ + ⅓ + ¼ + …", "1 + 1 + 1 + 1 + …"], "Each term is half the last, so it comes to 2.", ["It shrinks too slowly: groups of it keep adding a half.", "The terms don't shrink at all."])
    rule = cloze("rule", "An endless sum can have a finite total, its {{limit}}. If each term is the last times r, and r is less than 1, then 1 + r + r² + … = 1 ÷ ({{1 − r}}). The terms must shrink {{fast enough}}.", ["1 + r", "slowly"], "Halving works. ½, ⅓, ¼ doesn't.")
    back = choice("answer", "How can you finish a trip made of endlessly many steps?", ["The steps shrink so fast that all their times add up to a finite total", "You skip the last few steps, because they're too small to notice", "You never quite arrive, but you get close enough not to care"], "½ + ¼ + ⅛ + … = 1.", ["You pass through every one of them.", "At any steady speed you arrive right on time."], label="Back to the room", review=False)
    pool = last(
        inp("p1", "What does ½ + ¼ + ⅛ + … add up to?", 1, "The gap keeps halving toward 0."), inp("p2", "What is 1 ÷ (1 − 0.75)?", 4, "1 ÷ 0.25."),
        choice("p3", "0.9 + 0.09 + 0.009 + … equals…", ["1", "0.99", "a bit less than 1"], "0.9 × 1 ÷ (1 − 0.1) = 0.9 ÷ 0.9.", ["That's only the first two terms.", "The limit is exactly 1."]),
        inp("p4", "A ball drops and each bounce is half as high as the last. The first bounce is 8 feet. What do all the bounces' heights add up to?", 16, "8 × 2.", unit="feet"),
        tf("p5", "If the terms of a sum shrink toward 0, the total must be finite.", False, "1 + ½ + ⅓ + ¼ + … grows without end."),
        inp("p6", "You spend 80% of a \\$100 gift locally; whoever gets it spends 80% again, and so on. How much spending is there in all, counting the first \\$100? (1 ÷ (1 − 0.8) = 5)", 500, "100 × 5.", unit="dollars"),
        choice("p7", "A daily medicine loses only a tenth each day instead of half. Its steady level is…", ["higher", "lower", "the same"], "1 ÷ (1 − 0.9) = 10 doses' worth instead of 2.", ["Losing less means more is left.", "The amount left over each day is what changes the total."]))
    C.lesson("zeno", "How can endless steps end?", 10, "🚪", "After this you can add up an endless list that shrinks by a fixed factor, and spot one that never settles.",
             [p, s, q1, w, q2, m, q3, h, q4, rule, back] + pool,
             cards=[("geometric-sum", "What does 1 + r + r² + r³ + … add up to?", "**1 ÷ (1 − r)**, as long as r is between −1 and 1. For r = ½ that's 2."), ("harmonic", "Does 1 + ½ + ⅓ + ¼ + … have a finite total?", "**No.** The terms shrink too slowly: you can keep grouping them into halves forever.")])


# ------------------------------------------------------------------ 6. Taylor series
def calculator(C):
    p = Scene("calc", "What's inside the button?", "A calculator with an e to the x button and a sine button.")
    p.rect("b", 100, 20, 140, 200, "slate", r=16); p.rect("s", 114, 36, 112, 36, "mint", r=6); p.text("st", 218, 61, "1.6487", 18, "ink", anchor="end")
    for i, t in enumerate(("sin", "eˣ", "ln", "+", "−", "×", "÷", "7", "8")): p.chip("k%d" % i, 114 + 40 * (i % 3), 88 + 42 * (i // 3), 32, 30, t, ("amber" if i < 3 else "deep"), 14, r=7)
    p.frame("Inside a calculator, a chip can add, subtract and multiply. That's about all.")
    p.frame("So what happens when you press **eˣ** or **sin**? There's no picture of a curve in there. It needs a recipe made only of adding and multiplying.")
    s = Scene("match", "Copy the curve, one piece at a time", "The curve e to the x with better and better copies: 1, then 1 + x, then 1 + x + x squared over 2, then with x cubed over 6 added.")
    X, Y = s.axes("a", (0, 2), (0, 8), (0, .5, 1, 1.5, 2), range(0, 9, 2), xname="x", xfmt=lambda v: str(v))
    T = [lambda x: 1, lambda x: 1 + x, lambda x: 1 + x + x * x / 2, lambda x: 1 + x + x * x / 2 + x ** 3 / 6]
    s.path("cv", curve(X, Y, math.exp, 0, 2.05), "mint", line=3.5)
    for i, t in enumerate(T): s.path("t%d" % i, curve(X, Y, t, 0, 2.05), "amber", line=3, o=0)
    s.text("e", X(1.55), Y(7.2), "eˣ", 18, "mint", anchor="end"); s.text("r", X(.06), Y(5.6), "", 16, "amber", anchor="start")
    s.frame("Take " + P("e", "x") + ". Near x = 0, copy it with something simple. It starts at height 1, so begin with **1**.", mg(show("t0"), {"r": {"text": "1"}}))
    s.frame("Its slope there is 1 as well. So add x: **1 + x**. Now the start and the direction match.", mg(hide("t0"), show("t1"), {"r": {"text": "1 + x"}}))
    s.frame("The curve bends, so add some bend: **x² ÷ 2**. Much closer.", mg(hide("t1"), show("t2"), {"r": {"text": "1 + x + x²/2"}}))
    s.frame("Add **x³ ÷ 6**, and it's hard to tell them apart until x is past 1.", mg(hide("t2"), show("t3"), {"r": {"text": "1 + x + x²/2 + x³/6"}}))
    q1 = inp("e-small", "Use 1 + x + x² ÷ 2 to estimate " + P("e", "0.2") + ".", 1.22, "1 + 0.2 + 0.04 ÷ 2 = 1.22. The true value is 1.2214.", mistakes=[{"answer": 1.24, "feedback": "Halve the x²: 0.04 ÷ 2 = 0.02."}])
    w = working("whyfact", "Why 2, 6, 24?", "Working: the slope of x is 1, of x squared over 2 is x, of x cubed over 6 is x squared over 2, of x to the fourth over 24 is x cubed over 6. Each piece's slope is the piece before.", "piece → its slope",
                [("x", "1"), ("x^2 ÷ 2", "x"), ("x^3 ÷ 6", "x^2 ÷ 2"), ("x^4 ÷ 24", "x^3 ÷ 6")],
                [("Why divide by 2, then 6? Because " + P("e", "x") + " is its own slope, its copy must be too.", 1), ("The slope of x² ÷ 2 is x. The slope of x³ ÷ 6 is x² ÷ 2. Take the slope of the whole list and you get the **same list** back.", 3),
                 ("The numbers are **factorials**: 2 × 1 = 2, 3 × 2 × 1 = 6, 4 × 3 × 2 × 1 = 24. They're written 2!, 3!, 4!. The next piece is " + "x⁵ ÷ 120.", 4)], x=140, sign="→")
    q2 = inp("fact", "4! = 4 × 3 × 2 × 1 = 24. What is 5!?", 120, "5 × 24.", mistakes=[{"answer": 20, "feedback": "Multiply all the way down: 5 × 4 × 3 × 2 × 1."}])
    q3 = choice("slopeq", "What is the slope of x³ ÷ 6?", ["x² ÷ 2", "x² ÷ 6", "3x²"], "3x² ÷ 6 = x² ÷ 2.", ["Bring the 3 down: 3x² ÷ 6.", "Keep the ÷ 6."], review=False)
    si = Scene("sine", "Sine is a list too", "A graph of the sine curve with its copies: x, then x minus x cubed over 6, then with x to the fifth over 120 added. Each stays close for longer.")
    A, B = (lambda v: 40 + v * 58), (lambda v: 126 - v * 62)
    si.path("ax", "M40 126H322M40 30V222", "white", line=2); si.path("cv", curve(A, B, math.sin, 0, 4.7, 70), "mint", line=3.5)
    si.path("s0", curve(A, B, lambda x: x, 0, 1.5), "amber", line=3); si.path("s1", curve(A, B, lambda x: x - x ** 3 / 6, 0, 3.1), "amber", line=3, o=0); si.path("s2", curve(A, B, lambda x: x - x ** 3 / 6 + x ** 5 / 120, 0, 3.5), "amber", line=3, o=0)
    si.text("m", 302, 212, "sin x", 16, "mint"); si.text("r", 50, 232, "x", 17, "amber", anchor="start")
    si.frame("Sine works the same way, in radians. Near 0, the sine of a small angle is almost the angle itself: **sin x ≈ x**.")
    si.frame("It bends down, so take something off: **x − x³ ÷ 6**.", mg(hide("s0"), show("s1"), {"r": {"text": "x − x³/6"}}))
    si.frame("Then add x⁵ ÷ 120. Each piece keeps the copy close for longer. A computer can use a list much like this one.", mg(hide("s1"), show("s2"), {"r": {"text": "x − x³/6 + x⁵/120"}}), ask="Does my pocket calculator do this?",
             more="Many use a different trick, built from shifting and adding. The idea is the same: a hard button made of easy steps.")
    q4 = choice("small-sine", "sin x ≈ x for small angles in radians. About what is sin(0.05)?", ["0.05", "0.5", "0.87"], "The next piece, x³ ÷ 6, is only 0.00002.", ["That's the sine of 30°, a far bigger angle.", "That's the sine of 60°. 0.05 radians is about 3°."])
    q5 = inp("sine06", "Estimate sin(0.6) with x − x³ ÷ 6. (0.6³ = 0.216, and 0.216 ÷ 6 = 0.036.)", 0.564, "0.6 − 0.036 = 0.564. The true value is 0.5646.", tolerance=0.0005, review=False)
    g = graph("terms", "The dashed curve is " + P("e", "x") + ". Your copy has as many pieces as you like. **Add pieces until the copy passes 7.3 at x = 2.** (The true value there is 7.389.)", x=[-0.2, 2.35], y=[-0.9, 8.6], gridX=0.5, gridY=1,
              params=[{"name": "n", "label": "pieces", "min": 1, "max": 9, "value": 2, "step": 1, "digits": 0}],
              plots=[{"expr": "e^x", "color": SKY, "dashed": True, "domain": ["0", "2.15"]}, {"name": "c", "expr": "1" + "".join("+clamp(n-%d,0,1)*x^%d/%d" % (k, k, math.factorial(k)) for k in range(1, 9)), "color": MINT, "domain": ["0", "2.15"]}],
              points=[{"x": "2", "y": "c(2)", "color": AMBER}], readouts=[{"label": "copy at 2", "expr": "c(2)", "digits": 3}], goal={"expr": "c(2)", "above": 7.3, "text": "Pass 7.3 at x = 2"}, explain="Seven pieces give 7.356. Each new one is divided by a bigger factorial, so they soon hardly matter.")
    rule = cloze("rule", "Any smooth curve like eˣ or sin x can be copied with a sum of {{powers}} of x. Match its height, its {{slope}}, its bend, and so on. More pieces keep the copy close for {{longer}}.", ["roots", "area"], "It's called a Taylor series.")
    back = choice("answer", "How can a chip find eˣ using only adding and multiplying?", ["It adds up a few terms of a list like 1 + x + x²/2 + x³/6", "It stores every answer in a giant table", "It draws the curve and measures it"], "A handful of terms is enough for all the digits on the screen.", ["There are endlessly many inputs. A table can help start, but the list does the work.", "It has nothing to draw with."], label="Back to the calculator", review=False)
    pool = last(
        inp("p1", "Estimate " + P("e", "0.1") + " with 1 + x + x² ÷ 2.", 1.105, "1 + 0.1 + 0.005.", tolerance=0.0004), inp("p2", "What is 3!?", 6, "3 × 2 × 1."),
        choice("p3", "For a small angle x in radians, sin x is close to…", ["x", "1", "x²"], "The first piece of its list.", ["That's cos x near 0.", "Far too small."]),
        inp("p4", "cos x ≈ 1 − x² ÷ 2 near 0. Estimate cos(0.2).", 0.98, "1 − 0.04 ÷ 2.", tolerance=0.0005),
        tf("p5", "The copy 1 + x is a good match for eˣ at x = 5.", False, "It gives 6, and e⁵ is about 148. Few pieces only work near 0."),
        choice("p6", "Why do the later pieces of the list matter less and less?", ["They're divided by huge factorials", "They're all negative, so they cancel", "The calculator rounds them off"], "10! is already 3,628,800.", ["For eˣ and positive x, all are positive.", "They're shrunk, not rounded."]),
        inp("p7", "Put x = 1 into 1 + x + x² ÷ 2 + x³ ÷ 6 + … and it adds up to a famous number. Is it e or π? Type the letter e or the word pi.", "e", "1 + 1 + 0.5 + 0.167 + 0.042 + … = 2.718…"))
    C.lesson("calculator", "How does a calculator know eˣ?", 10, "🧮", "After this you can copy a curve near 0 with a short sum of powers, and use it for quick estimates.",
             [p, s, q1, w, q2, q3, si, q4, q5, g, rule, back] + pool,
             cards=[("taylor", "What is a Taylor series?", "A sum of powers of x that **copies a curve**: it matches the height, the slope, the bend and so on. eˣ = 1 + x + x²/2 + x³/6 + …"), ("small-angle", "What is sin x close to when x is a small angle in radians?", "**x** itself. sin 0.05 ≈ 0.05. The next piece, −x³/6, is tiny.")])


# ------------------------------------------------------------------ 7. review
def totals_mix(C):
    p = Scene("pool", "Pool day", "A swimming pool being filled by a hose.")
    p.path("w", rr(40, 128, 260, 78, 10), "sky"); p.path("wl", "M34 96V196Q34 212 50 212H290Q306 212 306 196V96", "white", line=4); p.path("hs", "M320 40H262Q246 40 246 56V74", "leaf", line=9); p.add("fl", "flow", x=246, y=80, to=[0, 44], color="sky", size=5, count=3)
    p.text("r", 170, 242, "a new pool, start to finish", 15)
    p.frame("Filling a pool, keeping it clean, and getting everyone home. Lots of rates, and lots of totals.")
    p.frame("Every question uses this unit: areas under graphs, slices, running a slope backward, volumes and endless sums.")
    qs = [
        inp("fill", "The hose runs at 10 gallons a minute for 30 minutes, then 20 gallons a minute for 15. How many gallons is that?", 600, "300 + 300.", unit="gallons"),
        inp("open", "A valve opens steadily from 0 to 40 gallons a minute over 6 minutes. How many gallons come through?", 120, "A triangle: half of 6 × 40.", unit="gallons", mistakes=[{"answer": 240, "feedback": "That's the full box. The flow was still building."}]),
        inp("anti2", "Which function has the slope 8x?", "4x^2", "8x² ÷ 2.", math=True, mistakes=[{"answer": 8, "feedback": "That's the slope of 8x. Go the other way."}]),
        inp("drain", "The pool drains at 2t gallons a minute, so t² gallons are gone by minute t. How many drain between minutes 5 and 10?", 75, "100 − 25.", unit="gallons"),
        choice("double", "A second pool is twice as long, twice as wide and twice as deep. How much more water does it need?", ["8 times as much", "2 times as much", "6 times as much"], "2 × 2 × 2.", ["It's bigger in all three directions.", "Multiply the 2s, don't add them."]),
        inp("chlorine", "Each day you add 30 grams of cleaner, and half of what's there breaks down overnight. What level does it settle near, just after adding?", 60, "30 × 2.", unit="grams"),
        order("integral-steps", "Put the steps in order: finding an exact area under a curve.", ["Find a function whose slope is the curve", "Put in the end value", "Put in the start value", "Subtract: end minus start"], "The fundamental theorem, step by step.", review=False),
        choice("curved", "The pool's side is curved. How do you find its area?", ["Add up thin strips across it", "Length × width", "Measure around the edge"], "Slices work for any shape.", ["That's only right for a rectangle.", "That gives you the fence, not the water."], review=False),
    ]
    pool = last(
        inp("p1", "What is the area under y = 4 from x = 0 to x = 7?", 28, "A rectangle."), inp("p2", "What does 1 + ½ + ¼ + ⅛ + … add up to?", 2, "1 ÷ (1 − ½)."),
        choice("p3", "Slopes and areas…", ["undo each other", "are always equal", "have nothing to do with each other"], "The fundamental theorem.", ["They're opposites, not equals.", "They're the two halves of calculus."]),
        inp("p4", "A cylinder holds 21 cups. A cone of the same width and height holds how many?", 7, "A third.", unit="cups"),
        choice("p5", "The ∫ sign means…", ["add up the slices", "find the slope", "multiply everything"], "A stretched S, for sum.", ["That's the derivative.", "Each slice is a product, but then they're added."]),
        tf("p6", "Area below the axis on a speed graph means you slowed down.", False, "It means going backward."),
        inp("p7", "What is the area under y = 2x from 0 to 6? (x² has the slope 2x.)", 36, "6²."))
    C.lesson("totals-mix", "Pool day", 7, "🏊", "A mixed review. After this you can turn rates into totals, exactly or with slices.", [p] + qs + pool)


def build(C):
    C.unit("totals", "How much altogether?", "Calculus, part two: adding up endlessly many tiny pieces, and why that undoes a slope.")
    for f in (trip, rain, odometer, glass, zeno, calculator, totals_mix): f(C)
