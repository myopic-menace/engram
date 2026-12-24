"""Unit 3 · Energy: work, height and motion, crashes, power, losses, momentum."""
from phys import *


def stairs(C):
    p = Sc("move", "Third floor, no elevator", "A crate at the bottom of a building and at the third floor.")
    p.path("b", "".join(rr(170, 200 - 60 * k, 140, 8, 3) for k in range(4)), "slate"); p.ground(208); p.crate("c", 90, 184, 44, text="20 kg"); p.man("m", 130, 186, "sky"); p.text("t", 170, 244, "20 kg of books", 15)
    p.frame("You're moving. A 20 kg box of books has to get from the street to the third floor.")
    p.frame("You could carry it up the stairs, haul it on a rope or wheel it up a long ramp. Which way takes the least **energy**?", mg({"c": {"x": 240, "y": 58}, "ct": {"x": 240, "y": 63}, "m": {"x": 280, "y": 58}}, tx(t="Up 6 meters")))
    w = Sc("work", "Paying with a push", "A box lifted 1 meter with 200 newtons, and then 6 meters.")
    w.ground(220, 60, 200); w.path("ru", "M230 220V40" + "".join("M224 {}H236".format(220 - 30 * k) for k in range(7)), "white", line=2)
    for k in (1, 6): w.text("n%d" % k, 246, 225 - 30 * k, "%d m" % k, 14, anchor="start")
    K = w.crate("c", 120, 198, 44, text="20 kg"); w.force("f", 160, 198, 0, -50, "200 N", lx=170, ly=176); w.text("r", 20, 60, "", 18, "mint", anchor="start"); w.text("r2", 20, 86, "", 15, anchor="start")
    w.frame("The box weighs 200 newtons, so that's the push you need. How much energy you spend depends on the push **and** how far you keep it up.")
    w.frame("Lift it 1 meter: 200 newtons × 1 meter = **200 joules**. The joule, J, is the unit of energy. A push over a distance is called **work**.", mg(K.at(120, 168), {"f": {"y": 168}, "fl": {"y": 146}}, tx(r="200 J", r2="200 N × 1 m")))
    w.frame("Six meters up takes six times as much: 200 × 6 = **1,200 joules**.", mg(K.at(120, 18 + 22), {"f": {"y": 90}, "fl": {"y": 70}}, tx(r="1,200 J", r2="200 N × 6 m"), {"r": {"y": 120}, "r2": {"y": 146}, "f": {"y": 96}}))
    q1 = N("lift", "How much work does it take to lift a **{=m} kg** box **{=h} meters**? (Its weight is {=10*m} N.)", "=10*m*h", "joules", "{=10*m} N × {=h} m = {=10*m*h} J.", [("=m*h", "Use the weight in newtons, {=10*m}, not the mass.")], vars={"m": [10, 20, 30], "h": [2, 3, 5]})
    q2 = Ch("hold", "You hold a heavy box still for five minutes. How much work do you do **on the box**?", ["None, since it doesn't move", "A lot, since it's heavy", "A lot, since it takes so long"], "Work needs a push **and** a distance. Your muscles burn energy just to stay tense, but none of it goes into the box. A shelf holds it for free.", ["A shelf could hold it all year without using any energy.", "Time doesn't count, only distance."])
    r = Sc("ramp", "A longer, gentler way", "A ramp 12 meters long rising 6 meters. The push is only 100 newtons, but over twice the distance.")
    r.path("rp", poly((30, 200), (300, 200), (300, 74)), "slate"); K2 = r.crate("c", 100, 146, 36, color="sand"); r.ids["c"]["rot"] = -25; r.arrow("f", 60, 184, 34, -16, "mint"); r.text("fl", 54, 150, "100 N", 15, "mint"); r.text("l", 160, 226, "12 meters along, 6 meters up", 15); r.text("t", 130, 50, "", 17, "amber")
    r.frame("Now a smooth ramp: 12 meters long, rising 6. You only need **100 newtons**. Half the push!")
    r.frame("But you push for **twice the distance**: 100 × 12 = 1,200 joules. Exactly the same.", mg({"c": {"x": 262, "y": 70}, "f": {"x": 214, "y": 112}, "fl": {"x": 208, "y": 78}}, tx(t="100 N × 12 m = 1,200 J")))
    r.frame("That's the deal with every ramp, lever and pulley: less push, more distance, **same work**. Real ones cost a bit extra, for friction.")
    q3 = N("ramp-q", "Lifting a piano straight up takes 3,000 N over 1 meter. On a smooth ramp **{=l} meters** long to the same height, what push is needed?", "=3000/l", "newtons", "Same 3,000 joules, spread over {=l} meters: 3,000 ÷ {=l} = {=3000/l} N.", vars={"l": [3, 5, 6, 10]})
    q4 = Ch("trade", "A ramp lets you use half the force. What do you give up?", ["You push for twice the distance", "You do twice as much work", "Nothing, it's free energy"], "Force × distance stays the same.", ["The work is the same, or a little more with friction.", "Energy never comes free."])
    s = Sc("store", "The energy isn't gone", "A box high on a ledge holds 1,200 joules, which come back when it falls.")
    s.rect("lg", 170, 90, 130, 12, "slate", r=4); s.ground(220); B = s.crate("c", 230, 68, 44, text="20 kg"); s.text("t", 90, 80, "1,200 J stored", 16, "sky"); s.text("f", 170, 246, "", 15)
    s.frame("Where did your 1,200 joules go? Into the box's height. It's called **potential energy**: energy stored by being up high.")
    s.frame("Let it fall, and they all come back out: into speed, then noise, dents and a little heat.", mg(B.at(130, 198), tx(t="1,200 J let go")))
    s.frame("Energy stored in height = **weight × height**, or m × g × h.", mg(B.at(230, 68), tx(t="200 N × 6 m", f="stored energy = m × g × h")))
    q5 = N("pe", "A **{=m} kg** flowerpot sits on a sill **{=h} meters** up. How many joules are stored?", "=10*m*h", "joules", "{=m} × 10 × {=h} = {=10*m*h} J.", vars={"m": [2, 3, 5], "h": [4, 10, 20]})
    rule = Z("rule", "Work is force × {{distance}}, measured in {{joules}}. Lifting something stores that energy in its {{height}}.", ["time", "newtons"], "Lifting 20 kg by 6 meters: 200 N × 6 m = 1,200 J.")
    back = Ch("answer", "Which way of getting the box upstairs puts the least energy into the box?", ["They're all the same", "The ramp, since it's easy", "The rope, since it's quick"], "Same weight, same height: 1,200 joules. (Carrying it also means lifting yourself, which costs you a lot more.)", ["It needs less push, but over more distance.", "Speed doesn't change the total."], label="Back to the move", review=False)
    L(C, "stairs", "What does it take to get a box upstairs?", 8, "📦", "work out the energy a lift takes, and say what a ramp trades.",
      [p, w, q1, q2, r, q3, q4, s, q5, rule, back],
      [N("p1", "You push a shopping cart with 20 N for 50 meters. How much work is that?", 1000, "joules", "20 × 50 = 1,000."),
       Ch("p2", "Why do mountain roads zigzag?", ["A longer path needs less push at each point", "A longer path uses much less energy overall", "A longer path makes the mountain less high"], "Same climb, same work, spread out so engines and brakes can handle it.", ["The energy for the climb is the same.", "The top is just as high."]),
       N("p3", "A 60 kg hiker climbs 100 meters. How many joules go into height?", 60000, "joules", "600 N × 100 m = 60,000. That's about 14 food Calories."),
       TF("p4", "Carrying a suitcase along a flat hallway at a steady speed does no work against gravity.", True, "Its height never changes."),
       N("p5", "Lifting a load takes 800 J. A pulley system halves the force. How many joules does it take now, without friction?", 800, "joules", "Half the force, twice the rope. Same work."),
       Ch("p6", "Water behind a dam is up high. That means it holds…", ["stored energy", "extra mass", "extra heat"], "Let it down through turbines and you get that energy back as electricity.", ["Height doesn't add mass.", "It's as cold as the lake."])],
      ("work", "How do you find the work done by a push?", "Force × distance moved in the direction of the push. Newtons × meters = joules."),
      ("mgh", "How much energy is stored by lifting something?", "Its weight × the height: m × g × h, with g about 10."))


