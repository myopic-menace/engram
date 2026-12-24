"""Unit 12 · Things that feed back: differential equations, logistic growth, equilibria, Euler's method, oscillation, epidemics."""
from kit import *


# ------------------------------------------------------------------ 1. cooling
def coffee(C):
    p = Scene("cup", "Milk now, or later?", "A mug of hot coffee and a jug of cold milk.")
    p.path("h", "M176 104C226 96 226 164 172 158", "sand", line=9); p.rect("m", 76, 88, 104, 100, "sand", r=16); p.rect("c", 86, 96, 84, 12, "deep", r=5); p.path("s", "M108 78C98 62 118 54 108 38M132 78C122 62 142 54 132 38", "slate", line=3)
    p.rect("j", 250, 120, 50, 68, "white", r=10); p.text("t1", 128, 214, "170°F", 16, "mint"); p.text("t2", 275, 214, "40°F", 16, "sky"); p.text("r", 170, 246, "", 16, "amber")
    p.frame("Hot coffee, and a phone that's ringing. You'll be back in **10 minutes**, and you want it as warm as possible then.")
    p.frame("Do you pour the cold milk in **now**, or when you get back?", {"r": {"text": "now or later?"}})
    s = Scene("curve", "Fast, then slow", "Coffee cooling from 170 toward the room's 70 degrees: 120 after 10 minutes, 95 after 20, 82.5 after 30. The curve flattens toward 70.")
    X, Y = s.axes("a", (0, 40), (60, 180), range(0, 41, 10), range(60, 181, 20), x0=54, x1=320, y0=210, y1=24, xname="minutes", yname="°F")
    s.path("rm", seg((X(0), Y(70)), (X(40), Y(70))), "sky", line=2.5); s.text("rt", X(39), Y(70) + 12, "room, 70", 12, "sky", anchor="end"); s.path("c", curve(X, Y, lambda t: 70 + 100 * .5 ** (t / 10), 0, 40), "mint", line=4)
    for i, (t, g) in enumerate(((0, 100), (10, 50), (20, 25))): s.path("g%d" % i, "M{} {}V{}".format(f1(X(t) + (3 if t == 0 else 0)), f1(Y(70 + g)), f1(Y(70))), "amber", line=3, o=0); s.text("n%d" % i, X(t) + (-7 if i == 2 else 9), Y(70 + g * .55) + (4 if i == 2 else 0), str(g), 15, "amber", anchor=("end" if i == 2 else "start"), o=0)
    s.frame("Coffee loses heat fast at first, then more and more slowly. It never drops past the room's 70°F.")
    s.frame("Don't watch the temperature. Watch the **gap** to the room. It starts at 100.", show("g0", "n0"))
    s.frame("After 10 minutes the gap is 50. After 20 it's 25. In equal times the gap **halves**, like caffeine in your blood.", show("g1", "n1", "g2", "n2"))
    q1 = inp("gap", "Tea is 80° warmer than the room. Its gap halves every 10 minutes. What is the gap after 30 minutes, in degrees?", 10, "80, 40, 20, 10.", unit="degrees", mistakes=[{"answer": 20, "feedback": "That's after 20 minutes. Halve once more."}])
    w = working("law", "The law behind it", "Working: the rate of cooling is 0.07 times the gap. At a gap of 100 it's 7 degrees a minute, at 50 it's 3.5, and at 0 it stops.", "rate = 0.07 × gap",
                [("gap 100", "7° a minute"), ("gap 50", "3.5° a minute"), ("gap 0", "no change")],
                [("Why halving? Because the speed of cooling depends on the gap itself. For this mug, it loses 7% of the gap each minute.", 1), ("Half the gap, half the speed. The cooler it gets, the slower it cools.", 2), ("No gap, no change. An equation that ties a quantity to its **own rate of change** is called a **differential equation**.", 3),
                 ("Its solution isn't a number but a whole curve: gap = 100 × $e^{-0.07t}$. That's the curve you just saw.", 3)], x=140, sign="→")
    q2 = choice("sauce", "A pan at 270° and a pan at 170° stand in a 70° kitchen. How much faster does the hotter one lose heat at first?", ["Twice as fast", "About 1.6 times as fast", "At the same speed"], "The gaps are 200 and 100.", ["That's 270 ÷ 170. Compare the gaps to the room, not the temperatures.", "The speed goes with the gap."])
    q3 = choice("growth", "Which of these also follows “rate = a number × the amount itself”?", ["Money earning interest", "A candle burning down an inch an hour", "A car at a steady 60 mph"], "More money, more interest per year. That's exponential growth, with a plus instead of a minus.", ["A steady inch an hour, however tall the candle is.", "The speed doesn't depend on how far you've gone."])
    m = Scene("milk", "Run both", "Two columns of working. Milk now: the gap goes from 100 to 74, then halves to 37. Milk later: 100 halves to 50, then milk brings it to 34.")
    for k, (x, h, c, ls) in enumerate(((90, "milk now", "mint", ("gap 100", "milk → 74", "10 min → 37")), (250, "milk later", "sky", ("gap 100", "10 min → 50", "milk → 34")))):
        m.text("h%d" % k, x, 44, h, 18, c)
        for i, t in enumerate(ls): m.text("l%d%d" % (k, i), x, 84 + 40 * i, t, 18, "amber" if i == 2 else None, o=0)
    m.path("dv", "M170 28V182", "slate", line=2); m.text("r", 170, 230, "", 17, "amber")
    m.frame("Four parts coffee, one part milk. Fridge milk is 30° **below** the room, so its gap is −30. Mixing averages the gaps.")
    m.frame("Milk now: (4 × 100 − 30) ÷ 5 = 74. Ten minutes halve it: **37**.", show("l00", "l01", "l02"))
    m.frame("Milk later: 100 halves to 50 first. Then (4 × 50 − 30) ÷ 5 = **34**.", show("l10", "l11", "l12"))
    m.frame("Milk now wins by 3°. The cooler cup loses heat more slowly while you're away.", {"r": {"text": "pour it now"}})
    g = graph("fit", "The dots are measurements of a cooling soup: its gap to the room. The slider is the share of the gap lost each minute. **Run the curve through all three.**", x=[-3, 33], y=[-9, 112], gridX=5, gridY=20, xLabel="minutes", yLabel="gap", params=[{"name": "k", "label": "% lost", "min": 1, "max": 20, "value": 3}],
              plots=[{"expr": "100*exp(-k*x/100)", "color": MINT, "domain": ["0", "33"]}], points=[{"x": "7", "y": "49.7", "color": AMBER}, {"x": "14", "y": "24.7", "color": AMBER}, {"x": "21", "y": "12.2", "color": AMBER}], goal={"expr": "k", "equals": 10, "tolerance": 0.15, "text": "Through all three"},
              explain="10% of the gap each minute. Notice the half-life: about 7 minutes, just like money at 10% doubles in about 7 years.")
    rule = cloze("rule", "Things cool at a rate that goes with the {{gap}} to their surroundings. An equation linking a quantity to its own rate of change is a {{differential}} equation, and its solution is a {{curve}}.", ["temperature", "linear", "number"], "The present decides the speed.")
    back = choice("answer", "Milk now or later, for the warmest coffee in 10 minutes?", ["Now: a smaller gap loses heat more slowly", "Later: the coffee stays hot longer on its own", "It makes no difference"], "37° above the room, against 34°.", ["It also throws away more heat while it's that hot.", "That would be true if the milk were at room temperature. Fridge milk tips it."], label="Back to the coffee", review=False)
    pool = last(
        inp("p1", "A gap of 60° halves every 5 minutes. What is it after 10 minutes?", 15, "60, 30, 15."), choice("p2", "A drink at exactly room temperature…", ["stays there", "keeps cooling slowly", "warms up"], "No gap, no change.", ["The rate is 0 when the gap is 0.", "It would need something warmer around it."]),
        choice("p3", "An iced drink warms up fastest…", ["right after you take it out", "just before it reaches room temperature", "halfway"], "That's when the gap is biggest.", ["The gap is tiny then.", "The gap has already halved."]), inp("p4", "A mug loses 5% of its gap each minute. The gap is 80°. How many degrees does it lose per minute right now?", 4, "5% of 80."),
        choice("p5", "What is the solution of a differential equation?", ["A curve over time", "A single number", "A true or false"], "It says what happens at every moment.", ["One number would be one moment.", "It's a prediction, not a claim."]), choice("p6", "To save on heating, turn the heat down while you're out. This works because a cooler house…", ["leaks heat more slowly", "holds its heat inside", "needs no reheating"], "Smaller gap, smaller leak, all day long.", ["It leaks too, just more slowly.", "It does, but that costs less than the leak would have."]),
        tf("p7", "Something cooling from 100° to 90° takes as long as from 80° to 70°, in the same room at 60°.", False, "The first starts with twice the gap, so it goes faster."))
    C.lesson("coffee", "Should you add the milk now or later?", 9, "☕", "After this you can read an equation that ties a thing to its own rate of change.",
             [p, s, q1, w, q2, q3, m, g, rule, back] + pool,
             cards=[("cooling-law", "How fast does a hot drink cool?", "In proportion to the **gap** between it and the room. Half the gap, half the speed."), ("diff-eq", "What is a differential equation?", "One that ties a quantity to its **own rate of change**. Its solution is a curve, not a number.")])


