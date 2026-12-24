"""Unit 6 · Water and air: pressure, hydraulics, floating, flow, lift, drag."""
from phys import *


def depth(C):
    p = Sc("dam", "Thick at the bottom", "A dam seen from the side: thin at the top, very wide at the bottom, holding back a lake.")
    p.rect("w", 14, 70, 176, 146, "deep", r=2); p.path("d", poly((190, 56), (210, 56), (280, 216), (190, 216)), "slate"); p.ground(218); p.text("t", 100, 48, "a lake", 15, "sky"); p.path("q", "M196 206H270", "amber", line=3, o=0); p.text("u", 232, 244, "", 15, "amber")
    p.frame("A dam holds back a lake. Look at its shape from the side.")
    p.frame("It's a few meters wide at the top and **enormously** thick at the bottom. The lake is the same water all the way down. So why?", mg(show("q"), tx(u="45 m thick")))
    a = Sc("col", "Water sitting on water", "A column of water one centimeter square: each meter of depth adds one newton of weight.")
    a.rect("w", 14, 40, 312, 190, "deep", r=3, o=.55)
    for k in range(3): a.rect("c%d" % k, 80, 42 + 58 * k, 36, 56, "sky", r=3, o=None if k == 0 else 0); a.text("n%d" % k, 132, 76 + 58 * k, ["1 meter down: 1 N", "2 meters down: 2 N", "3 meters down: 3 N"][k], 16, anchor="start", o=None if k == 0 else 0)
    a.text("t", 170, 250, "", 15, "amber")
    a.frame("Take a column of water 1 centimeter wide each way, and 1 meter tall. It weighs 1 newton, and it presses on whatever is under it.")
    a.frame("Go deeper and more water sits on top. Two meters down, every square centimeter carries 2 newtons.", show("c1", "n1"))
    a.frame("**Pressure** grows in step with depth: 1 newton per square centimeter for each meter of water.", mg(show("c2", "n2"), tx(t="pressure = 1 N/cm² per meter")))
    q1 = N("deep", "A camera sits **{=d} meters** down in a lake. How many newtons does the water press on each square centimeter?", "=d", "N/cm²", "One newton per square centimeter for each meter.", vars={"d": [4, 12, 30]})
    q2 = N("hatch", "A hatch of **{=a} cm²** is **{=d} meters** under water. What is the total push on it, in newtons?", "=a*d", "newtons", "{=d} newtons on each of {=a} square centimeters: {=a*d}.", [("=d", "That's on just one square centimeter.")], vars={"a": [100, 500, 1000], "d": [5, 20]})
    s = Sc("shape", "Only depth counts", "Three containers of different shape, connected at the bottom, with water at the same level in each.")
    s.path("v", "M40 60H66V190H40ZM130 60H210L180 190H160ZM270 60H282V190H270Z", "sky", o=.8); s.rect("b", 40, 190, 242, 22, "sky", r=2, o=.8); s.path("l", "M20 60H320", "amber", line=2, o=0); s.text("t", 170, 240, "one pipe joins them all", 15); s.text("u", 170, 42, "", 15, "amber")
    s.frame("Three joined tubes: one straight, one a big funnel, one a straw. Which stands highest?")
    s.frame("None. The water is level in all of them. If one pressed harder at the bottom, water would flow until they matched.", mg(show("l"), tx(u="same depth, same pressure")))
    s.frame("So a lake a mile long pushes on a dam no harder than a pool of the same **depth**. How far back it goes doesn't matter.")
    q3 = Ch("pool", "Two dams hold water 20 meters deep. One lake is 100 meters long, the other 10 kilometers. Which dam feels more pressure?", ["Both the same", "The long lake's", "The short lake's"], "Pressure depends on depth alone.", ["The far water pushes on its own shore and bed.", "The length makes no difference either way."])
    d = Sc("push", "Pushing sideways", "Arrows on the dam grow longer with depth. Pressure pushes in every direction.")
    d.rect("w", 14, 50, 196, 166, "deep", r=2, o=.7); d.path("d", poly((210, 40), (228, 40), (292, 216), (210, 216)), "slate"); d.ground(218)
    for k in range(4): L_ = 20 + 32 * k; d.arrow("a%d" % k, 204 - L_, 72 + 42 * k, L_, 0, "mint")
    d.text("t", 90, 80, "light push", 14, anchor="middle"); d.text("u", 170, 246, "", 15, "mint")
    d.frame("A fluid pushes in **every** direction, not just down. So the lake shoves sideways on the dam, harder the deeper you go.")
    d.frame("At 50 meters, each square meter gets **500,000 newtons**: the weight of ten elephants. That's what the thick base is for.", tx(u="at the bottom: 10 elephants per m²"))
    q4 = Ch("holes", "A bucket has three holes in its side: high, middle, low. Which one squirts hardest?", ["The low one", "The middle one", "The high one"], "Deepest means most pressure behind it.", ["There's still water, and pressure, below it.", "It has the least water above it."])
    r = Sc("air", "You live at the bottom too", "A person under the air, which presses with 10 newtons on each square centimeter.")
    r.ground(214); r.man("m", 80, 192); [r.arrow("a%d" % k, 40 + 40 * k, 60, 0, 60, "sky") for k in range(3)]; r.text("t", 80, 42, "air", 15, "sky"); r.text("n", 160, 110, "10 N on every cm²", 17, "mint", anchor="start"); r.text("w", 160, 150, "", 15, "amber", anchor="start")
    r.frame("Air has weight too. The miles of it above you press with **10 newtons** on every square centimeter. You don't notice, because your insides push back just as hard.")
    r.frame("Ten meters of water adds the same again. So a diver at 10 meters feels double the pressure at the surface. Ears notice in the first two.", tx(w="= 10 meters of water"))
    rule = Z("rule", "Pressure in water grows with {{depth}}, not with the amount of water. It pushes in {{every}} direction. Ten meters adds about {{one}} air pressure.", ["width", "one downward", "ten"], "1 meter of water: 1 newton on each square centimeter.")
    back = Ch("answer", "Why is a dam so thick at the bottom?", ["The deep water pushes far harder", "The deep water is much heavier stuff", "The deep water moves much faster"], "Pressure at the bottom can be 50 times what it is a meter down.", ["Water is nearly the same weight at every depth.", "It's nearly still."], label="Back to the dam", review=False)
    L(C, "depth", "Why are dams thicker at the bottom?", 9, "🌊", "work out the pressure at any depth, and the push on a hatch or a wall.",
      [p, a, q1, q2, s, q3, d, q4, r, rule, back],
      [N("p1", "A water tower's surface is 30 meters higher than your tap. What's the water pressure at the tap, in N/cm²?", 30, "N/cm²", "One for each meter of height above it."),
       Ch("p2", "Why are water tanks put on towers?", ["Height gives the taps their pressure", "Height keeps the water from freezing", "Height makes the water weigh less"], "The pump fills the tank, and gravity does the rest, even in a power cut.", ["It's colder up there, if anything.", "Its weight is the same."]),
       TF("p3", "Your ears hurt more at the bottom of a deep narrow well than at the same depth in the sea.", False, "Same depth, same pressure."),
       N("p4", "A swimming pool drain of 200 cm² is 3 meters down. How many newtons of water push on it?", 600, "newtons", "3 × 200."),
       Ch("p5", "A sealed bag of chips puffs up on a mountain. Why?", ["The air outside presses less", "The air inside gets heavier", "The chips give off more gas"], "Less air above you, less pressure outside. The bag's own air pushes out.", ["The amount inside is the same.", "Nothing inside changed."]),
       Ch("p6", "When you drink through a straw, what pushes the drink up?", ["The air pressing on the drink", "Your mouth pulling on the drink", "The straw squeezing the drink"], "You lower the pressure in the straw. The air outside does the pushing. That's why no straw can work above 10 meters.", ["You can't pull on a liquid. You can only push less.", "It just guides it."])],
      ("pressure-depth", "How does water pressure change with depth?", "It grows in step with depth: about 1 newton per square centimeter for each meter. The amount of water doesn't matter."),
      ("atm", "How deep in water does the pressure double from what it is at the surface?", "About 10 meters. That much water presses as hard as the whole atmosphere."))


