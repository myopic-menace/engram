"""Unit 1 · How things move: speed, acceleration, graphs, falling, throwing, winds."""
from phys import *


def commute(C):
    p = Sc("trip", "Late again", "Two cars on the same 20-mile road. The one at 60 miles per hour takes 20 minutes, the one at 80 takes 15.")
    for i, (c, v) in enumerate([("sky", "60 mph"), ("sand", "80 mph")]):
        y = 84 + i * 86
        p.ground(y + 19, 20, 320, "g%d" % i); p.text("v%d" % i, 20, y - 26, v, 15, anchor="start")
        p.text("m%d" % i, 320, y - 26, "", 15, "mint", anchor="end")
    A = p.car("a", 54, 84, "sky"); B = p.car("b", 54, 170, "sand")
    p.text("d", 170, 232, "20 miles to work", 15)
    p.frame("You're running late for work, 20 miles away. The limit is 60 miles per hour. You're tempted to do 80.")
    p.frame("How many minutes would that really save?", mg(A.at(210), B.at(286), {"m0": {"text": "? minutes"}, "m1": {"text": "? minutes"}}))
    r = Sc("rate", "What a speed is", "A road cut into equal pieces. Each minute at 60 miles per hour covers one mile.")
    r.ground(140, 20, 320); r.path("tk", "".join("M{} 134V146".format(20 + 50 * i) for i in range(7)), "white", line=2)
    for i in range(1, 7): r.text("t%d" % i, 20 + 50 * i, 164, "%d mi" % i, 12)
    R = r.car("c", 24, 121, "sky", scale=.6)
    r.text("tm", 170, 60, "0 minutes", 20, "mint"); r.text("f", 170, 214, "", 18, "amber")
    r.frame("**Speed** says how far you go in each bit of time. 60 miles per hour means 60 miles in every hour, if you keep it up.")
    r.frame("An hour is 60 minutes. So 60 miles per hour is **1 mile every minute**.", mg(R.at(70), tx(tm="1 minute")))
    r.frame("Six minutes, six miles. Distance is speed × time.", mg(R.at(312), tx(tm="6 minutes", f="distance = speed × time")))
    r.frame("Turn it around to get the time: **time = distance ÷ speed**. At 1 mile a minute, 20 miles takes 20 minutes.", tx(tm="20 miles ÷ 1 = 20 minutes", f="time = distance ÷ speed"))
    q1 = N("time60", "At **60 miles per hour** you cover 1 mile a minute. How many minutes does a **{=d}-mile** drive take?", "=d", "minutes", "One mile a minute, so {=d} miles takes {=d} minutes.", vars={"d": [15, 25, 35, 45]})
    q2 = N("time30", "At **30 miles per hour**, how many minutes does a 10-mile drive take?", 20, "minutes", "30 miles per hour is half a mile a minute, or 2 minutes for each mile. 10 × 2 = 20.",
           [(10, "That's at 60 miles per hour. At 30, each mile takes twice as long."), (5, "Slower takes longer, not less.")], hint="How long does one mile take at half of 60?")
    s = Sc("save", "The time you save", "Bars for a 20-mile trip. At 20 mph it takes 60 minutes, at 40 it takes 30, at 60 it takes 20, at 80 it takes 15. The savings shrink.")
    for i, (v, m) in enumerate([(20, 60), (40, 30), (60, 20), (80, 15)]):
        y = 40 + 46 * i; s.text("v%d" % i, 72, y + 17, "%d mph" % v, 15, anchor="end"); s.rect("b%d" % i, 84, y, m * 3.2, 24, "sky" if i < 3 else "mint", r=7, o=None if i < 2 else 0)
        s.text("m%d" % i, 84 + m * 3.2 + 8, y + 17, "%d min" % m, 14, anchor="start", o=None if i < 2 else 0)
    s.text("n", 170, 240, "Saved: 30 minutes", 16, "amber")
    s.frame("Same 20 miles at different speeds. Going from 20 to 40 miles per hour saves a huge **30 minutes**.")
    s.frame("From 40 to 60 is the same 20 extra miles per hour, but it saves only 10.", mg(show("b2", "m2"), tx(n="Saved: 10 more minutes")))
    s.frame("From 60 to 80 saves just **5**. There's less time left to cut, so each extra bit of speed buys you less.", mg(show("b3", "m3"), tx(n="Saved: 5 more minutes")))
    q3 = Ch("where", "Where does going 10 miles per hour faster save the most time on a trip?", ["On the slowest stretch", "On the fastest stretch", "The same on every stretch"],
            "Slow miles eat the most minutes, so that's where there's time to win back.", ["Fast miles already take little time. There's not much left to save.", "The 20-to-40 step saved 30 minutes. The 60-to-80 step saved 5."], pic=pic("save", 2))
    a = Sc("avg", "Average speed", "A one-hour trip of 40 miles with a stop in traffic. The needle jumps around, but the average is 40 miles per hour.")
    a.path("dial", arc(170, 150, 90, -90, 90), "slate", line=10); a.path("nd", "M0 0V-72", "amber", x=170, y=150, line=5); a.ball("hub", 170, 150, 8, "white")
    a.text("z", 66, 172, "0", 14); a.text("mx", 274, 172, "80", 14); a.text("n", 170, 200, "40 mph right now", 17); a.text("k", 170, 236, "", 17, "mint")
    a.frame("Your speedometer shows your speed right now. In real traffic it swings about: 70, then 0 at a light, then 35.", {"nd": {"rot": 67}, "n": {"text": "70 mph right now"}})
    a.frame("**Average speed** smooths that out: the whole distance ÷ the whole time. Go 40 miles in 1 hour, stops and all, and your average is **40 miles per hour**.", {"nd": {"rot": 0}, "n": {"text": "average: 40 mph"}, "k": {"text": "40 miles ÷ 1 hour"}})
    q4 = N("average", "A trip of **{=v*2} miles** takes **2 hours**, stops included. What was your average speed?", "=v", "mph", "{=v*2} miles ÷ 2 hours = {=v} miles per hour.", [("=v*4", "Divide the miles by the hours. Don't multiply.")], vars={"v": [30, 40, 45, 50]})
    rule = Z("rule", "Speed is distance divided by {{time}}. The faster you already go, the {{less}} time each extra bit of speed saves.", ["more", "weight"], "60 to 80 saved only 5 minutes on 20 miles.")
    back = Ch("answer", "It's 20 miles. How much does doing 80 instead of 60 save, on a perfectly clear road?", ["About 5 minutes", "About 20 minutes", "About 10 minutes"], "20 minutes becomes 15. One red light can eat that.",
              ["That's the whole trip at 60.", "At 80 it still takes 15 of the 20 minutes."], label="Back to the road", pic=pic("save", 1, {"n": {"text": ""}}), after=mg(show("b3", "m3"), tx(n="Saved: 5 minutes")), review=False)
    L(C, "commute", "Does speeding get you there much sooner?", 8, "🚗", "work out speed, distance or time from the other two, and say why going even faster saves so little.",
      [p, r, q1, q2, s, q3, a, q4, rule, back],
      [N("p1", "You walk at 3 miles per hour for 2 hours. How many miles?", 6, "miles", "3 × 2 = 6."),
       N("p2", "A train covers 150 miles in 3 hours. What's its average speed?", 50, "mph", "150 ÷ 3 = 50."),
       Ch("p3", "Two cars drive 5 miles across town, one at 30 mph and one at 60. The faster one arrives…", ["5 minutes sooner", "30 minutes sooner", "1 minute sooner"], "At 30: 10 minutes. At 60: 5 minutes.", ["The whole trip takes only 10 minutes at 30.", "10 minutes against 5."]),
       TF("p4", "A car's average speed can be 40 mph even if it was stopped for part of the trip.", True, "The average only looks at total distance and total time."),
       N("p5", "Lightning flashes, and 5 seconds later you hear thunder. Sound goes about 1 mile in 5 seconds. How many miles away was it?", 1, "mile", "Light arrives almost at once, so the 5 seconds is the sound's trip: 1 mile."),
       Ch("p6", "A delivery van needs to finish its route sooner. What helps most?", ["Shorter stops and less crawling in town", "Going 75 on the highway instead of 70", "Braking later at the off-ramp"], "Slow and stopped time is where the minutes are.", ["That shaves about one minute off 20 miles.", "That changes a few seconds."])],
      ("speed", "How do you get travel time from distance and speed?", "Time = distance ÷ speed. 20 miles at 60 miles per hour is a third of an hour: 20 minutes."),
      ("speeding", "Why does speeding save so little time on the highway?", "At high speed each mile already takes little time, so there's little left to save. On 20 miles, 80 instead of 60 saves 5 minutes."))