# ------------------------------------------------------------------ 2. logistic
def rumor(C):
    p = Scene("hall", "Did you hear?", "A hundred dots for the people in a school. One is lit: that's ten people in a thousand who know the rumor.")
    at = grid_at(68, 26, 10, 10, 22.6, 19); p.dots("a", at, 100, 7.5, "slate"); p.dots("b", [at[45]], 1, 7.5, "amber"); p.text("r", 170, 238, "", 16, "amber")
    p.frame("A school of 1,000. On Monday morning 10 people know a rumor, and by noon it's 20.")
    p.frame("If it doubles every few hours, everyone on Earth would know by the weekend. It never happens. What stops it?", {"r": {"text": "why does it stop?"}})
    s = Scene("s", "The S-curve", "An S-shaped curve of people who know: slow at first, steepest at 500, then flattening toward 1,000.")
    X, Y = s.axes("a", (0, 12), (0, 1100), range(0, 13, 2), range(0, 1101, 250), x0=60, x1=322, y0=208, y1=24, xl=[], xname="time", yname="people who know")
    f = lambda t: 1000 / (1 + 99 * math.exp(-t * .92)); e = lambda t: 1000 / 100 * math.exp(.92 * t)
    s.path("ex", curve(X, Y, e, 0, 5.05), "coral", line=2.5); s.path("c", curve(X, Y, f, 0, 12), "mint", line=4, o=0); s.path("k", seg((X(0), Y(1000)), (X(12), Y(1000))), "slate", line=2, o=0); s.text("et", X(5.3), Y(960) + 4, "doubling forever", 13, "coral", anchor="start"); s.ball("h", X(4.99), Y(500), 7, "amber", o=0); s.text("ht", X(5.4), Y(480), "steepest here", 14, "amber", anchor="start", o=0)
    s.frame("Doubling forever would shoot off the chart.")
    s.frame("Real spread starts the same, then bends: an **S-curve**. It flattens out at 1,000, because that's everybody.", mg(show("c", "k"), hide("et"), {"ex": {"o": .35}}))
    s.frame("It climbs fastest **halfway**, at 500. Why there?", show("h", "ht"))
    w = Scene("table", "Tellers meet listeners", "A table: with 10 knowing and 990 not, the product is 9,900; 100 and 900 give 90,000; 500 and 500 give 250,000; 900 and 100 give 90,000.")
    rows = table(w, "t", (66, 166, 272), (("know", "don't", "know × don't"), ("10", "990", "9,900"), ("100", "900", "90,000"), ("500", "500", "250,000"), ("900", "100", "90,000")), y=46, gap=38, size=18, shown=2); w.text("r", 170, 244, "", 15, "amber")
    w.frame("The rumor spreads when someone who knows meets someone who **doesn't**. So the speed goes with one × the other.")
    w.frame("Early on there are few tellers. Halfway there are plenty of both.", show(rows[2], rows[3]))
    w.frame("Late, there's nobody left to tell. Nine out of ten people you tell say “I know”.", show(rows[4]))
    w.frame("This is **logistic growth**: growth × the room that's left. The ceiling is called the **carrying capacity**.", {"r": {"text": "rate = know × (share who don't) × a constant"}})
    q1 = choice("fast", "In a town of 600, when does a rumor gain people fastest?", ["When 300 know", "When 500 know", "At the very start"], "Halfway: 300 × 300 is the biggest product.", ["500 × 100 is only 50,000, against 90,000.", "Too few people to spread it."])
    q2 = inp("speed", "A video has reached 100 of 1,000 people and gains 18 an hour. By the know × don't rule, how many an hour will it gain when **500** have seen it? (The product goes from 90,000 to 250,000.)", 50, "9 becomes 25, so 18 becomes 50.", review=False)
    g = graph("sg", "Here's a new phone's sales, as a share of everyone who'll ever buy one. The readout is the growth at the dot. **Slide to the moment it grows fastest.**", x=[-0.8, 12.6], y=[-10, 112], gridX=2, gridY=25, xLabel="years", yLabel="%", params=[{"name": "t", "label": "year", "min": 0, "max": 12, "value": 2}],
              plots=[{"name": "f", "expr": "100/(1+exp(-(x-6)))", "color": MINT, "domain": ["0", "12.6"]}, {"expr": "f(t)+slope(f,t)*(x-t)", "color": AMBER, "dashed": True, "domain": ["t-2", "t+2"]}], points=[{"x": "t", "y": "f(t)", "color": AMBER, "drag": "t"}],
              readouts=[{"label": "sold", "expr": "f(t)", "digits": 0, "unit": "%"}, {"label": "growth", "expr": "slope(f,t)", "digits": 1, "unit": "% a year"}], goal={"expr": "t", "equals": 6, "tolerance": 0.1, "text": "Fastest growth"}, explain="Year 6, at 50%. After that sales still rise, but the growth shrinks. People often mistake that bend for failure.")
    l = Scene("pond", "Fishing at the sweet spot", "A hump: how much a fish population grows at each size. Zero when empty, zero when full at 1,000, and highest at 500.")
    X, Y = l.axes("a", (0, 1000), (0, 60), range(0, 1001, 250), range(0, 61, 20), x0=48, x1=320, y0=208, y1=30, xname="fish in the pond", yname="new fish a year"); h = lambda v: 50 * 4 * v * (1000 - v) / 1e6
    l.path("c", curve(X, Y, h, 0, 1000), "mint", line=4); l.ball("b", X(1000), Y(0), 8, "amber"); l.text("t", 184, 140, "", 15, "amber")
    l.frame("Fish in a pond follow the same law. A **full** pond of 1,000 doesn't grow: food is short, and births just replace deaths.")
    l.frame("Keep it at **500** and it makes 50 new fish a year. You can catch 50 every year, forever.", {"b": {"x": f1(X(500)), "y": f1(Y(50))}, "t": {"text": "50 a year"}})
    l.frame("But catch 60 a year and the pond can never keep up. It shrinks, then shrinks faster, and then it's empty. Real fisheries have collapsed like this.", {"t": {"text": "catch 60? it collapses"}})
    q3 = inp("herd", "A range can hold 800 deer at most. At what herd size does it add the most deer each year?", 400, "Half the ceiling.")
    q4 = choice("catch", "By this law, a pond held at 200 fish and one held at 800 (of 1,000) add…", ["the same number of fish a year", "more at 800", "more at 200"], "200 × 800 and 800 × 200.", ["More parents, but little room.", "Lots of room, but few parents."])
    q5 = choice("which", "Which is most likely to follow an S-curve?", ["The share of homes with a microwave", "The number of days since you were born", "The height of a ball you throw"], "Slow, then fast, then nearly everyone has one.", ["That grows at a steady rate, with no ceiling.", "It goes up and comes down again."])
    rule = cloze("rule", "With a ceiling, growth goes with what's there × the {{room}} that's left. The curve is shaped like an {{S}}, and it climbs fastest at {{half}} of the ceiling.", ["time", "U", "the top"], "Nothing doubles forever.")
    back = choice("answer", "Why does the rumor stop spreading?", ["The people being told already know", "People get bored after a set time", "The number who know starts falling"], "The room that's left runs out.", ["Maybe, but it would level off even if nobody got bored.", "Nobody forgets here. The number just stops rising."], label="Back to the school", review=False)
    pool = last(
        inp("p1", "An S-curve levels off at 90 people. At how many does it climb fastest?", 45, "Half of 90."), choice("p2", "At the very start, logistic growth looks like…", ["exponential growth", "a straight line down", "no growth ever"], "There's still plenty of room, so nothing slows it.", ["It rises.", "It's slow, but it's growing by a steady percent."]),
        tf("p3", "A new app's downloads doubled every week for a month, so they'll keep doubling all year.", False, "Every market has a ceiling. The curve will bend."), inp("p4", "20 of 100 people know a secret. By the know × don't rule, what is the product?", 1600, "20 × 80."),
        choice("p5", "A population is exactly at its carrying capacity. It…", ["holds steady", "grows fastest", "dies out"], "No room left, so no growth.", ["That's at half.", "Nothing pushes it down."]), choice("p6", "A lily patch doubles daily and covers a pond in 30 days. When was half of it covered?", ["Day 29", "Day 15", "Day 20"], "One doubling before full.", ["It doubles, so half is one day earlier.", "Only a tiny part was covered then."]),
        choice("p7", "To keep a fishery productive forever, hold it near…", ["half of what the water can support", "as few fish as possible", "as many fish as it can hold"], "That's where it makes the most new fish.", ["Too few parents.", "A full pond adds nothing."]))
    C.lesson("rumor", "Why does a rumor stop spreading?", 9, "🗣️", "After this you can recognize growth that has a ceiling, and say when it's fastest.",
             [p, s, w, q1, q2, g, l, q3, q4, q5, rule, back] + pool,
             cards=[("logistic", "What does growth with a ceiling look like?", "An **S-curve**: like doubling at first, fastest at **half** the ceiling, then flat."), ("sustainable-catch", "At what size does a fish population add the most new fish?", "About **half** of what the water can hold. Full ponds don't grow, and near-empty ones have too few parents.")])