def hydraulic(C):
    p = Sc("brake", "One foot against two tons", "A foot on a brake pedal, and a heavy car stopping.")
    p.ground(180); p.car("c", 210, 162, "sand", scale=1.8); p.arrow("f", 60, 90, 0, 50, "mint"); p.text("a", 60, 76, "your foot: 100 N", 14, "mint"); p.text("t", 170, 222, "", 16, "amber")
    p.frame("You press the brake pedal with one foot, about as hard as lifting a 20-pound bag.")
    p.frame("A 2-ton car at highway speed stops. The brakes clamp with **thousands** of newtons. Where did they come from?", tx(t="clamping force: 10,000 N"))
    h = Sc("two", "Pass it on", "Two joined cylinders of oil. A small piston of 2 square centimeters is pushed; a large one of 20 rises.")
    h.path("oil", "M50 110H82V196H190V110H300V220H50Z", "deep"); h.rect("p1", 48, 100, 36, 14, "sand", r=3); h.rect("p2", 188, 100, 114, 14, "sand", r=3); h.arrow("f1", 66, 40, 0, 54, "mint"); h.text("n1", 82, 60, "100 N", 16, "mint", anchor="start"); h.text("a1", 66, 246, "2 cm²", 15); h.text("a2", 245, 246, "20 cm²", 15); h.text("pr", 150, 212, "", 15, "sky"); h.arrow("f2", 245, 94, 0, -54, "amber", o=0); h.text("n2", 230, 60, "1,000 N", 16, "amber", anchor="end", o=0)
    h.frame("Brakes are full of oil. Push **100 newtons** on a small piston of 2 square centimeters.")
    h.frame("That makes a pressure of 50 newtons on each square centimeter. Squeeze a trapped liquid, and the pressure goes up **everywhere** in it, equally.", tx(pr="50 N on every cm²"))
    h.frame("The other piston has 20 square centimeters. Each gets 50 newtons: **1,000 newtons** in all. Ten times the area, ten times the force.", show("f2", "n2"))
    q1 = N("press", "You push **{=f} N** on a piston of **{=a} cm²**. What pressure does the oil get, in N/cm²?", "=f/a", "N/cm²", "{=f} ÷ {=a} = {=f/a}.", vars={"f": [60, 120, 240], "a": [2, 3]})
    q2 = N("out", "The oil is at **{=p} N/cm²**. It pushes on a brake piston of **{=a} cm²**. With how many newtons?", "=p*a", "newtons", "{=p} × {=a} = {=p*a}.", vars={"p": [30, 50, 200], "a": [10, 20]})
    c = Sc("price", "Nothing is free", "The small piston moves down 10 centimeters; the large one rises 1 centimeter.")
    c.path("oil", "M50 90H82V196H190V130H300V220H50Z", "deep"); c.rect("p1", 48, 80, 36, 14, "sand", r=3); c.rect("p2", 188, 120, 114, 14, "sand", r=3); c.text("a", 66, 66, "", 15, "mint"); c.text("b", 245, 100, "", 15, "amber"); c.text("t", 170, 250, "", 15); c.path("cv", rr(51, 88, 30, 41, 1), "ink", o=0)
    c.frame("Is this free force? Push the small piston down 10 centimeters, and watch how far the big one rises.")
    c.frame("Only **1 centimeter**. The same oil has to fill ten times the area.", mg(show("cv"), {"p1": {"y": 50}, "p2": {"y": -5}, "a": {"y": 74}}, tx(a="down 10 cm", b="up 1 cm")), )
    c.frame("Ten times the force, a tenth of the distance. **The work is the same**, just as with a lever.", tx(t="100 N × 10 cm = 1,000 N × 1 cm"))
    q3 = Ch("jack", "A hydraulic jack turns your 200 N into 20,000 N. To raise a car 1 centimeter, how far must your end move in total?", ["100 centimeters", "1 centimeter", "10 centimeters"], "100 times the force, so 100 times the distance. That's why you pump the handle again and again.", ["Then you'd get work for nothing.", "The force grew 100 times, not 10."])
    q4 = Ch("air", "Why does a brake pedal go soft and spongy when air gets into the brake lines?", ["Air squashes, so your push is wasted", "Air is lighter, so the oil floats up", "Air is colder, so the oil gets thick"], "Liquid hardly squashes at all. Air does, so your foot moves without raising the pressure much.", ["It may collect at a high spot, but that isn't why.", "Its temperature isn't the trouble."])
    rule = Z("rule", "Pressure on a trapped liquid spreads {{equally}} through all of it. A piston with ten times the area gives ten times the {{force}}, but moves a {{tenth}} as far.", ["downward", "pressure", "ten times"], "This is **Pascal's principle**. Diggers, car lifts and plane landing gear all run on it.")
    back = Ch("answer", "How does a light press on the pedal clamp the brakes so hard?", ["Oil passes the pressure to bigger pistons", "Oil gets hot and swells up in the pipes", "Oil flows very fast and hits the brakes"], "The pedal is a lever too, and most cars add a booster. All three multiply together.", ["Heat in the oil is a problem, not the plan.", "The oil barely moves."], label="Back to the pedal", review=False)
    L(C, "hydraulic", "How can one foot stop a two-ton car?", 8, "🛑", "work out how a hydraulic system multiplies force, and what it costs.",
      [p, h, q1, q2, c, q3, q4, rule, back],
      [N("p1", "A jack's small piston is 1 cm² and its big one 50 cm². You push with 100 N. What's the lifting force?", 5000, "newtons", "100 N/cm² × 50 cm²."),
       TF("p2", "In a hydraulic lift, the pressure is higher under the big piston.", False, "It's the same everywhere. The big piston just has more area for it to push on."),
       Ch("p3", "A digger's arm is moved by oil pressed into steel tubes. To make the arm stronger at the same pressure, use…", ["wider cylinders", "longer hoses", "thinner oil"], "More area, more force.", ["Length doesn't add force.", "It would leak and flow more easily, not push harder."]),
       N("p4", "A big piston has 20 times the area of the small one. The small one moves 40 cm. How far does the big one move, in cm?", 2, "cm", "40 ÷ 20."),
       Ch("p5", "Squeeze the bottom of a full toothpaste tube, and paste comes out at the top. Why?", ["The pressure spreads through all of it", "The paste is lighter than the air is", "The paste is pulled out by the air"], "Pascal's principle, every morning.", ["It's heavier.", "Air pushes back on it, if anything."]),
       Ch("p6", "Which would make the worst hydraulic fluid?", ["Air", "Oil", "Water"], "It squashes. Some machines do run on air, but they feel springy.", ["Oil is the usual choice.", "It works, though it rusts things and freezes."])],
      ("pascal", "How does a hydraulic system multiply force?", "Pressure is the same everywhere in a trapped liquid, so a piston with more area gets more force. It moves less far in return."))


