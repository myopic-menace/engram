"""Unit 12 · Whole cases: one engineering job per lesson, using everything before it."""
from phys import *


def footbridge(C):
    p = Sc("river", "A bridge for the park", "A river 20 meters wide with a path on each side.")
    p.rect("w", 90, 170, 160, 46, "deep", r=2); p.path("bk", "M14 130H90V216H14ZM250 130H326V216H250Z", "leaf"); p.path("br", "M80 122H260V132H80Z", "sand", o=0); p.path("m", "M92 156H248M92 150V162M248 150V162", "white", line=2); p.text("l", 170, 150, "20 m", 16); p.text("t", 170, 240, "", 15, "mint"); [p.man("p%d" % k, 110 + 40 * k, 100, "sky", o=0) for k in range(4)]
    p.frame("The city wants a footbridge over a river, 20 meters across. You have steel, concrete, and one chance to get it right.")
    p.frame("The worst day is the fireworks: people shoulder to shoulder, **100** of them, all stopped in the middle to look up. Design for that.", mg(show("br", "p0", "p1", "p2", "p3"), tx(t="100 people at 800 newtons each")))
    m1 = N("load", "100 people weigh about 800 newtons each. How many newtons must the bridge hold, besides itself?", 80000, "newtons", "100 × 800.", review=False)
    m2 = N("each", "Two steel beams share the 80,000 newtons of people and 40,000 newtons of bridge equally. How many newtons does each beam carry?", 60000, "newtons", "120,000 ÷ 2.", [(40000, "Don't forget the bridge's own weight.")])
    s = Sc("sag", "The first try", "A thin beam sags 80 millimeters under the crowd.")
    s.path("a", "M40 100Q170 160 300 100V110Q170 170 40 110Z", "sand"); s.path("b", rr(40, 96, 260, 22, 3), "sand", o=0); s.path("s", poly((40, 122), (28, 150), (52, 150)) + poly((300, 122), (288, 150), (312, 150)), "slate"); s.text("t", 170, 196, "sags 80 mm", 18, "coral"); s.text("u", 170, 226, "the rule allows 20 mm", 15)
    s.frame("You pick a beam from the catalog and run the numbers. It's strong enough, but it sags **80 millimeters**. Walkers would feel seasick. The rule allows 20.")
    m3 = N("deep", "The beam sags 80 mm. You swap it for one **twice as deep**. How many mm does it sag now?", 10, "mm", "Twice as deep is 2 × 2 × 2 = 8 times as stiff: 80 ÷ 8.", [(40, "Stiffness goes with the depth cubed, not just doubled."), (20, "That's squared. Depth counts three times over.")], pic=pic("sag", 0, {"t": {"text": "sags 80 mm"}}), after=mg(hide("a"), show("b"), tx(t="sags 10 mm")))
    m4 = Ch("shape", "The deep solid beam is far too heavy. How do you lose weight but keep the stiffness?", ["Use an I-shape or a truss", "Use a beam half as deep", "Use a softer kind of steel"], "Keep the steel at the top and bottom, where the pull and squeeze are.", ["That's 8 times as bendy.", "Softer means weaker."])
    m5 = N("pad", "Each of the four corners presses down with 30,000 newtons. The soil can safely take 10 newtons per square centimeter. How many cm² must each concrete foot cover?", 3000, "cm²", "Area = force ÷ allowed pressure: 30,000 ÷ 10. A square 55 cm wide does it.", [(300000, "Divide the force by the pressure.")])
    m6 = N("gap", "Steel grows 1 mm per 100 meters for each °C. From winter to summer it's 50 °C. How many mm longer does your 20-meter bridge get?", 10, "mm", "A fifth of 100 meters, so 50 ÷ 5 = 10 mm. One end sits on a sliding pad.", [(50, "That's for 100 meters. Yours is 20.")])
    b = Sc("bounce", "Opening day", "The finished bridge bobs under walkers' steps at two bobs per second.")
    b.path("a", "M30 120Q170 96 310 120", "sand", line=9, o=.4); b.path("b", "M30 120Q170 150 310 120", "sand", line=9); [b.man("m%d" % k, 90 + 54 * k, [108, 114, 114, 108][k], "sky") for k in range(4)]; b.text("t", 170, 200, "bobs 2 times a second", 17, "amber"); b.text("u", 170, 230, "people take 2 steps a second", 15)
    b.frame("On opening day it holds easily. But it **bobs**, twice a second, and people start to walk in time with it. Each step makes it worse.")
    m7 = Ch("wobble", "A new footbridge bobs in time with people's steps, more and more. What's the fix?", ["Add dampers under the deck", "Add thicker paint on the deck", "Ask people to walk in step"], "Resonance. London's Millennium Bridge closed two days after opening in 2000 and got 89 dampers.", ["No effect.", "That's exactly what makes it worse."], pic=pic("bounce", 0))
    m8 = N("factor", "Each bolt breaks at 90,000 newtons. The most it will ever carry is 30,000. What's the safety factor?", 3, "times", "90,000 ÷ 30,000.")
    L(C, "footbridge", "Can you design a footbridge?", 10, "🌁", "take a bridge from the crowd on its deck down to the soil under its feet.",
      [p, m1, m2, s, m3, m4, m5, m6, b, m7, m8],
      [Ch("p1", "Which side of a sagging beam is being stretched, and needs the steel?", ["The bottom", "The top", "The middle"], "It gets longer, and concrete there would crack.", ["Squeezed.", "Neither."]),
       N("p2", "You halve the span of a beam that sags 24 mm. How many mm now?", 3, "mm", "8 times less."),
       Ch("p3", "The railing posts wobble sideways. The cheapest cure is…", ["a diagonal brace", "a heavier rail", "a second coat"], "Triangles again.", ["Still a rectangle.", "Looks nicer, wobbles the same."]),
       TF("p4", "Doubling the bridge's length with the same beams doubles the sag.", False, "8 times, for the same load."),
       N("p5", "A foot of 2,000 cm² carries 18,000 N. How many N on each cm²?", 9, "N/cm²", "18,000 ÷ 2,000."),
       Ch("p6", "Why not bolt both ends of the bridge down tight?", ["It would push or buckle when it warms", "It would get too heavy for the banks", "It would sag more in the middle"], "It needs room to grow.", ["Bolts weigh little.", "Fixed ends would sag less, if anything."])],
      ("design-order", "In what order does an engineer size a bridge?", "The worst load first, then strength and sag, then the feet and soil, then heat and vibration, always with a safety factor."))