def coaster(C):
    tr = lambda x: 70 + 110 * (1 - math.exp(-((x - 20) / 62) ** 2)) - 74 * math.exp(-((x - 230) / 36) ** 2)
    def track(s): s.path("tr", curve(lambda x: x, lambda y: y, tr, 20, 322, 80), "slate", line=6)
    p = Sc("hill", "Only one engine", "A roller coaster track: a high first hill, a valley, and a lower second hill.")
    track(p); p.ball("c", 22, 58, 11, "sand"); p.text("t", 100, 48, "pulled up here", 14, anchor="start"); p.text("q", 230, 90, "", 15, "amber")
    p.frame("A chain hauls the roller coaster up the first hill. After that it has no engine at all.")
    p.frame("How can designers be sure it makes it over all the other hills?", mg({"c": {"x": 130, "y": tr(130) - 14}, "t": {"o": 0}}, tx(q="high enough?")))
    e = Sc("swap", "Height into speed", "Two energy bars. At the top all 10 blocks are height; in the valley they are all speed.")
    fn = lambda x: 125 - 65 * math.cos(2 * math.pi * (x - 14) / 180); e.path("tr", curve(lambda x: x, lambda y: y, fn, 14, 194, 60), "slate", line=6)
    e.ball("c", 16, 46, 11, "sand"); B = e.bars("e", 222, 190, [10, 0], h=140, names=["height", "speed"], gap=22)
    e.frame("At the top the car is nearly still. All its energy is **stored in height**: call it 10 blocks.")
    e.frame("Rolling down, it loses height and gains speed. The blocks move over, one for one.", mg({"c": {"x": 58, "y": fn(58) - 14}}, B.to(5, 5)))
    e.frame("At the bottom it's all in the motion. The energy of moving is **kinetic energy**.", mg({"c": {"x": 104, "y": fn(104) - 14}}, B.to(0, 10)))
    e.frame("Up the other side it swaps back. The total never changes: 10 blocks, always. Energy isn't made or lost, only **changed in form**.", mg({"c": {"x": 176, "y": fn(176) - 14}}, B.to(9, 1)), ask="Who says?", more="Every careful measurement ever made. It's called the conservation of energy, and it's the closest thing physics has to a law of bookkeeping.")
    q1 = Ch("fastest", "Where on the track is a coaster fastest?", ["At the lowest point", "At the highest point", "Halfway down the hill"], "The least stored in height leaves the most for speed.", ["There it's slowest. Everything is stored in height.", "It's still gaining speed there."])
    q2 = N("blocks", "A car starts with **{=t} kJ** stored in height. Partway down, {=h} kJ are still stored. How many kJ are in its motion? (Ignore friction.)", "=t-h", "kJ", "The total stays {=t}: {=t} − {=h} = {=t-h}. (1 kJ, a kilojoule, is 1,000 joules.)", vars={"t": [100, 80, 200], "h": [30, 25, 60]})
    m = Sc("mass", "Does a heavier train go faster?", "A light car and a heavy car reach the bottom at the same speed: 20 meters down gives 20 meters per second.")
    m.path("tr", "M20 60C90 60 90 200 170 200H320", "slate", line=6); m.ball("a", 30, 45, 9, "sky"); m.ball("b", 56, 42, 15, "sand"); m.text("t", 236, 70, "", 17, "mint"); m.text("u", 236, 100, "", 15); m.text("v", 236, 124, "", 15); m.text("w", 236, 148, "", 15)
    m.frame("Fill the train with heavy riders, and it holds more energy at the top. Does it go faster at the bottom?")
    m.frame("No. It also has more mass to get moving, so both reach the **same speed**. Only the height matters.", mg({"a": {"x": 210, "y": 187}, "b": {"x": 250, "y": 182}}, tx(t="same speed")))
    m.frame("Handy numbers: a drop of 5 meters gives 10 m/s, 20 meters gives 20 m/s, 45 meters gives 30 m/s. Just like falling.", tx(t="drop → speed", u="5 m → 10 m/s", v="20 m → 20 m/s", w="45 m → 30 m/s"))
    q3 = Ch("drop4", "One coaster drops 5 meters and reaches 10 m/s. How high must a drop be to reach 20 m/s?", ["20 meters", "10 meters", "15 meters"], "Twice the speed takes 4 times the height, because the energy of motion goes with the speed squared.", ["Twice the height isn't enough. Check the table: 20 meters.", "The table says 20 m/s needs 20 meters."], pic=pic("mass", 2, {"v": {"text": "? m → 20 m/s"}, "w": {"text": ""}}))
    f = Sc("loss", "The leak", "The bars with a third one for heat. After a while some blocks have become heat.")
    F_ = f.bars("e", 70, 190, [10, 0, 0], h=140, w=40, gap=36, names=["height", "speed", "heat"]); f.text("t", 170, 36, "start", 16)
    f.frame("In real life the wheels rub and the wind drags. A little energy turns into **heat** all along the track.")
    f.frame("By the second hill, 2 of the 10 blocks are heat. They haven't vanished, but they can't lift the car anymore.", mg(F_.to(6, 2, 2), tx(t="second hill")))
    f.frame("So each hill must be **lower than the one before**. With 8 blocks left, no hill can be higher than 8 tenths of the first.", mg(F_.to(8, 0, 2), tx(t="highest it can get now")))
    q4 = N("hill2", "The first hill is **{=10*k} meters** high. By the second hill a tenth of the energy has become heat. What's the highest that hill can be?", "=9*k", "meters", "Nine tenths of the energy is left, so nine tenths of the height: {=9*k} meters.", vars={"k": [2, 3, 5, 6]})
    rule = Z("rule", "Energy is never made or lost, only {{changed}} from one form to another. Going down, {{height}} energy turns into motion. Rubbing turns some into {{heat}}.", ["destroyed", "mass"], "The total always stays the same.")
    back = Ch("answer", "How do designers make sure the coaster clears every hill?", ["They make each hill lower than the first", "They fill the train up with heavy riders", "They make the valleys as deep as possible"], "With a margin for the energy lost to rubbing and wind.", ["Mass doesn't change the speed.", "What it gains going down, it needs again to climb back up."], label="Back to the park", pic=pic("hill", 1), review=False)
    L(C, "coaster", "How does a roller coaster make it over the last hill?", 8, "🎢", "follow energy as it changes between height, motion and heat.",
      [p, e, q1, q2, m, q3, f, q4, rule, back],
      [Ch("p1", "A ball is dropped and bounces back to a lower height. Where did the missing energy go?", ["Into heat and sound", "Into the ball's mass", "It was used up and lost"], "The ball warms very slightly at each bounce.", ["Its mass stays the same.", "Energy changes form. It's never used up."]),
       N("p2", "A pendulum has 6 J of motion at the bottom of its swing. How many joules are stored in height at the top, without friction?", 6, "joules", "All of it changes over."),
       Ch("p3", "Two kids slide down slides of the same height, one steep and one gentle, with almost no friction. Who's faster at the bottom?", ["They're equally fast", "The one on the steep slide", "The one on the gentle slide"], "Same height, same energy per kilogram. The steep one just gets there sooner.", ["Sooner, but no faster.", "It takes longer, at the same final speed."]),
       TF("p4", "A car's brakes destroy its energy of motion.", False, "They turn it into heat. After a long hill, brakes can get hot enough to fail."),
       Ch("p5", "An archer pulls back a bow. The arrow's speed comes from energy stored in…", ["the bent bow", "the arrow", "the air"], "The archer's work bends it. Letting go sends the energy into the arrow.", ["It just sits there until the string pushes it.", "The air only slows it down."]),
       N("p6", "You jump into a pool from 5 meters up. How fast do you hit the water? (Use 5 m → 10 m/s.)", 10, "m/s", "Whatever you weigh.")],
      ("conserve", "What does the conservation of energy say?", "Energy is never made or destroyed. It only changes form, and the total stays the same."),
      ("height-speed", "Does a heavier roller coaster train go faster at the bottom?", "No. It has more energy but also more mass to move. Only the height of the drop sets the speed."))


