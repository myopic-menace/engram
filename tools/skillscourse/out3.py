"""Bushcraft and survival, unit 3: Fire and knives."""
from kit import *


def fire(x=170, y=190, s=1.4, o=1): return [rectc("lg1", x, y + 26, 90 * s / 1.4, 13, 'sand', 6, rot=12), rectc("lg2", x, y + 26, 90 * s / 1.4, 13, 'sand', 6, rot=-12), flame("fl", x, y - 6, s, o=o)]


def build(c):
    c.unit("fire", "Fire and knives", "Light it when everything is wet, put it out for good, and keep your fingers.")

    # ---------------------------------------------------------------- 1
    out = S("goes", "It burns for a minute, then it dies", "A small flame under a tightly packed pile of thick logs.",
        [[rectc("l%d" % n, 170, 90 + 22 * n, 170, 20, 'sand', 9) for n in range(5)], flame("f", 170, 216, .8), t("n", 170, 54, "Match number four")],
        F("Good wood, a fine lighter, and paper underneath. It flares up, and a minute later there's only smoke."),
        F("You add more wood. Now it doesn't even smoke. What is it missing?", mix(off("f"), {"n": {"text": "Out again"}})))
    tri = S("tri", "Heat, fuel, air", "A triangle whose sides are heat, fuel and air, with a flame inside.",
        [line("a", "M70 206L170 44", 'coral', 12), line("b", "M170 44L270 206", 'sky', 12), line("d", "M270 206H70", 'sand', 12), t("la", 74, 116, "Heat", 'coral', 16), t("lb", 270, 116, "Air", 'sky', 16), t("ld", 170, 238, "Fuel", 'sand', 16), flame("f", 170, 158, 1.5)],
        F("A fire needs three things at once: **heat**, **fuel** and **air**. Take one away and it goes out."),
        F("Logs packed tight leave no room for **air**. That's your dead campfire.", {"b": {"o": .15}, "lb": {"o": .3}, "f": {"o": .12}}),
        F("Water takes away **heat**. A gap in the forest, cleared of leaves, takes away **fuel**.", {"b": {"o": 1}, "lb": {"o": 1}, "a": {"o": .15}, "la": {"o": .3}}))
    sizes = S("sizes", "Small to big", "Tinder, kindling and logs side by side.",
        [dots("t", 26, [28, 110, 60, 50], 'amber', 3, 26), t("a", 58, 190, "Tinder", 'amber'), t("a2", 58, 210, "like hair", None, 13), [line("k%d" % n, "M%d 96L%d 166" % (134 + n * 16, 142 + n * 16), 'sand', 5, o=0) for n in range(4)], t("b", 164, 190, "Kindling", 'sand', o=0), t("b2", 164, 210, "pencil to thumb", None, 13, o=0), rectc("g1", 276, 120, 96, 24, 'sand', 11, o=0), rectc("g2", 276, 150, 96, 24, 'sand', 11, o=0), t("d", 276, 190, "Fuel wood", 'sand', o=0), t("d2", 276, 210, "like your wrist", None, 13, o=0)],
        F("A match can't heat a log. It can heat something as thin as **hair**: birch bark, dry grass, a cotton ball. That's **tinder**."),
        F("The tinder heats **kindling**, first like a pencil lead, then a pencil, then a thumb.", on("k0", "k1", "k2", "k3", "b", "b2")),
        F("Only that is hot enough for real **fuel wood**. Collect it all **before** you strike the match, twice as much as you think.", on("g1", "g2", "d", "d2"), "Why does thin wood light more easily?", "It has a lot of surface for very little inside. A thin stick heats through in seconds. In a log, the heat drains away into the middle, and the surface never gets hot enough."))
    c.lesson("triangle", "Why your campfire keeps dying", 7, "🔥", "After this you can say what a dying fire is missing and give it exactly that.", [out, tri,
        C("pack", "Good dry wood, tightly stacked, and the fire suffocates. What's missing?", ["Air", "Heat", "Fuel"], "Lift the logs with a stick and watch it come back.", ["The flame was hot enough. It was choking.", "There's plenty of it, too tightly packed."], pic=("tri", 0), after={"b": {"o": .15}, "lb": {"o": .3}, "f": {"o": .12}}),
        C("log", "You hold a match to a log. Nothing happens. What's missing?", ["Heat: a match can't warm a log", "Fuel: a log is too little wood", "Air: the log is in the way"], "Climb from thin to thick.", ["There's more than enough.", "It's surrounded by air."]),
        sizes,
        O("sizes-q", "What burns first? Put them in order.", ["Birch bark, fine as hair", "Twigs like a pencil lead", "Sticks like a thumb", "Logs like a wrist"], "Each step lights the next."),
        Z("rule", "Fire needs heat, {{fuel}} and {{air}}. Go from {{tinder}} to kindling to logs.", ["water", "logs"], "Three sides, three sizes."),
        back(C("answer", "Your fire smokes and dies. What do you do?", ["Open up the stack and add thin wood", "Add two of the biggest logs on top", "Pour a little lighter fluid on it"], "Air first, then easy fuel.", ["That takes the last air and the last heat.", "Never. The flame jumps back to the bottle."], review=False)),
        P(C("blow", "Why does blowing gently at the base help?", ["It brings air to the hot part", "It cools down the smoke", "It dries the matches"], "Long and soft. Hard puffs cool it."), True),
        P(C("lid", "A lid on a burning pan puts it out. Which side of the triangle is gone?", ["Air", "Fuel", "Heat"], "Same triangle, in the kitchen.")),
        P(C("double", "You've collected a small armful of kindling. Enough?", ["Collect twice that before you light it", "Yes, you can always run and get more", "Yes, if the logs are really large"], "Fires die while people look for sticks.")),
        P(C("tinder", "Which one is the best tinder?", ["A cotton ball with petroleum jelly", "A thick green branch with leaves", "A flat piece of wet cardboard"], "It burns for minutes, even in wind. A film can of them weighs nothing.")),
        P(C("dirt", "Why clear leaves from around the fire?", ["To take away fuel it could spread to", "To let more air in from the side", "To make the ground look nicer"], "Ten feet across, down to bare soil.")),
        P(TF("more-wood", "When a fire is dying, the best help is always a big log.", False, "It smothers what's left. Add thin, dry sticks and air.")),
    ], [("fire-three", "What three things does fire need?", "**Heat, fuel and air.** Take one away and it's out."),
        ("fire-sizes", "In what order do you burn wood?", "**Tinder** like hair, **kindling** like pencils, then **logs**.")])

    # ---------------------------------------------------------------- 2
    soaked = S("soaked", "It has rained for two days", "Rain falling on trees and on branches on the ground.",
        [dots("rn", 24, [10, 10, 320, 180], 'mint', 4, 24), tree("a", 70, 214, 1.3), tree("b", 280, 214, 1.4), rect("gr", 0, 212, 340, 40, 'leaf', 4), rectc("s1", 160, 216, 70, 10, 'sand', 5, rot=6), rectc("s2", 186, 224, 60, 9, 'sand', 5, rot=-8), t("n", 176, 90, "Everything drips")],
        F("The leaves are soup. Every stick on the ground is soaked through. You need a fire."),
        F("There's dry wood within thirty feet of you. Hundreds of pounds of it. Where?", {"n": {"text": "Where is dry wood?"}}))
    inside = S("inside", "Up, and inside", "A dead standing tree with dry twigs, and a wet log split open to show dry wood inside.",
        [rect("gr", 0, 222, 340, 28, 'leaf', 4), line("tk", "M80 226V60", 'sand', 14), line("tw", "M80 100L40 82M80 124L124 104M80 148L42 134M80 170L120 156", 'sand', 5), t("a", 176, 60, "Dead, but standing", 'amber', 14), rectc("lg", 246, 160, 130, 46, 'slate', 16, o=0), rectc("lc", 246, 160, 124, 20, 'sand', 6, o=0), t("b", 246, 116, "Split it", 'amber', 14, o=0), t("d", 246, 208, "Dry inside", 'mint', 14, o=0)],
        F("**Off the ground.** Dead branches still on the tree dry in every breeze. Look low on evergreens, under the living branches."),
        F("Test it: dry wood **snaps**. If it bends, leave it.", {"a": {"text": "Snap? Take it."}}),
        F("**Inside.** Rain only wets the outside of a dead log. Split it, and the middle is dry.", on("lg", "lc", "b", "d")))
    feather = S("feather", "The feather stick", "A stick with thin curls shaved along one side, still attached.",
        [rectc("st", 170, 150, 270, 22, 'sand', 8), [curve("c%d" % n, [(70 + n * 30, 140), (90 + n * 30, 118), (84 + n * 30, 96), (68 + n * 30, 104)], 'amber', 5, o=0) for n in range(7)], t("n", 170, 220, "Dry wood from inside a log")],
        F("No dry tinder? Make some. Take a stick from the middle of a split log."),
        F("Lay the knife flat and shave thin curls, but **don't cut them off**. Turn the stick a little and shave the next.", mix(on(*["c%d" % n for n in range(7)]), {"n": {"text": "Curls stay on"}})),
        F("Three or four of these light like paper, because thin curls are tinder and the stick is kindling.", {"n": {"text": "Tinder and kindling in one"}}, "What else burns when it's wet?", "Birch bark, even dripping, because it's full of oil. The sticky orange resin of pines. A cotton ball with petroleum jelly, or a strip of bicycle tube from your pack."))
    c.lesson("wet-wood", "Two days of rain and you need a fire", 7, "🌲", "After this you can find dry wood in a soaked forest.", [soaked, inside,
        C("where", "Where do you look for dry kindling after rain?", ["On dead twigs still on the tree", "Under the leaves on the ground", "On green branches at the top"], "They hang in the wind, not in the mud.", ["That's the wettest place in the forest.", "Living wood is full of water."], pic=("soaked", 1)),
        C("snap", "You bend a dead twig and it folds without a sound. What does it mean?", ["Too damp, leave it", "Good, it's flexible", "Too old to burn"], "Dry wood breaks with a clean snap.", ["Flexible means wet.", "Old is fine. Damp isn't."]),
        C("split", "A log is dripping wet. Is it useless?", ["No, split it, the inside is dry", "Yes, it's soaked to the core", "No, burn it whole on top"], "Rain only gets a little way into a dead, solid log.", ["Only rotten wood soaks through.", "The wet outside would kill your fire."], pic=("inside", 1), after=on("lg", "lc", "b", "d")),
        feather,
        O("steps", "Make a fire in the rain. Put it in order.", ["Put up a roof or find a dry overhang", "Collect dead twigs off the trees", "Split a log and shave feather sticks", "Lay a platform of sticks on the wet ground", "Light it, and dry more wood beside it"], "The ground is wet, too. Build on a raft."),
        Z("rule", "Dry wood is {{off}} the ground and {{inside}} the log. If it {{snaps}}, take it.", ["under", "bends"], "Up and inside."),
        back(C("answer", "Where are those hundreds of pounds of dry wood?", ["In standing dead trees and split logs", "Deep under the wet leaves", "Nowhere, wait for the sun"], "You only have to open it.", ["That's a sponge.", "It might be three more days."], review=False)),
        P(C("birch", "Which bark burns even when it's wet?", ["Birch", "Oak", "Maple"], "It's full of oil. Take it from dead trees or from the ground."), True),
        P(C("raft", "The ground is wet or covered in snow. What goes under the fire?", ["A platform of thick sticks", "A layer of green moss", "Nothing, fire dries it"], "Otherwise the meltwater puts it out from below.")),
        P(C("rotten", "A log crumbles in your hand like cake. Firewood?", ["No, it soaks up water like a sponge", "Yes, soft wood lights fastest", "Yes, it's already in small bits"], "Look for solid wood that sounds hard.")),
        P(C("dry-more", "The fire burns at last. What do you do with the wet sticks?", ["Stand them beside it to dry", "Put them all on at once", "Throw them far away"], "Each batch dries the next.")),
        P(C("curl", "Why leave the curls attached to a feather stick?", ["They burn together and light the stick", "It looks better in photos", "They'd be too heavy loose"], "Loose shavings blow away.")),
        P(TF("green", "Fresh green wood is a good choice when everything else is wet.", False, "It can be half water. It smokes and won't light.")),
    ], [("dry-wood", "Everything is soaked. Where's dry wood?", "**Dead branches still on the tree**, and **inside** split logs."),
        ("snap-test", "How do you test whether wood is dry?", "It **snaps**. If it bends, leave it.")])

    # ---------------------------------------------------------------- 3
    last = S("last", "You have one match left", "A single match beside a heap of twigs.",
        [line("m", "M60 180L118 122", 'sand', 7), ball("mh", 120, 120, 9, 'coral'), t("n", 210, 90, "One match", 'amber', 20), rect("gr", 0, 222, 340, 28, 'slate', 4)],
        F("The wind picks up. Your fingers are stiff. This one has to work."),
        F("People fail here because they light first and arrange later. What has to be ready before you strike it?", {"n": {"text": "What's ready?"}}))
    tee = S("teepee", "Build it so the flame climbs", "A teepee of twigs over tinder with a gap on the windy side.",
        [rect("gr", 0, 222, 340, 28, 'slate', 4), dots("ti", 22, [144, 186, 54, 30], 'amber', 3, 22), [line("k%d" % n, "M%d 220L170 106" % x, 'sand', 6, o=0) for n, x in enumerate((206, 232, 252, 124, 104))], flow("w", 12, 180, [96, 0], 'sky', o=0), t("lw", 58, 160, "Wind", 'sky', 14, o=0), flame("f", 168, 184, 1, o=0), t("n", 170, 60, "A fist of tinder")],
        F("A loose ball of tinder, as big as your fist, on something dry."),
        F("Thin twigs around it like a **teepee**. Flames climb, so the wood has to be **over** them. Leave a door.", mix(on("k0", "k1", "k2", "k3", "k4"), {"n": {"text": "Twigs over it, with a door"}})),
        F("Put the door on the **windy** side, and kneel there with your body as a wall. A soft breeze then pushes the flame into the twigs.", mix(on("w", "lw"), {"n": {"text": "Door toward the wind"}})),
        F("Light the tinder at the **bottom**, and hold the match with its head down. Add twigs one at a time, never a handful.", mix(on("f"), off("w", "lw"), {"n": {"text": "Light it low"}})))
    ferro = S("ferro", "Sparks that work wet", "A dark metal rod touching tinder with a scraper pulling sparks from it.",
        [dots("ti", 26, [190, 160, 90, 40], 'amber', 3, 26), line("rd", "M60 90L206 176", 'slate', 14), line("sc", "M128 90L104 140", 'white', 7), arrow("a", 96, 70, [-46, -28], 'mint', o=0), dots("sp", 0, [150, 130, 70, 50], 'amber', 5, 10), t("n", 236, 60, "Ferro rod")],
        F("Matches get wet and lighters run dry. A **ferro rod** is a metal stick that throws sparks of about 5,000 degrees, wet or dry."),
        F("Press its tip into the tinder. Hold the scraper **still** and pull the **rod back**. That way you don't knock over your tinder.", mix(on("a"), {"sp": {"n": 10}, "n": {"text": "Pull the rod back"}})),
        F("Sparks last less than a second. They only catch in very **fine, fluffy** tinder. So carry three ways to make fire, in different pockets.", {"n": {"text": "Lighter, matches, rod"}}))
    c.lesson("one-match", "You have one match left", 7, "🧨", "After this you can lay a fire that lights the first time.", [last, tee,
        C("over", "Why does the kindling go over the flame and not beside it?", ["Heat rises, so flames climb", "It keeps the rain off the match", "It hides the flame from the wind"], "An inch higher is much hotter than an inch to the side.", ["It may, a little. The climb is what counts.", "The wind goes right through it."], pic=("teepee", 1)),
        C("door", "Which side do you light it from?", ["The windy side, with your back as a wall", "The side away from the wind", "From the top, so it burns down slowly"], "The breeze carries the flame into the wood.", ["It would blow the flame away from the wood and at you.", "A match on top heats only air."], pic=("teepee", 1), after=mix(on("w", "lw"), {"n": {"text": "Door toward the wind"}})),
        O("steps", "You have one match. Put everything in order.", ["Collect tinder, kindling and logs", "Build the teepee with a door", "Kneel with your back to the wind", "Strike, head down, and light it low", "Feed it twig by twig"], "The match is step four, not step one."),
        ferro,
        C("rod", "With a ferro rod, what moves?", ["The rod, pulled back", "The scraper, pushed forward", "Both, as fast as possible"], "The scraper stays right over the tinder.", ["It hits your tinder pile and scatters it.", "Aim beats speed."], pic=("ferro", 0), after=mix(on("a"), {"sp": {"n": 10}, "n": {"text": "Pull the rod back"}})),
        Z("rule", "Have {{everything}} ready first. Light it {{low}}, on the {{windy}} side, and feed it slowly.", ["one log", "high"], "Get ready, then strike."),
        P(C("fuzz", "Sparks from the rod land on a twig and die. What do you change?", ["Use finer, fluffier tinder", "Use a thicker twig", "Strike from farther away"], "Dryer lint or shredded bark catches a spark."), True),
        P(C("three", "Why carry three ways to make fire?", ["One gets lost, one gets wet", "Three make a hotter flame", "Rangers require it by law"], "Two is one, and one is none.")),
        P(C("handful", "The twigs are crackling. You throw on a whole handful. What happens?", ["It loses its air and dies down", "It burns three times as high", "Nothing at all changes"], "One at a time until it roars.")),
        P(C("gas", "Can you help it along with gasoline?", ["Never, the vapor explodes", "Yes, with just a capful", "Yes, before you light it"], "It's one of the most common causes of campfire burns.")),
        P(C("cold", "Your lighter won't light in the cold. What do you do?", ["Warm it in your armpit", "Shake it hard", "Dip it in water"], "The gas needs a bit of warmth to flow.")),
        P(TF("wet-rod", "A ferro rod still works after it has been in water.", True, "Wipe it and scrape. Your tinder has to be dry, though.")),
    ], [("one-match", "What do you do before striking the match?", "Have **all** the tinder, kindling and wood ready, with the teepee built."),
        ("ferro-pull", "How do you strike a ferro rod?", "Scraper still, **pull the rod back**.")])

    # ---------------------------------------------------------------- 4
    ash = S("ash", "Ash is cold on top", "A fire pit covered in gray ash.",
        [rect("gr", 0, 176, 340, 74, 'leaf', 4), path("pt", "M80 176Q90 226 170 228T260 176Z", 'slate'), dots("em", 0, [120, 190, 100, 26], 'coral', 6, 12), t("n", 170, 80, "Looks dead. Is it?")],
        F("Morning. The fire burned out hours ago. There's only gray ash. You pour a cup of water on it and leave."),
        F("At three in the afternoon the wind picks up. Two inches down, it was still **glowing**.", {"em": {"n": 12}, "n": {"text": "Still 600 degrees"}}))
    drown = S("drown", "Drown, stir, drown, feel", "Four steps for putting out a campfire.",
        [rect("gr", 0, 176, 340, 74, 'leaf', 4), path("pt", "M80 176Q90 226 170 228T260 176Z", 'slate'), dots("em", 12, [120, 190, 100, 26], 'coral', 6, 12), dots("wt", 0, [100, 180, 140, 34], 'mint', 6, 20), flow("po", 170, 60, [0, 100], 'mint'), line("sk", "M250 90L176 214", 'sand', 8, o=0), path("hd", box(-26, -8, 52, 16, 8), 'sand', 170, 150, o=0), t("n", 226, 40, "1. Drown it", 'mint', 17)],
        F("**Drown** it. Pour on lots of water, until the hissing stops.", {"em": {"n": 6}, "wt": {"n": 10}}),
        F("**Stir** it with a stick, right down to the bottom. Turn over every log.", mix(on("sk"), off("po"), {"em": {"n": 3}, "n": {"text": "2. Stir it"}})),
        F("**Drown** it again.", mix(on("po"), off("sk"), {"em": {"n": 0}, "wt": {"n": 20}, "n": {"text": "3. Drown it again"}})),
        F("**Feel** it. Hold the back of your hand just over the ashes, then closer. If it's too hot to touch, it's too hot to leave.", mix(on("hd"), off("po"), {"n": {"text": "4. Feel it"}}), "Can I just bury it?", "No. Under soil the embers stay hot for hours or days and can creep along roots. Dirt can help you stir and cool, but water does the work."))
    c.lesson("put-out", "The fire that was already out", 6, "💧", "After this you can leave a campfire and be sure.", [ash, drown,
        C("bury", "You have no water left, so you bury the fire in dirt. Is that enough?", ["No, embers stay hot under soil", "Yes, it takes away the air", "Yes, if the layer is a foot deep"], "Dirt also keeps the heat in, like a blanket. Get water, or let it burn down fully and stir until it's cold.", ["Embers need very little of it.", "Then nobody sees it still burning."]),
        C("feel", "How do you know it's really out?", ["You can hold your hand on the ashes", "You can't see any smoke or flame", "The last flame was an hour ago"], "Start with your hand over it, then lower it slowly.", ["Hot embers often don't smoke.", "Time doesn't tell you anything."], pic=("drown", 2), after=mix(on("hd"), off("po"), {"n": {"text": "4. Feel it"}})),
        O("steps", "Put the fire out. What's the order?", ["Drown it until the hissing stops", "Stir to the very bottom", "Drown it again", "Feel it with the back of your hand"], "If it's warm, start over."),
        Z("rule", "{{Drown}}, stir, drown, {{feel}}. If it's too hot to {{touch}}, it's too hot to leave.", ["Bury", "see"], "Every time, also for a small one."),
        back(C("answer", "One cup of water on gray ash. Enough?", ["No, embers were glowing underneath", "Yes, it was already out", "Yes, on a day without wind"], "Most wildfires in the United States are started by people.", ["The top was out. The rest wasn't.", "The wind came later."], review=False)),
        P(C("wind-fire", "The forest is dry and it's windy. You want a small campfire. What do you do?", ["Skip it and use a stove if allowed", "Build it behind a bush", "Keep a cup of water next to it"], "Check for fire bans, too. In a ban, even a small fire is illegal."), True),
        P(C("clear", "How far from tents and bushes do you build a fire?", ["At least 15 feet", "About 3 feet", "One big step"], "Sparks travel. Look up for low branches, too.")),
        P(C("leave", "You go to the creek for ten minutes. The fire is small. What about it?", ["Someone stays, or you put it out", "It's fine, it's only ten minutes", "Lay a big log across the top"], "Never leave a fire alone.")),
        P(C("rocks", "Why not take stones from a river to ring the fire?", ["Wet ones can burst in the heat", "They're too smooth to stack", "They make the wood damp"], "The water inside turns to steam.")),
        P(C("existing", "There's an old fire ring here already. Build your own?", ["No, use the ring", "Yes, a clean one is safer", "Yes, next to it"], "One scar in the ground is enough.")),
        P(TF("trash-fire", "Cans and foil burn up in a hot campfire.", False, "They don't. Carry them out.")),
    ], [("out-steps", "How do you put out a campfire?", "**Drown, stir, drown, feel.**"),
        ("out-hand", "How do you know a fire is out?", "The ashes are **cool to the touch**.")])

    # ---------------------------------------------------------------- 5
    lap = S("lap", "He was only making a tent stake", "A seated person carving a stick over the lap.",
        [rect("lg", 60, 196, 150, 34, 'sand', 16), person("p", 130, 200, 1.4), rectc("th", 176, 190, 90, 24, 'sky', 12), line("st", "M150 170L240 140", 'sand', 9), poly("kn", [(196, 150), (232, 128), (238, 136), (206, 158)], 'white'), ring("r", 184, 184, 30, 'coral', 4, o=0), t("n", 240, 70, "Knife over the lap")],
        F("He sits on a log and carves on his thigh, like in the movies. The knife slips off a knot."),
        F("On the inside of the thigh runs an **artery** as thick as a pencil. A deep cut there can kill in a few minutes.", mix(on("r"), {"n": {"text": "The artery is here", "x": 250}})))
    safe = S("safe", "Away, outside, alone", "A safe way to carve: elbows on the knees, cutting outward, with a circle of space around.",
        [ring("c", 170, 140, 104, 'mint', 3, o=0), person("p", 150, 226, 1.4), line("st", "M176 176L262 190", 'sand', 9), poly("kn", [(222, 172), (252, 180), (250, 188), (218, 180)], 'white'), arrow("a", 236, 158, [46, 12], 'mint'), t("n", 170, 24, "Cut away from you", 'mint', 16)],
        F("**Away from you.** If it slips, where does the blade go? Nothing you need should be there."),
        F("**Outside the knees.** Lean forward with your elbows on your knees and work in front of them. Or lay the stick on a stump.", {"n": {"text": "In front of your knees"}}),
        F("**Room.** Stretch out your arm with the knife closed and turn around. If you can touch someone, they're too close.", mix(on("c"), {"n": {"text": "An arm's length of room"}})),
        F("**Close it** when you stop. Never walk with an open blade, and never try to catch a falling knife.", {"n": {"text": "Stop? Close it."}}))
    c.lesson("safe-cuts", "Where the knife goes when it slips", 7, "🔪", "After this you can carve without cutting yourself.", [lap, safe,
        C("slip", "What do you ask yourself before every cut?", ["Where does the blade go if it slips?", "How hard can I press on this?", "How quickly can I be finished?"], "Then move whatever's there out of the way, above all your other hand.", ["Force is what makes it slip.", "Hurry is how people get hurt."]),
        C("thigh", "Why not carve on your lap?", ["There's a big artery in the thigh", "The stick could stain your pants", "The knife gets dull on cloth"], "It's the most dangerous place on you to cut.", ["Pants wash. Arteries don't wait.", "It doesn't, and that's not the point."], pic=("lap", 0), after=mix(on("r"), {"n": {"text": "The artery is here"}})),
        C("fall", "Your knife slips out of your hand. What do you do?", ["Step back and let it fall", "Catch it by the handle", "Stop it with your foot"], "A falling knife has no handle.", ["You'd have to be faster and luckier than you are.", "Through the shoe."]),
        O("order", "Before you start carving. What's the order?", ["Sit down", "Check your circle with an arm's length", "Work in front of your knees", "Cut away from yourself", "Close the knife when you stop"], "Sitting comes first: nobody should carve on the move."),
        Z("rule", "Cut {{away}} from yourself, {{outside}} your knees, with an {{arm's}} length of room.", ["toward", "finger's"], "Away, outside, alone."),
        P(C("pass", "You hand someone a fixed knife. How?", ["Handle first, and wait for “got it”", "Blade first, holding the handle", "Toss it so it lands near them"], "Or lay it down and let them pick it up."), True),
        P(C("dull", "Which knife cuts people more often?", ["A dull one", "A sharp one", "A new one"], "You press harder, and it slips.")),
        P(C("stuck", "The blade is stuck in the wood. What do you do?", ["Rock it gently and pull it straight out", "Hit the handle with your hand", "Twist it until something gives"], "Twisting breaks blades.")),
        P(C("lock", "Why does a locking knife still deserve respect?", ["Locks can fail under pressure", "Locks make it heavier", "Locks rust"], "Never push on the back of a folding blade.")),
        P(C("tired", "It's dark, you're tired, and one stake isn't finished. What now?", ["Leave it for the morning", "Finish it fast", "Hold the lamp in your teeth and carve"], "Tired hands slip. Tie the line to a rock.")),
        P(TF("walk", "It's fine to walk a few steps with an open knife if you hold it carefully.", False, "You only need to trip once.")),
    ], [("knife-ask", "What do you ask before every cut?", "**If it slips, where does the blade go?**"),
        ("knife-lap", "Why never carve over your lap?", "A big **artery** runs inside the thigh.")])

    # ---------------------------------------------------------------- 6
    tom = S("tom", "The sharp knife is the safe one", "A knife pressing down on a tomato and squashing it.",
        [rect("bd", 40, 196, 260, 20, 'sand', 6), path("tm", "M120 196Q96 150 140 134Q170 124 200 134Q244 150 220 196Z", 'coral'), poly("kn", [(70, 124), (270, 106), (276, 128), (72, 134)], 'white'), arrow("a", 170, 40, [0, 50], 'amber'), t("n", 250, 60, "Press, press, slip")],
        F("You press, the tomato gives way, and the knife skids off toward your fingers."),
        F("A sharp blade would have gone in under its own weight. So how do you get an edge back, with a flat stone and ten minutes?", {"n": {"text": "How do I sharpen it?"}}))
    edge = S("edge", "What dull looks like up close", "The tip of a blade enlarged: rounded when dull, a clean V when sharp.",
        [poly("v", [(120, 40), (220, 40), (170, 200)], 'white', o=0), path("du", "M120 40H220L186 170Q170 196 154 170Z", 'white'), t("n", 170, 236, "Dull: the tip is round"), line("s1", "M120 40L170 200", 'mint', 4, o=0), line("s2", "M220 40L170 200", 'mint', 4, o=0)],
        F("Up close, an edge is two slopes that meet. On a dull knife, the tip is **round**."),
        F("Sharpening grinds both slopes until they meet in a **clean V** again. You take off steel at the sides, not at the tip.", mix(on("v", "s1", "s2"), off("du"), {"n": {"text": "Sharp: a clean V"}})))
    angle = S("angle", "One angle, both sides", "A blade on a stone at about 20 degrees.",
        [rect("sn", 50, 176, 240, 30, 'slate', 6), poly("kn", [(96, 176), (262, 96), (268, 112), (110, 178)], 'white'), curve("ar", [(196, 174), (196, 154), (184, 134)], 'amber', 4), t("d", 226, 156, "20°", 'amber', 17), arrow("a", 150, 66, [-60, 0], 'mint', o=0), t("n", 170, 236, "Two coins under the back")],
        F("Lay the blade on the stone and raise its back to about **20 degrees**. For a small knife that's roughly two stacked quarters."),
        F("Now slide it as if you were shaving a thin slice off the stone, **edge first**, from heel to tip. Keep the angle.", mix(on("a"), {"n": {"text": "Edge first, light pressure"}})),
        F("Ten strokes on one side, ten on the other. Feel carefully **across** the edge, never along it: a tiny rough lip means you've reached the tip.", {"n": {"text": "10 left, 10 right"}}),
        F("Finish with lighter and lighter strokes, changing sides each time. Then try it on a sheet of paper.", {"n": {"text": "Test it on paper"}}))
    c.lesson("sharpen", "Why the dull knife cuts you", 7, "🪨", "After this you can bring back an edge with a flat stone.", [tom, edge,
        C("round", "What has changed on a dull knife?", ["The tip of the edge has gone round", "The steel has become softer", "The blade has become thinner"], "It isn't gone, only rounded or bent.", ["The steel is the same.", "If anything it's thicker where it matters."], pic=("edge", 0), after=mix(on("v", "s1", "s2"), off("du"), {"n": {"text": "Sharp: a clean V"}})),
        angle,
        C("why-angle", "Why is it so important to keep the same angle?", ["A wobble rounds the tip again", "The stone would break apart", "The knife gets too hot"], "Steady beats fast.", ["Stones are tougher than that.", "Not by hand."], pic=("angle", 1)),
        C("test", "How do you test whether it's sharp?", ["Slice a sheet of paper", "Run a finger along the edge", "Press it against your arm"], "It should glide through without tearing.", ["Along the edge is how you get cut.", "Let the paper take the risk."]),
        O("steps", "Put the sharpening in order.", ["Lay the stone on something that won't slip", "Set the angle, about 20 degrees", "Ten strokes on one side", "Ten strokes on the other", "Light strokes, changing sides", "Test on paper, then wipe it"], "Both sides get the same."),
        Z("rule", "Keep about {{20}} degrees, slide {{edge}} first, and do {{both}} sides equally.", ["70", "back"], "Same angle, same count."),
        P(C("wet-stone", "Why put water or oil on the stone?", ["It floats away the metal dust", "It makes the steel softer", "It cools down your hands"], "Otherwise the pores clog. Follow what your stone calls for."), True),
        P(C("steep", "You sharpen at 40 degrees instead of 20. What do you get?", ["A tough edge that doesn't cut well", "A razor that lasts for years", "Exactly the same edge"], "That's right for an ax, not for a pocketknife.")),
        P(C("often", "When do you sharpen?", ["A little, often", "Once every few years", "Only when it won't cut at all"], "Two minutes now, or an hour later.")),
        P(C("mug", "You have no stone. What at home can do it in a pinch?", ["The rough ring under a ceramic mug", "A piece of soft foam", "The glass of a window pane"], "Unglazed ceramic is harder than steel.")),
        P(C("dish", "What dulls a kitchen knife fastest?", ["Cutting on glass or a plate", "Cutting on a wooden board", "Cutting ripe tomatoes"], "Wood gives. Glass doesn't.")),
        P(TF("sharp-safe", "A sharp knife is safer than a dull one.", True, "It goes where you point it, with little force.")),
    ], [("dull-danger", "Why is a dull knife dangerous?", "You **press harder**, and it slips."),
        ("sharpen-angle", "What angle for a pocketknife?", "About **20 degrees**, the same on both sides.")])

    # ---------------------------------------------------------------- 7
    eve = S("evening", "Everyone is cold and it's your job", "Three people beside an unlit pile of sticks in light rain.",
        [dots("rn", 16, [10, 12, 320, 120], 'mint', 4, 16), rect("gr", 0, 214, 340, 36, 'leaf', 4), person("a", 60, 218, 1), person("b", 280, 218, 1, 'lav'), person("d", 316, 218, .8, 'amber'), rectc("s1", 170, 210, 90, 11, 'sand', 5, rot=12), rectc("s2", 170, 210, 90, 11, 'sand', 5, rot=-12), t("n", 170, 80, "“Can you get a fire going?”")],
        F("It's drizzling. Two people look at you. You have a knife, a ferro rod, and an hour of light."),
        F("It's one job after another, from the first twig to the cold ashes in the morning."))
    c.lesson("fire-mix", "Everyone is cold and it's your job", 6, "🪵", "A mixed review of fire and knives, told as one evening.", [eve,
        C("wood", "Where do you get kindling in the drizzle?", ["Dead twigs still on the trees", "Sticks lying in the wet leaves", "Fresh green branches"], "Snap means dry.", ["They've soaked for days.", "They're half water."], pic=("evening", 1), variants=[{"prompt": "It's drizzling in the forest. Where do you get dry kindling?"}]),
        C("shave", "You split a log for feather sticks. Where does your other hand go?", ["Behind the blade, never in its path", "In front of it, to hold the tip", "On your knee, under the stick"], "Ask where the blade goes if it slips.", ["That's exactly where it slips to.", "Then the knife is over your leg."], variants=[{"prompt": "You're shaving a stick with a knife. Where does your other hand go?"}]),
        O("lay", "Now build a fire on wet ground. Put the steps in order.", ["A raft of sticks on the wet ground", "Fluffy tinder on top", "A teepee of twigs, door to the wind", "Sparks into the tinder", "Thumb-thick sticks, one by one"], "Then logs."),
        C("smoke", "It smokes heavily and the flame shrinks. What do you do?", ["Lift the wood to let air in", "Put on the biggest log", "Cover it with leaves"], "Air, then thin dry wood.", ["That's the end of it.", "Even less air."], review=False),
        Z("rule", "Fire dies without {{air}}. In the morning: drown, {{stir}}, drown, {{feel}}.", ["smoke", "bury"], "From first twig to cold ash."),
        P(C("rod", "How do you strike the ferro rod?", ["Hold the scraper still, pull the rod back", "Hit the rod against a stone", "Push the scraper into the tinder"], "The tinder stays in place.")),
        P(C("distance", "How far from the tent is the fire?", ["15 feet or more", "5 feet, for warmth", "Right at the door"], "Tents melt in seconds.")),
        P(C("nick", "The knife is dull and you're pushing hard. What's smart?", ["Stop and sharpen it", "Push with both hands", "Cut toward yourself for control"], "Force is what slips.")),
        P(C("night", "Everyone goes to sleep. The fire is down to embers. What do you do?", ["Put it out completely", "Add a log for the night", "Cover it with dry leaves"], "Nobody is watching it.")),
        P(C("gas", "Someone offers lighter fluid for the smoking fire. What do you say?", ["No, the flame can jump to the can", "Yes, a quick squirt", "Yes, but from the side"], "Never onto a burning or smoking fire.")),
        P(C("which-side", "A lid, a blanket, tightly packed logs. Which side of the triangle do they remove?", ["Air", "Heat", "Fuel"], "All three smother it.")),
    ], [("fire-smoky", "Your fire smokes and shrinks. What does it need?", "**Air**, then thin dry wood.")])
