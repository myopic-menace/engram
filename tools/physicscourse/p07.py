"""Unit 7 · Heat: temperature, conduction, expansion, radiation, heat pumps, engines."""
from phys import *


def pie_heat(C):
    p = Sc("pie", "Same oven, same temperature", "An apple pie from the oven: the crust is fine to bite, the filling burns.")
    p.path("cr", "M60 150Q170 70 280 150L262 176H78Z", "sand"); p.path("fl", "M78 176H262L248 206H92Z", "coral"); p.text("a", 170, 136, "crust", 16, "ink"); p.text("b", 170, 197, "filling", 16, "ink"); p.text("t", 170, 60, "both at 180 °F", 17, "amber"); p.text("u", 170, 240, "", 15, "coral")
    p.frame("A pie comes out of the oven and cools for a while. Crust and filling are now at the same temperature. You take a bite.")
    p.frame("The crust is pleasant. The filling **burns** your tongue. How can two things at the same temperature be so different?", tx(u="ouch"))
    a = Sc("jig", "What temperature is", "Atoms jiggle a little in something cold, and a lot in something hot.")
    base = [[60 + 30 * c, 90 + 30 * r_] for r_ in range(4) for c in range(3)]; import random; rnd = random.Random(4); hot = [[f1(230 + 30 * c + rnd.uniform(-9, 9)), f1(90 + 30 * r_ + rnd.uniform(-9, 9))] for r_ in range(4) for c in range(3)]
    a.dots("c", base, 12, 8, "sky"); a.dots("h", hot, 12, 8, "coral"); a.path("w1", "".join("M{} {}l5 0M{} {}l-5 0".format(x + 11, y, x - 11, y) for x, y in base), "sky", line=2, o=.7); a.path("w2", "".join("M{} {}l9 -5M{} {}l-9 5".format(x + 9, y - 6, x - 9, y + 6) for x, y in hot), "coral", line=2.5, o=.9); a.text("t1", 90, 50, "cold: slow jiggle", 15, "sky"); a.text("t2", 260, 50, "hot: wild jiggle", 15, "coral"); a.text("u", 170, 236, "", 15)
    a.frame("The atoms in everything are always jiggling. **Temperature** says how hard each one jiggles, on average.")
    a.frame("**Heat** is energy on the move from hot to cold. How much energy a thing holds depends on its temperature **and** on how much stuff there is, and what kind.", tx(u="temperature is not the same as energy"))
    q1 = Ch("spark", "A sparkler's sparks are at 2,000 °F, yet they don't burn your hand. Why not?", ["Each is tiny, so it holds little energy", "Each is cooler than the skin it lands on", "Each one bounces off before it touches"], "Very hot, but hardly any stuff. A cup of tea is far cooler and far more dangerous.", ["They really are glowing hot.", "They do touch you."])
    h = Sc("spec", "Water is greedy", "Energy to warm one kilogram by one degree Celsius: water 4,200 joules, wood 1,700, stone 800, iron 450.")
    for i, (n, v, c) in enumerate([("water", 4200, "sky"), ("wood", 1700, "sand"), ("stone", 800, "slate"), ("iron", 450, "slate")]): h.text("n%d" % i, 70, 76 + 40 * i, n, 15, anchor="end"); h.rect("b%d" % i, 82, 60 + 40 * i, v * .042, 22, c, r=5); h.text("v%d" % i, 90 + v * .042, 76 + 40 * i, "{:,} J".format(v), 14, "mint", anchor="start")
    h.text("t", 170, 36, "to warm 1 kg by 1 °C", 15, "amber")
    h.frame("How much energy does it take to warm a kilogram of something by one degree? For water, about **4,200 joules**.")
    h.frame("Iron needs only a ninth of that. This number is called **specific heat**. Water's is higher than almost anything's: slow to warm, slow to cool, and full of energy when hot.")
    h.frame("Pie filling is mostly water. Crust is mostly dry flour and air. Same temperature, but the filling has far more energy to hand to your tongue.")
    q2 = N("kettle", "Warming 1 kg of water by 1 °C takes about 4 kJ. How many kJ to warm **{=m} kg** by **{=t} °C**?", "=4*m*t", "kJ", "4 × {=m} × {=t} = {=4*m*t}.", [("=4*t", "That's for one kilogram.")], vars={"m": [2, 3, 5], "t": [10, 20, 50]})
    q3 = Ch("sea", "Why are winters milder on the coast than far inland?", ["The sea holds a lot of heat and gives it back", "The sea makes its own heat from its waves", "The sea is closer to the sun than the land"], "All summer it soaks up energy, all winter it lets it out.", ["Waves add next to nothing.", "The sun is 93 million miles off either way."])
    m = Sc("mix", "Hot meets cold", "One liter at 80 degrees mixed with one liter at 20 gives two liters at 50.")
    m.rect("a", 40, 90, 60, 80, "coral", r=8); m.text("ta", 70, 74, "80°", 17, "coral"); m.rect("b", 130, 90, 60, 80, "sky", r=8); m.text("tb", 160, 74, "20°", 17, "sky"); m.rect("c", 236, 60, 76, 110, "amber", r=8, o=0); m.text("tc", 274, 46, "50°", 18, "amber", o=0); m.text("p", 115, 136, "+", 20); m.text("e", 213, 136, "=", 20); m.text("t", 170, 214, "1 liter and 1 liter of water", 15)
    m.frame("Mix hot and cold water. Heat flows one way only, from hot to cold, until both are the same.")
    m.frame("Equal amounts meet in the middle: **50 degrees**. What the hot one loses, the cold one gains.", show("c", "tc"))
    q4 = N("mixq", "You mix 1 liter of water at **{=h} °C** with 1 liter at **{=c} °C**. What temperature do you get?", "=(h+c)/2", "°C", "Equal amounts meet halfway.", [("=h+c", "Mixing can't make it hotter than the hot one.")], vars={"h": [60, 80, 90], "c": [10, 20]})
    rule = Z("rule", "{{Temperature}} is how hard the atoms jiggle. Heat is {{energy}} moving from hot to cold. Water takes a {{lot}} of it to warm up.", ["Weight", "matter", "little"], "Energy = mass × specific heat × degrees.")
    back = Ch("answer", "So why does the filling burn you and the crust doesn't?", ["It holds far more energy per bite", "It is at a higher temperature", "It is stickier, so it feels hotter"], "Stickiness doesn't help either: it stays in place and keeps delivering.", ["Both are at 180.", "It clings, but that's the smaller part."], label="Back to the pie", review=False)
    L(C, "pie", "Why does pie filling burn when the crust doesn't?", 8, "🥧", "tell heat from temperature, and work out the energy it takes to warm something.",
      [p, a, q1, h, q2, q3, m, q4, rule, back],
      [Ch("p1", "Which holds more heat energy?", ["A warm bathtub", "A boiling cup of tea", "They hold the same"], "Less hot, but hundreds of times as much water.", ["Hotter, but tiny.", "The amounts are very different."]),
       TF("p2", "A metal railing at 40 °F is colder than the wooden bench beside it all day long.", False, "Same air, same temperature. The metal just takes heat from your hand faster."),
       Ch("p3", "Why is water used to cool car engines?", ["It carries off a lot of heat per liter", "It never gets warmer than your hand", "It is lighter than any other liquid"], "High specific heat makes it a great heat truck.", ["It runs near boiling.", "Oil and gasoline are lighter."]),
       N("p4", "A 50 kg iron stove and 50 kg of water warm by the same amount. The water takes 9 kWh. About how many does the iron take?", 1, "kWh", "Iron needs a ninth as much per kilogram."),
       N("p5", "2 kg of water warms by 5 °C. At 4 kJ per kg per degree, how many kJ is that?", 40, "kJ", "4 × 2 × 5."),
       Ch("p6", "Heat always flows on its own from…", ["hotter to colder", "bigger to smaller", "heavier to lighter"], "Whatever the size or weight.", ["A tiny hot nail warms a big cold bucket.", "Weight has no say."])],
      ("temp-heat", "What's the difference between temperature and heat?", "Temperature is how hard the atoms jiggle on average. Heat is energy moving from something hot to something cold."),
      ("specific-heat", "Why is water so good at storing heat?", "It has a high specific heat: 1 kg takes about 4,200 joules per degree, several times more than stone or metal."))


