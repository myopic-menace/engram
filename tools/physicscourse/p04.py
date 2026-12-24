"""Unit 4 · Machines: torque, balance, pulleys, gears, hydraulics' cousin the screw, spin, orbits."""
from phys import *


def wrench(C):
    p = Sc("bolt", "It won't turn", "A stuck bolt with a short wrench, then with a long pipe slipped over it.")
    def wr(s, id, L, o=None, c="sky"): s.path(id, rr(-16, -9, L, 18, 8), c, x=70, y=150, o=o)
    p.path("nut", poly(*[(70 + 24 * math.cos(math.pi * k / 3), 150 + 24 * math.sin(math.pi * k / 3)) for k in range(6)]), "slate"); wr(p, "a", 110); wr(p, "b", 250, 0, "mint"); p.ball("n", 70, 150, 11, "white"); p.arrow("f", 150, 96, 0, 40, "amber"); p.text("t", 170, 226, "stuck", 17)
    p.frame("A wheel nut won't budge. You put your whole weight on the wrench: nothing.")
    p.frame("Slip a long pipe over the handle, push no harder than before, and it turns with ease. Where did the extra strength come from?", mg(show("b"), {"f": {"x": 288}, "a": {"o": 0}, "t": {"text": "loose!"}}))
    d = Sc("door", "Where you push matters", "A door seen from above, hinged on the left. Pushing near the hinge barely moves it. At the handle it swings.")
    d.ball("h", 50, 150, 9, "white"); d.path("dr", rr(0, -7, 240, 14, 6), "sand", x=50, y=150); d.arrow("f", 90, 200, 0, -36, "mint"); d.text("t", 170, 40, "", 17, "amber"); d.text("hh", 50, 184, "hinge", 14)
    d.frame("Try it on a door. Push right beside the hinge, and it hardly moves.", tx(t="hard work"))
    d.frame("Push at the handle, far from the hinge, and one finger is enough.", mg({"f": {"x": 270, "y": 144}, "dr": {"rot": -14}}, tx(t="easy")))
    d.frame("Turning power is called **torque**. It's the force times its distance from the turning point: **torque = force × arm**.", tx(t="torque = force × arm"))
    q1 = N("torque", "You push with **{=f} N** at the end of a **{=l} meter** wrench. What's the torque?", "=f*l", "N·m", "{=f} × {=l} = {=f*l} newton-meters.", vars={"f": [100, 200, 300], "l": [0.2, 0.5, 1]})
    q2 = Ch("knob", "Why are doorknobs on the side away from the hinges?", ["A longer arm needs less force", "A shorter arm needs less force", "The door weighs less on that side"], "Force × arm. Make the arm long and the force can be small.", ["Put it by the hinge and you'd have to shove.", "What counts is the distance from the hinge."], pic=pic("door", 1, {"t": {"text": ""}}))
    a = Sc("arm", "The angle counts too", "A wrench with a push at a right angle, and one pushed along its length.")
    for k, y in enumerate((80, 180)): a.path("w%d" % k, rr(54, y - 9, 170, 18, 8), "sky", o=0 if k else None); a.ball("n%d" % k, 70, y, 11, "white", o=0 if k else None)
    a.arrow("f0", 210, 24, 0, 42, "mint"); a.arrow("f1", 296, 180, -60, 0, "coral", o=0); a.text("t0", 280, 86, "full torque", 15, "mint"); a.text("t1", 170, 226, "no torque at all", 15, "coral", o=0)
    a.frame("Push **at a right angle** to the handle and all of your force turns the bolt.")
    a.frame("Push along the handle, straight at the bolt, and it doesn't turn at all. Only the sideways part of a push makes torque.", show("w1", "n1", "f1", "t1"))
    q3 = Ch("pedal", "On a bike, when does your foot turn the pedals best?", ["With the pedal straight out in front", "With the pedal at the very top", "With the pedal at the very bottom"], "Then your downward push is at a right angle to the crank. At the top and bottom you push straight through the axle.", ["Pushing down there only presses on the axle.", "That's the dead spot."])
    n = Sc("spec", "Reading a torque spec", "A wheel nut label: 120 newton-meters. With a 0.4 meter wrench that's 300 newtons; with 0.6, 200.")
    n.crate("lb", 170, 56, 150, 46, "amber", "120 N·m", size=20); n.text("a", 170, 122, "", 17); n.text("b", 170, 156, "", 17); n.text("c", 170, 200, "", 15)
    n.frame("Car manuals give a torque for wheel nuts: often about **120 N·m**. Too loose and they work free. Too tight and the bolt snaps.")
    n.frame("With a 0.4-meter wrench that's 120 ÷ 0.4 = **300 newtons**, a good lean. With 0.6 meters it's only 200.", tx(a="0.4 m: 300 N", b="0.6 m: 200 N", c="force = torque ÷ arm"))
    q4 = N("spec-q", "A bolt needs **{=t} N·m**. Your wrench is **0.5 meters** long. How hard must you push?", "=t*2", "newtons", "{=t} ÷ 0.5 = {=t*2} N.", [("=t/2", "Dividing by a half doubles it. A short arm needs more force, not less.")], vars={"t": [50, 80, 100]})
    rule = Z("rule", "Torque is force times the {{distance}} from the turning point. A longer arm needs {{less}} force.", ["speed", "more"], "Double the arm, half the force.")
    back = Ch("answer", "Where did the pipe's extra strength come from?", ["From the longer arm, with the same force", "From the pipe's extra weight on the nut", "From making the nut a little smoother"], "Same push, three times the distance, three times the torque. (You also push through three times the path, so the work is the same.)", ["A few pounds hardly matter.", "The pipe never touches the threads."], label="Back to the wheel", review=False)
    L(C, "wrench", "Why does a longer wrench loosen a stuck bolt?", 8, "🔧", "work out a torque, and say where to push for the most turning power.",
      [p, d, q1, q2, a, q3, n, q4, rule, back],
      [Ch("p1", "You can't open a paint can with a coin, but a long screwdriver pops it. Why?", ["A longer arm multiplies your push more", "Steel is a harder metal than a coin is", "A screwdriver is sharper at the tip"], "The rim is the turning point. Long arm on your side, tiny arm on the lid's.", ["Neither one bends here.", "It doesn't cut. It levers."]),
       N("p2", "A 50 N push at 2 meters from a gate's hinge gives what torque?", 100, "N·m", "50 × 2 = 100."),
       N("p3", "The same gate, pushed at 1 meter. How hard must you push for 100 N·m?", 100, "newtons", "100 ÷ 1."),
       Ch("p4", "Holding a gallon of milk at arm's length is tiring because…", ["the arm from your shoulder is long", "the milk weighs more out there", "your hand grips less tightly"], "Same weight, longer arm, more torque for your shoulder to fight.", ["Its weight is the same.", "Grip isn't what gets tired first."]),
       TF("p5", "Pushing straight toward a door's hinge will open it if you push hard enough.", False, "There's no torque that way, however hard you push."),
       Ch("p6", "A screwdriver with a fat handle turns tight screws more easily. Why?", ["Your fingers push farther from the middle", "It weighs more, so it presses down harder", "It turns the screw through a bigger angle"], "The handle's radius is the arm.", ["Weight presses down. It doesn't turn.", "One turn is one turn."])],
      ("torque", "What is torque?", "Turning power: force × distance from the turning point, with the push at a right angle."),
      ("arm", "You double the length of a wrench. What happens to the force you need?", "It halves."))


