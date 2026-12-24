"""Unit 5 · Structures: tension and compression, beams, trusses, stress, stretch, cracks, scale."""
from phys import *


def bridge(C):
    p = Sc("gap", "Across the river", "Three bridges: a flat stone slab that cracks, a stone arch, and a hanging bridge.")
    p.path("bk", rr(14, 130, 60, 100, 6) + rr(266, 130, 60, 100, 6), "slate"); p.rect("sl", 60, 116, 220, 16, "sand", r=3); p.path("ck", "M170 134L164 126L174 122L168 116", "coral", line=3, o=0); p.path("ar", "M74 176A104 90 0 0 1 266 176", "sand", line=16, o=0); p.rect("dk", 60, 76, 220, 10, "sand", r=3, o=0); p.text("t", 170, 246, "a stone slab", 15)
    p.frame("Lay a long slab of stone across a river, and sooner or later it cracks, always at the **bottom**.", show("ck"))
    p.frame("Pile the same stone into an arch, and it can stand for 2,000 years. Why does the shape matter so much?", mg(hide("sl", "ck"), show("ar"), tx(t="a stone arch")))
    t = Sc("pp", "Pull and squeeze", "Two forces: tension pulls a rope apart; compression squeezes a stone block.")
    t.path("rp", "M120 80H220", "sand", line=8); t.arrow("a1", 108, 80, -56, 0, "coral"); t.arrow("a2", 232, 80, 56, 0, "coral"); t.text("n1", 170, 60, "tension: pulled", 15, "coral"); t.rect("bl", 130, 152, 80, 44, "slate", r=5, o=0); t.arrow("b1", 66, 174, 54, 0, "sky", o=0); t.arrow("b2", 274, 174, -54, 0, "sky", o=0); t.text("n2", 170, 226, "compression: squeezed", 15, "sky", o=0)
    t.frame("Every part of a structure is either being pulled or squeezed. Being pulled apart is **tension**. Ropes and cables are made for it.")
    t.frame("Being squeezed is **compression**. Stone, brick and concrete are great at it: you can stack them a mile high.", show("bl", "b1", "b2", "n2"))
    t.frame("But stone is terrible in tension: tiny cracks inside it get pulled open. And a rope can't be squeezed at all. It just goes slack.")
    q1 = Ma("sort", "Is each part pulled or squeezed?", [["A swing's chain", "Pulled"], ["A table's leg", "Squeezed"], ["A guitar string", "Pulled tight, end to end"], ["A house's foundation", "Squeezed by the whole house"]], "Things that hang are in tension. Things that stand are in compression.")
    b = Sc("bend", "What bending does", "A beam sagging under a load: its top edge is squeezed shorter, its bottom edge stretched longer.")
    b.path("bm", "M40 104Q170 104 300 104V144Q170 144 40 144Z", "sand"); b.path("bs", "M40 96Q170 144 300 96L304 136Q170 190 36 136Z", "sand", o=0); b.path("s1", poly((40, 150), (26, 184), (54, 184)) + poly((300, 150), (286, 184), (314, 184)), "slate"); b.arrow("f", 170, 50, 0, 46, "mint"); b.text("tt", 170, 34, "", 15, "sky"); b.text("tb", 170, 206, "", 15, "coral"); b.arrow("c1", 100, 128, 30, 8, "sky", o=0); b.arrow("c2", 240, 128, -30, 8, "sky", o=0); b.arrow("p1", 140, 160, -36, -8, "coral", o=0); b.arrow("p2", 200, 160, 36, -8, "coral", o=0)
    b.frame("Now put a load on a beam that rests on two ends.")
    b.frame("It sags. Look at the edges: the top gets **shorter**, so it's squeezed. The bottom gets **longer**, so it's pulled.", mg(hide("bm"), show("bs", "c1", "c2", "p1", "p2"), {"s1": {"y": -4}, "f": {"y": 62}}, tx(tt="top: squeezed", tb="bottom: pulled")))
    b.frame("That's why the slab cracked from the bottom. Stone can take the squeeze up top, but not the pull below.")
    q2 = Ch("rebar", "Concrete is weak in tension. Where would you put steel bars in a concrete beam that rests on two ends?", ["Near the bottom", "Near the top", "Right in the middle"], "The bottom is pulled, and steel is superb in tension. That's reinforced concrete, the most-used building material there is.", ["The top is squeezed, and concrete handles that alone.", "Halfway up it's neither squeezed nor pulled."], pic=pic("bend", 1, {"tt": {"text": ""}, "tb": {"text": ""}, "c1": {"o": 0}, "c2": {"o": 0}, "p1": {"o": 0}, "p2": {"o": 0}}), after=tx(tb="bottom: pulled, so steel goes here"))
    a = Sc("arch", "The arch's trick", "An arch of wedge stones. The load is passed from stone to stone as a squeeze, down to the ground.")
    st = []
    for k in range(9):
        a0, a1 = -90 + 20 * k + 1, -90 + 20 * k + 19; P_ = lambda an, r: (170 + r * math.sin(math.radians(an)), 200 - r * math.cos(math.radians(an))); st.append(poly(P_(a0, 88), P_(a0, 128), P_(a1, 128), P_(a1, 88)))
    a.path("s", "".join(st), "sand"); a.arrow("f", 170, 24, 0, 40, "mint"); a.path("l1", arc(170, 200, 108, -8, -82), "sky", line=4, o=0); a.path("l2", arc(170, 200, 108, 8, 82), "sky", line=4, o=0); a.ground(204); a.arrow("o1", 60, 224, -40, 0, "coral", o=0); a.arrow("o2", 280, 224, 40, 0, "coral", o=0); a.text("t", 170, 232, "", 15)
    a.frame("An arch is built of wedges. Push down on the top one, and it can only push **sideways** into its neighbors.")
    a.frame("They pass the squeeze along, stone to stone, down to the ground. Nothing is pulled anywhere. It's **all compression**.", mg(show("l1", "l2"), tx(t="squeezed all the way")))
    a.frame("The price: the feet push **outward**. An arch needs solid banks or heavy walls beside it, or it spreads and falls.", mg(show("o1", "o2"), tx(t="feet push out")))
    q3 = Ch("cathedral", "Why do old cathedrals have big stone props leaning against the outside walls?", ["The arches inside push the walls outward", "The stone walls are too light to stand up", "The wind outside would blow the roof off"], "Those props, flying buttresses, push back.", ["They're very heavy.", "It helps against wind too, but the arches push all day long."])
    h = Sc("hang", "Turn it upside down", "A suspension bridge: cables in tension, towers in compression.")
    h.rect("t1", 80, 50, 12, 160, "slate", r=2); h.rect("t2", 248, 50, 12, 160, "slate", r=2); h.path("cb", "M14 160L86 52Q170 200 254 52L326 160", "coral", line=4); h.rect("dk", 14, 166, 312, 9, "sand", r=3); fn = lambda x: 52 + 74 * (1 - ((x - 170) / 84) ** 2); h.path("hg", "".join("M{} {}V166".format(x, f1(fn(x))) for x in range(102, 246, 17)), "white", line=1.5); h.text("a", 170, 34, "cable: pulled", 14, "coral"); h.text("b", 170, 236, "", 14, "sky")
    h.frame("Flip an arch over and you get a hanging cable, where everything is in **tension**. Steel cable loves that.")
    h.frame("The road hangs from the cables, the cables pull down on the towers, and the towers are squeezed. That's a **suspension bridge**: the longest spans on Earth.", tx(b="towers: squeezed"))
    q4 = Ch("part", "In a suspension bridge, which part could you build from stone?", ["The towers", "The main cables", "The hanging ropes"], "The towers are squeezed. Everything that hangs is pulled.", ["Stone would snap in tension at once.", "They're in tension too."], pic=pic("hang", 0))
    rule = Z("rule", "Pulling is {{tension}}, squeezing is {{compression}}. When a beam sags, its {{bottom}} is pulled and its top is squeezed.", ["top", "torque"], "Match the material to the force: steel for pulling, stone and concrete for squeezing.")
    back = Ch("answer", "So why does the arch outlast the slab?", ["Its stones are only ever squeezed", "Its stones weigh less than a slab", "Its stones are glued by strong mortar"], "Many Roman arches use no mortar at all.", ["There's often more stone in it.", "The squeeze holds it together."], label="Back to the river", review=False)
    L(C, "arch", "Why do stone arches stand for 2,000 years?", 9, "🌉", "tell tension from compression in any structure, and pick a shape and material to match.",
      [p, t, q1, b, q2, a, q3, h, q4, rule, back],
      [Ch("p1", "A shelf on two brackets sags with books on it. Where would it crack first?", ["On the underside", "On the top side", "At the very ends"], "The underside is stretched.", ["The top is squeezed.", "The bending is greatest in the middle."]),
       TF("p2", "You can push something with a rope.", False, "A rope only works in tension. Push it and it goes slack."),
       Ch("p3", "Bend a carrot until it snaps. Where does the break start?", ["On the outside of the curve", "On the inside of the curve", "Everywhere at the same time"], "The outside is stretched, and that's where it pulls apart.", ["That side is squeezed.", "It starts at one edge and runs across."]),
       Ch("p4", "An eggshell is hard to crush end to end because…", ["its ends are arches in every direction", "its ends are much thicker than its sides", "its ends are filled with trapped air"], "Domes and arches turn a load into squeeze.", ["The shell is about the same all over.", "The air pocket is soft."]),
       Ch("p5", "A diving board bends down under a diver. Which side is stretched?", ["The top", "The bottom", "Neither side"], "It's held at one end only, so it curves the other way. The top is longer.", ["That's for a beam held at both ends.", "Bending always stretches one side."]),
       Ch("p6", "Bicycle spokes are thin wires. How can they hold you up?", ["They're pulled tight, and stay in tension", "They're stiff enough to be pushed on", "They carry only the wheel's own weight"], "Tightened spokes all pull on the rim. The load only makes the bottom ones pull less.", ["A thin wire would buckle.", "They carry you and the bike."])],
      ("tension", "What's the difference between tension and compression?", "Tension pulls a part longer. Compression squeezes it shorter."),
      ("bend", "A beam sags between two supports. Which side is in tension?", "The bottom. The top is in compression."),
      ("rebar", "Why does concrete have steel bars inside?", "Concrete is strong when squeezed but weak when pulled. The steel takes the pull."))