def crash_case(C):
    p = Sc("scene", "Two stories, one road", "Skid marks lead to a crashed car against a parked one.")
    p.ground(170); p.path("sk", "M40 176H190", "white", line=5, o=.6); p.car("a", 216, 152, "coral"); p.car("b", 284, 152, "sky"); p.path("m", "M40 196H190M40 190V202M190 190V202", "amber", line=2); p.text("l", 115, 218, "24 m of skid", 15, "amber"); p.text("t", 170, 60, "“I was doing 33, officer.”", 17); p.text("u", 170, 90, "speed limit: 33 mph (15 m/s)", 14)
    p.frame("A driver braked hard, skidded, and hit a parked car. He swears he kept to the limit: 15 meters a second.")
    p.frame("A witness says he was flying. You have a tape measure, a scale, and physics. Who's telling the truth?")
    t = Sc("test", "The road remembers", "A test car braking from 10 meters per second skids 6 meters.")
    t.ground(130); t.car("c", 60, 112, "sand"); t.path("s", "M96 136H150", "white", line=5, o=.7); t.text("a", 60, 80, "10 m/s", 16, "mint"); t.text("b", 123, 160, "6 m", 16, "amber"); t.text("t", 170, 216, "same road, same tires", 15)
    t.frame("You take a similar car to the same spot, brake hard from 10 meters a second, and measure: it skids **6 meters**.")
    m1 = N("four", "On this road, a car skids 6 m from 10 m/s. Skid length goes with the speed **squared**. The accident skid is 24 m, 4 times as long. How fast was the car, in m/s?", 20, "m/s", "4 times the skid means 2 times the speed: 2 × 2 = 4.", [(40, "4 times the length takes only twice the speed, since it's squared.")])
    m2 = Ch("truth", "He'd have reached 20 m/s at least, and he was still moving when he hit. So he was…", ["going even faster than 20", "going exactly 20", "going a bit under 20"], "The skid only shows the speed he lost before the hit.", ["There was speed left over at the end.", "The leftover adds, not takes away."], review=False)
    h = Sc("hit", "The hit", "The moving car strikes a parked one of equal mass; they slide on together.")
    h.ground(150); h.car("a", 90, 132, "coral"); h.car("b", 220, 132, "sky"); h.arrow("v", 60, 90, 70, 0, "amber"); h.text("n", 95, 78, "? m/s", 16, "amber"); h.arrow("v2", 220, 90, 40, 0, "mint", o=0); h.text("n2", 240, 78, "5 m/s", 16, "mint", o=0); h.text("t", 170, 200, "1,500 kg each", 15)
    h.frame("Now the hit itself. Both cars weigh 1,500 kilograms. The parked one was dragged along.")
    h.frame("From the marks after the hit, the two, stuck together, slid off at **5 meters a second**. Momentum is never lost.", mg({"a": {"x": 172}, "aw": {"x": 172}, "b": {"x": 236}, "bw": {"x": 236}, "v": {"o": 0}, "n": {"o": 0}}, show("v2", "n2")))
    m3 = N("mom", "A 1,500 kg car hits a parked 1,500 kg car. They stick and move off at 5 m/s. How fast was the first car just before the hit, in m/s?", 10, "m/s", "Together 3,000 kg × 5 = 15,000. The first car alone had all of it: 15,000 ÷ 1,500 = 10.", [(5, "Twice the mass moves off, so it had twice the speed.")])
    e = Sc("sum", "Add the energy, not the speed", "Speeds squared add: 20 squared is 400, 10 squared is 100, total 500, so about 22 meters per second.")
    for i, (a_, b_) in enumerate([("lost in the skid: 20 × 20", "400"), ("left at the hit: 10 × 10", "100"), ("at the start", "500")]): e.text("a%d" % i, 26, 70 + 46 * i, a_, 16, anchor="start", o=0 if i == 2 else None); e.text("b%d" % i, 310, 70 + 46 * i, b_, 20, "mint" if i == 2 else "amber", anchor="end", o=0 if i == 2 else None)
    e.path("l", "M240 132H314", "white", line=2, o=0); e.text("t", 170, 216, "", 18, "coral")
    e.frame("So he skidded away 20 m/s worth of energy and **still** had 10 left. You can't add 20 and 10, because energy goes with the speed squared.")
    e.frame("400 + 100 = 500. And 22 × 22 is about 500. He was doing about **22 meters a second**: nearly 50 mph in a 33 zone.", mg(show("a2", "b2", "l"), tx(t="22 m/s: 50 mph")))
    m4 = Ch("add", "Why do you add the speeds' squares, not the speeds?", ["The brakes and the hit take away energy", "The road was sloping gently to one side", "The two cars weigh exactly the same"], "Moving energy is ½ × mass × speed². It's the energy that adds up.", ["It was flat.", "That's for the momentum step."])
    m5 = N("react", "Before braking, a driver needs about 1.5 seconds to react. How many meters does a car at 20 m/s cover in that time?", 30, "meters", "20 × 1.5.")
    m6 = N("limit", "At the limit, 15 m/s, he'd have gone 22 m while reacting and skidded 14 m. The parked car was 58 m away when he saw it. How many meters short of it would he have stopped?", 22, "meters", "22 + 14 = 36, and 58 − 36 = 22. No crash at all.", [(36, "That's how far he goes. How much is left of 58?")], review=False)
    m7 = N("belt", "The driver, 80 kg, went from 10 m/s to 5 m/s in a tenth of a second. How many newtons did the belt pull with?", 4000, "newtons", "Lost 5 m/s in 0.1 s is 50 m/s each second. 80 × 50 = 4,000.", [(400, "In a tenth of a second! Divide by 0.1.")])
    rule = Z("rule", "Skid length goes with speed {{squared}}. In a collision, {{momentum}} is kept. Brakes turn moving {{energy}} into heat.", ["doubled", "speed", "gravity"], "Three laws, and the road tells the story.")
    L(C, "crash-case", "Was he really speeding?", 11, "🚨", "work backward from skid marks and a dent to a car's speed.",
      [p, t, m1, m2, h, m3, e, m4, m5, m6, m7, rule],
      [N("p1", "A car skids 5 m from 8 m/s. How many meters from 24 m/s?", 45, "meters", "3 times the speed, 9 times the skid."),
       N("p2", "A 2,000 kg truck at 6 m/s hits a parked 1,000 kg car, and they stick. How fast do they go, in m/s?", 4, "m/s", "12,000 ÷ 3,000."),
       Ch("p3", "On ice the same car would leave a skid that's…", ["much longer", "much shorter", "just as long"], "Less friction, more distance to use up the energy.", ["Less grip.", "Grip decides it."]),
       TF("p4", "A heavier car always skids farther than a light one from the same speed.", False, "More weight, more grip, more energy. They cancel."),
       Ch("p5", "Why does a crumple zone save lives?", ["It makes the stop last longer", "It makes the car much stiffer", "It makes the car a bit lighter"], "Longer time, smaller force.", ["Stiffer is worse.", "Not the point."]),
       N("p6", "A car at 30 m/s; the driver takes 2 seconds to react. How many meters go by?", 60, "meters", "30 × 2.")],
      ("skid", "A car leaves a skid 4 times as long as in a test. How much faster was it going?", "Twice as fast. Skid length goes with the speed squared."))