def merge(C):
    p = Sc("ramp", "Merging", "A car on a short on-ramp next to a fast lane.")
    p.path("hw", "M14 70H326M14 128H326", "slate", line=3); p.path("dash", "M20 99H50M80 99H110M140 99H170M200 99H230M260 99H290", "white", line=2, o=.5)
    p.path("rm", "M14 214L150 158H326", "slate", line=3)
    T = p.truck("tr", 60, 98, "sky", scale=.62); A = p.car("a", 56, 170, "sand", scale=.7); p.ids["a"]["rot"] = p.ids["aw"]["rot"] = -22
    p.text("l", 170, 240, "Traffic: 67 mph. You: 0", 15)
    p.frame("Traffic is flying by at highway speed. You're starting from a stop at the ramp light.")
    p.frame("How much ramp do you need to match it?", mg(T.at(270), A.at(210, 144, rot=0), tx(l="? feet of ramp")))
    u = Sc("mps", "Meters per second", "A ruler of 10 meters, about 33 feet. At 10 meters per second a car covers it in one second.")
    u.ground(120, 30, 310); u.path("e", "M30 110V130M310 110V130", "white", line=3); U = u.car("c", 40, 101, scale=.8)
    u.text("w", 170, 146, "10 meters, about 33 feet", 15); u.text("a", 170, 60, "", 20, "mint"); u.text("b", 170, 196, "", 17); u.text("c2", 170, 224, "", 17)
    u.frame("Physics and engineering measure speed in **meters per second**, because everything else plugs into it. A meter is a long step, about 3 feet.")
    u.frame("**10 meters per second** is about 22 miles per hour: city speed.", mg(U.at(300), tx(a="10 m/s ≈ 22 mph")))
    u.frame("So 20 is about 45 miles per hour, and **30 is about 67**: highway speed. That's written 30 m/s.", tx(b="20 m/s ≈ 45 mph", c2="30 m/s ≈ 67 mph"))
    q0 = Ch("feel", "A cyclist rides at 5 m/s. About how fast is that?", ["11 miles per hour", "2 miles per hour", "50 miles per hour"], "10 m/s is about 22 mph, so 5 is half: about 11.", ["That's a slow walk, about 1 m/s.", "That's over 20 m/s."], review=False)
    a = Sc("acc", "Gaining speed", "A car's speed shown second by second: 0, 3, 6, 9, 12 meters per second.")
    a.ground(196, 14, 326)
    for i in range(5):
        a.rect("b%d" % i, 30 + i * 60, 176 - 9 * 3 * i, 36, 9 * 3 * i + 4, "amber", r=4, o=None if i == 0 else 0); a.text("v%d" % i, 48 + i * 60, 168 - 27 * i, "%d m/s" % (3 * i), 13, o=None if i == 0 else 0); a.text("t%d" % i, 48 + i * 60, 214, "%d s" % i, 13)
    a.text("n", 20, 40, "", 17, "mint", anchor="start")
    a.frame("Press the gas and your speed grows. Here is the car at the start: 0 m/s.")
    a.frame("After 1 second it's going 3 m/s. After 2 seconds, 6. Every second adds another 3.", mg(show("b1", "v1", "b2", "v2")))
    a.frame("How much speed you gain each second is the **acceleration**: here, 3 meters per second, every second. A family car does about this with the pedal well down.", mg(show("b3", "v3", "b4", "v4"), tx(n="+3 m/s each second")))
    a.frame("It's written **3 m/s²**, said “3 meters per second squared”. The little 2 just means “per second” twice: speed gained, per second.", tx(n="3 m/s²"))
    q1 = N("gain", "A car starts from rest and accelerates at **{=a} m/s²** for **{=t} seconds**. How fast is it going?", "=a*t", "m/s", "It gains {=a} m/s every second, for {=t} seconds: {=a} × {=t} = {=a*t}.", [("=a+t", "The gain happens again every second, so multiply.")], vars={"a": [2, 3, 4], "t": [5, 6, 10]})
    q2 = N("secs", "You need to reach **30 m/s** at 3 m/s². How many seconds does it take?", 10, "seconds", "30 ÷ 3 = 10 seconds of gaining 3 each.", [(90, "Divide the speed you need by the speed you gain each second.")])
    d = Sc("dist", "How far in those 10 seconds?", "Speed rising from 0 to 30. The average is 15, and 15 times 10 seconds is 150 meters.")
    X, Y = d.axes("a", (0, 10), (0, 30), (0, 5, 10), (0, 15, 30), xname="seconds", yname="speed in m/s", x1=230)
    d.path("ln", ln(X, Y, 0, 10, lambda t: 3 * t), "mint", line=4); d.path("av", ln(X, Y, 0, 10, lambda t: 15), "amber", line=3, o=0)
    d.text("t1", 285, 60, "", 15, "amber"); d.text("t2", 285, 100, "", 15); d.text("t3", 285, 124, "", 17, "mint")
    d.frame("Your speed climbs steadily from 0 to 30 m/s in 10 seconds. You're slow at first, so you can't just multiply 30 by 10.")
    d.frame("Use the **average**. Halfway between 0 and 30 is 15 m/s.", mg(show("av"), tx(t1="average 15")))
    d.frame("15 meters a second for 10 seconds is **150 meters**, about 500 feet of ramp.", tx(t2="15 × 10 =", t3="150 m"))
    q3 = N("ramp4", "A quicker car reaches 30 m/s in **6 seconds**. Its average speed on the way is 15 m/s. How many meters of ramp does it use?", 90, "meters", "15 × 6 = 90.", [(180, "That's at full speed the whole way. It starts from 0, so use the average, 15.")])
    q4 = Ch("truck", "A loaded truck gains speed at 1 m/s². What does it need to reach 30 m/s?", ["30 seconds, and a much longer ramp", "3 seconds, and a very short ramp", "10 seconds, the same as the car"], "30 ÷ 1 = 30 seconds at an average of 15 m/s: 450 meters. That's why trucks merge slowly.", ["At 1 m/s gained each second, it's only at 3 m/s by then.", "The car gains three times as much each second."])
    slow = Sc("neg", "Slowing down counts too", "A car braking: its speed falls 6 meters per second each second, from 18 to 0.")
    slow.ground(170); S = slow.car("c", 60, 151); slow.arrow("v", 98, 148, 70, 0, "amber"); slow.text("vl", 60, 112, "18 m/s", 16, "amber"); slow.arrow("ac", 60, 206, -44, 0, "coral", o=0); slow.text("al", 74, 212, "−6 m/s²", 16, "coral", anchor="start", o=0)
    slow.frame("Braking changes your speed too. This car is doing 18 m/s.")
    slow.frame("Hard braking takes away about 6 m/s every second. That's an acceleration of **−6 m/s²**: the same idea, pointing backward.", mg(show("ac", "al"), S.at(150), {"v": {"x": 188, "s": .6}, "vl": {"x": 150, "text": "12 m/s"}}))
    slow.frame("18, 12, 6, 0: stopped in 3 seconds.", mg(S.at(250), hide("v"), {"vl": {"x": 250, "text": "0 m/s"}}))
    q5 = N("stop", "You brake at 6 m/s² from **{=6*n} m/s**. How many seconds until you stop?", "=n", "seconds", "Each second takes away 6: {=6*n} ÷ 6 = {=n}.", vars={"n": [2, 4, 5]})
    rule = Z("rule", "Acceleration is how much your {{speed}} changes each {{second}}. From a stop, distance is the {{average}} speed × the time.", ["top", "mile"], "3 m/s² for 10 seconds: up to 30 m/s, at an average of 15, over 150 meters.")
    back = Ch("answer", "So why do highway on-ramps run a few hundred meters?", ["Ordinary cars need that far to reach traffic speed", "So more cars can wait in line for the light", "Cars gain speed faster on longer roads"], "About 150 meters flat out for a typical car, more for a gentle driver or a truck.", ["The space at the light is separate. The rest is for speeding up.", "The road doesn't push. The car needs time, and time at speed is distance."], label="Back to the ramp", review=False)
    L(C, "merge", "How long does an on-ramp have to be?", 9, "🛣️", "say what acceleration is, and work out a speed, a time and a distance from it.",
      [p, u, q0, a, q1, q2, d, q3, q4, slow, q5, rule, back],
      [N("p1", "A sprinter reaches 10 m/s in 2 seconds. What is the acceleration?", 5, "m/s²", "10 ÷ 2 = 5 m/s gained each second."),
       N("p2", "A train gains 1 m/s every second. How fast is it going after 25 seconds from rest?", 25, "m/s", "1 × 25 = 25."),
       Ch("p3", "A car holds a steady 30 m/s. What is its acceleration?", ["0 m/s²", "30 m/s²", "3 m/s²"], "The speed isn't changing, so nothing is gained each second.", ["30 is its speed. Acceleration is the change in speed.", "It has stopped gaining speed."]),
       N("p4", "A plane speeds up steadily from 0 to 80 m/s in 30 seconds. What was its average speed in m/s?", 40, "m/s", "Halfway between 0 and 80."),
       TF("p5", "Braking is a kind of acceleration.", True, "It's a change of speed each second, pointing backward."),
       Ch("p6", "An electric car goes 0 to 30 m/s in 3 seconds. A van takes 15. The electric car's acceleration is…", ["5 times the van's", "12 times the van's", "the same, since both reach 30"], "10 m/s² against 2 m/s².", ["Compare 30 ÷ 3 with 30 ÷ 15.", "Same change in speed, but in very different times."])],
      ("acceleration", "What does an acceleration of 3 m/s² mean?", "The speed changes by 3 meters per second, every second. From rest: 3, 6, 9, …"),
      ("avg-dist", "Something speeds up steadily from rest. How do you find how far it goes?", "Average speed × time. The average is half the final speed."))