def insulation(C):
    p = Sc("tile", "Cold tile, warm rug", "Bare feet, one on tile and one on a rug, in the same room.")
    p.rect("t", 14, 170, 156, 40, "slate", r=3); p.rect("r", 170, 170, 156, 40, "sand", r=3); foot = "M0 0H54Q62 0 60 -10Q48 -18 26 -20V-64H0Z"; p.path("f1", foot, "coral", x=60, y=168); p.path("f2", foot, "coral", x=220, y=168); p.text("a", 92, 196, "tile", 16); p.text("b", 248, 196, "rug", 16, "ink"); p.text("u", 170, 240, "both are at 68 °F", 16, "amber")
    p.frame("Step out of bed onto the tile floor: freezing. Step onto the rug: cozy.")
    p.frame("Put a thermometer on each. Both read **68 degrees**. Your feet are lying to you. What are they really feeling?")
    c = Sc("bar", "Handing heat along", "Heat moves along a bar from a hot end to a cold end, jiggle by jiggle.")
    c.path("fi", FIRE, "coral", x=50, y=190, scale=.8); ps = [[70 + 26 * k, 110 + 18 * j] for k in range(10) for j in range(2)]; c.rect("b", 52, 94, 268, 50, "slate", r=6, o=.5); c.dots("d", ps, 20, 7, "sky"); c.dots("h", ps, 4, 7.5, "coral"); c.arrow("a", 120, 74, 90, 0, "amber"); c.text("t", 165, 60, "heat flows", 15, "amber"); c.text("u", 170, 230, "", 15)
    c.frame("Heat one end of a bar. The atoms there jiggle hard and bump their neighbors.")
    c.frame("Those bump the next ones, and the jiggle passes down the bar. That's **conduction**.", {"h": {"n": 12}})
    c.frame("Metal passes it on fast, because it has loose electrons that carry energy. Wood, wool and air pass it on slowly.", mg({"h": {"n": 20}}, tx(u="copper: over 1,000 times faster than wood")))
    q1 = Ch("feet", "Why does tile feel colder than a rug at the same temperature?", ["It takes heat from your foot faster", "It is really a few degrees colder", "It blows cool air onto your foot"], "Your skin senses how fast it loses heat, not the temperature of the floor.", ["The thermometer says otherwise.", "Nothing's blowing."])
    w = Sc("wall", "Four things decide", "A wall with warm air at 20 degrees inside and 0 outside. Thicker insulation lets less heat through.")
    w.rect("i", 14, 50, 110, 150, "coral", r=4, o=.35); w.rect("o", 216, 50, 110, 150, "sky", r=4, o=.35); w.rect("o2", 172, 50, 48, 150, "sky", r=1, o=.35); w.rect("w", 130, 44, 40, 162, "sand", r=3); w.rect("w2", 170, 44, 40, 162, "sand", r=3, o=0); w.text("ti", 68, 80, "20 °C", 17); w.text("to", 271, 80, "0 °C", 17); w.arrow("a", 60, 124, 210, 0, "amber"); w.arrow("b", 60, 160, 210, 0, "amber"); w.text("t", 170, 236, "2 watts through each m²", 15, "amber")
    w.frame("Heat leaks through a wall in winter. More leaks if the wall is **bigger**, if it's **colder** out, if the wall is **thinner**, or if its stuff conducts well.")
    w.frame("Double the thickness of the insulation, and **half** as much heat gets through.", mg(show("w2"), hide("b", "o2"), tx(t="twice as thick: 1 watt")))
    w.frame("The label on insulation says how well it blocks heat: its **R-value**. R-20 lets through half as much as R-10. Layers simply add up.")
    q2 = N("leak", "A wall leaks **{=q} watts** when it's 10 degrees colder outside. How many watts leak when it's **{=10*k} degrees** colder?", "=q*k", "watts", "{=k} times the difference, {=k} times the leak.", vars={"q": [200, 300, 500], "k": [2, 3]})
    q3 = N("rval", "An attic has **R-{=r}**. Heat leaks out at **{=l} watts**. You add layers until it's **R-{=r*k}**. How many watts leak now?", "=l/k", "watts", "{=k} times the R-value, {=l} ÷ {=k} = {=l/k} watts.", vars={"r": [10, 15], "k": [2, 3], "l": [600, 1200]})
    a = Sc("fluff", "The secret is trapped air", "Wool fibers with pockets of still air between them.")
    import random; rn = random.Random(7); a.path("f", "".join("M{} {}q{} {} {} {}t{} {}".format(rn.randint(40, 250), rn.randint(60, 180), rn.randint(-20, 40), rn.randint(-40, 40), rn.randint(20, 40), rn.randint(-20, 20), rn.randint(10, 30), rn.randint(-20, 20)) for _ in range(34)), "sand", line=3); a.dots("d", [[70, 90], [120, 70], [170, 110], [230, 80], [270, 130], [90, 150], [150, 160], [210, 160], [250, 180]], 9, 10, "sky", o=0); a.text("t", 170, 230, "wool, close up", 15)
    a.frame("The best cheap insulator is still **air**. The trouble is keeping it still: loose air flows, and carries heat with it. That's **convection**.")
    a.frame("So wool, feathers, foam and fiberglass all do one job: hold air in pockets too small to flow. A flattened or soaked jacket has lost its air, and its warmth.", mg(show("d"), tx(t="little pockets of still air")))
    q4 = Ch("ice", "You wrap an ice block in a thick wool blanket. What happens?", ["It melts more slowly", "It melts more quickly", "It melts at the same rate"], "A blanket doesn't make heat. It slows heat down, in or out.", ["Blankets don't warm things. They only slow the flow.", "Less heat gets in."])
    rule = Z("rule", "Heat moves through solids by {{conduction}}. Twice the insulation lets through {{half}} the heat. Most insulation works by holding still {{air}}.", ["radiation", "twice", "water"], "Cold never comes in. Heat leaks out.")
    back = Ch("answer", "What do your feet feel on the cold tile?", ["How fast heat is leaving them", "The exact temperature of the tile", "How much the tile weighs on them"], "Socks slow the flow, and the same tile feels fine.", ["Then the rug would feel the same.", "You're the one doing the pressing."], label="Back to the bathroom", review=False)
    L(C, "insulation", "Why does tile feel colder than a rug?", 9, "🧦", "work out how insulation changes a heat leak, and say why metal feels cold.",
      [p, c, q1, w, q2, q3, a, q4, rule, back],
      [Ch("p1", "Why do pans have wooden or plastic handles?", ["They pass heat along slowly", "They are cold to begin with", "They weigh less than steel"], "Heat takes ages to reach your hand.", ["They're at room temperature like the pan was.", "Weight isn't the point."]),
       N("p2", "A window leaks 100 W. You swap in one with 4 times the R-value. How many watts leak?", 25, "watts", "100 ÷ 4."),
       TF("p3", "Double-pane windows work because of the gap between the panes.", True, "Glass conducts well. The still gas in between does the insulating."),
       Ch("p4", "Lowering your thermostat from 20 to 15 °C when it's 0 °C outside cuts heat loss by…", ["a quarter", "a half", "nothing"], "The difference falls from 20 to 15 degrees.", ["That would take 10 °C inside.", "Loss follows the difference, so it does help."]),
       Ch("p5", "Why does a fan feel cool in a warm room?", ["It blows away the warm air by your skin", "It chills the air as it passes the blades", "It pushes the heat of the room outside"], "Fresh air takes heat, and sweat, off you faster. It does nothing for an empty room.", ["The motor even warms it a little.", "The heat stays in the room."]),
       Ch("p6", "A steel stud in an insulated wall is a problem because it…", ["gives heat a fast path out", "makes the wall too heavy", "soaks the wool with water"], "Builders call it a thermal bridge.", ["The wall can take it.", "Not directly."])],
      ("cold-tile", "Why does metal or tile feel colder than wood at the same temperature?", "It conducts heat away from your skin faster. You feel the rate of heat loss, not the temperature."),
      ("insulator", "How do wool, foam and fiberglass insulate?", "They trap air in small pockets so it can't flow. Still air conducts heat very slowly."))