def loop_case(C):
    p = Sc("track", "Design the big one", "A coaster track: a lift hill of 45 meters, a valley, and a loop.")
    p.ground(220); p.path("t", "M14 220L90 60Q110 40 130 70Q170 200 200 208Q236 214 260 190Q290 150 262 120Q238 104 218 124Q196 154 226 196Q250 220 326 216", "white", line=5); p.rect("c", 82, 44, 26, 12, "coral", r=4); p.path("h", "M40 52H70M40 52V216M30 216H50", "amber", line=2); p.text("hl", 46, 40, "45 m", 15, "amber"); p.text("t1", 262, 96, "loop: 35 m", 14, "sky")
    p.frame("Your job: a coaster with a 45-meter drop into a loop 35 meters tall. Thrilling, but nobody blacks out and nobody falls out.")
    m1 = N("lift", "The train weighs 50,000 newtons full. A chain hauls it up 45 meters in 90 seconds. How many watts does the motor need, with no friction?", 25000, "watts", "50,000 × 45 = 2,250,000 joules, in 90 seconds.", [(2250000, "That's the energy. Divide by the seconds.")])
    m2 = N("speed", "All the height turns into speed: speed² = 20 × the drop. After 45 meters, speed² is 900. What's the speed, in m/s?", 30, "m/s", "30 × 30 = 900. That's 67 mph.", review=False)
    m3 = Ch("full", "Will the train run faster with every seat full?", ["No, nearly the same", "Yes, about twice as fast", "Yes, but only downhill"], "More weight pulls harder but takes more moving. The mass cancels out.", ["The extra weight has extra mass to move.", "Down or up, mass cancels."])
    g = Sc("gs", "The bottom of the valley", "In the valley riders are pushed up with 4 times their weight.")
    g.path("t", "M30 60Q170 260 310 60", "white", line=5); g.rect("c", 152, 140, 36, 16, "coral", r=4); g.force("n", 170, 136, 0, -96, "4 × weight", "mint", lx=82, ly=84); g.force("w", 206, 150, 0, 30, "weight", "coral", o=None); g.path("r", "M170 156L230 60", "slate", line=2, o=0); g.text("t2", 170, 234, "30 m/s around a curve of 30 m", 15)
    g.frame("At the bottom you're turning upward. To bend your path takes speed² ÷ radius: 900 ÷ 30 = **30** m/s², three times gravity.")
    g.frame("And the seat must hold up your weight as well. So it pushes with 3 + 1 = **4 times** your weight. That's about the comfortable limit.", tx(t2="3 to turn you + 1 to hold you"))
    m4 = N("gforce", "At 30 m/s, a valley's curve has a radius of only **15** meters. Turning takes speed² ÷ radius. How many m/s² is that?", 60, "m/s²", "900 ÷ 15 = 60: six times gravity, plus one. People would black out. Make the curve wider.", [(2, "Square the speed first: 30 × 30.")])
    m5 = N("top", "The top of the loop is 35 meters up, so 10 meters below the start. Speed² = 20 × 10. What's speed² there?", 200, None, "20 × 10 = 200. About 14 m/s.", review=False)
    m6 = Ch("stay", "At the top, the curve's radius is 10 meters. To stay on without belts, speed² must be at least 10 × 10 = 100. It's 200. So the riders…", ["are pressed into their seats", "hang down from their belts", "float free above their seats"], "Turning takes twice what gravity gives, so the track adds the rest. Riders feel about their normal weight, upside down.", ["That would happen below 100.", "That's right at 100."])
    d = Sc("drop", "Why loops aren't round", "A teardrop loop, wide at the bottom and tight at the top.")
    d.path("r", circ(90, 120, 66), "coral", line=5); d.path("x", "M48 78L132 162M132 78L48 162", "coral", line=3, o=0); d.path("t", "M190 206Q300 190 290 110Q280 50 250 50Q220 50 210 110Q200 190 310 206", "mint", line=5); d.text("a", 90, 226, "round", 15); d.text("b", 250, 230, "teardrop", 15, "mint")
    d.frame("In a **round** loop big enough for the top, the bottom hits you with 6 times your weight or more. Early round loops broke riders' necks.", show("x"))
    d.frame("Real loops are **teardrops**: a wide curve at the bottom, where you're fast, and a tight one on top, where you're slow. The push stays about even.")
    m7 = Ch("tear", "Why is a coaster loop shaped like a teardrop?", ["To turn gently where the train is fast", "To let the rain run off the top faster", "To make the track a little bit shorter"], "Push goes with speed² ÷ radius. Big speed needs a big radius.", ["No.", "It's about the riders."])
    m8 = N("loss", "Friction takes a tenth of the energy by the last hill. The start was 45 meters. What's the tallest last hill the train could just reach, in meters? Round down.", 40, "meters", "Nine tenths of 45 is 40.5.", review=False)
    m9 = Ch("brake", "The brakes at the end are strong magnets and metal fins, touching nothing. Why are they safest?", ["They work even when the power is out", "They work better the slower you go", "They work by gluing the train down"], "A fin moving past magnets makes currents that push back. No power and no pads to wear out.", ["The other way: they fade as you slow, so ordinary brakes finish the stop.", "Aluminum doesn't stick to magnets."])
    L(C, "loop-case", "Can you design a loop coaster?", 11, "🎢", "size a coaster's motor, curves, loop and brakes.",
      [p, m1, m2, m3, g, m4, m5, m6, d, m7, m8, m9],
      [N("p1", "Speed² = 20 × drop. How high a drop gives 20 m/s?", 20, "meters", "400 ÷ 20."),
       N("p2", "A curve of 20 m radius at 20 m/s. How many m/s² to turn?", 20, "m/s²", "400 ÷ 20: twice gravity."),
       Ch("p3", "You feel lightest…", ["going over a hilltop", "at the bottom of a dip", "on the flat straight"], "Part of gravity goes into bending your path down.", ["Heaviest.", "Normal."]),
       TF("p4", "The second hill can be higher than the first if the train is heavy enough.", False, "Energy sets the limit, and mass cancels."),
       Ch("p5", "Halve the radius of a curve at the same speed. The push on riders to turn…", ["doubles", "halves", "stays the same"], "Speed² ÷ radius.", ["Tighter is harder.", "Radius matters."]),
       Ch("p6", "Where has the energy gone when the train stands still at the end?", ["Into heat, in brakes, wheels and air", "Back into the motor of the lift hill", "Nowhere, since it was simply used up"], "Never lost, just spread out.", ["Not on this coaster.", "Energy is never used up."])],
      ("vsqr", "What decides how hard a curve presses you?", "Speed squared ÷ radius. Twice the speed is 4 times the push, and half the radius is twice."))