# ------------------------------------------------------------------ 3. equilibrium
def skydiver(C):
    def diver(sc, x=100, y=120):
        sc.ball("hd", x, y - 22, 11, "sand"); sc.path("bd", poly((x - 11, y - 10), (x + 11, y - 10), (x + 7, y + 22), (x - 7, y + 22)), "mint"); sc.path("lm", "M{} {}L{} {}M{} {}L{} {}M{} {}L{} {}M{} {}L{} {}".format(x - 10, y - 6, x - 32, y - 24, x + 10, y - 6, x + 32, y - 24, x - 5, y + 20, x - 20, y + 40, x + 5, y + 20, x + 20, y + 40), "mint", line=6)
    p = Scene("fall", "Faster and faster?", "A skydiver falling with arms and legs spread.")
    diver(p, 170, 120); p.path("wd", "M80 200V120M110 226V166M232 226V166M262 200V120", "slate", line=2.5); p.text("r", 170, 246, "", 16, "amber")
    p.frame("You jump from a plane. Gravity never lets up, so you should go faster and faster all the way down.")
    p.frame("You don't. After about 12 seconds your speed settles near **120 mph** and stays there. Who holds it?", {"r": {"text": "stuck at 120 mph"}})
    s = Scene("force", "Two forces meet", "A skydiver with an arrow down for weight, 180 pounds, and an arrow up for air drag that grows: 45 pounds at 60 mph, 180 at 120.")
    diver(s, 90, 116); s.arrow("w", 90, 164, 0, 66, "coral"); s.text("wt", 104, 214, "weight 180", 15, "coral", anchor="start"); s.arrow("d1", 90, 74, 0, -17, "sky", o=0); s.arrow("d2", 90, 74, 0, -66, "sky", o=0); s.text("dt", 104, 44, "", 15, "sky", anchor="start")
    s.text("l0", 216, 88, "0 mph: speeding up", 14, anchor="start", o=None); s.text("l1", 216, 118, "60 mph: still gaining", 14, anchor="start", o=0); s.text("l2", 216, 148, "120 mph: balanced", 14, "amber", anchor="start", o=0)
    for k, y in (("l0", 88), ("l1", 118), ("l2", 148)): s.ids[k]["x"] = 190
    s.frame("Say you weigh 180 pounds with gear. At first nothing holds you, so you speed up.")
    s.frame("Air pushes back, and its push grows with speed **squared**. At 60 mph it's 45 pounds.", mg(show("d1", "l1"), {"dt": {"text": "air 45"}}))
    s.frame("Double the speed, four times the push: at 120 mph it's **180**. The forces cancel, and your speed stops changing.", mg(hide("d1"), show("d2", "l2"), {"dt": {"text": "air 180"}}))
    s.frame("A state where the pushes cancel and nothing changes is an **equilibrium**. For a falling thing it's called **terminal speed**.")
    q1 = inp("drag", "A cyclist fights 5 pounds of air drag at 10 mph. How many pounds at 20 mph?", 20, "Twice the speed, four times the drag.", unit="pounds", mistakes=[{"answer": 10, "feedback": "Drag goes with the square of the speed."}])
    w = Scene("test", "Push it and see", "On a line of speeds, arrows on both sides of 120 point toward 120: slower divers speed up, faster ones slow down.")
    X = w.numline("n", 60, 180, y=120, step=20, zero=False, size=13); w.ball("e", X(120), 120, 9, "amber"); w.arrow("a1", X(72), 88, 60, 0, "mint", o=0); w.arrow("a2", X(168), 88, -60, 0, "coral", o=0); w.text("t1", X(83), 70, "speeds up", 14, "mint", o=0); w.text("t2", X(157), 70, "slows down", 14, "coral", o=0); w.text("r", 170, 200, "", 17, "amber")
    w.frame("Is that balance solid? Nudge it. Tuck in and fall at 100: the air pushes less than your weight, so you **speed up**.", show("a1", "t1"))
    w.frame("Dive to 150: the air pushes more than your weight, so you **slow down**.", show("a2", "t2"))
    w.frame("Both arrows point home. An equilibrium that pulls you back is **stable**.", {"r": {"text": "stable: it pulls you back"}})
    h = Scene("bowl", "Bowl or hilltop", "One marble at the bottom of a bowl, another on top of a hill. A nudge brings the first one back and sends the second one away.")
    h.path("b", "M24 70Q86 236 148 70", "slate", line=5); h.ball("m1", 86, 142, 10, "mint"); h.path("t", "M192 176Q254 10 316 176", "slate", line=5); h.ball("m2", 254, 83, 10, "coral"); h.text("t1", 86, 206, "stable", 16, "mint"); h.text("t2", 254, 206, "unstable", 16, "coral"); h.text("r", 170, 242, "", 15, "amber")
    h.frame("Both marbles are balanced. But nudge them. The left one rolls back. The right one never does.")
    h.frame("That one's equilibrium is **unstable**. In theory it could sit there forever. In practice it won't.", {"m2": {"x": 296, "y": 116}})
    h.frame("Unstable points are often **tipping points**: a little to one side ends one way, and a little to the other ends another.", {"r": {"text": "a tipping point"}})
    q2 = choice("stable", "Which equilibrium is stable?", ["A thermostat holding a room at 70°", "A pencil balanced on its tip", "A ball resting on top of a roof ridge"], "Too cold: heat comes on. Too warm: it goes off. It pulls back.", ["The slightest nudge and it falls.", "It rolls off one side or the other."])
    q3 = choice("debt", "Your savings earn \\$40 a month in interest when they're at \\$8,000, and you withdraw exactly \\$40 a month. If one month you take a bit too much, then…", ["interest shrinks and the savings slowly drain", "the savings climb back to \\$8,000", "nothing changes"], "Less money, less interest, same withdrawals. An unstable balance.", ["Nothing pulls them back: they now earn less than you take.", "They now earn less than \\$40."])
    g = graph("drag-g", "The curve is the air's push at each speed. The flat line is your weight, 180. **Slide your speed to the equilibrium.**", x=[-10, 172], y=[-24, 330], gridX=20, gridY=60, xLabel="mph", yLabel="pounds", params=[{"name": "v", "label": "speed", "min": 0, "max": 160, "value": 40}],
              plots=[{"expr": "x^2/80", "color": SKY, "domain": ["0", "172"]}, {"expr": "180", "color": "#F2A69B", "domain": ["0", "172"]}], points=[{"x": "v", "y": "v^2/80", "color": AMBER, "drag": "v"}], readouts=[{"label": "air", "expr": "v^2/80", "digits": 0, "unit": "lb"}, {"label": "left over, down", "expr": "180-v^2/80", "digits": 0, "unit": "lb"}],
              goal={"expr": "v", "equals": 120, "tolerance": 1, "text": "Forces cancel"}, explain="Where the lines cross, nothing is left over. Left of the crossing you speed up, right of it you slow down.")
    q4 = choice("chute", "An open parachute lands you at 12 mph instead of 120. At any given speed, how many times more drag must it have than your body?", ["100 times", "10 times", "20 times"], "At a tenth of the speed, the squared part is 100 times smaller. The parachute has to make up for all of it.", ["The speed is 10 times smaller, but drag goes with its square.", "Square the 10."])
    rule = cloze("rule", "At an {{equilibrium}} nothing changes. If a nudge fades away, it's {{stable}}. If a nudge grows, it's {{unstable}}: a tipping point.", ["average", "equal"], "Nudge it, and watch the arrows.")
    back = choice("answer", "What holds a skydiver at 120 mph?", ["The air's push has grown to match the weight", "Gravity weakens on the way down", "The body can't move any faster"], "Faster means more push, slower means less, so 120 is stable.", ["It's practically the same all the way down.", "Tuck in or dive head first, and you'll go faster."], label="Back to the jump", review=False)
    pool = last(
        choice("p1", "At terminal speed, a falling raindrop is…", ["moving at a constant speed", "standing still", "speeding up slowly"], "The forces cancel, so the speed doesn't **change**.", ["Balanced forces keep a speed, whatever it is.", "Not any more."]), inp("p2", "A car has 100 pounds of air drag at 40 mph. How many pounds at 80 mph?", 400, "4 times."),
        choice("p3", "Water flows into a sink at a steady rate and drains faster the deeper it is. The level…", ["settles at a steady depth", "rises until it overflows", "drops until it's empty"], "Deeper: it drains more. Shallower: it fills. Stable.", ["The deeper it gets, the faster it drains.", "Water keeps coming in."]), choice("p4", "Lying flat instead of diving head first makes your terminal speed…", ["lower", "higher", "the same"], "More drag at every speed, so balance comes sooner.", ["More air hits you, not less.", "The drag changes, so the balance does."]),
        tf("p5", "Every equilibrium pulls you back if you're nudged away.", False, "Only stable ones do."), choice("p6", "A crowd starts clapping only if enough others clap. That threshold is…", ["a tipping point", "a stable equilibrium", "a terminal speed"], "Just over it, everyone claps. Just under, it dies out.", ["Things move away from it, not toward it.", "Nothing is falling."]),
        inp("p7", "Rust eats 5 tons of a bridge's paint each year however much there is, and crews add 5 tons a year. By how many tons does the total change each year?", 0, "In equals out: an equilibrium."))
    C.lesson("skydiver", "Why don't skydivers fall faster and faster?", 9, "🪂", "After this you can find an equilibrium and tell whether a nudge fades or grows.",
             [p, s, q1, w, h, q2, q3, g, q4, rule, back] + pool,
             cards=[("equilibrium", "What is an equilibrium?", "A state where the pushes **cancel** and nothing changes, like a skydiver's steady 120 mph."), ("stable-unstable", "How do you tell a stable equilibrium from an unstable one?", "**Nudge it.** Stable: it comes back, like a marble in a bowl. Unstable: it runs away, like a marble on a hilltop.")])