def blackbox(C):
    p = Sc("box", "The black box", "A crashed car and a small box that recorded its speed.")
    p.ground(180); p.car("c", 110, 161, "sand"); p.rect("wall", 150, 100, 22, 80, "slate", r=4); p.crate("bx", 262, 120, 64, 44, "amber", "REC"); p.text("t", 262, 168, "speed, each second", 13)
    p.frame("A driver hits a wall and says, “I was only going 30, and I braked the whole way.” The car's black box recorded its **speed**, second by second.")
    p.frame("It didn't record distance. Can you still tell how far back they started braking?", tx(t="how far?"))
    def ax(s, **k): return s.axes("a", (0, 8), (0, 20), range(0, 9, 2), range(0, 21, 5), xname="seconds", yname="speed in m/s", **k)
    g = Sc("read", "Reading a speed graph", "A graph of speed against time: flat at 20, then sloping down to 0.")
    X, Y = ax(g); g.path("l1", ln(X, Y, 0, 4, lambda t: 20), "mint", line=4); g.path("l2", seg((X(4), Y(20)), (X(8), Y(0))), "coral", line=4, o=0); g.text("n1", X(2), Y(20) + 20, "steady", 14, "mint"); g.text("n2", X(6.2) + 12, Y(11), "slowing", 14, "coral", anchor="start", o=0)
    g.frame("Time runs across, speed runs up. A **flat** line means the speed isn't changing: a steady 20 m/s.")
    g.frame("A line sloping **down** means slowing. Here the speed falls from 20 to 0 in 4 seconds.", show("l2", "n2"))
    g.frame("The steepness is the acceleration: 20 m/s lost in 4 seconds is **5 m/s²** of braking. A steeper line means harder braking.", tx(n2="−5 m/s²"))
    q1 = Ch("flat", "On a speed graph, what does a flat line at 15 m/s mean?", ["Moving at a steady 15 m/s", "Standing still for a while", "Speeding up at 15 m/s²"], "The height is the speed. Flat means it isn't changing.", ["Standing still would be a line along the bottom, at 0.", "Speeding up is a line that climbs."])
    q2 = N("slope", "A speed graph climbs from 0 to **{=a*t} m/s** in **{=t} seconds**. What is the acceleration?", "=a", "m/s²", "{=a*t} ÷ {=t} = {=a}.", vars={"a": [2, 3, 5], "t": [2, 4, 5]})
    b = Sc("area", "Distance is hiding in the graph", "The area under the flat line is a rectangle, 20 tall and 4 wide: 80 meters. The area under the slope is a triangle: 40 meters.")
    X, Y = ax(b); b.path("r", rr(X(0) + 1, Y(20), X(4) - X(0) - 2, Y(0) - Y(20) - 1, 3), "mint", o=.0); b.path("tr", poly((X(4) + 1, Y(20)), (X(8), Y(0) - 1), (X(4) + 1, Y(0) - 1)), "coral", o=0)
    b.path("l1", seg((X(0), Y(20)), (X(4), Y(20)), (X(8), Y(0))), "white", line=3.5); b.text("rt", X(2), Y(9), "", 18, "ink"); b.text("tt", X(5.25), Y(5), "", 16, "ink"); b.text("tl", 252, 44, "", 15, "amber", anchor="start")
    b.frame("Look at the steady part. 20 meters every second, for 4 seconds, is 20 × 4 = **80 meters**.")
    b.frame("That's also the rectangle's height times its width. The **area under a speed graph is the distance**.", mg({"r": {"o": .85}}, tx(rt="20 × 4 = 80 m")))
    b.frame("The braking part is a triangle: half of a 20-by-4 rectangle. So braking used **40 meters**.", mg({"tr": {"o": .85}}, tx(tt="40 m")), ask="Why half?", more="While slowing steadily from 20 to 0, the average speed is 10. And 10 × 4 = 40: exactly half of 20 × 4.")
    q3 = N("rect", "A car holds **{=v} m/s** for **{=t} seconds**. On its speed graph, how many meters is the area under that flat line?", "=v*t", "meters", "{=v} × {=t} = {=v*t}. Height times width.", vars={"v": [10, 15, 25], "t": [2, 4, 6]})
    q4 = N("tri", "A car brakes steadily from **30 m/s** to 0 in **4 seconds**. How many meters does it cover?", 60, "meters", "A triangle: half of 30 × 4 = 60.", [(120, "That's the full rectangle, as if it never slowed. Take half."), (30, "Half of 30 × 4 is 60.")])
    c = Sc("case", "The driver's record", "The recorded graph: 25 meters per second for 2 seconds, then a drop to 15 in 1 second, and then the crash at 15.")
    X, Y = c.axes("a", (0, 4), (0, 30), range(0, 5), (0, 10, 20, 30), xname="seconds before and up to the crash", yname="speed in m/s")
    c.path("l", seg((X(0), Y(25)), (X(3), Y(25)), (X(4), Y(15))), "mint", line=4); c.path("cr", "M{0} {1}V{2}".format(f1(X(4)), f1(Y(15)), f1(Y(0))), "coral", line=4); c.text("n", 180, 34, "", 15, "amber")
    c.frame("Here is the real record. Steady at 25 m/s, about 56 miles per hour. Then a drop. Then it falls straight to 0: the wall.")
    c.frame("Braking lasted only the **last second**, and the car still hit at 15 m/s, about 34 miles per hour.", tx(n="braking: 1 second"))
    q5 = Ch("claim", "The driver says, “I was going 30 miles per hour and braked the whole way.” What does the record show?", ["Going about 56, and braking only at the end", "Going 30, and braking the whole way", "Going about 56, and never braking"], "Flat at 25 m/s for 3 seconds, then one second of braking.", ["The line is flat, high up, for 3 seconds.", "The slope in the last second is braking."], pic=pic("case", 0))
    rule = Z("rule", "On a speed graph, the {{slope}} is the acceleration and the {{area}} underneath is the distance.", ["height", "color"], "Steepness is how fast the speed changes. Speed × time piles up into distance.")
    back = Ch("answer", "In that last second the speed fell from 25 to 15 m/s. How far from the wall did braking start?", ["20 meters", "15 meters", "40 meters"], "The average of 25 and 15 is 20 m/s, for 1 second: 20 meters. No distance was ever recorded, but it was in the graph.", ["That's the lowest speed in that second, not the average.", "It lasted 1 second, at 25 m/s or less."], label="Back to the crash", pic=pic("case", 1), review=False)
    L(C, "black-box", "What can a car's black box prove?", 9, "📈", "read a graph of speed against time: its slope is the acceleration, and the area under it is the distance.",
      [p, g, q1, q2, b, q3, q4, c, q5, rule, back],
      [N("p1", "A runner holds 6 m/s for 10 seconds. How many meters?", 60, "meters", "6 × 10 = 60."),
       N("p2", "An elevator slows from 4 m/s to 0 in 3 seconds. How many meters does it travel while slowing?", 6, "meters", "Half of 4 × 3 = 6."),
       Ch("p3", "Two cars brake from the same speed. Car A has a steeper line on a speed graph than car B. Car A…", ["stops in less time and less distance", "takes longer to come to a stop", "was going faster to begin with"], "A steeper drop means more speed lost each second, and a thinner triangle underneath.", ["Steeper means it reaches 0 sooner.", "Both lines start at the same height."]),
       TF("p4", "On a speed graph, a line sloping down means the car is rolling backward.", False, "It's still going forward, just slower, until the line reaches 0."),
       Ch("p5", "Your fitness watch shows speed against time. How could it work out how far you ran?", ["Add up the area under the line", "Read the highest point of the line", "Measure how steep the line is"], "Speed × time, slice by slice, is the distance.", ["That's only your top speed.", "That's how hard you sped up."]),
       N("p6", "A bus goes from 0 to 12 m/s in 6 seconds. What's its acceleration?", 2, "m/s²", "12 ÷ 6 = 2.")],
      ("graph-area", "What does the area under a speed-against-time graph tell you?", "The distance traveled: speed × time, added up."),
      ("graph-slope", "What does the slope of a speed-against-time graph tell you?", "The acceleration: how much speed is gained or lost each second."))