def crane(C):
    p = Sc("crane", "A crane in the sky", "A tower crane with a long arm carrying a load, and a short arm with a concrete block.")
    def cr(s): s.rect("tw", 128, 70, 14, 150, "slate", r=2); s.path("jb", rr(40, 62, 280, 10, 3), "slate"); s.ground(222); s.path("tp", "M135 40L60 62M135 40L280 62", "white", line=2)
    cr(p); p.rect("cw", 44, 72, 36, 34, "sand", r=4); C_ = p.crate("ld", 250, 150, 34, color="mint"); p.path("cb", "M250 72V134", "white", line=2); p.text("t", 236, 206, "", 15, "amber")
    p.frame("A tower crane lifts a heavy load at the end of a long arm. It stands on one thin tower.")
    p.frame("Why doesn't it tip over? The secret is the ugly concrete block on the **other** side.", tx(t="why not over?"))
    b = Sc("saw", "A seesaw's rule", "A seesaw. A child of 200 newtons at 3 meters balances an adult of 600 newtons at 1 meter.")
    b.path("pv", poly((170, 176), (150, 214), (190, 214)), "white"); b.path("bm", rr(-140, -5, 280, 10, 4), "slate", x=170, y=172); b.ball("a", 50, 148, 18, "sky", "200", size=13); b.ball("c", 210, 140, 26, "sand", "600", size=15, o=0); b.ids["bm"]["rot"] = -8
    b.ids["a"]["y"] = 165; b.text("l", 110, 208, "3 m", 15, "sky"); b.text("r", 200, 208, "", 15, "sand"); b.ids["r"]["x"] = 214; b.text("t", 170, 60, "", 17, "mint"); b.text("t2", 170, 88, "", 15)
    b.frame("A child weighing 200 newtons sits 3 meters from the middle of a seesaw. Down it goes: a torque of 200 × 3 = **600**.")
    b.frame("An adult weighs 600. Sitting just **1 meter** from the middle, they make 600 × 1 = 600 the other way. It balances.", mg(show("c"), {"bm": {"rot": 0}, "a": {"y": 148}, "r": {"text": "1 m"}}, tx(t="200 × 3 = 600 × 1", t2="torque left = torque right")))
    b.frame("That's the rule for anything that mustn't tip: the torques on both sides must be **equal**. Weights don't have to be.")
    q1 = N("seesaw", "A **{=w} N** child sits **{=2*d} meters** from the middle. How far from the middle must an adult of **{=2*w} N** sit to balance?", "=d", "meters", "{=w} × {=2*d} = {=2*w*d}. And {=2*w} × {=d} is the same.", [("=4*d", "The heavier one sits closer, not farther.")], vars={"w": [200, 300, 400], "d": [1, 1.5, 2]})
    c = Sc("bal", "Balancing the crane", "The crane's load of 20,000 newtons at 30 meters is balanced by a block of 60,000 at 10.")
    cr(c); c.rect("cw", 44, 72, 36, 34, "sand", r=4); c.crate("ld", 250, 150, 34, color="mint"); c.path("cb", "M250 72V134", "white", line=2); c.text("a", 62, 128, "60,000 N", 13, "sand"); c.text("b", 250, 186, "20,000 N", 13, "mint"); c.text("t", 236, 214, "", 15, "amber")
    c.frame("Load: 20,000 newtons, 30 meters out. Torque: 600,000.")
    c.frame("Block: 60,000 newtons, 10 meters out the other way. Torque: 600,000. **Balanced**, right over the tower.", tx(t="600,000 each way"))
    c.frame("Out at the tip the same load makes more torque. So a crane can lift **less** the farther out it reaches.", {"ld": {"x": 306}, "cb": {"x": 56}, "b": {"x": 296}, "t": {"text": "too much out here", "x": 226}})
    q2 = N("reach", "A crane can lift **{=k*1000} kg** at **10 meters**. How much can it lift at **{=10*r} meters**?", "=k*1000/r", "kg", "{=r} times the arm, so 1/{=r} of the load.", vars={"k": [6, 12], "r": [2, 3, 4]})
    g = Sc("cg", "The balance point", "A tall box tilting. While the center of gravity is above its base it rocks back; past the edge it falls.")
    g.ground(210); g.path("bx", rr(0, -130, 60, 130, 6), "sand", x=140, y=208); g.ball("cg", 170, 143, 7, "coral"); g.path("ln", "M0 0V60", "coral", x=170, y=148, line=2); g.text("t", 270, 60, "", 16, "amber")
    def tip(a):
        r = math.radians(a); x, y = 200 + (-30) * math.cos(r) - (-65) * math.sin(r), 208 + (-30) * math.sin(r) + (-65) * math.cos(r)
        return {"bx": {"x": f1(200 - 60 * math.cos(r)), "y": f1(208 - 60 * math.sin(r)), "rot": a}, "cg": {"x": f1(x), "y": f1(y)}, "ln": {"x": f1(x), "y": f1(y + 6)}}
    g.frame("All of a thing's weight acts as if it sat at one point: the **center of gravity**. For a box, it's in the middle.")
    g.frame("Tilt it. While that point is still **above the base**, the weight pulls it back.", mg(tip(14), tx(t="rocks back")))
    g.frame("Tilt it more, until the point passes the edge, and the weight pulls it over.", mg(tip(34), tx(t="over it goes")))
    q3 = Ch("stable", "Which is hardest to tip over?", ["A low, wide box", "A tall, wide box", "A tall, narrow box"], "A low center of gravity and a wide base need the biggest tilt before they pass the edge.", ["Its center is high, so a smaller tilt takes it past the edge.", "The easiest of all to tip."])
    q4 = Ch("ladder", "Why must you not lean out sideways from a ladder?", ["Your balance point passes the ladder's feet", "Your weight goes up when you lean out", "The ladder gets shorter as it bends"], "Keep your belt buckle between the rails, and it can't tip sideways.", ["You weigh the same. It's where the weight acts.", "It's as long as before."])
    rule = Z("rule", "Something balances when the {{torques}} on both sides are equal. It tips when its center of {{gravity}} passes the edge of its {{base}}.", ["speeds", "height"], "Weight × distance on one side = weight × distance on the other.")
    back = Ch("answer", "What does the concrete block on a crane do?", ["Balances the torque of the load", "Makes the tower stronger in wind", "Helps the motor lift the load"], "A big weight on a short arm against a small one on a long arm.", ["Extra weight up there wouldn't help with that.", "The motor lifts the load by its cable."], label="Back to the crane", pic=pic("crane", 0), review=False)
    L(C, "crane", "Why doesn't a tower crane fall over?", 9, "🏗️", "balance torques on two sides, and say when something will tip.",
      [p, b, q1, c, q2, g, q3, q4, rule, back],
      [N("p1", "A 300 N child sits 2 meters from the middle of a seesaw. What torque is that?", 600, "N·m", "300 × 2."),
       Ch("p2", "A forklift carries a heavy pallet. Where does it need extra weight?", ["At the back", "At the front", "On the forks"], "The pallet's torque tips it forward. A heavy back end holds it down.", ["That would tip it more.", "That's where the load already is."]),
       Ch("p3", "Why do race cars sit so low?", ["A low center of gravity is hard to tip", "Low cars weigh less than tall ones do", "Being low makes the engine stronger"], "In a hard turn a tall van leans over. A race car stays flat.", ["Height and weight are separate.", "The engine doesn't care."]),
       N("p4", "A 1 meter ruler balances at its middle. A 6 N weight hangs 0.1 m from the middle. How far out must a 2 N weight hang on the other side, in meters?", 0.3, "meters", "6 × 0.1 = 0.6, and 0.6 ÷ 2 = 0.3."),
       TF("p5", "A drawer cabinet can tip if you pull out all the drawers at once.", True, "The weight moves forward past the front feet. That's why cabinets come with a wall strap."),
       Ch("p6", "You carry a heavy bucket in your right hand. Why do you lean left?", ["To bring the balance point over your feet", "To make the bucket weigh a little less", "To give your right arm a shorter reach"], "Otherwise you'd tip toward the bucket.", ["It weighs the same.", "Your arm hangs just the same."])],
      ("balance", "When does a seesaw balance?", "When weight × distance is the same on both sides."),
      ("tip", "When does a standing thing tip over?", "When its center of gravity moves past the edge of its base."))