def expansion(C):
    p = Sc("gap", "A gap in the bridge", "A bridge deck with a toothed metal joint and a gap between its sections.")
    teeth = lambda x, s_: "".join(rr(x + (0 if s_ > 0 else -24), 110 + 24 * k + (0 if s_ > 0 else 12), 24, 9, 2) for k in range(4))
    p.rect("a", 14, 104, 126, 104, "slate", r=3); p.rect("b", 200, 104, 126, 104, "slate", r=3); p.path("t1", teeth(140, 1), "white"); p.path("t2", teeth(200, -1), "sand"); p.text("t", 170, 76, "seen from above", 15); p.text("u", 170, 240, "", 15, "amber")
    p.frame("Drive over a long bridge and you hear it: *ka-dunk*. There's a gap in the road, with steel teeth across it.")
    p.frame("On a cold winter day the gap is wide. In July it's nearly shut. Who's moving the bridge?", mg({"b": {"x": -20}, "t2": {"x": -20}}, tx(u="July: the gap closes")))
    a = Sc("grow", "Hot things grow", "Atoms in a bar jiggle harder when hot and take more room, so the bar gets longer.")
    pts = lambda sp: [[f1(60 + sp * c), 100 + 26 * r_] for r_ in range(3) for c in range(7)]
    a.dots("c", pts(28), 21, 9, "sky"); a.dots("h", pts(33), 21, 9, "coral", o=0); a.path("m", "M48 70V180M240 70V180", "white", line=2, o=.6); a.text("t", 170, 216, "cool", 16)
    a.frame("Each atom in steel jiggles in its own spot.")
    a.frame("Heat it, and each jiggles wider and shoves its neighbors a little farther off. The whole bar gets **longer**.", mg(hide("c"), show("h"), tx(t="hot (drawn far too big)")))
    a.frame("It's a tiny change: steel grows about **1 millimeter for every 100 meters, for each degree** Celsius. On something long, that adds up.", tx(t="1 mm per 100 m per °C"))
    q1 = N("rail", "Steel grows 1 mm per 100 m per °C. A **{=n*100}-meter** bridge warms by **{=t} °C** from winter to summer. How many mm longer does it get?", "=n*t", "mm", "{=n} hundreds of meters × {=t} degrees = {=n*t} mm.", [("=t", "That's for 100 meters.")], vars={"n": [2, 5, 10], "t": [30, 40, 50]})
    s = Sc("stuck", "And if it can't grow?", "A rail held at both ends has nowhere to grow, so it bends sideways.")
    s.rect("w1", 14, 80, 26, 100, "slate", r=3); s.rect("w2", 300, 80, 26, 100, "slate", r=3); s.path("r", "M40 130H300", "white", line=9); s.path("r2", "M40 130C110 130 110 90 170 90S230 130 300 130", "coral", line=9, o=0); s.text("t", 170, 220, "a rail with no gaps", 15)
    s.frame("Now fix both ends so the rail can't get longer, and heat it.")
    s.frame("It pushes on the ends with **huge** force, hundreds of tons in a rail. If the ends hold, the rail buckles sideways. Trains slow down on very hot days for this.", mg(hide("r"), show("r2"), tx(t="too hot: it buckles")))
    s.frame("So engineers leave room: gaps in bridges, loops in steam pipes, sagging power lines, a strip of tar between slabs of concrete.")
    q2 = Ch("lines", "Power lines sag more on a hot day because…", ["the wires get a little longer", "the wires get a little heavier", "the poles lean toward each other"], "And workers who hang them in summer must leave slack for winter, when they tighten.", ["Same metal, same weight.", "The poles stay put."])
    b = Sc("bi", "Put it to work", "A strip of two metals. When warm, the brass side grows more, so the strip curls and breaks a contact.")
    b.path("a1", "M60 120H240", "amber", line=8); b.path("a2", "M60 128H240", "slate", line=8); b.path("b1", "M60 120Q170 118 232 170", "amber", line=8, o=0); b.path("b2", "M60 128Q166 128 224 176", "slate", line=8, o=0); b.rect("w", 40, 96, 22, 60, "slate", r=3); b.ball("k", 250, 112, 7, "mint"); b.text("n1", 150, 100, "brass grows more", 14, "amber"); b.text("n2", 150, 156, "steel grows less", 14); b.text("t", 170, 226, "cool: touching, heater on", 15, "mint")
    b.frame("Glue a strip of brass to a strip of steel. Brass grows almost **twice** as much.")
    b.frame("When it warms, the brass side gets longer and the strip has to **curl**. It lets go of the contact, and the heater clicks off. That's an old thermostat.", mg(hide("a1", "a2", "n2"), show("b1", "b2"), tx(t="warm: bent away, heater off")))
    q3 = Ch("jar", "A metal lid is stuck on a glass jar. You run hot water over it. Why does that help?", ["The metal grows more than the glass", "The glass grows more than the metal", "The water makes the metal softer"], "Metal grows about twice as much as glass, and it warms first.", ["Then it would jam tighter.", "Hot tap water is nowhere near soft-metal hot."])
    q4 = Ch("glass", "Boiling water poured into a thick cold glass can crack it. Why?", ["The inside grows before the outside", "The water is too heavy for the glass", "The steam pushes the glass apart"], "Glass passes heat slowly. The hot inside swells, and the cold outside is pulled until it cracks.", ["Cold water doesn't do it.", "The steam escapes upward."])
    w = Sc("water", "Water breaks the rule", "Ice floats: water grows as it freezes. A pipe full of ice splits.")
    w.rect("p", 40, 90, 260, 50, "slate", r=8); w.rect("i", 48, 98, 244, 34, "deep", r=5); w.path("ck", "M160 90L172 78L166 70M176 90L190 80", "coral", line=4, o=0); w.text("t", 170, 186, "water at 4 °C", 16)
    w.frame("Nearly everything shrinks as it cools. Water does too, until 4 °C. Then it starts to **grow**, and as it freezes it swells by 9%.")
    w.frame("That's why ice floats, why frost breaks up roads, and why a frozen pipe **bursts**.", mg(show("ck"), {"i": {"o": .95}}, tx(t="ice: 9% bigger")))
    rule = Z("rule", "Most things get {{longer}} when they warm. If they have no room to grow, they push with great {{force}}. Freezing water is odd: it {{swells}}.", ["heavier", "speed", "shrinks"], "So leave a gap.")
    back = Ch("answer", "What closes the gap in the bridge in July?", ["The warm deck gets longer", "The heavy traffic pushes it", "The river pulls on the piers"], "A 1-kilometer bridge can change by half a meter between winter and summer.", ["Traffic runs both ways, summer and winter.", "Not by season."], label="Back to the bridge", review=False)
    L(C, "expansion", "Why do bridges have gaps?", 8, "🌡️", "work out how much a structure grows in the heat, and say what happens if it has no room.",
      [p, a, q1, s, q2, b, q3, q4, w, rule, back],
      [N("p1", "The Eiffel Tower is about 300 m tall. How many mm taller is it when 40 °C warmer? Steel: 1 mm per 100 m per °C.", 120, "mm", "3 × 40. About the width of a hand."),
       TF("p2", "A metal ring gets a smaller hole when you heat it.", False, "The hole grows along with everything else. That's how tight rings are fitted onto shafts: heat, slip on, let cool."),
       Ch("p3", "Dentists choose filling material that…", ["grows about as much as a tooth does", "never warms up in your mouth at all", "grows much more than the tooth does"], "Otherwise every hot coffee would work it loose or crack the tooth.", ["Everything warms.", "That would crack it."]),
       Ch("p4", "Which grows the most on a hot day?", ["A 1 km steel pipe", "A 1 m steel pipe", "A 1 cm steel pipe"], "The growth is a share of the length.", ["A thousandth as much.", "Hardly at all."]),
       Ch("p5", "Why does an unopened can of soda burst in the freezer?", ["The water in it swells as it freezes", "The metal shrinks tightly around it", "The bubbles grow larger in the cold"], "9% more room needed, and none to be had.", ["It shrinks only by hairs.", "Gas shrinks in the cold."]),
       Ch("p6", "Steel bars in concrete don't tear it apart in summer because…", ["steel and concrete grow almost equally", "steel is kept cool inside the concrete", "concrete is soft enough to give way"], "A lucky match that makes reinforced concrete possible.", ["It warms too, given time.", "It would crack."])],
      ("expand", "Why do bridges and rails need gaps?", "Steel grows about 1 mm per 100 m for each °C. With no room, it pushes with huge force and buckles."),
      ("ice-swells", "Why do frozen pipes burst?", "Water swells about 9% as it freezes. Almost everything else shrinks."))


