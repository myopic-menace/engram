"""Bushcraft and survival, unit 5: Finding your way."""
from kit import *


def build(c):
    c.unit("way", "Finding your way", "North without a compass, a map that shows height, and getting back before dark.")

    # ---------------------------------------------------------------- 1
    moss = S("moss", "Does moss grow on the north side?", "A tree trunk with moss all the way around.",
        [rect("gr", 0, 220, 340, 30, 'leaf', 4), rect("tk", 128, 10, 84, 212, 'sand', 6), dots("ms", 16, [128, 90, 26, 126], 'leaf', 8, 16), dots("m2", 0, [184, 90, 26, 126], 'leaf', 8, 16), t("n", 276, 90, "North?")],
        F("Your phone is dead and the car is north of here. Moss grows on the north side of trees. Everyone knows that."),
        F("You walk around the trunk. There's moss on **every** side. It grows where it's damp, and in thick forest that's everywhere. So what can you trust?", {"m2": {"n": 16}, "n": {"text": "All around"}}))
    shadow = S("shadow", "A stick, a shadow, 15 minutes", "A stick with two shadow tips marked, and a line between them running west to east.",
        [rect("gr", 0, 84, 340, 166, 'sand', 4), line("st", "M170 170V52", 'slate', 8), ball("sn", 296, 226, 17, 'amber'), line("s1", "M170 170L112 132", 'ink', 5), ball("p1", 112, 132, 7, 'white', o=0), line("s2", "M170 170L226 128", 'ink', 5, o=0), ball("p2", 226, 128, 7, 'white', o=0), line("we", "M112 132L226 128", 'coral', 4, o=0), t("w", 88, 138, "W", 'ink', 18, o=0), t("e", 250, 134, "E", 'ink', 18, o=0), arrow("no", 210, 74, [0, -46], 'mint', o=0), t("nn", 234, 58, "N", 'mint', 18, o=0)],
        F("Push a stick into flat ground. Put the sun at your back and mark the **tip** of the shadow with a stone.", on("p1")),
        F("Wait at least **15 minutes**. The sun moves west, so the shadow moves **east**. Mark the new tip.", mix(on("s2", "p2"), {"sn": {"x": 44, "y": 226}, "s1": {"o": .3}})),
        F("The line between the stones runs roughly **west to east**. The first mark is west.", on("we", "w", "e")),
        F("Stand with west on your left and east on your right. You're facing **north**. That works anywhere in the United States.", on("no", "nn"), "How exact is it?", "Within about 20 degrees, better around noon and with a longer wait. It's good for “the road is north”, not for finding a tent in the fog."))
    star = S("star", "The star that stays put", "The Big Dipper with its two end stars pointing to the North Star.",
        [[ball("d%d" % n, x, y, 5, 'white') for n, (x, y) in enumerate(((40, 96), (74, 110), (104, 124), (134, 142), (140, 186), (196, 190), (202, 150)))], line("dl", "M40 96L74 110L104 124L134 142L140 186L196 190L202 150L134 142", 'slate', 2), line("pt", "M196 190L202 150L236 40", 'mint', 3, o=0), ball("ps", 236, 40, 8, 'amber', o=0), t("pl", 282, 64, "Polaris", 'amber', 15, o=0), t("n", 100, 224, "Big Dipper"), line("dn", "M236 60V216", 'mint', 3, o=0), t("nn", 262, 210, "North", 'mint', 15, o=0)],
        F("At night, find the **Big Dipper**: four stars for the cup, three for the handle."),
        F("Take the two stars at the front of the cup. Follow them out of the cup, about **five times** the distance between them.", on("pt")),
        F("There's **Polaris**, the North Star. It isn't the brightest, but all the others turn around it. Straight under it is north.", on("ps", "pl", "dn", "nn")))
    c.lesson("north", "Does moss grow on the north side?", 7, "🌟", "After this you can find north with a stick by day and a star by night.", [moss, shadow,
        C("first-mark", "Your first shadow mark is on the left, the second on the right. Where's west?", ["At the first mark", "At the second mark", "Straight ahead"], "The sun goes west, so the shadow creeps east.", ["That's east. The shadow moves away from the sun.", "Ahead of you is north."], pic=("shadow", 1), after=on("we", "w", "e")),
        C("moss-q", "Why can't you trust moss?", ["It grows wherever it's damp", "It only grows on the south side", "It moves with the seasons"], "In a wet forest that's all the way around.", ["It has no fixed side.", "It grows far too slowly for that."]),
        star,
        O("polaris", "Find north at night. Put it in order.", ["Find the Big Dipper", "Find the two stars at the front of its cup", "Follow their line five times as far", "Look for a lone star: Polaris", "Drop straight down to the horizon"], "That point on the horizon is north."),
        Z("rule", "The first shadow mark is {{west}}. The front stars of the {{Dipper}} point to {{Polaris}}, and that's north.", ["east", "Moon"], "One for the day, one for the night."),
        back(C("answer", "The car is north. How do you find the way by day?", ["Stick, shadow, two marks", "Follow the mossy side", "Walk toward the sun"], "Then pick a landmark in that direction and walk to it.", ["It would send you in circles.", "At noon the sun is in the south."], review=False)),
        P(C("noon", "In the US, where's the sun around the middle of the day?", ["In the south", "In the north", "Straight up, always"], "So shadows at noon point north. The shortest one of the day is the best pointer."), True),
        P(C("set", "The sun is setting. You want to walk north. Where should the sun be?", ["On your left", "On your right", "At your back"], "It sets roughly in the west, and west is left of north.")),
        P(C("bright", "Someone points at the brightest star and says it's Polaris. What do you say?", ["Check it with the Dipper first", "Yes, it's always the brightest", "No, Polaris can't be seen at all"], "Plenty of stars and planets are brighter.")),
        P(C("circles", "Why do people without a landmark walk in circles?", ["Small errors add up and nobody notices", "One leg is always much stronger", "The Earth turns under them"], "Pick a tree ahead, walk to it, pick the next.")),
        P(C("wait", "You mark two shadow tips only one minute apart. What's wrong?", ["They're too close to give a clear line", "The shadow goes backward at first", "Nothing, one minute is plenty"], "Longer waits, better lines.")),
        P(TF("polaris-move", "Polaris stays in nearly the same place all night.", True, "It's almost exactly over the North Pole.")),
    ], [("shadow-north", "How do you find north with a stick?", "Mark the shadow tip, wait 15 minutes, mark again. **First mark is west.**"),
        ("dipper-north", "How do you find Polaris?", "From the **front two stars of the Big Dipper's cup**, five times their distance.")])

    # ---------------------------------------------------------------- 2
    short = S("short", "The shortcut that ended at a cliff", "A map with a long winding trail and a short straight line crossing many close lines.",
        [rect("mp", 30, 24, 280, 206, 'white', 8), [curve("c%d" % n, [(150 + n * 7, 24), (160 + n * 7, 90), (146 + n * 7, 160), (156 + n * 7, 230)], 'sand', 2.5) for n in range(7)], curve("tr", [(70, 190), (110, 214), (180, 212), (260, 200), (278, 130), (262, 70)], 'leaf', 5), line("sc", "M70 190L262 70", 'coral', 5, o=0), ball("a", 70, 190, 7, 'ink'), ball("b", 262, 70, 7, 'ink')],
        F("The green trail goes the long way around. On the map, the straight line is half as long."),
        F("After ten minutes on the shortcut you're looking at a wall of rock. The map had told you. It was the thin **brown lines**.", on("sc")))
    lines = S("lines", "Every line is one height", "A hill from the side with levels, and the same hill from above as rings.",
        [blob("h", [(20, 120), (76, 104), (110, 34), (150, 20), (200, 60), (290, 104), (324, 120)], 'leaf'), [line("k%d" % n, d, 'ink', 2.5, o=0) for n, d in enumerate(("M72 100H278", "M92 72H222", "M108 44H184"))], [t("q%d" % n, 306, y, s, None, 13, o=0) for n, (y, s) in enumerate(((104, "100 ft"), (76, "200 ft"), (48, "300 ft")))],
         [blob("r%d" % n, p, 'sand', o=0) for n, p in enumerate(([(72, 192), (120, 156), (200, 152), (278, 192), (200, 236), (116, 230)], [(92, 192), (124, 168), (176, 164), (222, 192), (176, 218), (120, 216)], [(108, 192), (128, 178), (160, 176), (184, 192), (160, 206), (126, 205)]))]],
        F("Think of a hill, sliced level every 100 feet.", on("k0", "k1", "k2", "q0", "q1", "q2")),
        F("From above, each slice is a ring. Those rings are **contour lines**. If you walk along one, you go neither up nor down.", on("r0", "r1", "r2")),
        F("On the left the hill is steep, and there the rings are **close together**. On the right it's gentle, and they're **far apart**."))
    shapes = S("shapes", "Peaks and valleys", "Closed rings for a peak, and V-shapes that point uphill for a stream.",
        [rect("mp", 20, 24, 300, 190, 'white', 8), [ring("p%d" % n, 90, 110, r, 'sand', 3) for n, r in enumerate((52, 34, 16))], t("a", 90, 200, "Peak", 'ink', 14), [line("v%d" % n, "M190 %dL240 %dL294 %d" % (y, y - 40, y), 'sand', 3, o=0) for n, y in enumerate((186, 150, 114))], line("cr", "M240 40V200", 'sky', 5, o=0), t("b", 276, 200, "Creek", 'ink', 14, o=0), t("n", 170, 240, "Rings: a peak")],
        F("**Rings** inside rings: a peak or a hill."),
        F("**V-shapes** across a creek: a valley. The points of the V point **uphill**, toward where the water comes from.", mix(on("v0", "v1", "v2", "cr", "b"), {"n": {"text": "V points uphill"}})),
        F("Somewhere on the map it says **contour interval**, often 40 feet. Count the lines you cross and multiply: that's your climb.", {"n": {"text": "Interval: 40 feet"}}))
    c.lesson("contours", "The shortcut that ended at a cliff", 8, "🗺️", "After this you can see hills, cliffs and valleys on a flat map.", [short, lines,
        C("close", "On the map the brown lines almost touch. What will you meet there?", ["Something very steep", "A flat meadow", "A deep lake"], "Lots of height in very little distance.", ["On flat ground there'd be hardly any lines.", "Lakes are blue, and flat."], pic=("short", 0), after=on("sc")),
        N("climb", "The interval is **{=n} feet**. Your trail crosses **{=k} lines** going up. How many feet do you climb?", "=n*k", "feet", "{=n} × {=k} = {=n*k}.", {"n": [40, 80], "k": [5, 10, 20]}),
        shapes,
        C("vee", "The V's across a creek point to the left. Where does the water come from?", ["From the left", "From the right", "You can't tell"], "V's point uphill, and water comes from uphill.", ["It flows to the right.", "The V's tell you."]),
        O("steep", "Order these from flattest to steepest.", ["Two lines in an inch", "Five lines in an inch", "Twenty lines in an inch", "Lines that touch each other"], "More lines, more climbing."),
        Z("rule", "Close lines mean {{steep}}. Rings mean a {{peak}}. V's point {{uphill}}.", ["flat", "downhill"], "The whole map in three rules."),
        back(C("answer", "Half as long on the map. Was it the faster way?", ["No, it crossed a wall of close lines", "Yes, short is always faster", "Yes, if you walk quickly"], "Look at the lines before you look at the length.", ["Not uphill, and not up a cliff.", "Nobody walks up a cliff."], review=False)),
        P(C("along", "You're tired and want to stay level. How do you walk on the map?", ["Along a contour line", "Straight across the lines", "From ring to smaller ring"], "Same line, same height."), True),
        P(C("saddle", "Two peaks with a low gap between them. Where does a trail usually cross?", ["Through the gap", "Over the higher peak", "Straight through the middle of a ring"], "It's called a saddle or a pass.")),
        P(N("index", "The number printed on one thick line is 6,000, the next thick one says 6,200. There are 5 steps between them. What's the interval in feet?", 40, "feet", "200 feet ÷ 5 = 40.", None, [(200, "That's the height between the thick lines. Divide it by the 5 steps.")])),
        P(C("flat", "A wide area on the map without a single brown line. What is it like?", ["Quite flat", "Very steep", "Under water"], "The height doesn't change enough for a line.")),
        P(C("camp-map", "Where on a map do you look for a campsite?", ["Where lines are far apart, near blue", "Where lines touch, near the top", "In the middle of a V"], "Flat, with water not too far. And up from the creek itself.")),
        P(TF("cross", "If you follow one contour line all the way around, you climb a little each time.", False, "You stay at exactly the same height.")),
    ], [("contour-close", "What do close contour lines mean?", "**Steep** ground. Far apart means gentle."),
        ("contour-v", "Where do the V's across a creek point?", "**Uphill**, toward the source.")])

    # ---------------------------------------------------------------- 3
    miss = S("miss", "You followed the compass and missed the lake", "A path that drifts away from a lake over three miles.",
        [path("lk", "M244 40Q290 26 318 52Q322 88 282 92Q240 88 244 40Z", 'mint'), ball("st", 60, 214, 8, 'white'), line("gd", "M60 214L262 70", 'mint', 4), line("bd", "M60 214L300 128", 'coral', 4, o=0), t("n", 110, 70, "3 miles to the lake"), t("d", 292, 154, "Here", 'coral', 14, o=0)],
        F("You read the direction off the map, set your compass, and walked three careful miles in fog."),
        F("The lake isn't there. You're three quarters of a mile off. The compass isn't broken. It points to a **different north**.", on("bd", "d")))
    norths = S("norths", "Two norths", "Two arrows from one point: true north straight up, magnetic north tilted to the east by 10 degrees.",
        [line("tn", "M170 220V50", 'mint', 6), poly("ta", [(160, 56), (170, 32), (180, 56)], 'mint'), t("tl", 110, 60, "Map north", 'mint'), line("mn", "M170 220L214 56", 'coral', 6, o=0), poly("ma", [(204, 60), (220, 34), (224, 66)], 'coral', o=0), t("ml", 278, 60, "Compass", 'coral', o=0), t("ml2", 278, 78, "north", 'coral', o=0), t("an", 224, 134, "", 'amber', 16)],
        F("Maps are drawn to the North Pole: **true north**."),
        F("A compass needle points to the **magnetic** north pole, which is somewhere else, and slowly moving.", on("mn", "ma", "ml", "ml2")),
        F("The angle between them is called **declination**. It depends on where you are: around 15 degrees **east** in Washington State, around 15 degrees **west** in Maine.", {"an": {"text": "15°"}}),
        F("One degree off means about 90 feet for every mile. At 15 degrees and three miles, that's **four thousand feet**.", None, "Where do I find the number?", "On the edge of the map, with its year. For today's number, NOAA has a declination calculator online. Look it up before each trip to a new area."))
    fix = S("fix", "East is least, west is best", "The rule for turning a map direction into a compass direction.",
        [line("a", "M66 77H274", 'deep', 72), t("a1", 170, 70, "Declination east: subtract"), t("a2", 170, 96, "Map 90° − 15° = 75°", 'mint', 17), line("b", "M66 169H274", 'deep', 72, o=0), t("b1", 170, 162, "Declination west: add", o=0), t("b2", 170, 188, "Map 90° + 15° = 105°", 'mint', 17, o=0)],
        F("From map to compass: is the declination **east**? Subtract it. “East is least.”"),
        F("Is it **west**? Add it. “West is best.”", on("b", "b1", "b2")),
        F("Many compasses let you turn a small screw and set it **once**. Then the compass does the sum for you."))
    c.lesson("bearing", "You followed the compass and missed the lake", 8, "🧲", "After this you can turn a direction on the map into one you can walk.", [miss, norths,
        C("why", "The compass works and you walked straight. Why did you miss?", ["Compass north isn't map north", "Compasses don't work in fog", "The lake was drawn wrong"], "Fifteen degrees, three miles.", ["Fog doesn't bother a magnet.", "Lakes rarely move."], pic=("norths", 0), after=mix(on("mn", "ma", "ml", "ml2"), {"an": {"text": "15°"}})),
        fix,
        N("east", "On the map the lake is at **{=b}°**. Declination is **{=d}° east**. What do you set on the compass?", "=b-d", "°", "East is least: {=b} − {=d} = {=b-d}.", {"b": [80, 120, 200], "d": [10, 14]}, [("=b+d", "That's for west. East is least, so subtract.")]),
        N("west", "The map says **{=b}°**, declination is **{=d}° west**. And now?", "=b+d", "°", "West is best: {=b} + {=d} = {=b+d}.", {"b": [80, 120, 200], "d": [8, 15]}, [("=b-d", "That's for east. West is best, so add.")], review=False),
        O("walk", "Walk a direction in the woods. Put it in order.", ["Read the direction off the map", "Correct it for declination", "Turn until the needle is in its box", "Pick a tree in that direction", "Walk to it, and pick the next one"], "Watch the tree, not the needle."),
        Z("rule", "East is {{least}}, west is {{best}}. The number between the two norths is the {{declination}}.", ["last", "altitude"], "From map to compass."),
        back(C("answer", "How do you hit the lake the next time?", ["Correct for declination before you walk", "Walk faster, so you drift less", "Hold the compass a little higher"], "And aim for something wide, such as a shore or a road.", ["Speed doesn't change the angle.", "Hold it level and away from metal. That's not the error here."], review=False)),
        P(C("metal", "Which one spoils a compass reading?", ["Standing next to your car", "Standing in the rain", "Standing on a hill"], "Steel and magnets, your phone included, pull the needle."), True),
        P(C("aim", "Your car stands on a road that runs east to west. You're coming from the south in thick woods. What's the trick?", ["Aim clearly to one side, then turn along the road", "Aim exactly at the car, to save steps", "Walk in a zigzag until you see it"], "Then you know which way to turn when you hit the road.")),
        P(C("old", "Your map is from 1985. What about its declination?", ["Look up today's, it has changed", "It's printed, so it's still right", "Double it to be safe"], "Magnetic north drifts year by year.")),
        P(C("opposite", "You walked out at 60°. Which direction leads straight back?", ["240°", "120°", "300°"], "Add 180. Half a circle.")),
        P(C("gps", "Do you need a map if you have a phone with GPS?", ["Yes, batteries die and screens crack", "No, GPS never fails outdoors", "No, if it's fully charged"], "Save the map offline, too, before you go.")),
        P(TF("same", "Declination is the same everywhere in the United States.", False, "It runs from about 15 degrees east in the northwest to about 15 degrees west in Maine.")),
    ], [("declination", "What's declination?", "The angle between **map north and compass north**."),
        ("east-least", "Map to compass: what do you do with east and west declination?", "**East is least** (subtract), **west is best** (add).")])

    # ---------------------------------------------------------------- 4
    late = S("late", "It's only six miles", "A mountain trail with a low sun.",
        [blob("hl", [(-20, 270), (-10, 220), (90, 180), (190, 60), (260, 130), (360, 180), (360, 270)], 'slate'), curve("tr", [(10, 224), (90, 190), (140, 140), (190, 66)], 'sand', 5), ball("sn", 300, 60, 22, 'amber'), person("p", 34, 222, .5), t("n", 100, 40, "6 miles, 3,000 feet up")],
        F("Three miles up and three back. You walk three miles in an hour on the sidewalk, so two hours. You start at three."),
        F("Sunset is at 6:30. At seven you're still an hour from the car, in the dark. Which part of the sum was wrong?", {"sn": {"y": 150}, "n": {"text": "Dark, and an hour to go"}}))
    nai = S("naismith", "Miles, plus climbing", "Two bars: time for distance and time for climbing, added up.",
        [t("a", 90, 60, "Distance"), rect("r1", 40, 74, 120, 34, 'mint', 8), t("r1t", 100, 97, "2 hours", 'ink'), t("b", 206, 60, "Climb", o=0), rect("r2", 164, 74, 90, 34, 'amber', 8, o=0), t("r2t", 209, 97, "1½ hours", 'ink', 14, o=0), t("s", 170, 160, "6 miles ÷ 3 = 2 hours", 'mint', 17)],
        F("An old rule from Scotland: one hour for every **3 miles**."),
        F("Plus **half an hour** for every **1,000 feet** you climb. 3,000 feet: an hour and a half.", mix(on("b", "r2", "r2t"), {"s": {"text": "3 × ½ hour = 1½ hours more"}})),
        F("That's 3½ hours, without a single break. With breaks, photos and tired legs, plan on **five**.", {"s": {"text": "3½ hours, and no breaks yet"}}))
    turn = S("turn", "The turnaround time", "A clock line from start to sunset with a turnaround mark in the middle.",
        [line("ax", "M30 130H310", 'white', 5), ball("a", 30, 130, 8, 'mint'), t("la", 44, 160, "10:00", None, 14), t("la2", 44, 178, "Start", 'mint', 13), ball("b", 146, 130, 8, 'amber', o=0), t("lb", 146, 160, "1:00", None, 14, o=0), t("lb2", 146, 178, "Turn around", 'amber', 13, o=0), ball("d", 226, 130, 8, 'mint', o=0), t("ld", 226, 160, "4:00", None, 14, o=0), t("ld2", 226, 178, "Back", 'mint', 13, o=0), ball("e", 304, 130, 8, 'coral'), t("le", 296, 160, "6:30", None, 14), t("le2", 296, 178, "Dark", 'coral', 13), t("n", 170, 70, "")],
        F("Start with the **sunset** and count backward."),
        F("Be back at least **two hours** before dark. Give the way back as much time as the way up.", on("d", "ld", "ld2")),
        F("That gives you one time to remember: the **turnaround time**. At one o'clock you turn around, summit or not.", mix(on("b", "lb", "lb2"), {"n": {"text": "1:00: turn around, summit or not"}}), "Why not decide up there?", "Because up there you're tired, proud, and it's only ten more minutes. You decide better at breakfast. Tell the others the time as well, so that anyone may say it."))
    c.lesson("timing", "It's only six miles", 7, "⏱️", "After this you can work out how long a hike takes and when to turn around.", [late, nai,
        N("time", "**{=3*m} miles** and **{=k*1000} feet** of climbing. How many hours, without breaks?", "=m+k/2", "hours", "{=3*m} ÷ 3 = {=m}, plus {=k} half hours. Together {=m+k/2}.", {"m": [2, 3, 4], "k": [1, 2, 3]}, [("=m", "That's the distance. Add half an hour for each 1,000 feet of climbing.")]),
        C("forgot", "What was missing from the two-hour plan?", ["The climb, and the breaks", "The weight of the shoes", "The temperature at the top"], "Climbing costs more than walking.", ["It counts a little. The climb counts for much more.", "That matters for clothes, not for the time."]),
        turn,
        C("ten", "It's 1:00, your turnaround time. The top is “ten more minutes”. What do you do?", ["Turn around", "Go on, it's so close", "Split up, the fast ones go on"], "Most trouble on mountains happens late and on the way down.", ["It's twenty with the way back, and often thirty.", "Then two small groups are walking in the dark."], pic=("turn", 1), after=on("b", "lb", "lb2")),
        O("plan", "Plan a hike. Put the steps in order.", ["Look up the sunset", "Work out the time from miles and climb", "Add time for breaks", "Set the turnaround time", "Tell someone where and when"], "All of it at home, at the kitchen table."),
        Z("rule", "One hour per {{3}} miles, plus {{half}} an hour per 1,000 feet of climb. Turn around at the {{time}}, not at the top.", ["10", "view"], "Then add breaks."),
        back(C("answer", "Six miles, 3,000 feet, sunset at 6:30. When should you start?", ["In the morning", "Around three", "Right after lunch"], "Five hours of hiking plus two in reserve.", ["That's how you got here.", "At one it's just possible, with nothing left in reserve."], review=False)),
        P(C("light", "It's a two-hour hike on a sunny day. What's in the pack anyway?", ["A headlamp", "A second pair of boots", "A folding chair"], "A twisted ankle turns two hours into six."), True),
        P(C("slowest", "Whose speed do you plan with in a group?", ["The slowest person's", "The leader's", "The average"], "The group is as fast as its slowest member. Put them in front.")),
        P(C("down", "Is going down always much faster?", ["Not when it's steep and your legs are tired", "Yes, gravity does all the work", "Yes, it always takes half the time"], "That's where most people slip.")),
        P(C("winter", "The same hike in December. What changes most?", ["It's dark hours earlier", "The miles get longer", "The hill gets steeper"], "And snow can double the time.")),
        P(C("dark", "Darkness has caught you on the trail, without a light. What's the safest?", ["Stop, get warm and wait for light", "Feel your way down slowly", "Run while you can still see a bit"], "Most trails can wait eight hours. Your ankles can't take the fall.")),
        P(TF("downhill-plan", "The top is the halfway point of a hike.", True, "You still have to get down, so half your time and strength belongs to the way back.")),
    ], [("hike-time", "How long does a hike take?", "**1 hour per 3 miles, plus ½ hour per 1,000 feet** of climb. Then add breaks."),
        ("turnaround", "What's a turnaround time?", "The time when you turn back, **summit or not**. Set it at breakfast.")])

    # ---------------------------------------------------------------- 5
    fog = S("fog", "Fog on the way to the cabin", "A map with a cabin, a creek, and close contour lines.",
        [rect("mp", 24, 20, 292, 214, 'white', 8), [curve("c%d" % n, [(60, 60 + n * 8), (130, 72 + n * 8), (210, 56 + n * 8), (290, 66 + n * 8)], 'sand', 2.5) for n in range(5)], curve("ck", [(30, 170), (110, 160), (200, 176), (312, 158)], 'sky', 6), ball("me", 80, 212, 7, 'coral'), t("lm", 116, 217, "You", 'ink', 13), poly("cb", [(236, 146), (236, 132), (248, 122), (260, 132), (260, 146)], 'ink'), t("lc", 200, 142, "Cabin", 'ink', 13)],
        F("The cabin is a mile and a half away, on the other side of the creek. Fog is rolling in. It's two o'clock."),
        F("You have a map, a compass, and a sky that's about to disappear. North of the cabin the brown lines are nearly touching."))
    c.lesson("way-mix", "Fog on the way to the cabin", 6, "🌁", "A mixed review of finding your way, told as one afternoon.", [fog,
        C("cliff", "What's north of the cabin?", ["A steep slope or a cliff", "A wide meadow", "A lake"], "Lines close together. Don't overshoot in the fog.", ["There the lines would be far apart.", "That would be blue."], pic=("fog", 1), variants=[{"prompt": "On a topographic map, brown lines nearly touch just north of your cabin. What's there?"}]),
        N("set", "On the map the cabin is at 50°. Declination is 12° east. What do you set?", 38, "°", "East is least: 50 − 12 = 38.", None, [(62, "That's for west. East is least.")]),
        C("creek", "Why is the creek a gift in the fog?", ["You can't miss it, and it tells you where you are", "It's the shortest way down to the valley", "Fog doesn't form over moving water"], "A long line across your way is called a handrail or a backstop.", ["Maybe, but that's not where you're going.", "It does, very much so."], review=False),
        O("walk", "Go. What's the order?", ["Tell the others the plan", "Set the compass with the correction", "Walk from tree to tree to the creek", "Check the map at the creek", "Count your steps for the last bit"], "Short legs, with a check at each end."),
        Z("rule", "Close lines are {{steep}}, east is {{least}}, and the {{creek}} is your backstop.", ["best", "sun"], "Map, compass, landmark."),
        P(C("sun", "The fog lifts for a minute. The sun is ahead of you and it's about noon. Which way are you facing?", ["South", "North", "East"], "At midday the sun is in the south.")),
        P(N("time", "1.5 miles and 1,000 feet of climb. How many hours without breaks?", 1, "hour", "Half an hour plus half an hour.", None, [(.5, "Add half an hour for the climb.")])),
        P(C("lost", "You've walked for an hour and there's no creek. What do you do?", ["Stop, think, observe, plan", "Go faster, it must come soon", "Turn right and keep going"], "And if it gets dark: stay and make shelter.")),
        P(C("phone", "Your phone shows a blue dot on an empty gray screen. What did you forget?", ["To save the map offline", "To charge it", "To turn on sound"], "GPS works without a signal. The map doesn't, unless it's saved.")),
        P(C("night", "At night the sky clears. Which star shows north?", ["Polaris", "The brightest one", "The one over the cabin"], "From the front of the Big Dipper's cup.")),
        P(C("moss", "Someone suggests following the moss. What do you say?", ["It grows on every side in damp woods", "Good idea, it's always north", "Yes, but only on oak trees"], "Trust the compass.")),
    ], [("backstop", "What's a backstop when you navigate?", "Something long you **can't miss**, such as a creek or road, that tells you when to stop.")])