def floating(C):
    p = Sc("ship", "Sinks, or floats?", "A steel nail lies on the seabed while a huge steel ship floats above.")
    p.rect("w", 14, 110, 312, 120, "deep", r=3, o=.75); p.thing("s", BOAT, 200, 100, "slate", scale=1.7); p.path("cb", rr(160, 62, 50, 36, 3) + rr(226, 74, 40, 24, 3), "coral"); p.path("n", "M60 222H90M60 217V227", "white", line=4); p.text("t", 76, 206, "a nail", 14); p.text("u", 200, 46, "200,000 tons of steel", 15, "amber")
    p.frame("Drop a steel nail in the sea and it sinks at once. A ship made of 200,000 tons of the same steel floats. What does the ship know that the nail doesn't?")
    b = Sc("up", "The water pushes up", "A block under water: small arrows push down on its top, larger arrows push up on its bottom.")
    b.rect("w", 14, 40, 312, 190, "deep", r=3, o=.6); b.crate("c", 130, 135, 90, 80, "sand", None)
    for k in range(3): b.arrow("d%d" % k, 100 + 30 * k, 64, 0, 26, "sky"); b.arrow("e%d" % k, 100 + 30 * k, 226, 0, -46, "mint")
    b.text("t1", 190, 82, "10 N down", 15, "sky", anchor="start"); b.text("t2", 190, 208, "18 N up", 15, "mint", anchor="start"); b.text("n", 250, 145, "", 18, "amber")
    b.frame("Hold a block under water. The water presses down on its top, and up on its bottom. The bottom is **deeper**, so the push up is stronger.")
    b.frame("The difference is a net push upward, called **buoyancy**. Here it's 8 newtons.", tx(n="8 N up"))
    a = Sc("arch", "How big a push?", "A block pushes aside its own volume of water. The water pushed aside weighs 8 newtons, and that is the upward push.")
    a.rect("w", 14, 60, 170, 160, "deep", r=3, o=.6); a.crate("c", 98, 140, 70, 70, "sand", None); a.rect("v", 230, 105, 70, 70, "sky", r=6, o=0); a.text("t1", 265, 90, "", 14, "sky"); a.text("t2", 265, 146, "", 15, "ink"); a.arrow("f", 98, 100, 0, -56, "mint", o=0); a.text("fl", 112, 52, "", 15, "mint", anchor="start"); a.text("u", 170, 246, "", 15)
    a.frame("To make room for itself, the block shoves some water out of the way: exactly its own volume.")
    a.frame("Weigh that water. **The upward push equals the weight of the water pushed aside.** Archimedes worked this out 2,200 years ago.", mg(show("v", "f"), tx(t1="water moved", t2="8 N", fl="8 N up")))
    a.frame("If the block weighs less than that, it rises. If it weighs more, it sinks.", tx(u="under 8 N: rises · over 8 N: sinks"))
    q1 = N("net", "A rock weighs **{=w} N**. Under water, it pushes aside **{=b} N** of water. How heavy does it feel there, in newtons?", "=w-b", "newtons", "{=w} − {=b} = {=w-b}. That's why you can lift rocks in a lake that you can't on shore.", [("=w+b", "The water pushes up, so take it away."), ("=b", "That's the push up. What's left of the weight?")], vars={"w": [50, 80, 100], "b": [20, 30]})
    q2 = Ch("who", "A steel ball and a wooden ball, the same size, are both held under water. Which gets the bigger push up?", ["Both the same", "The wooden one", "The steel one"], "Same volume, same water moved, same push. The wooden one rises only because it weighs less.", ["It does rise, but not because the push is bigger.", "Its weight makes no difference to the push."])
    s = Sc("bowl", "Spread it out", "A ball of steel sinks. The same steel shaped into a hollow hull pushes aside much more water and floats.")
    s.rect("w", 14, 110, 312, 116, "deep", r=3, o=.65); s.ball("b", 80, 206, 15, "slate"); s.path("h", "M160 80L176 146H284L300 80", "slate", line=7, o=0); s.path("ai", poly((166, 110), (177, 143), (283, 143), (294, 110)), "ink", o=0); s.text("t1", 80, 100, "a solid lump", 14); s.text("t2", 230, 66, "", 14, "mint"); s.text("t3", 230, 132, "", 14); s.text("u", 170, 248, "", 15, "amber")
    s.frame("A lump of steel weighs about 8 times as much as the water it moves. Down it goes.")
    s.frame("Hammer the same lump into a wide bowl. The hollow is full of air, and the bowl shoves aside far **more water** for the same weight.", mg(show("h", "ai"), tx(t2="same steel, hollow", t3="air")))
    s.frame("It sinks in only until the water moved weighs as much as the bowl. Then it rests. That's **floating**: weight equals buoyancy.", tx(u="water moved = weight of the bowl"))
    q3 = N("displace", "A ship floats. It weighs **{=w} tons** in all. How many tons of water does it push aside?", "=w", "tons", "Floating means the two are equal. That's why ships are measured by their displacement.", vars={"w": [500, 8000, 60000]})
    d = Sc("dens", "Weight for its size", "Density compared with water as 1: cork 0.2, wood 0.6, ice 0.9, water 1, person about 1, steel 8.")
    for i, (n, v, c) in enumerate([("cork", .2, "sand"), ("wood", .6, "sand"), ("ice", .9, "sky"), ("water", 1, "deep"), ("steel", 8, "slate")]): d.text("n%d" % i, 78, 62 + 36 * i, n, 15, anchor="end"); d.rect("b%d" % i, 90, 47 + 36 * i, v * 24, 20, c, r=4); d.text("v%d" % i, 98 + v * 24, 62 + 36 * i, str(v), 14, "mint", anchor="start")
    d.text("t", 170, 236, "kilograms in each liter", 15)
    d.frame("So what counts is weight **for its size**: the **density**. Less than water's 1 floats. More sinks. A hollow ship's average, air and all, is well under 1.")
    d.frame("Ice is 0.9, so nine tenths of an iceberg is under water. You're almost exactly 1, which is why a lungful of air decides whether you float.")
    q4 = Ch("sub", "How does a submarine sink on purpose?", ["It lets water into its tanks", "It folds its hull up smaller", "It pushes its air to the front"], "Same size, more weight. To rise, it blows the water out with compressed air.", ["The hull is stiff steel.", "Moving air around doesn't change the total weight."])
    rule = Z("rule", "The push up equals the {{weight}} of the water moved aside. A thing floats if its average {{density}} is less than {{water's}}.", ["depth", "height", "steel's"], "It works in air too. Hot air is lighter than cold, so a hot air balloon floats up.")
    back = Ch("answer", "Why does a steel ship float?", ["It's hollow, so it moves a lot of water", "It's wide, so the water can't get around it", "It's heavy, so the sea pushes back harder"], "Punch a hole, let the hollow fill, and it's just a lump of steel again.", ["A wide flat plate of steel still sinks.", "Heavy alone sinks. It's the volume that counts."], label="Back to the ship", review=False)
    L(C, "floating", "How does a steel ship float?", 9, "🚢", "work out the upward push on anything in water, and say whether it will float.",
      [p, b, a, q1, q2, s, q3, d, q4, rule, back],
      [Ch("p1", "A loaded truck drives onto a ferry. The ferry…", ["sinks in a bit deeper", "stays exactly the same", "rises up a little bit"], "It must move more water, one truck's weight more.", ["More weight needs more buoyancy.", "Weight pushes it down."]),
       N("p2", "A raft can push aside 3,000 N of water at most. It weighs 1,000 N. How many newtons of people can it carry?", 2000, "newtons", "3,000 − 1,000."),
       TF("p3", "A rock gets a bigger push up the deeper it sinks.", False, "Top and bottom pressures grow together, so the difference stays the same."),
       Ch("p4", "Why is it easier to float in the salty Dead Sea?", ["Salty water weighs more per liter", "Salty water is warmer and thinner", "Salt makes your body much lighter"], "Heavier water, bigger push for the same volume moved.", ["Temperature isn't it.", "You weigh the same."]),
       Ch("p5", "A life jacket works because it adds a lot of…", ["volume, with little weight", "weight, with little volume", "grip on the water around you"], "Your average density drops below 1.", ["That's an anchor.", "It isn't about grip."]),
       Ch("p6", "Oil floats on water. So oil must be…", ["less dense", "thinner and runnier", "warmer"], "Lighter for its size, however thick and sticky.", ["Many oils are thicker than water.", "It floats at the same temperature too."])],
      ("archimedes", "How big is the upward push on something in water?", "Equal to the weight of the water it pushes aside."),
      ("steel-ship", "Why does a steel ship float when a steel nail sinks?", "The ship is hollow, so it pushes aside water that weighs as much as the whole ship. Its average density is less than water's."))