def pulley(C):
    p = Sc("sail", "One person, one engine", "A person pulling a rope that lifts a heavy engine block through pulleys.")
    p.rect("cl", 40, 20, 260, 12, "slate", r=3); p.crate("e", 130, 170, 90, 60, "slate", "150 kg"); p.path("rp", "M112 60V120M148 60V120M148 60L240 150", "white", line=3); p.ball("p1", 130, 60, 18, "sky"); p.ball("p2", 130, 122, 18, "sky"); p.man("m", 252, 180); p.ground(202, 200, 320); p.text("t", 250, 100, "", 15, "amber")
    p.frame("A mechanic lifts a 150 kg engine out of a car alone, with one hand on a rope.")
    p.frame("The engine weighs 1,500 newtons, far more than they could pull. How does the rope help?", tx(t="1,500 N?"))
    r = Sc("one", "Ropes share the load", "One pulley on the ceiling: pull 1,200 newtons. With a second, moving pulley, two ropes hold the load, so pull 600.")
    r.rect("cl", 20, 14, 300, 10, "slate", r=3)
    r.path("r1", "M92 60V170M56 60V150", "white", line=3); r.ball("a", 74, 56, 18, "sky"); r.crate("la", 56, 172, 60, 44, "sand", "1,200 N", size=13); r.arrow("fa", 92, 170, 0, 40, "mint"); r.text("ta", 92, 236, "pull 1,200", 15, "mint")
    r.path("r2", "M196 24V130M232 60V130M268 60V170", "white", line=3, o=0); r.ball("b", 250, 56, 18, "sky", o=0); r.ball("c", 214, 130, 18, "sky", o=0); r.crate("lb", 214, 186, 60, 44, "sand", "1,200 N", size=13, o=0); r.path("hk", "M214 148V166", "white", line=3, o=0); r.arrow("fb", 268, 170, 0, 40, "mint", o=0); r.text("tb", 276, 236, "pull 600", 15, "mint", o=0)
    r.frame("One wheel on the ceiling only turns the rope around. You still pull with the full 1,200 newtons, but **down**, which is easier.")
    r.frame("Add a second pulley that moves **with the load**. Now two stretches of rope hold it up, and each carries half: 600. You pull on one of them.", show("r2", "b", "c", "lb", "lbt", "hk", "fb", "tb"))
    q1 = N("two", "**Two** stretches of rope hold up a **{=w} N** load. How hard do you pull, without friction?", "=w/2", "newtons", "They share it: {=w} ÷ 2 = {=w/2}.", vars={"w": [400, 1000, 1600]})
    c = Sc("catch", "What it costs", "To lift the load 1 meter, both ropes must shorten by a meter, so you pull 2 meters.")
    c.path("ru", "M60 210V80M54 210H66M54 145H66M54 80H66", "white", line=2); c.crate("l", 130, 188, 60, 44, "sand", "1,200 N", size=13); c.text("lm", 36, 150, "1 m", 15); c.arrow("f", 250, 60, 0, 60, "mint"); c.text("ft", 262, 96, "", 16, "mint", anchor="start"); c.text("w1", 170, 240, "", 16, "amber")
    c.frame("Half the force sounds free. Lift the load 1 meter, and watch your hand.")
    c.frame("Both ropes have to get 1 meter shorter, so you pull in **2 meters** of rope.", {"l": {"y": 123}, "lt": {"y": 128}, "lm": {"y": 180}, "f": {"s": 2}, "ft": {"text": "2 m"}})
    c.frame("600 N × 2 m = 1,200 N × 1 m. **Same work.** You swap strength for rope, as with the ramp.", tx(w1="600 × 2 = 1,200 × 1"))
    q2 = N("rope", "Four stretches of rope hold a load. You lift it **{=h} meters**. How many meters of rope do you pull in?", "=4*h", "meters", "Each of the 4 stretches gets {=h} m shorter: 4 × {=h} = {=4*h}.", vars={"h": [2, 3, 5]})
    m = Sc("ma", "Counting ropes", "Load 1,500 newtons. With 1 rope 1,500, 2 ropes 750, 5 ropes 300.")
    for i, (n, f) in enumerate([(1, "1,500 N"), (2, "750 N"), (5, "300 N")]):
        x = 66 + 104 * i; m.path("r%d" % i, "".join("M{} 40V120".format(f1(x + 11 * (k - (n - 1) / 2))) for k in range(n)), "white", line=3, o=0 if i else None); m.crate("l%d" % i, x, 142, 70, 44, "slate", o=0 if i else None); m.text("n%d" % i, x, 192, "%d rope%s" % (n, "" if n == 1 else "s"), 15, o=0 if i else None); m.text("f%d" % i, x, 218, f, 17, "mint", o=0 if i else None)
    m.rect("cl", 20, 30, 300, 10, "slate", r=3)
    m.frame("So you can choose how strong to be. Just count the ropes holding the load.")
    m.frame("With 5, the mechanic's 1,500-newton engine needs only 300 newtons, a pull most adults can manage.", show("r1", "l1", "n1", "f1", "r2", "l2", "n2", "f2"))
    m.frame("How many times a machine multiplies your force is its **mechanical advantage**. Here it's 5.")
    q3 = N("ma-q", "A hoist has a mechanical advantage of **{=n}**. What load can a **{=f} N** pull hold up?", "=n*f", "newtons", "{=n} × {=f} = {=n*f} N.", vars={"n": [3, 4, 6], "f": [100, 200, 300]})
    q4 = Ch("why-not", "Why not use a hoist with 100 ropes?", ["You'd pull in 100 meters for each meter up", "The load would become 100 times as heavy", "It would create energy, which can't be done"], "And every pulley adds friction, so past a point it's not worth it.", ["The load never changes.", "The work stays the same, so no rule is broken. It's just slow."])
    rule = Z("rule", "The more stretches of {{rope}} hold a load, the {{less}} you pull, and the {{farther}} you pull it.", ["more", "faster"], "Force goes down, distance goes up, work stays the same.")
    back = Ch("answer", "How does the mechanic lift a 1,500 N engine by hand?", ["Several ropes share its weight", "The pulleys make it weigh less", "The pulleys add energy of their own"], "Five stretches carry 300 newtons each, and they pull on just one.", ["It weighs the same. The ceiling now carries it all.", "Every joule still comes from the mechanic."], label="Back to the garage", review=False)
    L(C, "pulley", "How can one person lift an engine?", 8, "🪝", "count the ropes in a hoist to find the pull you need, and say what it costs.",
      [p, r, q1, c, q2, m, q3, q4, rule, back],
      [N("p1", "Three stretches of rope hold a 900 N load. How hard do you pull?", 300, "newtons", "900 ÷ 3."),
       Ch("p2", "A flagpole has one pulley at the top. What does it do for you?", ["Lets you pull down to lift the flag", "Halves the pull needed for the flag", "Makes the flag rise twice as fast"], "It only turns the rope around.", ["One rope holds the flag, so no halving.", "Rope in equals flag up."]),
       Ch("p3", "A lever lifts a rock with a fifth of the force. Your hand moves…", ["five times as far as the rock", "a fifth as far as the rock", "exactly as far as the rock"], "Same deal: less force, more distance.", ["That would be less force **and** less distance: free energy.", "Then the force would be the same."]),
       N("p4", "You pull 6 meters of rope to raise a load 2 meters. How many ropes hold it?", 3, "ropes", "6 ÷ 2 = 3."),
       TF("p5", "A pulley system reduces the work needed to lift something.", False, "It cuts the force and lengthens the pull. The work is the same, plus a bit for friction."),
       Ch("p6", "Which of these also trades distance for force?", ["A car jack", "A flashlight", "A mirror"], "Many strokes of the handle raise the car an inch.", ["It turns electricity into light.", "It just turns light around."])],
      ("pulley", "How do you find the pull needed for a hoist?", "Load ÷ the number of rope stretches holding it (plus some for friction)."),
      ("machine-deal", "What does every simple machine trade?", "Less force for more distance. The work stays the same."))