def thermos(C):
    p = Sc("flask", "Hot for a day", "A vacuum flask holding hot soup in the snow.")
    p.ground(214); p.rect("o", 130, 60, 80, 152, "slate", r=12); p.rect("cp", 138, 36, 64, 26, "coral", r=6); p.path("sn", "".join(circ(x, y, 3) for x, y in [(40, 60), (80, 110), (54, 170), (270, 50), (300, 120), (250, 170), (96, 40), (240, 100)]), "white"); p.text("t", 170, 142, "soup: 75 °C", 13); p.text("u", 170, 244, "ten hours later, in the snow", 15, "amber")
    p.frame("You fill a flask with hot soup at breakfast and carry it through the snow all day. At dinner it still steams. There's no heater in it. So what's its secret?")
    r = Sc("three", "Three ways out", "Heat leaves a hot cup by conduction into the table, convection in rising air, and radiation in all directions.")
    r.ground(200); r.path("c", "M110 110H200L190 196H120Z", "sand"); r.arrow("a1", 155, 200, 0, 34, "coral", o=0); r.text("t1", 170, 230, "conduction: by touch", 14, "coral", anchor="start", o=0); r.path("a2", "M140 100Q128 80 140 62T140 26M170 100Q158 80 170 62T170 26", "amber", line=4, o=0); r.text("t2", 186, 50, "convection: moving air", 14, "amber", anchor="start", o=0); r.path("a3", wave(20, 100, 140, 5, 20) + wave(206, 236, 156, 5, 20), "mint", line=3, o=0); r.text("t3", 242, 142, "radiation:", 14, "mint", anchor="start", o=0); r.text("t4", 242, 160, "by light", 14, "mint", anchor="start", o=0)
    r.frame("Heat has only three ways out of a hot cup. One: it passes into whatever the cup **touches**. That's conduction.", show("a1", "t1"))
    r.frame("Two: it warms the air, and the warm air rises and carries it off. That's **convection**.", show("a2", "t2"))
    r.frame("Three: it **glows**. Everything warm gives off light, mostly infrared, which you can't see but can feel. That's **radiation**, and it needs nothing in between.", show("a3", "t3", "t4"))
    q1 = Ma("ways", "How does the heat mainly get there?", [["A spoon handle heats up in soup", "Conduction"], ["Hot air rises to the upstairs rooms", "Convection"], ["The sun warms your face", "Radiation"]], "Only radiation can cross the empty space from the sun.")
    v = Sc("vac", "Block all three", "A flask in cross section: two walls with nothing between them, mirrored on the inside.")
    v.path("o", "M110 40V200Q110 216 126 216H214Q230 216 230 200V40", "slate", line=8); v.path("i", "M132 40V180Q132 194 146 194H194Q208 194 208 180V40", "slate", line=8); v.rect("s", 138, 70, 64, 118, "coral", r=8); v.rect("l", 122, 26, 96, 18, "sand", r=5); v.text("t1", 250, 90, "", 14, "sky", anchor="start"); v.path("m", "M126 50V190M214 50V190", "amber", line=2.5, o=0); v.text("t2", 250, 150, "", 14, "amber", anchor="start"); v.text("t3", 250, 40, "", 14, "sand", anchor="start"); v.text("u", 54, 120, "soup", 14, "coral")
    v.frame("Look inside. The flask is a bottle within a bottle.")
    v.frame("Between the walls there's **nothing**, a vacuum. No atoms to bump and none to flow. Conduction and convection are both stopped.", tx(t1="vacuum"))
    v.frame("Only light can cross. So the walls are **mirrored**, and send the glow back. What's left leaks out through the neck and the lid.", mg(show("m"), tx(t2="mirror", t3="lid")))
    q2 = Ch("cold", "Will the same flask keep ice water cold?", ["Yes, it slows heat both ways", "No, it only keeps heat in", "No, it warms whatever is in it"], "It doesn't know which side is hot.", ["Mirrors and vacuum work both ways.", "It has no heat of its own."])
    g = Sc("glow", "Hotter glows brighter", "A thing at 1 unit of temperature glows 1; at twice the temperature it glows 16.")
    g.ball("a", 90, 130, 30, "coral"); g.ball("bg", 240, 130, 52, "amber", o=.3); g.ball("b", 240, 130, 30, "amber"); g.text("ta", 90, 190, "300 K", 16); g.text("tb", 240, 200, "600 K", 16); g.text("ga", 90, 60, "glow: 1", 16, "coral"); g.text("gb", 240, 60, "glow: 16", 16, "amber"); g.text("t", 170, 238, "", 15)
    g.frame("Radiation rises steeply with temperature. Counted from absolute zero, **twice** as hot glows 2 × 2 × 2 × 2 = **16 times** as much.")
    g.frame("You glow too: about 1,000 watts out, and nearly that much back in from the walls around you. That's how thermal cameras see people in the dark.", tx(t="you: about 300 K, glowing in infrared"))
    q3 = N("k4", "A furnace wall goes from 300 K to **{=300*k} K**. How many times as much does it glow?", "=k*k*k*k", "times", "{=k} × {=k} × {=k} × {=k} = {=k*k*k*k}.", [("=k", "It climbs far faster than the temperature."), ("=k*k", "That's squared. Radiation needs four of them.")], vars={"k": [2, 3]})
    q4 = Ch("blanket", "Why is an emergency blanket just a thin shiny sheet?", ["It reflects your own glow back to you", "It makes heat when you wrap it tight", "It is too thick for the wind to cross"], "It also stops the wind. It does little for conduction, so sit on something thick.", ["No fuel, no heat.", "It's thinner than a hair."])
    b = Sc("black", "Dark soaks it up", "A black panel absorbs sunlight; a white one sends it back.")
    b.rect("k", 40, 130, 110, 70, "slate", r=5); b.rect("w", 190, 130, 110, 70, "white", r=5); b.arrow("a", 60, 40, 30, 80, "amber"); b.arrow("c", 210, 40, 30, 80, "amber"); b.arrow("d", 246, 122, 30, -76, "amber", o=0); b.text("ta", 95, 226, "", 15, "coral"); b.text("tb", 245, 226, "", 15, "sky")
    b.frame("Sunlight lands on two roofs, one black and one white.")
    b.frame("The dark roof keeps most of it. The white one throws most of it back. On a summer day they can differ by **50 °F**.", mg(show("d"), tx(ta="150 °F", tb="100 °F")))
    rule = Z("rule", "Heat travels by {{conduction}}, convection and radiation. A {{vacuum}} stops the first two. A {{mirror}} stops the third.", ["gravity", "magnet", "blanket"], "Every way of keeping warm or cool blocks one of the three.")
    back = Ch("answer", "How does the flask keep soup hot all day?", ["It closes all three ways out", "It makes a bit of new heat", "It presses the heat inward"], "Same trick as a spacecraft's shiny wrapping.", ["No heater, no battery.", "Heat isn't squeezed. It's just given no road."], label="Back to the snow", review=False)
    L(C, "thermos", "How does a flask keep soup hot all day?", 9, "🥣", "name the three ways heat travels, and say how to block each one.",
      [p, r, q1, v, q2, g, q3, q4, b, rule, back],
      [Ch("p1", "You sit beside a campfire and your face is hot while your back freezes. The heat reaches you by…", ["radiation", "convection", "conduction"], "Straight from the fire like light. The hot air goes up.", ["That goes up with the smoke.", "Air conducts poorly."]),
       TF("p2", "In space, a spacecraft can cool itself by blowing on its hot parts.", False, "No air, no convection. It can only glow the heat away, with big radiator panels."),
       Ch("p3", "A radiator under a window heats the whole room mostly by…", ["moving warm air around", "warming the floor by touch", "shining on the ceiling"], "Despite its name, it's mostly convection.", ["Not much touches it.", "A little."]),
       Ch("p4", "Frost forms on a car's roof on a clear night, but not under a tree. Why?", ["The roof glows its heat to the sky", "The roof is touched by colder wind", "The tree gives off its own warm air"], "Leaves glow back at the car. The clear sky hardly does.", ["The wind blows on both.", "Trees aren't warm."]),
       Ch("p5", "What color should a roof be in a hot, sunny city?", ["White", "Black", "Dark green"], "It sends sunlight back before it becomes heat.", ["The hottest choice.", "Almost as hot."]),
       Ch("p6", "Which part of a flask lets out the most heat?", ["The lid and neck", "The mirrored wall", "The flat bottom"], "There the inner and outer walls meet, so there's something to conduct.", ["Little crosses it.", "Vacuum under there too."])],
      ("three-ways", "What are the three ways heat travels?", "Conduction (by touch), convection (carried by moving air or liquid) and radiation (as light, mostly infrared)."),
      ("t4", "Something gets twice as hot, counted from absolute zero. How much more does it glow?", "16 times. Radiation goes with temperature to the fourth power."))