def beam(C):
    p = Sc("plank", "Flat or on edge?", "The same plank across a gap: lying flat it sags, standing on edge it stays straight.")
    p.path("s", poly((60, 116), (46, 150), (74, 150)) + poly((280, 116), (266, 150), (294, 150)), "slate"); p.path("a", "M40 104Q170 150 300 104V114Q170 162 40 114Z", "sand"); p.path("b", rr(40, 66, 260, 48, 4), "sand", o=0); p.text("t", 170, 200, "lying flat", 17)
    p.frame("Lay a plank across a gap and stand on it. It sags like a hammock.")
    p.frame("Turn the **same plank** on its edge and it barely moves. Not a splinter was added. What changed?", mg(hide("a"), show("b"), tx(t="on its edge")))
    d = Sc("lever", "Depth is what counts", "Cross sections of beams of the same width: twice the depth is 8 times as stiff.")
    for i, h_ in enumerate((1, 2, 3)):
        d.path("b%d" % i, "".join(rr(64 + 100 * i, 176 - 34 * (k + 1), 34, 32, 3) for k in range(h_)), "sand", o=0 if i else None); d.text("n%d" % i, 81 + 100 * i, 200, ["1 deep", "2 deep", "3 deep"][i], 14, o=0 if i else None); d.text("s%d" % i, 81 + 100 * i, 226, ["stiffness 1", "8", "27"][i], 16, "mint", o=0 if i else None)
    d.frame("Look at the end of a beam. The top is squeezed, the bottom pulled. The farther apart they are, the longer the **arm** they have to resist bending.")
    d.frame("Make a beam twice as deep and it's **8 times** as stiff: 2 × 2 × 2.", show("b1", "n1", "s1"))
    d.frame("Three times as deep: 27 times. Stiffness goes with the depth **cubed**. Making it wider only adds in step: twice as wide, twice as stiff.", show("b2", "n2", "s2"), ask="Why cubed?", more="Three effects multiply. A deeper beam has more material, that material sits farther from the middle so it stretches more, and it pulls with a longer arm.")
    q1 = N("cube", "You replace a floor beam with one **{=k} times** as deep. How many times stiffer is the floor?", "=k*k*k", "times", "{=k} × {=k} × {=k} = {=k*k*k}.", [("=k", "Depth counts three times over."), ("=k*k", "That's squared. For stiffness, multiply by {=k} once more.")], vars={"k": [2, 3, 4]})
    q2 = Ch("which", "A shelf sags too much. Same wood, twice as much of it. What helps most?", ["Make it twice as thick", "Make it twice as wide", "Add a second one on top, loose"], "Twice as thick is 8 times as stiff. Twice as wide is only 2.", ["That only doubles it.", "Loose boards slide past each other, so each bends on its own: only 2 times as stiff."])
    i = Sc("ibeam", "Take out the lazy middle", "A solid block, then an I-shaped beam with wide top and bottom and a thin middle.")
    i.rect("so", 60, 60, 80, 130, "sand", r=4); i.path("ib", rr(200, 60, 90, 24, 3) + rr(200, 166, 90, 24, 3) + rr(238, 82, 14, 86, 1), "sky", o=0); i.text("a", 100, 218, "solid", 15); i.text("b", 245, 218, "I-beam", 15, o=0); i.text("t1", 170, 40, "", 14, "amber"); i.path("m", "M56 125H144", "coral", line=2, o=0)
    i.frame("In a solid beam, the middle hardly helps. It's neither squeezed nor pulled. It's just along for the ride.", show("m"))
    i.frame("So take most of it out. Keep thick plates at top and bottom, where the work is, and a thin web to hold them apart. That's an **I-beam**.", show("ib", "b"))
    i.frame("It's nearly as stiff as the solid block, at about a **third of the weight**. Skyscrapers are full of them.", tx(t1="a third of the steel"))
    q3 = Ch("tube", "Why are bike frames made of hollow tubes?", ["Metal far from the middle does the most", "Hollow metal is a stronger kind of metal", "Air inside the tubes holds the frame up"], "A wide thin tube resists bending in every direction, for little weight. Bones and bamboo use the same trick.", ["It's the same metal.", "The air does nothing."])
    s = Sc("span", "Longer is much worse", "A short span sags 1 millimeter. A span twice as long sags 8.")
    for k, (y, x1, sag, t_) in enumerate([(80, 140, 5, "1 m long: sags 1 mm"), (170, 250, 34, "2 m long: sags 8 mm")]):
        s.path("b%d" % k, "M40 {0}Q{1} {2} {3} {0}".format(y, (40 + x1) // 2, y + 2 * sag, x1), "sand", line=8, o=0 if k else None); s.path("t%d" % k, poly((40, y + 6), (32, y + 24), (48, y + 24)) + poly((x1, y + 6), (x1 - 8, y + 24), (x1 + 8, y + 24)), "slate", o=0 if k else None); s.text("n%d" % k, 180 if k == 0 else 40, y + 6 if k == 0 else y - 18, t_, 15, anchor="start", o=0 if k else None)
    s.frame("The other half of the story is the **span**, the gap being crossed. This shelf sags 1 millimeter under a load.")
    s.frame("Twice the gap, same board, same load: **8 times** the sag. Span is cubed too.", show("b1", "t1", "n1"))
    s.frame("That's why one extra support in the middle works wonders. Halve the span, and the sag drops to an eighth.")
    q4 = N("sag", "A shelf sags **{=8*m} mm** between two brackets. You add a third bracket in the middle, halving the span. About how much does it sag now, in mm?", "=m", "mm", "Half the span, 2 × 2 × 2 = 8 times less.", [("=4*m", "Halving the span divides the sag by 8, not by 2.")], vars={"m": [1, 2, 3]})
    rule = Z("rule", "A beam's stiffness goes with its {{depth}} cubed. Twice as deep is {{8}} times as stiff. The top and {{bottom}} do most of the work.", ["width", "4", "middle"], "So stand planks on edge, and shape steel like an I.")
    back = Ch("answer", "Why does the plank stop sagging when you turn it on edge?", ["It's now much deeper", "It now weighs less", "It now rests on less wood"], "A plank 6 times as wide as it is thick is 36 times as stiff on edge as lying flat.", ["Same plank, same weight.", "The supports aren't what holds it straight."], label="Back to the plank", review=False)
    L(C, "beam", "Why are steel beams shaped like an I?", 9, "🪵", "say why depth beats width, and guess how a beam's stiffness changes with its size and span.",
      [p, d, q1, q2, i, q3, s, q4, rule, back],
      [Ch("p1", "Why is cardboard made with a wavy layer in the middle?", ["To hold the flat sheets far apart", "To soak up any water that gets in", "To make the box weigh a bit more"], "Two thin skins held apart: an I-beam made of paper.", ["Water ruins it.", "It keeps it light."]),
       N("p2", "One floor joist is 10 inches deep, another only 5, same width. How many times stiffer is the deep one?", 8, "times", "Twice the depth: 2 × 2 × 2."),
       TF("p3", "A steel pipe is stiffer than a solid steel rod of the same weight.", True, "The pipe's metal sits farther from the middle."),
       Ch("p4", "Folding a sheet of paper into a zigzag lets it carry a glass across a gap because…", ["the folds make it deeper", "the folds make it thicker", "the folds make it stickier"], "Same paper, but now it stands tall.", ["The paper itself is as thin as ever.", "It isn't about grip."]),
       Ch("p5", "Your bookshelf sags. What's the cheapest strong fix?", ["Add a support in the middle", "Turn all the books sideways", "Paint the shelf a second time"], "Half the span, an eighth of the sag.", ["Same weight, same sag.", "Paint adds no stiffness to speak of."]),
       N("p6", "A plank 3 times as wide is how many times as stiff?", 3, "times", "Width only counts once.")],
      ("depth3", "You make a beam twice as deep. How much stiffer is it?", "8 times. Stiffness goes with the depth cubed, but only in step with the width."),
      ("ibeam", "Why is an I-beam shaped that way?", "The top and bottom do the work of resisting bending, so that's where the steel goes. The thin middle just holds them apart."))


def truss(C):
    p = Sc("frame", "Square or triangle?", "A square frame of sticks folds over when pushed. A triangle doesn't.")
    p.path("s1", "M90 190V90H190V190H90", "sand", line=8); p.path("s2", "M90 190L140 104H240L190 190H90", "sand", line=8, o=0); p.arrow("f", 34, 90, 44, 0, "mint"); p.dots("n", [[90, 190], [190, 190]], 2, 7, "white"); p.text("t", 170, 236, "four sticks, four pins", 15)
    p.frame("Pin four sticks together into a square, like a gate. Give the corner a push.")
    p.frame("It folds flat. No stick bent, no pin broke. So why are bridges and cranes full of **triangles** instead?", mg(hide("s1"), show("s2"), {"f": {"x": 84}}, tx(t="it just leans over")))
    t = Sc("tri", "A shape that can't change", "A square with one diagonal added. It becomes two triangles and stands firm.")
    t.path("s", "M100 190V90H200V190H100", "sand", line=8); t.path("d", "M100 190L200 90", "mint", line=8, o=0); t.dots("n", [[100, 190], [200, 190], [100, 90], [200, 90]], 4, 7, "white"); t.arrow("f", 40, 90, 46, 0, "amber"); t.text("t", 170, 236, "", 16, "mint")
    t.frame("A square's corners can open and close while its sides stay the same length.")
    t.frame("Add one diagonal. For the square to lean now, the diagonal would have to get **longer or shorter**. A good stick won't.", mg(show("d"), tx(t="locked")))
    t.frame("You've made two triangles. Three fixed sides make only one shape. A triangle can't change without a side **stretching, squashing or snapping**.")
    q1 = Ch("gate", "A wooden garden gate sags over time. What fixes it?", ["A diagonal board across it", "Another upright in the middle", "A second board along the top"], "The diagonal turns the wobbly rectangle into triangles.", ["Still all rectangles.", "Still a rectangle, and heavier too."], pic=pic("tri", 0, {"f": {"o": 0}}), after=show("d"))
    b = Sc("bridge", "A bridge of triangles", "A truss bridge under load: the top is squeezed, the bottom pulled, and the diagonals alternate.")
    xs = [40, 105, 170, 235, 300]; ts = [72, 137, 203, 268]
    b.path("bt", "M40 170H300", "sand", line=7); b.path("tp", "M72 100H268", "sand", line=7); b.path("dg", "".join("M{} 170L{} 100L{} 170".format(xs[k], ts[k], xs[k + 1]) for k in range(4)), "sand", line=5)
    b.path("bt2", "M40 170H300", "coral", line=7, o=0); b.path("tp2", "M72 100H268", "sky", line=7, o=0); b.path("dc", "M40 170L72 100M105 170L137 100M235 170L203 100M300 170L268 100", "sky", line=5, o=0); b.path("dt", "M72 100L105 170M137 100L170 170M203 100L170 170M268 100L235 170", "coral", line=5, o=0)
    b.dots("n", [[x, 170] for x in xs] + [[x, 100] for x in ts], 9, 5, "white"); b.arrow("f", 170, 176, 0, 44, "mint"); b.text("t", 170, 60, "", 15); b.path("sp", poly((40, 178), (28, 200), (52, 200)) + poly((300, 178), (288, 200), (312, 200)), "slate")
    b.frame("Join many triangles and you get a **truss**. Hang a load from the middle of this bridge.")
    b.frame("Like any beam, the top is squeezed (blue) and the bottom is pulled (red).", mg(show("bt2", "tp2"), {"bt": {"o": 0}, "tp": {"o": 0}}, tx(t="blue: squeezed · red: pulled")))
    b.frame("The diagonals share out the rest: some pulled, some squeezed. Nothing **bends**. Every bar just pushes or pulls along its length, where it's strongest.", mg(show("dc", "dt"), hide("dg")))
    q2 = Ch("bars", "In a truss, what does each straight bar feel?", ["Only a pull or a squeeze along it", "Mostly bending in its middle", "Mostly twisting at its two ends"], "That's why thin bars can carry trains.", ["Loads go in at the joints, so the bars don't bend.", "The joints act like pins."])
    e = Sc("light", "Mostly air", "A solid beam and a truss of the same strength: the truss weighs a fraction.")
    e.rect("s", 40, 60, 260, 46, "sand", r=3); e.text("a", 170, 130, "solid beam: 1,000 kg", 15); e.path("t", "M40 210H300M60 164H280" + "".join("M{} 210L{} 164L{} 210".format(40 + 52 * k, 66 + 52 * k, 92 + 52 * k) for k in range(5)), "mint", line=5, o=0); e.text("b", 170, 238, "truss: about 200 kg", 15, "mint", o=0)
    e.frame("A truss is an I-beam taken further. Metal only where the forces run, and air everywhere else.")
    e.frame("For the same strength it can weigh a small fraction as much. Roofs, towers, cranes and the space station are all trusses.", show("t", "b"))
    q3 = Ch("buckle", "Squeeze a long thin bar hard enough and it bows out sideways. What stops that in a truss?", ["Keeping the squeezed bars short or thick", "Painting the squeezed bars against rust", "Making the pulled bars extra short"], "Sudden bowing is called **buckling**. Try it with a drinking straw: a short piece is much harder to buckle.", ["Rust matters over years, not here.", "Pulled bars can't buckle, so they can be long and thin."])
    q4 = N("count", "A row of **4** squares is locked with one diagonal in each. How many triangles does that make?", 8, "triangles", "Each diagonal cuts a square in two: 4 × 2 = 8.", review=False)
    rule = Z("rule", "A {{triangle}} can't change shape unless a side changes {{length}}. A frame made of them is a {{truss}}.", ["square", "color", "beam"], "Its bars are only pulled or squeezed, never bent.")
    back = Ch("answer", "Why are cranes and bridges built from triangles?", ["Triangles hold their shape", "Triangles are easier to paint", "Triangles use up more steel"], "The square frame folds with no effort. The triangle has to break something first.", ["They're harder.", "They use far less for the same strength."], label="Back to the frame", review=False)
    L(C, "truss", "Why are cranes made of triangles?", 8, "🔺", "say why triangles are stiff, and what each bar of a truss feels.",
      [p, t, q1, b, q2, e, q3, q4, rule, back],
      [Ch("p1", "A flat-pack bookcase wobbles sideways until you nail on its thin back panel. Why?", ["The panel stops it leaning", "The panel adds a lot of weight", "The panel holds up the shelves"], "A sheet works like a diagonal in both directions.", ["It's just thin board.", "The pegs do that."]),
       Ch("p2", "Which shape stays rigid with pinned corners?", ["Three sides", "Four sides", "Six sides"], "Only the triangle.", ["It folds.", "It folds even more easily."]),
       TF("p3", "The more material a bridge has, the stronger it always is.", False, "Extra material adds weight the bridge must also carry. Where it goes matters more."),
       Ch("p4", "A camera tripod has three legs that never rock, even on rough ground. A four-legged table…", ["can rock on uneven ground", "can never rock at all", "rocks only when it's heavy"], "Three points always share a flat plane. A fourth may miss it.", ["Everyone has met one that does.", "Weight doesn't decide it."]),
       Ch("p5", "Scaffolding has diagonal poles because…", ["they stop it from folding sideways", "they give workers more to climb on", "they hold up most of its weight"], "Without them it's a stack of squares.", ["That's a bonus at best.", "The uprights do that."]),
       Ch("p6", "Which bar is likeliest to buckle?", ["A long thin one being squeezed", "A long thin one being pulled", "A short thick one being squeezed"], "Buckling needs squeeze and slenderness.", ["Pulling keeps it straight.", "Too stubby to bow."])],
      ("triangle", "Why do engineers build with triangles?", "A triangle can't change shape unless a side changes length. A square can fold flat."),
      ("buckling", "What is buckling?", "A long thin part bowing out sideways when it's squeezed too hard."))


def heel(C):
    p = Sc("floor", "Ruined by a shoe", "An elephant's foot and a stiletto heel on a wooden floor. The heel leaves a dent.")
    p.rect("fl", 14, 180, 312, 26, "sand", r=3); p.path("el", rr(50, 70, 70, 110, 14), "slate"); p.path("hl", "M200 90Q236 96 250 130L262 180H254L238 146Q220 120 196 116Z", "coral"); p.text("a", 85, 56, "elephant", 15); p.text("b", 236, 72, "high heel", 15); p.path("dt", "M250 180Q258 192 266 180Z", "ink", o=0)
    p.frame("Museums let in elephants before they let in stiletto heels. Well, almost.")
    p.frame("The heel really does dent a wood floor, and an elephant wouldn't. How can a person beat 5 tons?", show("dt"))
    s = Sc("press", "Force spread over an area", "The same 600 newton block on its wide side and on its narrow side.")
    s.ground(200); s.crate("a", 90, 176, 100, 44, "sky", "600 N", o=None); s.crate("b", 250, 148, 48, 100, "sky", "600 N", o=0, size=13); s.text("ta", 90, 226, "600 N over 6 = 100", 15); s.text("tb", 250, 226, "600 N over 2 = 300", 15, o=0); s.text("f", 170, 50, "", 18, "mint")
    s.frame("A block weighing 600 newtons lies on its long side. It touches the floor over 6 square centimeters, so each one carries 100 newtons.")
    s.frame("Stand it on its narrow end, and only 2 square centimeters share the load: 300 each. Same weight, **three times** the strain on the floor.", show("b", "bt", "tb"))
    s.frame("Force ÷ area is called **pressure**. Inside a solid it's called **stress**. It's what decides whether something dents, cuts or breaks.", tx(f="stress = force ÷ area"))
    q1 = N("stress", "A **{=f} N** load rests on **{=a} square centimeters**. How many newtons does each square centimeter carry?", "=f/a", "N/cm²", "{=f} ÷ {=a} = {=f/a}.", vars={"f": [600, 1200, 2400], "a": [2, 4, 6]})
    e = Sc("elep", "The numbers", "Elephant: 12,500 newtons on each foot of 1,000 square centimeters: 12.5. Heel: 500 newtons on 1 square centimeter: 500.")
    for i, (n, a, b_, c) in enumerate([("elephant's foot", "12,500 N ÷ 1,000 cm²", "= 12.5", "slate"), ("stiletto heel", "500 N ÷ 1 cm²", "= 500", "coral")]): e.text("n%d" % i, 24, 70 + 90 * i, n, 16, "coral" if i else None, anchor="start"); e.text("a%d" % i, 24, 98 + 90 * i, a, 16, anchor="start", o=0); e.text("b%d" % i, 316, 98 + 90 * i, b_, 20, "amber", anchor="end", o=0)
    e.frame("An elephant weighs about 50,000 newtons, spread over four feet as wide as dinner plates.", show("a0", "b0"))
    e.frame("A heel tip is about 1 square centimeter. When you step, it can carry most of your weight: 500 newtons on that one spot. **40 times** the elephant.", show("a1", "b1"))
    q2 = Ch("knife", "Why does a sharp knife cut better than a dull one?", ["The same push lands on a smaller area", "The sharp blade weighs more in the hand", "The sharp blade makes your push stronger"], "Tiny area, huge stress.", ["Weight has little to do with it.", "Your push is the same."])
    q3 = Ch("snow", "Snowshoes keep you from sinking because they…", ["spread your weight over more snow", "make you weigh less on the snow", "melt the snow into a hard crust"], "Same weight, much more area.", ["They add a little weight.", "They stay cold."])
    b = Sc("strong", "How much can it take?", "Breaking stress, in newtons per square millimeter: steel 400, wood 40, concrete squeezed 30, concrete pulled 3.")
    for i, (n, v, c) in enumerate([("steel", 400, "sky"), ("wood, along the grain", 40, "sand"), ("concrete, squeezed", 30, "slate"), ("concrete, pulled", 3, "slate")]): b.text("n%d" % i, 168, 78 + 38 * i, n, 14, anchor="end"); b.rect("b%d" % i, 178, 62 + 38 * i, max(4, v * .27), 22, c, r=4); b.text("v%d" % i, 186 + max(4, v * .27), 78 + 38 * i, str(v), 14, "mint", anchor="start")
    b.text("h", 170, 36, "breaks at about, in N per mm²", 15, "amber"); b.text("t", 170, 236, "", 15)
    b.frame("Every material has a stress it can't survive: its **strength**. Steel wire as thin as a pencil lead can hold a grown man.")
    b.frame("To size a part, turn it around: **area = force ÷ allowed stress**. 40,000 newtons on steel at 400 needs 100 square millimeters.", tx(t="40,000 N ÷ 400 = 100 mm²"))
    q4 = N("size", "A steel rod must hold **{=f},000 N**. You allow **100 N** on each square millimeter. What area does it need?", "=f*10", "mm²", "{=f},000 ÷ 100 = {=f*10} square millimeters.", vars={"f": [5, 20, 30]})
    m = Sc("sf", "Never cut it close", "A gauge: working load 100, breaking load 500: a safety factor of 5.")
    m.rect("k", 40, 100, 260, 26, "slate", r=8, o=.6); m.rect("b", 40, 100, 52, 26, "mint", r=8); m.path("x", "M300 90V136", "coral", line=4); m.text("a", 66, 84, "used", 14, "mint"); m.text("c", 292, 84, "breaks", 14, "coral", anchor="end"); m.text("t", 170, 180, "", 17, "amber"); m.text("u", 170, 210, "", 14)
    m.frame("Real parts have flaws, rust, and people who overload them. So engineers never use all of a material's strength.")
    m.frame("Breaking load ÷ working load is the **safety factor**. Climbing gear uses about 10, elevator cables 10 or more, buildings about 2, and airplanes 1.5.", tx(t="500 ÷ 100 = safety factor 5", u="planes stay light by being checked constantly"))
    q5 = N("sf-q", "A rope breaks at **{=w*k} N**. You want a safety factor of **{=k}**. What's the most you should hang on it?", "=w", "newtons", "{=w*k} ÷ {=k} = {=w} N.", vars={"w": [500, 1000, 2000], "k": [5, 10]})
    rule = Z("rule", "Stress is force divided by {{area}}. A part is safe when its stress stays well below the material's {{strength}}, by a safety {{factor}}.", ["height", "color", "belt"], "The same force on a tenth of the area is 10 times the stress.")
    back = Ch("answer", "How can a heel beat an elephant?", ["Its force lands on a tiny area", "Its force is larger in total", "Its material is much heavier"], "500 newtons on a fingertip's worth of floor.", ["The elephant's weight is about 80 times yours.", "It's plastic and wood."], label="Back to the floor", review=False)
    L(C, "heel", "Why does a high heel do more damage than an elephant?", 9, "👠", "work out a stress, size a part to carry a load, and leave a safety margin.",
      [p, s, q1, e, q2, q3, b, q4, m, q5, rule, back],
      [Ch("p1", "A thumbtack goes into wall board but not into your thumb because…", ["its head is wide and its tip is tiny", "wall board is colder than your thumb", "your thumb pushes harder than the wall"], "Same force at both ends, very different areas.", ["Temperature doesn't matter here.", "Both ends feel the same force."]),
       N("p2", "A 900 N person stands on two feet, 300 cm² in all. How many newtons on each cm²?", 3, "N/cm²", "900 ÷ 300."),
       Ch("p3", "A cable holds 2,000 N safely. You need to hold 8,000 N. What do you change?", ["4 times the cross-section", "4 times the length", "4 times the speed"], "Strength goes with the area.", ["A longer cable is no stronger.", "Speed has nothing to do with it."]),
       TF("p4", "A rope twice as thick across can hold about 4 times as much.", True, "Twice the width is 2 × 2 = 4 times the area."),
       N("p5", "A hook breaks at 6,000 N and is rated for 1,000 N. What's its safety factor?", 6, "times", "6,000 ÷ 1,000."),
       Ch("p6", "Tractors have wide tires so that they…", ["press less on each bit of soil", "weigh less than a car would", "roll faster across the field"], "Otherwise they'd sink in and pack the soil hard.", ["They're far heavier.", "They're slow."])],
      ("stress", "What is stress in a material?", "Force ÷ the area it's spread over. High stress on a small area is what cuts, dents and breaks."),
      ("safety", "What is a safety factor?", "The load that would break a part ÷ the load it's meant to carry."))


def cable(C):
    p = Sc("lift", "On the 50th floor", "An elevator hanging from a long steel cable. As people step in it dips.")
    p.path("sh", "M110 20V236M230 20V236", "slate", line=4); p.path("cb", "M170 20V130", "white", line=4); p.rect("cr", 126, 130, 88, 70, "sky", r=8); p.path("cb2", "M170 20V142", "white", line=4, o=0); p.text("t", 60, 170, "", 15, "amber")
    p.frame("An elevator hangs from 200 meters of steel cable.")
    p.frame("Ten people step in, and the car **dips** an inch. Did the cable give way?", mg(hide("cb"), show("cb2"), {"cr": {"y": 12}, "t": {"text": "dips"}}))
    s = Sc("spring", "Everything is a spring", "A spring with a hanging weight: 10 newtons stretch it 2 centimeters, 20 stretch it 4.")
    def vs(L_): return seg(*[(170 + a, 30 + b) for a, b in [(0, 0), (0, 6)] + [(14 * (-1 if k % 2 else 1), 6 + (L_ - 12) * (k + .5) / 12) for k in range(12)] + [(0, L_ - 6), (0, L_)]])
    s.rect("cl", 120, 22, 100, 8, "slate", r=2)
    for k, L_ in enumerate((60, 90, 120)): s.path("s%d" % k, vs(L_), "white", line=3, o=0 if k else None)
    s.crate("w1", 170, 138, 40, 36, "sand", "10 N", o=0, size=13); s.crate("w2", 170, 174, 40, 36, "sand", "20 N", o=0, size=13); s.path("ru", "M240 90V160" + "".join("M236 {}H244".format(90 + 15 * j) for j in range(5)), "white", line=2); s.text("r0", 252, 95, "0", 13, anchor="start"); s.text("r1", 252, 125, "2 cm", 13, anchor="start"); s.text("r2", 252, 155, "4 cm", 13, anchor="start"); s.text("t", 170, 236, "", 16, "mint")
    s.frame("Start with a spring. Nothing on it, no stretch.")
    s.frame("Hang 10 newtons on it, and it stretches 2 centimeters.", mg(hide("s0"), show("s1"), {"w1": {"o": 1, "y": 138}, "w1t": {"o": 1}}))
    s.frame("Twenty newtons: 4 centimeters. Double the pull, double the stretch. That's **Hooke's law**: force = stiffness × stretch. This one's stiffness is 5 newtons per centimeter.", mg(hide("s1", "w1", "w1t"), show("s2", "w2", "w2t"), tx(t="5 N for every cm")))
    q1 = N("hooke", "A spring stretches **{=x} cm** under **{=k*x} N**. How far does it stretch under **{=3*k*x} N**?", "=3*x", "cm", "Three times the pull, three times the stretch.", vars={"x": [2, 3, 5], "k": [4, 10]})
    a = Sc("atoms", "Why solids are springy", "Rows of atoms joined by tiny springs. Pulling moves each a little farther apart.")
    def lat(dx): return [[f1(170 + (c - 2.5) * dx), 80 + 40 * r] for r in range(3) for c in range(6)]
    def lb(dx): return "".join(seg((170 + (c - 2.5) * dx, 80 + 40 * r), (170 + (c - 1.5) * dx, 80 + 40 * r)) for r in range(3) for c in range(5)) + "".join(seg((170 + (c - 2.5) * dx, 80 + 40 * r), (170 + (c - 2.5) * dx, 120 + 40 * r)) for r in range(2) for c in range(6))
    a.path("b1", lb(36), "white", line=2); a.dots("a1", lat(36), 18, 10, "sky"); a.path("b2", lb(44), "white", line=2, o=0); a.dots("a2", lat(44), 18, 10, "sky", o=0); a.arrow("l", 40, 120, -28, 0, "coral", o=0); a.arrow("r", 300, 120, 28, 0, "coral", o=0); a.text("t", 170, 216, "", 15)
    a.frame("Steel does it too. Its atoms sit in rows, held by bonds that act like stiff little springs.")
    a.frame("Pull, and every gap opens a hair. Let go, and they all snap back. This stretching is **elastic**.", mg(hide("b1", "a1"), show("b2", "a2", "l", "r"), tx(t="stretched, drawn far too big")))
    a.frame("In real steel at a normal load, each gap opens by less than a **thousandth**. That fraction, stretch ÷ length, is called **strain**.")
    q2 = N("strain", "A **{=l} meter** cable stretches by **1 millimeter for each meter** of its length. How many millimeters longer does it get?", "=l", "mm", "Every meter adds its own millimeter, so long cables stretch more: {=l} mm.", vars={"l": [20, 50, 200]})
    c = Sc("curve", "Stretch, bend for good, break", "A graph of stress against stretch for steel: a straight line up, then a flat stretch, then a break.")
    X, Y = c.axes("a", (0, 10), (0, 10), (0, 5, 10), (0, 5, 10), xname="stretch", yname="stress", xl=(), yl=())
    c.path("e", seg((X(0), Y(0)), (X(2), Y(7))), "mint", line=5); c.path("pl", "M{} {}Q{} {} {} {}T{} {}".format(*[f1(v) for v in (X(2), Y(7), X(2.6), Y(7.6), X(4), Y(8), X(8.6), Y(8.6))]), "amber", line=5, o=0); c.text("te", X(2) + 10, Y(4), "springs back", 14, "mint", anchor="start"); c.text("tp", X(5), Y(7), "stays bent", 14, "amber", o=0); c.ball("x", X(8.6), Y(8.6), 7, "coral", o=0); c.text("tx", X(8.6), Y(8.6) + 26, "snaps", 14, "coral", o=0)
    c.frame("Pull harder and harder on a steel bar. At first it's a straight line, just like the spring. Let go, and it springs back.")
    c.frame("Past a certain point, the **yield** point, rows of atoms start to slide. Now it stretches a lot, and **stays** stretched. That's a bent paper clip.", show("pl", "tp"))
    c.frame("Pull further and it snaps. The long amber part is a gift: steel **warns** you by bending before it breaks. Glass has none.", show("x", "tx"))
    q3 = Ch("clip", "You bend a paper clip a little and it springs back. Bend it a lot and it stays. What happened the second time?", ["You went past its yield point", "You used up all its stiffness", "You made it warm enough to melt"], "Its atoms slid into new places.", ["It's just as stiff in its new shape.", "It gets warm, but nowhere near melting."], pic=pic("curve", 1))
    q4 = Ch("steelglass", "Glass can be as strong as steel. Why don't we build bridges out of it?", ["It breaks with no warning", "It stretches far too much", "It's too heavy to lift"], "A material that yields first is called **ductile**. Glass is **brittle**: straight line, then bang.", ["It hardly stretches at all.", "It's lighter than steel."])
    rule = Z("rule", "Up to its {{yield}} point, a solid acts like a spring: double the pull, {{double}} the stretch. Past it, the change is {{permanent}}.", ["boiling", "half", "hidden"], "Elastic first, then plastic, then broken.")
    back = Ch("answer", "Did the elevator cable give way when it dipped?", ["No, it stretched like a spring", "Yes, it had started to break", "No, the building sank a little"], "200 meters of cable, each meter stretching a fraction of a millimeter. When people step out, it comes back.", ["It's far below its yield point, thanks to the safety factor.", "The building barely noticed."], label="Back to the elevator", review=False)
    L(C, "cable", "Why does an elevator dip when you step in?", 9, "🧵", "predict how far something stretches, and tell springing back from bending for good.",
      [p, s, q1, a, q2, c, q3, q4, rule, back],
      [N("p1", "A bathroom scale's spring squashes 1 mm for each 100 N. You step on, and it moves 8 mm. What do you weigh?", 800, "newtons", "8 × 100."),
       Ch("p2", "You need a car door that crushes in a crash without shattering. You want a material that's…", ["ductile", "brittle", "transparent"], "It soaks up energy as it bends.", ["Brittle things shatter.", "Not much use here."]),
       TF("p3", "A steel ball bounces off a steel floor better than a clay ball does.", True, "Steel springs back. Clay stays squashed and keeps the energy as heat."),
       N("p4", "Two identical springs hang side by side and share a load that stretches one of them 6 cm. How far do they stretch?", 3, "cm", "Each carries half the load, so half the stretch."),
       Ch("p5", "A rubber band and a steel wire of the same size get the same pull. Which stretches more?", ["The rubber band", "The steel wire", "They stretch the same"], "Steel's stiffness is thousands of times higher.", ["Steel is one of the stiffest things around.", "Each material has its own stiffness."]),
       Ch("p6", "Guitar strings go flat after you put on new ones because…", ["they stretch a bit for good at first", "they get heavier as they are played", "they shrink when they warm up"], "New strings settle in, then hold their pitch.", ["They don't gain mass.", "Warm metal gets longer."])],
      ("hooke", "What is Hooke's law?", "Stretch grows in step with the pull: force = stiffness × stretch, up to the yield point."),
      ("yield", "What happens when metal passes its yield point?", "It bends for good. Below that point it springs back."))


def window(C):
    p = Sc("comet", "The first jet airliner", "A 1950s jet with square windows, and one with round ones.")
    p.path("pl", rr(30, 90, 280, 80, 40), "white"); p.path("sq", "".join(rr(80 + 46 * k, 112, 24, 26, 1) for k in range(4)), "ink"); p.path("rd", "".join(rr(80 + 46 * k, 110, 22, 30, 11) for k in range(4)), "ink", o=0); p.path("cr", "M104 112L116 98L126 92", "coral", line=3, o=0); p.text("t", 170, 210, "1952: square windows", 16)
    p.frame("In 1952 the Comet became the first jet airliner. It had big, squarish windows.")
    p.frame("Within two years, two of them broke up in the air. Every airliner since has **rounded** windows. What did the corners do?", mg(show("cr"), tx(t="cracks grew from the corners")))
    f = Sc("flow", "Stress flows like water", "Lines of force run through a plate. Around a sharp notch they crowd together.")
    ys = [50 + 20 * k for k in range(9)]
    f.rect("pt", 40, 40, 260, 180, "slate", r=4, o=.45)
    f.path("l0", "".join("M44 {}H296".format(y) for y in ys), "sky", line=2.5)
    f.path("l1", "".join("M44 {0}C120 {0} 130 {1} 170 {1}S220 {0} 296 {0}".format(y, f1(116 + (y - 50) * .6)) for y in ys), "sky", line=2.5, o=0)
    f.path("n", "M160 38H180L170 110Z", "ink", o=0); f.ball("h", 170, 110, 6, "coral", o=0); f.text("t", 170, 246, "a plate being pulled", 15)
    f.frame("Pull on a metal plate, and picture the force as lines running through it, evenly spread.")
    f.frame("Now cut a **sharp notch**. The lines have to squeeze around its tip. They crowd together there: many times the stress of anywhere else.", mg(hide("l0"), show("l1", "n", "h"), tx(t="crowded at the tip")))
    f.frame("That crowding is called a **stress concentration**. The sharper the corner, the worse it gets. A smooth curve lets the lines slide around.")
    q1 = Ch("bag", "Why does a snack bag have a little notch at the edge?", ["A tear starts easily at a sharp tip", "It lets some air out of the bag", "It shows where the bag is glued"], "Your pull crowds at the tip and rips it. No notch, and you're wrestling with it.", ["It doesn't reach the inside.", "It isn't a mark. It does a job."])
    q2 = Ch("drill", "A crack is creeping across a metal panel. A mechanic drills a round hole at its tip. Why?", ["To spread out the stress at the tip", "To let the pressure out of the metal", "To see how deep the crack has gone"], "A round hole is far gentler than a crack's needle-sharp end. It can stop the crack for a while.", ["There's no pressure in there.", "It's about stopping it."])
    a = Sc("fat", "Tired metal", "A paper clip bent back and forth: it breaks after about 20 bends, though no single bend was hard.")
    a.path("w0", "M60 130H280", "white", line=7); a.path("w1", "M60 130H170L262 78", "white", line=7, o=0); a.path("w2", "M60 130H170L262 182", "white", line=7, o=0); a.ball("k", 170, 130, 6, "coral", o=0); a.text("t", 170, 230, "", 17, "amber")
    a.frame("The Comet's windows didn't fail on the first flight. Bend a paper clip once and it's fine.", mg(hide("w0"), show("w1"), tx(t="1 bend: fine")))
    a.frame("Bend it back. And forth. Each time a tiny crack at the bend grows a little.", mg(hide("w1"), show("w2", "k"), tx(t="10 bends: still whole")))
    a.frame("Around the 20th bend it snaps, though no bend was harder than the first. That's **fatigue**: many small loads doing what one couldn't.", {"w2": {"o": 0}, "w0": {"o": 0}, "w1": {"o": 0}, "k": {"o": 0}, "t": {"text": "20 bends: broken"}})
    a.path("br", "M60 130H160M182 136L272 184", "white", line=7, o=0); a.d["frames"][2]["set"]["br"] = {"o": 1}
    q3 = Ch("cabin", "An airliner's cabin is pumped up at every flight and let down again. Why do engineers count **flights**, not just years?", ["Each flight is one more bend of the metal", "Each flight makes the metal a bit colder", "Each flight wears away some of the paint"], "Pressure on, pressure off: one cycle. After a set number, parts are inspected or replaced.", ["Cold isn't what does it.", "Paint doesn't hold the plane together."])
    t = Sc("test", "How they found out", "A Comet body in a water tank, pressurized again and again until it burst at a window corner.")
    t.path("tk", "M30 70V210H310V70", "white", line=4); t.rect("w", 32, 90, 276, 118, "deep", r=2, o=.7); t.path("pl", rr(60, 120, 220, 60, 30), "white"); t.path("sq", "".join(rr(100 + 40 * k, 138, 18, 18, 1) for k in range(4)), "ink"); t.path("cr", "M118 138L128 128L136 122", "coral", line=3, o=0); t.text("t", 170, 40, "pressure on, off, on, off…", 16, "amber")
    t.frame("To learn the truth, engineers sank a whole Comet in a tank and pumped its cabin up and down, over and over, like flight after flight.")
    t.frame("After the equal of about 3,000 flights it split, starting at the corner of an opening. The lesson is now built into everything that flies.", mg(show("cr"), tx(t="split at a corner")))
    q4 = Ch("fix", "Which change helps **most** against cracks at a door opening in a metal box?", ["Rounding its corners", "Painting its corners", "Making its corners sharper"], "A gentle curve spreads the stress.", ["Paint slows rust, but the stress is still crowded.", "The opposite of what you want."])
    rule = Z("rule", "Stress crowds together at sharp {{corners}} and cracks. Many small loads can break a part by {{fatigue}}. So {{round}} the corners.", ["curves", "friction", "sharpen"], "Cracks start where the stress is highest.")
    back = Ch("answer", "Why are airplane windows rounded?", ["So stress can't crowd at a corner", "So passengers have a better view", "So the windows weigh less overall"], "No corner, no crowding, no crack.", ["Bigger square ones would beat them for that.", "The difference in weight is tiny."], label="Back to the plane", review=False)
    L(C, "window", "Why are airplane windows round?", 8, "🛫", "say where cracks start, and why something can break after a thousand harmless loads.",
      [p, f, q1, q2, a, q3, t, q4, rule, back],
      [Ch("p1", "A chocolate bar breaks neatly along its grooves because…", ["stress crowds in the grooves", "the grooves are colder inside", "the chocolate there is softer"], "Thin spot plus notch.", ["Same temperature all over.", "It's the same chocolate."]),
       Ch("p2", "Glass cutters just scratch the glass, then snap it. The scratch…", ["gives the crack a place to start", "melts a thin line in the glass", "cuts all the way through it"], "The stress does the rest, right along the line.", ["No heat needed.", "It's only skin deep."]),
       TF("p3", "If a bolt held a load yesterday, it will hold the same load forever.", False, "Repeated loading can grow a crack until one day it snaps."),
       Ch("p4", "A bike's crank arm breaks after years of normal riding. The likeliest reason?", ["Fatigue", "Rust on the paint", "One very cold day"], "Millions of pedal strokes, each harmless alone.", ["Rust can start a crack, but the strokes grow it.", "Possible for some metals, but rare."]),
       Ch("p5", "Inside corners on a machine part are made with a small curve, called a fillet. It…", ["lowers the stress at the corner", "makes the part look a bit nicer", "saves the cost of extra metal"], "Same reason as the windows.", ["A bonus, not the reason.", "It adds a bit of metal."]),
       Ch("p6", "Your T-shirt has a small rip at the hem. Why does it grow so fast when pulled?", ["The pull crowds at the rip's tip", "The cloth there has become wet", "The threads there were thinner"], "Every thread at the tip takes far more than its share.", ["Dry ones rip just as well.", "They were the same as the rest."])],
      ("concentration", "Why do cracks start at sharp corners?", "Stress crowds together there, many times higher than in the rest of the part."),
      ("fatigue", "What is metal fatigue?", "Breaking after many small loads, each harmless by itself, as a tiny crack grows a bit each time."))


def ant(C):
    p = Sc("movie", "The giant ant", "A tiny ant, and the same ant as big as a house.")
    A = circ(-26, 0, 12) + circ(-4, 0, 8) + circ(20, 0, 15); LG = "M-10 4L-24 24M-4 6L-6 26M2 4L16 24"
    p.ground(210); p.path("a", A, "coral", x=60, y=196, scale=.4); p.path("l", LG, "coral", x=60, y=196, scale=.4, line=3); p.path("A", A, "coral", x=200, y=136, scale=2.6, o=0); p.path("L", LG, "coral", x=200, y=136, scale=2.6, line=3, o=0); p.text("t", 170, 238, "lifts 20 times its weight", 15)
    p.frame("An ant can carry 20 times its own weight. In the movies, a giant one throws trucks around.")
    p.frame("Blow a real ant up to the size of a house, and its legs would **snap** under its own body. Why?", mg(show("A", "L"), tx(t="couldn't even stand")))
    c = Sc("cube", "Bigger isn't just bigger", "A small cube and one with twice the side: 4 times the area, 8 times the volume.")
    def cb(x, y, s_): return poly((x, y), (x + s_, y), (x + s_, y + s_), (x, y + s_)) + poly((x + 3, y - 3), (x + s_ * .4, y - s_ * .32), (x + s_ * 1.38, y - s_ * .32), (x + s_ - 1, y - 3)) + poly((x + s_ + 3, y - 1), (x + s_ * 1.4, y - s_ * .3), (x + s_ * 1.4, y + s_ * .66), (x + s_ + 3, y + s_ - 4))
    c.path("a", cb(50, 150, 40), "sand"); c.path("b", cb(170, 110, 80), "sand", o=0)
    c.text("a1", 78, 216, "side 1", 15); c.text("b1", 220, 216, "side 2", 15, o=0); c.text("t", 170, 38, "", 16, "amber"); c.text("u", 170, 242, "", 15, "mint")
    c.frame("Start with a cube. Make a copy with **twice** the side.", show("b", "b1"))
    c.frame("Each face is now 2 × 2 = **4 times** as big. But it holds 2 × 2 × 2 = **8 times** as much stuff.", tx(t="area × 4, weight × 8"))
    c.frame("Strength goes with a leg's **area**. Weight goes with **volume**. So each time you scale something up, its weight outruns its strength. That's the **square-cube law**.", tx(u="twice the size, twice the stress"))
    q1 = N("vol", "You make a solid statue **{=k} times** as tall, with the same shape. How many times as heavy is it?", "=k*k*k", "times", "{=k} × {=k} × {=k} = {=k*k*k}.", [("=k", "It also gets wider and deeper."), ("=k*k", "That's its surface. Volume needs {=k} three times.")], vars={"k": [2, 3, 10]})
    q2 = N("stress", "Scaled up **{=k} times**, a statue weighs {=k*k*k} times as much, on ankles with {=k*k} times the area. How many times higher is the stress in the ankles?", "=k", "times", "{=k*k*k} ÷ {=k*k} = {=k}.", vars={"k": [2, 3, 10]})
    l = Sc("legs", "Look at the legs", "A mouse with thin legs, an elephant with legs like pillars.")
    l.ground(200); l.path("m", rr(-22, -20, 44, 22, 11) + circ(24, -16, 9) + rr(-14, 0, 3, 14, 1) + rr(10, 0, 3, 14, 1), "sand", x=74, y=186); l.path("e", rr(-56, -80, 112, 66, 30) + circ(62, -62, 24) + rr(-46, -30, 26, 56, 5) + rr(18, -30, 26, 56, 5) + rr(74, -56, 11, 62, 5), "slate", x=214, y=172); l.text("a", 74, 232, "thin legs", 15); l.text("b", 214, 232, "legs like pillars", 15)
    l.frame("Nature knows the rule. Small animals get away with legs like toothpicks. Big ones need pillars.")
    l.frame("Buildings and bridges follow it too. You can't just enlarge a small one. Its parts must get thicker **faster** than it gets taller.")
    q3 = Ch("model", "A balsa-wood model bridge holds ten times its own weight. You build the same bridge 20 times as big, from the same wood. It will…", ["hold far less for its weight", "hold just as well for its weight", "hold far more for its weight"], "20 times the size, 20 times the stress from its own weight alone.", ["Weight outruns strength as you scale up.", "It's the small one that's impressive."])
    h = Sc("heat", "Small things lose heat fast", "A small animal has a lot of skin for its volume; a big one has little.")
    h.ball("a", 80, 130, 18, "sand"); h.ball("b", 230, 130, 60, "sand")
    for k in range(6): an = math.radians(60 * k); h.arrow("x%d" % k, 80 + 24 * math.cos(an), 130 + 24 * math.sin(an), 18 * math.cos(an), 18 * math.sin(an), "coral")
    h.text("a1", 80, 214, "lots of skin", 15); h.text("b1", 230, 214, "little skin", 15); h.text("t", 170, 40, "for each pound inside", 15, "amber")
    h.frame("The law cuts both ways. Small things have lots of **surface** for their volume, so they cool, dry and dissolve quickly.")
    h.frame("A mouse loses heat so fast that it must eat a quarter of its weight every day. An elephant's problem is getting **rid** of heat. Hence the big ears.")
    q4 = Ch("ice", "Which cools a drink faster: one big ice cube, or the same ice crushed?", ["Crushed ice", "The big cube", "They're the same"], "Same ice, far more surface touching the drink.", ["It has the least surface. That's why it lasts longer.", "The amount is the same, but not the surface."])
    rule = Z("rule", "Make something twice as big: its area grows {{4}} times, its weight {{8}} times. Strength follows the {{area}}, so big things struggle under their own weight.", ["2", "6", "volume"], "Areas are squared, volumes are cubed.")
    back = Ch("answer", "Why can't there be an ant as big as a house?", ["Its weight would outgrow its legs' strength", "Its legs would become weaker material", "Its food would run out in a few minutes"], "1,000 times the size means 1,000 times the stress.", ["Same stuff, same strength per square inch.", "It would collapse before lunch."], label="Back to the movie", review=False)
    L(C, "ant", "Could there be an ant as big as a house?", 8, "🐜", "work out how area and weight grow with size, and what that does to big and small things.",
      [p, c, q1, q2, l, q3, h, q4, rule, back],
      [N("p1", "A pizza is twice as wide as another, just as thick. How many times as much pizza?", 4, "times", "Only two directions grew: 2 × 2."),
       N("p2", "A box is 3 times as long, wide and tall as another. How many small boxes fit inside?", 27, "boxes", "3 × 3 × 3."),
       Ch("p3", "Why does kindling catch fire when a log won't?", ["It has more surface for its weight", "It's made of a drier kind of wood", "It has more energy in each pound"], "Heat gets in, and air gets at it, from all sides.", ["Even from the same log, it lights sooner.", "Same wood, same energy."]),
       Ch("p4", "Babies get cold faster than adults because…", ["they have more skin for their weight", "their blood is colder than an adult's", "they're made of a lighter material"], "Small body, large surface.", ["It's the same temperature.", "About the same stuff."]),
       TF("p5", "Doubling every measurement of a water tank doubles how much it holds.", False, "It holds 8 times as much."),
       Ch("p6", "A flea can jump 100 times its height. A person-sized flea…", ["couldn't, since weight outruns muscle", "could, since it's built the same way", "could jump even higher than that"], "Muscle strength goes with area, weight with volume.", ["Same shape, but a very different balance.", "It would do well to stand up."])],
      ("square-cube", "What is the square-cube law?", "Scale something up 2 times: its areas (and strength) grow 4 times, but its weight grows 8 times."),
      ("surface", "Why do small things cool and dissolve faster than big ones?", "They have more surface for each bit of volume."))


def structures_mix(C):
    p = Sc("deck", "Building a deck", "A deck on posts beside a house.")
    p.thing("h", HOUSE, 70, 212, "coral", scale=1.6); p.ground(214); p.rect("d", 140, 140, 170, 12, "sand", r=3); p.path("ps", rr(148, 152, 12, 62, 2) + rr(290, 152, 12, 62, 2), "sand"); p.path("br", "M154 208L294 156", "mint", line=5, o=0); p.text("t", 230, 110, "10 people?", 15, "amber")
    p.frame("You're planning a deck behind the house. It has to hold ten people, and not wobble.")
    steps = [p, Ch("m1", "The deck's posts carry the load straight down to the ground. They are in…", ["compression", "tension", "neither of them"], "They stand, so they're squeezed.", ["Hanging things are pulled.", "They carry everything above them."], review=False),
             N("m2", "Ten people weigh 8,000 N, shared by 4 posts. How many newtons does each post carry?", 2000, "newtons", "8,000 ÷ 4.", review=False),
             N("m3", "A post stands on a block of 400 cm² and carries 2,000 N. How many newtons press on each cm² of soil?", 5, "N/cm²", "2,000 ÷ 400 = 5.", [(800000, "Divide the force by the area.")]),
             Ch("m4", "The floor feels bouncy. Which change stiffens it most?", ["Joists twice as deep", "Joists twice as wide", "Twice as many nails"], "Twice the depth is 8 times as stiff.", ["Only twice as stiff.", "Nails hold it together, but the joists still bend."]),
             Ch("m5", "Empty, the deck sways sideways when you push it. What does it need?", ["Diagonal braces", "Thicker floorboards", "A coat of sealer"], "Posts and beams alone make rectangles that fold. Triangles don't.", ["Still rectangles.", "Good against rain only."], pic=pic("deck", 0, {"t": {"text": ""}}), after=show("br")),
             N("m6", "The bolts break at 12,000 N each, and you want a safety factor of 4. What's the most each may carry?", 3000, "newtons", "12,000 ÷ 4 = 3,000."),
             Ch("m7", "You must cut a notch in a beam for a pipe. What shape is safest?", ["A round hole near the middle", "A sharp notch in the bottom", "A square cut along the top"], "Round, so stress can't crowd, and in the middle, where there's least pull or squeeze.", ["The bottom is pulled hardest, and a sharp notch crowds the stress.", "The top is squeezed hard, and square corners are bad."])]
    L(C, "structures-mix", "Will the deck hold ten people?", 8, "🔨", "A mixed review. After this you can use tension, stiffness, stress, bracing and safety factors on one building job.", steps,
      [Ch("p1", "Which is in tension?", ["The cable of a crane", "The leg of a chair", "The wall of a house"], "It hangs, so it's pulled.", ["Squeezed.", "Squeezed."]),
       N("p2", "A beam 3 times as deep is how many times as stiff?", 27, "times", "3 × 3 × 3."),
       N("p3", "A spring stretches 4 cm under 20 N. How far under 50 N?", 10, "cm", "5 N for each cm: 50 ÷ 5."),
       Ch("p4", "A bolt snaps after two years of vibration, never overloaded. The cause is…", ["fatigue", "compression", "buckling"], "Many small loads, one growing crack.", ["That's just being squeezed.", "That's bowing under a squeeze, all at once."]),
       N("p5", "A tent is scaled up to twice the size in every direction. How many times as much cloth does it need?", 4, "times", "Cloth is area: 2 × 2."),
       TF("p6", "Steel bends before it breaks, and that's a good thing.", True, "It's a warning, and the bending soaks up energy.")],
      ("ductile", "Why do engineers like materials that bend before they break?", "Bending gives a warning and soaks up energy. Brittle materials snap without notice."))


def build(C):
    C.unit("structures", "Structures", "Bridges, beams and cables: what holds things up, and what makes them break.")
    for f in (bridge, beam, truss, heel, cable, window, ant, structures_mix): f(C)