def bike(C):
    p = Sc("hill", "Which gear?", "A cyclist at the bottom of a steep hill.")
    p.path("h", poly((14, 214), (326, 214), (326, 90), (180, 200)), "slate"); W = p.wheel("w1", 60, 192, 20); p.wheel("w2", 120, 192, 20); p.path("fr", "M60 192L84 158H110L120 192M84 158L96 192H60M96 192L110 158", "mint", line=4); p.path("rd", circ(98, 118, 9) + rr(82, 128, 24, 30, 9), "sand"); p.text("t", 170, 40, "low gear or high gear?", 16, "amber")
    p.frame("A steep hill ahead. You click the shifter until pedaling feels easy, almost too easy.")
    p.frame("Why does a different gear make the same hill feel lighter?")
    g = Sc("mesh", "Teeth have to match", "A small gear with 10 teeth turning a big one with 20. The small one turns twice for each turn of the big one.")
    g.gearw("a", 100, 130, 36, 10, "mint"); g.gearw("b", 216, 130, 76, 20, "sky"); g.ids["b"]["rot"] = 9; g.path("ma", "M0 -22V-32", "ink", x=100, y=130, line=4); g.ids["ma"]["color"] = "ink"; g.path("mb", "M0 -52V-70", "ink", x=216, y=130, line=4); g.text("ta", 100, 226, "10 teeth", 15, "mint"); g.text("tb", 216, 244, "20 teeth", 15, "sky"); g.text("t", 92, 36, "", 16, "amber")
    g.frame("Two gears whose teeth fit together. For every tooth that passes on one, one passes on the other.")
    g.frame("Turn the small one once: 10 teeth go by. The big one has 20, so it turns just **half** a turn.", mg({"a": {"rot": 360}, "ma": {"rot": 360}, "b": {"rot": -171}, "mb": {"rot": -180}}, tx(t="1 turn → ½ turn")))
    g.frame("Slower, but not weaker. The big gear's teeth are pushed at a **longer arm**, so its torque is **double**.", tx(t="half speed, 2× torque"))
    q1 = N("turns", "A gear with **{=t} teeth** drives one with **{=t*k} teeth**. The first turns **{=k*n} times**. How many times does the second turn?", "=n", "turns", "It has {=k} times the teeth, so it turns 1/{=k} as often: {=k*n} ÷ {=k} = {=n}.", [("=k*k*n", "The bigger gear turns slower, not faster.")], vars={"t": [10, 12, 20], "k": [2, 3, 4], "n": [2, 5, 10]})
    q2 = N("tq", "The small gear carries **{=q} N·m** and drives a gear with **3 times** the teeth. What torque does the big one deliver?", "=3*q", "N·m", "A third of the speed, 3 times the torque: {=3*q}.", vars={"q": [10, 20, 50]})
    b = Sc("chain", "On a bike", "A chain joins the front ring to a rear sprocket. With a small rear sprocket each pedal turn moves the wheel 4 turns; with a big one, 1 turn.")
    def ch(s, id, r, o=None): s.path(id, "M96 {}L250 {}M96 {}L250 {}".format(130 - 45, 130 - r - 3, 130 + 45, 130 + r + 3), "white", line=3, o=o)
    b.gearw("f", 96, 130, 40, 24, "mint"); b.gearw("s", 250, 130, 8, 8, "sky"); b.gearw("l", 250, 130, 40, 24, "sky", o=0); ch(b, "c1", 11); ch(b, "c2", 45, 0); b.text("ft", 96, 206, "pedals", 15, "mint"); b.text("st", 250, 206, "back wheel", 15, "sky"); b.text("t", 170, 40, "high gear: 1 turn → 4 turns", 16, "amber")
    b.ids["f"]["s"] = 1
    b.frame("On a bike a chain joins the gears. **High gear**: a small sprocket at the back. One turn of the pedals spins the wheel about 4 times. Fast, but hard to push.")
    b.frame("**Low gear**: a big sprocket at the back. One turn of the pedals, one turn of the wheel. Four times the torque at the wheel.", mg(hide("s", "sh", "c1"), show("l", "lh", "c2"), tx(t="low gear: 1 turn → 1 turn")))
    q3 = Ch("start", "Your car is stopped at a light. Why does it start in first gear?", ["Low gear gives the wheels the most torque", "Low gear spins the wheels the fastest", "Low gear burns the least amount of gas"], "Getting going needs push. Speed comes later, in the higher gears.", ["It spins them slowest.", "It uses plenty. It's about push."])
    q4 = Ch("trade2", "In low gear you climb the hill with less force on the pedals. What do you pay?", ["More turns of the pedals", "More energy per meter up", "More weight on the wheels"], "Same work, spread over more pedaling.", ["The climb takes the same energy.", "Your weight hasn't changed."])
    d = Sc("train", "Gears in a row", "Three pairs of gears, each one to ten, turn a fast weak motor into a slow strong one: a thousand to one.")
    for i in range(3):
        d.gearw("s%d" % i, 40 + 96 * i, 130, 10, 8, "mint"); d.gearw("l%d" % i, 82 + 96 * i, 130, 27, 18, "sky"); d.text("x%d" % i, 62 + 96 * i, 196, "÷ 10", 15, o=0 if i else None)
    d.text("t", 170, 50, "motor: 3,000 turns a minute", 16, "amber"); d.text("u", 170, 232, "", 16, "mint")
    d.frame("A small electric motor spins fast but weakly. One pair of gears can slow it 10 times, for 10 times the torque.", tx(u="300 a minute, 10 × the torque"))
    d.frame("Put three pairs in a row and they multiply: 10 × 10 × 10 = **1,000**. A toy-sized motor can now lift a garage door.", mg(show("x1", "x2"), tx(u="3 a minute, 1,000 × the torque")))
    q5 = N("train-q", "Two gear pairs in a row slow things down **{=a} times** and **{=b} times**. How many times slower is the last gear than the first?", "=a*b", "times", "Ratios multiply: {=a} × {=b} = {=a*b}.", [("=a+b", "Each pair slows what the one before gives it, so multiply.")], vars={"a": [3, 4, 5], "b": [2, 10]})
    rule = Z("rule", "A gear with twice the teeth turns {{half}} as fast with {{twice}} the torque. Pairs in a row {{multiply}}.", ["add", "equal"], "Speed traded for torque. The power stays the same, less friction.")
    back = Ch("answer", "Why does low gear make the hill feel lighter?", ["Each pedal turn carries you a shorter way", "The bike weighs less in a low gear", "The gears add some energy of their own"], "Less distance per turn, so less force per push.", ["Nothing about its weight changes.", "All the energy comes from your legs."], label="Back to the hill", review=False)
    L(C, "bike", "What do bike gears really do?", 9, "🚲", "work out how gears trade speed for torque, one pair or several.",
      [p, g, q1, q2, b, q3, q4, d, q5, rule, back],
      [N("p1", "A 12-tooth gear drives a 48-tooth gear. How many turns of the small one give one turn of the big one?", 4, "turns", "48 ÷ 12 = 4."),
       Ch("p2", "An electric screwdriver turns slowly but powerfully. Inside there's…", ["a fast motor and gears to slow it", "a slow motor and a heavy battery", "a fast motor and a strong spring"], "Small motors like to spin fast. Gears swap that for torque.", ["A slow, strong motor would be big and heavy.", "A spring would soon run down."]),
       TF("p3", "Gears can give you more torque and more speed at the same time.", False, "That would be more power from nowhere."),
       Ch("p4", "On a flat road with a tailwind, you want…", ["a high gear", "a low gear", "no gear at all"], "Little push is needed, so trade it for speed.", ["Your legs would spin wildly.", "Without gears you'd still have one: whatever it's fixed at."]),
       N("p5", "A clock's second hand turns 60 times as fast as the minute hand. Two gear pairs do it. One is 6 to 1. What's the other?", 10, "to 1", "6 × 10 = 60."),
       Ch("p6", "Two gears touch. One turns clockwise. The other turns…", ["counterclockwise", "clockwise too", "whichever way it likes"], "Where they meet, the teeth move the same way, so the wheels turn opposite ways.", ["Three in a row would bring it back to clockwise.", "The teeth force it."])],
      ("gears", "A small gear drives one with 3 times as many teeth. What happens?", "The big one turns a third as fast with 3 times the torque."),
      ("low-gear", "What does a low gear trade?", "Speed for torque: more turns of the pedals or engine, and more push at the wheels."))