def well(C):
    p = Sc("drop", "A stone in a well", "A deep well with a stone at the top.")
    p.path("wl", "M120 60V230M220 60V230", "slate", line=8); p.rect("w", 124, 214, 92, 16, "sky", r=4); p.ball("s", 170, 48, 10, "sand"); p.text("q", 262, 146, "? meters", 17, "mint"); p.text("t", 60, 146, "", 17, "amber")
    p.frame("You find an old well and can't see the bottom. You drop a stone and count.")
    p.frame("Splash, after **2 seconds**. How deep is it?", mg({"s": {"y": 206}}, tx(t="2 seconds")))
    f = Sc("fall", "Gravity's steady push", "A falling stone with its speed at each second: 0, 10, 20, 30 meters per second.")
    ys = [20, 47, 98, 183]
    for i, y in enumerate(ys):
        f.ball("b%d" % i, 120, y + 20, 10, "sand", o=None if i == 0 else 0); f.text("v%d" % i, 176, y + 25, "%d m/s" % (10 * i), 16, "amber", anchor="start", o=None if i == 0 else 0); f.text("t%d" % i, 90, y + 25, "%d s" % i, 14, anchor="end", o=None if i == 0 else 0)
    f.frame("Let go, and gravity speeds the stone up. At first it isn't moving: 0 m/s.")
    f.frame("Every second of falling adds about **10 m/s**. After 1 second: 10. After 2: 20. After 3: 30, which is highway speed.", show("b1", "v1", "t1", "b2", "v2", "t2", "b3", "v3", "t3"))
    f.frame("That steady gain has its own letter: **g**, about 10 m/s². The gaps between the stones grow because it keeps getting faster.", ask="Exactly 10?", more="Closer to 9.8 on Earth. Rounding to 10 keeps the sums in your head and is only 2% off.")
    q1 = N("speed", "Drop something off a roof. How fast is it falling after **{=t} seconds**, ignoring the air?", "=10*t", "m/s", "10 m/s gained every second: 10 × {=t} = {=10*t}.", vars={"t": [2, 3, 4]})
    h = Sc("heavy", "Does a heavier stone fall faster?", "A bowling ball and a marble dropped side by side land together.")
    h.ground(214); h.ball("a", 110, 50, 26, "slate"); h.ball("b", 230, 66, 9, "sand"); h.text("al", 110, 238, "bowling ball", 14); h.text("bl", 230, 238, "marble", 14); h.text("n", 170, 120, "", 16, "mint")
    h.frame("Drop a bowling ball and a marble together. It's natural to expect the heavy one to win.")
    h.frame("They land **together**. Gravity pulls harder on the heavy ball, but there's also more of it to get moving. The two cancel out exactly.", {"a": {"y": 186}, "b": {"y": 203}, "n": {"text": "same time"}}, ask="What about a feather?", more="Air holds it up. In 1971 an Apollo 15 astronaut dropped a hammer and a feather on the Moon, where there's no air. They landed together.")
    q2 = Ch("which", "A 2-pound hammer and a 1-pound hammer fall off a scaffold together. Which lands first?", ["They land together", "The 2-pound one, in half the time", "The 1-pound one, by a little"], "Every dropped thing gains the same 10 m/s each second, until air gets in the way.", ["It's pulled twice as hard, but it's also twice as much to move.", "Being light doesn't help it fall."], pic=pic("heavy", 0, {"al": {"o": 0}, "bl": {"o": 0}, "a": {"r": 18, "y": 58}, "b": {"r": 13, "y": 63}}), after={"a": {"y": 194}, "b": {"y": 199}})
    d = Sc("far", "How far it falls", "Working: after 2 seconds the speed is 20, the average is 10, and 10 times 2 is 20 meters. The rule is 5 times t squared.")
    d.eqlines("e", 150, 50, [("speed after 2 s", "10 × 2 = 20 m/s"), ("average speed", "10 m/s"), ("distance", "10 × 2 = 20 m")], size=17, gap=36, shown=1)
    d.text("r", 170, 180, "", 22, "mint"); d.text("r2", 170, 216, "", 16)
    def e(i): return show(*[k for k in d.ids if k.startswith("e%d" % i)])
    d.frame("Same trick as the on-ramp. After 2 seconds the stone is doing 20 m/s.")
    d.frame("It started at 0, so its average was **10 m/s**.", e(1))
    d.frame("10 m/s for 2 seconds: **20 meters**. That's the well.", e(2))
    d.frame("The shortcut: distance fallen is **5 × time × time**, in meters. For 2 seconds: 5 × 2 × 2 = 20.", tx(r="d = 5 × t × t", r2="1 s: 5 m · 2 s: 20 m · 3 s: 45 m"))
    q3 = N("depth", "A stone falls for **{=t} seconds**. How many meters?", "=5*t*t", "meters", "5 × {=t} × {=t} = {=5*t*t}.", [("=10*t", "That's its speed at the end. For distance, use 5 × t × t."), ("=5*t", "Multiply by the time twice.")], vars={"t": [3, 4, 6]})
    q4 = Ch("double", "Well A takes 1 second to splash, well B takes 2. How much deeper is B?", ["4 times as deep", "2 times as deep", "10 times as deep"], "5 meters against 20. Twice the time, and going faster all along.", ["It falls for twice as long **and** goes twice as fast on average.", "5 × 1 × 1 = 5, and 5 × 2 × 2 = 20."], shuffle=None)
    rule = Z("rule", "A falling object gains about {{10}} m/s every second, whatever its {{weight}}. The distance grows with the time {{squared}}.", ["doubled", "20"], "Speed: 10 × t. Distance: 5 × t × t.")
    back = N("answer", "Your next well takes **3 seconds**. How deep is it?", 45, "meters", "5 × 3 × 3 = 45 meters, about 150 feet. (Sound takes a moment to come back up, so the true depth is slightly less.)", label="Back to the well", review=False)
    L(C, "well", "How deep is that well?", 8, "🪨", "say how fast something falls and how far, from the time alone.",
      [p, f, q1, h, q2, d, q3, q4, rule, back],
      [N("p1", "You drop your phone from a bridge. It hits the water after 1 second. How high was the bridge, in meters?", 5, "meters", "5 × 1 × 1 = 5."),
       N("p2", "How fast is a hailstone falling after 2 seconds, ignoring the air?", 20, "m/s", "10 × 2 = 20."),
       Ch("p3", "A full water bottle and an empty one are dropped from shoulder height. They land…", ["almost together", "full one in half the time", "empty one far behind"], "Over such a short drop, air barely matters.", ["Twice the weight doesn't mean twice the fall.", "Air slows it a little, but not that much in under a second."]),
       TF("p4", "A ball thrown straight up stops for an instant at the top, and gravity switches off there.", False, "It does stop for an instant, but gravity keeps taking 10 m/s off every second. That's why it comes back."),
       N("p5", "You throw a ball straight up at 20 m/s. Gravity takes away 10 m/s each second. How many seconds until it stops rising?", 2, "seconds", "20, 10, 0: two seconds."),
       Ch("p6", "A hard hat protects from a bolt that falls 5 meters. What if it falls 20 meters instead?", ["It hits at twice the speed", "It hits at four times the speed", "It hits at the same speed"], "20 meters takes 2 seconds instead of 1, so 20 m/s instead of 10.", ["Four times the height is twice the time, and speed goes with time.", "More time falling means more speed."])],
      ("g", "What is g?", "The acceleration of anything falling near Earth: about 10 m/s², whatever it weighs."),
      ("fall-dist", "How far does something fall in t seconds?", "About 5 × t × t meters: 5, 20, 45, 80, …"))