def hose(C):
    p = Sc("thumb", "Thumb over the hose", "Water dribbles from an open hose. With a thumb over the end, it sprays far.")
    p.ground(214); p.rect("h", 14, 120, 100, 24, "leaf", r=4); p.path("a", "M114 126Q160 128 180 210M114 140Q148 142 162 210", "sky", line=5); p.path("b", "M114 124Q230 60 316 200", "sky", line=4, o=0); p.path("th", rr(110, 128, 12, 24, 5), "sand", o=0); p.text("t", 170, 246, "open end: a dribble", 15)
    p.frame("An open garden hose dribbles at your feet.")
    p.frame("Put your thumb over most of the end, and it reaches across the yard. You made the opening **smaller**. Why is the water faster?", mg(hide("a"), show("b", "th"), tx(t="thumb on: a jet")))
    f = Sc("pipe", "It has to go somewhere", "Water moves through a wide pipe into a narrow one. Dots are far apart and faster in the narrow part.")
    f.path("w", "M14 80H150L190 112H326V148H190L150 180H14Z", "deep"); wide = [[34 + 26 * k, 98 + 21 * j] for k in range(5) for j in range(4)]; f.dots("d", wide, 20, 5, "sky"); f.arrow("v1", 40, 206, 30, 0, "amber"); f.text("n1", 55, 232, "1 m/s", 15, "amber"); f.arrow("v2", 200, 176, 100, 0, "amber", o=0); f.text("n2", 250, 202, "4 m/s", 15, "amber", o=0); f.text("a1", 80, 66, "4 cm²", 15); f.text("a2", 260, 98, "1 cm²", 15); f.dots("e", [[206 + 38 * k, 130] for k in range(4)], 4, 5, "sky")
    f.frame("Water runs through a pipe that gets narrower. You can't squash water, so whatever goes in one end must come out the other.")
    f.frame("The narrow part has a quarter of the area. To let the same water through each second, it must run **4 times** as fast.", show("v2", "n2"))
    f.frame("**Area × speed stays the same** all along a pipe. Wide and slow, or narrow and fast. A river does it too: slow in the pools, fast in the narrows.")
    q1 = N("cont", "Water moves at **{=v} m/s** in a pipe. The pipe narrows to **one {=k}th** of the area. How fast does it go there, in m/s?", "=v*k", "m/s", "{=k} times less room, so {=k} times as fast: {=v*k} m/s.", vars={"v": [2, 3], "k": [4, 5, 10]})
    q2 = Ch("half", "A pipe narrows to half its **width**. The water in it goes…", ["4 times as fast", "2 times as fast", "at half the speed"], "Half as wide is a quarter of the area: ½ × ½.", ["Half the width in both directions leaves a quarter of the area.", "Less room means faster."])
    b = Sc("bern", "Fast means low pressure", "Tubes standing on a pipe show the pressure: high above the wide part, low above the narrow part.")
    b.path("w", "M14 130H110L140 156H200L230 130H326V206H230L200 180H140L110 206H14Z", "deep")
    for i, (x, h_) in enumerate([(60, 80), (170, 26), (280, 70)]): top = 156 if i == 1 else 130; b.path("g%d" % i, "M{} {}V34M{} {}V34".format(x - 9, top, x + 9, top), "white", line=2, o=0); b.rect("t%d" % i, x - 7, top - h_, 14, h_ + 4, "sky", r=1, o=0)
    b.arrow("v1", 30, 168, 26, 0, "amber"); b.arrow("v2", 134, 168, 72, 0, "amber"); b.text("t", 170, 236, "", 15, "mint")
    b.frame("Now a surprise. The water speeds up as it enters the narrow part. Something must push it. So the pressure **behind** it must be higher than the pressure ahead.")
    b.frame("Stand little tubes on the pipe and you can see it. Where the water runs fast, the pressure is **low**. This is **Bernoulli's principle**.", mg(show("g0", "g1", "g2", "t0", "t1", "t2"), tx(t="fast here, low pressure here")))
    q3 = Ch("shower", "The shower curtain drifts in and sticks to your leg. One reason: the moving air and water beside it…", ["press less than the still air outside", "press more than the still air outside", "pull on the curtain like a magnet"], "The still air outside pushes it in. Warm air rising in the shower helps too.", ["Then it would blow outward.", "Air can't pull. It can only push less."])
    q4 = Ch("why", "But an open hose and a thumbed hose hang on the same tap. Why does your thumb raise the speed at the end?", ["Less pressure is lost in the hose", "More water comes out of the tap", "The thumb adds its own pressure"], "Less water flows in total, so there's less rubbing along the hose, and nearly all the tap's pressure is left to shoot the water out.", ["Less comes out. Fill a bucket both ways and see.", "The thumb only blocks. All the pressure comes from the tap."])
    r = Sc("friction", "Long thin pipes are hard work", "Pressure falls along a pipe. In a pipe half as wide, it falls 16 times as fast.")
    r.rect("a", 30, 60, 280, 40, "deep", r=5); r.text("ta", 170, 48, "wide pipe", 14); r.text("ra", 170, 122, "pressure lost: 1", 15, "mint"); r.rect("b", 30, 160, 280, 20, "deep", r=5, o=0); r.text("tb", 170, 148, "half as wide", 14, o=0); r.text("rb", 170, 210, "pressure lost: 16", 15, "coral", o=0)
    r.frame("Water rubs on the pipe's walls, and on itself. So pressure is used up along the way, more in a long pipe and far more in a thin one.")
    r.frame("Halve the width, and pushing the same slow flow takes **16 times** the pressure. A slightly clogged artery works the heart much harder for the same reason.", show("b", "tb", "rb"))
    rule = Z("rule", "In a pipe, {{area}} times speed stays the same, so narrow means {{fast}}. Where a flow speeds up, its pressure {{drops}}.", ["length", "slow", "rises"], "Same water in, same water out.")
    back = Ch("answer", "Why does your thumb make the water shoot farther?", ["It leaves a smaller, faster stream", "It lets more water leave the hose", "It makes the water a bit lighter"], "A nozzle on a fire hose is the same trick, done in brass.", ["Less leaves in total.", "Water is water."], label="Back to the yard", review=False)
    L(C, "hose", "Why does your thumb make a hose spray?", 9, "💦", "work out how fast water runs in narrow and wide pipes, and where its pressure is low.",
      [p, f, q1, q2, b, q3, q4, r, rule, back],
      [N("p1", "A river fills an area of 30 m² and flows at 1 m/s. It squeezes through a gorge of 10 m². How fast there, in m/s?", 3, "m/s", "A third of the area, three times the speed."),
       Ch("p2", "Where is a smooth river slowest?", ["Where it's widest and deepest", "Where it's narrow and shallow", "The same speed everywhere along it"], "Most area, least speed.", ["That's the rapids.", "The same water per second, but not the same speed."]),
       TF("p3", "Where water speeds up in a level pipe, its pressure goes up as well.", False, "It goes down. The drop in pressure is what sped it up."),
       Ch("p4", "Two trains pass close by at speed, and they're pushed toward each other. Why?", ["Fast air between them presses less", "Fast air between them presses more", "Their wheels pull in the same rails"], "The still air on the outer sides wins.", ["Then they'd be pushed apart.", "The rails only guide them."]),
       N("p5", "A pipe carries 6 liters a second. It splits into 3 equal pipes. How many liters a second in each?", 2, "liters", "What goes in must come out: 6 ÷ 3."),
       Ch("p6", "To get more water to a far garden, the best upgrade is a…", ["wider hose", "longer hose", "harder hose"], "Wider pipes lose far less pressure.", ["Longer loses more.", "That hardly matters."])],
      ("continuity", "Water flows from a wide pipe into a narrow one. What happens to its speed?", "It speeds up. Area × speed stays the same, so half the area means twice the speed."),
      ("bernoulli", "What happens to the pressure where a flow speeds up?", "It drops. The higher pressure behind is what pushed the fluid faster."))