def skater(C):
    p = Sc("spin", "Arms in", "A skater spinning slowly with arms out, then fast with arms in.")
    def sk(s, id, wide, o=None): s.path(id, circ(0, -44, 10) + rr(-10, -32, 20, 40, 8) + rr(-6, 0, 12, 50, 5) + (rr(-62, -28, 124, 9, 4) if wide else ""), "sand", x=170, y=130, o=o)
    sk(p, "a", True); sk(p, "b", False, 0); p.path("t1", turn(170, 70, 34, -60, 40), "amber", line=3); p.path("t2", turn(170, 70, 34, -150, 140), "amber", line=4, o=0); p.ground(184, 60, 280, color="sky"); p.text("t", 170, 230, "2 turns a second", 17)
    p.frame("A skater spins with arms stretched out, about 2 turns a second.")
    p.frame("They pull their arms in, and whirl around at 6. Nobody pushed them. Where does the extra speed come from?", mg(hide("a", "t1"), show("b", "t2"), tx(t="6 turns a second")))
    i = Sc("inertia", "Harder to spin when it's spread out", "Two identical weights on a stick, near the middle and then at the ends.")
    i.path("st", rr(-120, -4, 240, 8, 4), "white", x=170, y=120); i.ball("a", 140, 120, 16, "sand"); i.ball("b", 200, 120, 16, "sand"); i.path("tr", turn(170, 120, 60, 200, 330), "amber", line=3); i.text("t", 170, 220, "easy to spin", 17, "mint")
    i.frame("Twirl a stick with two weights near your hand. Easy.")
    i.frame("Slide the same weights out to the ends, and it's stubborn: hard to start, hard to stop. The mass is the same, just **farther out**.", mg({"a": {"x": 62}, "b": {"x": 278}, "t": {"text": "4 times the distance, 16 times as stubborn"}, "tr": {"o": .35}}), ask="Why does distance matter so much?", more="Mass farther out has to travel farther on each turn, so it moves faster. And it's harder to push from the middle. The effect grows with the distance squared.")
    i.frame("That stubbornness is the **moment of inertia**. For turning, it plays the part mass plays for moving.", tx(t="moment of inertia"))
    q1 = Ch("tightrope", "Why does a tightrope walker carry a long pole?", ["It makes them slow to tip over", "It makes them lighter on the rope", "It holds them up against the air"], "Mass far out is stubborn about turning. That gives time to correct a wobble.", ["The pole adds weight.", "Air has almost nothing to do with it."])
    q2 = Ch("race", "A solid ball and a hollow ring roll down a ramp together. Which wins?", ["The solid ball", "The hollow ring", "They always tie"], "The ring's mass is all at the rim, so more energy goes into spinning it and less into moving along.", ["It's the most stubborn about spinning.", "Sliding blocks would tie. Rolling things don't."])
    l = Sc("ang", "Nothing pushes, so something stays", "Bars: arms out, big inertia and slow. Arms in, a third of the inertia and three times the speed. The product stays the same.")
    l.text("h1", 124, 56, "how spread out", 15, "sky"); l.text("h2", 252, 56, "spin", 15, "amber")
    l.text("a", 20, 100, "arms out", 15, anchor="start"); l.dots("a1", [[100 + 18 * k, 95] for k in range(3)], 3, 7, "sky"); l.dots("a2", [[226 + 18 * k, 95] for k in range(3)], 1, 7, "amber"); l.text("a3", 306, 100, "= 3", 16, "mint", o=0)
    l.text("b", 20, 150, "arms in", 15, anchor="start", o=0); l.dots("b1", [[100 + 18 * k, 145] for k in range(3)], 1, 7, "sky", o=0); l.dots("b2", [[226 + 18 * k, 145] for k in range(3)], 3, 7, "amber", o=0); l.text("b3", 306, 150, "= 3", 16, "mint", o=0); l.text("t", 170, 214, "", 16)
    l.frame("Spin has its own kind of momentum: **moment of inertia × spin speed**. It's called **angular momentum**.", show("a3"))
    l.frame("With no twist from outside it can't change. Pull the arms in, inertia drops to a third, so the spin must **triple**.", show("b", "b1", "b2", "b3"))
    l.frame("Is that free energy? No. Pulling your arms in takes real work, and that work becomes the extra spin.", tx(t="3 × 1 = 1 × 3"))
    q3 = N("spin-q", "A diver turns once a second stretched out. Tucked, their moment of inertia is **1/{=k}** of that. How many turns a second now?", "=k", "turns", "Inertia ÷ {=k} means spin × {=k}.", vars={"k": [2, 3, 4]})
    q4 = Ch("land", "How does the skater slow down to stop the spin?", ["By stretching their arms out again", "By pulling their arms in tighter", "By standing up on their toes"], "More spread, less spin. Then a skate edge does the rest.", ["That speeds it up.", "That makes them narrower, if anything."])
    f = Sc("fly", "Spinning things stay put", "A spinning bicycle wheel stays upright. A flywheel stores energy.")
    f.wheel("w", 90, 120, 48, "slate", 8); f.path("t", turn(90, 120, 62, -50, 50), "amber", line=3); f.text("a", 90, 210, "keeps its direction", 14); f.path("fw", rr(214, 80, 90, 80, 8), "sky", o=0); f.path("ax", "M259 50V190", "white", line=5, o=0); f.path("t2", "M222 66Q259 48 296 66M286 56L296 66L282 70", "amber", line=3, o=0); f.text("b", 259, 210, "stores energy", 14, o=0)
    f.frame("Angular momentum has a direction too, along the axle, and it resists being turned. Spinning wheels, tops and thrown footballs hold their aim.")
    f.frame("A heavy spinning wheel, a **flywheel**, also stores energy. Engines use one to run smoothly between the bangs of the cylinders.", show("fw", "ax", "t2", "b"))
    q5 = Ch("football", "Why does a quarterback put a spin on the ball?", ["So it keeps pointing the same way", "So it weighs less through the air", "So gravity pulls on it more slowly"], "A spiral holds its nose forward and cuts cleanly through the air.", ["Its weight is the same.", "Gravity doesn't notice spin."])
    rule = Z("rule", "Mass {{farther}} from the middle is harder to spin. With no outside twist, pulling it in makes the spin {{faster}}.", ["closer", "slower"], "Inertia × spin stays the same: angular momentum.")
    back = Ch("answer", "Where does the skater's extra spin come from?", ["From the work of pulling the arms in", "From the ice pushing on the skates", "From the air closing in behind them"], "Same angular momentum, packed in tighter. And the arms' work pays for the energy.", ["Ice barely pushes. That's why the spin lasts.", "Air only slows them down."], label="Back to the ice", review=False)
    L(C, "skater", "Why do skaters spin faster with their arms in?", 9, "⛸️", "say why mass far from the middle is hard to spin, and what stays the same when a spinner changes shape.",
      [p, i, q1, q2, l, q3, q4, f, q5, rule, back],
      [Ch("p1", "Where would you put the mass in a flywheel to store the most energy?", ["Out at the rim", "At the center", "Spread evenly"], "Farther out moves faster and is harder to stop.", ["There it hardly moves.", "Better than the center, but the rim beats it."]),
       TF("p2", "A cat falling upside down can turn over without pushing on anything.", True, "It twists its front and back halves in turn, pulling legs in and stretching them out."),
       Ch("p3", "Choking up on a baseball bat (gripping higher) makes it easier to swing because…", ["the mass is closer to your hands", "the bat weighs less that way", "your hands get a longer arm"], "Smaller moment of inertia, quicker swing.", ["Same bat, same weight.", "The bat sticking out is shorter."]),
       N("p4", "An office chair spins at 1 turn a second with you holding weights out. Pulling them in halves the inertia. How many turns a second?", 2, "turns", "Half the inertia, twice the spin."),
       Ch("p5", "A bike is easy to balance while rolling, mostly because…", ["you steer it back under yourself", "the wheels get lighter with speed", "gravity is weaker when moving"], "Tiny steering corrections do most of it. The spinning wheels help a little.", ["Wheels keep their weight.", "Gravity doesn't change with speed."]),
       Ch("p6", "Helicopters have a small tail rotor. Without it…", ["the body would spin the other way", "the main rotor would stop turning", "the helicopter would weigh too much"], "Twist the rotor one way, and the body gets twisted the other way. Newton's third law, for turning.", ["The engine would keep turning it.", "Leaving it off would make it lighter."])],
      ("moi", "What is the moment of inertia?", "How hard something is to start or stop spinning. It grows with mass, and even more with distance from the axis."),
      ("angmom", "Why does a skater speed up when pulling the arms in?", "Angular momentum (inertia × spin) stays the same. Less inertia means more spin."))