def thrown(C):
    vy = lambda t: 5 * t * t
    p = Sc("two", "Dropped and thrown", "Two balls at the edge of a table. One is dropped, the other shot sideways.")
    p.path("tb", rr(14, 72, 92, 12, 4) + rr(24, 84, 10, 130, 2), "slate"); p.ground(214); p.ball("a", 112, 60, 10, "sky"); p.ball("b", 132, 60, 10, "sand"); p.arrow("v", 146, 60, 50, 0, "amber"); p.text("q", 200, 238, "Which lands first?", 16)
    p.frame("Two balls leave a table at the same instant. The blue one just drops. The other is hit hard sideways.")
    p.frame("The sideways one has much farther to travel. Which hits the floor first?", mg(hide("v"), {"a": {"y": 110}, "b": {"x": 220, "y": 110}}))
    g = Sc("grid", "Two motions at once", "A strobe picture. The dropped ball and the thrown ball are always at the same height. The thrown one also moves the same distance sideways each step.")
    Yt = lambda k: 36 + 10.5 * k * k; Xt = lambda k: 70 + 58 * k
    g.ground(218); g.path("h", "".join("M60 {}H316".format(f1(Yt(k))) for k in range(5)), "slate", line=1, o=0); g.path("vv", "".join("M{} 30V204".format(f1(Xt(k))) for k in range(5)), "amber", line=1, o=0)
    g.dots("a", [[70, f1(Yt(k))] for k in range(5)], 5, 9, "sky"); g.dots("b", [[f1(Xt(k)), f1(Yt(k))] for k in range(5)], 5, 9, "sand"); g.text("n", 170, 244, "", 15, "mint")
    g.frame("A flash photo, one flash every tenth of a second. Look at any one flash: where are the two balls?")
    g.frame("Always at the **same height**. Gravity pulls both down in just the same way.", mg({"h": {"o": .9}}, tx(n="down: the same")))
    g.frame("Sideways, the thrown ball moves the **same distance every flash**. Nothing pushes it sideways, so nothing changes.", mg({"h": {"o": 0}, "vv": {"o": .8}}, tx(n="sideways: steady")))
    g.frame("So a throw is two motions at once: steady sideways, falling down. Neither one cares about the other. They land **together**.", mg({"h": {"o": .5}, "vv": {"o": .5}}, tx(n="together, a curve")))
    q1 = Ch("first", "A marble rolls off a table at the same moment another is dropped beside it. Which lands first?", ["Neither. They land together", "The dropped one, by a lot", "The rolling one, by a lot"], "Both start with no downward speed, and gravity treats them alike.", ["Its path is shorter, but it moves slower along it.", "Going sideways doesn't add any speed downward."], pic=pic("two", 0, {"q": {"o": 0}}))
    q2 = Ch("side", "While a thrown ball is in the air (and air hardly matters), what happens to its sideways speed?", ["It stays the same", "It slowly runs out", "It grows as it falls"], "Gravity only pulls down. Nothing acts sideways.", ["Something would have to push back on it. Only air does, a little.", "Its downward speed grows. Sideways stays put."])
    w = Sc("work", "Where will it land?", "Working: the shelf is 5 meters up, so it falls for 1 second. At 8 meters per second sideways it lands 8 meters out.")
    w.rect("bd", 20, 60, 60, 150, "slate", r=4); w.ground(210); w.path("cv", curve(lambda x: 80 + 24 * x, lambda y: 60 + y * 30, lambda x: 5 * (x / 8) ** 2, 0, 8), "sand", line=3, o=0); w.ball("b", 80, 56, 8, "sand")
    w.text("h", 50, 136, "5 m", 16); w.text("s", 146, 44, "8 m/s", 15, "amber"); w.text("t", 300, 100, "", 15, anchor="end"); w.text("d", 176, 236, "", 17, "mint")
    w.frame("A ball rolls off a 5-meter wall at 8 m/s. Where does it land? Take the two motions one at a time.")
    w.frame("**Down** gives the time. Falling 5 meters takes 1 second, because 5 × 1 × 1 = 5.", tx(t="down: 1 second"))
    w.frame("**Sideways** gives the distance. 8 m/s for that 1 second is **8 meters**.", mg(show("cv"), {"b": {"x": 272, "y": 202}, "d": {"text": "8 m/s × 1 s = 8 m"}}))
    q3 = N("land", "A ball leaves a cliff sideways at **{=v} m/s** and falls for **{=t} seconds**. How many meters from the cliff does it land?", "=v*t", "meters", "Sideways it keeps its speed: {=v} × {=t} = {=v*t}.", vars={"v": [5, 10, 15], "t": [2, 3]})
    q4 = Or("steps", "A drone drops a package while flying along. Put the steps for finding the landing spot in order.", ["Find the height", "Use the height to get the falling time", "Multiply the time by the sideways speed", "Measure that far ahead of the drop point"], "Down gives the time, and the time gives the distance.")
    a = graph("angle", "A ball is thrown at 20 m/s. Slide the angle. **Which angle sends it farthest?**", x=[0, 46], y=[-3, 24], gridX=10, gridY=5, xLabel="meters", yLabel="height",
              params=[{"name": "t", "label": "angle", "min": 10, "max": 80, "value": 20, "step": 5, "digits": 0}],
              plots=[{"name": "h", "expr": "x*tan(t*pi/180) - 5*x^2/(400*cos(t*pi/180)^2)", "color": MINT, "domain": ["0", "40*sin(2*t*pi/180)"]}],
              points=[{"x": "40*sin(2*t*pi/180)", "y": "0", "color": AMBER}], readouts=[{"label": "lands at", "expr": "40*sin(2*t*pi/180)", "digits": 0, "unit": "m"}],
              goal={"expr": "40*sin(2*t*pi/180)", "above": 39.9, "text": "Throw it as far as you can"}, explain="45 degrees: half up, half along. Steeper stays up longer but barely moves forward. Flatter moves fast but lands too soon.")
    rule = Z("rule", "A thrown object moves at a {{steady}} speed sideways while it {{falls}} just like a dropped one.", ["growing", "floats"], "Two separate motions, one curved path.")
    back = Ch("answer", "So which ball lands first, the dropped one or the one hit sideways?", ["Together, since both fall the same height", "The dropped one, since its path is shorter", "The hit one, since it's moving faster"], "The time in the air depends only on the height.", ["The longer path is covered at a higher speed.", "Its extra speed is all sideways."], label="Back to the table", review=False)
    L(C, "thrown", "Which lands first, dropped or thrown?", 9, "🎱", "split a throw into a steady sideways part and a falling part, and work out where it lands.",
      [p, g, q1, q2, w, q3, q4, a, rule, back],
      [Ch("p1", "You're on a moving train and toss a ball straight up. Where does it come down?", ["Back in your hand", "Behind you", "In front of you"], "The ball was already moving sideways with the train, and it keeps that speed.", ["Nothing takes away its forward speed.", "It has the same forward speed as you, not more."]),
       N("p2", "A stunt car drives off a ramp at 20 m/s and falls for 1 second. How many meters out does it land?", 20, "meters", "20 × 1 = 20."),
       Ch("p3", "A rescue plane must drop a crate onto a raft. When should it let go?", ["Before it's over the raft", "Right over the raft", "Just after passing it"], "The crate keeps moving forward with the plane's speed as it falls.", ["It would sail past, still moving at the plane's speed.", "Then it would land even farther beyond."]),
       TF("p4", "A bullet fired level and one dropped from the same height hit flat ground at about the same time.", True, "Its huge speed is all sideways."),
       N("p5", "A ball rolls off a wall 20 meters high at 6 m/s. The fall takes 2 seconds. How far out does it land?", 12, "meters", "6 × 2 = 12."),
       Ch("p6", "In basketball, a higher shot gives you…", ["more time in the air", "a faster sideways speed", "less pull from gravity"], "More height means a longer fall. The ball also drops into the hoop more steeply.", ["The extra effort went up, not sideways.", "Gravity pulls just the same."])],
      ("projectile", "How do you treat something thrown through the air?", "As two separate motions: steady speed sideways, and ordinary falling downward."),
      ("same-time", "A dropped ball and one thrown sideways from the same height: which lands first?", "They land together. Only the height sets the falling time."))