def heatpump(C):
    p = Sc("open", "Leave the fridge open", "A fridge with its door open in a hot kitchen.")
    p.ground(214); p.rect("f", 120, 50, 84, 164, "white", r=8); p.rect("in", 128, 60, 68, 144, "sky", r=4); p.path("dr", "M204 54L262 70V200L204 210Z", "white"); p.path("co", "M100 80h14m-14 20h14m-14 20h14m-14 20h14m-14 20h14", "coral", line=5, o=0); p.text("t", 170, 36, "85 °F in here", 16, "coral"); p.text("a", 60, 126, "", 14, "coral")
    p.frame("It's a hot day and your air conditioner died. Someone suggests: leave the fridge open. It's full of cold!")
    p.frame("Feel behind the fridge first. It's **warm** back there. Where does that heat come from?", mg(show("co"), tx(a="warm back")))
    m = Sc("move", "It moves heat, uphill", "A pump takes 3 units of heat from inside, adds 1 unit of electricity, and gives off 4 outside.")
    m.rect("c", 20, 70, 90, 110, "sky", r=8); m.rect("h", 230, 70, 90, 110, "coral", r=8); m.text("tc", 65, 60, "cold inside", 14, "sky"); m.text("th", 275, 60, "warm room", 14, "coral"); m.ball("p", 170, 126, 26, "slate", "pump", 13); m.arrow("a", 112, 126, 28, 0, "amber"); m.arrow("b", 200, 126, 28, 0, "amber"); m.arrow("e", 170, 200, 0, -42, "mint", o=0); m.text("n1", 65, 130, "3 out", 17, "ink"); m.text("n2", 275, 130, "", 17, "ink"); m.text("n3", 170, 222, "", 15, "mint")
    m.frame("Heat flows from hot to cold by itself. A fridge does the opposite: it carries heat **out** of a cold box and into a warm room.")
    m.frame("Going uphill takes work. For every 3 joules moved, the pump uses about 1 joule of **electricity**.", mg(show("e"), tx(n3="1 electricity")))
    m.frame("Energy is never lost, so all of it ends up in the room: 3 + 1 = **4 joules** out the back.", tx(n2="4 in"))
    q1 = N("back", "Each minute a fridge takes **{=q} kJ** out of the food and uses **{=w} kJ** of electricity. How many kJ does it give off into the kitchen?", "=q+w", "kJ", "{=q} + {=w} = {=q+w}. It all ends up in the kitchen.", [("=q-w", "The electricity becomes heat too, so add it."), ("=q", "Plus the electricity it used.")], vars={"q": [6, 9, 12], "w": [2, 3]})
    q2 = Ch("openq", "So what happens if you leave the fridge door open all day?", ["The kitchen gets warmer", "The kitchen gets cooler", "The kitchen stays the same"], "It moves heat from the front to the back of the same room, and adds its electricity on top.", ["A cool spot by the door, but more heat behind.", "It would, if the pump ran for free."])
    w = Sc("how", "How to carry heat", "A loop: liquid boils in the cold side and takes in heat; squeezed gas turns hot and gives off heat on the warm side.")
    w.path("lp", rr(60, 60, 220, 130, 20), "slate", line=8); w.rect("cl", 34, 86, 52, 78, "sky", r=6); w.rect("ht", 254, 86, 52, 78, "coral", r=6); w.ball("cm", 170, 60, 18, "slate"); w.text("tc", 170, 32, "squeeze", 14, "amber"); w.path("vl", poly((158, 180), (158, 200), (182, 180), (182, 200)), "white"); w.text("tv", 170, 224, "let expand", 14, "amber"); w.text("t1", 98, 130, "boils", 14, "sky", anchor="start"); w.text("t2", 242, 130, "condenses", 14, "coral", anchor="end")
    w.path("ar", "M120 60l-9 -6m9 6l-9 6M220 190l9 -6m-9 6l9 6", "white", line=3)
    w.frame("The trick is a fluid that boils far below freezing. In the cold side it **boils**, and boiling soaks up heat, as sweat does on your skin.")
    w.frame("Then a compressor **squeezes** the gas. Squeezed gas gets hot, hotter than the room, so it gives off its heat and turns back into liquid.")
    w.frame("It passes through a tiny opening, expands, goes icy cold, and starts again. Fridges, freezers, air conditioners: all one machine.")
    q3 = Ch("pump", "A bike pump gets warm as you pump. Why?", ["Squeezing a gas heats it", "The tire sends back heat", "Your hands warm the tube"], "You're doing work on the air. The reverse is a spray can getting cold as gas rushes out.", ["The tire's air came from the pump.", "It's warmest at the far end, away from your hand."])
    h = Sc("house", "Turn it around", "A heat pump warms a house: 3 units of heat from the cold outdoors plus 1 of electricity give 4 indoors.")
    h.thing("hs", HOUSE, 240, 200, "sand", scale=1.8); h.ground(204); h.arrow("a", 60, 150, 100, 0, "sky"); h.text("n1", 100, 136, "3 from outside", 14, "sky"); h.text("n2", 240, 172, "4 inside", 16, "ink"); h.text("n3", 100, 190, "+ 1 electricity", 14, "mint"); h.text("t", 170, 240, "", 15, "amber")
    h.frame("Point the warm side **into** a house, and you have a heat pump. Even freezing air has heat to take.")
    h.frame("For 1 unit of electricity you get 3 or 4 units of heat. A plain electric heater gives **1 for 1**, and that's the best it can ever do.", tx(t="plain heater: 1 in, 1 out"))
    q4 = N("cop", "A heat pump gives **{=k} units** of heat for each unit of electricity. A house needs **{=k*e} kWh** of heat today. How many kWh of electricity does the pump use?", "=e", "kWh", "{=k*e} ÷ {=k} = {=e}.", [("=k*e", "That's what a plain heater would use.")], vars={"k": [3, 4], "e": [10, 15, 20]})
    rule = Z("rule", "A fridge doesn't make cold. It {{moves}} heat, and that takes {{work}}. The warm side gives off the heat moved {{plus}} the electricity used.", ["destroys", "gravity", "minus"], "Turned around, the same machine heats your house.")
    back = Ch("answer", "Why must an air conditioner hang partly outside the window?", ["It needs somewhere to dump the heat", "It needs fresh cold air from outside", "It needs the rain to keep itself cool"], "Same as the fridge, but with its warm back pointing out of your room.", ["It works even when it's hotter outside.", "Not needed."], label="Back to the hot kitchen", review=False)
    L(C, "heatpump", "Can an open fridge cool your kitchen?", 9, "🧊", "follow the heat through a fridge, and work out what a heat pump saves.",
      [p, m, q1, q2, w, q3, h, q4, rule, back],
      [TF("p1", "A fridge puts more heat into the kitchen than it takes from the food.", True, "The heat it moved, plus its electricity."),
       N("p2", "An air conditioner takes 9 kWh of heat out of a house and uses 3 kWh. How many kWh does it dump outside?", 12, "kWh", "9 + 3."),
       Ch("p3", "Why does sweat cool you?", ["Turning to vapor takes heat from you", "Sweat is always colder than your skin", "Sweat stops the sun from reaching you"], "Boiling and drying both soak up energy. A fridge uses the same thing.", ["It comes out warm.", "It's clear."]),
       Ch("p4", "A heat pump works less well when it's very cold outside because…", ["it must lift the heat further uphill", "there is no heat left in freezing air", "its electricity becomes much weaker"], "The bigger the temperature gap, the more work per joule moved.", ["There's plenty, all the way down to −273 °C.", "The current is the same."]),
       N("p5", "A plain electric heater uses 1,500 W. How many watts of heat does it give?", 1500, "watts", "All of it becomes heat. No more, no less, whatever the ad says."),
       Ch("p6", "A dehumidifier in a closed room makes the room…", ["drier and warmer", "drier and cooler", "drier only"], "Its warm side is in the same room, so its electricity adds heat.", ["That's an air conditioner, with its back outside.", "Its energy has to go somewhere."])],
      ("fridge", "What does a fridge really do?", "It moves heat from inside to outside, which takes work. The room gets the heat moved plus the electricity used."),
      ("heat-pump", "Why can a heat pump give 3 or 4 units of heat for 1 of electricity?", "It moves heat that's already outside instead of making it."))