def orbit(C):
    p = Sc("iss", "250 miles up", "The space station circling the Earth.")
    p.path("e", circ(170, 150, 74), "deep"); p.path("o", circ(170, 150, 96), "white", line=1.5, o=.5); p.path("s", rr(-7, -5, 14, 10, 2) + rr(-24, -3, 14, 6, 1) + rr(10, -3, 14, 6, 1), "white", x=170, y=54); p.text("t", 170, 154, "Earth", 16)
    p.frame("The space station flies 250 miles up. Gravity there is still about 90% as strong as here.")
    p.frame("It has flown since 1998, with only small nudges from its engines. So why doesn't it fall down?", {"s": {"x": 266, "y": 150, "rot": 90}})
    n = Sc("cannon", "Newton's cannon", "A cannon on a very high mountain. A slow ball lands nearby, a faster one lands farther, and a very fast one goes all the way around.")
    R = 90; cx, cy = 170, 190
    n.path("e", circ(cx, cy, R), "deep"); n.path("m", poly((156, 104), (170, 74), (184, 104)), "slate"); n.path("a", "M170 74Q206 76 222 116", "sand", line=3, o=0); n.path("b", "M170 74Q262 82 259 176", "sand", line=3, o=0); n.path("c", circ(cx, cy, 116), "mint", line=3, o=0); n.ball("k", 170, 74, 6, "white"); n.text("t", 60, 36, "", 16, "amber")
    n.d["h"] = 320
    n.frame("Newton imagined a cannon on a mountain so high that there's no air. Fire it gently, and the ball curves down and lands.", mg(show("a"), {"k": {"x": 222, "y": 116}}, tx(t="slow")))
    n.frame("Fire faster and it lands farther away. And notice: the ground **curves away** beneath it.", mg(show("b"), {"k": {"x": 259, "y": 176}}, tx(t="faster")))
    n.frame("Fire fast enough, and the ground curves away just as fast as the ball falls. It keeps falling, and never lands. That's an **orbit**.", mg(show("c"), {"k": {"x": 286, "y": 190}}, tx(t="17,500 mph")))
    q1 = Ch("falling", "Is the space station falling?", ["Yes, all the time, around the Earth", "No, its engines are holding it up", "No, gravity doesn't reach up there"], "Falling and missing. That's also why everyone inside floats.", ["The engines are off nearly all the time.", "It's 90% as strong. Without it the station would fly off straight."], pic=pic("iss", 1))
    q2 = Ch("stop", "What would happen if the station suddenly stopped moving sideways?", ["It would drop straight to Earth", "It would hang there in place", "It would drift off into space"], "Sideways speed is what keeps it missing the ground.", ["Gravity would still pull.", "Nothing pushes it away from Earth."])
    g = Sc("inv", "How gravity fades", "Gravity at 1 Earth radius from the center is 10, at 2 it is 2.5, at 3 about 1.1.")
    X, Y = g.axes("a", (0, 4), (0, 10), (0, 1, 2, 3, 4), (0, 5, 10), xname="distance from Earth's center, in Earth radii", yname="pull on 1 kg, in N")
    g.path("cv", curve(X, Y, lambda x: 10 / x ** 2, 1, 4, 40), "mint", line=4, o=0); g.ball("p1", X(1), Y(10), 6, "amber"); g.ball("p2", X(2), Y(2.5), 6, "amber", o=0); g.ball("p3", X(3), Y(10 / 9), 6, "amber", o=0); g.text("n1", X(1) + 10, Y(10) + 16, "surface: 10", 14, "amber", anchor="start"); g.text("n2", X(2) + 8, Y(2.5) - 10, "2.5", 14, "amber", anchor="start", o=0); g.text("n3", X(3) + 4, Y(1.1) - 12, "1.1", 14, "amber", anchor="start", o=0)
    g.frame("Gravity reaches out forever, but it fades. At the surface, one Earth radius (about 4,000 miles) from the center, it pulls with 10 newtons per kilogram.")
    g.frame("**Twice** as far from the center: a **quarter**, 2.5. Three times as far: a ninth.", show("p2", "n2", "p3", "n3"))
    g.frame("So the pull goes down with the distance **squared**. The station is only 250 miles above 4,000, so it hardly notices.", show("cv"), ask="Why squared?", more="Think of paint sprayed from a can. Twice as far away it covers 2 × 2 = 4 times the area, so it's a quarter as thick. Gravity, light and sound all spread this way.")
    q3 = N("inv-q", "At Earth's surface you weigh **{=w} N**. What would you weigh **{=k} times** as far from Earth's center?", "=w/(k*k)", "newtons", "{=k} × {=k} = {=k*k} times weaker: {=w} ÷ {=k*k} = {=w/(k*k)}.", [("=w/k", "Gravity fades with the distance squared.")], vars={"w": [720, 3600], "k": [2, 3]})
    h = Sc("high", "Higher is slower", "Three orbits: the station takes 90 minutes, GPS 12 hours, TV satellites 24 hours.")
    h.path("e", circ(170, 130, 26), "deep"); 
    for i, (r, n_, c) in enumerate([(33, "station: 90 minutes", "sand"), (68, "GPS: 12 hours", "sky"), (100, "TV dish satellites: 24 hours", "mint")]): h.path("o%d" % i, circ(170, 130, r), c, line=2.5, o=0 if i else None); h.ball("s%d" % i, 170 + r, 130, 5, c, o=0 if i else None)
    h.text("t", 170, 252, "station: 90 minutes a lap", 15, "sand")
    h.frame("Close to Earth the pull is strong, so you must fly fast to keep missing. The station laps the planet in **90 minutes**.")
    h.frame("Farther out the pull is weaker, so the right speed is slower, and the loop is longer. GPS satellites take 12 hours.", mg(show("o1", "s1"), tx(t="GPS: 12 hours a lap")))
    h.frame("At 22,000 miles up a lap takes exactly **a day**. The satellite keeps pace with the turning Earth and seems to hang still. That's where TV dishes point.", mg(show("o2", "s2"), tx(t="TV satellites: 24 hours a lap")))
    q4 = Ch("dish", "Why can a satellite dish be bolted in place and still work?", ["Its satellite circles once a day, like Earth", "Its satellite stands still, out of gravity's reach", "Its satellite follows the dish's signal around"], "Both turn once a day, so the direction never changes.", ["If it stood still, it would fall.", "Satellites can't steer after each dish."])
    rule = Z("rule", "An orbit is falling while moving {{sideways}} fast enough to keep missing. Twice as far from the center, gravity is a {{quarter}} as strong.", ["upward", "half"], "Falling around, not falling down.")
    back = Ch("answer", "So why doesn't the space station fall down?", ["It falls, but keeps missing the Earth", "It's too high up for gravity to work", "It's too light for gravity to pull down"], "17,500 miles per hour sideways: it falls around the curve.", ["90% as strong up there.", "It has the mass of a loaded jumbo jet."], label="Back to the station", review=False)
    L(C, "orbit", "Why doesn't the space station fall down?", 9, "🛰️", "explain an orbit as falling and missing, and say how gravity fades with distance.",
      [p, n, q1, q2, g, q3, h, q4, rule, back],
      [Ch("p1", "What keeps the Moon from flying off into space?", ["Earth's gravity bends its path", "Its own weight holds it down", "The Sun pushes it back again"], "And its sideways speed keeps it from falling in.", ["Weight is gravity's pull. There's no “down” holding it.", "The Sun pulls. It doesn't push."]),
       N("p2", "A probe feels 400 N of gravity. It moves to twice the distance. How many newtons now?", 100, "newtons", "A quarter."),
       TF("p3", "A rocket only has to go up to get into orbit.", False, "Straight up, it comes straight back. Most of the fuel goes into sideways speed."),
       Ch("p4", "A lamp lights a page. Move it 3 times as far away, and the page gets…", ["a ninth of the light", "a third of the light", "a sixth of the light"], "The same spreading rule: 3 × 3 = 9.", ["The light spreads in two directions.", "Multiply 3 by 3, don't double it."]),
       Ch("p5", "The station needs a small push every month or so because…", ["a trace of air slows it down", "its gravity slowly runs out", "the Sun's light pulls it down"], "Even 250 miles up there's a little air, enough to drag it lower.", ["Gravity doesn't run out.", "Sunlight has almost no effect on it."]),
       Ch("p6", "Which satellite moves faster?", ["One close to the Earth", "One far from the Earth", "They all move alike"], "Stronger pull, faster fall, so it needs more speed to keep missing.", ["Far ones take their time.", "Each height has its own speed."])],
      ("orbit", "What is an orbit?", "Falling toward something while moving sideways so fast that you keep missing it."),
      ("inverse-square", "You move three times as far from a planet's center. What happens to its pull?", "It's a ninth as strong. Gravity fades with the distance squared."))


