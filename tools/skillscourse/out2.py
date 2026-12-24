"""Bushcraft and survival, unit 2: Shelter and knots."""
from kit import *


def build(c):
    c.unit("shelter", "Shelter and knots", "A dry, warm place for the night, and the two knots that hold it up.")

    # ---------------------------------------------------------------- 1
    two = S("two", "Two shelters, one freezing night", "A large shelter and a tiny one, each with a person inside.",
        [poly("bg", [(20, 214), (110, 60), (200, 214)], 'leaf'), hole("bi", pts([(50, 214), (110, 106), (170, 214)])), person("p", 116, 214, .62, lying=True), poly("sm", [(222, 214), (274, 150), (326, 214)], 'leaf'), hole("si", pts([(238, 214), (274, 172), (310, 214)])), person("q", 280, 212, .5, lying=True), t("a", 110, 238, "Room to stand", None, 14), t("b", 274, 238, "Barely fits", None, 14)],
        F("Both are made of branches and leaves. One took four hours and you can stand up in it. The other took two, and you can hardly turn over in it."),
        F("It's going to be 30 degrees tonight. You have no sleeping bag. Which one do you want?"))
    air = S("air", "You are the heater", "A person warming the air of a big space and of a small space.",
        [rect("b", 24, 50, 140, 150, 'slate', 14, o=.5), rect("s", 206, 124, 112, 76, 'slate', 14, o=.5), person("p", 98, 196, .72, lying=True), person("q", 266, 196, .72, lying=True), dots("d1", 6, [36, 62, 116, 90], 'amber', 5, 14), dots("d2", 14, [214, 132, 96, 36], 'amber', 5, 14), t("a", 94, 228, "Heat spreads thin", 'sky', 14), t("c", 262, 228, "Heat stays close", 'amber', 14)],
        F("There's no stove in there. The only heater is **you**, about as strong as an old light bulb: 100 watts."),
        F("In a big room, that warmth drifts up and away. In a tiny one, it stays around your body. So build it just **big enough to lie in**."))
    debris = S("debris", "A bed first, then the roof", "A layered debris hut: ridge pole, ribs, a thick heap of leaves, and a thick bed.",
        [line("gr", "M10 220H330", 'slate', 5), rect("bd", 78, 190, 184, 28, 'leaf', 10), t("lb", 170, 244, "Bed: thick as your forearm", 'leaf', 14), person("p", 180, 190, .9, lying=True), curve("rf", [(48, 218), (96, 116), (170, 96), (244, 116), (292, 218)], 'sand', 9, o=0), curve("lv", [(28, 216), (82, 90), (170, 66), (258, 90), (312, 216)], 'leaf', 26, o=0), t("lr", 170, 36, "Roof: two to three feet of leaves", 'leaf', 14, o=0)],
        F("The cold ground pulls out more heat than the air. So start with the **bed**: dry leaves or needles, piled high. They pack down, so pile on more."),
        F("Then a long pole from the ground to a stump, with branches leaning on both sides like **ribs**.", on("rf")),
        F("Then heap on **two to three feet** of leaves. It's the dead air between them that keeps you warm. Close the door with your pack.", on("lv", "lr"), "How long does this take?", "Two or three hours with bare hands, longer than most people think. That's why you start while it's light, and why a big trash bag and a small tarp in your pack are worth so much."))
    c.lesson("small", "Why the smallest shelter is the warmest", 7, "🍂", "After this you can build a shelter that keeps you warm without a fire.", [two, air,
        C("which", "No fire, no sleeping bag. Which shelter is warmer?", ["The one you barely fit into", "The one you can stand up in", "They're equal, leaves are leaves"], "You heat the air around you. Less air, warmer air.", ["You'd be heating a room with a light bulb.", "Same walls, but far more air to warm."], pic=("two", 1)),
        debris,
        C("bed", "You have one hour of light and one big pile of leaves. Where do they go first?", ["Under you", "Over you", "In front of the door"], "Lying on bare ground, no roof can keep you warm.", ["The roof comes next. The ground cools you faster.", "Block that with your pack at the end."]),
        O("steps", "Build it. Put the steps in order.", ["Find a dry, safe spot", "Pile up a thick bed", "Set the ridge pole", "Lean the ribs on it", "Heap on the leaves", "Close the door with your pack"], "Bed before roof."),
        Z("rule", "Build it {{small}}, make the {{bed}} first, and pile the roof {{two}} feet thick or more.", ["tall", "wall"], "You are the heater, and the leaves are the blanket."),
        back(C("answer", "Four hours of work or two. Which is better?", ["Two: the small one is also warmer", "Four: more work means more warmth", "Neither: walk through the night"], "Save the time for firewood and water.", ["The extra work only made more cold air.", "Night falls hurt people."], review=False)),
        P(C("wet-leaves", "It has rained, and all the leaves on top are wet. What do you do?", ["Dig under the top layer for dry ones", "Use the wet ones, leaves are leaves", "Skip the bed and sleep standing up"], "The top inch is often the only wet part."), True),
        P(C("snow", "Could snow keep you warm?", ["Yes, it's full of trapped air", "No, it's frozen water", "Only when it melts"], "A snow hole stays near freezing when it's far colder outside. Keep an air hole open.")),
        P(C("bag", "You have one big trash bag. What's its best use tonight?", ["Stuffed with leaves, you inside", "As a flag on a tree", "Spread flat over the roof"], "Then you're wearing a sleeping bag. Keep your face out of it.")),
        P(C("evergreen", "Which is a good mattress?", ["A deep pile of dry pine needles", "One big flat stone, swept clean", "Fresh mud, smoothed by hand"], "Springy and full of air.")),
        P(C("fire-in", "Can you light a small fire inside a leaf shelter?", ["No, it burns and it fills with smoke", "Yes, if it's really small", "Yes, near the door"], "Dry leaves all around you: one spark is enough.")),
        P(TF("heater", "In a shelter without a fire, all the warmth comes from your own body.", True, "That's why the space has to be small.")),
    ], [("hut-size", "How big should an emergency shelter be?", "Just **big enough to lie in**. Your body is the only heater."),
        ("hut-first", "A leaf shelter on a dry evening. What do you build first: roof or bed?", "The **bed**. The ground steals heat fastest.")])

    # ---------------------------------------------------------------- 2
    spot = S("spot", "A flat spot, right by the creek", "A valley with a tent by a creek, a dead tree, and a slope.",
        [blob("hl", [(-20, 250), (-20, 110), (60, 104), (130, 176), (210, 196), (260, 190), (360, 128), (360, 260), (170, 270)], 'slate'), path("cr", "M196 196Q216 208 240 193L240 210Q216 220 196 210Z", 'mint'), poly("tn", [(142, 186), (168, 146), (194, 192)], 'amber'), line("dt", "M262 190L254 70M257 110L278 84M256 130L236 108", 'sand', 7), t("n", 116, 64, "Flat, soft, water close by")],
        F("Soft grass, flat, with water ten steps away. A tall gray tree without leaves gives a bit of character."),
        F("It's the first place everyone picks. By morning it has four ways to ruin your night. Can you see them?", {"n": {"text": "Four problems"}}))
    four = S("four", "Look up, around and down", "The same valley with four dangers marked, and a better place halfway up the slope.",
        [blob("hl", [(-20, 250), (-20, 110), (60, 104), (130, 176), (210, 196), (260, 190), (360, 128), (360, 260), (170, 270)], 'slate'), path("cr", "M196 196Q216 208 240 193L240 210Q216 220 196 210Z", 'mint'), poly("tn", [(142, 186), (168, 146), (194, 192)], 'amber'), line("dt", "M262 190L254 70M257 110L278 84M256 130L236 108", 'sand', 7),
         ring("r1", 257, 100, 34, 'coral', 4, o=0), dots("co", 0, [120, 130, 120, 56], 'sky', 6, 14), arrow("wu", 218, 204, [0, -34], 'mint', o=0), poly("t2", [(6, 108), (32, 66), (58, 107)], 'amber', o=0), tick("k", 82, 84, 1, o=0), t("n", 140, 62, "Up: a dead tree", 'coral')],
        F("**Look up.** Dead trees and hanging branches fall without warning. Campers call them **widow-makers**.", on("r1")),
        F("**Look down.** Creeks rise overnight, even when it rains far away. Never camp in a dry stream bed.", mix(off("r1"), on("wu"), {"n": {"text": "Down: rising water"}})),
        F("Cold air is heavy. It runs downhill and collects in the **valley bottom**, and that's where the damp is too.", mix(off("wu"), {"co": {"n": 14}, "n": {"text": "Low: a pool of cold air"}})),
        F("Better: a bit **up the slope**, on level ground, out of the wind, about 200 feet from the water.", mix(on("t2", "k"), {"co": {"n": 0}, "tn": {"o": 0}, "n": {"text": "A little higher, sheltered", "x": 190}}), "Why 200 feet from the water?", "It keeps the stream clean, leaves animals their way to drink, and means fewer bugs for you. 200 feet is about 70 big steps. The same goes for a bathroom: 200 feet from water, in a hole six to eight inches deep."))
    c.lesson("site", "The perfect spot by the creek", 7, "🏞️", "After this you can pick a campsite that's still good at 4 AM.", [spot, four,
        C("tree", "The only level spot is under a big dead tree. There's no wind. What do you do?", ["Look for another spot", "Camp there, since it's calm", "Tie the tent to the trunk"], "Dead trees fall on calm nights too.", ["They come down without any wind.", "Then you'd be even closer."], pic=("four", 0, off("n")), after={"n": {"text": "Up: a dead tree"}}),
        C("cold-air", "Why is the valley bottom the coldest place at night?", ["Cold air sinks and collects there", "The moon doesn't shine there", "Rivers are made of melted ice"], "Even 50 feet higher can be noticeably warmer.", ["Moonlight carries no warmth.", "The creek adds damp, but the cold air is the bigger part."], pic=("four", 1), after=mix(off("wu"), {"co": {"n": 14}, "n": {"text": "Low: a pool of cold air"}})),
        N("steps", "One big step is about 3 feet. About how many steps make 210 feet?", 70, "steps", "210 ÷ 3 = 70.", None, [(630, "Divide by 3: each step covers 3 feet.")], review=False),
        O("look", "You've found a level place. Check it in this order.", ["Up: dead trees and branches", "Around: wind, slope, lightning", "Down: water, ants, sharp stones", "Lie down and try it", "Set up the tent"], "Two minutes, before you unpack."),
        Z("rule", "Look {{up}} for dead trees, stay out of the {{low}} spots, and camp {{200}} feet from water.", ["20", "sunny"], "Up, low, far."),
        back(C("answer", "So, the flat spot by the creek?", ["No, go a little way up the slope", "Yes, but on the other bank", "Yes, but only in summer"], "Fetch your water and carry it up.", ["Both banks flood.", "Summer storms make creeks rise fastest."], review=False)),
        P(C("wash", "In the desert, a dry sandy stream bed looks like a perfect bed. What's the danger?", ["A flood from a storm miles away", "The sand is too soft for tents", "Fish may come at night"], "Flash floods arrive under a blue sky."), True),
        P(C("ridge", "Why not right on top of the ridge, for the view?", ["Wind and lightning", "Too many bugs", "The ground is too flat"], "Halfway up is the sweet spot.")),
        P(C("door", "Which way do you turn the tent's door?", ["Away from the wind", "Into the wind", "Toward the water"], "Wind in the door lifts the tent and fills it with rain.")),
        P(C("dip", "A shallow dip looks cozy. Rain is coming. What happens?", ["It turns into a puddle", "It stays driest", "It gets windy"], "Water goes where cold air goes: down.")),
        P(C("branch", "What does “look up” mean at a campsite?", ["Check for dead trees and hanging branches", "Watch the sky for shooting stars", "Make sure there's shade at noon"], "It's the first check, because it's the one that can kill you.")),
        P(TF("creek-loud", "Camping beside a loud stream has another downside: you can't hear someone calling, or an animal.", True, "It covers up other sounds.")),
    ], [("widowmaker", "What's a widow-maker?", "A **dead tree or loose branch** that can fall on you. Look up before you camp."),
        ("camp-water", "How far from water do you camp?", "About **200 feet**, 70 big steps, and a bit up the slope.")])

    # ---------------------------------------------------------------- 3
    flap = S("flap", "The tarp flapped all night", "A flat tarp tied to four trees with water pooling in the middle.",
        [tree("a", 44, 220, 1.3), tree("b", 296, 220, 1.3), curve("tp", [(58, 104), (110, 128), (170, 144), (230, 128), (282, 104)], 'lav', 8), path("wt", "M124 134Q170 156 216 134Q170 130 124 134Z", 'mint'), rect("gr", 0, 220, 340, 30, 'leaf', 4), person("p", 176, 220, .8, lying=True), dots("rn", 18, [20, 14, 300, 84], 'mint', 4, 18), t("n", 170, 184, "Flat and full", None, 14)],
        F("You tied the four corners to four trees, high and flat. At 2 AM a gallon of water lands on your chest."),
        F("The tarp is fine. Its **shape** is wrong. What does a roof need?"))
    aframe = S("aframe", "A line, a slope, and low sides", "A tarp hung over a rope between two trees, its edges pegged near the ground, with wind and rain coming from one side.",
        [rect("gr", 0, 214, 340, 36, 'leaf', 4), line("rp", "M20 78H320", 'sand', 4), t("lr", 256, 66, "Ridge line", 'sand', 14), poly("tl", [(170, 78), (72, 204), (80, 212), (176, 92)], 'lav', o=0), poly("tr", [(170, 78), (268, 204), (260, 212), (164, 92)], 'lav', o=0), person("p", 180, 212, .9, lying=True), flow("w", 6, 150, [70, 0], 'sky', o=0), dots("rn", 0, [20, 20, 300, 50], 'mint', 4, 14), line("s1", "M72 204L50 218", 'sand', 3, o=0), line("s2", "M268 204L290 218", 'sand', 3, o=0), ball("dot", 170, 78, 6, 'sand', o=0)],
        F("Tie a rope tightly between two trees, about waist high. That's the **ridge line**."),
        F("Lay the tarp over it (here you look along the rope) and pull both sides down and out. Now water runs **off** instead of collecting.", mix(on("tl", "tr", "s1", "s2", "dot"), off("rp"), {"rn": {"n": 14}, "lr": {"y": 82, "x": 236}})),
        F("Turn one **side toward the wind**, not an open end. And peg it low: the lower the edge, the less wind and rain gets in.", on("w")),
        F("It should be tight like a drum. A loose tarp flaps, tears, and keeps you awake.", None, "No trees around?", "Use two hiking poles or a line from one pole to the ground. Or lay the tarp over yourself like a taco, with half of it under you. Any roof you can put up in five minutes beats a perfect one you never finish."))
    c.lesson("tarp", "A gallon of water at 2 AM", 7, "⛺", "After this you can turn a flat sheet into a roof that sheds rain and wind.", [flap, aframe,
        C("pool", "Why did water collect on the flat tarp?", ["There was no slope for it to run off", "The cloth was too thin for the rain", "The four trees moved in the wind"], "A few drops make a dent, and the dent collects more.", ["Even thick cloth sags when it's flat.", "Then it would have shaken the water off."], pic=("flap", 1)),
        C("wind", "Wind and rain come from the left. How do you set the tarp?", ["One sloping side faces the wind", "An open end faces the wind", "It doesn't matter with a tight rope"], "The slope pushes the wind over you.", ["The wind would blow straight through your bed.", "Even a tight tarp is open at the ends."], pic=("aframe", 1), after=on("w")),
        O("steps", "Put the tarp up. What's the order?", ["Check for dead branches overhead", "Feel where the wind comes from", "Tie the ridge line tight", "Lay the tarp over it", "Stake the windy side first, low", "Pull the other side tight"], "Windy side first, or it flies away."),
        Z("rule", "Tie a tight {{ridge}} line, give the tarp a {{slope}}, and put a {{side}} to the wind.", ["corner", "door"], "Slope for water, side for wind."),
        back(C("answer", "What did last night's roof need?", ["A ridge and two sloping sides", "A thicker cloth in the middle", "Four stronger trees to hold it"], "Same tarp, same rope, dry bed.", ["It would just hold a bigger puddle.", "The trees did their job."], review=False)),
        P(C("height", "It's cold and stormy. How high do you tie the ridge?", ["Low, just enough to crawl in", "High, so that you can stand", "At eye level, for the view"], "Low is warm and quiet. High is for sunny afternoons."), True),
        P(C("run", "Rain runs along the ridge rope and drips on your bed. What stops it?", ["A short string tied to the rope as a drip line", "A second rope right next to it", "Wiping the rope every hour"], "The water follows the string down and drips off outside.")),
        P(C("stake", "How do you push a tent stake in so that it holds?", ["Leaning away from the tent", "Straight up and down", "Leaning toward the tent"], "Then the pull drives it into the ground instead of out.")),
        P(C("rock", "The ground is solid rock. What holds the tarp's corners?", ["Heavy stones or logs on the lines", "More rope on the ridge line", "Nothing, so leave them loose"], "Tie the line around a stone and pile more on top.")),
        P(C("condense", "In the morning the inside of the tarp is wet, but it didn't rain. Where's the water from?", ["Your breath, on the cold cloth", "The ground rope", "A hole in the tarp"], "Leave a gap at the top or the end so that damp air gets out.")),
        P(TF("trash", "A flat roof is fine as long as the cloth is waterproof.", False, "Waterproof is what makes the puddle. It needs a slope.")),
    ], [("tarp-shape", "What shape sheds rain and wind?", "A tight **ridge line** with two low, sloping sides, one of them **toward the wind**.")])

    # ---------------------------------------------------------------- 4
    slip = S("slip", "The loop that must not close", "A person holding a loop of rope around the chest.",
        [line("rp", "M170 134V6", 'amber', 8), person("p", 170, 236, 1.6), ring("lp", 170, 176, 42, 'amber', 8), t("n", 268, 70, "It must not tighten")],
        F("Someone has slipped down a bank. You throw them a rope with a loop for around the chest."),
        F("An ordinary slip knot would close like a noose when you pull. You need a loop that keeps its size, and still opens easily after a heavy pull.", {"n": {"text": "What knot?"}}))
    def bow(o): return [rope("a", [(238, 186), (214, 158), (190, 134), (180, 116)], 'amber', o=o[0]), rope("tl", [(166, 112), (166, 136), (160, 160), (146, 186)], 'amber', o=o[2]),
        rope("bh", [(192, 62), (180, 48), (160, 42), (140, 48), (132, 62)], 'amber', o=o[1]),
        rope("st", [(160, 6), (160, 40), (158, 84), (154, 112), (164, 136), (182, 142)], 'sand'), rope("lp", [(182, 142), (202, 132), (204, 106), (186, 88), (158, 88), (126, 112), (104, 160), (116, 214), (168, 240), (220, 224), (238, 186)], 'sand'),
        rope("up", [(180, 116), (184, 96), (194, 78), (192, 62)], 'amber', o=o[0]), rope("dn", [(132, 62), (136, 84), (152, 100), (166, 112)], 'amber', o=o[2]), ball("hd", 180, 116, 5, 'amber', o=o[0])]
    bowl = S("bowl", "The rabbit, the hole and the tree", "Tying a bowline: a small loop, the end up through it, around behind the long rope, and back down.",
        [bow((0, 0, 0)), t("l1", 262, 30, "Tree", None, 14), line("n1", "M240 26H174", 'white', 2), t("l2", 276, 116, "Hole", None, 14), line("n2", "M254 112H212", 'white', 2), t("l3", 286, 200, "Rabbit", 'amber', 14)],
        F("The long rope is the **tree**. Make a small loop in it: that's the rabbit **hole**. The short end is the **rabbit**."),
        F("The rabbit comes **up** out of the hole.", on(*ropes("a", "up"))),
        F("It runs **around behind** the tree.", on(*ropes("bh"))),
        F("And goes back **down** the same hole. Hold the rabbit's end and its side of the loop together, and pull the tree tight.", on(*ropes("dn", "tl"))),
        F("That's a **bowline**. It doesn't slip, and after a heavy pull you can bend its back and it opens again.", None, "How do I check it?", "Two strands of the end lie side by side in the small loop, and the end hugs the tree like a collar. Leave a tail as long as your hand: a bowline can shake loose when there's no pull on it. For climbing, people use a different knot."))
    c.lesson("bowline", "A loop that never tightens", 8, "🪢", "After this you can tie a bowline, the most useful loop there is.", [slip, bowl,
        O("steps", "Tie a bowline. Put the moves in order.", ["Make a small loop in the long rope", "Bring the end up through it", "Pass the end around behind the long rope", "Bring it back down through the loop", "Pull tight and check the tail"], "Hole, up, around, down, tight."),
        C("next", "The rabbit has come up out of the hole. Where does it go now?", ["Around behind the tree", "Straight back down the hole", "Around the big loop"], "Going around the long rope is what locks it.", ["Then it just falls out again.", "That's not part of this knot."], pic=("bowl", 1), after=on(*ropes("bh"))),
        C("why-bow", "Why not a slip knot for a person?", ["It tightens until they can't breathe", "It takes much longer to tie", "It needs a much thicker rope"], "Fixed loops for people, always.", ["It's quicker, in fact. That's the temptation.", "Any rope can choke."]),
        TF("tail", "A bowline can come loose when the rope is slack and moving, so leave a long tail.", True, "At least a hand's length."),
        Z("rule", "The rabbit comes {{up}} the hole, goes around {{behind}} the tree, and back {{down}} the hole.", ["over", "through"], "Say it while you tie it."),
        P(C("use1", "Which job suits a bowline?", ["Tying a line around a tree", "Joining two shoelaces", "Closing a bag tightly"], "It holds the tree without crushing it, and comes off easily."), True),
        P(C("jam", "Your bowline held a heavy load all night. How do you open it?", ["Bend the collar back, then loosen it", "Cut the rope beside the knot", "Pull on the long end harder"], "That's its great strength: it doesn't jam.")),
        P(C("fell", "You pull, and your knot falls apart. What's the most likely mistake?", ["The end didn't go behind the tree", "The rope was too long", "The loop was too large"], "No turn around the long rope, no lock.")),
        P(C("practice", "What's the best way to learn it for good?", ["Tie it ten times a day for a week", "Read about it once more", "Watch someone else do it"], "Then try it with your eyes closed. A shoelace is enough.")),
        P(C("climb", "Would you climb a cliff on a bowline you just learned?", ["No, climbing needs training and other knots", "Yes, it never slips under a load", "Yes, if the rope is thick enough"], "For a person on a cliff you need instruction and the proper gear.")),
        P(C("bearbag", "You want a loop at the end of a line to clip things to. Which knot?", ["A bowline", "A shoelace bow", "A slip knot"], "Fixed size, easy to undo.")),
    ], [("bowline-tale", "How do you tie a bowline?", "Small loop. The rabbit comes **up the hole, around behind the tree, back down the hole**."),
        ("bowline-why", "What's a bowline good for?", "A loop that **won't slip or jam**.")])

    # ---------------------------------------------------------------- 5
    sag = S("sagrope", "It was tight when you went to bed", "A tent line that has gone slack, tied to a stake.",
        [rect("gr", 0, 214, 340, 36, 'leaf', 4), poly("tn", [(-10, 214), (70, 80), (84, 214)], 'lav'), curve("rp", [(70, 84), (150, 170), (276, 206)], 'sand', 6), line("st", "M270 226L284 184", 'slate', 9), t("n", 220, 90, "3 AM, damp and slack")],
        F("Some cords stretch when they get wet, and stakes shift. At 3 AM the tent sags onto your face."),
        F("You could untie the knot with cold fingers in the dark. Or you could have used a knot that **slides when you push it, and grips when the rope pulls**.", {"n": {"text": "A knot that slides?"}}))
    def coil(i, x, c='amber', **k): return rope(i, [(x - 7, 132), (x - 5, 116), (x + 5, 106), (x + 7, 92)], c, 8, **k)
    taut = S("taut", "Two turns inside, one outside", "Tying a taut-line hitch on a rope that goes around a stake.",
        [line("sk", "M300 176V54", 'slate', 14), rope("bk", [(300, 92), (314, 112), (300, 136), (250, 142), (196, 138)], 'amber'), rope("mn", [(8, 112), (100, 112), (200, 112), (286, 100), (300, 92)], 'sand'), coil("c1", 196, o=0), coil("c2", 176, o=0), rope("ov", [(170, 134), (150, 142), (130, 138)], 'amber', o=0), coil("c3", 130, o=0), rope("en", [(137, 92), (146, 78), (150, 60)], 'amber', o=0), t("a", 60, 92, "To the tent", None, 14), t("l1", 212, 74, "", 'amber', 14), t("l3", 96, 172, "", 'amber', 14), arrow("sl", 160, 206, [-50, 0], 'mint', o=0), t("n", 176, 238, "", 'mint', 14)],
        F("Take the rope around the stake and bring the end back beside the long line."),
        F("Wrap the end around the long line **twice, toward the stake**, inside the loop.", mix(on(*ropes("c1", "c2")), {"l1": {"text": "2 turns inside"}})),
        F("Now go past those turns and wrap **once more**, on the tent side. Pull it snug.", mix(on(*ropes("ov", "c3", "en")), {"l3": {"text": "1 turn outside"}})),
        F("It's a **taut-line hitch**. Slide it by hand to tighten the line. When the rope pulls, the turns bite and it stays.", mix(on("sl"), {"n": {"text": "Slides by hand, grips under load"}}), "Does it always hold?", "It needs some friction. On very slippery or stiff cord, add a third turn inside the loop. And it holds a tent, not a person."))
    c.lesson("tautline", "The rope went slack at 3 AM", 7, "🎗️", "After this you can tie a knot that you can slide to tighten a rope.", [sag, taut,
        C("count", "How many turns go inside the loop, on the stake's side?", ["Two", "One", "Four"], "Two inside, one outside.", ["One would slip. The second is what grips.", "It would hold, but it's hard to slide."], pic=("taut", 0), after=mix(on(*ropes("c1", "c2")), {"l1": {"text": "2 turns inside"}})),
        C("grip", "Why does it hold when the rope pulls?", ["The turns press harder on the rope", "The knot sticks to the stake", "The rope gets thicker"], "More pull, more grip. Your hand moves the whole knot, so nothing presses.", ["It isn't touching the stake.", "It gets a little thinner, if anything."]),
        O("steps", "Put the moves in order.", ["Around the stake", "End back beside the long line", "Two turns inside the loop", "One turn outside it", "Snug it up and slide it tight"], "Around, two, one."),
        C("tighten", "The line is slack. Which way do you slide the knot?", ["Away from the stake, toward the tent", "Down against the stake", "Around the stake once more"], "The loop gets longer, and the line gets shorter.", ["That makes the loop smaller and the line looser.", "You'd have to untie it for that."], pic=("taut", 2), after=on("sl")),
        Z("rule", "A taut-line hitch has {{two}} turns inside and {{one}} outside. It {{slides}} by hand and {{grips}} under load.", ["three", "slips"], "Two in, one out."),
        P(C("which1", "Tent line to a stake, adjustable. Which knot?", ["Taut-line hitch", "Bowline", "Shoelace bow"], "The bowline's loop never changes size. Here you want it to."), True),
        P(C("which2", "Rope around a tree for the ridge line, fixed. Which knot at the first end?", ["Bowline", "Taut-line hitch", "None, just hold it"], "One end fixed, the other end adjustable: that's a whole ridge line.")),
        P(C("slippery", "Your cord is thin and slippery and the knot creeps. What helps?", ["One more turn inside the loop", "Wet the cord", "A longer tail"], "More turns, more friction.")),
        P(C("hang", "Can you hang from a taut-line hitch?", ["No, it can slide", "Yes, it grips under load", "Yes, with two of them"], "It's a tent knot. A jerk can make it slip.")),
        P(C("trip", "What do you hang on your tent lines at night?", ["Something bright", "Wet socks", "Food"], "Everyone trips over them once.")),
        P(TF("untie", "To tighten a taut-line hitch you have to untie it first.", False, "Just slide it.")),
    ], [("tautline-turns", "How is a taut-line hitch tied?", "Around the stake, **two turns inside** the loop, **one outside**."),
        ("knots-two", "Which two knots put up a tarp?", "**Bowline** at the fixed end, **taut-line hitch** at the adjustable end.")])

    # ---------------------------------------------------------------- 6
    rumble = S("rumble", "Thunder on the ridge at two o'clock", "A person on a ridge under a dark cloud with a flash.",
        [path("cl", sp([(120, 60), (170, 30), (230, 36), (290, 26), (330, 60), (280, 84), (180, 86)]), 'slate'), blob("hl", [(-20, 270), (-10, 200), (80, 150), (150, 118), (220, 166), (350, 210), (360, 270)], 'slate'), person("p", 150, 122, .7), line("bo", "M262 84L244 116H262L248 150", 'amber', 5), t("n", 70, 112, "Boom, 12 seconds", None, 14)],
        F("A flash, and twelve seconds later the rumble. It isn't raining where you are, and the summit is ten minutes away."),
        F("Twelve seconds is about two and a half miles. Far enough to finish the climb?", {"n": {"text": "2.5 miles away"}}))
    strike = S("strikes", "If you can hear it, it can hit you", "A mountain with high, exposed places marked and lower forest marked.",
        [path("cl", sp([(40, 50), (100, 24), (170, 34), (230, 22), (300, 48), (240, 74), (100, 74)]), 'slate'), blob("hl", [(-20, 280), (-10, 214), (70, 170), (150, 110), (230, 180), (350, 224), (360, 280)], 'slate'), line("bo", "M158 74L142 90H158L150 108", 'amber', 5, o=0), tree("a", 262, 214, .5), tree("b", 288, 220, .52), tree("d", 314, 226, .5), tree("e", 60, 178, .8), ring("r1", 150, 110, 20, 'coral', 4, o=0), ring("r2", 60, 130, 44, 'coral', 4, o=0), ring("r3", 290, 196, 42, 'mint', 4, o=0), t("n", 236, 116, "Can reach 10 miles")],
        F("Lightning can strike **ten miles** from the storm. If you hear thunder, you're already in range."),
        F("It takes the easy way: the **top** of a ridge, a lone tall tree, open water, anything that sticks out. That includes you.", mix(on("bo", "r1", "r2"), {"n": {"text": "High, alone, open"}})),
        F("Get off the ridge now. Best is a building or a car. Otherwise go **down**, among low trees of even height, away from water, wire fences and cave mouths.", mix(off("bo", "r1", "r2"), on("r3"), {"n": {"text": "Low, even trees"}})),
        F("With a group, **spread out**, so that one strike can't hit everyone. Wait **30 minutes** after the last thunder.", {"n": {"text": "Then wait 30 minutes"}}, "Is a tent safe?", "No. A tent gives no protection at all, and neither does a rock overhang or a picnic shelter. Outdoors nothing is truly safe, only less dangerous. That's why hikers plan to be off the peaks before the usual afternoon storms."))
    c.lesson("lightning", "Thunder on the ridge", 7, "⚡", "After this you know when to turn around and where to wait out a storm.", [rumble, strike,
        C("go", "You hear faint thunder. The sky over you is blue. What do you do?", ["Start down now", "Finish the climb quickly", "Wait until it starts to rain"], "“When thunder roars, go indoors” holds for mountains, too.", ["The ten minutes at the top are the worst ten.", "Lightning often comes before the rain."], pic=("rumble", 0)),
        C("where", "No building, no car. Which place is the least bad?", ["Among low trees of the same height", "Under the only tall tree in a field", "In the mouth of a shallow cave"], "You don't want to be the tallest, or next to it.", ["That's where most people think of going, and it's a target.", "The current jumps across the opening."], pic=("strikes", 1), after=mix(off("bo", "r1", "r2"), on("r3"), {"n": {"text": "Low, even trees"}})),
        N("wait", "The last thunder was at 3:10. At what time can you go on? Give the minutes after three.", 40, "minutes", "3:10 plus 30 minutes is 3:40.", None, [(30, "Count 30 minutes from 3:10.")]),
        O("do", "Thunder starts while your group is on a ridge. Put it in order.", ["Turn around at once", "Get down among low trees", "Spread out", "Wait 30 minutes after the last thunder"], "Down, low, apart, wait."),
        Z("rule", "If you hear {{thunder}}, you're in range. Get {{down}}, stay away from lone tall {{trees}}, and wait {{30}} minutes.", ["10", "up"], "Hear it, move."),
        back(C("answer", "The summit is ten minutes away. Do you go?", ["No, turn around now", "Yes, it's 2.5 miles off", "Yes, but without the poles"], "The mountain will be there next week.", ["It can reach four times that far.", "Metal doesn't attract it much. Being the highest point does."], review=False)),
        P(C("struck", "Someone was hit by lightning and isn't breathing. Is it safe to touch them?", ["Yes, start CPR and call 911", "No, they still carry a charge", "Only with rubber gloves on"], "The body holds no charge. Fast CPR saves many of them."), True),
        P(C("water", "You're in a canoe when you hear thunder. What do you do?", ["Get off the water right away", "Lie down flat in the boat", "Paddle to the middle"], "On a lake, you're the tallest thing around.")),
        P(C("early", "In mountains with afternoon storms, when do you plan to be at the top?", ["Before noon", "At around three", "At sunset"], "Many people start before sunrise for that reason.")),
        P(N("miles", "Sound takes about 5 seconds per mile. You count 15 seconds. How many miles away was it?", 3, "miles", "15 ÷ 5 = 3. That's well within range.", None, [(15, "Divide the seconds by 5.")])),
        P(C("car-safe", "Why is a closed car safe?", ["Its metal shell leads the current around you", "Its rubber tires stop the current", "It's lower than the trees"], "It isn't the tires. A convertible doesn't protect you.")),
        P(TF("tent-safe", "A tent protects you from lightning.", False, "Not at all. Go to a car or a building if there is one.")),
    ], [("thunder-rule", "You hear thunder on a hike. What do you do?", "Go **down** at once. If you hear it, you're in range."),
        ("thunder-wait", "How long do you wait after the last thunder?", "**30 minutes.**")])

    # ---------------------------------------------------------------- 7
    camp = S("camp", "Two hours to build a camp", "An empty clearing with two trees, a creek and a dead tree.",
        [rect("gr", 0, 206, 340, 44, 'leaf', 4), tree("a", 60, 210, 1.2), tree("b", 190, 210, 1.2), line("dt", "M270 210L264 90M266 130L286 106", 'sand', 7), path("cr", "M300 206Q320 226 340 206V230Q320 244 300 230Z", 'mint'), t("n", 160, 50, "Tarp, 50 feet of cord, trash bag")],
        F("Clouds are coming in from the west. You have a tarp, some cord, a trash bag and two hours of light."),
        F("Two living trees, a dead one, and a creek. Where and how do you build?"))
    c.lesson("shelter-mix", "Two hours to build a camp", 6, "🏕️", "A mixed review of shelter and knots, told as one evening.", [camp,
        C("where", "Where does the tarp go?", ["Between the two living trees", "From the dead tree to the creek", "Flat on the bank, by the water"], "Away from the dead one, too: more than its height.", ["Dead trees fall, and creeks rise.", "That's the low, cold, wet spot."], pic=("camp", 1), variants=[{"prompt": "A clearing has two living trees, a dead tree and a creek. Where do you put up a tarp?"}]),
        C("knot1", "First end of the ridge line, around the tree. Which knot?", ["Bowline", "Slip knot", "Shoelace bow"], "A fixed loop that opens again tomorrow.", ["It bites into the bark and jams.", "It shakes loose in the wind."], review=False),
        C("knot2", "Which knot lets you tighten the other end later, without untying it?", ["Taut-line hitch", "Bowline", "A double knot"], "Slide it, and it grips.", ["Its loop never changes size.", "You'd be picking at it in the dark."]),
        O("do", "Put the evening in order.", ["Look up for dead branches", "Tie the ridge line", "Stake the windy side, low", "Pile up a thick bed", "Stuff the trash bag with leaves"], "Roof before rain, bed before dark."),
        Z("rule", "Slope the tarp, turn a {{side}} to the wind, and put more {{under}} you than over you.", ["corner", "beside"], "Then the storm can come."),
        P(C("side", "The clouds come from the west. Which part of the tarp faces west?", ["A low sloping side", "An open end", "The highest corner"], "The wind slides over it.")),
        P(C("size", "Do you hang the tarp high, to have more room?", ["No, low and small stays warm", "Yes, warm air needs room", "Yes, it dries faster"], "You are the only heater.")),
        P(C("rumble", "At nine you hear thunder far off. Your camp is among low, even trees. What do you do?", ["Stay there, and spread out", "Move under the one tall pine", "Go up to the ridge to look"], "Low and even is the least bad place.")),
        P(C("bed", "The ground feels damp and cold. How thick do you make the bed?", ["As thick as your forearm is long", "As thick as one finger", "One layer of leaves"], "It'll be half as thick once you lie on it.")),
        P(C("rabbit", "“Up the hole, around the tree, and…”?", ["back down the hole", "over the hill", "around the hole"], "That's the bowline.")),
        P(N("w30", "How many minutes do you wait after the last thunder?", 30, "minutes", "Half an hour, every time.", None, None)),
    ], [("camp-order", "Rain in an hour. What do you build first: bed or roof?", "The **roof**, so the bed's leaves stay dry. Without rain, the bed first.")])