def engine(C):
    p = Sc("waste", "Where does the gas go?", "Of every 10 dollars of gas, about 3 move the car and 7 leave as heat.")
    p.ground(110); p.car("c", 170, 92, "sand", scale=1.4); p.text("t", 170, 146, "10 dollars of gas", 16)
    p.dots("d", [[62 + 24 * k, 176] for k in range(10)], 10, 9, "amber"); p.dots("m", [[62 + 24 * k, 176] for k in range(10)], 0, 9, "mint"); p.text("a", 86, 208, "", 14, "mint"); p.text("b", 206, 208, "", 14, "coral")
    p.frame("Buy 10 dollars of gas. How much of it moves you down the road?")
    p.frame("In a good engine, about **3 dollars** become motion. The other 7 go out as heat, through the exhaust and the radiator. Two centuries of brilliant engineers couldn't fix that. Why not?", mg({"m": {"n": 3}}, tx(a="moves you", b="leaves as heat")))
    e = Sc("fall", "Heat must fall", "Heat flows from hot to cold through an engine; part becomes work, the rest goes on to the cold side.")
    e.rect("h", 60, 30, 130, 36, "coral", r=8); e.text("th", 125, 54, "hot: burning gas", 14, "ink"); e.ball("e", 125, 126, 28, "slate", "engine", 13); e.rect("c", 60, 190, 130, 36, "sky", r=8); e.text("tc", 125, 214, "cold: outside air", 14, "ink"); e.arrow("a", 125, 68, 0, 28, "amber"); e.text("n1", 138, 88, "10", 17, "amber", anchor="start"); e.arrow("b", 125, 156, 0, 32, "amber", o=0); e.text("n2", 138, 178, "7", 17, "amber", anchor="start", o=0); e.arrow("w", 156, 126, 70, 0, "mint", o=0); e.text("n3", 236, 131, "3 of work", 17, "mint", anchor="start", o=0)
    e.frame("An engine works like a waterwheel, but with heat. It sits between something hot and something cold.")
    e.frame("As heat runs from hot to cold, the engine turns **part** of it into motion.", show("w", "n3"))
    e.frame("The rest **must** go on to the cold side, or the flow stops. No engine can turn all its heat into work. That's the **second law of thermodynamics**.", show("b", "n2"))
    q1 = N("eff", "An engine burns **{=h} joules** of fuel and does **{=w} joules** of work. How many joules leave as heat?", "=h-w", "joules", "Energy is never lost: {=h} − {=w} = {=h-w}.", vars={"h": [100, 200, 500], "w": [30, 40]})
    q2 = N("perc", "A power plant takes in **{=10*k} units** of heat and makes **{=e*k} units** of electricity. What is its efficiency, in percent?", "=e*10", "%", "{=e*k} out of {=10*k} is {=e*10}%.", vars={"k": [10, 20, 50], "e": [3, 4, 6]})
    r = Sc("limit", "The best possible", "Bars of absolute temperature: hot side 900 kelvin, cold side 300. At most two thirds can become work.")
    r.path("b", "M40 210H300", "white", line=2); r.rect("h", 70, 60, 60, 150, "coral", r=4); r.rect("c", 190, 160, 60, 50, "sky", r=4); r.text("th", 100, 48, "900 K", 16, "coral"); r.text("tc", 220, 148, "300 K", 16, "sky"); r.text("t", 170, 240, "counted from absolute zero", 14); r.rect("w", 70, 60, 60, 100, "mint", r=4, o=0); r.text("tw", 142, 112, "2/3 at best", 15, "mint", anchor="start", o=0)
    r.frame("How good can it get? It depends on two temperatures, counted from **absolute zero**, where atoms stop jiggling: −273 °C, or 0 kelvin.")
    r.frame("Hot side 900, cold side 300. The cold side is a third of the hot, so at least a **third** is lost. At most two thirds can become work.", show("w", "tw"))
    r.frame("Real engines also rub and leak, so they do worse. The way to improve is a **hotter** hot side. That's why jet engines run hotter than their own metal's melting point.")
    q3 = N("carnot", "An engine's hot side is **{=300*k} K** and its cold side is 300 K. At least one part in how many must be lost as heat?", "=k", "parts", "300 ÷ {=300*k} is one part in {=k}.", vars={"k": [2, 3, 4, 5]})
    s = Sc("messy", "Why it only goes one way", "A neat row of balls gets mixed when shaken, and shaking never sorts it again.")
    import random; rn = random.Random(3); pos = [[70 + 40 * c, 80 + 34 * q] for q in range(4) for c in range(6)]; mixd = pos[:]; rn.shuffle(mixd)
    s.dots("a", pos[:12], 12, 11, "coral"); s.dots("b", pos[12:], 12, 11, "sky"); s.dots("c", mixd[:12], 12, 11, "coral", o=0); s.dots("d", mixd[12:], 12, 11, "sky", o=0); s.text("t", 170, 226, "sorted: hot on top, cold below", 15)
    s.frame("Why can't the leftover heat be gathered up again? Think of a box of sorted balls. Shake it.")
    s.frame("They mix. Keep shaking for a year, and they won't sort themselves. There are countless mixed-up arrangements and only a few neat ones.", mg(hide("a", "b"), show("c", "d"), tx(t="shaken: mixed")))
    s.frame("Heat is energy that has been shaken into countless atoms. This spreading-out is called **entropy**, and it only ever grows.")
    q4 = Ch("one", "Which of these never happens by itself?", ["Lukewarm tea splits into ice and steam", "Hot tea and cold milk become lukewarm", "A drop of ink spreads through the water"], "It wouldn't break the law of energy, only the second law. It's just hopelessly unlikely.", ["That's every cup.", "Spreading is what always happens."])
    rule = Z("rule", "No engine can turn all its {{heat}} into work. Some must go to the {{cold}} side. A {{hotter}} hot side does better.", ["speed", "upper", "heavier"], "Electric motors aren't heat engines, so they reach 90%. But the power plant behind them may be one.")
    back = Ch("answer", "Why can't a better design turn all 10 dollars of gas into motion?", ["Heat only does work while flowing to cold", "Nobody has found a slippery enough oil yet", "Gas always contains some water and dirt"], "Even a perfect, frictionless engine must dump some. Good ones use the waste to heat the cabin.", ["Friction takes a share, but the big loss isn't friction.", "It's quite pure."], label="Back to the pump", review=False)
    L(C, "engine", "Why does most of your gas go to waste?", 9, "🔥", "work out an engine's efficiency, and say why it can never be perfect.",
      [p, e, q1, q2, r, q3, s, q4, rule, back],
      [Ch("p1", "Why do power plants stand by rivers or have big cooling towers?", ["They need a cold side for the heat", "They need drinking water for workers", "They need the damp air to burn fuel"], "No cold side, no flow, no power.", ["Not that much.", "Damp air burns worse."]),
       N("p2", "An electric car turns 90% of its battery's energy into motion. Of 50 kWh, how many kWh move it?", 45, "kWh", "It isn't a heat engine, so the limit doesn't apply."),
       TF("p3", "Someone sells an engine that turns all its heat into work, with no waste. It could work.", False, "The second law forbids it, however clever the parts."),
       N("p4", "A plant is 40% efficient. It burns 200 units of fuel. How many units leave as waste heat?", 120, "units", "80 become electricity, 120 don't."),
       Ch("p5", "Engineers want a more efficient engine. What helps most?", ["Burning hotter", "Burning slower", "Burning more"], "A hotter hot side means a smaller share is lost.", ["It gives heat more time to leak.", "That's more power, not better use."]),
       Ch("p6", "Your messy room is like entropy because…", ["there are far more messy ways than tidy ones", "there is a force that throws things around", "there is less energy in it when it is tidy"], "Leave it to chance and it ends up messy. Tidying takes work.", ["No force needed, just chance.", "Energy isn't what changed."])],
      ("second-law", "What does the second law of thermodynamics say about engines?", "No engine can turn all its heat into work. Some must flow on to a colder place."),
      ("entropy", "What is entropy?", "A measure of how spread out and mixed up energy and matter are. Left alone, it only grows."))