def crash(C):
    p = Sc("wall", "Two crashes", "A car hitting a wall at 30 miles per hour and another at 60.")
    for k, (y, v) in enumerate([(84, 30), (184, 60)]): p.ground(y + 19, 14, 326, "g%d" % k); p.rect("w%d" % k, 296, y - 34, 18, 52, "slate", r=4); p.text("v%d" % k, 40, y - 30, "%d mph" % v, 15)
    A = p.car("a", 56, 84, "sky"); B = p.car("b", 56, 184, "sand")
    p.frame("Two identical cars hit a wall, one at 30 miles per hour, the other at 60.")
    p.frame("The faster car's crash is **far** more than twice as bad. How much worse is it?", mg(A.at(264), B.at(264)))
    k = Sc("ke", "The energy of moving", "Blocks of energy: a car at 10 meters per second has 50 kilojoules, at 20 it has 200, at 30 it has 450.")
    for i, n in enumerate((1, 4, 9)):
        c = [2 * j - 1 for j in (1, 2, 3)]; s_ = i + 1
        k.path("b%d" % i, "".join(cells(70 + 104 * i - 12 * s_, 176 - 24 * s_, 24 * s_, 24 * s_, s_, s_, 3, 4)), "amber", o=None if i == 0 else 0); k.text("v%d" % i, 70 + 104 * i, 200, "%d0 m/s" % s_, 15, o=None if i == 0 else 0); k.text("e%d" % i, 70 + 104 * i, 224, "%d kJ" % (50 * n), 15, "mint", o=None if i == 0 else 0)
    k.text("f", 170, 40, "", 19)
    k.frame("A 1,000 kg car at 10 m/s carries 50,000 joules of motion: 50 kilojoules (kJ).")
    k.frame("At **twice** the speed it carries **4 times** as much. At three times the speed, 9 times. It goes with the speed squared.", show("b1", "v1", "e1", "b2", "v2", "e2"))
    k.frame("The rule: **kinetic energy = half × mass × speed²**. For 10 m/s: half of 1,000 × 100 = 50,000 J.", tx(f="energy = ½ × m × v²"), ask="Why squared?", more="Getting from 10 to 20 m/s takes the same push for the same time as getting from 0 to 10. But you cover far more road while pushing, and work is force × distance.")
    q1 = N("ke2", "A **{=m} kg** ball flies at **{=v} m/s**. What's its kinetic energy? (½ × m × v²)", "=m*v*v/2", "joules", "{=v} × {=v} = {=v*v}. Times {=m} is {=m*v*v}, and half of that is {=m*v*v/2} J.", [("=m*v*v", "Don't forget the half."), ("=m*v/2", "Square the speed first.")], vars={"m": [2, 4, 10], "v": [3, 5, 10]})
    q2 = Ch("times", "A truck speeds up from 20 to 60 mph. Its kinetic energy becomes…", ["9 times as big", "3 times as big", "6 times as big"], "3 times the speed, and 3 × 3 = 9.", ["Energy goes with the speed **squared**.", "It's 3 × 3, not 3 + 3."])
    b = Sc("stop", "Why stopping takes so much road", "Brakes push with 5,000 newtons. 50 kilojoules take 10 meters, 200 kilojoules take 40.")
    for i, (v, m_) in enumerate([(10, 10), (20, 40)]):
        y = 90 + 90 * i; b.ground(y + 14, 20, 320, "g%d" % i); b.rect("r%d" % i, 90, y + 4, 5 * m_, 12, "coral", r=4, o=0 if i else None); b.car("c%d" % i, 50, y - 5, ["sky", "sand"][i], scale=.8); b.text("v%d" % i, 50, y - 32, "%d m/s" % v, 14); b.text("d%d" % i, 96 + 5 * m_, y - 6, "%d m" % m_, 15, "mint", anchor="end" if i else "start", o=0 if i else None)
    b.text("t", 170, 238, "", 15)
    b.frame("Brakes take the energy out by pushing back over a distance. With 5,000 newtons, 50,000 joules need **10 meters**: 5,000 × 10.")
    b.frame("At 20 m/s there are 200,000 joules to get rid of. Same brakes, so **40 meters**.", mg(show("r1", "d1"), tx(t="double the speed, 4 times the road")))
    q3 = N("brake", "Brakes push with **5,000 N**. How many meters to get rid of **{=5*d},000 joules**?", "=d", "meters", "{=5*d},000 ÷ 5,000 = {=d} meters.", vars={"d": [20, 30, 50, 80]})
    c = Sc("crumple", "Crushing on purpose", "A stiff car stops in 10 centimeters with a huge force. A car with a crumple zone takes 1 meter and a tenth of the force.")
    c.rect("w", 300, 30, 16, 190, "slate", r=4); c.crate("a", 214, 74, 90, 44, "slate", "stiff"); c.crate("z", 260, 176, 44, 40, "amber", "soft"); c.crate("b", 190, 176, 90, 44, "sand", "you"); c.text("fa", 90, 80, "", 15, "coral"); c.text("fb", 80, 182, "", 15, "mint")
    c.frame("In a crash, the same energy has to go somewhere. A stiff car stops in almost no distance.", {"a": {"x": 254}, "at": {"x": 254}})
    c.frame("Energy = force × distance. Stop in **a tenth of a meter**, and 100,000 joules need a million newtons. That crushes people.", tx(fa="1,000,000 N"))
    c.frame("Let the front fold up over **1 meter**, and the force drops to a tenth. That's what **crumple zones** do.", mg({"z": {"x": 284}, "zt": {"o": 0}, "b": {"x": 222}, "bt": {"x": 222}}, tx(fb="100,000 N")))
    q4 = Ch("crumple-q", "Why do modern cars fold up so easily at the front?", ["A longer stop means less force on you", "A folded car weighs less in the crash", "Soft metal makes the car stop sooner"], "The energy is the same either way. More distance, less force.", ["Its mass doesn't change.", "Stopping sooner is what hurts."])
    rule = Z("rule", "Kinetic energy is half the mass times the speed {{squared}}. To soak it up gently, spread it over more {{distance}}.", ["doubled", "weight"], "½ × m × v². And force = energy ÷ distance.")
    back = Ch("answer", "How much more energy does the 60 mph crash have than the 30 mph one?", ["4 times as much", "2 times as much", "30 times as much"], "Same car, twice the speed: 2 × 2.", ["Speed counts squared.", "It's the ratio of the speeds that counts, squared."], label="Back to the wall", pic=pic("wall", 1), review=False)
    L(C, "crash", "How much worse is a crash at 60 than at 30?", 9, "💥", "work out the energy of anything moving, and say how brakes and crumple zones deal with it.",
      [p, k, q1, q2, b, q3, c, q4, rule, back],
      [Ch("p1", "Bending your knees when you land from a jump helps because…", ["you stop over a longer distance", "you hit the ground more slowly", "your legs weigh less when bent"], "Same energy, more distance, less force.", ["Your speed at touchdown is the same.", "Nothing about your weight changes."]),
       N("p2", "A 1,000 kg car at 20 m/s has 200 kJ. How many kJ at 40 m/s?", 800, "kJ", "Twice the speed, 4 times the energy."),
       N("p3", "A 2 kg hammer head moves at 10 m/s. What's its kinetic energy?", 100, "joules", "½ × 2 × 100 = 100."),
       Ch("p4", "Which has more kinetic energy?", ["1,000 kg at 20 m/s", "2,000 kg at 10 m/s", "They're the same"], "200 kJ against 100. Doubling the speed beats doubling the mass.", ["Half of 2,000 × 100 = 100,000.", "Speed counts squared, mass doesn't."]),
       TF("p5", "A bike helmet works by being too hard to break.", False, "Its foam crushes. That stretches out the stop and cuts the force on your skull."),
       Ch("p6", "Wind at twice the speed carries how much more energy in each pound of air?", ["4 times", "2 times", "The same"], "Speed squared. It's why a 100 mph storm does so much more damage than a 50 mph one.", ["Speed counts squared.", "Faster air has more energy."])],
      ("ke", "What is the kinetic energy of a moving thing?", "Half its mass × its speed squared: ½mv². Twice the speed is 4 times the energy."),
      ("crumple", "Why do cars have crumple zones?", "Same energy over a longer stopping distance means a smaller force on the people inside."))