def flight(C):
    p = Sc("map", "There and back", "Los Angeles to New York takes about 5 hours. The way back takes about 6.")
    p.ball("la", 50, 150, 8, "mint"); p.ball("ny", 290, 130, 8, "mint"); p.text("lt", 50, 178, "Los Angeles", 14); p.text("nt", 284, 158, "New York", 14)
    A = p.thing("a", PLANE, 100, 70, "white", scale=.7); B = p.thing("b", mirror(PLANE), 240, 70, "white", scale=.7, o=0); p.text("t", 170, 226, "", 17, "amber")
    p.frame("Los Angeles to New York: about **5 hours**. Same plane, same engines.", mg(A.at(240), tx(t="5 hours")))
    p.frame("New York to Los Angeles: about **6 hours**. Why is going west so much slower?", mg(A.off(), B.at(100, o=1), tx(t="6 hours")))
    k = Sc("walk", "A moving walkway", "A person walking on a moving walkway. With it, 1 plus 2 is 3 meters per second. Against it, 2 minus 1 is 1.")
    k.path("belt", rr(20, 150, 300, 16, 8), "slate"); M = k.man("m", 90, 128); k.arrow("w", 90, 184, 40, 0, "sky"); k.text("wl", 140, 190, "belt 1 m/s", 14, "sky", anchor="start"); k.arrow("y", 112, 110, 70, 0, "amber"); k.text("yl", 190, 115, "you 2 m/s", 14, "amber", anchor="start"); k.text("r", 170, 50, "", 20, "mint")
    k.frame("On an airport walkway, you stroll at 2 m/s and the belt carries you at 1 m/s.")
    k.frame("Go **with** it and the two add: you pass the shops at 3 m/s.", tx(r="2 + 1 = 3 m/s"))
    k.frame("Walk **against** it and they subtract: only 1 m/s, for the same effort.", {"m": {"x": 250}, "y": {"x": 228, "rot": 180}, "yl": {"x": 60}, "r": {"text": "2 − 1 = 1 m/s"}})
    q1 = N("boat", "A boat does **{=b} m/s** in still water. The river flows at **{=r} m/s**. How fast does the boat pass the trees going **upstream**?", "=b-r", "m/s", "Against the flow, subtract: {=b} − {=r} = {=b-r}.", [("=b+r", "That's downstream, with the flow. Upstream, the river works against it.")], vars={"b": [5, 6, 8], "r": [1, 2, 3]})
    v = Sc("vec", "Speed with a direction", "The plane flies through the air at 500 miles per hour. A 100 mile per hour wind blows east.")
    for i, (y, wd) in enumerate([(70, 1), (160, -1)]):
        v.arrow("p%d" % i, 40 if wd > 0 else 280, y, 200 * wd, 0, "amber"); v.arrow("w%d" % i, 240 if wd > 0 else 80, y, 40, 0, "sky", o=0); v.text("l%d" % i, 170, y - 14, "plane 500", 15, "amber"); v.text("r%d" % i, 170, y + 32, "", 17, "mint")
    v.text("e", 306, 76, "east", 15); v.text("ww", 28, 166, "west", 15); v.text("k", 170, 236, "", 15, "sky")
    v.frame("A speed together with its direction is a **velocity**. Draw it as an arrow: longer means faster.")
    v.frame("High up, a river of air called the **jet stream** blows from west to east. Say 100 miles per hour.", mg(show("w0", "w1"), tx(k="jet stream 100, blowing east")))
    v.frame("Flying east, the arrows add: 600 over the ground. Flying west, they fight: only 400.", tx(r0="500 + 100 = 600 mph", r1="500 − 100 = 400 mph"))
    q2 = N("ground", "A plane flies 500 mph through the air into a **{=w} mph** headwind. What's its speed over the ground?", "=500-w", "mph", "A headwind blows against you: 500 − {=w} = {=500-w}.", [("=500+w", "That would be a tailwind, from behind.")], vars={"w": [50, 100, 150]})
    q3 = Ch("vel", "Two cars both do 50 mph, one north and one south. What's true?", ["Same speed, different velocities", "Same speed, same velocity", "Different speeds and velocities"], "Velocity includes the direction.", ["Their arrows point opposite ways.", "Both speedometers read 50."])
    c = Sc("cross", "Wind from the side", "A boat aims straight across a river at 4 meters per second while the river pushes it 3 sideways. It moves along the slanted side, 5.")
    c.path("rv", rr(14, 30, 312, 196, 8), "deep", o=.45); c.arrow("a", 90, 200, 0, -128, "amber"); c.text("al", 78, 140, "4", 18, "amber", anchor="end"); c.arrow("b", 90, 72, 96, 0, "sky", o=0); c.text("bl", 138, 60, "3", 18, "sky", o=0); c.arrow("r", 90, 200, 96, -128, "mint", o=0); c.text("rl", 158, 148, "5", 20, "mint", anchor="start", o=0); c.ball("bt", 90, 200, 9, "sand")
    c.text("n", 256, 200, "", 15)
    c.frame("What if the push comes from the side? A boat aims straight across at 4 m/s.")
    c.frame("Meanwhile the river carries it sideways at 3 m/s. Put the second arrow at the tip of the first.", show("b", "bl"))
    c.frame("The boat really moves along the **slanted arrow**, from start to finish. That's 5 m/s: longer than either, but less than 3 + 4.", mg(show("r", "rl"), {"bt": {"x": 186, "y": 72}}), ask="Why 5?", more="It's a triangle with a square corner. 3 × 3 + 4 × 4 = 9 + 16 = 25, and 5 × 5 = 25. That's Pythagoras.")
    q4 = Ch("aim", "You swim straight at the far bank of a river. Where do you land?", ["Downstream of where you aimed", "Exactly where you aimed", "Upstream of where you aimed"], "While you cross, the river carries you along.", ["Only in still water.", "The river pushes you with its flow, not against it."], pic=pic("cross", 1))
    q5 = N("pyth", "A drone flies north at **{=3*k} m/s** while wind pushes it east at **{=4*k} m/s**. How fast does it move over the ground? (3-4-5 triangle)", "=5*k", "m/s", "A 3-4-5 triangle, {=k} times as big: 5 × {=k} = {=5*k}.", [("=7*k", "They're at right angles, so they don't simply add.")], vars={"k": [2, 3, 10]}, hint="3, 4 and 5 fit together. Scale all three by the same number.")
    rule = Z("rule", "A velocity is a speed with a {{direction}}. Velocities along the same line add or {{subtract}}. At right angles, they make a {{triangle}}.", ["weight", "circle"], "Tip to tail, then draw the arrow from start to finish.")
    back = Ch("answer", "Why does the flight west take longer?", ["It flies against the jet stream", "The Earth turns away from it", "Planes climb more going west"], "Same speed through the air, less speed over the ground.", ["The air and the plane turn along with the Earth. What matters is wind relative to the ground.", "Both trips climb and land the same."], label="Back to the flight", review=False)
    L(C, "flight", "Why is the flight home slower?", 9, "✈️", "add velocities that point the same way, opposite ways, or at right angles.",
      [p, k, q1, v, q2, q3, c, q4, q5, rule, back],
      [N("p1", "You walk at 1 m/s up an escalator that moves at 2 m/s. How fast do you go up?", 3, "m/s", "Same direction: 1 + 2 = 3."),
       N("p2", "You drive 60 mph and the car ahead does 55. How fast are you closing in on it?", 5, "mph", "Compared with it, you move at 60 − 55 = 5."),
       Ch("p3", "Two cars meet head-on, each doing 40 mph. How fast do they approach each other?", ["80 mph", "40 mph", "0 mph"], "Opposite directions: every hour, 40 miles from each side closes the gap.", ["That's one car against a parked one.", "That's two cars driving side by side."]),
       Ch("p4", "A pilot wants to go due north, but the wind blows east. Where should the nose point?", ["A little west of north", "Exactly north", "A little east of north"], "Aim a little into the wind so the two arrows add up to north.", ["Then the wind carries the plane off to the east.", "That adds to the drift."]),
       TF("p5", "Rain falls straight down, but it hits your car's windshield because you are moving toward it.", True, "Seen from the car, the rain also moves at you with your own speed."),
       N("p6", "A swimmer goes 2 m/s with the current and 1 m/s against it, always with the same effort. Halfway between is their own speed. What is it, in m/s?", 1.5, "m/s", "1.5 + 0.5 = 2, and 1.5 − 0.5 = 1. The current is 0.5.")],
      ("velocity", "What's the difference between speed and velocity?", "Velocity is speed plus a direction. Two cars at 50 mph going opposite ways have different velocities."),
      ("cross", "How do you combine two velocities at right angles?", "Tip to tail, as two sides of a triangle. The result is the long side: 3 and 4 make 5."))