# ------------------------------------------------------------------ 4. Euler's method
def forecast(C):
    p = Scene("map", "Tomorrow, computed", "A weather map split into squares, each with a number.")
    for i, path in enumerate(cells(70, 30, 200, 160, 5, 4, gap=4)): p.path("c%d" % i, path, ("deep", "slate", "sky", "slate")[(i * 7 + i // 5) % 4], o=.75)
    for i, t in enumerate(("61", "64", "66", "70", "71", "58", "60", "63", "66", "69", "55", "57", "61", "63", "66", "52", "55", "58", "60", "62")): p.text("t%d" % i, 88.5 + 40.8 * (i % 5), 54 + 41 * (i // 5), t, 14)
    p.text("r", 170, 230, "", 16, "amber")
    p.frame("A weather model starts from what's true **now**: the temperature, wind and pressure in millions of boxes.")
    p.frame("It has rules for how fast each one is changing. But no formula for tomorrow exists. So how does it get there?", {"r": {"text": "now → tomorrow?"}})
    s = working("walk", "One small step at a time", "Working: starting at 100 and growing at 50 percent a day. After one day 150, after two days 225.", "rate = half of what's there",
                [("day 0", "100"), ("rate", "50 a day"), ("day 1", "100 + 50 = 150"), ("rate", "75 a day"), ("day 2", "150 + 75 = 225")],
                [("Try it on algae: 100 grams, growing each day by half of what's there.", 1), ("Right now that's 50 a day.", 2), ("Pretend the rate holds for a whole day. Then tomorrow there are 150.", 3), ("But now it's growing faster: 75 a day. Take the next step with the **new** rate: 225.", 5),
                 ("That's the whole trick, called **Euler's method**: look at the rate, take a step, look again.", 5)], x=112, y=80, size=18, gap=33, sign="→")
    q1 = inp("tank", "A tank holds 80 gallons and leaks a quarter of what's in it per hour. Take two one-hour steps. How many gallons are left?", 45, "80 − 20 = 60, then 60 − 15 = 45.", unit="gallons", mistakes=[{"answer": 40, "feedback": "The second hour starts from 60, so it loses 15, not 20."}])
    q2 = inp("half", "A ball is moving at 30 feet per second and slowing by 10 feet per second each second. You take a step of **half** a second. What's its new speed?", 25, "10 × ½ = 5 less.", unit="feet per second", mistakes=[{"answer": 20, "feedback": "That's a whole second. Rate × half a second is 5."}])
    c = Scene("compare", "Smaller steps, closer truth", "The true curve and two staircases of straight steps. With one-day steps the end is 225, with half-day steps 244, and the true value is 272.")
    X, Y = c.axes("a", (0, 2), (80, 290), (0, .5, 1, 1.5, 2), range(100, 281, 60), x0=52, x1=300, y0=208, y1=24, xname="days", yname="grams", xfmt=lambda v: {0: "0", .5: "½", 1: "1", 1.5: "1½", 2: "2"}[v])
    f = lambda t: 100 * math.exp(.5 * t)
    c.path("t", curve(X, Y, f, 0, 2), "mint", line=4); c.path("e1", seg(*[(X(i), Y(100 * 1.5 ** i)) for i in range(3)]), "coral", line=3, o=0); c.path("e2", seg(*[(X(i / 2), Y(100 * 1.25 ** i)) for i in range(5)]), "amber", line=3, o=0)
    c.text("l0", 306, Y(272) + 4, "272", 14, "mint", anchor="start"); c.text("l2", 306, Y(244) + 4, "244", 14, "amber", anchor="start", o=0); c.text("l1", 306, Y(225) + 6, "225", 14, "coral", anchor="start", o=0)
    c.frame("Algae don't wait until midnight to grow faster. The true curve bends all the time, and reaches 272.")
    c.frame("One-day steps go straight where the truth bends. They end at 225: too low.", show("e1", "l1"))
    c.frame("Half-day steps check the rate twice as often: 244. Smaller steps, closer to the truth, but **more work**.", show("e2", "l2"))
    q3 = choice("smaller", "You halve the step size in Euler's method. What do you get?", ["About half the error, for twice the work", "Exactly the true answer", "The same error, sooner"], "In the lesson, 47 off became 28 off: a bit more than half.", ["Closer, never exact.", "Smaller steps track the bends better."])
    g = graph("euler", "The dashed curve is a cooling cup's true gap. The line is computed in steps. **Shrink the steps until the dot at 2 minutes is within 2 degrees of the truth.** Try the biggest steps first.", x=[-0.6, 10.6], y=[-34, 112], gridX=2, gridY=20, xLabel="minutes", yLabel="gap",
              params=[{"name": "n", "label": "steps", "min": 4, "max": 60, "value": 4, "step": 1, "digits": 0}], plots=[{"expr": "100*exp(-0.5*x)", "color": "mist", "dashed": True, "domain": ["0", "10"]}, {"expr": "100*(1-5/n)^floor(x*n/10+0.000001)*(1-0.5*(x-floor(x*n/10+0.000001)*10/n))", "color": MINT, "domain": ["0", "2"]}, {"expr": "100*(1-5/n)^floor(x*n/10+0.000001)*(1-0.5*(x-floor(x*n/10+0.000001)*10/n))", "color": MINT, "domain": ["2", "10"]}],
              points=[{"x": "2", "y": "100*(1-5/n)^floor(2*n/10+0.000001)*(1-0.5*(2-floor(2*n/10+0.000001)*10/n))", "color": AMBER, "label": "check"}], readouts=[{"label": "at 2 min", "expr": "100*(1-5/n)^floor(2*n/10+0.000001)*(1-0.5*(2-floor(2*n/10+0.000001)*10/n))", "digits": 1}, {"label": "true", "expr": "100*exp(-1)", "digits": 1}],
              goal={"expr": "abs(100*exp(-1)-100*(1-5/n)^floor(2*n/10+0.000001)*(1-0.5*(2-floor(2*n/10+0.000001)*10/n)))", "below": 2, "text": "Within 2 degrees at the dot"}, explain="With 4 giant steps the coffee gets colder than the room and bounces back, which is nonsense. Big steps don't just miss. They can go wild.")
    b = working("fly", "Why ten days is hard", "Working: an error of 1 degree doubling every 2 days: 2 degrees after 2 days, 4 after 4, 32 after 10.", "1° off, doubling every 2 days",
                [("day 2", "2°"), ("day 4", "4°"), ("day 6", "8°"), ("day 10", "32°")],
                [("Weather has a second problem. The start is never measured perfectly, and small errors **grow**.", 0), ("Say an error doubles every two days. One degree becomes 2, then 4, then 8.", 3), ("After ten days it's 32 degrees, and the forecast is worthless.", 4), ("Systems like this are called **chaotic**. It's the “butterfly effect”: the rules are exact, but tiny differences take over.", 4)], x=130, sign="→")
    q4 = inp("chaos", "A forecast starts out 1° wrong, and the error doubles every 2 days. Better thermometers cut the start to ¼°. How many **more** days does it take to reach the same size?", 4, "Two doublings, ¼ → ½ → 1, take 4 days. Four times the precision buys only 4 days.", unit="days", mistakes=[{"answer": 2, "feedback": "From ¼ to 1 takes two doublings."}])
    q5 = choice("ens", "A forecaster runs the model 50 times, each with a slightly different start. In 35 of them it rains tomorrow. What should they say?", ["70% chance of rain", "It will rain", "Nobody can know"], "35 of 50. That's how real forecast percentages are made.", ["15 of the runs stayed dry.", "The 50 runs do say something: how sure to be."], review=False)
    rule = cloze("rule", "To step into the future: new = old + {{rate}} × step. Then find the rate {{again}}. Smaller steps are more {{exact}} but take more work.", ["time", "once", "wild"], "Euler's method, and most of modern simulation.")
    back = choice("answer", "No formula for tomorrow's weather exists. How do computers forecast it?", ["They take many small steps, updating every rate as they go", "They look up a similar day in the past", "They draw a straight line from today's trend"], "Millions of boxes, minutes at a time.", ["That was once tried. No two days are alike enough.", "That's one giant step. The rates change."], label="Back to the map", review=False)
    pool = last(
        inp("p1", "It's 60° now and warming 4° an hour. One step of 3 hours gives what temperature?", 72, "60 + 4 × 3."), inp("p2", "10 rabbits, growing by their own number each month (rate = what's there). After 3 one-month steps?", 80, "20, 40, 80."),
        choice("p3", "Euler's steps for a curve that bends **upward** come out…", ["too low", "too high", "exactly right"], "Each step goes straight while the truth curls up.", ["That's for a curve bending down.", "Only a straight line is followed exactly."]), choice("p4", "A game moves a ball 60 times a second. At 30 feet per second, how far does each step move it?", ["half a foot", "2 feet", "30 feet"], "30 ÷ 60.", ["That's 60 ÷ 30.", "That's a whole second."]),
        tf("p5", "In a chaotic system the rules are random.", False, "The rules are exact. It's the tiny errors that grow."), inp("p6", "An error doubles every 3 days. How many times bigger is it after 9 days?", 8, "2 × 2 × 2."),
        choice("p7", "Why not simply use extremely tiny steps?", ["It takes far more computing", "The answers get worse and worse at once", "Rates don't exist for tiny steps"], "Tomorrow's forecast has to be ready before tomorrow.", ["They get better, up to a point.", "That's exactly where a rate makes sense."]))
    C.lesson("forecast", "How does a computer predict tomorrow?", 10, "🌦️", "After this you can step any rule forward by hand, and say why long forecasts fail.",
             [p, s, q1, q2, c, q3, g, b, q4, q5, rule, back] + pool,
             cards=[("euler", "What is one step of Euler's method?", "**new = old + rate × step.** Then work out the new rate and step again."), ("chaos", "Why can't anyone forecast the weather a month ahead?", "Weather is **chaotic**: small errors in the starting measurements keep doubling until they swamp the forecast.")])


# ------------------------------------------------------------------ 5. oscillation
def coil(x0, x1, y, n=9, h=11):
    """A zigzag spring from x0 to x1."""
    w = (x1 - x0 - 16) / (2 * n)
    return seg((x0, y), (x0 + 8, y), *[(x0 + 8 + w * (i + .5), y + (h if i % 2 else -h)) for i in range(2 * n)], (x1 - 8, y), (x1, y))


def spring(C):
    p = Scene("cart", "Pull and let go", "A cart on a spring, stretched to the right of its rest point.")
    p.path("wl", "M30 60V160", "white", line=5); p.path("fl", "M30 160H320", "slate", line=3); p.path("sp", coil(32, 210, 130), "sky", line=3); p.rect("ct", 210, 106, 60, 46, "mint", r=8); p.path("rest", "M190 80V160", "amber", line=2); p.text("rt", 190, 72, "rest", 14, "amber"); p.text("r", 170, 212, "", 16, "amber")
    p.frame("A cart on a spring. Pull it to the right and let go. It rushes back, past the middle, and out the other side.")
    p.frame("Nobody pushes it. Why doesn't it stop in the middle, where the spring is slack?", {"r": {"text": "why overshoot?"}})
    s = Scene("why", "Pull and speed take turns", "Three positions of the cart. Far right: big pull left, no speed. Middle: no pull, top speed. Far left: big pull right, no speed.")
    for i, (x, lab) in enumerate(((236, "right end"), (170, "middle"), (104, "left end"))):
        y = 46 + 72 * i; o = None if i == 0 else 0; s.path("f%d" % i, "M30 {}H310".format(y + 20), "slate", line=2, o=o); s.path("s%d" % i, coil(30, x, y, h=8), "sky", line=2.5, o=o); s.rect("c%d" % i, x, y - 16, 40, 34, "mint", r=6, o=o)
    s.arrow("a0", 232, 24, -52, 0, "coral"); s.text("t0", 172, 29, "pull", 14, "coral", anchor="end"); s.arrow("a1", 164, 98, -52, 0, "amber", o=0); s.text("t1", 104, 103, "speed", 14, "amber", anchor="end", o=0); s.arrow("a2", 150, 170, 52, 0, "coral", o=0); s.text("t2", 210, 175, "push", 14, "coral", anchor="start", o=0); s.text("r", 170, 246, "", 15, "amber")
    s.frame("At the right end the spring pulls hardest, and the cart isn't moving yet. Twice the stretch, twice the pull.")
    s.frame("In the middle there's **no pull**, but by now the cart has its **top speed**. Nothing stops it, so it sails through.", show("f1", "s1", "c1", "a1", "t1"))
    s.frame("On the left the spring pushes back. The cart slows, stops and returns.", show("f2", "s2", "c2", "a2", "t2"))
    s.frame("The rule: how fast the speed changes = −(a number) × position. Always a pull **toward** the middle.", {"r": {"text": "acceleration = −k × position"}})
    q1 = choice("where", "Where on its swing does a playground swing move fastest?", ["At the bottom", "At the ends", "Halfway up"], "No pull left there, and all the speed gathered.", ["At the ends it stops for an instant.", "It's still speeding up there."])
    w = Scene("waves", "Which curve does this?", "A sine wave with its slope drawn under it. Where the sine crosses upward the slope is 1, at the top 0, crossing down −1. The slopes trace a cosine.")
    X = lambda t: 34 + 280 * t / (2 * math.pi)
    for k, (yy, c, f, lab) in enumerate(((66, "mint", math.sin, "sin t"), (176, "sky", math.cos, "its slope"))):
        w.path("x%d" % k, "M{} {}H{}".format(28, yy, 320), "slate", line=2); w.path("w%d" % k, seg(*[(X(i * math.pi / 30), yy - 38 * f(i * math.pi / 30)) for i in range(61)]), c, line=4, o=None if k == 0 else 0); w.text("n%d" % k, 306, yy - 22 - 24 * k, lab, 14, c, anchor="end", o=None if k == 0 else 0)
    sl = [(0, 1), (math.pi / 2, 0), (math.pi, -1), (1.5 * math.pi, 0)]
    w.path("tn", "".join(seg((X(t) - 13, 66 - 38 * math.sin(t) + 13 * m * .85), (X(t) + 13, 66 - 38 * math.sin(t) - 13 * m * .85)) for t, m in sl), "amber", line=4, o=0); w.dots("dt", [[f1(X(t)), f1(176 - 38 * m)] for t, m in sl], 4, 6, "amber", o=0); w.text("r", 170, 246, "", 15, "amber")
    w.frame("Which curve has a slope whose slope is its own **opposite**? You've met it: the wave from the Ferris wheel.")
    w.frame("Read off the slope of sin t. Crossing upward: 1. At the top: 0. Crossing down: −1. At the bottom: 0.", show("tn", "dt"))
    w.frame("The slopes make a wave too: the **cosine**. The slope of sin is cos.", mg(show("w1", "n1"), {"r": {"text": "slope of sin t = cos t"}}))
    w.frame("Do it again: the slope of cos is **−sin**. Two steps bring you to the opposite of where you began, exactly the spring's rule.", {"r": {"text": "slope of the slope of sin t = −sin t"}})
    q2 = choice("cos0", "sin t is at its lowest point. What is its slope there?", ["0", "−1", "1"], "Flat for an instant, like every top and bottom. The cosine is 0 there.", ["−1 is its height.", "That's where it crosses going up."])
    q3 = choice("which", "Position is sin t. What is the acceleration, the slope of the slope?", ["−sin t", "cos t", "sin t"], "sin → cos → −sin.", ["That's the speed, one step.", "Minus: it always pulls back toward the middle."])
    t = working("time", "How long is one bounce?", "Working: the time for one bounce goes with the square root of weight over stiffness. Four times the weight doubles it. Four times the stiffness halves it.", "time ~ √(mass ÷ stiffness)",
                [("4 × the mass", "2 × the time"), ("9 × the mass", "3 × the time"), ("4 × as stiff", "½ the time"), ("twice as far", "same time!")],
                [("A heavier cart is slower to turn around. But it goes with the **square root**: four times the mass, twice the time.", 2), ("A stiffer spring pulls it back sooner.", 3), ("And the surprise: pull it **twice as far** and a bounce takes just as long. Longer trip, but a stronger pull. That's why clocks can trust a swing.", 4)], x=166, sign="→", size=19)
    q4 = inp("mass", "A child bobs on a spring horse once a second. A parent weighs 4 times as much. How many seconds does one bob take now?", 2, "√4 = 2.", unit="seconds", mistakes=[{"answer": 4, "feedback": "It goes with the square root of the mass."}])
    g = graph("shock", "A car hits a bump. With weak shock absorbers it keeps bouncing. **Turn up the damping until the bounce after the first dip is under 5%.**", x=[-0.4, 12.6], y=[-112, 116], gridX=2, gridY=50, xLabel="time", yLabel="% of the bump", params=[{"name": "d", "label": "damp", "min": 0, "max": 0.9, "value": 0.05}],
              plots=[{"name": "f", "expr": "100*exp(-d*x)*cos(x)", "color": MINT, "domain": ["0", "12.6"]}, {"expr": "100*exp(-d*x)", "color": "mist", "dashed": True, "domain": ["0", "12.6"]}], points=[{"x": "2*pi", "y": "f(2*pi)", "color": AMBER, "label": "next bounce"}], readouts=[{"label": "next bounce", "expr": "f(2*pi)", "digits": 0, "unit": "%"}],
              goal={"expr": "f(2*pi)", "below": 5, "text": "Under 5%"}, explain="Friction feeds in a push against the **speed**, and the wave shrinks inside a decaying envelope: your exponential and your sine, multiplied.")
    q5 = choice("push", "To get a friend high on a swing, you should push…", ["once each swing, in time with it", "as fast as you can", "harder and harder, at random moments"], "Small pushes that keep time add up. That's **resonance**, and it's also why bridges get dampers.", ["Half of those pushes would work against the swing.", "Badly timed pushes cancel."])
    rule = cloze("rule", "A pull toward the middle that grows with {{distance}} makes a {{sine}} wave. The slope of sin is {{cos}}, and the slope of cos is −sin.", ["speed", "straight", "tan"], "Springs, swings, strings and tides.")
    back = choice("answer", "Why doesn't the cart stop in the middle?", ["There's no pull there, but it has its top speed", "The spring pushes it through", "Its weight keeps pulling it"], "With nothing to slow it, it carries on.", ["The spring is slack there.", "Weight pulls down, not sideways."], label="Back to the cart", review=False)
    pool = last(
        inp("p1", "A spring pulls with 6 pounds when stretched 2 inches. How many pounds at 5 inches?", 15, "3 pounds per inch."), choice("p2", "The slope of sin t at t = 0 is…", ["1", "0", "−1"], "cos 0 = 1. It's climbing its steepest.", ["Its **height** is 0 there.", "That's half a wave later."]),
        inp("p3", "A pendulum's time goes with the square root of its length. One swings in 2 seconds. How many seconds for one 9 times as long?", 6, "√9 = 3 times as long."), choice("p4", "You pull a pendulum back a little farther. Each swing takes…", ["about the same time", "much longer", "much less time"], "Farther to go, but a stronger pull.", ["It goes faster, too.", "It has farther to go, too."]),
        choice("p5", "With no friction at all, a spring would…", ["bounce forever", "stop after a while", "bounce higher each time"], "Nothing takes its energy.", ["Something would have to slow it.", "That needs someone pushing in time."]), tf("p6", "A bouncing cart speeds up fastest when it's moving fastest.", False, "At top speed there's no pull at all. The pull is greatest at the ends."),
        choice("p7", "A guitar string is made tighter. It vibrates…", ["faster, so the note is higher", "slower, so the note is lower", "at the same speed, but louder"], "Stiffer means a quicker return.", ["Tighter pulls it back sooner.", "Loudness is how far you pluck it."]))
    C.lesson("spring", "Why does a spring overshoot?", 10, "🎢", "After this you can say why things swing, and that the slope of sine is cosine.",
             [p, s, q1, w, q2, q3, t, q4, g, q5, rule, back] + pool,
             cards=[("slope-of-sine", "What are the slopes of sin and cos?", "The slope of **sin** is **cos**. The slope of **cos** is **−sin**."), ("oscillation", "What makes something swing back and forth?", "A pull toward the middle that grows with **distance**. It arrives with speed, overshoots and is pulled back.")])


# ------------------------------------------------------------------ 6. epidemics
def outbreak(C):
    p = Scene("chain", "One, three, nine", "One infected person passes it to three, and each of those to three more: nine.")
    p.ball("a", 170, 36, 13, "coral")
    for i in range(3):
        x = 66 + 104 * i; p.path("l%d" % i, seg((170, 50), (x, 98)), "slate", line=2); p.ball("b%d" % i, x, 110, 12, "coral")
        for j in range(3): xx = x - 32 + 32 * j; p.path("m%d%d" % (i, j), seg((x, 123), (xx, 172)), "slate", line=2); p.ball("c%d%d" % (i, j), xx, 183, 10, "coral")
    p.text("r", 170, 236, "", 16, "amber")
    p.frame("Someone brings a new illness to town. Each sick person passes it to **3** others. Then 9, then 27.")
    p.frame("Vaccinating every single person is hopeless. How many are **enough** to stop it?", {"r": {"text": "how many are enough?"}})
    s = Scene("block", "Break the chain", "One sick person meets three others. Two of the three are immune, so only one catches it.")
    s.ball("a", 170, 50, 16, "coral")
    for i, c in enumerate(("mint", "coral", "mint")): x = 70 + 100 * i; s.path("l%d" % i, seg((170, 68), (x, 134)), "slate", line=2.5); s.ball("b%d" % i, x, 150, 15, "coral"); s.ball("v%d" % i, x, 150, 15, "mint", o=0); s.text("t%d" % i, x, 188, "immune", 14, "mint", o=0)
    s.text("r", 170, 232, "R = 3", 18, "amber")
    s.frame("The number each case infects, when nobody is immune, is called **R**. Here it's 3.")
    s.frame("Suppose 2 of every 3 people are immune. The sick person still **meets** three, but only one catches it.", mg(show("v0", "v2", "t0", "t2"), hide("b0", "b2"), {"r": {"text": "3 × ⅓ = 1"}}))
    s.frame("One case makes one case: it no longer grows. A little more immunity and each case makes **less than one**. The outbreak shrinks by itself.", {"r": {"text": "below 1, it dies out"}})
    q1 = inp("eff", "R is 5, and 60% of people are immune. How many others does each case infect now?", 2, "40% can still catch it: 5 × 0.4 = 2. Still growing.", mistakes=[{"answer": 3, "feedback": "60% are immune, so only 40% of the 5 catch it."}])
    w = working("thresh", "Enough is enough", "Working: R times the share who can catch it must be at most 1. So that share is 1 over R, and the immune share is 1 minus 1 over R. For R = 3 that's 67 percent, for R = 5, 80 percent, for measles, R = 15, 93 percent.", "immune share needed = 1 − 1/R",
                [("R = 2", "50%"), ("R = 3", "67%"), ("R = 5", "80%"), ("R = 15", "93%  (measles)")],
                [("For each case to make at most one, R × (share who can catch it) must be 1 or less. That share is at most 1/R.", 0), ("So for R = 2, half must be immune. For R = 3, two thirds.", 2), ("The more it spreads, the more you need. Measles is around 15: 1 − 1/15 is **93%**. That's why small dips in vaccination bring it back.", 4), ("Above the line, even people who can't be vaccinated are protected. It's called **herd immunity**.", 4)], x=130, sign="→")
    q2 = inp("need", "R is 4. What percent of people must be immune to stop the growth?", 75, "1 − ¼.", unit="%", mistakes=[{"answer": 25, "feedback": "That's the share who may still catch it."}])
    q3 = choice("leaky", "R is 5, so 80% must be immune. The vaccine works for 90% of the people who get it. How many need the shot?", ["More than 80%, about 89%", "Exactly 80%", "Fewer, about 72%"], "80 ÷ 0.9 ≈ 89. Not everyone who gets it is protected.", ["90% of 80% is only 72% immune.", "That's how many would be immune if 80% got the shot."])
    c = Scene("wave", "Rise, peak, fall", "The number sick at once rises, peaks when enough people are immune, and falls. With fewer contacts the hump is lower and later.")
    def sir(R0, n=600, dt=.1, g=.2):
        S, I, out = .999, .001, []
        for i in range(n): out.append((i * dt, I)); a = R0 * g * S * I * dt; b = g * I * dt; S -= a; I += a - b
        return out
    a, b = sir(3, 1010), sir(1.7, 1500)
    X, Y = c.axes("a", (0, 100), (0, 40), range(0, 101, 20), range(0, 41, 10), x0=48, x1=322, y0=208, y1=26, xname="days", yname="% sick at once")
    c.path("w1", seg(*[(X(t), Y(100 * i)) for t, i in a[::12] if t <= 100]), "coral", line=4); c.path("w2", seg(*[(X(t), Y(100 * i)) for t, i in b[::12] if t <= 100]), "mint", line=4, o=0)
    tp, ip = max(a, key=lambda q: q[1]); c.ball("pk", X(tp), Y(100 * ip), 7, "amber", o=0); c.text("pt", X(tp) + 12, Y(100 * ip) + 2, "each case makes 1", 14, "amber", anchor="start", o=0); c.text("ft", 246, 110, "fewer contacts", 14, "mint", o=0)
    c.frame("Leave it alone and it still peaks. As people catch it and recover, they become immune.")
    c.frame("The **peak** comes when the immune share reaches the line, 1 − 1/R. From then on each case makes less than one.", show("pk", "pt"))
    c.frame("Cut contacts and R itself drops. The wave is lower and later, and **fewer** people catch it in total. This is “flattening the curve”.", mg(show("w2", "ft"), {"pk": {"o": .4}, "pt": {"o": 0}}))
    q4 = choice("peak", "At the peak of an outbreak with R = 2, about how many people are already immune or sick?", ["Half", "Everyone", "One in ten"], "Growth stops when each case makes one: 2 × ½.", ["It turns around long before that.", "2 × 0.9 = 1.8: still growing fast."])
    g = graph("line", "Across: the share who are immune. Up: how many people each case infects, starting from R = 6. **Slide until each case infects just one.**", x=[-9, 106], y=[-0.8, 6.8], gridX=20, gridY=1, xLabel="% immune", yLabel="new cases each", params=[{"name": "v", "label": "immune", "min": 0, "max": 100, "value": 20}],
              plots=[{"expr": "6*(1-x/100)", "color": MINT, "domain": ["0", "100"]}, {"expr": "1", "color": "mist", "dashed": True, "domain": ["0", "106"]}], points=[{"x": "v", "y": "6*(1-v/100)", "color": AMBER, "drag": "v"}], readouts=[{"label": "each case infects", "expr": "6*(1-v/100)", "digits": 2}], goal={"expr": "6*(1-v/100)", "equals": 1, "tolerance": 0.05, "text": "Just one"}, explain="About 83%: 1 − 1/6. One percent more or less decides whether it fades or flares.")
    q5 = inp("fade", "Now each case infects only half a person on average. 800 are sick this week. A week is one round. How many new cases in three rounds' time?", 100, "400, 200, 100.", review=False)
    rule = cloze("rule", "R is how many people one case infects when nobody is {{immune}}. An outbreak shrinks once each case makes less than {{one}} new one. That takes an immune share of {{1 − 1/R}}.", ["sick", "zero", "1/R"], "You don't need everyone.")
    back = choice("answer", "Each case infects 3 others. What's enough to stop it?", ["A bit over two thirds immune", "Everyone immune", "A third immune"], "3 × ⅓ = 1. Beyond that, it shrinks.", ["The last third is protected by the others.", "3 × ⅔ = 2: it still doubles."], label="Back to the town", review=False)
    pool = last(
        inp("p1", "R is 10. What percent must be immune to stop it?", 90, "1 − 1/10.", unit="%"), inp("p2", "One person tells 2 others, who each tell 2 new ones, and so on. How many are told in the 5th round?", 32, "2, 4, 8, 16, 32."),
        choice("p3", "Each case now infects 0.9 others. The outbreak is…", ["shrinking", "growing slowly", "steady"], "Less than 1, so each round is smaller.", ["Growing needs more than 1.", "Steady is exactly 1."]), choice("p4", "Masks halve the chance of passing on an illness with R = 1.8. It now…", ["dies out", "still spreads", "spreads twice as fast"], "0.9, under 1.", ["1.8 ÷ 2 is below 1.", "Halving makes it slower."]),
        tf("p5", "At the peak of an outbreak, new infections stop.", False, "They keep coming, but as many people recover as fall ill."), choice("p6", "Which idea spreads by the same math?", ["A video people pass to friends", "A letter sent to one person", "A clock ticking"], "Shares per viewer is its R.", ["It isn't passed on.", "Each tick doesn't cause more ticks."]),
        inp("p7", "R is 2 and 30% are immune. How many does each case infect?", 1.4, "2 × 0.7."))
    C.lesson("outbreak", "How many vaccinations are enough?", 9, "🦠", "After this you can work out when an outbreak grows and how much immunity stops it.",
             [p, s, q1, w, q2, q3, c, q4, g, q5, rule, back] + pool,
             cards=[("r-number", "What does R mean, and what is special about 1?", "How many people one case **infects** when nobody is immune. Once each case makes **less than 1**, the outbreak shrinks."), ("herd-immunity", "What share must be immune to stop an illness with R = 5?", "**1 − 1/R = 80%.** Then each case makes at most one more.")])


# ------------------------------------------------------------------ 7. predator and prey
def rabbits(C):
    def lv(n=4000, dt=.005, r0=90., f0=20.):
        out, R, F_ = [], r0, f0
        d = lambda R, F_: (R * (1 - F_ / 20), F_ * (R / 50 - 1) * .8)
        for i in range(n):
            out.append((i * dt, R, F_))
            a = d(R, F_); b = d(R + a[0] * dt / 2, F_ + a[1] * dt / 2); R += b[0] * dt; F_ += b[1] * dt
        return out
    sim = lv()
    per = next(t for t, R, F_ in sim if t > 3 and abs(R - 90) < 1 and F_ < 21 and F_ > 19.5)
    p = Scene("field", "Two numbers, chasing", "Rabbits as sand dots and foxes as coral dots on a meadow.")
    p.rect("fd", 20, 24, 300, 176, "slate", r=16, o=.35); p.dots("rb", [[60, 60], [96, 92], [140, 52], [176, 110], [70, 140], [126, 150], [210, 64], [246, 120], [190, 164], [276, 76], [104, 176], [288, 164]], 12, 8, "sand"); p.dots("fx", [[158, 84], [234, 158], [84, 112]], 3, 10, "coral")
    p.text("t1", 110, 228, "rabbits", 15, "sand"); p.text("t2", 230, 228, "foxes", 15, "coral"); p.text("r", 170, 250, "", 14, "amber")
    p.frame("A meadow with rabbits and foxes. Some years it's overrun with rabbits, and in others you hardly see one.")
    p.frame("No weather, no hunters. Yet the numbers go up and down for decades. What keeps the swing going?", {"r": {"text": "what drives it?"}})
    s = Scene("time", "One follows the other", "Two waves over time: the rabbits peak first, and the foxes peak about a quarter of a cycle later.")
    X, Y = s.axes("a", (0, 14), (0, 130), range(0, 15, 2), range(0, 131, 25), x0=48, x1=322, y0=208, y1=26, xname="years", yname="how many"); pts = [q for q in sim if q[0] <= 14][::25]
    s.path("r", seg(*[(X(t), Y(a)) for t, a, b in pts]), "sand", line=4); s.path("f", seg(*[(X(t), Y(b)) for t, a, b in pts]), "coral", line=4, o=0); s.text("t1", 280, 22, "rabbits", 14, "sand"); s.text("t2", 200, 22, "foxes", 14, "coral", o=0)
    s.frame("The rabbits boom, crash, and boom again.")
    s.frame("Now the foxes. Same rhythm, but always **late**: they peak after the rabbits do.", show("f", "t2"))
    s.frame("Plenty of rabbits, so fox families grow. Many foxes, so rabbits crash. Few rabbits, so foxes starve. Few foxes, so rabbits boom. Round it goes.")
    q1 = order("cycle", "Put the cycle in order, starting from a boom.", ["Rabbits are everywhere", "Well-fed foxes multiply", "Rabbits get eaten faster than they breed", "Foxes starve"], "And with few foxes, the rabbits boom again.")
    w = working("rules", "The two rules", "Working: rabbits grow by themselves and shrink with every meeting. Foxes shrink by themselves and grow with every meeting. Rabbits hold steady at 20 foxes. Foxes hold steady at 50 rabbits.", "change per year",
                [("rabbits", "R × (1 − F ÷ 20)"), ("foxes", "F × (R ÷ 50 − 1)"), ("steady", "F = 20, R = 50")],
                [("Rabbits breed, but every fox takes a share. With this rule, their change is 0 when F = **20 foxes**.", 1), ("Foxes die off without food and grow when it's plentiful. Their change is 0 when R = **50 rabbits**.", 2), ("So 50 rabbits and 20 foxes is an equilibrium: both hold steady. Away from it, they chase each other in circles.", 3), ("Two linked equations like these are a **system**. They were worked out in the 1920s, partly to explain fish catches in the Adriatic Sea.", 3)], x=112, sign="→", size=19)
    q2 = inp("eq", "A pond: herons grow in number when there are more than 80 frogs and shrink when there are fewer. At how many frogs do the herons hold steady?", 80, "Right at the turning point, neither up nor down.", review=False)
    q3 = choice("now", "By the meadow's rules there are now 90 rabbits and 30 foxes. What happens next?", ["Rabbits fall, foxes rise", "Both rise", "Rabbits rise, foxes fall"], "Over 20 foxes: too many for the rabbits. Over 50 rabbits: plenty for the foxes.", ["More than 20 foxes means the rabbits shrink.", "That's when rabbits are scarce and foxes are few."])
    l = Scene("loop", "Drop the clock", "Rabbits across, foxes up. The two numbers trace a closed loop around the balance point at 50 rabbits and 20 foxes.")
    X, Y = l.axes("a", (0, 110), (0, 50), range(0, 111, 25), range(0, 51, 10), x0=48, x1=322, y0=208, y1=26, xname="rabbits", yname="foxes")
    one = [q for q in sim if q[0] <= per + .3]; l.path("lp", seg(*[(X(a), Y(b)) for t, a, b in one[::20]]), "mint", line=4); l.ball("eq", X(50), Y(20), 7, "amber"); l.text("et", X(50), Y(20) + 22, "balance", 13, "amber")
    ks = [0, .17, .42, .75]; ps = [one[int(k * per / .005)] for k in ks]; l.ball("m", X(ps[0][1]), Y(ps[0][2]), 9, "white")
    l.frame("Here's a new way to draw it. Rabbits go across and foxes go up, so **one dot** shows the whole meadow. Here, many rabbits and some foxes.")
    for md, q in (("Foxes multiply: the dot climbs, and the rabbits start to fall.", ps[1]), ("Rabbits crash: the dot runs left. Then the foxes starve, and it sinks.", ps[2]), ("Rabbits recover, and the loop closes. A repeating cycle is a **closed loop** on this map, which is called the **phase plane**.", ps[3])): l.frame(md, {"m": {"x": f1(X(q[1])), "y": f1(Y(q[2]))}})
    q4 = choice("loop-q", "On a map with rabbits across and foxes up, what does a single dot that never moves mean?", ["Both numbers are in balance", "Both animals are extinct, always", "Time has stopped"], "An equilibrium.", ["Only if the dot sits at (0, 0).", "Time goes on. Nothing changes."])
    g = graph("steer", "The curve is how fast the rabbits change per rabbit, for each number of foxes. **Slide to the number of foxes that holds the rabbits steady.**", x=[-3, 43], y=[-1.3, 1.3], gridX=5, gridY=0.5, xLabel="foxes", yLabel="change", params=[{"name": "f", "label": "foxes", "min": 0, "max": 40, "value": 5}],
              plots=[{"expr": "1-x/20", "color": MINT, "domain": ["0", "42"]}], points=[{"x": "f", "y": "1-f/20", "color": AMBER, "drag": "f"}], readouts=[{"label": "rabbits change", "expr": "100*(1-f/20)", "digits": 0, "unit": "% a year"}], goal={"expr": "f", "equals": 20, "tolerance": 0.3, "text": "Rabbits hold steady"}, explain="20 foxes. Notice that the number of rabbits isn't in it: how many foxes there are decides whether rabbits grow.")
    x = Scene("spray", "The spray that backfired", "Before: ladybugs keep the pests low. After spraying both, the pests come back in greater numbers.")
    for i, (t, a, b, lab) in enumerate(((0, 60, 60, "before"), (1, 20, 14, "just after"), (2, 118, 24, "next year"))): x.rect("p%d" % i, 40 + 98 * i, 186 - a, 30, a, "sand", r=5, o=None if i == 0 else 0); x.rect("l%d" % i, 74 + 98 * i, 186 - b, 30, b, "coral", r=5, o=None if i == 0 else 0); x.text("t%d" % i, 72 + 98 * i, 208, lab, 14, o=None if i == 0 else 0)
    x.path("g", "M24 188H316", "white", line=2); x.text("a", 110, 36, "pests", 15, "sand"); x.text("b", 230, 36, "ladybugs", 15, "coral"); x.text("r", 170, 242, "", 15, "amber")
    x.frame("Now something surprising. A farmer sprays, and it kills pests **and** the ladybugs that eat them.")
    x.frame("Both drop. But the pests breed fast, and hardly anyone is left to eat them.", show("p1", "l1", "t1"))
    x.frame("A year later there are **more** pests than before. In a system with feedback, a push on one side comes out somewhere else.", mg(show("p2", "l2", "t2"), {"r": {"text": "the spray fed the pest"}}))
    q5 = choice("wolves", "Wolves return to a park where elk had eaten the young trees down. What's the likeliest chain?", ["Fewer or warier elk, so more young trees", "More elk, so fewer trees", "Trees unchanged, since wolves don't eat them"], "The effect passes through the elk. In Yellowstone, how strong it is remains debated.", ["Wolves eat elk.", "Not directly. That's the point of a system."])
    rule = cloze("rule", "When two things feed on each other's {{numbers}}, they can circle around a balance point. The second one's peak comes {{later}}. A push on one side comes out on the {{other}}.", ["sizes", "earlier", "same"], "Nobody is in charge of the cycle.")
    back = choice("answer", "What keeps the rabbits and foxes swinging?", ["Each one's number drives the other's", "Good and bad summers taking turns", "Foxes deciding when to eat less"], "The foxes always arrive late, so the numbers overshoot, like the cart on the spring.", ["Weather matters in real life, but the cycle needs none.", "Nobody plans it."], label="Back to the meadow", review=False)
    pool = last(
        choice("p1", "Rabbits and foxes both cycle. Which peaks first?", ["Rabbits", "Foxes", "Both at the same moment"], "Foxes need the food first.", ["They grow only after the rabbits have.", "The foxes lag behind."]), choice("p2", "All the foxes are removed. At first the rabbits…", ["boom", "die out", "stay the same"], "Until food runs out: then it's the S-curve.", ["Nothing eats them now.", "Foxes were holding them down."]),
        tf("p3", "In a cycle like this, more prey today means more predators later.", True, "With a delay, while they breed."), choice("p4", "Snowshoe hares and lynx in Canada cycle about every 10 years. If hares peak in 2030, lynx probably peak…", ["a year or two later", "a few years earlier", "in 2040"], "The hunter follows the hunted.", ["They need the hares first.", "That's a whole cycle later."]),
        inp("p5", "Shops hold steady when 300 people visit a day, and people hold steady when there are 12 shops. At balance, how many visitors a day are there per shop?", 25, "300 ÷ 12."), choice("p6", "Two rival companies keep copying each other's price cuts. Each cut leads to another. This feedback…", ["pushes away from where it started", "returns to where it started", "does nothing"], "It feeds on itself, like the marble on the hill.", ["Nothing pulls prices back up here.", "Each cut causes the next."]),
        choice("p7", "On a map of rabbits against foxes, a repeating cycle looks like…", ["a closed loop", "a straight line up", "a single dot"], "It comes back to where it began.", ["That's foxes growing while rabbits hold still.", "That's a balance."]))
    C.lesson("rabbits", "Why do rabbits and foxes take turns?", 10, "🦊", "After this you can follow two things that drive each other, and see why a push can backfire.",
             [p, s, q1, w, q2, q3, l, q4, g, x, q5, rule, back] + pool,
             cards=[("predator-prey", "Why do predator and prey numbers go around in cycles?", "Prey feed predators, and predators cut prey, **with a delay**. So each overshoots and they chase each other around a balance point."), ("phase-plane", "What is a phase plane?", "A map with one quantity across and the other up, so one **dot** is the whole system. A repeating cycle is a **closed loop**.")])


# ------------------------------------------------------------------ 8. review
def motion_mix(C):
    p = Scene("lake", "A summer at the lake", "A small lake with a dock, a rowboat and hills behind.")
    p.path("h", "M10 118Q70 40 140 108Q200 48 330 118Z", "slate", o=.7); p.rect("w", 10, 118, 320, 84, "deep", r=10); p.rect("dk", 20, 106, 92, 10, "sand", r=3); p.path("lg", "M36 116V160M96 116V160", "sand", line=5); p.path("bt", "M188 128H262L248 150H202Z", "sand"); p.path("wv", "M130 176Q142 168 154 176T178 176T202 176T226 176T250 176T274 176T298 176", "sky", line=2.5); p.text("r", 170, 234, "everything here feeds back", 15)
    p.frame("A summer at the lake: weeds spreading, a boat coasting, a dock bobbing, and fish everybody wants to catch.")
    p.frame("Every question uses this unit: rates that depend on the amount, ceilings, balance, small steps, swings and cycles.")
    qs = [
        inp("cider", "Hot cider is 96° warmer than the air. The gap halves every 15 minutes. What's the gap after an hour?", 6, "96, 48, 24, 12, 6: four halvings.", mistakes=[{"answer": 12, "feedback": "That's after 45 minutes."}]),
        inp("weeds", "Weeds can cover at most 60 acres. At how many acres do they spread fastest?", 30, "Half of the ceiling.", unit="acres"),
        choice("coast", "You stop rowing. Water drag slows the boat in proportion to its speed. The boat…", ["slows quickly at first, then more and more gently", "slows by the same amount each second", "slows gently, then stops suddenly"], "Half the speed, half the drag: a decay curve.", ["The drag weakens as you slow.", "It's the other way around."]),
        choice("dock", "The dock bobs up and down after a wave. Where is it moving fastest?", ["Passing its resting level", "At its highest point", "At its lowest point"], "No pull there, all speed.", ["It stops there for an instant.", "It stops there for an instant."]),
        inp("step", "The lake is 70° and warming at 2° a day. Tomorrow's rate will be 1° a day. Take two one-day steps. What temperature do you get?", 73, "70 + 2 = 72, then 72 + 1.", mistakes=[{"answer": 74, "feedback": "Use the new rate for the second day."}]),
        choice("fish", "The town catches exactly as many fish as the lake adds, with the lake at **a quarter** of what it can hold. One bad year leaves fewer fish. If the town keeps catching the same number…", ["the fish keep shrinking", "the fish come back to that level", "nothing changes"], "Below half, fewer fish means fewer new fish: an unstable balance.", ["Fewer parents now add less than the catch.", "The lake now adds less than the catch."]),
        inp("mussels", "An invading mussel: each one leaves 5 that survive. What percent must be removed each generation just to stop the growth?", 80, "1 − 1/5.", unit="%", review=False),
        choice("herons", "Frogs boomed this year. What will the herons do?", ["Rise, with a delay", "Fall at once", "Rise before the frogs do"], "Food first, families later.", ["More food doesn't shrink them.", "They need the frogs first."], review=False),
    ]
    pool = last(
        choice("p1", "A differential equation links a quantity to…", ["its own rate of change", "its square root", "a random number"], "Now decides next.", ["That's just a formula.", "Nothing random in it."]), choice("p2", "The slope of sin t is…", ["cos t", "−sin t", "t"], "And the slope of cos t is −sin t.", ["That's the slope of the slope.", "Waves have wavy slopes."]),
        inp("p3", "A 100-gallon tank leaks a tenth of what's there each hour. How many gallons are left after 2 one-hour steps?", 81, "90, then 81."), choice("p4", "A marble on a hilltop is at…", ["an unstable equilibrium", "a stable equilibrium", "no equilibrium"], "Balanced, but a nudge grows.", ["That's a marble in a bowl.", "It is balanced, just barely."]),
        inp("p5", "Four times the mass on a spring makes each bounce how many times as long?", 2, "√4."), choice("p6", "Each case of a cold now infects 1.2 others. The number of new cases…", ["grows", "shrinks", "holds steady"], "More than one each.", ["That needs less than 1.", "That's exactly 1."]), tf("p7", "Growth that starts by doubling must go on doubling.", False, "Room, food or listeners run out."))
    C.lesson("motion-mix", "A summer at the lake", 7, "🛶", "A mixed review. After this you can tell which kind of feedback you're looking at.", [p] + qs + pool)


def build(C):
    C.unit("motion", "Things that feed back", "Change that depends on itself: cooling, spreading, swinging and chasing.")
    for f in (coffee, rumor, skydiver, forecast, spring, outbreak, rabbits, motion_mix): f(C)