def heat_mix(C):
    p = Sc("cabin", "A cabin for the winter", "A cabin in the snow. It's 20 degrees inside and minus 10 outside.")
    p.thing("h", HOUSE, 170, 206, "sand", scale=2.3); p.ground(210, color="white"); p.path("sn", "".join(circ(x, y, 3) for x, y in [(30, 60), (60, 110), (40, 160), (300, 50), (310, 120), (286, 90), (90, 50), (250, 40)]), "white"); p.text("a", 170, 170, "20 °C", 20, "ink"); p.text("b", 44, 196, "−10 °C", 15, "sky"); p.text("t", 170, 242, "leaks 3,000 watts", 16, "coral")
    p.frame("You've bought a cabin. It's 20 °C inside, −10 °C outside, and it leaks 3,000 watts of heat. Let's cut the bill.")
    steps = [p, N("m1", "It's 30 degrees colder outside, and 3,000 watts leak. How many watts leak for each degree of difference?", 100, "watts", "3,000 ÷ 30.", review=False),
             N("m2", "Tonight drops to −20 °C, 40 degrees below the inside. At 100 watts per degree, how many watts leak?", 4000, "watts", "40 × 100."),
             N("m3", "A cabin loses 3,000 W of heat, half of it through the roof. You triple the roof's insulation. How many watts does the roof leak now?", 500, "watts", "1,500 ÷ 3 = 500. The whole cabin is down from 3,000 to 2,000.", [(1000, "Only half goes through the roof: 1,500 to start with.")]),
             Ch("m4", "You heat it with electricity. Which uses the least for the same warmth?", ["A heat pump", "A plain heater", "An oil-filled heater"], "It moves 3 units of heat for each unit it uses. Every plain heater is 1 for 1.", ["1 for 1.", "Also 1 for 1. The oil only evens it out."]),
             N("m5", "The heat pump gives 4 units of heat for each unit of electricity. To supply 2,000 W of heat, how many watts does it draw?", 500, "watts", "2,000 ÷ 4."),
             Ch("m6", "The water pipe runs through the cold crawl space. Why wrap it in foam?", ["So it won't freeze, swell and burst", "So it won't get heavy with frost", "So it won't warm up the crawl space"], "Water swells 9% as it freezes.", ["Frost weighs little.", "That's a small loss, not the danger."]),
             Ch("m7", "The windows feel chilly to sit near even when shut tight. Thick curtains help because they…", ["trap still air and block your glow", "warm the room with their own heat", "let the cold flow out more easily"], "Less conduction, less radiation from you to the cold glass.", ["They have none.", "Cold isn't a thing that flows. Heat is."])]
    L(C, "heat-mix", "How do you keep a cabin warm for less?", 8, "🏔️", "A mixed review. After this you can use heat flow, insulation, expansion and heat pumps on one house.", steps,
      [Ch("p1", "Same temperature, same size: which takes more energy to warm by 10 degrees?", ["A liter of water", "A liter of air", "They take the same"], "Thousands of times more.", ["Air has very little stuff in it.", "They're very different."]),
       N("p2", "Insulation goes from R-10 to R-40. A leak of 800 W becomes how many watts?", 200, "watts", "4 times the R, a quarter of the leak."),
       TF("p3", "Heat can cross empty space.", True, "By radiation, as sunlight does."),
       N("p4", "An engine takes in 100 J and loses 65 J as heat. How many joules of work?", 35, "joules", "100 − 65."),
       Ch("p5", "On a hot day, a steel tape measure reads…", ["a hair too short", "a hair too long", "exactly right"], "The tape has grown, so its marks are farther apart, and fewer fit along the thing you measure.", ["The marks have spread, so you count fewer.", "Close, but surveyors correct for it."]),
       Ch("p6", "You put a hot pan down on stone. Where does the heat end up?", ["Spread through the stone and air", "Stored for good in the pan", "Gone, as the pan cools down"], "It's all still there, just spread too thin to use.", ["It cools.", "Energy is never lost."])],
      ("r-value", "What does the R-value of insulation tell you?", "How well it blocks heat. Twice the R-value, half the heat gets through."))


def build(C):
    C.unit("heat", "Heat", "Where heat goes, how to stop it, and how to make it do work.")
    for f in (pie_heat, insulation, expansion, thermos, heatpump, engine, heat_mix): f(C)