def elevator_case(C):
    p = Sc("shaft", "Forty floors", "An elevator car and a counterweight on a rope over a wheel.")
    p.path("s", "M90 30V230M250 30V230", "slate", line=4); p.wheel("w", 170, 50, 26, "slate", 5); p.path("r1", "M144 50V130", "white", line=3); p.path("r2", "M196 50V170", "white", line=3); p.crate("c", 132, 156, 54, 56, "sky", None); p.crate("k", 206, 196, 34, 54, "slate", None, o=0); p.text("a", 80, 160, "car", 15, "sky", anchor="end"); p.text("b", 262, 196, "", 14, anchor="start"); p.path("r3", "M196 170V200", "white", line=3, o=0)
    p.frame("A 40-story building. The car weighs 10,000 newtons, and it may carry 8,000 newtons of people. It should climb at **5 meters a second**.")
    m1 = N("bare", "A motor hauls a full car, 18,000 newtons, straight up at 5 m/s. How many watts is that?", 90000, "watts", "Power is force × speed: 18,000 × 5. That's a whole car engine for one elevator.", review=False)
    c = Sc("counter", "Hang something on the other side", "Car 10,000 plus people 8,000 on one side; a counterweight of 14,000 on the other.")
    sc = Scale(c, cy=66, arm=100, drop=72); c.crate("a", 0, 0, 58, 44, "sky", None); c.crate("b", 0, 0, 50, 48, "slate", None); sc.put("L", "a", 0, -22); sc.put("R", "b", 0, -24); c.text("ta", 70, 172, "18,000 N", 16, "sky"); c.text("tb", 270, 172, "14,000 N", 16); c.text("t", 170, 238, "", 16, "mint")
    c.frame("Now hang a **counterweight** on the other end of the rope: the car's weight plus half a full load. That's 14,000 newtons.")
    c.frame("The motor only has to make up the **difference**.", tx(t="18,000 − 14,000 = 4,000 N"))
    m2 = N("diff", "Full car 18,000 N, counterweight 14,000 N, speed 5 m/s. How many watts now?", 20000, "watts", "The difference, 4,000 × 5 = 20,000. Less than a quarter.", [(90000, "The counterweight carries most of it. Use the difference.")])
    m3 = Ch("empty", "At midnight the empty car, 10,000 N, goes **up**, with 14,000 N on the other side. What does the motor do?", ["It holds back, and makes current", "It works as hard as with a full car", "It switches off and lets things fall"], "The counterweight is heavier and pulls the car up. The motor becomes a generator and brakes it.", ["The heavy side is going down this time.", "It would run away."])
    m4 = N("amps", "The motor uses 20,000 watts at 400 volts. How many amps does its cable carry?", 50, "amps", "20,000 ÷ 400.")
    m5 = N("rope", "8 steel ropes share the full car's 18,000 newtons, plus 2,000 for the ropes' own weight. How many newtons does each hold?", 2500, "newtons", "20,000 ÷ 8.", review=False)
    m6 = N("sf", "Each rope carries 2,500 newtons, and the law asks for a safety factor of 10. What must each rope hold before it breaks, in newtons?", 25000, "newtons", "10 × 2,500. Any one of the ropes could hold the whole car alone.")
    r = Sc("ride", "Gently, please", "Speed of the elevator over time: a smooth rise, a steady stretch, a smooth stop.")
    X, Y = r.axes("g", (0, 12), (0, 6), [0, 3, 6, 9, 12], [0, 5], x0=56, x1=316, y0=180, y1=40, xl=(), yl=(5,), xname="time", yname="speed")
    sm = lambda u: u * u * (3 - 2 * u)
    r.path("c", curve(X, Y, lambda v: 5 * (sm(v / 4) if v < 4 else 1 if v < 8 else sm((12 - v) / 4)), 0, 12, 72), "mint", line=5); r.text("t", 170, 244, "", 15, "amber")
    r.frame("Speed itself feels like nothing. Riders feel the **change** in speed. So the controller builds up to 5 m/s slowly, and eases off early.")
    r.frame("At the floor it measures the gap in millimeters and corrects, over and over, as people step in and the ropes **stretch**. A feedback loop.", tx(t="measure, compare, correct"))
    m7 = N("scale", "Going up, the car gains 1 m/s each second. You have 60 kg of mass, so you weigh 600 N. What does a scale under you read, in newtons?", 660, "newtons", "Your weight plus 60 × 1 to speed you up.", [(540, "That's when it slows down going up."), (601, "It's 60 × 1, not 1.")])
    m8 = Ch("cut", "What if every rope snapped? On a real elevator, since the 1850s…", ["Clamps grab the rails if it goes too fast", "The counterweight falls and stops the car", "The air under the car makes a soft landing"], "Elisha Otis had his rope cut in front of a crowd to prove it. That's what made skyscrapers possible.", ["It would drop too.", "A little, but not nearly enough."])
    m9 = Ch("tall", "Why do elevators over about 500 meters need two shafts or special rope?", ["Steel rope can barely hold its own weight", "Steel rope is not made in longer pieces", "Air is too thin up there for the motor"], "Twice the length is twice the weight on the same steel. Light carbon rope goes twice as far.", ["It can be.", "It's hardly thinner."])
    L(C, "elevator-case", "What does it take to lift 40 floors?", 11, "🏙️", "size an elevator's motor, ropes and ride.",
      [p, m1, c, m2, m3, m4, m5, m6, r, m7, m8, m9],
      [N("p1", "Force 3,000 N at 2 m/s. How many watts?", 6000, "watts", "3,000 × 2."),
       Ch("p2", "Which ride costs the motor the most?", ["Full car going up", "Half-full car going up", "Empty car going up"], "Heaviest against the counterweight.", ["Balanced: almost nothing.", "The counterweight does it."]),
       Ch("p3", "You feel light in an elevator when it…", ["starts to go down", "starts to go up", "moves at a steady speed"], "The floor gives way a little.", ["Heavier.", "Normal."]),
       N("p4", "10 people wait. The car takes 5 at a time. How many trips up?", 2, "trips", "10 ÷ 5."),
       TF("p5", "Moving at a steady 5 m/s, you press on the floor harder than when standing still.", False, "Steady speed means balanced forces."),
       N("p6", "A rope that breaks at 40,000 N carries 5,000. What's its safety factor?", 8, "times", "40,000 ÷ 5,000.")],
      ("counterweight", "What does an elevator's counterweight do?", "It balances the car plus half a load, so the motor only lifts the difference."))