def motion_mix(C):
    p = Sc("day", "Airport run", "A route: home, highway, airport, plane.")
    p.path("r", "M40 190C90 190 90 120 150 120S230 70 300 60", "slate", line=6); p.thing("h", HOUSE, 44, 184, "sand", scale=.6); p.car("c", 150, 108, "mint", scale=.7); p.thing("a", PLANE, 280, 44, "white", scale=.6); p.text("t", 200, 200, "30 miles to go", 16)
    p.frame("You have a plane to catch, 30 miles away. Everything from this unit turns up on the way.")
    w = Sc("sp", "Your speed this morning", "A speed graph: up from 0 to 30 meters per second in 10 seconds, steady for 10 seconds, then down to 0 in 5 seconds.")
    X, Y = w.axes("a", (0, 25), (0, 30), range(0, 26, 5), (0, 10, 20, 30), xname="seconds", yname="speed in m/s"); w.path("l", seg((X(0), Y(0)), (X(10), Y(30)), (X(20), Y(30)), (X(25), Y(0))), "mint", line=4)
    w.frame("A short stretch of the drive: onto the highway, along it, then braking hard for a queue.")
    steps = [p, N("m1", "The 30 miles take you 40 minutes, but on an open road at 60 mph it's 1 mile a minute. How many minutes did traffic cost you?", 10, "minutes", "30 minutes at 60 mph. 40 − 30 = 10."), w,
             N("m2", "What was your acceleration in the first 10 seconds?", 3, "m/s²", "30 ÷ 10 = 3.", pic=pic("sp")),
             N("m3", "How many meters did you cover between 10 and 20 seconds?", 300, "meters", "30 m/s for 10 seconds: the rectangle, 300.", [(30, "That's the speed. Multiply by the 10 seconds.")], pic=pic("sp")),
             N("m4", "How many meters did the braking take, from 20 to 25 seconds?", 75, "meters", "A triangle: half of 30 × 5 = 75.", [(150, "That's the full rectangle. The speed falls to 0, so take half.")], pic=pic("sp")),
             Ch("m5", "A suitcase drops off the back of a moving baggage cart. Seen from the side, how does it fall?", ["In a curve, still moving forward", "Straight down from the cart", "Backward, away from the cart"], "It keeps the cart's forward speed while it falls.", ["It was already moving forward, and nothing takes that away.", "Compared with the ground, it's still moving forward."]),
             N("m6", "Your plane flies at 500 mph through the air with an 80 mph tailwind. What's its speed over the ground?", 580, "mph", "A tailwind pushes from behind: 500 + 80.")]
    for q in steps:
        if q is not p and q is not w and q["id"] in ("m1", "m6"): q["review"] = False
    L(C, "motion-mix", "One drive to the airport", 7, "🧳", "A mixed review. After this you can use speed, acceleration, falling and wind together on one trip.", steps,
      [N("p1", "A phone falls from a balcony and lands after 2 seconds. How many meters is that?", 20, "meters", "5 × 2 × 2 = 20."),
       N("p2", "A scooter goes from 0 to 8 m/s in 4 seconds. What's its acceleration?", 2, "m/s²", "8 ÷ 4 = 2."),
       Ch("p3", "On a speed graph, which one covers the most distance?", ["The one with the most area under it", "The one that reaches the highest point", "The one with the steepest line"], "Area is distance.", ["A short burst to a high speed may cover little.", "Steepness is acceleration."]),
       N("p4", "A ferry does 6 m/s in still water, against a current of 2 m/s. How fast does it pass the shore?", 4, "m/s", "6 − 2 = 4."),
       Ch("p5", "On a clear road, which change saves the most time over 10 miles?", ["From 20 to 30 mph", "From 50 to 60 mph", "From 70 to 80 mph"], "Slow miles hold the most minutes: 30 minutes becomes 20.", ["12 minutes becomes 10.", "About 8 and a half minutes becomes 7 and a half."]),
       N("p6", "A ball rolls off a 5-meter wall at 4 m/s. The fall takes 1 second. How many meters out does it land?", 4, "meters", "4 × 1 = 4.")],
      ("mps", "About how fast is 10 m/s in miles per hour?", "About 22 miles per hour. So 30 m/s is about 67: highway speed."))


def build(C):
    C.unit("motion", "How things move", "Speed, acceleration, falling and throwing: where something will be, and when.")
    for f in (commute, merge, blackbox, well, thrown, flight, motion_mix): f(C)
