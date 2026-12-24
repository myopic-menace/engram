"""Unit 2 · Forces: inertia, F = ma, weight, support, friction, reaction, drag, circles."""
from phys import *


def seatbelt(C):
    p = Sc("bus", "The bus brakes", "A person standing in a bus. The bus brakes and the person keeps going forward.")
    p.path("b", rr(20, 50, 300, 140, 18), "slate", o=.45); p.path("wh", circ(80, 196, 16) + circ(260, 196, 16), "slate"); M = p.man("m", 120, 162); p.arrow("v", 150, 86, 90, 0, "amber"); p.text("t", 170, 238, "Steady speed", 16)
    p.frame("You're standing on a bus rolling along smoothly. It feels just like standing still.")
    p.frame("The driver brakes, and you lurch **forward**. Nothing pushed you. So what happened?", mg(M.at(230, rot=14), hide("v"), tx(t="Brakes!")))
    i = Sc("ice", "Left alone, things keep going", "A hockey puck sliding over floor, ice and an air table, going farther each time.")
    for k, (y, n, x) in enumerate([(64, "carpet", 110), (134, "ice", 220), (204, "no rubbing at all", 300)]):
        i.path("s%d" % k, "M50 {}H326".format(y + 12), ["sand", "sky", "white"][k], line=4, o=None if k == 0 else 0); i.crate("p%d" % k, 60, y, 34, 16, "mint", o=None if k == 0 else 0); i.text("n%d" % k, 60, y + 34, n, 14, anchor="start", o=None if k == 0 else 0)
    i.frame("Slide a puck over carpet and it stops quickly. Easy to think that stopping is just what things do.", {"p0": {"x": 110}})
    i.frame("On ice it goes much farther. The puck hasn't changed. There's just less rubbing against it.", mg(show("s1", "p1", "n1"), {"p1": {"x": 220}}))
    i.frame("Take away **all** the rubbing and it would never stop. Things don't need a push to keep moving. They need a push to change.", mg(show("s2", "p2", "n2"), {"p2": {"x": 300}}))
    q1 = Ch("space", "Far out in space, an astronaut lets go of a wrench that was drifting at 2 m/s. What does it do?", ["Drifts on at 2 m/s", "Slows and stops", "Speeds up slowly"], "Nothing touches it out there, so nothing changes its motion.", ["Something would have to rub or push against it.", "That would need a steady push."], pic=pic("ice", 2, mg(hide("s0", "p0", "n0", "s1", "p1", "n1"), {"p2": {"x": 60}})), after={"p2": {"x": 300}})
    n = Sc("net", "Forces that cancel", "A crate pulled left with 50 newtons and right with 50. Then the right pull grows to 80.")
    n.ground(190); K = n.crate("c", 170, 156, 64); n.force("l", 134, 156, -70, 0, "50 N", "coral"); n.force("r", 206, 156, 70, 0, "50 N"); n.text("s", 170, 60, "", 20, "amber"); n.text("d", 170, 224, "", 15)
    n.frame("A push or a pull is a **force**. It's measured in **newtons**, written N. One newton is about the weight of a small apple.")
    n.frame("Two forces of 50 newtons pull opposite ways. They cancel: the total, or **net force**, is 0. Nothing changes.", tx(s="net force: 0"))
    n.frame("Pull 80 one way and 50 the other, and 30 is left over. Only that leftover changes the motion.", mg({"r": {"s": 1.25}, "rl": {"text": "80 N", "x": 250}}, tx(s="net force: 30 N →")))
    q2 = N("netf", "You push a sofa with **{=a} N**. Friction pushes back with **{=b} N**. What is the net force?", "=a-b", "newtons", "They point opposite ways: {=a} − {=b} = {=a-b}.", [("=a+b", "They point opposite ways, so subtract.")], vars={"a": [200, 250, 300], "b": [150, 120, 180]})
    q3 = Ch("steady", "A car cruises in a straight line at a steady 60 mph. What's the net force on it?", ["Zero", "Forward, a large one", "Forward, a small one"], "The engine's push is exactly cancelled by air and tires. If anything were left over, the speed would change.", ["Then it would be gaining speed.", "Even a small leftover would keep speeding it up."])
    s = Sc("belt", "What the belt does", "Inside a car: the car stops, the person keeps moving until the belt holds them.")
    s.path("car", rr(40, 40, 260, 150, 24), "slate", o=.45); s.rect("dash", 268, 100, 26, 80, "slate", r=6); D = s.thing("m", SIT, 130, 146, "sand", scale=1.5); s.path("bt", "M114 125L142 152", "amber", line=5, o=0); s.arrow("v", 170, 74, 60, 0, "amber"); s.text("t", 170, 230, "Car and you: 30 mph", 16)
    s.frame("You and the car are both doing 30 miles per hour. Then the car hits something and stops.")
    s.frame("Nothing has stopped **you** yet. You carry on at 30 until something does: the wheel, or the windshield.", mg(D.at(222), hide("v"), tx(t="Car: 0. You: still 30 mph")))
    s.frame("The belt is there to be that something, early and across your strongest bones.", mg(D.at(130), show("bt"), tx(t="The belt's push stops you")))
    q4 = Ch("coffee", "You put a coffee on the roof and drive off. It falls behind the car. Why?", ["It stays put as the car leaves", "The air pushes it backward", "It's thrown back by the car"], "It was at rest and stays at rest. The car slides out from under it.", ["Hardly any wind yet at that speed.", "Nothing pushes it backward. Seen from the sidewalk, it barely moves."])
    rule = Z("rule", "An object keeps its speed and direction unless a {{net}} force acts on it. That's called {{inertia}}.", ["large", "gravity"], "At rest, it stays at rest. Moving, it keeps moving. This is Newton's first law.")
    back = Ch("answer", "So why do you lurch forward when the bus brakes?", ["The bus slows, and you keep your speed", "The brakes push you toward the front", "Gravity tips you over as you slow"], "Your feet slow down with the floor. The rest of you carries on.", ["The brakes push on the bus, backward.", "Gravity only pulls down. It just finishes the job."], label="Back to the bus", review=False)
    L(C, "seatbelt", "Why do you fly forward when the bus brakes?", 8, "🚌", "say what a force does and doesn't do, and find the net force on something.",
      [p, i, q1, n, q2, q3, s, q4, rule, back],
      [Ch("p1", "You bang a loose hammer handle down on the bench, and the head tightens. Why?", ["The head keeps moving when the handle stops", "The bang makes the wood swell up tighter", "The head is pulled down by the bench"], "The handle stops, the heavy head carries on, and it jams down tight.", ["Wood doesn't swell from a knock.", "The bench never touches the head."]),
       N("p2", "Two people push a stalled car with 300 N and 200 N, the same way. What's the total push?", 500, "newtons", "Same direction, so they add."),
       TF("p3", "If something is moving, there must be a force pushing it along.", False, "Moving needs no force. Changing the motion does."),
       Ch("p4", "The tablecloth trick works because…", ["the plates barely have time to be dragged", "the plates are held down by the air", "the cloth lifts the plates off the table"], "Pull fast enough, and rubbing hasn't time to get the plates moving.", ["Air presses on every side. It isn't what holds them.", "It slides out from under them."]),
       N("p5", "A 700 N person hangs still on a rope. How hard does the rope pull up?", 700, "newtons", "Not moving, so the forces cancel: 700 up, 700 down."),
       Ch("p6", "A dog shakes itself dry. What gets the water off?", ["The fur reverses and the drops keep going", "The fast shaking heats the water up", "The shaking squeezes the water out"], "The skin jerks back. The drops carry on in a straight line.", ["Not in a few seconds.", "Nothing is squeezed. The drops are left behind by the fur."])],
      ("inertia", "What does an object do when no net force acts on it?", "Keeps doing what it's doing: stays at rest, or keeps moving at the same speed in a straight line."),
      ("newton", "About how big is a force of 1 newton?", "The weight of a small apple."))