def cabin_case(C):
    p = Sc("site", "No wires for ten miles", "A cabin in the woods with solar panels, a battery and a well.")
    p.ground(206); p.thing("h", HOUSE, 120, 204, "sand", scale=1.5); p.path("tr", TREE, "leaf", x=40, y=204); p.path("tr2", TREE, "leaf", x=302, y=204, scale=1.2); p.path("s", poly((70, 146), (112, 113), (120, 121), (78, 154)), "sky", o=0); p.rect("b", 200, 180, 40, 24, "leaf", r=4, o=0); p.text("bt", 220, 172, "", 13); p.ball("sun", 280, 50, 18, "amber"); p.text("t", 170, 238, "no power line, no gas, no water main", 15)
    p.frame("A cabin in the mountains. The power company wants 90,000 dollars to run a line. You decide to make your own.")
    p.frame("Sun on the roof, a battery, and a well. Do it in the right order: **first** what you use, then what stores it, then what makes it.", mg(show("s", "b"), tx(bt="battery", t="use, then store, then make")))
    u = Sc("use", "What you use in a day", "Fridge 1,000 watt-hours, laptop and lights 700, pump and the rest 300: 2,000 in total.")
    for i, (a_, b_) in enumerate([("fridge", "1,000 Wh"), ("lights and laptop", "700 Wh"), ("pump and the rest", "300 Wh"), ("each day", "2,000 Wh")]): u.text("a%d" % i, 30, 60 + 40 * i + (10 if i == 3 else 0), a_, 17, anchor="start", o=0 if i == 3 else None); u.text("b%d" % i, 310, 60 + 40 * i + (10 if i == 3 else 0), b_, 18, "mint" if i == 3 else "amber", anchor="end", o=0 if i == 3 else None)
    u.path("l", "M210 158H314", "white", line=2, o=0)
    u.frame("Write down every device: watts × hours.")
    u.frame("**2,000 watt-hours** a day. An ordinary house uses 15 times that, mostly for heating, cooling and hot water. We'll come to those.", show("a3", "b3", "l"))
    m1 = N("store", "You use 2,000 watt-hours a day and want to last 2 cloudy days on the battery. How many watt-hours must it hold?", 4000, "Wh", "2 × 2,000.", review=False)
    m2 = N("ah", "The battery bank is 50 volts and must hold 4,000 watt-hours. How many amp-hours is that?", 80, "Ah", "4,000 ÷ 50.", [(200000, "Watt-hours = volts × amp-hours, so divide.")])
    m3 = N("panel", "In December a 400-watt panel gets only 2 good hours of sun. How many watt-hours a day from one panel?", 800, "Wh", "400 × 2.", review=False)
    m4 = N("panels", "You need 2,000 watt-hours a day, and each panel gives 800 in winter. How many panels must you buy?", 3, "panels", "2,000 ÷ 800 = 2.5, and you can't buy half a panel.", [(2, "Two give only 1,600."), (2.5, "Right, but nobody sells half a panel.")])
    w = Sc("wire", "Thirty meters of wire", "The panels stand in the clearing, 30 meters from the cabin, joined by wire.")
    w.ground(170); w.rect("p", 30, 120, 60, 10, "sky", r=2); w.path("lg", "M42 130V170M78 130V170", "slate", line=4); w.thing("h", HOUSE, 280, 168, "sand", scale=.9); w.path("c", "M90 128Q170 160 246 140", "coral", line=4); w.text("t", 170, 210, "at 12 volts: 100 amps, hot wire", 15, "amber")
    w.frame("The sunny spot is 30 meters away. At 12 volts, 1,200 watts means 100 amps, and thin wire would waste a third of it as heat.")
    w.frame("At 48 volts it's only **25 amps**. A quarter of the current, a sixteenth of the loss.", mg({"t": {"text": "at 48 volts: 25 amps, cool wire"}}))
    m5 = Ch("volts", "Why wire the far-off panels for 48 volts instead of 12?", ["Less current, so far less heat lost", "More current, so it charges faster", "Less voltage, so it's safer to touch"], "A quarter of the current, a sixteenth of the loss. It's the power grid in small.", ["Current goes down.", "48 is more, though still fairly safe."])
    m6 = N("pump", "You pump 100 liters, which weigh 1,000 newtons, up from a well 36 meters deep. How many joules is that? (3,600 joules is 1 watt-hour, so it's not much.)", 36000, "joules", "1,000 × 36: just 10 watt-hours. Lifting is cheap.", review=False)
    m7 = N("heat", "The cabin leaks 2,000 watts of heat in winter. Over 24 hours, how many **kilowatt-hours** is that?", 48, "kWh", "2 kilowatts × 24. That's 24 times everything else together!", [(48000, "In watt-hours, yes. A kilowatt-hour is a thousand of those.")])
    m8 = Ch("stove", "So how should you keep the cabin warm?", ["Thick insulation and a wood stove", "Electric heaters and more batteries", "A bigger fridge, for its warm back"], "First stop the leak, then burn what the forest offers. Heating with these batteries would take 60 more panels.", ["48 kWh a day would need 60 panels in December.", "It gives a few watts."])
    m9 = N("wind", "You add a small wind turbine. It makes 100 watts in a wind of 5 m/s. Wind power goes with the speed **cubed**. How many watts at 10 m/s?", 800, "watts", "2 × 2 × 2 = 8 times. That's why one windy ridge beats three calm valleys.", [(200, "Cubed: 2 × 2 × 2."), (400, "That's squared.")])
    L(C, "cabin-case", "Can you run a cabin with no power line?", 11, "🌲", "plan a home's power from the first lamp to the last panel.",
      [p, u, m1, m2, m3, m4, w, m5, m6, m7, m8, m9],
      [N("p1", "A 50 W fan runs 8 hours. How many watt-hours?", 400, "Wh", "50 × 8."),
       Ch("p2", "Which uses the most energy in a typical home?", ["Heating and cooling", "Lights and laptops", "Phone chargers"], "Heat is energy-hungry.", ["Small, with LEDs.", "Almost nothing."]),
       N("p3", "A battery of 6,000 Wh, and you use 1,500 a day. How many days?", 4, "days", "6,000 ÷ 1,500."),
       Ch("p4", "Doubling the wall's insulation cuts the heat leak…", ["in half", "to a quarter", "by a tenth"], "Through that wall, half as much gets out.", ["That's four times the insulation.", "Much more than that."]),
       TF("p5", "Twice the wind speed gives a turbine twice the power.", False, "8 times."),
       N("p6", "1,000 watts at 50 volts. How many amps?", 20, "amps", "1,000 ÷ 50.")],
      ("offgrid", "In what order do you plan an off-grid home?", "First what you use per day, then a battery for the cloudy days, then panels for the darkest month."),
      ("windcube", "The wind doubles. How much more power does a turbine make?", "8 times. Wind power goes with the speed cubed."))