def wing(C):
    p = Sc("jet", "Held up by air", "An airliner in flight with its weight pulling down.")
    p.thing("a", PLANE, 170, 120, "white", scale=1.8); p.force("w", 170, 150, 0, 62, "4 million N", "coral"); p.force("l", 170, 96, 0, -62, "?", "mint", o=0); p.text("t", 170, 246, "", 15)
    p.frame("A loaded jumbo jet weighs about 4 million newtons: 400 tons.")
    p.frame("It flies on **air**, stuff you can't even feel until it moves. What is pushing it up?", mg(show("l", "ll")))
    a = Sc("hand", "Your hand out the window", "A flat plate tilted into the wind pushes the air down, and the air pushes it up.")
    for k in range(4): a.path("s%d" % k, "M20 {0}H110Q150 {0} 200 {1}L320 {2}".format(80 + 30 * k, 92 + 32 * k, 130 + 32 * k), "sky", line=3, o=.9)
    a.path("h", poly((110, 118), (214, 140), (212, 150), (108, 128)), "sand"); a.arrow("v", 24, 50, 60, 0, "amber"); a.text("vt", 96, 55, "wind", 15, "amber", anchor="start"); a.arrow("d", 270, 60, 0, 44, "coral", o=0); a.text("dt", 270, 48, "air pushed down", 14, "coral", o=0); a.arrow("u", 160, 116, 0, -60, "mint", o=0); a.text("ut", 172, 76, "", 14, "mint", anchor="start")
    a.frame("Hold your flat hand out of a car window and tilt the front edge up. It gets shoved **upward**.")
    a.frame("Your hand turns the air **downward**. Newton again: you push the air down, so the air pushes you up. That push is **lift**.", mg(show("d", "dt", "u"), tx(ut="lift")))
    q1 = Ch("heli", "A helicopter hovers over a lawn. What does the grass show?", ["A strong wind blowing down", "A strong wind sucking up", "No wind at all below it"], "To hold itself up, it must keep throwing air down. A plane does the same, only spread along its path.", ["Then it would be pushed down.", "Nothing pushes up for free."])
    w = Sc("wing", "What a wing does", "Air flowing around a wing: faster over the top, where pressure is low, and slower below, where it is high. Behind the wing, the air heads down.")
    w.path("t1", "M14 70H70Q140 50 200 74T326 124", "sky", line=3); w.path("t2", "M14 96H76Q130 64 196 92T326 146", "sky", line=3); w.path("b1", "M14 150H80Q160 152 220 160T326 184", "sky", line=3); w.path("b2", "M14 178H90Q170 180 230 186T326 206", "sky", line=3)
    w.path("wg", "M84 124Q92 98 140 100Q200 106 250 146Q170 136 100 136Q82 134 84 124Z", "white"); w.text("lo", 150, 44, "", 15, "mint"); w.text("hi", 150, 212, "", 15, "coral"); w.arrow("u", 150, 96, 0, -40, "mint", o=0); w.text("t", 170, 246, "", 15)
    w.frame("A wing does it more smoothly. Its curved, tilted shape bends the whole stream of air downward, above **and** below.")
    w.frame("Air hurries over the top, where the pressure is **low**. Underneath it's slower, and the pressure is **higher**. The difference pushes the wing up.", mg(show("u"), tx(lo="fast: low pressure", hi="slower: higher pressure")))
    w.frame("These aren't two rival answers. Bending the air down and the pressure difference are the same event, measured two ways.", tx(t="air pushed down = wing pushed up"))
    q2 = Ch("upside", "Stunt planes can fly upside down. What does that tell you?", ["The tilt of the wing matters most", "The curve of the wing does it all", "The engine alone holds the plane up"], "Tilt any wing enough and it turns air down, even a flat plank. The curve makes it efficient.", ["Then it would fall when flipped.", "The engine pushes it forward, and the wing does the lifting."])
    q3 = Ch("myth", "A common story says the air on top must hurry to meet the air it split from. Is that true?", ["No, the top air gets there first", "Yes, that is what makes lift", "Yes, but only in bigger jets"], "Nothing makes them meet up. The top stream actually arrives well ahead.", ["It's in many old books, but tests with smoke show otherwise.", "Size doesn't change it."])
    v = Sc("speed", "Speed squared", "Lift at one speed is 1; at twice the speed it is 4.")
    v.bars("b", 90, 200, [2, 8], h=140, w=50, gap=60, names=["speed 1", "speed 2"], colors=["sky", "mint"], size=14); v.text("a", 115, 50, "lift 1", 15); v.text("c", 225, 50, "lift 4", 15, "mint"); v.text("t", 170, 246, "", 15, "amber")
    v.frame("Fly twice as fast and the wing meets twice the air, and throws it down twice as hard: **4 times** the lift.")
    v.frame("So a slow plane needs help. For takeoff and landing, flaps slide out to make the wing **bigger** and more curved.", tx(t="slow = needs more wing"))
    q4 = N("lift", "At 50 m/s a wing makes **{=a} tons** of lift. At **{=50*k} m/s**, same tilt, how many tons?", "=a*k*k", "tons", "{=k} times the speed, {=k} × {=k} = {=k*k} times the lift.", [("=a*k", "Lift goes with the speed **squared**.")], vars={"a": [5, 10, 20], "k": [2, 3]})
    s = Sc("stall", "Too much of a good thing", "A steeply tilted wing: the air over the top breaks away in swirls and lift collapses.")
    s.path("wg", "M84 124Q92 98 140 100Q200 106 250 146Q170 136 100 136Q82 134 84 124Z", "white", x=0, y=0); s.path("wg2", poly((96, 90), (110, 84), (220, 176), (210, 182)), "white", o=0); s.path("a", "M14 80H70Q150 50 220 96T326 146", "sky", line=3); s.path("b", "M14 100H60Q90 60 130 70Q160 74 176 60", "sky", line=3, o=0); s.path("c", turn(200, 80, 14, 0, 290) + turn(244, 116, 16, 0, 290) + turn(276, 164, 14, 0, 290), "coral", line=3, o=0); s.text("t", 170, 236, "smooth flow", 16)
    s.frame("Tilt the wing more, and lift grows. Up to a point.")
    s.frame("Past about 15 degrees the air can't follow the top. It breaks off in swirls, and lift **collapses**. That's a **stall**. The cure: nose down, regain speed.", mg(hide("wg", "a"), show("wg2", "b", "c"), tx(t="stall: too steep")))
    rule = Z("rule", "A wing pushes air {{down}}, so the air pushes it {{up}}. Twice the speed gives {{four}} times the lift.", ["back", "forward", "two"], "The pressure is lower above the wing than below it.")
    back = Ch("answer", "So what holds up 400 tons of jet?", ["Tons of air thrown downward each second", "Hot air from the engines blowing below", "The thin air high up, which weighs less"], "And in return, that air holds the plane.", ["The engines point backward.", "Thin air gives less lift, so jets must fly faster up there."], label="Back to the jet", review=False)
    L(C, "wing", "What holds a 400-ton plane up?", 9, "🛫", "explain lift with Newton's third law and with pressure, and say what a stall is.",
      [p, a, q1, w, q2, q3, v, q4, s, rule, back],
      [Ch("p1", "Why do planes need long runways?", ["They must gain enough speed for lift", "They must let the engines warm up first", "They must wait for the wheels to lift"], "Lift grows with speed squared, so there's a speed where it beats the weight.", ["That's done before.", "The wheels don't push it up."]),
       TF("p2", "Ceiling fans, propellers and wings all work by pushing air.", True, "And the air pushes back."),
       Ch("p3", "A race car has an upside-down wing. What for?", ["To press its tires onto the track", "To lift its weight off its wheels", "To cool its engine in the corners"], "Pushing down adds grip without adding mass.", ["That's a normal wing.", "Other openings do that."]),
       Ch("p4", "A plane flies too slowly with its nose high, and suddenly drops. What happened?", ["Its wing stalled", "Its engine quit", "Its tail froze up"], "The air let go of the top of the wing.", ["A stall can happen with the engine at full power.", "Nothing froze."]),
       N("p5", "A gull glides at 10 m/s with 8 N of lift. At 5 m/s, same tilt, how many newtons?", 2, "newtons", "Half the speed, a quarter of the lift."),
       Ch("p6", "Why do planes take off into the wind?", ["The wing feels extra airspeed", "The wind pushes them upward", "The wind cools the engines"], "Lift depends on speed through the **air**, not over the ground.", ["Wind blows sideways, not up.", "That's not the reason."])],
      ("lift", "What makes lift on a wing?", "The wing turns air downward, so the air pushes the wing up. The pressure is lower on top than underneath."),
      ("stall", "What is a stall?", "The wing is tilted so steeply that air breaks away from the top, and lift collapses. It isn't about the engine."))