def power(C):
    p = Sc("kettle", "The electric bill", "A space heater, a laptop and a light bulb with their wattages.")
    for i, (n, w, c) in enumerate([("space heater", "1,500 W", "coral"), ("laptop", "50 W", "sky"), ("LED bulb", "10 W", "amber")]):
        p.crate("c%d" % i, 62 + 108 * i, 110, 70, 60, c, w, size=15); p.text("n%d" % i, 62 + 108 * i, 166, n, 14)
    p.text("t", 170, 226, "", 16)
    p.frame("Your electric bill is up. You suspect the heater, the laptop that's always on, and the lights.")
    p.frame("Each has a number of **watts** on its label. Which one is really costing you money?", tx(t="Which one costs the most?"))
    s = Sc("race", "Same work, different speed", "Two people carry the same box up. One takes 10 seconds, the other 20.")
    s.path("st", "".join(rr(60 + 34 * k, 200 - 22 * k, 34, 22 * k + 10, 2) for k in range(7)), "slate"); s.man("a", 40, 188, "mint"); s.man("b", 16, 188, "sand"); s.text("t1", 110, 50, "", 16, "mint"); s.text("t2", 110, 80, "", 16, "sand"); s.text("w", 170, 244, "each does 3,000 joules of work", 15)
    s.frame("Two people climb the same stairs. Each does 3,000 joules of work.")
    s.frame("One takes 10 seconds, the other 30. Same energy, but one delivers it faster: more **power**.", {"a": {"x": 280, "y": 46}, "b": {"x": 144, "y": 134}})
    s.frame("Power = energy ÷ time. Quick: 3,000 ÷ 10 = **300 watts**. Slow: 3,000 ÷ 30 = 100. A **watt**, W, is one joule every second.", tx(t1="3,000 ÷ 10 = 300 W", t2="3,000 ÷ 30 = 100 W"))
    q1 = N("watts", "A motor does **{=p*t} joules** of work in **{=t} seconds**. What's its power?", "=p", "watts", "{=p*t} ÷ {=t} = {=p} W.", [("=p*t*t", "Divide the joules by the seconds.")], vars={"p": [50, 100, 200], "t": [5, 10, 20]})
    q2 = Ch("same", "A small motor and a big motor each lift the same elevator to the same floor. What's different?", ["The big one does it in less time", "The big one does more useful work", "The small one uses no power at all"], "Same weight and height, same work. More power means sooner.", ["Weight × height is the same for both.", "It uses less power, for longer."])
    h = Sc("scale", "How big is a watt?", "Bars: a person working steadily 100 watts, a horse 750, a car engine 100,000.")
    for i, (n, v, c) in enumerate([("LED bulb", "10 W", "amber"), ("you, pedaling steadily", "100 W", "mint"), ("a horse, or 1 horsepower", "750 W", "sand"), ("space heater", "1,500 W", "coral"), ("car at full throttle", "150,000 W", "sky")]):
        h.ball("b%d" % i, 40, 46 + 42 * i, [5, 8, 12, 14, 19][i], c); h.text("n%d" % i, 70, 51 + 42 * i, n, 15, anchor="start"); h.text("v%d" % i, 322, 51 + 42 * i, v, 15, anchor="end")
    h.frame("A fit person can keep up about 100 watts all day: enough for ten LED bulbs, or for a fifteenth of a heater.")
    h.frame("A car flat out makes 150,000 watts, or 150 **kilowatts** (kW). That's 200 horses.")
    q3 = Ch("bike-toast", "A toaster needs 1,000 watts. How many fit people on generator bikes would it take to run it?", ["About 10", "About 1", "About 100"], "Each gives about 100 watts: 1,000 ÷ 100 = 10.", ["One person manages only a tenth of that.", "That would be 10,000 watts."])
    k = Sc("kwh", "What you really pay for", "Working: heater 1.5 kilowatts for 8 hours is 12 kilowatt-hours. Laptop 0.05 for 24 hours is 1.2. Bulb 0.01 for 10 hours is 0.1.")
    k.text("h", 170, 40, "power × time = energy", 18, "mint")
    for i, (a, b_, c) in enumerate([("heater", "1.5 kW × 8 h", "12 kWh"), ("laptop", "0.05 kW × 24 h", "1.2 kWh"), ("bulb", "0.01 kW × 10 h", "0.1 kWh")]):
        k.text("a%d" % i, 20, 96 + 40 * i, a, 16, anchor="start", o=0 if i else None); k.text("b%d" % i, 100, 96 + 40 * i, b_, 16, anchor="start", o=0 if i else None); k.text("c%d" % i, 322, 96 + 40 * i, c, 17, "amber", anchor="end", o=0 if i else None)
    k.text("p", 170, 236, "", 16)
    k.frame("The meter counts energy, not power: watts × time. A 1.5-kilowatt heater for 8 hours is 12 **kilowatt-hours** (kWh).")
    k.frame("The laptop runs all day and still uses only 1.2. The bulb, a tenth of one.", show("a1", "b1", "c1", "a2", "b2", "c2"))
    k.frame("At about 17 cents per kWh, the heater costs roughly **2 dollars a day**. The laptop, 20 cents. The bulb, 2 cents.", tx(p="heater: about $2 a day"))
    q4 = N("kwh-q", "A **{=w} kW** heater runs for **{=h} hours**. How many kilowatt-hours is that?", "=w*h", "kWh", "{=w} × {=h} = {=w*h} kWh.", vars={"w": [1, 1.5, 2], "h": [4, 6, 10]})
    q5 = Ch("cost", "Which uses more energy?", ["A 2,000 W oven for 1 hour", "A 100 W TV for 10 hours", "A 10 W bulb for 100 hours"], "2 kWh, against 1 and 1.", ["0.1 kW × 10 h = 1 kWh.", "0.01 kW × 100 h = 1 kWh."])
    rule = Z("rule", "Power is energy divided by {{time}}. One watt is one {{joule}} per second. Your bill counts power {{times}} hours.", ["mass", "newton"], "1 kWh is 1,000 watts for one hour.")
    back = Ch("answer", "So which one is running up the bill?", ["The space heater", "The laptop", "The lights"], "Anything that makes heat needs the most power by far.", ["Even always on, it's a tenth of the heater.", "LED bulbs hardly count."], label="Back to the bill", review=False)
    L(C, "power", "What's really running up your electric bill?", 8, "🔌", "tell energy from power, and work out what an appliance uses.",
      [p, s, q1, q2, h, q3, k, q4, q5, rule, back],
      [N("p1", "A crane lifts a 10,000 N load 6 meters in 30 seconds. What's its power in watts?", 2000, "watts", "60,000 J ÷ 30 s = 2,000 W."),
       Ch("p2", "“The battery stores 60 kilowatts.” What's wrong with that?", ["Kilowatts say how fast, not how much", "Batteries can't be measured in numbers", "Kilowatts are only for car engines"], "Storage is energy: kilowatt-**hours**.", ["They can: in kWh.", "Anything that delivers energy has a power."]),
       N("p3", "An electric car's battery holds 60 kWh. The charger gives 10 kW. How many hours to fill it from empty?", 6, "hours", "60 ÷ 10 = 6."),
       Ch("p4", "Running up the stairs instead of walking takes…", ["about the same energy, but more power", "much more energy, but the same power", "less energy and also less power"], "Same height, less time.", ["The climb costs the same.", "You go faster, so more power."]),
       TF("p5", "A 1,000 W microwave for 3 minutes uses less energy than a 2,000 W oven for 30 minutes.", True, "Less power **and** far less time: a twentieth as much."),
       N("p6", "A 100 W fan runs for 10 hours. How many kWh?", 1, "kWh", "0.1 kW × 10 = 1.")],
      ("power", "What's the difference between energy and power?", "Power is how fast energy is used: energy ÷ time. 1 watt = 1 joule per second."),
      ("kwh", "What is a kilowatt-hour?", "An amount of energy: 1,000 watts for one hour. It's what your electric bill counts."))