def machines_mix(C):
    p = Sc("shop", "The old barn door", "A barn with a heavy beam to lift and a ladder against it.")
    p.ground(214); p.thing("b", HOUSE, 220, 212, "coral", scale=2.1); p.crate("bm", 80, 196, 110, 18, "sand"); p.path("ld", "M96 212L150 96M112 212L166 96" + "".join("M{} {}H{}".format(f1(102 + 9.3 * k), 198 - 20 * k, f1(118 + 9.3 * k)) for k in range(5)), "white", line=3); p.text("t", 170, 244, "beam: 120 kg", 15)
    p.frame("You're helping fix up an old barn. The new beam weighs 1,200 newtons, and there's no crane.")
    steps = [p, N("m1", "You rig a hoist with 4 stretches of rope. How hard must you pull to lift the 1,200 N beam, without friction?", 300, "newtons", "1,200 ÷ 4 = 300."),
             N("m2", "The beam goes up 3 meters. With 4 ropes, how many meters of rope do you pull in?", 12, "meters", "4 × 3 = 12.", [(3, "Each of the 4 stretches has to get 3 meters shorter.")]),
             N("m3", "A hinge bolt needs 60 N·m. Your wrench is 0.3 meters long. How hard do you push?", 200, "newtons", "60 ÷ 0.3 = 200."),
             Ch("m4", "The beam rests across a sawhorse, off center. Where should you hang your toolbox to balance it?", ["On the short side", "On the long side", "Right over the sawhorse"], "The long side already makes more torque, so the extra weight has to go on the other side.", ["That tips it over at once.", "Weight over the turning point makes no torque at all."]),
             Ch("m5", "Your cordless drill has a “1” and a “2” setting. For driving big screws you choose 1: slow. Why?", ["It gives more torque", "It gives more speed", "It uses more teeth"], "Gears trade speed for torque.", ["Speed is for drilling small holes.", "What matters is the ratio of the teeth."]),
             Ch("m6", "The barn door swings shut in the wind. Where is it easiest to hold it open?", ["At the edge far from the hinges", "Right beside the hinges", "Halfway between the two"], "Longest arm, smallest force.", ["That's where it's hardest.", "Better than the hinge, but the edge is best."])]
    for q in steps:
        if q is not p and q["id"] in ("m4", "m5"): q["review"] = False
    L(C, "machines-mix", "Fixing up the old barn", 7, "🏚️", "A mixed review. After this you can use torque, balance, pulleys and gears together on one job.", steps,
      [N("p1", "A 400 N push at the end of a 0.5 m crowbar: what's the torque?", 200, "N·m", "400 × 0.5."),
       N("p2", "A 500 N person sits 2 m from the middle of a seesaw. How far out must a 1,000 N pair sit?", 1, "meters", "500 × 2 = 1,000 × 1."),
       Ch("p3", "A 10-tooth gear drives a 50-tooth gear. The big one has…", ["5 times the torque, a fifth of the speed", "5 times the speed, a fifth of the torque", "5 times the torque, and the same speed"], "Bigger gear: slower and stronger.", ["Backward. The big gear is slower.", "That would be free power."]),
       Ch("p4", "A figure skater wants to spin faster. They should…", ["pull arms and legs in", "stretch arms and legs out", "bend down toward the ice"], "Less spread, more spin.", ["That slows the spin.", "Bending spreads them out."]),
       TF("p5", "A satellite in orbit needs its engine running all the time.", False, "It coasts. Falling and missing takes no fuel."),
       N("p6", "A machine lets you lift 900 N with a 100 N pull. What's its mechanical advantage?", 9, "times", "900 ÷ 100.")],
      ("low-cg", "What makes something hard to tip over?", "A low center of gravity and a wide base."))


def build(C):
    C.unit("machines", "Machines", "Levers, cranes, hoists, gears and spinning things: how small forces do big jobs.")
    for f in (wrench, crane, pulley, bike, skater, orbit, machines_mix): f(C)