def drag(C):
    p = Sc("gas", "The last 10 mph", "A car on the highway, with fuel used at 60 and at 80 miles per hour.")
    p.ground(120); p.car("c", 90, 102, "sand", scale=1.3); p.path("w", "M170 70H210M180 88H226M170 106H204", "sky", line=3); p.text("a", 40, 170, "60 mph", 16, anchor="start"); p.rect("ba", 120, 154, 90, 22, "mint", r=5); p.text("b", 40, 212, "80 mph", 16, anchor="start", o=0); p.rect("bb", 120, 196, 126, 22, "coral", r=5, o=0); p.text("t", 170, 246, "fuel used for the same trip", 14)
    p.frame("You drive to the next city at 60 miles per hour.")
    p.frame("Next time you drive at 80. You get there a quarter sooner, and burn about **40% more fuel**. Where does it go?", show("b", "bb"))
    a = Sc("why2", "Twice the speed", "At speed 1 the car hits 1 block of air each second. At speed 2 it hits 2 blocks, each thrown twice as fast.")
    a.car("c", 60, 74); a.car("d", 60, 174, o=0); a.arrow("v1", 100, 74, 30, 0, "amber"); a.arrow("v2", 100, 174, 60, 0, "amber", o=0); a.rect("b1", 180, 54, 40, 40, "sky", r=5); a.path("b2", rr(180, 154, 40, 40, 5) + rr(224, 154, 40, 40, 5), "sky", o=0); a.text("t1", 60, 114, "speed 1", 14); a.text("t2", 60, 214, "speed 2", 14, o=0); a.text("d1", 316, 80, "drag 1", 15, "coral", anchor="end"); a.text("d2", 316, 224, "2 × 2 = 4", 17, "coral", anchor="end", o=0)
    a.frame("A car has to shove the air out of its way. That's **drag**.")
    a.frame("Go twice as fast and you meet **twice** as much air each second, and throw each bit aside **twice** as hard.", show("d", "dw", "v2", "b2", "t2"))
    a.frame("Two times two: **4 times** the drag. Like lift, drag goes with the speed **squared**.", show("d2"))
    q1 = N("drag", "At 30 mph the air pushes back on a car with **{=d} N**. At **{=30*k} mph**, how many newtons?", "=d*k*k", "newtons", "{=k} times the speed: {=k} × {=k} = {=k*k} times the drag.", [("=d*k", "Squared: twice from more air, twice from faster air.")], vars={"d": [50, 100], "k": [2, 3]})
    s = Sc("shape", "Shape matters", "Four shapes of the same width: a flat plate drags most, then a ball, a car, and a teardrop least.")
    for i, (n, d_, v, c) in enumerate([("flat plate", rr(-4, -20, 8, 40, 2), 1.2, "slate"), ("ball", circ(0, 0, 20), .5, "sky"), ("modern car", CAR, .25, "sand"), ("teardrop", mirror("M-24 0Q-22 -20 0 -18Q24 -14 44 0Q24 14 0 18Q-22 20 -24 0Z"), .05, "mint")]):
        y = 50 + 50 * i; s.path("s%d" % i, d_, c, x=62, y=y); s.text("n%d" % i, 116, y + 5, n, 14, anchor="start"); s.rect("b%d" % i, 210, y - 8, max(4, v * 66), 16, "coral", r=3); s.text("v%d" % i, 218 + max(4, v * 66), y + 5, str(v), 13, anchor="start")
    s.text("t", 170, 246, "drag, for the same frontal size", 14)
    s.frame("Air also cares about shape. The trouble isn't so much the front as the **back**: a blunt tail leaves a swirling low-pressure hole that sucks the car backward.")
    s.frame("A long tapered tail lets the air close up gently. Fish, planes and fast trains all end up with the same shape.")
    q2 = Ch("truck", "Which part of a boxy truck wastes the most fuel at speed?", ["Its flat back end", "Its smooth sides", "Its underside alone"], "A big low-pressure wake trails behind it. Fold-out tail flaps cut fuel use by several percent.", ["They mostly just let air slip by.", "It adds some, but not the most."])
    c = Sc("cube", "Power is worse", "Drag times speed is power. At twice the speed: 4 times the force, 8 times the power.")
    rows = [("speed", "× 2", "amber"), ("drag force", "× 4", "coral"), ("power needed", "× 8", "mint")]
    for i, (n, v, k) in enumerate(rows): c.text("n%d" % i, 60, 80 + 54 * i, n, 18, anchor="start", o=0 if i == 2 else None); c.text("v%d" % i, 280, 80 + 54 * i, v, 22, k, anchor="end", o=0 if i == 2 else None)
    c.text("t", 170, 236, "", 15)
    c.frame("Now the engine. **Power is force × speed.** At twice the speed you push 4 times as hard, and do it twice as fast.")
    c.frame("4 × 2 = **8 times the power**. That's why a 100-horsepower car does 110 mph, and going 220 takes about 800.", mg(show("n2", "v2"), tx(t="100 hp → 110 mph, 800 hp → 220 mph")))
    q3 = N("pow", "Pushing a moped through the air at 30 km/h takes **{=p} watts**. At **{=30*k} km/h**, how many watts?", "=p*k*k*k", "watts", "{=k} × {=k} × {=k} = {=k*k*k} times as much.", [("=p*k*k", "That's the force. Power also multiplies by the speed.")], vars={"p": [500, 1000], "k": [2, 3]})
    q4 = Ch("draft", "Why do racing cyclists ride in a tight line?", ["The leader breaks up the air for them", "The leader pulls them on with the wind", "The group weighs less per wheel that way"], "Riders behind can save a third of their effort. They take turns in front.", ["Nothing pulls forward. There's just less air to push.", "Weight has nothing to do with it."])
    rule = Z("rule", "Drag goes with speed {{squared}}. The power to beat it goes with speed {{cubed}}. A long {{tapered}} tail cuts it.", ["doubled", "halved", "flat"], "At city speeds, tires and braking cost more. On the highway, air wins.")
    back = Ch("answer", "Why does driving at 80 burn so much more than at 60?", ["The air pushes back much harder", "The engine turns over less often", "The tires get stickier when warm"], "80 ÷ 60 is 1.33. Squared, that's 1.8 times the drag, on every mile.", ["If anything it turns more.", "They get a little easier to roll."], label="Back to the highway", review=False)
    L(C, "drag", "Why does driving fast burn so much gas?", 8, "⛽", "work out how drag and power grow with speed, and spot a shape that slips through air.",
      [p, a, q1, s, q2, c, q3, q4, rule, back],
      [N("p1", "Drag on a cyclist is 5 N at 10 km/h. How many newtons at 40 km/h?", 80, "newtons", "4 times the speed, 16 times the drag."),
       Ch("p2", "Slowing from 80 to 40 mph cuts air drag to…", ["a quarter", "a half", "an eighth"], "Half squared is a quarter.", ["Squared, so more than that.", "That's the power."]),
       TF("p3", "To go twice as fast, a boat or car just needs twice the engine power.", False, "More like 8 times, once drag is what holds it back."),
       Ch("p4", "Golf balls have dimples because…", ["they shrink the wake behind the ball", "they make the ball weigh a bit less", "they grip the club head for longer"], "The rough surface helps air cling around the back. A smooth ball flies about half as far.", ["The change is tiny.", "The hit lasts half a thousandth of a second."]),
       Ch("p5", "Where does streamlining matter least?", ["In a delivery van in town", "In a train at top speed", "In a plane at cruise"], "At low speeds drag is small. Stopping and starting costs more.", ["Air is most of its work.", "Air is all of its work."]),
       Ch("p6", "In which stuff would you feel the most drag at the same speed?", ["Water", "Air at sea level", "Air on a mountain"], "It's 800 times as dense as air.", ["Much thinner than water.", "The thinnest of the three."])],
      ("drag2", "You double your speed. What happens to air drag, and to the power needed?", "Drag goes up 4 times (speed squared). Power goes up 8 times (speed cubed)."))