def rocket_case(C):
    p = Sc("pad", "Three people, one ride", "A rocket on the pad with its weight and thrust.")
    p.ground(222); p.thing("r", ROCKET, 170, 160, "white", scale=1.9); p.path("f", FLAME, "coral", x=170, y=200, scale=.7, o=0); p.force("w", 214, 120, 0, 70, "5 million N", "coral"); p.force("t", 126, 190, 0, -98, "7 million N", "mint", lx=20, ly=146); p.text("m", 170, 250, "500 tons, nine tenths of it fuel", 14)
    p.frame("Take three people to a space station 400 kilometers up, and bring them home alive. Your rocket: 500,000 kilograms, engines of 7 million newtons.")
    m1 = N("net", "The rocket weighs 5 million newtons, and its engines push with 7 million. How many **million** newtons are left over to speed it up?", 2, "million", "7 − 5.", review=False)
    m2 = N("acc", "2 million newtons speed up 500,000 kilograms. How many m/s² is that?", 4, "m/s²", "2,000,000 ÷ 500,000. It climbs off the pad quite slowly.", [(14, "Take off the weight first: only 2 million is left over.")])
    m3 = N("half", "Two minutes later half the mass has burned away: 250,000 kg, weighing 2.5 million N. Same 7 million of thrust. How many m/s² now?", 18, "m/s²", "7 − 2.5 = 4.5 million, ÷ 250,000 = 18. The crew feels nearly 3 times its weight.", [(8, "The weight drops too, so more thrust is left over.")])
    m4 = Ch("stage", "Why drop the empty lower half of the rocket?", ["So the engines needn't push dead weight", "So the rocket points more easily upward", "So the lower half can burn up its fuel"], "Every kilogram not carried is speed gained.", ["Small thrusters do that.", "Its fuel is already gone."])
    o = Sc("orbit", "Falling around", "A capsule in orbit falls toward the Earth but moves sideways fast enough to keep missing it.")
    o.ball("e", 170, 150, 60, "sky"); o.path("c", circ(170, 150, 92), "white", line=2, o=.5); o.thing("k", rr(-9, -7, 18, 14, 4), 170, 58, "sand"); o.arrow("v", 184, 58, 66, 0, "amber"); o.arrow("g", 170, 70, 0, 28, "coral"); o.text("vt", 262, 50, "8 km/s", 15, "amber", anchor="start"); o.text("gt", 160, 82, "gravity", 13, "coral", anchor="end")
    o.frame("400 km up, gravity is still 90% as strong. You don't stay up by being high. You stay up by going **sideways** at 8 kilometers a second.")
    o.frame("You fall all the time, but the Earth curves away as fast as you drop. So everything inside floats. One lap takes 90 minutes.")
    m5 = Ch("float", "Why do people float in the space station?", ["They fall along with everything around them", "They're too far away for gravity to reach", "They have no mass once they leave the Earth"], "Like an elevator with its rope cut, only it never lands.", ["Gravity there is 90% of what you feel now.", "Mass goes everywhere with you."])
    m6 = N("laps", "One lap takes 90 minutes. How many sunrises does the crew see in 24 hours?", 16, "sunrises", "24 hours is 1,440 minutes; ÷ 90 = 16.", review=False)
    h = Sc("heat", "Coming home", "A blunt capsule hits the air bottom first, with a cushion of hot gas in front of it.")
    h.path("k", poly((140, 70), (200, 70), (230, 130), (110, 130)), "sand"); h.path("sh", "M106 130Q170 156 234 130L234 124H106Z", "slate"); h.path("g", "M84 150Q170 196 256 150Q230 226 170 230Q110 226 84 150Z", "coral", o=.7); h.path("a", "M60 240L90 200M280 240L250 200", "sky", line=3); h.text("t", 170, 40, "air in front: 1,600 °C and more", 15, "coral")
    h.frame("To land, you must lose all that speed. At 8 km a second, each kilogram carries **32 million joules**, enough to boil away 12 liters of water.")
    h.frame("The air does the braking. A **blunt** bottom pushes a cushion of hot gas ahead of it, so most of the heat never touches the craft. The shield chars, and carries off the rest.")
    m7 = Ch("blunt", "Why is a returning capsule blunt instead of sharp like a jet?", ["A blunt shape keeps the hot gas off it", "A blunt shape falls faster through the air", "A blunt shape gives it wings to glide on"], "In 1951 this surprised everyone. A sharp nose would melt.", ["It slows down sooner, high up, which is the point.", "It has none."])
    m8 = N("chute", "The capsule weighs 60,000 newtons and hangs from 3 parachutes at a **steady** speed. How many newtons of drag does each one give?", 20000, "newtons", "Steady speed means balance: 60,000 ÷ 3.")
    m9 = Ch("splash", "At touchdown the seats slide down on crushable supports. What for?", ["To make the stop last a little longer", "To make the capsule sink more slowly", "To make the seats easier to get out of"], "Same change in speed, more time, less force. An airbag, in effect.", ["They can't change that.", "Not at that moment."], review=False)
    L(C, "rocket-case", "Can you get three people home from orbit?", 11, "🧑‍🚀", "follow a mission from liftoff to splashdown, one force at a time.",
      [p, m1, m2, m3, m4, o, m5, m6, h, m7, m8, m9],
      [N("p1", "Thrust 9 million N, weight 6 million N, mass 600,000 kg. How many m/s²?", 5, "m/s²", "3,000,000 ÷ 600,000."),
       Ch("p2", "What does a rocket push against in empty space?", ["The gas it throws out", "The thin air left there", "The ground below it"], "Newton's third law. No air needed.", ["There's none.", "Only for the first instant, and not even then."]),
       TF("p3", "A rocket must keep its engines on to stay in orbit.", False, "It coasts. Falling is free."),
       Ch("p4", "A capsule under parachutes comes down at a steady 7 m/s. The drag on it is…", ["equal to its weight", "more than its weight", "less than its weight"], "Balanced.", ["Then it would slow down.", "Then it would speed up."]),
       Ch("p5", "Twice the speed in orbit would mean how much moving energy per kilogram?", ["4 times", "2 times", "8 times"], "Speed squared.", ["Squared.", "That's cubed."]),
       Ch("p6", "Where does the capsule's energy go on the way down?", ["Mostly into heating the air", "Mostly back into its engines", "Mostly into making it heavier"], "It leaves a glowing trail across the sky.", ["They're off.", "Its weight hardly changes."])],
      ("orbit-fall", "Why do astronauts float?", "They're falling around the Earth together with their ship. Gravity up there is still about 90% as strong."),
      ("blunt", "Why are space capsules blunt?", "A blunt bottom pushes a cushion of hot gas ahead, so most of the heat stays off the craft."))