def gas(C):
    p = Sc("tank", "A dollar of gas", "A gas tank and a car.")
    p.ground(190); p.car("c", 220, 171, "sand", scale=1.3); p.path("pm", rr(50, 100, 50, 90, 6) + rr(58, 110, 34, 22, 3), "sky"); p.path("hs", "M100 130C130 130 120 170 176 168", "white", line=3); p.text("t", 170, 236, "10 dollars of gas", 16)
    p.frame("You put 10 dollars of gas in the tank. Gas holds a lot of energy.")
    p.frame("How many of those 10 dollars actually push the car forward?", tx(t="? dollars reach the road"))
    f = Sc("flow", "Where it goes", "Of 10 dollar coins of energy, about 6 leave as heat, 1 is lost in engine and gears, and about 2 to 3 reach the wheels.")
    def coins(id, x, y, n, c, o=None): f.dots(id, [[x + 22 * (j % 5), y + 22 * (j // 5)] for j in range(n)], n, 9, c, "$", o=o)
    coins("all", 26, 60, 10, "amber"); f.text("ta", 70, 126, "in the gas", 14)
    coins("h", 200, 40, 6, "coral", 0); f.text("th", 200, 102, "heat, out the back", 14, "coral", anchor="middle", o=0); f.ids["th"]["x"] = 244
    coins("g", 200, 128, 2, "slate", 0); f.text("tg", 256, 133, "rubbing, idling", 14, anchor="start", o=0); f.ids["tg"]["x"] = 240
    coins("w", 200, 190, 2, "mint", 0); f.text("tw", 240, 195, "to the wheels", 14, "mint", anchor="start", o=0)
    f.frame("Burning gas makes **heat**. An engine can only turn part of that heat into motion.")
    f.frame("About 6 of your 10 dollars leave as heat, through the exhaust and the radiator.", show("h", "th"))
    f.frame("Another 2 go to rubbing inside the engine and gears, and to idling at lights. Only about **2 dollars** reach the wheels.", show("g", "tg", "w", "tw"))
    q1 = Ch("where", "A car engine is hot to the touch after a drive. What does that tell you?", ["Much of the fuel's energy became heat", "The engine made extra energy as heat", "The engine is working at its very best"], "Heat you can feel is energy that didn't push the car.", ["Energy is never made, only changed.", "Every bit of heat that leaves is a loss."])
    e = Sc("eff", "Efficiency", "Useful energy out divided by energy in. A gas car 20 percent, an electric motor 90 percent, an LED 40, an old bulb 5.")
    for i, (n, v, c) in enumerate([("gas car", 20, "sand"), ("electric car", 80, "mint"), ("LED bulb", 40, "amber"), ("old light bulb", 5, "coral")]):
        y = 74 + 40 * i; e.text("n%d" % i, 116, y + 5, n, 14, anchor="end", o=0 if i else None); e.rect("k%d" % i, 126, y - 10, 150, 22, "slate", r=6, o=0 if i else .5); e.rect("b%d" % i, 126, y - 10, max(9, 1.5 * v), 22, c, r=5, o=0 if i else None); e.text("v%d" % i, 326, y + 5, "%d%%" % v, 15, anchor="end", o=0 if i else None)
    e.text("h", 170, 36, "useful energy out ÷ energy in", 16, "mint")
    e.frame("The share that does what you want is the **efficiency**. 2 dollars out of 10 is 20%.")
    e.frame("An electric car sends about 80% of its battery's energy to the wheels. A good LED turns about 40% of its electricity into light. An old hot bulb managed 5%.", mg(*[{k + str(i): {"o": .5 if k == "k" else 1} for k in "nkbv"} for i in (1, 2, 3)]))
    e.frame("The rest is never lost. It ends up as **heat**. That's why efficient things run cool.")
    q2 = N("eff-q", "A motor takes in **{=i} J** and does **{=i*p/100} J** of useful work. What's its efficiency, in percent?", "=p", "%", "{=i*p/100} ÷ {=i} = {=p/100}, or {=p}%.", vars={"i": [100, 200, 1000], "p": [50, 80, 90]})
    q3 = N("out", "A pump is **50% efficient** and uses **{=w} watts**. How many watts go into moving water?", "=w/2", "watts", "Half of {=w}.", vars={"w": [200, 400, 1000]})
    c = Sc("chain", "Links in a chain", "Two steps, each half efficient: 100 becomes 50, then 25.")
    for i, (x, v) in enumerate([(56, 100), (170, 50), (284, 25)]):
        c.ball("b%d" % i, x, 120, 14 + v * .24, "amber", str(v), size=16, o=0 if i else None)
        if i: c.arrow("a%d" % i, x - 72, 120, 30, 0, "white", o=0); c.text("t%d" % i, x - 57, 170, "keeps half", 14, o=0)
    c.text("s", 170, 224, "", 17, "mint")
    c.frame("Most machines are chains: engine, gears, wheels. Say each link keeps half of what it gets.")
    c.frame("100 in, 50 out of the first link. The second gets 50 and keeps 25.", show("a1", "t1", "b1", "a2", "t2", "b2"))
    c.frame("So efficiencies **multiply**: a half of a half is a quarter. Fewer links waste less.", tx(s="0.5 × 0.5 = 0.25"))
    q4 = N("chain-q", "A generator is 50% efficient and the pump it runs is **{=p}%** efficient. What percent of the fuel's energy moves water?", "=p/2", "%", "Half of {=p}% is {=p/2}%.", [("=p+50", "The pump only gets half to start with, so multiply.")], vars={"p": [40, 60, 80]})
    q5 = Ch("heater", "How efficient is an electric space heater at making heat?", ["Nearly 100%", "About 50%", "About 20%"], "Everything ends as heat, and here heat is what you want.", ["What would the other half turn into? Heat.", "Waste is always heat, so a heater can't waste much."])
    rule = Z("rule", "Efficiency is useful energy {{out}} divided by energy {{in}}. The rest ends up as {{heat}}.", ["down", "mass"], "In a chain of machines, the efficiencies multiply.")
    back = Ch("answer", "So how much of your 10 dollars of gas moves the car?", ["About 2 dollars", "About 5 dollars", "About 9 dollars"], "The rest mostly heats the air. A better engine gets 3.", ["Only the best power stations get past half.", "Electric motors do. Gas engines can't."], label="Back to the pump", review=False)
    L(C, "gas", "How much of your gas money moves the car?", 8, "⛽", "work out an efficiency, and say where the rest of the energy goes.",
      [p, f, q1, e, q2, q3, c, q4, q5, rule, back],
      [N("p1", "A 100 W old bulb gives 5 W of light. How many watts of heat?", 95, "watts", "100 − 5 = 95."),
       Ch("p2", "Which phone charger is more efficient?", ["The one that stays cool", "The one that gets hot", "The one that is bigger"], "Warmth is wasted energy leaving.", ["That warmth came out of your outlet.", "Size doesn't tell you."]),
       N("p3", "You eat 400 Calories of food energy. Your muscles are about 25% efficient. How many Calories become work?", 100, "Calories", "A quarter of 400. The rest warms you up."),
       TF("p4", "With good enough engineering, a machine could be 120% efficient.", False, "It would have to make energy from nothing."),
       Ch("p5", "An electric car recovers energy when it slows down by…", ["using its motor as a generator", "cooling its brakes with air", "coasting with the motor off"], "Motion turns back into electricity instead of heating brake pads.", ["That throws the heat away faster.", "Coasting saves some energy, but it doesn't put any back."]),
       N("p6", "A solar panel is 20% efficient. 1,000 W of sunlight falls on it. How many watts of electricity?", 200, "watts", "A fifth of 1,000.")],
      ("efficiency", "What is efficiency?", "Useful energy out ÷ energy in. The rest becomes heat."),
      ("eff-chain", "Two machines in a row are 50% and 80% efficient. How efficient are they together?", "0.5 × 0.8 = 0.4: 40%. Efficiencies multiply."))


def egg(C):
    p = Sc("egg", "Catch it", "An egg caught in stiff hands breaks. Caught with a soft, giving motion it survives.")
    p.path("h", "M130 168Q170 210 210 168", "sand", line=14); p.path("eg", "M0 -18C10 -18 14 0 14 6A14 14 0 0 1 -14 6C-14 0 -10 -18 0 -18Z", "white", x=170, y=50); p.arrow("v", 170, 76, 0, 44, "amber"); p.text("t", 170, 240, "Will it break?", 16)
    p.frame("Someone tosses you an egg.")
    p.frame("Catch it with stiff hands and it breaks.", {"eg": {"y": 160}, "v": {"o": 0}, "t": {"text": "crack"}})
    p.frame("Move your hands back with it, and it's fine. Same egg, same speed. What did you change?", {"h": {"y": 24}, "eg": {"y": 184}, "t": {"text": "safe"}})
    m = Sc("mom", "How hard is it to stop?", "Momentum is mass times speed. A slow truck and a fast baseball compared.")
    m.ground(120, 14, 326, "g0"); m.truck("t", 60, 101, "sky"); m.arrow("tv", 112, 98, 34, 0, "amber"); m.ball("b", 60, 190, 8, "white"); m.arrow("bv", 78, 190, 110, 0, "amber"); m.text("a1", 236, 88, "", 15); m.text("a2", 236, 112, "", 17, "mint"); m.text("b1", 252, 186, "", 15); m.text("b2", 252, 210, "", 17, "mint")
    m.frame("What's harder to stop: a truck creeping at 1 m/s, or a baseball at 40 m/s? Mass and speed both count.")
    m.frame("Multiply them: **momentum = mass × speed**. Truck: 5,000 kg × 1. Ball: 0.15 kg × 40.", tx(a1="5,000 × 1", a2="= 5,000", b1="0.15 × 40", b2="= 6"))
    m.frame("The truck has 800 times as much. Momentum says how much push, for how long, it takes to stop something.")
    q1 = N("mom-q", "A skater of **{=m} kg** glides at **{=v} m/s**. What's their momentum?", "=m*v", "kg·m/s", "{=m} × {=v} = {=m*v}.", vars={"m": [50, 60, 80], "v": [2, 5, 10]})
    i = Sc("imp", "Force × time", "Two ways to stop the same egg: a tall thin block of force for a short time, a low wide block for a long time. Same area.")
    X, Y = i.axes("a", (0, 10), (0, 10), (0, 5, 10), (0, 5, 10), xname="time", yname="force", xl=(), yl=())
    i.path("s", rr(X(1), Y(9), X(2) - X(1), Y(0) - Y(9) - 1, 3), "coral"); i.path("l", rr(X(1), Y(1), X(10) - X(1), Y(0) - Y(1) - 1, 3), "mint", o=0); i.path("lim", "M{} {}H{}".format(f1(X(0)), f1(Y(4)), f1(X(10))), "amber", line=2, o=0); i.text("lt", 300, Y(4) - 8, "the shell breaks", 13, "amber", anchor="end", o=0); i.text("st", X(2) + 8, Y(8), "stiff hands", 14, "coral", anchor="start"); i.text("gt", 216, Y(1) - 8, "giving hands", 14, "mint", o=0)
    i.frame("To take away an egg's momentum you need force × time. Stiff hands stop it at once, so the **force** is huge.")
    i.frame("Give with it, and the stop lasts 9 times as long. The force is 9 times smaller. **Same area**, same momentum gone.", show("l", "gt"))
    i.frame("The shell only cares about the force. Stay under its limit and it lives.", show("lim", "lt"))
    q2 = N("time", "Stopping a ball takes **{=f*2} N** for 0.1 seconds. What force does it take if you stretch the stop to **0.{=2} seconds**?", "=f", "newtons", "Twice the time, half the force.", vars={"f": [50, 100, 200]})
    q3 = Ch("airbag", "How does an airbag protect you?", ["It makes your stop last longer", "It pushes you back into your seat", "It takes away some of your mass"], "A few hundredths of a second longer, and the force on your head is many times less.", ["It lets you sink in while the gas leaks out.", "Your momentum is the same."])
    c = Sc("coll", "Momentum gets passed on", "A moving cart hits a still one of the same mass. They stick and move off at half the speed.")
    c.ground(170); A = c.crate("a", 60, 146, 48, color="sky", text="1 kg"); B = c.crate("b", 200, 146, 48, color="sand", text="1 kg"); c.arrow("v", 92, 146, 60, 0, "amber"); c.text("vl", 122, 128, "4 m/s", 15, "amber"); c.text("m", 170, 220, "momentum: 4 + 0 = 4", 17, "mint"); c.text("n", 170, 60, "", 16)
    c.frame("Forces come in equal pairs. So when two things collide, whatever momentum one loses, the other **gains**. The total can't change.")
    c.frame("A 1 kg cart at 4 m/s hits a still one, and they stick. Total momentum was 4, so it's still 4, now shared by 2 kg.", mg(A.at(210), B.at(258), {"v": {"o": 0}, "vl": {"o": 0}}, tx(m="momentum: still 4")))
    c.frame("4 = 2 kg × **2 m/s**. Twice the mass, half the speed.", mg({"v": {"o": 1, "x": 262, "y": 100, "s": .7}, "vl": {"o": 1, "x": 278, "y": 84, "text": "2 m/s"}}))
    q4 = N("stick", "A **1 kg** cart at **{=v} m/s** hits a still cart of **{=m} kg** and they stick. How fast do they roll on?", "=v/(m+1)", "m/s", "Momentum {=v}, shared by {=m+1} kg: {=v} ÷ {=m+1} = {=v/(m+1)}.", [("=v/m", "Both carts move now, so count {=m+1} kg.")], vars={"v": [12, 24], "m": [1, 2, 3]})
    rule = Z("rule", "Momentum is mass × {{speed}}. Stopping it over a longer {{time}} needs less {{force}}. In a crash the total stays the same.", ["height", "color"], "Force × time = the change in momentum.")
    back = Ch("answer", "What did your moving hands change about the catch?", ["The stop took longer, so less force", "The egg arrived with less speed", "The egg's momentum got smaller"], "Its momentum was the same. You just took it away slowly.", ["It came in just as fast.", "Same mass, same speed, same momentum."], label="Back to the egg", review=False)
    L(C, "egg", "How do you catch an egg without breaking it?", 8, "🥚", "use momentum to say how hard a stop is, and what happens when things collide.",
      [p, m, q1, i, q2, q3, c, q4, rule, back],
      [Ch("p1", "Gym floors have mats so that a fall…", ["takes longer to stop", "ends at a lower speed", "has less momentum"], "More time, less force.", ["You hit the mat just as fast.", "Same body, same speed."]),
       N("p2", "A 10 kg cart at 3 m/s: what's its momentum?", 30, "kg·m/s", "10 × 3 = 30."),
       N("p3", "A 1 kg ball of clay at 6 m/s hits a still 2 kg block and sticks. How fast do they move?", 2, "m/s", "6 ÷ 3 kg = 2."),
       Ch("p4", "A cue ball hits another ball head-on and stops dead. The other ball…", ["leaves at the cue ball's speed", "leaves at half that speed", "leaves at twice that speed"], "Same mass, and all the momentum is passed on.", ["Then half the momentum would be missing.", "Then momentum would come from nowhere."]),
       TF("p5", "A loaded train at walking pace can have more momentum than a speeding car.", True, "Thousands of tons × a small speed is still enormous. That's why trains need a mile to stop."),
       Ch("p6", "A shot putter turns and stretches before letting go. The ball flies farther because…", ["the hand pushes it for longer", "the ball gets lighter as it turns", "the ball weighs less in the air"], "Force × time is the momentum the ball gets.", ["Its mass is fixed.", "Its mass is fixed too."])],
      ("momentum", "What is momentum?", "Mass × speed (with a direction). In any collision the total stays the same."),
      ("impulse", "How do airbags, mats and soft hands reduce the force of a stop?", "They make it last longer. Force × time is fixed by the momentum, so more time means less force."))


def energy_mix(C):
    p = Sc("ski", "A day on the slopes", "A ski lift going up a hill and a skier coming down.")
    p.path("h", poly((20, 214), (320, 214), (320, 200), (250, 60), (220, 60)), "white", o=.8); p.path("l", "M20 180L236 36", "slate", line=3); p.path("ch", rr(98, 128, 24, 12, 4), "sand"); p.path("cl", "M110 120V130", "white", line=2); p.man("s", 270, 86, "sky", scale=.6); p.text("t", 60, 60, "50 meters up", 15)
    p.frame("A ski lift takes you 50 meters up, and gravity brings you back. You have a mass of 80 kg with your gear.")
    steps = [p, N("m1", "How many joules does it take to lift 80 kg by 50 meters?", 40000, "joules", "800 N × 50 m = 40,000 J.", [(4000, "Use the weight, 800 N, not the 80 kg.")]),
             N("m2", "The lift does it in 100 seconds. How much power goes into you?", 400, "watts", "40,000 ÷ 100 = 400 W.", review=False),
             N("m3", "The lift's motor is 50% efficient. How many watts of electricity does it draw to give you 400 W?", 800, "watts", "Half gets through, so it needs twice as much: 800.", [(200, "It needs more than it gives, not less.")]),
             Ch("m4", "You ski down with no friction. What happens to the 40,000 J?", ["They turn into motion", "They turn into weight", "They disappear on the way"], "Height energy becomes kinetic energy.", ["Your weight doesn't change.", "Energy never disappears."], review=False),
             Ch("m5", "Your speed doubles on the steep part. The energy of your motion is now…", ["4 times as big", "2 times as big", "the same as before"], "It goes with the speed squared. So does the distance you need to stop.", ["Square the 2.", "Faster means more."]),
             Ch("m6", "You fall into deep powder instead of onto ice. Why does it hurt less?", ["You stop over a longer distance", "You land with much less energy", "Snow weighs less than ice does"], "Same energy, longer stop, smaller force.", ["You were going just as fast.", "It's about how the snow gives, not what it weighs."])]
    L(C, "energy-mix", "One day on the ski slope", 7, "⛷️", "A mixed review. After this you can follow energy, power and stopping forces through one day outdoors.", steps,
      [N("p1", "A 5 kg pumpkin sits on a porch 2 meters up. How many joules are stored?", 100, "joules", "50 N × 2 m."),
       N("p2", "A 2 kW kettle runs for half an hour in a day. How many kWh?", 1, "kWh", "2 × 0.5 = 1."),
       N("p3", "A 4 kg cat runs at 5 m/s. What's its kinetic energy? (½ × m × v²)", 50, "joules", "½ × 4 × 25 = 50."),
       Ch("p4", "A dropped ball of clay hits the floor and stays there. Its energy became…", ["heat, mostly", "height again", "more mass"], "Clay and floor warm up a tiny bit.", ["It would have to bounce for that.", "Mass doesn't change here."]),
       N("p5", "A 1 kg cart at 10 m/s sticks to a still 4 kg cart. How fast do they go?", 2, "m/s", "10 ÷ 5 kg = 2."),
       TF("p6", "A more powerful engine always does more work.", False, "It can do work faster. How much it does depends on how long it runs.")],
      ("joule", "About how much is one joule?", "The energy to lift a small apple 1 meter: 1 newton × 1 meter."))


def build(C):
    C.unit("energy", "Energy", "What it takes to lift, move, stop and run things, and where all of it goes.")
    for f in (stairs, coaster, crash, power, gas, egg, energy_mix): f(C)