def air_mix(C):
    p = Sc("tower", "Water for ten floors", "A ten story building 30 meters tall with a water main at its foot.")
    p.ground(214); p.rect("b", 110, 34, 110, 180, "slate", r=4); p.path("wi", "".join(rr(122 + 24 * c, 44 + 17 * r_, 14, 9, 2) for r_ in range(10) for c in range(4)), "amber", o=.5); p.path("pp", "M14 206H98V44", "sky", line=6); p.rect("tk", 130, 10, 70, 24, "sky", r=4, o=0); p.text("h", 240, 124, "30 m", 17, "mint", anchor="start"); p.text("t", 170, 244, "water main: 40 N/cm²", 15, "sky")
    p.frame("You're bringing water to a ten-story building, 30 meters tall. The city's main gives 40 newtons per square centimeter at the street.")
    steps = [p, N("m1", "Lifting water costs 1 N/cm² for each meter. How much of the 40 N/cm² is left at the top, 30 meters up?", 10, "N/cm²", "40 − 30 = 10. Barely enough for a shower.", [(30, "That's what is lost on the way up.")]),
             Ch("m2", "You put a tank on the roof. Which floor gets the strongest shower?", ["The ground floor", "The middle floor", "The top floor"], "It's deepest below the tank, so it has the most pressure.", ["There's more pressure below it.", "It's right under the tank, with hardly any depth."], pic=pic("tower", 0, {"t": {"text": "a tank on the roof"}, "tk": {"o": 1}, "h": {"text": ""}, "pp": {"o": 0}})),
             N("m3", "The pipe carries water at 1 m/s. At one spot it narrows to a third of the area. How fast is it there, in m/s?", 3, "m/s", "A third of the room, three times the speed."),
             Ch("m4", "Water flows from a wide pipe into a narrow spot. Compared with the wide pipe, the steady pressure there is…", ["lower", "higher", "the same"], "Fast flow, low pressure.", ["That's the usual guess, and it's backward.", "Speeding up costs pressure."]),
             N("m5", "The elevator is hydraulic: a 5 cm² pump piston gets 500 N, and the lift piston is 200 cm². What's the lifting force, in newtons?", 20000, "newtons", "500 ÷ 5 = 100 N/cm², times 200.", [(100, "That's the pressure. Multiply by the big area.")]),
             Ch("m6", "In a storm, wind doubles from 20 to 40 m/s. The push on the building grows…", ["4 times", "2 times", "8 times"], "Drag goes with speed squared.", ["Squared, not just doubled.", "That's how power grows, not force."]),
             N("m7", "The empty basement tank pushes aside 50,000 N of flood water and weighs 20,000 N. How many newtons of weight must hold it down?", 30000, "newtons", "Buoyancy minus weight: 50,000 − 20,000. Empty pools and tanks really do pop out of wet ground.")]
    L(C, "air-mix", "Can you get a shower on the tenth floor?", 8, "🚿", "A mixed review. After this you can use pressure, flow, floating and drag on one building.", steps,
      [N("p1", "How many newtons per cm² does 25 meters of water add?", 25, "N/cm²", "One for each meter."),
       Ch("p2", "A beach ball held under water shoots up when you let go because it…", ["moves a lot of water and weighs little", "is full of air that wants to get out", "is pulled up by the air above the water"], "Large buoyancy, tiny weight.", ["The air can't leave the ball.", "Nothing pulls it."]),
       Ch("p3", "A wing makes 9 tons of lift at 60 m/s. At 20 m/s it makes…", ["1 ton", "3 tons", "6 tons"], "A third of the speed, a ninth of the lift.", ["Squared.", "It isn't simple subtraction."]),
       TF("p4", "A big lake presses harder on its dam than a small lake of the same depth.", False, "Only depth counts."),
       N("p5", "A boat weighs 4,000 N. How many newtons of water does it push aside when it floats?", 4000, "newtons", "Exactly its own weight."),
       Ch("p6", "Which saves the most fuel for a car on the highway?", ["Driving a bit slower", "Washing it every week", "Opening the windows"], "Drag falls with the square of speed.", ["Dirt hardly matters.", "That adds drag."])],
      ("density", "What does density mean?", "How much something weighs for its size. Water is 1 kilogram per liter."))


def build(C):
    C.unit("fluids", "Water and air", "Pressure, floating, flow, lift and drag: how fluids push back.")
    for f in (depth, hydraulic, floating, hose, wing, drag, air_mix): f(C)