def island_case(C):
    p = Sc("map", "After the storm", "An island with a lake on a hill, a village, a hospital and a broken power line.")
    p.path("i", "M14 210Q30 150 70 130Q90 60 130 60Q180 60 200 120Q240 160 300 170Q322 180 326 210Z", "leaf"); p.path("l", "M104 78Q130 66 156 78Q130 90 104 78Z", "sky"); p.path("st", "M150 82Q176 110 180 150Q190 180 200 208", "sky", line=4); p.thing("h", HOUSE, 262, 196, "sand", scale=.55); p.rect("ho", 214, 160, 30, 26, "white", r=3); p.path("cr", "M229 164V182M220 173H238", "coral", line=4); p.rect("w", 14, 210, 312, 24, "deep", r=2); p.text("t", 130, 48, "lake: 30 m up", 14, "sky")
    p.frame("A storm has cut an island off. No power, no water, no phones, and a hospital full of people. You're the only engineer.")
    p.frame("There's a lake on the hill, an old pump, a shed of motors and wire, and everything you now know. **Start with power.**")
    m1 = N("water", "1,000 newtons of water can fall from the lake each second. It drops 30 meters. How many watts is that?", 30000, "watts", "1,000 × 30 = 30,000 joules, every second.", review=False)
    m2 = Ch("gen", "You find an electric motor but no generator. What do you do?", ["Spin the motor with the water", "Heat the motor over a big fire", "Plug the motor into a battery"], "A motor turned from outside **is** a generator.", ["Its magnets would only be ruined.", "That uses up power."])
    m3 = N("eff", "The wheel and motor turn 80% of the 30,000 watts into electricity. How many watts do you get?", 24000, "watts", "0.8 × 30,000.")
    w = Sc("line", "Two kilometers to the hospital", "A line from the lake to the hospital with a transformer at each end.")
    w.ground(190); w.wheel("w", 40, 164, 22, "sky", 6); w.rect("t1", 82, 146, 30, 40, "slate", r=4); w.rect("t2", 230, 146, 30, 40, "slate", r=4); w.path("l", "M112 150Q170 176 230 150", "amber", line=4); w.rect("h", 276, 140, 44, 48, "white", r=4); w.path("c", "M298 148V180M284 164H312", "coral", line=5); w.text("a", 97, 132, "", 14, "mint"); w.text("b", 245, 132, "", 14, "mint"); w.text("t", 170, 226, "240 volts all the way: 100 amps", 15, "coral")
    w.frame("The hospital is 2 kilometers off. Sent at 240 volts, 24,000 watts is 100 amps, and the thin wire would eat most of it.")
    w.frame("The shed has two old **transformers**, 1 to 10. Step it up at the lake and down at the hospital.", tx(a="× 10", b="÷ 10", t="2,400 volts on the line: 10 amps"))
    m4 = N("loss", "Sending the same power with a tenth of the current: the loss in the wire is how many times smaller?", 100, "times", "10 × 10. Current squared.", [(10, "Loss goes with the current **squared**.")])
    m5 = Ch("prio", "24,000 watts isn't enough for everything. Which must go off first?", ["Electric heaters and hot water", "Lights in the operating room", "The radio to the mainland"], "Anything that makes heat. A single heater equals 150 LED lamps.", ["They use little and matter most.", "Barely any power."], review=False)
    t = Sc("tank", "Water next", "A tank on the hospital roof and a pump below it.")
    t.ground(210); t.rect("h", 150, 90, 120, 120, "white", r=5); t.path("c", "M210 120V160M190 140H230", "coral", line=8); t.rect("k", 176, 54, 68, 36, "sky", r=5); t.path("p", "M60 210V70H176", "sky", line=6); t.ball("m", 60, 196, 14, "amber", "pump", 9); t.text("a", 254, 74, "15 m up", 15, "mint", anchor="start")
    t.frame("The taps are dry. You pump water to a tank on the roof, 15 meters above the ground-floor taps, and let **gravity** do the rest.")
    m6 = N("press", "The tank's water stands 15 meters higher than the taps. How many N/cm² of pressure do they get?", 15, "N/cm²", "1 for each meter.")
    m7 = N("pumpw", "The pump lifts 200 newtons of water each second, 15 meters up. How many watts does that take?", 3000, "watts", "200 × 15.", review=False)
    m8 = Ch("bridge", "The road bridge has lost one post, and its rectangle frame leans. You have beams and bolts, and an ambulance is waiting. Add…", ["a diagonal across each frame", "a heavier deck on the top", "a second rail along the side"], "Triangles hold their shape.", ["More to carry, and it still leans.", "Still rectangles."])
    m9 = Ch("radio", "The radio works on the hill but not in the hospital's steel cellar. Why?", ["Metal around it stops the waves", "Cold down there stops the waves", "The hill makes the waves louder"], "A Faraday cage. Run the antenna outside.", ["Temperature doesn't matter.", "It gives a clear path, but the steel is the trouble."])
    f = Sc("end", "Lights", "The island at night with lit windows at the hospital and the village.")
    f.path("i", "M14 210Q30 150 70 130Q90 60 130 60Q180 60 200 120Q240 160 300 170Q322 180 326 210Z", "slate", o=.6); f.rect("w", 14, 210, 312, 24, "deep", r=2); f.path("ln", "M150 82Q200 120 228 160", "amber", line=2); f.dots("g", [[222, 168], [236, 168], [222, 180], [236, 180], [262, 186], [276, 190], [290, 190], [250, 192]], 8, 5, "amber"); f.ball("k", 130, 78, 7, "sky"); f.text("t", 170, 40, "falling water → light", 17, "mint")
    f.frame("Night falls, and the windows light up. Rain that fell on a hill is now a lamp over an operating table.")
    f.frame("You followed the **energy** all the way, watched the **forces**, and measured before you guessed. That's engineering.")
    m10 = Or("chain", "Follow the energy, from the lake to the lamp.", ["High water", "Spinning wheel", "Electric current", "Light"], "Height, motion, electricity, light. And a bit of heat at every step.")
    L(C, "island-case", "Can you bring an island back to life?", 12, "🏝️", "take a whole place from dark and dry to lit and safe, with nothing but physics.",
      [p, m1, m2, m3, w, m4, m5, t, m6, m7, m8, m9, f, m10],
      [N("p1", "500 N of water falls 40 m each second. How many watts?", 20000, "watts", "500 × 40."),
       Ch("p2", "The generator slows when the hospital switches on an X-ray machine because…", ["more current pushes back harder", "the machine sends its rays back", "the water knows it is needed less"], "More load, more push-back. Open the water gate wider.", ["They don't reach it.", "It needs more."]),
       N("p3", "A transformer 10 to 1 is fed 2,400 volts. How many volts come out?", 240, "volts", "A tenth."),
       Ch("p4", "You need to lift a fallen tree with your own strength. Best tool:", ["A long beam as a lever", "A thick rope, pulled straight up", "A heavy hammer and patience"], "A longer arm, a bigger force.", ["No gain at all.", "Not that way."]),
       TF("p5", "A water wheel that runs all day and night can charge a battery at night.", True, "At night people use less, so there's power to spare for it."),
       N("p6", "12 lamps of 10 watts and a 1,380-watt pump. How many watts?", 1500, "watts", "120 + 1,380.")],
      ("engineer", "Facing any machine or problem, what two things do you follow first?", "Where the energy goes, and which forces act on each part."))


def build(C):
    C.unit("cases", "Whole cases", "One real job per lesson: a bridge, a crash, a coaster, an elevator, a cabin, a rocket, an island.")
    for f in (footbridge, crash_case, loop_case, elevator_case, cabin_case, rocket_case, island_case): f(C)