def cart(C):
    p = Sc("cart", "Full cart, empty cart", "An empty shopping cart and a full one, given the same push.")
    for k, (y, nm, nn) in enumerate([(90, "10 kg", 1), (190, "50 kg", 5)]):
        p.ground(y + 24, 14, 326, "g%d" % k); p.path("c%d" % k, "M-34 -26H-24L-16 6H22L30 -20H-22" + circ(-10, 16, 5) + circ(16, 16, 5), "white", x=100, y=y, line=3); p.force("f%d" % k, 14, y - 14, 44, 0)
        p.dots("d%d" % k, [[0, 0]] if k == 0 else [[0, 0]], 0)
        p.path("l%d" % k, "" .join(circ(-12 + 9 * (j % 5), -6 - 9 * (j // 5), 5) for j in range(1 if k == 0 else 10)), "sand", x=100, y=y); p.text("m%d" % k, 100, y - 38, nm, 14)
    p.frame("Two shopping carts, one nearly empty and one piled high. You give both the same push.")
    p.frame("After a second the empty one is flying and the full one has barely moved. How much harder must you push the full one?", {"c0": {"x": 280}, "l0": {"x": 280}, "m0": {"x": 280}, "c1": {"x": 136}, "l1": {"x": 136}, "m1": {"x": 136}})
    m = Sc("law", "Force, mass and acceleration", "A block pushed by an arrow. One newton on one kilogram gives one meter per second squared.")
    m.ground(176); B = m.crate("b", 120, 150, 48, text="1 kg"); B2 = m.crate("b2", 120, 102, 48, text="1 kg", o=0); m.force("f", 36, 150, 54, 0, "2 N"); m.arrow("a", 158, 150, 60, 0, "amber"); m.text("al", 230, 155, "2 m/s²", 16, "amber", anchor="start"); m.text("r", 170, 40, "", 19, "mint"); m.text("n", 170, 214, "", 16)
    m.frame("**Mass** is how much stuff there is, in kilograms (kg). One kilogram is about 2 pounds. Push 1 kg with 2 newtons, and it gains 2 m/s every second.")
    m.frame("Double the push, and the acceleration doubles.", mg({"f": {"s": 1.35, "x": 18}, "fl": {"text": "4 N", "x": 46}, "a": {"s": 1.5}, "al": {"text": "4 m/s²", "x": 258}}))
    m.frame("Keep that push but double the mass, and the acceleration halves again.", mg(B2.on(), {"a": {"s": 1}, "al": {"text": "2 m/s²", "x": 230}}))
    m.frame("Put together: **force = mass × acceleration**, or F = m × a. 2 kg × 2 m/s² = 4 N.", tx(r="F = m × a", n="4 N = 2 kg × 2 m/s²"))
    q1 = N("force", "How much net force makes a **{=m} kg** cart gain **{=a} m/s** every second?", "=m*a", "newtons", "F = m × a = {=m} × {=a} = {=m*a} N.", vars={"m": [10, 20, 50], "a": [2, 3, 4]})
    q2 = N("accel", "A net force of **{=m*a} N** acts on a **{=m} kg** sled. What is its acceleration?", "=a", "m/s²", "a = F ÷ m = {=m*a} ÷ {=m} = {=a}.", [("=m*a*m", "Divide the force by the mass.")], vars={"m": [10, 20, 40], "a": [2, 3, 5]}, hint="Force = mass × acceleration. Turn it around: acceleration = force ÷ mass.")
    q3 = Ch("half", "A pickup carries a load that doubles its total mass. With the same engine push, it now takes…", ["twice as long to reach 60", "half as long to reach 60", "the same time to reach 60"], "Same force, twice the mass: half the acceleration, so double the time.", ["More mass is harder to speed up.", "The push is the same, but it has more to move."])
    e = Sc("engine", "What makes a car quick", "A car and a truck with their mass, their force and their acceleration.")
    for k, (y, nm, f, a) in enumerate([(70, "1,500 kg", "6,000 N", "4 m/s²"), (170, "15,000 kg", "15,000 N", "1 m/s²")]):
        (e.car if k == 0 else e.truck)("v%d" % k, 60, y, "sand" if k == 0 else "sky"); e.text("a%d" % k, 60, y + 40, nm, 14); e.text("b%d" % k, 180, y + 5, f, 16, "mint", o=None); e.text("c%d" % k, 276, y + 5, a, 18, "amber", o=0)
    e.text("h1", 180, 34, "push", 14); e.text("h2", 276, 34, "gains", 14, o=0)
    e.frame("The truck's engine pushes harder: 15,000 newtons against the car's 6,000. Which one gains speed faster?")
    e.frame("Divide by the mass. Car: 6,000 ÷ 1,500 = **4 m/s²**. Truck: 15,000 ÷ 15,000 = **1 m/s²**.", show("c0", "c1", "h2"))
    e.frame("What counts is force **for each kilogram**. That's why a light motorcycle beats a powerful truck off the line.")
    q4 = Ch("moto", "Which gains speed fastest?", ["200 kg with a 1,600 N push", "1,000 kg with a 4,000 N push", "2,000 kg with a 6,000 N push"], "1,600 ÷ 200 = 8 m/s². The others get 4 and 3.", ["4,000 ÷ 1,000 = 4.", "6,000 ÷ 2,000 = 3. The biggest push, but the most to move."])
    q5 = N("brake", "A **1,000 kg** car brakes at **{=a} m/s²**. How many newtons do its brakes need?", "=1000*a", "newtons", "1,000 × {=a} = {=1000*a} N, pointing backward.", vars={"a": [5, 6, 8]})
    rule = Z("rule", "Force = {{mass}} × {{acceleration}}. The same push on twice the mass gives {{half}} the acceleration.", ["speed", "double"], "This is Newton's second law, the most used line in engineering.")
    back = N("answer", "The empty cart is **10 kg**, the full one **50 kg**. How many times harder must you push the full one to get it moving just as briskly?", 5, "times", "Same acceleration with 5 times the mass needs 5 times the force.", label="Back to the store", review=False)
    L(C, "cart", "Why is a full cart so hard to get going?", 8, "🛒", "use force = mass × acceleration, forward and backward.",
      [p, m, q1, q2, q3, e, q4, q5, rule, back],
      [N("p1", "A 2 kg ball is kicked with a net force of 60 N. What's its acceleration?", 30, "m/s²", "60 ÷ 2 = 30."),
       N("p2", "An 80 kg skater speeds up at 2 m/s². What net force is that?", 160, "newtons", "80 × 2 = 160."),
       Ch("p3", "Race cars are made as light as the rules allow because…", ["less mass gains more speed from the same push", "light cars feel less pull from the engine", "less mass makes the engine push harder"], "Acceleration is force ÷ mass. Shrink the mass and it grows.", ["The push is the same.", "The engine doesn't know the car's mass."]),
       Ch("p4", "A 10 N push and a 10 N friction act on a 5 kg box, opposite ways. Its acceleration is…", ["0 m/s²", "2 m/s²", "4 m/s²"], "Use the **net** force: 10 − 10 = 0.", ["That forgets the friction.", "They point opposite ways, so they don't add."]),
       N("p5", "A rocket's net push is 3,000 N and it gains 10 m/s each second. What's its mass?", 300, "kg", "m = F ÷ a = 3,000 ÷ 10."),
       TF("p6", "Something with more mass is harder to stop as well as harder to start.", True, "Stopping is an acceleration too, and F = m × a doesn't care which way.")],
      ("fma", "How are force, mass and acceleration related?", "Force = mass × acceleration. Net force in newtons, mass in kilograms, acceleration in m/s²."),
      ("push-mass", "Same push, three times the mass. What happens to the acceleration?", "It's a third as big: a = F ÷ m."))


def moon(C):
    p = Sc("scale", "On the Moon", "A person on a scale on Earth reading 180 pounds, and on the Moon reading 30.")
    p.path("m", circ(170, 420, 220), "slate"); M = p.man("a", 170, 166, scale=1.2); p.rect("s", 140, 194, 60, 14, "white", r=4); p.text("r", 170, 100, "180 pounds", 20, "mint"); p.text("w", 170, 40, "Earth", 17)
    p.frame("A bathroom scale on Earth says you weigh 180 pounds.")
    p.frame("Take it to the Moon, and it says **30**. You haven't lost an ounce of anything. What changed?", tx(r="30 pounds", w="The Moon"))
    g = Sc("two", "Mass and weight", "A 1 kilogram bag of sugar pulled down by 10 newtons on Earth and by less on the Moon.")
    g.path("dv", "M170 40V230", "slate", line=2)
    for k, (x, n) in enumerate([(86, "Earth"), (254, "Moon")]):
        g.text("n%d" % k, x, 40, n, 16, o=None if k == 0 else 0); g.crate("b%d" % k, x, 90, 50, 56, "white", "1 kg", o=None if k == 0 else 0)
    g.force("f0", 86, 124, 0, 80, "10 N"); g.force("f1", 254, 124, 0, 24, "1.6 N", o=0)
    g.frame("**Mass** is how much stuff you're made of, in kilograms. **Weight** is a force: how hard gravity pulls on it, in newtons.")
    g.frame("On Earth, gravity pulls with about **10 newtons on every kilogram**. So weight = mass × 10.")
    g.frame("The Moon pulls much more weakly, about 1.6 newtons per kilogram: a **sixth** of Earth. Same bag, same mass, less weight.", show("n1", "b1", "b1t", "f1", "f1l"))
    q1 = N("weigh", "What does a person of **{=m} kg** weigh on Earth, in newtons?", "=10*m", "newtons", "10 newtons for each kilogram: {=m} × 10 = {=10*m} N.", [("=m", "That's the mass in kilograms. Weight is the pull on it.")], vars={"m": [60, 80, 90]})
    q2 = Ch("same", "You fly to the Moon. What happens to your mass?", ["It stays the same", "It drops to a sixth", "It drops to zero"], "You're made of just as much stuff. Only the pull on it is weaker.", ["That's your weight.", "Even far from everything, you'd still have all your mass."])
    s = Sc("shove", "Mass still matters up there", "An astronaut pushing a floating 500 kilogram satellite. It moves slowly.")
    s.dots("st", [[30, 40], [300, 60], [80, 220], [250, 226], [160, 30], [310, 180]], 6, 2, "white"); S = s.crate("b", 200, 130, 86, 70, "slate", "500 kg"); s.man("m", 96, 130); s.force("f", 112, 126, 40, 0, "50 N", lx=128, ly=104); s.arrow("v", 252, 130, 26, 0, "amber", o=0); s.text("t", 170, 250, "Weight here: none", 15)
    s.frame("Out in space a 500 kg satellite floats. It weighs nothing on a scale. Is it easy to shove around?")
    s.frame("No. Push with 50 newtons and it gains only 50 ÷ 500 = **0.1 m/s** each second. The mass still resists.", mg(S.at(218), {"v": {"o": 1, "x": 270}, "t": {"text": "50 ÷ 500 = 0.1 m/s²"}}))
    q3 = Ch("stop", "A floating 500 kg satellite drifts toward an astronaut's hand, pinned against the station wall. Is that dangerous?", ["Yes, it takes a big force to stop", "No, it weighs nothing up there", "No, it can't move without gravity"], "Weightless isn't massless. Stopping 500 kg still takes force.", ["Weight and mass aren't the same. It would still crush the hand.", "Things drift just fine without gravity."])
    f = Sc("why", "Why everything falls alike", "A 1 kilogram ball pulled by 10 newtons and a 5 kilogram ball pulled by 50. Both gain 10 meters per second each second.")
    f.ball("a", 100, 80, 14, "sand", "1"); f.ball("b", 240, 80, 28, "sand", "5", size=18); f.force("fa", 100, 98, 0, 30, "10 N"); f.force("fb", 240, 112, 0, 70, "50 N"); f.text("ra", 100, 226, "", 16, "amber"); f.text("rb", 240, 226, "", 16, "amber")
    f.frame("Remember the bowling ball and the marble? Here's why. 5 kilograms get pulled **5 times** as hard as 1.")
    f.frame("But they're also 5 times harder to speed up. 10 ÷ 1 = 10, and 50 ÷ 5 = 10. Same acceleration: **g**.", tx(ra="10 ÷ 1 = 10 m/s²", rb="50 ÷ 5 = 10 m/s²"))
    q4 = N("mars", "Mars pulls with about 4 newtons on each kilogram. What does a **{=m} kg** rover weigh there?", "=4*m", "newtons", "{=m} × 4 = {=4*m} N.", [("=10*m", "That's its weight on Earth. Mars pulls with only 4 N per kg.")], vars={"m": [50, 100, 200]})
    rule = Z("rule", "{{Mass}} is how much stuff there is. {{Weight}} is how hard gravity pulls on it: about {{10}} newtons per kilogram on Earth.", ["Speed", "100"], "Weight changes from place to place. Mass doesn't.")
    back = Ch("answer", "So why does the scale read 30 pounds on the Moon?", ["The Moon pulls a sixth as hard", "You have a sixth of the mass", "There's no air pressing on you"], "A scale measures the pull on you, not how much of you there is.", ["Every atom came along.", "Air presses from all sides at once. It isn't what gives you weight."], label="Back to the Moon", review=False)
    L(C, "moon", "Would you lose weight on the Moon?", 8, "🌕", "tell mass from weight, and turn one into the other.",
      [p, g, q1, q2, s, q3, f, q4, rule, back],
      [N("p1", "A shelf has to hold 20 kg of books. How much force is that, in newtons?", 200, "newtons", "20 × 10 = 200."),
       N("p2", "A suitcase weighs 230 N on Earth. What's its mass?", 23, "kg", "230 ÷ 10 = 23."),
       Ch("p3", "Which would read the same on Earth and on the Moon?", ["A balance comparing two bags of rice", "A bathroom scale under your feet", "A spring that stretches with the load"], "Both sides of the balance get lighter together, so it still balances.", ["It measures the pull, which is weaker there.", "The spring stretches less there."]),
       TF("p4", "In orbit, a heavy toolbox is as easy to swing around as a light one.", False, "It has just as much mass as on the ground, so it's just as hard to start and stop."),
       N("p5", "An engine lifts a 2,000 kg load at steady speed. How many newtons must the cable carry?", 20000, "newtons", "2,000 × 10 = 20,000."),
       Ch("p6", "Someone wants to lose fat. Would moving to a planet with weaker gravity help?", ["No, only the scale would change", "Yes, gravity makes the body store fat", "Yes, less weight means less mass"], "The fat is mass, and the mass goes with you.", ["Gravity doesn't make fat.", "Less weight there just means a weaker pull."])],
      ("mass-weight", "What's the difference between mass and weight?", "Mass is how much stuff there is (kg), the same everywhere. Weight is gravity's pull on it (newtons), and it depends on where you are."),
      ("weight10", "How do you get weight in newtons from mass in kilograms, on Earth?", "Multiply by about 10."))


def elevator(C):
    def cab(s, y=40): return s.path("cab", rr(110, y, 120, 170, 8), "white", line=3)
    p = Sc("lift", "Heavier for a second", "A person on a scale in an elevator. As it starts up, the scale reads more.")
    cab(p); p.man("m", 170, 166, scale=1.2); p.rect("s", 142, 193, 56, 12, "slate", r=4); p.text("r", 60, 120, "800 N", 20, "mint"); p.text("t", 60, 146, "standing still", 13)
    p.arrow("u", 262, 160, 0, -70, "amber", o=0)
    p.frame("You stand on a scale in an elevator. It reads your normal weight: 800 newtons.")
    p.frame("The doors close, it starts up, and for a moment the scale jumps to **960**. Did you get heavier?", mg(show("u"), tx(r="960 N", t="starting up")))
    n = Sc("push", "The floor pushes back", "A person standing on a floor: gravity pulls down 800 newtons, the floor pushes up 800.")
    n.rect("floor", 60, 190, 220, 16, "slate", r=4); n.man("m", 170, 168, scale=1.2); n.force("g", 170, 170, 0, 66, "800 N", "coral", lx=182, ly=228); n.force("f", 170, 126, 0, -66, "800 N", lx=182, ly=84, o=0); n.text("t", 14, 40, "", 16, "amber", anchor="start")
    n.frame("Gravity pulls you down with 800 newtons all the time. So why aren't you falling?")
    n.frame("The floor pushes **up** on you, just hard enough: 800 newtons. The total is 0, so you stay put.", mg(show("f", "fl"), tx(t="net force: 0")), ask="How does a floor push?", more="It bends a tiny bit under you, like a very stiff mattress. The more it's squeezed, the harder it pushes back.")
    n.frame("That push is called the **normal force**. It's what a scale measures, and what you feel as your weight.")
    q1 = Ch("feel", "What does a bathroom scale really measure?", ["How hard it pushes up on you", "How much mass you're made of", "How hard gravity pulls on the scale"], "Standing still, that push equals your weight, so nobody notices the difference.", ["It only works that out, assuming you're standing still on Earth.", "It measures the force between it and your feet."])
    a = Sc("up", "Starting upward", "Person in an elevator: floor pushes 960 up, gravity 800 down, leaving 160 up.")
    cab(a); a.man("m", 170, 150, scale=1.1); a.force("g", 170, 150, 0, 50, "800 N", "coral", lx=182, ly=196); a.force("f", 170, 110, 0, -50, "800 N", lx=182, ly=74); a.text("t1", 16, 80, "", 15, anchor="start"); a.text("t2", 16, 106, "", 15, "amber", anchor="start"); a.text("e", 170, 238, "", 16)
    a.frame("To get you moving upward, there must be a net force **up**. Gravity hasn't changed, so the floor has to push harder.", {"f": {"s": 1.2}, "fl": {"text": "960 N"}})
    a.frame("How much harder? You're 80 kg, and the elevator gains 2 m/s each second. That takes 80 × 2 = **160 newtons** extra.", tx(t1="80 × 2", t2="= 160 N"))
    a.frame("800 + 160 = **960**. Your feet feel it, your stomach feels it, and the scale shows it.", tx(e="800 + 160 = 960 N"))
    q2 = N("scale-up", "A **{=m} kg** person (weight {=10*m} N) starts upward at **2 m/s²**. What does the scale read?", "=12*m", "newtons", "{=10*m} to hold them up, plus {=m} × 2 = {=2*m} to speed them up: {=12*m}.", [("=2*m", "That's only the extra part. The floor still has to hold up the weight."), ("=8*m", "That's for starting downward.")], vars={"m": [50, 60, 70]})
    q3 = Ch("steady", "Halfway up, the elevator rises at a steady 3 m/s. What does the 800 N person's scale read?", ["800 N", "More than 800 N", "Less than 800 N"], "Steady speed means no acceleration, so no extra push is needed.", ["Only speeding up on the way up adds push. It's already at full speed.", "That's while slowing down near the top."])
    d = Sc("down", "Starting down, and free fall", "The scale reads 640 when starting down, and 0 if the cable is cut.")
    cab(d); d.man("m", 170, 166, scale=1.2); d.rect("s", 142, 193, 56, 12, "slate", r=4); d.text("r", 58, 120, "640 N", 20, "mint"); d.text("t", 58, 146, "starting down", 13); d.arrow("u", 262, 90, 0, 60, "amber")
    d.frame("Starting down, the floor eases away from you. It pushes with less: 800 − 160 = **640**. You feel light.")
    d.frame("If the elevator fell freely, you'd both fall at the same rate. The scale would read **0**. You'd float.", mg(tx(r="0 N", t="falling freely"), {"m": {"y": 150}, "u": {"s": 1.4}}))
    d.frame("That's why astronauts float. Gravity is still strong up there, but they and their ship are **falling together**, around the Earth.", ask="So why don't they hit the ground?", more="They're moving sideways so fast that the ground curves away as they fall. The lesson on orbits works it out.")
    q4 = Ch("iss", "Why do astronauts float in the space station?", ["They and the station fall together", "There's no gravity at that height", "The air inside holds them up"], "At 250 miles up, gravity is still about 90% as strong as here.", ["Without gravity the station would fly off in a straight line.", "Air doesn't hold you up in your living room either."])
    rule = Z("rule", "What you feel as weight is the floor's {{push}} on you. It grows when you accelerate {{up}} and vanishes when you {{fall}} freely.", ["pull", "rest"], "Gravity stays the same the whole time.")
    back = Ch("answer", "Did you get heavier when the elevator started up?", ["No, the floor pushed harder to lift you", "Yes, gravity grew for a moment", "Yes, your mass went up as you moved"], "It had to hold you up **and** get you moving.", ["Gravity didn't change.", "You're still the same 80 kg."], label="Back to the elevator", review=False)
    L(C, "elevator", "Why do you feel heavier when an elevator starts?", 8, "🛗", "say what a scale really measures, and work out what it reads when you speed up or fall.",
      [p, n, q1, a, q2, q3, d, q4, rule, back],
      [Ch("p1", "A crane lifts a 1,000 kg load. When does its cable carry the most force?", ["While the load is starting to rise", "While it rises at a steady speed", "While it hangs still in the air"], "It has to hold the load and speed it up at once. That's when overloaded cables snap.", ["At steady speed the cable carries just the weight.", "Hanging still, it carries just the weight."]),
       N("p2", "A 100 N bag hangs from a spring scale in an elevator falling freely. What does the scale read?", 0, "newtons", "Bag and scale fall together, so the scale pulls on nothing."),
       Ch("p3", "At the top of a roller coaster hill your stomach “drops”. Why?", ["The seat pushes on you less", "Gravity gets weaker up there", "Your stomach falls faster than you"], "The car starts down, and the seat stops holding you up fully.", ["A hill changes gravity by next to nothing.", "All of you falls at the same rate."]),
       TF("p4", "A book lying on a table has no forces on it.", False, "Gravity pulls down and the table pushes up. They cancel."),
       N("p5", "A 50 kg box rides an elevator starting up at 1 m/s². How hard does the floor push up on it?", 550, "newtons", "500 to hold it, plus 50 × 1 = 50."),
       Ch("p6", "A shelf holds up 300 N of books. What if you add a 100 N box?", ["It pushes up with 400 N", "It still pushes with 300 N", "It pushes up with 200 N"], "It bends a hair more and pushes back harder, until it can't and breaks.", ["Then 100 N would be left over, and the box would sink.", "More load needs more push, not less."])],
      ("normal", "What is the normal force?", "The push of a surface on whatever presses against it. It's what a scale measures."),
      ("float", "Why do astronauts in orbit float?", "They and their ship are falling around the Earth together. Gravity up there is still about 90% as strong."))


def tires(C):
    p = Sc("slide", "Locked wheels", "Two cars braking from the same speed. The one with rolling wheels stops sooner than the one that skids.")
    for k, (y, t) in enumerate([(80, "wheels still turning"), (180, "wheels locked, skidding")]): p.ground(y + 19, 14, 326, "g%d" % k); p.text("t%d" % k, 20, y - 28, t, 14, anchor="start")
    A = p.car("a", 50, 80, "mint"); B = p.car("b", 50, 180, "sand"); p.path("sk", "M70 201H240", "coral", line=5, o=0)
    p.frame("Two cars brake hard from the same speed. One slams the brakes until the wheels lock and it skids. The other keeps its wheels turning.")
    p.frame("The skidding car goes **farther**. Isn't it braking harder?", mg(A.at(190), B.at(270), show("sk")))
    f = Sc("fr", "Two kinds of friction", "Pushing a heavy crate. Friction matches the push up to 200 newtons, then the crate slides and friction drops to 150.")
    f.ground(180); K = f.crate("c", 180, 146, 68, text="crate"); f.force("p", 70, 140, 60, 0, "100 N"); f.force("r", 290, 170, -60, 0, "100 N", "coral", lx=262, ly=160); f.text("s", 170, 50, "It won't budge", 18, "amber"); f.text("n", 170, 226, "", 15)
    f.frame("Push a heavy crate with 100 newtons. It doesn't move, so something pushes back with 100: **friction**, the grip between two surfaces.")
    f.frame("Push with 150, and friction gives 150. It matches you, up to a limit. For this crate the limit is **200**.", {"p": {"s": 1.2, "x": 58}, "pl": {"text": "200 N"}, "r": {"s": 1.2}, "rl": {"text": "200 N"}, "s": {"text": "At the limit"}})
    f.frame("Push past the limit and it breaks loose. Once it's **sliding**, the grip drops, to about 150. That's why things jerk when they start to move.", mg(K.at(196), {"pl": {"text": "210 N"}, "r": {"s": .9, "x": 304}, "rl": {"text": "150 N", "x": 276}, "s": {"text": "Sliding: less grip"}}), ask="Why does the grip drop?", more="Even smooth surfaces are bumpy up close. At rest, the bumps settle into each other and cling. Sliding, they skip over the top.")
    q1 = N("match", "A sofa's grip limit is 300 N. You push with **{=f} N** and it stays put. How hard is friction pushing back?", "=f", "newtons", "It isn't moving, so the forces cancel: {=f} N each way. Friction only gives what it needs to, up to the limit.", [(300, "That's the most it can give. Right now it only has to match you.")], vars={"f": [120, 180, 250]})
    q2 = Ch("start", "You push a stuck fridge harder and harder until it slides. Then…", ["it gets easier to keep moving", "it gets harder to keep moving", "you need exactly the same push"], "Sliding friction is less than the grip at rest.", ["The hardest moment is just before it moves.", "The grip drops once it starts to slide."])
    m = Sc("mu", "What sets the grip", "A 1,000 newton load on dry road grips with 800 newtons, on wet road 500 and on ice 100.")
    for k, (n, v, c) in enumerate([("dry road", 8, "sand"), ("wet road", 5, "sky"), ("ice", 1, "white")]):
        m.text("n%d" % k, 86, 74 + 50 * k, n, 15, anchor="end", o=None if k == 0 else 0); m.rect("b%d" % k, 98, 58 + 50 * k, 20 * v, 24, c, r=6, o=None if k == 0 else 0); m.text("v%d" % k, 106 + 20 * v, 75 + 50 * k, "%d00 N" % v, 14, anchor="start", o=None if k == 0 else 0)
    m.text("h", 170, 34, "Most grip, for 1,000 N of car", 15, "mint"); m.text("r", 170, 226, "", 17, "amber")
    m.frame("Two things set the grip. First, how hard the surfaces are **pressed together**: here, 1,000 newtons of car.")
    m.frame("Second, what they are. Rubber on dry road can grip with about 0.8 of that. On wet road, about half. On ice, a tenth.", show("n1", "b1", "v1", "n2", "b2", "v2"))
    m.frame("That fraction is the **friction coefficient**. Grip = coefficient × the force pressing the surfaces together.", tx(r="0.8 × 1,000 N = 800 N"))
    q3 = N("grip", "A crate presses down with **{=w} N**. The friction coefficient is **{=u}**. What's the biggest grip it can have?", "=w*u", "newtons", "{=u} × {=w} = {=w*u} N.", vars={"w": [100, 200, 1000], "u": [0.5, 0.2, 0.4]})
    q4 = Ch("sandbags", "Why do people in snowy places put sandbags over a pickup's back wheels?", ["To press the tires down harder", "To make the truck slide more easily", "To raise the friction coefficient"], "More force pressing down means more grip. (The coefficient stays that of rubber on snow.)", ["The opposite: they want it to grip.", "That depends on the two surfaces, not the load."])
    w = Sc("roll", "Why a rolling tire grips better", "A rolling wheel: the bit touching the road is still for an instant. A locked wheel drags along it.")
    w.ground(196); W = w.wheel("w", 170, 140, 54); w.ball("pt", 170, 194, 7, "amber"); w.arrow("v", 236, 140, 60, 0, "amber"); w.text("t", 170, 238, "", 15); w.arrow("fr", 150, 212, -60, 0, "coral", o=0)
    w.frame("Here's the surprise. When a tire rolls, the patch touching the road isn't sliding. For that instant it's **standing still** on the road.", tx(t="Touching, not sliding"))
    w.frame("So a rolling tire gets the stronger, at-rest grip. Lock the wheel, and the rubber drags: only the weaker **sliding** grip.", mg(show("fr"), {"t": {"text": "Locked: dragging, with less grip"}, "pt": {"o": 0}}), ask="What does ABS do?", more="It feels a wheel about to lock and lets go of the brake for an instant, many times a second. That keeps the tires near their best grip, and lets you still steer.")
    rule = Z("rule", "Friction matches your push up to a {{limit}}. That limit grows with the force {{pressing}} the surfaces together, and drops once they {{slide}}.", ["stop", "heating"], "Grip = friction coefficient × pressing force.")
    back = Ch("answer", "So why does the skidding car take longer to stop?", ["Sliding rubber grips less than rolling rubber", "Locked brakes stop pushing on the wheels", "A skidding car weighs less on the road"], "The road does the stopping, and only through the tires' grip.", ["They hold the wheels tight. The slip is between tire and road.", "Its weight doesn't change."], label="Back to the brakes", review=False)
    L(C, "tires", "Why do skidding cars take longer to stop?", 9, "🛞", "tell gripping from sliding friction, and work out how much grip there is.",
      [p, f, q1, q2, m, q3, q4, w, rule, back],
      [Ch("p1", "Why does oil make an engine's parts last longer?", ["It keeps the metal surfaces apart", "It presses the parts together harder", "It makes the metal parts lighter"], "Less touching, less friction, less wear.", ["That would make more friction.", "Their weight has nothing to do with it."]),
       N("p2", "A 500 N dresser has a friction coefficient of 0.4 on the floor. What push gets it moving?", 200, "newtons", "0.4 × 500 = 200, and a touch more to break it loose."),
       Ch("p3", "You empty the drawers before moving that dresser. Why does it help?", ["Less force presses it on the floor", "The floor gets smoother under it", "It keeps its balance more easily"], "Half the weight, half the grip.", ["The floor is the same.", "Maybe, but that doesn't change the push you need."]),
       TF("p4", "Without friction, you couldn't walk.", True, "Your foot pushes back on the floor, and friction pushes you forward. Try it on ice."),
       N("p5", "You push a box with 60 N. It slides at a steady speed. How big is the friction?", 60, "newtons", "Steady speed means the forces cancel."),
       Ch("p6", "On an icy hill, spinning your wheels makes things worse because…", ["spinning tires slide, and sliding grips less", "spinning tires weigh less on the ice", "spinning tires push the car backward"], "Ease off until the tires turn without slipping.", ["The weight on them is the same.", "They still push the right way, just weakly."])],
      ("static-sliding", "Which is stronger: friction at rest, or friction while sliding?", "At rest. Once surfaces slide, the grip drops, which is why skidding cars take longer to stop."),
      ("mu", "How do you estimate the most grip two surfaces can have?", "Friction coefficient × the force pressing them together. Rubber on dry road is about 0.8, on ice about 0.1."))


def rocket(C):
    p = Sc("space", "Nothing to push on", "A rocket in empty space with its engine firing.")
    p.dots("st", [[30, 40], [300, 60], [80, 200], [260, 226], [120, 30], [310, 180], [40, 130]], 7, 2, "white"); p.thing("r", ROCKET, 170, 120, "white"); p.path("f", FLAME, "amber", x=170, y=144); p.text("t", 170, 238, "", 16)
    p.frame("A rocket fires its engine in empty space. No air, no ground, nothing behind it to push against.")
    p.frame("It speeds up anyway. In 1920 a newspaper mocked the idea as impossible. What is it pushing on?", {"r": {"y": 80}, "f": {"y": 104}})
    s = Sc("skate", "Push and be pushed", "Two skaters face each other. One pushes, and both roll backward.")
    s.ground(190); s.man("a", 146, 162, "sand"); s.man("b", 194, 162, "sky"); s.force("fa", 194, 132, 60, 0, "100 N", o=0); s.force("fb", 146, 132, -60, 0, "100 N", "amber", o=0); s.text("t", 170, 60, "", 17)
    s.frame("Two people on skates. Only the left one pushes.")
    s.frame("**Both** roll away. Push on something with 100 newtons, and it pushes back on you with 100 newtons, the opposite way.", mg({"a": {"x": 90}, "b": {"x": 250}, "fa": {"o": 1, "x": 262, "s": .8}, "fal": {"o": 1, "x": 288}, "fb": {"o": 1, "x": 78, "s": .8}, "fbl": {"o": 1, "x": 52}}, tx(t="Equal and opposite")))
    s.frame("Forces always come in such pairs. One acts on **them**, the other on **you**. That's Newton's third law.")
    q1 = N("wall", "You lean on a wall with **{=f} N**. How hard does the wall push on you?", "=f", "newtons", "Exactly as hard, the opposite way.", vars={"f": [50, 120, 200]})
    q2 = Ch("bug", "A bug hits a truck's windshield. Which feels the bigger force?", ["The same force on both", "The bug, by far", "The truck, by far"], "Equal forces. But that force is nothing to a truck, and far too much for a bug: same force, tiny mass, huge acceleration.", ["It has the worse day, but the force is the same.", "It's bigger, but the pair of forces is always equal."])
    b = Sc("boat", "Throwing things to move", "A person in a boat throws a heavy ball backward, and the boat moves forward.")
    b.path("w", rr(14, 170, 312, 60, 8), "deep", o=.7); b.path("h", BOAT, "sand", x=170, y=156, scale=.9); b.man("m", 180, 130, "sand"); b.ball("k", 150, 126, 10, "coral"); b.arrow("v", 236, 160, 50, 0, "amber", o=0); b.arrow("kv", 60, 126, -36, 0, "coral", o=0); b.text("t", 170, 40, "", 16)
    b.frame("You're in a boat with no paddle, but with a pile of heavy balls.")
    b.frame("Throw a ball **backward**. You push it back, it pushes you forward. The boat moves.", {"k": {"x": 84}, "h": {"x": 196}, "m": {"x": 206}, "v": {"o": 1, "x": 262}, "kv": {"o": 1}})
    b.frame("A rocket does just this with hot gas. It throws gas backward, very fast, and the **gas pushes the rocket** forward. No air needed.", tx(t="throw it back, move forward"))
    q3 = Ch("on", "What does a rocket push against in space?", ["Its own exhaust gas", "The thin air still up there", "The ground, far below it"], "Gas goes one way, rocket goes the other.", ["It works even better with no air at all.", "It's thousands of miles away."], pic=pic("space", 1))
    c = Sc("thrust", "Will it lift off?", "A rocket on the pad: weight 20,000 newtons down, thrust 30,000 up.")
    c.ground(230); c.thing("r", ROCKET, 150, 130, "white"); c.path("f", FLAME, "amber", x=150, y=154, o=0); c.force("w", 150, 134, 0, 70, "20,000 N", "coral", lx=180, ly=206); c.force("u", 150, 86, 0, -50, "15,000 N", lx=164, ly=60, o=0); c.text("t", 260, 130, "2,000 kg", 16); c.text("n", 260, 156, "", 15, "amber")
    c.frame("A small rocket has a mass of 2,000 kg, so it weighs 20,000 newtons.")
    c.frame("If the gas pushes with 15,000 newtons, it just sits there roaring. The push, or **thrust**, must beat the weight.", mg(show("f", "u", "ul"), tx(n="going nowhere")))
    c.frame("With 30,000, there's 10,000 left over. 10,000 ÷ 2,000 = **5 m/s²** upward.", mg({"u": {"s": 1.3}, "ul": {"text": "30,000 N"}, "r": {"y": 126}}, tx(n="net 10,000 N up")))
    q4 = N("lift", "A **1,000 kg** rocket (weight 10,000 N) has a thrust of **{=10000+1000*a} N**. What's its acceleration off the pad?", "=a", "m/s²", "Net force: {=10000+1000*a} − 10,000 = {=1000*a}. Divide by 1,000 kg: {=a}.", [("=10+a", "Take away the weight first. Only the leftover speeds it up.")], vars={"a": [2, 4, 5]})
    q5 = Ch("later", "The engine pushes just as hard the whole way up. Yet the rocket gains speed faster and faster. Why?", ["It burns fuel and gets lighter", "Its engine warms up and works better", "Gravity turns off above the air"], "Most of a rocket is fuel. Same push, less mass.", ["The push is the same.", "Gravity is still about 90% there at the space station."])
    rule = Z("rule", "Every force has a partner: push on something, and it pushes back on you just as {{hard}}, in the {{opposite}} direction.", ["softly", "same"], "One force on each of the two things.")
    back = Ch("answer", "So how can a rocket speed up in empty space?", ["It throws gas back, and the gas pushes it on", "It finds enough thin air behind to push on", "It needs no force, since space is empty"], "In 1969, with Apollo 11 on its way to the Moon, the newspaper printed a correction.", ["There's no need for any.", "Changing speed always takes a force."], label="Back to space", review=False)
    L(C, "rocket", "What does a rocket push against in space?", 8, "🚀", "find the partner of any force, and say when a rocket lifts off and how fast.",
      [p, s, q1, q2, b, q3, c, q4, q5, rule, back],
      [Ch("p1", "When you walk, what pushes you forward?", ["The ground, pushing on your foot", "Your foot, pushing on the ground", "Your muscles, pushing on your bones"], "You push the ground back. It pushes you forward.", ["That push is on the ground, not on you.", "Those are inside you. Something outside has to push you along."]),
       Ch("p2", "A garden hose jerks backward when you open it because…", ["it throws water forward", "water fills it and makes it heavy", "the air pushes on the nozzle"], "Water one way, hose the other. Firefighters need several people to hold theirs.", ["Weight pulls down, not back.", "The hose does it with or without air."]),
       TF("p3", "When a big car hits a small car, the big car pushes harder on the small one than the small one pushes back.", False, "The forces are equal. The small car suffers more because it has less mass."),
       N("p4", "A drone weighs 20 N and hovers. How hard does it push down on the air?", 20, "newtons", "The air pushes it up with 20 N, so it pushes the air down with 20 N."),
       N("p5", "A 500 kg rocket weighs 5,000 N. Its thrust is 6,000 N. What's its acceleration?", 2, "m/s²", "Net 1,000 N. 1,000 ÷ 500 = 2."),
       Ch("p6", "An astronaut floats out of reach of the station, holding a wrench. How can they get back?", ["Throw the wrench away from the station", "Throw the wrench toward the station", "Make swimming moves toward it"], "The wrench goes one way, they drift the other.", ["Then they'd drift farther away.", "There's nothing out there to push on."])],
      ("third-law", "You push on a wall with 100 N. What does the wall do?", "Pushes back on you with 100 N, the opposite way. Forces always come in pairs."),
      ("thrust", "When does a rocket lift off?", "When its thrust is bigger than its weight. The leftover force, divided by the mass, is its acceleration."))


def skydiver(C):
    p = Sc("jump", "Out of the plane", "A skydiver falling, with their speed after 1, 3 and 12 seconds.")
    M = p.man("m", 170, 60, "sand"); p.text("v", 256, 120, "0 mph", 20, "amber"); p.text("t", 256, 146, "just jumped", 14); p.path("wd", "M60 200V150M110 230V170M220 230V190M280 220V180", "white", line=2, o=0)
    p.frame("A skydiver jumps. Gravity adds 22 miles per hour every second. After 12 seconds that would be over 260.")
    p.frame("But the meter stops at about **120 miles per hour** and stays there, all the way down. What's holding them back?", mg({"m": {"y": 130}}, show("wd"), tx(v="120 mph", t="and holding")))
    d = Sc("drag", "Air pushes back", "A skydiver with weight 800 newtons down, and a drag arrow up that grows with speed: 200, then 800.")
    d.man("m", 150, 130, scale=1.2); d.force("w", 150, 150, 0, 70, "800 N", "coral", lx=164, ly=212); d.force("a", 150, 88, 0, -22, "200 N", lx=164, ly=74, o=0); d.force("b", 150, 88, 0, -70, "800 N", lx=164, ly=50, o=0); d.text("v", 270, 110, "0 mph", 18, "amber"); d.text("n", 270, 150, "", 14)
    d.frame("At first there's only weight: 800 newtons down. They speed up like any falling stone.")
    d.frame("The faster they go, the harder the air pushes back. That push is **drag**. At 60 miles per hour it's about 200 newtons.", mg(show("a", "al"), tx(v="60 mph", n="still gaining")))
    d.frame("At 120, drag has grown to 800: as big as the weight. Net force 0. No more speeding up. That's **terminal velocity**.", mg(hide("a", "al"), show("b", "bl"), tx(v="120 mph", n="steady")))
    q1 = Ch("net", "At terminal velocity, what's the net force on a skydiver?", ["Zero, so the speed is steady", "Downward, since they're falling", "Upward, since drag has won"], "Falling isn't the same as speeding up. Drag equals weight.", ["They're moving down, but not gaining speed.", "Then they'd slow down."], pic=pic("drag", 2))
    s = Sc("sq", "Drag grows with the square", "Bars: at 30 mph drag is 1, at 60 it's 4, at 120 it's 16.")
    for k, (v, n) in enumerate([(30, 1), (60, 4), (120, 16)]):
        s.dots("d%d" % k, [[84 + 100 * k + 16 * (j % 4 - (min(n, 4) - 1) / 2), 180 - 16 * (j // 4)] for j in range(n)], n, 7, "sky", o=None if k == 0 else 0); s.text("v%d" % k, 84 + 100 * k, 212, "%d mph" % v, 15, o=None if k == 0 else 0); s.text("n%d" % k, 84 + 100 * k, 236, "× %d" % n, 15, "mint", o=None if k == 0 else 0)
    s.frame("Drag doesn't grow evenly. Call the push at 30 miles per hour one unit.")
    s.frame("Double the speed, and drag is **4 times** as big. You hit twice as much air each second, and you hit it twice as hard.", show("d1", "v1", "n1"))
    s.frame("Double it again: 16 times. Drag goes with the speed **squared**.", show("d2", "v2", "n2"))
    q2 = N("square", "At 20 mph the wind pushes on a sign with **{=f} N**. How hard does it push at **{=20*k} mph**?", "=f*k*k", "newtons", "{=k} times the speed, {=k} × {=k} = {=k*k} times the push: {=f*k*k} N.", [("=f*k", "Drag goes with the speed squared. Multiply by {=k} twice.")], vars={"f": [10, 20], "k": [2, 3]})
    h = Sc("chute", "Opening the parachute", "The parachute opens: drag leaps far above the weight, and the diver slows to about 12 miles per hour.")
    h.path("ch", "M-60 0A60 46 0 0 1 60 0Z", "mint", x=170, y=80, o=0); h.path("ln", "M112 80L166 150M228 80L174 150", "white", line=2, o=0); M = h.man("m", 170, 170); h.text("v", 56, 130, "120 mph", 17, "amber"); h.text("n", 56, 156, "steady", 14)
    h.frame("Now they pull the cord.")
    h.frame("A parachute catches vastly more air. Drag is suddenly much bigger than weight, so the net force is **up**. They slow down fast.", mg(show("ch", "ln"), tx(v="60 mph", n="slowing")))
    h.frame("As they slow, drag shrinks, until it matches the weight again, at a gentle **12 miles per hour**. A new terminal velocity.", tx(v="12 mph", n="steady again"))
    q3 = Ch("again", "Under the open parachute, floating down at a steady 12 mph, how big is the drag on an 800 N skydiver?", ["800 N", "Much more than 800 N", "Much less than 800 N"], "Steady speed again, so drag equals weight again. The big canopy just gets there at a lower speed.", ["Only while slowing down.", "Then they'd be speeding up."])
    q4 = Ch("mouse", "A mouse can fall from a great height and walk away. Why?", ["It's light for its size, so drag soon matches it", "Gravity pulls less on small animals' bodies", "It lands on its feet every single time"], "Little weight for a lot of surface: its terminal velocity is low.", ["Per kilogram, gravity pulls on it just as hard.", "That helps cats, but it isn't the main reason."])
    rule = Z("rule", "Drag grows with the speed {{squared}}. When it equals the {{weight}}, a falling thing stops speeding up: its {{terminal}} velocity.", ["halved", "starting"], "Net force 0, steady speed.")
    back = Ch("answer", "Why do skydivers stop speeding up at about 120 miles per hour?", ["Drag has grown to match their weight", "Gravity has run out by that speed", "The air has slowed them to a stop"], "The two cancel, and the speed holds.", ["Gravity pulls just as hard the whole way down.", "They're still doing 120."], label="Back to the jump", review=False)
    L(C, "skydiver", "Why don't skydivers keep speeding up?", 8, "🪂", "say how air drag grows with speed, and what sets the fastest fall.",
      [p, d, q1, s, q2, h, q3, q4, rule, back],
      [Ch("p1", "Skydivers go faster when they dive headfirst. Why?", ["They catch less air, so drag matches later", "They weigh more when they point down", "Gravity pulls harder on the head end"], "Less surface, less drag at each speed, so a higher terminal velocity.", ["Their weight is the same any way up.", "Gravity pulls on every part alike."]),
       N("p2", "A truck feels 500 N of drag at 30 mph. How much at 60?", 2000, "newtons", "Twice the speed, 4 times the drag."),
       TF("p3", "Raindrops would be dangerous if there were no air.", True, "From a mile up they'd hit at hundreds of miles per hour. Drag holds them to about 20."),
       Ch("p4", "Two identical boxes fall from a plane, one full and one empty. Which has the higher terminal velocity?", ["The full one", "The empty one", "They're the same"], "It needs more drag to match its bigger weight, and that takes more speed.", ["Its small weight is matched at a low speed.", "They'd fall alike with no air. With air, weight matters."]),
       Ch("p5", "Cyclists ride close behind each other in a race to…", ["ride in air that's already moving", "press their tires down harder", "keep each other's bikes steady"], "The rider in front pushes the air along. The one behind meets less wind.", ["Their weight on the road doesn't change.", "That close, it's actually riskier."]),
       N("p6", "A 600 N parachutist drifts down at a steady speed. How big is the drag?", 600, "newtons", "Steady speed: drag equals weight.")],
      ("terminal", "What is terminal velocity?", "The steady speed a falling thing reaches when air drag has grown to equal its weight."),
      ("drag-square", "Speed doubles. What happens to air drag?", "It becomes 4 times as big. Drag goes with the speed squared."))


def curve_(C):
    p = Sc("bend", "Too fast into the bend", "A curved road from above. A car leaves it in a straight line.")
    p.path("rd", arc(60, 230, 170, 0, 90), "slate", line=34); p.ball("c", 60, 60, 9, "sand"); p.path("st", "M160 92L300 148", "coral", line=3, o=0); p.text("t", 250, 40, "", 16, "amber")
    p.frame("A sign says 25 for this bend. Seen from above, the car needs to follow the curve.", {"c": {"x": 145, "y": 83}})
    p.frame("Take it at 50 and the car leaves the road, in a **straight line**. Would it have been enough to go a bit slower?", mg(show("st"), {"c": {"x": 290, "y": 144}}, tx(t="50 mph")))
    s = Sc("string", "Turning takes a force", "A ball whirled on a string. The string pulls inward. When it breaks, the ball flies off straight.")
    s.path("o", circ(150, 130, 84), "slate", line=2); s.ball("h", 150, 130, 6, "white"); s.path("sg", "M150 130V46", "white", line=3); s.ball("b", 150, 46, 12, "sand"); s.arrow("v", 164, 46, 80, 0, "amber"); s.arrow("f", 150, 60, 0, 44, "mint"); s.text("vl", 254, 51, "speed", 14, "amber", anchor="start"); s.text("fl", 162, 90, "pull", 14, "mint", anchor="start"); s.text("t", 170, 244, "", 15)
    s.frame("Whirl a ball on a string. Its speed is steady, but its **direction** keeps changing. That takes a force, just like speeding up does.")
    s.frame("The string supplies it, pulling **inward**, toward the middle of the circle. Any inward force that bends a path is called **centripetal**.", tx(t="inward, always"))
    s.frame("Cut the string, and nothing pulls anymore. The ball leaves in a **straight line**, the way it was already going.", mg(hide("sg", "f", "fl"), {"b": {"x": 290}, "v": {"o": 0}, "vl": {"o": 0}, "t": {"text": "no pull, no turn"}}))
    q1 = Ch("cut", "You whirl a ball around your head and let go. Which way does it fly?", ["Straight on, the way it was moving", "Straight out, away from your head", "On around a wider and wider curve"], "With no pull it just keeps its direction at that instant.", ["It feels like that in your hand, but nothing ever pushed it outward.", "Curving needs a force, and there isn't one now."], pic=pic("string", 1, {"t": {"text": ""}}), after=mg(hide("sg", "f", "fl", "v", "vl"), {"b": {"x": 290}}))
    f = Sc("need", "How much force a bend needs", "The force needed in a bend: mass times speed squared divided by the radius.")
    f.text("r", 170, 50, "force = mass × speed² ÷ radius", 18, "mint"); f.text("a", 170, 100, "", 17); f.text("b", 170, 134, "", 17); f.text("c", 170, 180, "", 17, "amber"); f.text("d", 170, 214, "", 17, "amber")
    f.frame("On the road, the string is the tires' **grip**. A heavier car, a higher speed or a tighter bend all need more of it.")
    f.frame("A 1,000 kg car at 10 m/s in a bend of radius 50 meters: 1,000 × 100 ÷ 50 = **2,000 newtons**.", tx(a="1,000 × 10² ÷ 50", b="= 2,000 N"))
    f.frame("At 20 m/s, speed squared is 400, not 100. Now it needs **8,000**: four times the grip. On a wet road, tires may only have 5,000.", tx(c="1,000 × 20² ÷ 50", d="= 8,000 N"))
    q2 = N("grip", "A bend needs **{=f} N** of grip at 20 mph. How much does it need at **{=20*k} mph**?", "=f*k*k", "newtons", "{=k} times the speed needs {=k} × {=k} = {=k*k} times the force.", [("=f*k", "The force goes with the speed squared.")], vars={"f": [1000, 2000], "k": [2, 3]})
    q3 = N("force", "A **{=m} kg** cart takes a bend of radius **10 meters** at **5 m/s**. How much inward force does it need? (5 squared is 25.)", "=m*2.5", "newtons", "{=m} × 25 ÷ 10 = {=m*2.5} N.", vars={"m": [40, 100, 200]})
    b = Sc("bank", "Let the road do the turning", "A car on a tilted track. The road's push leans inward.")
    b.path("rd", poly((60, 214), (290, 214), (290, 130)), "slate", o=.8); b.car("c", 170, 152, "sand"); b.ids["c"]["rot"] = b.ids["cw"]["rot"] = -20; b.arrow("n", 164, 134, -32, -88, "mint", o=0); b.arrow("i", 164, 134, -44, 0, "amber", o=0); b.text("t", 86, 118, "", 14, "amber")
    b.frame("Racetracks and fast ramps are tilted into the bend. That's called **banking**.")
    b.frame("On a slope, the road pushes straight out from its surface, so part of its push points **inward**. The road helps turn the car, even with little grip.", mg(show("n", "i"), tx(t="inward")))
    q4 = Ch("bike", "Why does a cyclist lean into a turn?", ["So the ground's push points partly inward", "So their weight pulls them around the bend", "So the tires press down harder on the road"], "Same as banking. Standing upright, the grip would tip them over outward.", ["Weight only pulls straight down.", "They press just as hard as before."])
    rule = Z("rule", "To go around a bend, something must be pushed {{inward}}. The force needed grows with the speed {{squared}}, and with a {{tighter}} bend.", ["outward", "longer"], "Force = mass × speed² ÷ radius.")
    back = Ch("answer", "The 25 mph bend at 50 mph: how much more grip does the car need?", ["4 times as much", "2 times as much", "25 newtons more"], "Twice the speed, 2 × 2 = 4 times the force. If the tires can't give it, the car goes straight on.", ["Speed counts twice over.", "It depends on the car and the bend, and grows with the square."], label="Back to the bend", review=False)
    L(C, "bend", "Why is a bend so much worse at double the speed?", 9, "🌀", "say what bends a path, and how much more force a faster or tighter turn needs.",
      [p, s, q1, f, q2, q3, b, q4, rule, back],
      [Ch("p1", "A washing machine's spin gets clothes dry because…", ["the drum turns the clothes, but water leaves by the holes", "spinning heats up the water and dries it off", "a strong outward force squeezes the clothes"], "The drum wall pushes the clothes inward. At the holes nothing pushes the water, so it goes straight on, and out.", ["It stays about as cool as it was.", "It feels that way, but the drum pushes **in** on them."]),
       TF("p2", "A car going around a bend at a steady 30 mph is accelerating.", True, "Its direction is changing, and that takes a force."),
       N("p3", "A bend needs 3,000 N at 15 mph. How much at 30 mph?", 12000, "newtons", "4 × 3,000."),
       Ch("p4", "What supplies the inward force that keeps the Moon circling the Earth?", ["Earth's gravity", "The Moon's speed", "Air resistance"], "Gravity is the string.", ["Speed alone would carry it off in a straight line.", "There's no air out there."]),
       Ch("p5", "Which bend is safest at the same speed?", ["A wide one with a large radius", "A tight one with a small radius", "They're equal at the same speed"], "Dividing by a bigger radius leaves a smaller force.", ["Tight bends need the most grip.", "The radius counts too."]),
       Ch("p6", "In a car turning left, you feel thrown to the right. What's really happening?", ["You go straight while the car turns", "A force pushes you to the right", "Your weight shifts to the right side"], "The door then pushes you left, around the bend.", ["Nothing pushes you right. The car moves left under you.", "Weight points down."])],
      ("centripetal", "Which way must the force point to keep something moving in a circle?", "Inward, toward the center. Take it away, and the thing goes straight on."),
      ("bend-square", "You take a bend at twice the speed. How much more grip do you need?", "4 times as much. Force = mass × speed² ÷ radius."))


def forces_mix(C):
    p = Sc("tow", "Moving a trailer", "A pickup truck pulling a loaded trailer.")
    p.ground(190); p.truck("t", 230, 171, "sand"); p.path("h", "M130 178H188", "white", line=3); p.crate("k", 90, 150, 84, 44, "sky", "1,000 kg"); p.path("kw", circ(90, 180, 9), "slate"); p.text("n", 170, 236, "Truck: 2,000 kg", 15)
    p.frame("You've borrowed a 2,000 kg truck to move a 1,000 kg trailer. Every part of the trip is a force problem.")
    f = Sc("fb", "Pulling away", "The truck's wheels push forward with 7,000 newtons, friction and air push back with 1,000.")
    f.ground(190); f.truck("t", 190, 171, "sand"); f.force("a", 246, 160, 60, 0, "7,000 N", lx=280, ly=140); f.force("b", 134, 160, -44, 0, "1,000 N", "coral", lx=108, ly=140); f.text("n", 170, 236, "All together: 3,000 kg", 15)
    f.frame("Pulling away, the road pushes the truck forward with 7,000 newtons. Rolling and air push back with 1,000.")
    steps = [p, N("m1", "What does the 1,000 kg trailer weigh, in newtons?", 10000, "newtons", "1,000 × 10 = 10,000.", review=False), f,
             N("m2", "What is the net force on truck and trailer?", 6000, "newtons", "7,000 − 1,000 = 6,000.", [(8000, "They point opposite ways, so subtract.")], pic=pic("fb")),
             N("m3", "The whole rig has a mass of 3,000 kg and a net force of 6,000 N. What is its acceleration?", 2, "m/s²", "6,000 ÷ 3,000 = 2.", pic=pic("fb")),
             Ch("m4", "Cruising at a steady 50 mph on a flat road, the net force on a truck is…", ["zero", "forward", "backward"], "Steady speed, straight line: everything cancels.", ["Then it would speed up.", "Then it would slow down."]),
             Ch("m5", "A box slides forward in a truck bed when the truck brakes. Why?", ["It keeps moving as the truck slows", "The brakes push the box forward", "The box gets lighter as it slows"], "Inertia. Tie it down, so the rope can slow it along with the truck.", ["The brakes act on the wheels.", "Its weight is the same."]),
             N("m6", "Towing through a bend at 20 mph takes 2,000 N of grip. How much at 40 mph?", 8000, "newtons", "Twice the speed, 4 times the force.", [(4000, "Speed counts squared.")])]
    L(C, "forces-mix", "Towing a trailer home", 7, "🛻", "A mixed review. After this you can use net force, mass, weight, friction and turning together on one trip.", steps,
      [N("p1", "A 60 kg climber hangs still on a rope. How hard does the rope pull, in newtons?", 600, "newtons", "60 × 10 = 600 down, so 600 up."),
       Ch("p2", "You jump off a small boat onto a dock and the boat shoots backward. Why?", ["You pushed it back to go forward", "The dock pushed the boat away", "The water flowed away from the dock"], "Forces come in pairs.", ["The dock never touched it.", "The push came from your feet."]),
       N("p3", "A net force of 90 N acts on a 30 kg cart. What's its acceleration?", 3, "m/s²", "90 ÷ 30 = 3."),
       Ch("p4", "Which gives tires more grip on the same road?", ["More weight on them", "More speed", "Locking the wheels"], "Grip = coefficient × pressing force.", ["Speed asks for more grip. It doesn't give any.", "Sliding tires grip less."]),
       TF("p5", "A skydiver at terminal velocity has no forces acting on them.", False, "Weight and drag both act. They just cancel."),
       N("p6", "Wind pushes a tent with 30 N at 10 mph. How hard at 20 mph?", 120, "newtons", "Double the speed, 4 times the push.")],
      ("net", "What has to be true about the forces on something moving at a steady speed in a straight line?", "They cancel: the net force is zero."))


def build(C):
    C.unit("forces", "Forces", "What pushes and pulls do: starting, stopping, gripping, turning, and flying to space.")
    for f in (seatbelt, cart, moon, elevator, tires, rocket, skydiver, curve_, forces_mix): f(C)
