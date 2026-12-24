"""Bushcraft and survival, unit 1: The first hour."""
from kit import *


def body(p='q', x=170, y=214, s=1.5): return person(p, x, y, s)


def build(c):
    c.unit("first", "The first hour", "What can hurt you first, and what can wait.")

    # ---------------------------------------------------------------- 1
    bars = [("a", 44, "Air", 26, 'coral', "3 minutes"), ("b", 92, "Shelter", 70, 'amber', "3 hours"), ("c", 140, "Water", 104, 'mint', "3 days"), ("d", 188, "Food", 150, 'leaf', "3 weeks")]
    hungry = S("hungry", "It's 4 PM. You're lost, and your stomach growls.", "A person between trees with thoughts of food, water and shelter.",
        [rect("gr", 0, 222, 340, 30, 'leaf', 4), tree("t1", 46, 224, 1.2), tree("t2", 300, 224, 1.4), person("p", 170, 224, 1.1), t("a", 170, 60, "Food? Water? Fire? Shelter?", 'amber', 16)],
        F("You haven't eaten since breakfast. It's 45 degrees and drizzling. In two hours it'll be dark."),
        F("Berries, a stream, a pile of branches: you can only do one thing first. The loudest problem is hunger. Is it the most urgent?", {"a": {"text": "What comes first?"}}))
    threes = S("threes", "The rule of threes", "Four bars from short to long: air 3 minutes, shelter 3 hours, water 3 days, food 3 weeks.",
        [[rect("r" + i, 100, y - 15, w, 30, c, 8, o=0), t("n" + i, 88, y + 5, n, None, 15, anchor='end', o=0), t("v" + i, 108 + w, y + 5, v, c, 14, anchor='start', o=0)] for i, y, n, w, c, v in bars],
        F("Without **air** you have about 3 minutes. Choking, drowning and heavy bleeding come before everything else.", on("ra", "na", "va")),
        F("Without **shelter** in bad weather, about 3 hours. Cold, rain and wind can kill you the same night.", on("rb", "nb", "vb")),
        F("Without **water**, about 3 days, and less in the heat.", on("rc", "nc", "vc")),
        F("Without **food**, about 3 weeks. Hunger is loud, but it can wait.", on("rd", "nd", "vd"), "Are these exact?", "No. They're rough numbers to get the order right. In icy water, minutes count. In the desert, water moves up. The order is what you remember."))
    c.lesson("priorities", "Lost, hungry, and two hours of light", 7, "⏳", "After this you can say what to deal with first when things go wrong outdoors.", [hungry, threes,
        C("first", "It's 45 degrees and raining. You're lost and hungry. What do you do first?", ["Get out of the rain and wind", "Look for berries while it's light", "Look for a stream to drink from"], "The cold can get you tonight. Hunger can't.", ["You have weeks for that, and wild berries can poison you.", "You have about three days for water."], pic=("hungry", 1)),
        O("order", "Put these in order of urgency.", ["Heavy bleeding", "Soaking wet in the wind", "No water left", "Nothing to eat"], "Minutes, hours, days, weeks."),
        N("days", "By the rule of threes, about how many days can you go without water?", 3, "days", "About three, and fewer when it's hot.", None, [(21, "That's food: about three weeks.")], review=False),
        C("desert", "Shelter comes first in the desert too, but it's 105 degrees. What does “shelter” mean here?", ["Shade", "A fire", "A windbreak"], "Shelter is whatever keeps your body at the right temperature.", ["That's the last thing you need.", "Wind isn't the problem in that heat."]),
        Z("rule", "About 3 {{minutes}} without air, 3 {{hours}} without shelter, 3 {{days}} without water, 3 {{weeks}} without food.", ["months"], "Threes, in that order."),
        back(C("answer", "Two hours of light. How do you spend them?", ["On a dry place for the night", "On finding something to eat", "On walking as far as you can"], "Everything else waits until you're out of the weather.", ["An empty stomach is unpleasant, not dangerous.", "That burns heat and gets you more lost."], review=False)),
        P(C("wet", "A friend falls into a cold creek and climbs out. What's urgent now?", ["Getting them dry and out of the wind", "Giving them a snack and a rest", "Finding out how deep the creek is"], "Wet and windy is the fastest way to get cold.", None), True),
        P(C("snack", "You have one granola bar and you're cold. Eat it or save it?", ["Eat it, food is fuel for warmth", "Save it for the third day", "Bury it so bears can't smell it"], "A cold body burns sugar to stay warm. You're not saving it from hunger.")),
        P(C("water-save", "It's hot and you have a quart of water. What's the best way to use it?", ["Drink when thirsty and rest in the shade", "Take one sip an hour and keep walking", "Save it until your mouth is dry"], "Water in the bottle doesn't cool you. Save your sweat instead.")),
        P(C("panic", "Which one of these uses up the first hour most often?", ["Panic", "Hunger", "Animals"], "People run, get soaked in sweat and end up farther away.")),
        P(C("bleed", "Someone is bleeding hard, and it's starting to rain. Which first?", ["Stop the bleeding", "Put up the tarp", "Boil some water"], "That one is counted in minutes.")),
        P(TF("food-first", "On your first night lost, finding food is one of the top three jobs.", False, "Warm, dry and easy to find come first. Food can wait for weeks.")),
    ], [("threes", "What's the rule of threes?", "About 3 **minutes** without air, 3 **hours** without shelter, 3 **days** without water, 3 **weeks** without food."),
        ("shelter-first", "You're lost at dusk, wet and hungry. What comes first?", "**Shelter.** Get dry and out of the wind.")])

    # ---------------------------------------------------------------- 2
    fifty = S("fifty", "Fifty degrees, and shaking with cold", "Two hikers in the same weather, one dry and one wet.",
        [rect("gr", 0, 222, 340, 30, 'leaf', 4), person("p", 100, 224, 1.3), person("q", 240, 224, 1.3), dots("wd", 9, [216, 146, 48, 70], 'mint', 4, 9), t("a", 100, 72, "Dry"), t("b", 240, 72, "Wet cotton shirt", 'mint')],
        F("It isn't even close to freezing. Both hikers wear the same amount. One is comfortable and one can't stop shaking."),
        F("The only difference is a cotton shirt, soaked with sweat. How can a wet shirt matter that much?"))
    leaks = S("leaks", "Four ways heat gets out", "A person sitting on the ground with arrows for wet clothes, wind, ground and an uncovered head.",
        [rect("gr", 0, 206, 340, 50, 'slate', 4), person("p", 170, 206, 1.5), arrow("w1", 196, 150, [46, -8], 'mint', o=0), t("l1", 288, 146, "Wet", 'mint', o=0), flow("w2", 40, 100, [92, 0], 'sky', o=0), t("l2", 64, 84, "Wind", 'sky', o=0), arrow("w3", 170, 212, [0, 34], 'coral', o=0), t("l3", 216, 238, "Ground", None, o=0), arrow("w4", 186, 70, [36, -28], 'amber', o=0), t("l4", 262, 46, "Bare head", 'amber', o=0)],
        F("**Wet:** water carries heat away about 25 times faster than still air. Wet cotton holds that water against you.", on("w1", "l1")),
        F("**Wind** blows away the thin layer of warm air around you.", on("w2", "l2")),
        F("**The ground** drains you all night. Sit and sleep on something thick.", on("w3", "l3")),
        F("**Bare skin**, your head included, gives off heat all the time. Put on a hat and hood.", on("w4", "l4")))
    layers = S("layers", "Trap still air", "Three layers: one that moves sweat away, a fluffy one, and a shell against wind and rain.",
        [rectc("k", 62, 130, 36, 150, 'sand', 12), t("lk", 62, 228, "You"), rectc("a", 124, 130, 20, 150, 'sky', 8, o=0), t("la", 124, 40, "Dry base", None, 13, o=0), rectc("b", 192, 130, 62, 150, 'amber', 18, o=0), t("lb", 192, 228, "Fluff", None, 14, o=0), rectc("d", 262, 130, 14, 150, 'slate', 5, o=0), t("ld", 272, 40, "Shell", None, 13, o=0), flow("w", 334, 130, [-52, 0], 'mint', o=0)],
        F("Clothes don't make heat. They hold still **air**, and still air barely lets heat through."),
        F("Next to the skin: **wool or synthetic**, which moves sweat away. Over it: something **fluffy** full of air.", on("a", "la", "b", "lb")),
        F("Outside: a thin **shell** that stops wind and rain. A trash bag works, too.", on("d", "ld", "w")),
        F("Take a layer off **before** you sweat, and put it back on when you stop.", None, "What if I only have a light jacket?", "Stuff it with dry leaves or crumpled paper. Tuck in your shirt so that it holds. It's itchy, and it traps air just like down does."))
    c.lesson("cold", "Freezing at fifty degrees", 7, "🧥", "After this you can stay warm by stopping the leaks instead of adding clothes.", [fifty, leaks,
        C("sit", "You take a break on a cold rock. What do you put under you?", ["Your pack or a pile of dry leaves", "Nothing, sitting is resting", "A wet jacket, to keep it flat"], "Rock drinks heat all the time you sit on it.", ["You're resting, but you're losing heat into the stone.", "Wet makes it worse."], pic=("leaks", 1), after=on("w3", "l3")),
        C("cotton", "Why is a wet cotton shirt worse than no shirt at all in a cold wind?", ["It keeps cold water against your skin", "It's heavier to carry around", "It lets in more of the sunlight"], "Hikers say “cotton kills”. Wool and synthetics keep some air even when they're damp.", ["The weight isn't what makes you shiver.", "Sunlight would warm you."]),
        layers,
        O("layers-q", "From the skin outward, put the layers in order.", ["Wool or synthetic shirt", "Fluffy sweater or jacket", "Shell against wind and rain"], "Dry, then air, then a wall."),
        Z("rule", "Heat leaves through {{wet}} clothes, {{wind}} and the {{ground}}. Clothes work by trapping still {{air}}.", ["heat", "sleep"], "Stop the leaks first."),
        back(C("answer", "What does the shaking hiker do first?", ["Change the wet shirt for something dry", "Put a jacket over the wet shirt", "Walk faster until they're warm"], "Then a hat, a shell and something to eat.", ["Better than nothing, but the water keeps stealing heat.", "They'd sweat more, and get colder when they stop."], review=False)),
        P(C("uphill", "You start up a steep hill on a cold day, wearing everything. What do you do?", ["Take off a layer before you sweat", "Keep it all on until the top", "Open your water bottle"], "Start a little cold. Sweat is the trap."), True),
        P(C("leaves", "You're stuck overnight with just a rain jacket. What can you add for free?", ["Dry leaves stuffed inside it", "Mud on the outside", "Wet moss around your neck"], "Trapped air is trapped air.")),
        P(C("sock", "Two pairs of socks make your boots very tight. Are your feet warmer?", ["No, squashed socks hold no air", "Yes, two is always warmer", "Yes, if they're cotton"], "And tight boots slow your blood. Loose is warm.")),
        P(C("bed", "You have one blanket and you're lying on cold ground. Over you or under you?", ["Share it: some of it has to go under", "All of it over you, heat rises", "Neither, blankets draw damp"], "Leaves and branches underneath do the job even better.")),
        P(C("windy", "It's 35 degrees and calm, then the wind picks up. The thermometer still says 35. Why are you colder?", ["The wind strips off your warm air", "The thermometer is broken", "Wind carries ice"], "That's what wind chill means: how fast you lose heat.")),
        P(TF("above-freezing", "You can get dangerously cold on days well over freezing.", True, "Rain, wind and 50 degrees are a classic mix for hypothermia.")),
    ], [("heat-leaks", "Name the big ways you lose heat outdoors.", "**Wet** clothes, **wind**, the **ground**, and bare skin."),
        ("cotton-kills", "Why is cotton bad in the cold?", "It **holds water** against your skin.")])

    # ---------------------------------------------------------------- 3
    fine = S("fine", "“I'm fine. I'm not even cold anymore.”", "A hiker in the rain who has stopped shivering.",
        [rect("gr", 0, 222, 340, 30, 'leaf', 4), dots("rn", 20, [10, 20, 320, 190], 'mint', 3, 20), person("p", 170, 224, 1.5), line("z1", "M130 120Q124 128 130 136T130 152", 'amber', 3), line("z2", "M210 120Q216 128 210 136T210 152", 'amber', 3), t("n", 170, 60, "Shivering", 'amber')],
        F("Your friend has been shivering for an hour. They fumble with a zipper and mumble a bit."),
        F("Then the shivering stops. “I'm fine now,” they say, and sit down in the rain. Good news?", mix(off("z1", "z2"), {"n": {"text": "It stopped"}})))
    stages = S("stages", "What the cold takes away", "A thermometer going down from 98.6 to below 82, with signs at each stage.",
        [line("tb", "M52 62V190", 'white', 20)] + [line("t%d" % n, "M52 190V%d" % y, 'coral', 9, o=int(n == 1)) for n, y in ((1, 72), (2, 104), (3, 136), (4, 166))] + [ball("bb", 52, 204, 18, 'coral'), t("a", 200, 70, "98.6 °F: fine"), t("b", 200, 118, "Under 95: shivering, clumsy", 'amber', 14, o=0), t("d", 200, 166, "Under 90: shivering stops, confused", 'coral', 14, o=0), t("e", 200, 212, "Under 82: doesn't wake up", 'coral', 14, o=0)],
        F("Your body runs at about 98.6 degrees. It fights hard to stay there."),
        F("Under 95 it's called **hypothermia**. Shivering is the body making heat. Fingers fumble, words slur.", mix(on("b", "t2"), off("t1"))),
        F("Colder still, the fuel runs out and the **shivering stops**. The brain slows down: they're confused, sleepy, and may insist they're fine.", mix(on("d", "t3"), off("t2"))),
        F("Then they don't wake up. So “no longer shivering, but odd” is an **emergency**, not good news.", mix(on("e", "t4"), off("t3")), "Is there an easy sign to remember?", "The “umbles”: stumbles, mumbles, fumbles, grumbles. Someone who does those in the cold is getting too cold, whatever they say."))
    warm = S("warm", "Warm the middle", "A person lying on a pad, wrapped up, with heat at the chest and armpits.",
        [rect("pd", 40, 176, 260, 18, 'leaf', 8), person("p", 170, 176, 1.9, lying=True), path("wr", box(100, 134, 160, 42, 18), 'lav', o=0), ball("h1", 134, 156, 11, 'amber', o=0), ball("h2", 168, 156, 11, 'amber', o=0), t("n", 170, 60, "Off the ground, out of the wind"), t("m", 170, 224, "", 'amber', 15)],
        F("Get them out of the wind and **off the ground**. Once they're sheltered, take off the wet clothes."),
        F("Wrap them in everything dry, head too, with something waterproof outside. Put warmth on the **chest and armpits**: warm bottles in a cloth, or a body beside them.", mix(on("wr", "h1", "h2"), {"m": {"text": "Chest and armpits"}})),
        F("Awake and able to swallow? Give warm, **sweet** drinks. No alcohol: it opens the blood vessels in the skin and lets heat out.", {"n": {"text": "Warm and sweet, no alcohol"}}),
        F("Confused, sleepy or no longer shivering? Lay them flat, be **gentle**, give nothing by mouth and get help. A cold heart can stop from rough handling.", {"n": {"text": "Severe: flat, gentle, get help"}}))
    c.lesson("hypothermia", "“I'm not even cold anymore”", 8, "🥶", "After this you can spot dangerous cold in someone who says they're fine.", [fine, stages,
        C("stopped", "Someone shivered for an hour and then stopped. They're slurring. What does it mean?", ["They're getting worse", "They're warming up", "They're just tired"], "Their body has run out of fuel for shivering.", ["Then they'd be getting clearer, not duller.", "Tired people make sense when you talk to them."], pic=("stages", 1), after=mix(on("d", "t3"), off("t2"))),
        warm,
        C("where", "You have two warm water bottles. Where do they go?", ["Chest and armpits, wrapped in cloth", "Hands and feet, to thaw the fingers", "Straight on the bare neck"], "The heart and lungs come first.", ["That can send cold blood back to the heart.", "Bare skin that's numb burns easily."], pic=("warm", 0), after=mix(on("wr", "h1", "h2"), {"m": {"text": "Chest and armpits"}})),
        C("whiskey", "Someone offers whiskey “to warm them up”. What do you say?", ["No, it lets heat escape through the skin", "Yes, but only one small glass", "Yes, if it's mixed with hot tea"], "It feels warm because the heat is leaving.", ["A little does the same thing.", "Hot tea with sugar is good. The whiskey isn't."]),
        O("steps", "They're shivering but clear-headed. Put your help in order.", ["Out of the wind and off the ground", "Wet clothes off, dry layers on", "Warmth on the chest and armpits", "A warm, sweet drink", "Rest and watch them for half an hour"], "Shelter first, or you're warming the weather."),
        Z("rule", "When someone in the cold stops {{shivering}} and gets {{confused}}, it's an emergency. Warm the {{chest}}, be gentle, and give no {{alcohol}}.", ["hands", "sugar"], "Quiet is worse than shaking."),
        back(C("answer", "“I'm fine now.” Do you believe them?", ["No, treat it as an emergency", "Yes, they know best", "Yes, if they can still walk"], "The cold brain is the last to know.", ["Confusion is one of the signs.", "People have walked in circles until they fell."], review=False)),
        P(C("undress", "Rescuers sometimes find people in the snow who took their clothes off. Why?", ["Severe cold can feel like burning heat", "Their clothes were too tight", "They went for a swim"], "It's a well-known sign of severe hypothermia. Confusion does the rest.")),
        P(C("umbles", "Which of these is an early warning in the cold?", ["They can't work a zipper anymore", "They walk faster than before", "They get hungry around noon"], "Fumbling fingers come early."), True),
        P(C("rub", "Should you rub a very cold person's arms and legs hard?", ["No, handle them gently", "Yes, rubbing makes heat", "Yes, but only the feet"], "It sends cold blood inward and can upset the heart.")),
        P(C("drink", "They're too sleepy to hold a cup. Do you pour in some hot tea?", ["No, they could choke", "Yes, slowly", "Yes, with a straw"], "Nothing by mouth unless they're wide awake.")),
        P(C("dead", "You find someone cold, stiff and not moving. No breath you can see. What do you do?", ["Call 911 and start CPR if they aren't breathing", "Assume it's too late and wait", "Put them by a big fire at once"], "Cold protects the brain. People have been brought back after a long time.")),
        P(TF("fifty", "Hypothermia only happens below freezing.", False, "Rain and wind at 50 degrees are enough.")),
    ], [("stop-shiver", "Someone cold stops shivering and seems confused. What does it mean?", "It's **getting worse**: an emergency."),
        ("warm-where", "Where do you put heat on a person with hypothermia?", "On the **chest and armpits**, never first on hands and feet.")])

    # ---------------------------------------------------------------- 4
    hot = S("hot", "He won't answer properly", "A hiker sitting under a hot sun.",
        [ball("sn", 284, 48, 26, 'amber'), rect("gr", 0, 222, 340, 30, 'sand', 4), person("p", 150, 224, 1.4, 'coral'), t("n", 104, 60, "97 °F, no shade", 'amber')],
        F("Noon, 97 degrees, three hours of climbing. Your friend had a headache. Now he's stumbling and talking nonsense."),
        F("Rest and a sip of water, and on you go? Or is this something else?"))
    two = S("two", "Two kinds of too hot", "Two people: heat exhaustion with a clear head, and heat stroke with confusion.",
        [person("a", 90, 190, 1.2, 'amber'), t("la", 90, 218, "Heat exhaustion", 'amber', 14), t("l1", 90, 48, "Sweaty, dizzy, sick", None, 13), t("l2", 90, 66, "Makes sense", 'mint', 13), person("b", 250, 190, 1.2, 'coral', 0), t("lb", 250, 218, "Heat stroke", 'coral', 14, o=0), t("m1", 250, 48, "Very hot", None, 13, o=0), t("m2", 250, 66, "Confused", 'coral', 13, o=0)],
        F("**Heat exhaustion:** the body still copes. They sweat a lot, feel dizzy or sick, and their head is clear."),
        F("**Heat stroke:** the cooling has failed. The body passes 103 degrees or more, and the brain is overheating. The sign is **confusion**: odd talk, stumbling, passing out.", on("bh", "bb", "lb", "m1", "m2")),
        F("Don't wait for the skin to be dry. People with heat stroke can still be sweating."))
    cool = S("cool", "Cool first, and fast", "A person lying in a stream, water flowing over them.",
        [rect("wt", 20, 168, 300, 60, 'mint', 12), person("p", 176, 190, 1.7, lying=True), t("n", 170, 60, "Cold water, now", 'mint', 17), flow("f", 40, 206, [250, 0], 'white')],
        F("Heat stroke damages the brain by the minute. Call **911**, and start cooling before help comes."),
        F("Best is **cold water over the whole body**: a stream, a tub, a tarp full of water. Keep the head up and hold on to them.", {"n": {"text": "In the water, head held up"}}),
        F("No stream? Shade, clothes off, soak them and **fan** hard. Cold packs on the neck, armpits and groin help.", {"n": {"text": "Soak and fan"}}),
        F("Give nothing to drink when they're confused. They could choke.", {"n": {"text": "Nothing by mouth"}}))
    c.lesson("heat", "Noon, 97 degrees, and he's talking nonsense", 7, "🥵", "After this you can tell heat stroke from a hot day and act in the first minute.", [hot, two,
        C("which", "Which sign tells you it's heat stroke and not just exhaustion?", ["They're confused", "They're sweating a lot", "They have a cramp"], "A clear head means the body is still coping.", ["Both can sweat.", "Cramps come early and pass with rest and water."], pic=("two", 0), after=on("bh", "bb", "lb", "m1", "m2")),
        cool,
        C("order", "He's confused and very hot. You have one phone and a creek nearby. What do you do?", ["Call 911 and get him into the water", "Give him a bottle to drink and wait", "Let him sleep for a while in the shade"], "Someone calls while someone cools.", ["He could choke, and drinking can't cool a body fast enough.", "He may not wake up."], variants=[{"prompt": "A very hot, confused hiker, a phone and a creek. What do you do?"}]),
        O("exh", "Someone in the heat is dizzy and sweaty, but has a clear head. Put your help in order.", ["Into the shade", "Loosen clothes, wet the skin", "Small sips of water", "Watch for confusion", "Get help if it isn't better in an hour"], "Exhaustion can turn into stroke."),
        Z("rule", "Hot and {{confused}} is heat stroke. Call {{911}} and {{cool}} the whole body right away.", ["hungry", "feed"], "Cool first, move later."),
        back(C("answer", "Your friend talks nonsense in the heat. A rest and a sip?", ["No, it's an emergency", "Yes, for ten minutes", "Yes, and then turn back"], "Minutes in cold water are what saves the brain.", ["Ten hot minutes do lasting harm.", "He shouldn't walk anywhere."], review=False)),
        P(C("plan", "You want to hike in July. Which plan is best?", ["Start at sunrise, done by late morning", "Start at noon, when it's bright", "Start at three, after the peak"], "The hottest hours are often mid to late afternoon."), True),
        P(C("urine", "How do you tell on the trail that you're drinking enough?", ["Your urine is pale yellow", "You stop sweating", "Your mouth feels cold"], "Dark yellow means drink.")),
        P(C("toomuch", "Can you drink too much plain water?", ["Yes, it can thin the salt in your blood", "No, more is always better", "No, you sweat all of it out"], "Drink to thirst, and eat something salty on long, hot days.")),
        P(C("car", "It's 80 degrees out. How is a parked car after half an hour?", ["Deadly hot, over 110", "About 80, like outside", "A little cooler, it has shade"], "Never leave a child or a pet in it, not even for a minute.")),
        P(C("new", "You fly from a cold place to a hot one. When are you most at risk?", ["In the first days", "After two weeks", "On the last day"], "The body needs a week or two to learn to sweat well.")),
        P(TF("dry-skin", "If the skin is still sweaty, it can't be heat stroke.", False, "It can. Look at the head, not the skin: confusion is the sign.")),
    ], [("heatstroke", "What sign separates heat stroke from heat exhaustion?", "**Confusion.** The brain is overheating."),
        ("heatstroke-do", "What do you do for heat stroke?", "Call 911 and **cool the whole body** with cold water at once.")])

    # ---------------------------------------------------------------- 5
    gone = S("gone", "The trail isn't there anymore", "A person at the end of a path that fades out between trees.",
        [line("tr", "M20 236Q90 220 130 190T168 150", 'sand', 14), tree("a", 60, 170, 1), tree("b", 236, 150, 1), tree("d", 292, 214, 1.2), person("p", 176, 170, .8), t("n", 236, 236, "No trail", 'coral')],
        F("Ten minutes ago there was a path. Now every direction looks the same. Your heart is pounding."),
        F("Your legs want to **run**. That's the moment that turns ten minutes of lost into three days.", {"n": {"text": "Run?"}}))
    stop = S("stop", "S, T, O, P", "Four cards: Stop, Think, Observe, Plan.",
        [[rect("c" + k, 24 + n * 76, 62, 66, 92, 'deep', 12, o=(1 if n == 0 else 0)), t("l" + k, 57 + n * 76, 108, k, 'amber', 30, o=(1 if n == 0 else 0)), t("w" + k, 57 + n * 76, 138, w, None, 13, o=(1 if n == 0 else 0))] for n, (k, w) in enumerate((("S", "Stop"), ("T", "Think"), ("O", "Observe"), ("P", "Plan")))] + [t("n", 170, 204, "Sit down. Breathe. Drink.", None, 16)],
        F("**Stop.** Sit down, drink something, breathe slowly. Nothing gets worse in ten minutes."),
        F("**Think.** When were you last sure where you were? What did you pass since then?", mix(on("cT", "lT", "wT"), {"n": {"text": "Where was I last sure?"}})),
        F("**Observe.** Look, listen, check the map, the sun, your phone. What's in your pack? How long is it light?", mix(on("cO", "lO", "wO"), {"n": {"text": "Map, sounds, light, pack"}})),
        F("**Plan.** Only now decide. If you aren't sure of the way, or it's getting dark, or you're hurt: **stay where you are**.", mix(on("cP", "lP", "wP"), {"n": {"text": "Not sure? Stay."}})))
    circle = S("circle", "Why staying gets you found", "A search area that grows as a lost person keeps walking.",
        [ring("r1", 170, 132, 34, 'mint', 4), ring("r2", 170, 132, 74, 'amber', 4, o=0), ring("r3", 170, 132, 112, 'coral', 4, o=0), ball("c", 170, 132, 6, 'white'), t("n", 170, 188, "1 hour", 'mint', 14)],
        F("Searchers start from where you were last seen. If you stay, the area is small."),
        F("Walk twice as far, and the area they have to search is **four** times as big.", mix(on("r2"), {"n": {"text": "2 hours: 4 times the area", "y": 226}, "r3": {"o": 0}})),
        F("So stay put, and make yourself **big and loud**: bright clothes in the open, and three of anything. Three whistle blasts mean help.", {"r2": {"o": 0}, "n": {"text": "Three blasts, then listen", "y": 190}}, "What if nobody knows I'm gone?", "That's why you tell someone before you go: where, which trail, and when you'll be back. It's the best survival tool there is, and it weighs nothing. If nobody knows and your phone has any signal, call or text 911. A text can get through where a call can't."))
    c.lesson("lost", "The trail isn't there anymore", 7, "🧭", "After this you know what to do in the first ten minutes of being lost.", [gone, stop,
        O("stop-q", "Put the four steps in order.", ["Stop: sit down and breathe", "Think: where was I last sure?", "Observe: map, sounds, light, pack", "Plan: only now decide"], "S, T, O, P."),
        C("dusk", "You're not sure of the way and it'll be dark in an hour. What's the plan?", ["Stay and get ready for the night", "Hurry down the nearest slope", "Climb until you see lights"], "At night, falls hurt more people than being lost does.", ["Slopes end in cliffs and thick brush.", "You'd be higher, colder and tired in the dark."]),
        circle,
        N("four", "Searchers have a circle 1 mile across to search. You walk on, and it becomes 3 miles across. How many times bigger is the area?", 9, "times", "3 × 3 = 9. Area grows with the square.", None, [(3, "The width is 3 times as big. The area grows both ways: 3 × 3.")]),
        C("three", "How do you signal for help so that it isn't mistaken for noise?", ["Three blasts, a pause, three blasts", "One long blast, over and over", "Shouting until your voice is gone"], "Three of anything means distress. A whistle carries much farther than a voice.", ["That can sound like someone calling a dog.", "Your voice gives out in half an hour. A whistle doesn't."]),
        Z("rule", "{{Stop}}, think, {{observe}}, plan. If you aren't sure of the way, {{stay}} put and signal in {{threes}}.", ["Run", "pairs"], "Easy to find beats far away."),
        back(C("answer", "Your legs want to run. What do you do instead?", ["Sit down and drink something", "Walk fast in a straight line", "Turn left at every tree"], "Ten calm minutes are worth more than ten miles.", ["Nobody walks straight without a landmark.", "That's how you make circles."], review=False)),
        P(C("tell", "What's the most useful thing you can do before a hike?", ["Tell someone where and when you'll be back", "Pack an extra knife and a rope", "Learn to eat wild plants"], "Then someone starts looking.", None), True),
        P(C("phone", "You have 12% battery and no signal. What's smart?", ["Airplane mode, then try from high open spots", "Leave it searching for signal all night", "Use it as a flashlight while you wait"], "Searching for signal eats the battery. Text 911 if a bar appears.")),
        P(C("clearing", "Where should you wait so that a helicopter can see you?", ["In a clearing with bright things spread out", "Under the thickest trees", "In the shade of a cliff"], "From above, forest is one green carpet.")),
        P(C("stream", "“Follow a stream downhill and you'll find people.” Good advice?", ["Only as a last resort", "Yes, always do that first", "Yes, above all at night"], "Streams lead over waterfalls and through thick brush. Staying is better.")),
        P(C("kids", "What do you teach a child about getting lost in the woods?", ["Hug a tree: stay and make noise", "Walk until you find a road", "Hide until you hear your name"], "Searchers can walk right past a hiding child.")),
        P(TF("answer-whistle", "Once you've whistled three times, keep whistling without a break so they find you faster.", False, "Pause and listen, or you'll drown out the answer.")),
    ], [("stop-card", "What does STOP mean when you're lost?", "**Stop, Think, Observe, Plan.**"),
        ("signal-three", "What's the signal for help outdoors?", "**Three** of anything: three whistle blasts, a pause, three again.")])

    # ---------------------------------------------------------------- 6
    pack = S("pack", "Three friends, one bad afternoon", "Three people under dark clouds with a small pack between them.",
        [path("cl", sp([(40, 60), (90, 34), (150, 44), (210, 30), (270, 44), (306, 66), (250, 84), (120, 86)]), 'slate'), rect("gr", 0, 222, 340, 30, 'leaf', 4), person("a", 80, 224, 1.1), person("b", 170, 224, 1.1, 'lav'), person("d", 260, 224, 1.1, 'amber'), t("n", 170, 106, "48 °F, wind, rain by five")],
        F("Three friends on a day hike. It's 48 degrees, the wind is up, and the trail split twice without a sign."),
        F("Ana is soaked from a slip in the creek. Ben says he knows the way. Cole is quiet and keeps dropping things.", {"n": {"text": "Who worries you most?"}}))
    c.lesson("first-mix", "Three friends, one bad afternoon", 6, "🌧️", "A mixed review of the first hour, told as one story.", [pack,
        C("cole", "Cole mumbles, drops the map and says he's “just tired”. What are you thinking of?", ["Hypothermia", "Heat stroke", "Hunger"], "Mumbles and fumbles. Look after him now.", ["At 48 degrees and windy, it isn't heat.", "Hunger makes people grumpy, not clumsy."], pic=("pack", 1), variants=[{"prompt": "It's 48 degrees and windy. A hiker mumbles and keeps dropping things. What are you thinking of?"}]),
        C("ana", "Ana is wet but cheerful. What does she do now?", ["Changes into dry layers and a shell", "Keeps walking so her shirt dries on her", "Sits down on a rock in the sun"], "Before she starts to shiver.", ["That dries it with her body heat, and she needs that.", "Rock pulls heat out of her, and there's no sun."], review=False),
        C("ben", "Ben “knows the way”, but nobody has seen a trail marker for half an hour. What do you suggest?", ["Stop, and go back over the map together", "Trust him and hurry before the rain", "Split up to find the trail faster"], "Stop, think, observe, plan.", ["Every step makes the search area bigger.", "Now three people are lost, one at a time."], variants=[{"prompt": "One friend “knows the way”, but there's been no trail marker for half an hour. What do you suggest?"}]),
        O("do", "It's an hour until dark. Put the plan in order.", ["Everyone out of the wind", "Dry clothes for the wet and the cold one", "Something sweet to eat and drink", "Three whistle blasts, then listen", "Pile up leaves to sleep on"], "Shelter, warmth, fuel, signal."),
        Z("rule", "Out of the {{wind}}, into {{dry}} clothes, off the {{ground}}, and then {{signal}}.", ["hunt", "trail"], "The first hour in one line."),
        P(C("leave", "Cole says he'll be fine sitting here alone while you two look for the trail. Yes?", ["No, stay together", "Yes, he needs rest", "Yes, for an hour"], "Someone with the umbles must never be left alone.")),
        P(C("food", "You have three sandwiches. When do you eat them?", ["Now, it's fuel for a cold night", "On day three, when it gets serious", "Only if someone faints"], "Warm bodies need fuel.")),
        P(C("fire", "Ben wants to build a big fire first. The rain starts in ten minutes. What comes first?", ["A roof, then the fire", "The fire, it dries everything", "Neither, just wait"], "A fire without a roof is gone in ten minutes.")),
        P(C("hot-day", "A month later it's 98 degrees, and Ben is confused and stumbling. What now?", ["Call 911 and cool him with water", "Wrap him in a blanket", "Give him a salty snack and wait"], "Confused in the heat means heat stroke.")),
        P(N("rule3", "By the rule of threes, about how many hours do you have without shelter in bad weather?", 3, "hours", "That's why shelter comes before water and food.", None, None)),
        P(TF("quiet", "In a cold group, the person to watch is the one who complains loudest.", False, "It's the quiet one.")),
    ], [("umbles", "What are the “umbles”?", "Stumbles, mumbles, fumbles, grumbles: early signs of **hypothermia**.")])
