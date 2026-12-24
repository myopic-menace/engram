"""Home repair, unit 4: Gas, air and fire."""
from kit import *


def build(c):
    c.unit("air", "Gas, air and fire", "The dangers you can smell, the one you can't, and why the bathroom grows mold.")

    # ---------------------------------------------------------------- 1
    eggs = S("eggs", "The kitchen smells of rotten eggs", "A kitchen with a stove, a light switch and gas drifting through the room.",
        [rect("rm", 20, 20, 300, 210, 'deep', 12, o=.35), rect("st", 40, 160, 80, 70, 'slate', 8), dots("g", 10, [40, 60, 250, 90], 'leaf', 6, 34), rectc("sw", 286, 130, 22, 36, 'white', 5), rectc("tg", 286, 130, 7, 15, 'slate', 2), t("a", 80, 200, "Stove", None, 14), t("q", 170, 44, "", 'coral', 17)],
        F("Natural gas has no smell. The gas company adds a chemical that stinks like **rotten eggs**, so that you notice a leak."),
        F("It's dark, and your hand goes to the light switch. **Stop.** Why?", {"g": {"n": 34}, "q": {"text": "Don't touch the switch"}}))
    spark = S("spark", "All it needs is a spark", "Gas filling a room, a light switch making a tiny spark, and a flame.",
        [rect("rm", 20, 20, 300, 210, 'deep', 12, o=.35), dots("g", 34, [40, 40, 250, 170], 'leaf', 6, 34), rectc("sw", 270, 130, 30, 48, 'white', 6), line("sp", "M252 112L238 100M250 130H232M252 148L238 160", 'amber', 5, o=0), flame("f", 150, 130, 2.6, 'coral', o=0), t("n", 170, 248, "Gas and air, mixed", 'leaf', 15)],
        F("Gas mixed with air burns all at once if anything lights it."),
        F("Every switch makes a tiny **spark** inside when it opens or closes. So do doorbells, phones, plugs and motors.", mix(on("sp"), {"n": {"text": "A switch sparks inside"}})),
        F("On or off makes no difference. **Leave every switch as it is.**", mix(on("f"), {"n": {"text": "Don't switch on, don't switch off"}})))
    out_ = S("out", "Walk out, then call", "A person walking out of a house and calling from far away.",
        [house("h", 90, 210, 120, 90, 'deep', 44), dots("g", 12, [44, 130, 92, 70], 'leaf', 5, 12), person("p", 120, 210, .7, 'sky'), arrow("w", 222, 180, [40, 0], 'mint', o=0), rectc("mo", 303, 158, 11, 20, 'amber', 3, o=0), t("n", 262, 116, "", 'mint', 15)],
        F("Get everyone out, pets too. Leave the door open behind you. Don't go looking for the leak.", {"w": {"o": 1}, "pb": {"x": 200}, "ph": {"x": 200}}),
        F("Call the gas company or 911 **from outside, well away from the house**. A phone can spark too.", {"w": {"o": 0}, "pb": {"x": 284}, "ph": {"x": 284}, "mo": {"o": 1}, "n": {"text": "Call from here"}}),
        F("Stay out until they say it's safe. They come at any hour.", None, "What about a faint whiff at the stove?", "If a burner knob was bumped open and the smell is faint, close it and air the room without touching switches. If it's strong, if you can't find the reason, or if you hear hissing, leave. When in doubt, leave."))
    c.lesson("gas-smell", "The kitchen smells of rotten eggs", 6, "🥚", "After this you know exactly what to do, and not do, if you smell gas.", [eggs, spark,
        C("off", "The light is already on, and you smell gas. Do you turn it off?", ["No, leave it on", "Yes, it's safer dark", "Yes, but quickly"], "Switching off sparks just like switching on.", ["The danger isn't the light, it's the spark in the switch.", "A spark takes no time at all."], pic=("spark", 0), after=on("sp")),
        out_,
        C("search", "Shouldn't you find the leak first, so you can tell them where it is?", ["No, get out and let them find it", "Yes, look behind the stove", "Yes, but take a flashlight"], "They have meters that find it safely. Every minute inside is a risk.", ["Moving a stove can make the leak worse.", "A flashlight's switch sparks too."]),
        O("order", "Put it in order.", ["Leave the switches alone", "Get everyone outside", "Walk well away from the house", "Call the gas company or 911", "Wait until they say it's safe"], "Out first, phone second."),
        Z("rule", "Smell gas? Touch no {{switches}}, go {{outside}}, and {{call}} from there.", ["windows", "search"], "Three things, and none of them is finding the leak."),
        back(C("answer", "So why not switch on the light?", ["The switch makes a spark", "The bulb is too hot", "The light draws the gas"], "A tiny spark you never see. In a room full of gas, it's enough.", ["A bulb could be a risk too, but the switch sparks first.", "Gas drifts with the air. Light doesn't pull it."], review=False)),
        P(C("doorbell", "A neighbor's house reeks of gas. How do you warn them?", ["Knock on the door", "Ring the doorbell", "Phone from their porch"], "A doorbell is a switch, and it sparks.", ["The button makes a spark right at the door.", "Move away from the house before you use a phone."]), True),
        P(C("propane", "Propane, the gas in tanks, is heavier than air. Where does it collect?", ["In low places like basements", "At the ceiling", "Evenly everywhere"], "Natural gas rises, propane sinks. The rule is the same for both: get out and call.")),
        P(C("valve", "After the leak is fixed, who turns the house's gas back on?", ["The gas company", "You do", "Any neighbor"], "They check every pilot light and appliance. Don't reopen the main gas valve yourself.")),
        P(C("dig", "You're about to plant a tree in the yard. What's the free call to make first, in the US?", ["811, to have pipes marked", "911, to report the hole", "The water company"], "Someone comes and marks buried gas lines and cables. Digging blind is a common cause of leaks.")),
        P(C("dead-grass", "Bubbles rise from a puddle in the yard and there's a smell. What is it?", ["A leaking gas pipe", "A burst water pipe", "Worms"], "Keep away, and call the gas company from a distance.")),
        P(TF("nose", "Your nose can get used to the smell, so a fading smell doesn't prove the leak is gone.", True, "The same thing happens with perfume. Trust the first whiff.")),
    ], [("gas-do", "You smell rotten eggs at home. What do you do?", "Touch no switches, **get out**, and call the gas company or 911 **from outside**."),
        ("gas-switch", "Why not even turn a light off when you smell gas?", "Every switch makes a small **spark**, on or off.")])

    # ---------------------------------------------------------------- 2
    head = S("headache", "Everyone has a headache. It goes away outside.", "Three people in a house feeling ill, with a boiler below.",
        [house("h", 170, 220, 220, 120, 'deep', 56, o=.7), rectc("fu", 100, 190, 40, 56, 'slate', 8), t("lf", 100, 236, "Furnace", None, 13), person("a", 170, 218, .75, 'sky'), person("b", 212, 218, .75, 'lav'), person("d", 252, 218, .6, 'mint'), dots("g", 0, [80, 120, 190, 80], 'slate', 5, 26), t("n", 170, 30, "Headache, dizzy, sick to the stomach", 'coral', 15)],
        F("It's winter. The whole family feels like they have the flu, but nobody has a fever. At work and at school they feel fine."),
        F("The house itself is making them ill, with a gas that has **no smell, no color and no taste**.", {"g": {"n": 26}}))
    blood = S("blood", "It steals oxygen's seat", "Red blood cells with seats. Oxygen sits in them. Then carbon monoxide takes the seats and won't leave.",
        [ball("c1", 90, 130, 52, 'coral'), ball("c2", 250, 130, 52, 'coral')] + [ball("o%d" % n, x, y, 13, 'sky', text="O₂") for n, (x, y) in enumerate(((68, 108), (112, 108), (68, 152), (112, 152)))] +
        [ball("m%d" % n, x, y, 13, 'slate', text="CO") for n, (x, y) in enumerate(((228, 108), (272, 108), (228, 152), (272, 152)))] + [t("a", 90, 212, "Carries oxygen", 'sky'), t("b", 250, 212, "Full of CO", None, o=0), t("n", 170, 62, "Red blood cells", 'coral')],
        F("Red blood cells pick up oxygen in the lungs and carry it around the body.", mix(*[{"m%d" % n: {"o": 0}} for n in range(4)], {"c2": {"o": 0}})),
        F("**Carbon monoxide**, or CO, grabs the same seats, and holds on more than 200 times as tightly.", mix(*[{"m%d" % n: {"o": 1}} for n in range(4)], {"c2": {"o": 1}}, on("b"))),
        F("The heart pumps, the lungs breathe, and still no oxygen arrives. First a headache. Then you fall asleep and don't wake up.", {"c1": {"o": .3}, "a": {"o": .3}}))
    where = S("where", "Where it comes from, where the alarm goes", "A two-story house with CO alarms by the bedrooms and on each level, and a generator 20 feet away.",
        [house("h", 118, 226, 180, 150, 'deep', 40, o=.6), line("fl", "M28 152H208", 'white', 3), rectc("bd", 70, 138, 50, 18, 'sand', 5), t("lb", 70, 122, "Bedroom", None, 13), rectc("fu", 60, 202, 34, 44, 'slate', 6), ball("a1", 134, 96, 9, 'mint', o=0), ball("a2", 134, 170, 9, 'mint', o=0), t("la", 150, 101, "Alarm", 'mint', 13, anchor='start', o=0), t("lc", 150, 175, "Alarm", 'mint', 13, anchor='start', o=0), rectc("ge", 306, 206, 44, 32, 'amber', 6, o=0), t("lg", 306, 182, "Generator", 'amber', 13, o=0), t("ld", 262, 250, "20 feet", 'mint', 14, o=0), line("dl", "M220 236H284", 'mint', 2, o=0)],
        F("Anything that burns fuel can make CO: furnaces, gas heaters, fireplaces, grills, car engines, **generators**."),
        F("Put a CO alarm on **every level** and outside each sleeping area. Test it monthly.", on("a1", "a2", "la", "lc")),
        F("Run a generator only outdoors, at least **20 feet** from the house, with its exhaust pointing away. Never in a garage, even with the door open. Never grill indoors.", on("ge", "lg", "ld", "dl")))
    c.lesson("co", "The headache that stops when you go out", 8, "🫁", "After this you can recognize carbon monoxide poisoning and prevent it.", [head, blood,
        C("why-tired", "Why does CO make you ill even though you're breathing normally?", ["It blocks oxygen's place in the blood", "It burns the lungs", "It cools the body"], "Plenty of oxygen in the lungs, and no free seat to carry it.", ["It doesn't irritate at all. That's why nobody notices.", "Your temperature stays the same."], pic=("blood", 0), after=mix(*[{"m%d" % n: {"o": 1}} for n in range(4)], {"c2": {"o": 1}}, on("b"))),
        C("clue", "Which clue points to CO and not the flu?", ["Everyone at home feels better outdoors", "One person has a fever", "The cough lasts a week"], "Flu goes to work with you. CO stays in the house.", ["CO causes no fever.", "CO doesn't cause a cough."]),
        where,
        C("garage", "The power is out in a storm. Where does the generator go?", ["Outside, 20 feet away", "In the garage with the door open", "On the covered porch"], "CO drifts in through doors and windows. Distance is the protection.", ["An open door isn't nearly enough. People die this way after every big storm.", "Too close. The gas gets in at the door."], pic=("where", 1), after=on("ge", "lg", "ld", "dl")),
        O("alarm", "The CO alarm goes off. Put the steps in order.", ["Get everyone out into fresh air", "Call 911 from outside", "Say if anyone feels ill", "Stay out until they've checked the house"], "Don't open windows and wait. Go."),
        Z("rule", "CO has no {{smell}}. You need an {{alarm}} on every level, and a generator at least {{20}} feet away.", ["price", "5"], "You can't sense it, so let a machine do it."),
        back(C("answer", "The headaches stop outdoors. What do you do tonight?", ["Get out, call 911, have the house checked", "Take a painkiller and sleep on it", "Open a window in the bedroom"], "Sleep is when CO kills.", ["You may not wake up.", "It may not clear the gas, and the source keeps making more."], review=False)),
        P(C("car", "You want to warm up the car in winter. Where?", ["Outside the garage", "In the garage, door open", "In the garage for only a minute"], "Exhaust fills a garage in moments, and drifts into the house."), True),
        P(C("yellow", "A gas stove's flame should be blue. Yours is yellow and lazy. What does it mean?", ["It isn't burning cleanly", "It's extra hot", "It's normal at night"], "Poor burning makes soot and more CO. Have it serviced.")),
        P(C("smoke-same", "You have smoke alarms. Do you still need CO alarms?", ["Yes, unless they're marked for both", "No, smoke alarms catch it", "No, CO is just thin smoke"], "Plain smoke alarms don't sense CO at all.")),
        P(C("snow", "Heavy snow piles up against the house. What should you clear?", ["The furnace's vent pipes", "The flower beds", "The roof first"], "A blocked vent sends the exhaust back inside.")),
        P(C("charcoal", "Someone brings a charcoal grill inside for warmth, after the flames are gone. Safe?", ["No, glowing charcoal makes lots of CO", "Yes, no flame means no gas", "Yes, with the lights off"], "It makes most of its CO while glowing quietly.")),
        P(TF("age", "CO alarms last for the life of the house.", False, "The sensor wears out, often after 7 to 10 years. The date is on the back.")),
    ], [("co-clue", "What pattern of symptoms points to carbon monoxide?", "Headache, dizziness and nausea in **several people**, with no fever, that **eases outdoors**."),
        ("co-place", "Where do CO alarms belong?", "On **every level** and outside each **sleeping area**.")])

    # ---------------------------------------------------------------- 3
    def pan(): return [rect("st", 40, 180, 260, 60, 'slate', 10), path("pn", "M100 150H240Q236 180 214 180H126Q104 180 100 150Z", 'slate'), rect("hn", 238, 152, 76, 12, 'slate', 6), rect("oil", 106, 150, 128, 12, 'amber', 5)]
    fire = S("fire", "The pan is on fire", "A pan on a stove with flames above it.",
        [pan(), flame("f1", 140, 120, 1.5), flame("f2", 196, 116, 1.7, 'coral'), t("n", 170, 32, "You have a few seconds")],
        F("You turned your back for a minute. The oil got too hot and caught fire by itself."),
        F("The sink is right beside you. **Don't.** Water is the worst thing you can do.", {"n": {"text": "Water?"}}))
    boom = S("boom", "Why water makes it explode", "Water sinks under burning oil, turns to steam and throws burning drops everywhere.",
        [pan(), flame("f1", 140, 120, 1.5), flame("f2", 196, 116, 1.7, 'coral'), dots("w", 0, [120, 164, 100, 6], 'sky', 5, 8), dots("sp", 0, [30, 20, 280, 110], 'coral', 6, 26), t("n", 170, 226, "", None, 15)],
        F("The oil is at more than 600 °F. Water boils at 212 °F."),
        F("Water is heavier than oil, so it **sinks** to the bottom of the pan.", {"w": {"n": 8}, "n": {"text": "Water under the oil"}}),
        F("There it turns to steam in an instant, and swells to about 1,700 times its size. It throws the burning oil across the kitchen.", {"w": {"n": 0}, "sp": {"n": 26}, "f1": {"s": 2.4}, "f2": {"s": 2.6}, "n": {"text": "Steam throws burning oil"}}))
    lid = S("lid", "Take away its air", "A lid slides over the pan and the flames go out.",
        [pan(), flame("f1", 140, 120, 1.5), flame("f2", 196, 116, 1.7, 'coral'), rectc("ld", 20, 140, 150, 12, 'mint', 6), t("n", 170, 226, "Heat off, lid on", 'mint', 15)],
        F("A fire needs fuel, heat and **air**. The quickest one to take away is air."),
        F("Turn off the burner if you can reach it. **Slide a lid** or a baking sheet over the pan from the side, so that it shields your hand.", {"ld": {"x": 170}, "f1": {"s": .6, "o": .5}, "f2": {"s": .6, "o": .5}}),
        F("Leave it covered until it's cool. Lift the lid too early, and air gets back in while the oil is still hot enough to light again.", off("f1", "f2"), "No lid in reach?", "Lots of baking soda or salt can smother a small one. Never use flour, because it burns. And never carry the pan: the oil sloshes and the flames blow back at you."))
    ext = S("ext", "When to fight, when to leave", "A fire extinguisher and a door.",
        [rectc("ex", 86, 140, 46, 110, 'coral', 16), rectc("tp", 86, 78, 22, 16, 'slate', 4), line("hs", "M96 78Q140 76 132 126", 'slate', 7), rect("dr", 230, 50, 70, 150, 'sand', 6), ball("kn", 288, 128, 6, 'slate'), arrow("ar", 180, 130, [40, 0], 'mint'), t("l1", 86, 222, "Pull, aim, squeeze, sweep", None, 13), t("l2", 265, 222, "Your way out", 'mint', 14)],
        F("An extinguisher works like this: **P**ull the pin, **A**im at the base of the fire, **S**queeze, **S**weep from side to side. Start from about 6 feet away."),
        F("Use it only on a small fire, with your back to the way out. If it doesn't work right away, or the fire reaches the cabinets, **leave, close the door, call 911**.", None, "Which kind for a kitchen?", "One marked ABC or BC works on burning oil. Keep it near the kitchen door, not beside the stove, where you'd have to reach through the fire."))
    c.lesson("pan-fire", "The pan is on fire", 8, "🔥", "After this you can put out a pan fire, and know when to leave.", [fire, boom,
        C("sink", "What happens to water poured into burning oil?", ["It sinks and explodes into steam", "It floats and cools the oil", "It puts out the flames slowly"], "Under the oil it boils in an instant and throws fire everywhere.", ["Oil floats on water, not the other way around.", "It never gets the chance."], pic=("boom", 0), after={"sp": {"n": 26}, "f1": {"s": 2.4}, "f2": {"s": 2.6}, "n": {"text": "Steam throws burning oil"}}),
        lid,
        O("steps", "Put it in order.", ["Turn off the burner", "Slide a lid over the pan", "Leave it covered", "Wait until it's cool"], "If the flames block the knob, lid first."),
        C("carry", "Why not carry the pan outside?", ["Burning oil spills and flames blow back", "It's bad for the grass", "The pan would cool too fast"], "Walking makes wind, and wind blows the flames onto your arm.", ["Your arms and the floor are the problem.", "Cooling would be good, if you got that far."]),
        ext,
        Z("rule", "On burning oil use a {{lid}}, never {{water}}. If the fire spreads, {{leave}} and close the door.", ["fan", "hide"], "Take away its air."),
        back(C("answer", "The pan is burning and the sink is beside you. What do you grab?", ["The lid", "A pot of water", "A wet towel"], "Lid from the side, burner off, hands off until it's cool.", ["That turns a pan fire into a room fire.", "A wet towel drips water into the oil."], review=False)),
        P(C("oven", "There's a fire inside the oven. What do you do?", ["Keep the door shut and turn it off", "Open it and pull out the food", "Spray water in"], "A closed oven runs out of air by itself.", ["Opening it feeds the fire a gulp of air.", "It's likely grease that's burning."]), True),
        P(C("micro", "Something burns in the microwave. What first?", ["Leave it closed and switch it off", "Open the door", "Move it to the sink"], "Same trick: no fresh air.")),
        P(C("clothes", "Your sleeve catches fire. What do you do?", ["Stop, drop and roll", "Run to the bathroom", "Wave your arm"], "Rolling smothers it. Running fans it.")),
        P(C("smoke-pt", "The oil starts to smoke. What does that tell you?", ["It's getting close to catching fire", "It's ready for frying", "It has water in it"], "Take it off the heat right then.")),
        P(C("exit", "Why keep your back to the door when you use an extinguisher?", ["So you can get out if it fails", "So the smoke goes out", "So you can see better"], "A home extinguisher is empty in around 10 to 20 seconds.")),
        P(TF("campfire", "Water is a fine way to put out a campfire of wood.", True, "Wood soaks it up and cools. Oil is the special case.")),
    ], [("oil-water", "Why does water make an oil fire explode?", "It **sinks under the oil**, flashes to steam and throws burning oil out."),
        ("pan-lid", "A pan of oil is burning. What do you do?", "Burner off, **slide on a lid**, leave it covered until cool.")])

    # ---------------------------------------------------------------- 4
    chirp = S("chirp", "Chirp. Three in the morning.", "A smoke alarm on a ceiling and a person in bed.",
        [rect("cl", 0, 30, 340, 12, 'white', 2), rectc("al", 170, 52, 76, 22, 'white', 9), ball("led", 188, 54, 4, 'coral'), rect("bd", 60, 190, 220, 30, 'sand', 8), person("p", 170, 192, 1.1, 'sky', lying=True), t("n", 262, 84, "Chirp", 'amber', 17)],
        F("One short chirp every minute or so. Not a fire. It's the alarm asking for something."),
        F("People take it down, pull the battery and go back to sleep. Then it hangs there, dead, for years. What's the right fix?", {"n": {"text": "Battery out?"}, "led": {"o": 0}}))
    why = S("why", "You have less time than you think", "A clock ring that shrinks to about two minutes and a room filling with smoke from the top.",
        [rect("rm", 30, 40, 280, 180, 'deep', 10, o=.4), rect("sm", 32, 42, 276, 70, 'slate', 8, o=0), rectc("low", 118, 206, 70, 22, 'sky', 11, o=0), person("p", 100, 218, .9, 'sky'), flame("f", 250, 190, .8, 'coral'), t("n", 170, 244, "About 2 minutes to get out", 'amber', 16, o=0)],
        F("Modern furniture burns fast. From the moment the alarm sounds, you may have only **two minutes** to get out.", on("n")),
        F("Smoke rises and fills a room from the top down. It can put you deeper to sleep instead of waking you. The alarm is your nose at night.", {"sm": {"o": .8, "s": 1}}),
        F("If there's smoke, stay **low**. The air near the floor is clearer.", {"pb": {"o": 0}, "ph": {"x": 76, "y": 200}, "low": {"o": 1}}))
    place = S("place", "Where they go", "A house with alarms in each bedroom, in the hall and on the lower floor.",
        [house("h", 170, 234, 250, 160, 'deep', 40, o=.6), line("fl", "M46 156H294M128 156V76M212 156V76", 'white', 3), ball("a1", 86, 92, 8, 'mint', o=0), ball("a2", 254, 92, 8, 'mint', o=0), ball("a3", 170, 92, 8, 'mint', o=0), ball("a4", 170, 172, 8, 'mint', o=0), t("l1", 86, 130, "Bedroom", None, 13), t("l2", 254, 130, "Bedroom", None, 13), t("l3", 170, 130, "Hall", None, 13), t("l4", 170, 212, "Downstairs", None, 13)],
        F("One **in every bedroom**, one outside the sleeping area, and one on every level.", on("a1", "a2", "a3", "a4")),
        F("Test them once a month with the button. Replace the battery when it chirps. If it still chirps, look at the date on the back."),
        F("After **10 years** the sensor is worn out. Replace the whole alarm.", None, "It goes off when I cook. Can I move it?", "Yes. About 10 feet from the stove is a common rule. An alarm marked photoelectric is less touchy about cooking. Don't take it down, or you'll have none."))
    c.lesson("smoke-alarm", "Chirp at three in the morning", 7, "🚨", "After this you know what a chirping alarm wants, and where alarms belong.", [chirp, why,
        C("low", "The hall is full of smoke. How do you move?", ["Low, on hands and knees", "Fast and upright", "Backward"], "The clearest air is near the floor.", ["The smoke is thickest at head height.", "You need to see the way out."], pic=("why", 1), after={"pb": {"o": 0}, "ph": {"x": 76, "y": 200}, "low": {"o": 1}}),
        place,
        C("new-batt", "You put in a new battery. It still chirps. What do you check next?", ["The date on the back", "The fuse box", "The windows"], "Over 10 years old? Replace the alarm.", ["Some alarms are wired to the house, but a chirp is about battery or age.", "They have nothing to do with it."]),
        N("year", "The back of an alarm says it was made in 2018. In which year should it be replaced?", 2028, None, "2018 + 10 = 2028.", None, [(2023, "That's 5 years. Smoke alarms last about 10.")], review=False),
        O("alarm-goes", "The alarm goes off at night. Put the steps in order.", ["Wake everyone", "Feel the door before opening it", "Go out, staying low", "Meet at the agreed spot outside", "Call 911 from there"], "If the door is hot, use the other way out. Never go back in for things."),
        Z("rule", "Put a smoke alarm in every {{bedroom}}, test it every {{month}}, and replace it after {{10}} years.", ["closet", "25"], "Bedroom, month, ten."),
        back(C("answer", "It's 3 AM and it chirps. What do you do?", ["Put in a new battery now", "Take the battery out until the weekend", "Cover it with a towel"], "Keep spare batteries where you can find them half asleep.", ["The weekend comes, and people forget.", "That muffles it, and blocks the smoke."], review=False)),
        P(C("closed-door", "Why sleep with the bedroom door closed?", ["It holds back fire and smoke", "It saves heat", "It keeps the alarm quiet"], "A closed door can buy you many minutes."), True),
        P(C("hot-door", "The bedroom door feels hot. What now?", ["Go out another way, like the window", "Open it quickly", "Open it a little to look"], "There's fire right behind it.")),
        P(C("plan", "What makes a good meeting spot?", ["A tree across the street", "The garage", "The back hall"], "Outside, away from the house, and known to everyone. Then you can tell firefighters if someone is missing.")),
        P(C("yellow", "An alarm's white plastic has turned yellow. What does that suggest?", ["It's old and may be past its date", "It has detected smoke", "It needs paint"], "Look at the date. Never paint an alarm.")),
        P(C("all-ring", "In some homes all the alarms sound together. Why is that good?", ["You hear a fire at the other end of the house", "It saves batteries", "It scares burglars"], "Linked alarms gain you precious time.")),
        P(TF("smell-wake", "The smell of smoke will wake you up in time.", False, "Your sense of smell mostly sleeps when you do.")),
    ], [("escape-time", "How long may you have to get out after a smoke alarm sounds?", "As little as **2 minutes**."),
        ("alarm-age", "When does a smoke alarm have to be replaced?", "After **10 years**. The date is on the back.")])

    # ---------------------------------------------------------------- 5
    cold = S("cold", "The furnace runs, but the house stays cold", "A furnace with a duct, blowing a weak stream of air.",
        [rectc("fu", 90, 160, 90, 120, 'slate', 12), t("lf", 90, 166, "Furnace"), line("du", "M136 120H320", 'slate', 40), flow("a", 150, 120, [150, 0], 'amber', dot=True, count=2), t("n", 230, 180, "A weak, cool breeze", 'sky', 15)],
        F("You hear it running. At the vent there's only a weak breeze. The repair visit would cost a few hundred dollars."),
        F("Before you call, there are three things you can check in five minutes. One of them is the cause surprisingly often.", {"n": {"text": "What can you check?"}}))
    filt = S("filter", "A furnace has to breathe", "Air flows from the house through a filter and the furnace, and back. When the filter clogs, the flow shrinks.",
        [rectc("fu", 210, 130, 90, 120, 'slate', 12), rectc("fi", 120, 130, 16, 110, 'white', 4), dots("d", 0, [96, 84, 18, 92], 'sand', 5, 22), flow("i1", 20, 110, [86, 0], 'sky', dot=True), flow("i2", 20, 150, [86, 0], 'sky', dot=True), flow("o1", 262, 110, [70, 0], 'amber', dot=True), flow("o2", 262, 150, [70, 0], 'amber', dot=True), t("a", 120, 58, "Filter"), t("b", 210, 136, "Heats air", None, 14), t("e", 60, 200, "Cool air in", 'sky', 14), t("f", 290, 216, "Warm air out", 'amber', 14)],
        F("The furnace pulls air from the house, heats it and blows it back. On the way in, the air goes through a **filter**."),
        F("The filter catches dust. After a few months it's so full that hardly any air gets through.", mix(off("i2", "o2"), {"d": {"n": 22}})),
        F("Little air means little heat in the rooms. Inside, the furnace overheats and its safety switch shuts it off. It starts again, and stops again."),
        F("A new filter takes a minute. Its arrow points **toward the furnace**, the way the air flows.", mix(on("i2", "o2"), {"d": {"n": 0}}), "How often?", "Look at it every month in the heating and cooling season, and change it at least every three months. Homes with pets need it sooner."))
    three = S("three", "Three checks before you call", "A thermostat, a power switch and a filter.",
        [rectc("c1", 62, 110, 92, 130, 'deep', 12), rectc("c2", 170, 110, 92, 130, 'deep', 12, o=0), rectc("c3", 278, 110, 92, 130, 'deep', 12, o=0), ball("th", 62, 90, 25, 'white', text="70", size=18), t("l1", 62, 150, "Thermostat", None, 13), rectc("sw", 170, 90, 28, 46, 'white', 6, o=0), rectc("tg", 170, 82, 9, 18, 'slate', 3, o=0), t("l2", 170, 150, "Power", None, 13, o=0), line("ff", box(256, 66, 44, 48, 4) + "M267 66V114M278 66V114M289 66V114", 'white', 3, o=0), t("l3", 278, 150, "Filter", None, 13, o=0)],
        F("**Thermostat:** set to heat, above room temperature, with fresh batteries."),
        F("**Power:** the breaker, and a switch on or near the furnace that looks like a light switch. Someone may have turned it off by mistake.", on("c2", "sw", "tg", "l2")),
        F("**Filter:** hold it up to the light. If no light comes through, no air does either.", on("c3", "ff", "l3")))
    c.lesson("furnace", "The furnace runs, but the house stays cold", 7, "♨️", "After this you can make the three checks that solve many heating problems.", [cold, filt,
        C("why-cold", "How can a dirty filter make the house cold?", ["Too little air carries the heat", "Dust cools the air", "The thermostat gets dirty"], "The heat stays trapped in the furnace.", ["Dust doesn't cool anything. It blocks.", "It hangs on a wall, far from the filter."], pic=("filter", 0), after=mix(off("i2", "o2"), {"d": {"n": 22}})),
        C("cycle", "The furnace starts, stops after two minutes, and starts again. What's a likely cause?", ["It overheats because air can't flow", "The house is warm enough", "The gas has run out"], "A safety switch stops it when it gets too hot inside.", ["Then the thermostat would keep it off longer.", "Then it wouldn't start at all."]),
        three,
        O("order", "Nothing happens when you turn up the heat. Put the checks in order.", ["Is the thermostat set to heat?", "Is the furnace's switch on?", "Has its breaker tripped?", "Is the filter clogged?", "Call a technician"], "Easy first, like the dead outlet."),
        C("arrow", "Which way does the arrow on the filter point?", ["Toward the furnace", "Toward the room", "Always up"], "It shows the way the air flows: from the house into the furnace.", ["That's against the flow.", "It depends on which way the duct runs."]),
        Z("rule", "Check the filter every {{month}}, and change it at least every {{three months}}. The arrow points toward the {{furnace}}.", ["two years", "window"], "The cheapest part keeps the most expensive one alive."),
        back(C("answer", "Weak, cool air from the vent. What do you look at first?", ["The filter", "The gas pipe", "The roof"], "It's the most common cause, and the easiest to fix.", ["Leave gas pipes to a professional.", "Vents can be blocked there, but that isn't a first check."], review=False)),
        P(C("ac", "In summer the air conditioner's pipes freeze over. What's a common cause?", ["A clogged filter", "Too much sun", "The thermostat is too high"], "With little warm air passing, the cold coil ices up. Same filter, other season."), True),
        P(C("blocked", "One room is always cold. What's the first thing to look for?", ["A vent covered by furniture or a rug", "A gas leak", "A broken window lock"], "Air can't get past a sofa.")),
        P(C("closing", "Should you close vents in unused rooms to save money?", ["Usually not, it chokes the airflow", "Yes, all of them", "Yes, and tape them shut"], "The blower is sized for all the vents. A few closed ones act like a dirty filter.")),
        P(C("vacuum", "A vacuum cleaner loses its pull. What's the matching cause?", ["Its filter or bag is full", "Its cord is too long", "The carpet is too thin"], "Block the air and the machine still runs, but does nothing.")),
        P(N("filters", "You change the filter every 3 months. How many do you need for a year?", 4, "filters", "12 ÷ 3 = 4.", None, [(36, "Divide: 12 months ÷ 3.")])),
        P(C("no-smell", "The furnace won't light and you smell gas. What do you do?", ["Leave and call from outside", "Try the igniter again", "Change the filter"], "Any gas smell beats every other step.")),
    ], [("furnace-three", "What three things do you check before calling about a cold house?", "**Thermostat, power, filter.**"),
        ("filter-often", "How often do you change a furnace filter?", "At least every **three months**. Look at it monthly.")])

    # ---------------------------------------------------------------- 6
    mold = S("mold", "Black spots on the bathroom ceiling. Again.", "A bathroom ceiling corner with dark spots and steam rising from a tub.",
        [rect("cl", 0, 20, 340, 14, 'white', 2), dots("m", 9, [220, 36, 104, 26], 'slate', 5, 20), path("tb", "M40 176H220Q216 226 186 226H74Q44 226 40 176Z", 'white'), flow("s1", 100, 166, [0, -110], 'sky', dot=True), flow("s2", 160, 166, [0, -110], 'sky', dot=True), t("n", 272, 92, "Mold", None, 15)],
        F("You scrub the spots off with cleaner. In three weeks they're back."),
        F("Mold spores float in every house, all the time. You can't get rid of them. So what can you change?", {"m": {"n": 20}}))
    dew = S("dew", "Warm air carries water. Cold walls catch it.", "Water in warm air touches a cold corner and turns to drops.",
        [rect("wl", 270, 20, 40, 210, 'sky', 6), dots("v", 22, [30, 50, 210, 150], 'mint', 4, 22), dots("d", 0, [0, 0, 1, 1], 'mint', 6, 7, at=[[262, 60], [262, 90], [262, 120], [262, 150], [262, 180], [262, 75], [262, 135]]), arrow("a", 180, 126, [64, 0], 'amber'), t("l1", 130, 232, "Warm, damp air", 'amber', 14), t("l2", 290, 248, "Cold wall", 'sky', 14), dots("m", 0, [254, 50, 14, 140], 'slate', 5, 14)],
        F("A hot shower fills the air with invisible water. Warm air can hold a lot of it."),
        F("Where the air touches something cold, it can't hold it anymore. Drops form, just like on a cold glass in summer.", {"v": {"n": 8}, "d": {"n": 7}}),
        F("Spores, a bit of dust to eat, and **water that stays**: that's all mold needs. Take away the water, and it stops.", {"m": {"n": 14}}, "Which corners get it first?", "Outside corners, behind furniture on outside walls, and around windows. They're the coldest spots, with the least moving air."))
    dry = S("dry", "Get the wet air out", "A fan in the ceiling pulls the damp air outside.",
        [rect("cl", 0, 40, 340, 14, 'white', 2), rectc("fn", 170, 48, 70, 24, 'slate', 8), dots("v", 22, [30, 80, 280, 130], 'mint', 4, 22), flow("u", 170, 150, [0, -90], 'mint', dot=True, o=0), line("du", "M170 34V4", 'slate', 26), t("n", 170, 240, "Damp air", 'mint', 15), rectc("dl", 296, 92, 58, 36, 'white', 8, o=0), t("dt", 296, 98, "45%", 'ink', 16, o=0)],
        F("Run the fan during the shower **and for about 20 minutes after**. Or open a window. Leave the door ajar.", mix(on("u"), {"v": {"n": 6}, "n": {"text": "Fan on, 20 minutes after"}})),
        F("A humidity meter costs around ten dollars. Aim for **30 to 50%**, and keep it under 60.", on("dl", "dt")),
        F("Does the fan work? Hold up a sheet of toilet paper. It should stick to the grille. And it has to blow outdoors, not into the attic.", {"n": {"text": "Test it with toilet paper"}}))
    clean = S("clean", "Cleaning what's there", "A hard tile and a soft ceiling panel, each with spots.",
        [rectc("a", 90, 100, 120, 110, 'sky', 8), dots("m1", 10, [44, 60, 92, 80], 'slate', 5, 10), rectc("b", 250, 100, 120, 110, 'sand', 8), dots("m2", 10, [204, 60, 92, 80], 'slate', 5, 10), t("l1", 90, 184, "Tile, glass, tub", None, 14), t("l2", 250, 184, "Drywall, carpet", None, 14), t("r1", 90, 208, "Wash and dry it", 'mint', 14, o=0), t("r2", 250, 208, "Cut it out", 'coral', 14, o=0)],
        F("On hard things, scrub with water and dish soap, then **dry it completely**.", mix(on("r1"), {"m1": {"n": 0}})),
        F("In soft, crumbly things it grows *inside*. Mold deep in drywall, ceiling tiles or carpet usually means throwing that piece away.", on("r2"), "Do I need bleach?", "Usually not. The US environmental agency doesn't recommend it as a routine step. If you do use it, open a window, and never mix it with ammonia or acids. For a patch bigger than about 10 square feet, or if anyone has asthma or a weak immune system, get professional help."))
    c.lesson("mold", "Why the bathroom grows mold", 8, "🍄", "After this you can stop mold by fixing the damp behind it.", [mold, dew,
        C("needs", "Which of mold's needs can you take away?", ["Water", "Spores", "Dust"], "Spores and dust are everywhere. Water is the one you control.", ["They're in every breath of air, indoors and out.", "There's always a little. Even paint and soap film will do."], pic=("dew", 0), after={"d": {"n": 7}, "v": {"n": 8}}),
        C("glass", "Your cold drink is wet on the outside. Where did that water come from?", ["The air around the glass", "Through the glass", "From the ice"], "The cold glass cools the air next to it, and the air drops its water.", ["Glass doesn't leak.", "The ice stays inside."]),
        dry,
        C("fan-time", "When do you turn off the bathroom fan?", ["About 20 minutes after the shower", "As soon as you're done", "Before you start"], "Most of the water is still in the room when you step out.", ["Then the walls stay wet for hours.", "Then all of it stays."], pic=("dry", 0, {"u": {"o": 0}, "v": {"n": 22}, "n": {"text": "After the shower"}}), after=mix(on("u"), {"v": {"n": 6}})),
        clean,
        M("clean-or-cut", "Match the thing to the fix.", [("Moldy tile", "Scrub and dry"), ("Crumbling moldy drywall", "Cut out and replace"), ("Musty air at 70%", "Fan or dehumidifier")], "Hard gets washed, soft gets replaced, damp gets dried.", review=False),
        Z("rule", "Mold needs {{water}}. Run the fan for {{20 minutes}} after a shower, and dry anything wet within {{two days}}.", ["light", "two weeks"], "Dry beats bleach."),
        back(C("answer", "The spots keep coming back. What's missing?", ["Getting the damp air out", "A stronger cleaner", "A darker paint"], "The cleaner removes the mold. The water invites the next one.", ["Even the strongest leaves the ceiling wet after the next shower.", "It would only hide it for a while."], review=False)),
        P(C("wardrobe", "There's mold behind a wardrobe on an outside wall. What helps?", ["Pull it a few inches off the wall", "Push it closer", "Put a rug in front"], "Air can move, and the wall can dry."), True),
        P(C("laundry", "You dry laundry indoors in winter. Where does the water go?", ["Into the air, then onto cold windows", "Down the drain", "It disappears"], "A load holds several pints. Open a window or run a fan.")),
        P(C("flooded", "A carpet got soaked. How long do you have to dry it?", ["A day or two", "A week", "A month"], "After 24 to 48 hours, mold can start.")),
        P(C("window", "Your bedroom windows are wet every winter morning. What does it tell you?", ["The air in the room is too damp", "The glass leaks", "It rained"], "Two sleeping people breathe out about a pint of water. Let some air through.")),
        P(TF("paint-over", "Painting over mold kills it.", False, "It grows on underneath, and the paint peels.")),
        P(C("big", "The moldy patch covers half a wall. Do you scrub it yourself?", ["No, get professional help", "Yes, with a dry brush", "Yes, with the fan blowing on it"], "Above about 10 square feet, the job throws too many spores around the house.")),
    ], [("mold-need", "What's the one thing you can take away to stop mold?", "**Water.** Spores and dust are everywhere."),
        ("humidity", "What indoor humidity should you aim for?", "**30 to 50%**, and always below 60%.")])

    # ---------------------------------------------------------------- 7
    draft = S("draft", "Why is it cold by the sofa when the heat is on?", "A warm room with cold air slipping in at a window and floor, and warm air leaving at the top.",
        [house("h", 170, 226, 220, 140, 'deep', 56, o=.6), rect("so", 90, 182, 80, 34, 'coral', 10), person("p", 130, 200, .7, 'sky'), flow("c1", 20, 206, [66, 0], 'sky', dot=True), t("n", 170, 118, "72 °F", 'amber', 17)],
        F("The thermostat says 72, and your feet are freezing. You turn up the heat, and the draft gets **stronger**."),
        F("That sounds backward. It makes sense once you see where the air goes."))
    stack = S("stack", "A house is a chimney", "Warm air rises and leaks out at the attic. Cold air is pulled in at the bottom.",
        [house("h", 170, 226, 220, 140, 'deep', 56, o=.6), line("ce", "M64 88H276", 'white', 3), flow("u1", 130, 176, [0, -70], 'amber', dot=True), flow("u2", 210, 176, [0, -70], 'amber', dot=True), flow("o1", 130, 84, [0, -50], 'amber', dot=True, o=0), flow("o2", 210, 84, [0, -50], 'amber', dot=True, o=0), flow("c1", 14, 212, [70, 0], 'sky', dot=True, o=0), flow("c2", 326, 212, [-70, 0], 'sky', dot=True, o=0), t("n", 170, 206, "Warm air rises", 'amber', 14), rectc("pl1", 130, 88, 30, 9, 'mint', 4, o=0), rectc("pl2", 210, 88, 30, 9, 'mint', 4, o=0)],
        F("Warm air is lighter, so it rises."),
        F("At the top it slips out through gaps around lights, pipes and the attic hatch.", mix(on("o1", "o2"), {"n": {"text": "Out at the top"}})),
        F("What goes out has to be replaced. So cold air is **pulled in at the bottom**, under doors and around windows.", mix(on("c1", "c2"), {"n": {"text": "In at the bottom"}})),
        F("Seal the **top** first. When nothing gets out up there, much less is pulled in below.", mix(on("pl1", "pl2"), off("o1", "o2", "c1", "c2"), {"n": {"text": "Sealed at the top"}})))
    find = S("find", "Find the leaks, then close them", "A smoking stick held near a window frame. The smoke bends where air leaks.",
        [line("wf", "M200 40H310V190H200ZM255 40V190", 'white', 8), line("st", "M90 220L130 150", 'sand', 5), curve("s1", [(130, 148), (124, 120), (134, 90), (126, 60)], 'slate', 5), curve("s2", [(130, 148), (110, 132), (80, 128), (40, 118)], 'slate', 5, o=0), t("n", 120, 30, "Still air", None, 15)],
        F("On a cold, windy day, hold a smoking incense stick near window frames, doors and outlets. In still air the smoke goes straight up."),
        F("Where it bends, air is coming in.", mix(off("s1"), on("s2"), {"n": {"text": "A leak"}})),
        F("Things that move, like doors and windows, get **weatherstripping**, a soft strip. Things that don't move, like frames and pipes, get **caulk**.", {"n": {"text": "Moves: strip. Doesn't: caulk."}}, "What must not be sealed?", "Anything that brings air to a flame or takes exhaust away: furnace vents, dryer vents, the space around a hot chimney. If you burn gas or wood indoors, keep working CO alarms, because a tighter house clears bad air more slowly."))
    c.lesson("draft", "Turn up the heat, and the draft gets worse", 8, "🌬️", "After this you can find a house's air leaks and seal the ones that matter most.", [draft, stack,
        C("where-first", "Where do you start sealing?", ["At the top, in the attic", "At the front door", "In the basement floor"], "Stop the air going out, and you stop the pull.", ["It helps, but the pull from above finds the next gap.", "Air comes in low down because it leaves up high."], pic=("stack", 2), after=mix(on("pl1", "pl2"), off("o1", "o2", "c1", "c2"), {"n": {"text": "Sealed at the top"}})),
        C("hotter", "Why does more heat make the draft stronger?", ["Hotter air rises faster and pulls harder", "The furnace blows cold air", "Heat opens the windows"], "The bigger the difference between inside and outside, the stronger the chimney.", ["It blows warm air. The cold comes from outdoors.", "The gaps stay the same size."]),
        find,
        M("match", "Match the gap to the fix.", [("Under a door", "Weatherstripping or a sweep"), ("Around a window frame", "Caulk"), ("Around the attic hatch", "Weatherstripping")], "Does it move? Strip. Does it stay put? Caulk.", review=False),
        O("steps", "Put the weekend in order.", ["Wait for a cold, windy day", "Hunt for leaks with smoke", "Mark each one with tape", "Seal the attic", "Then doors and windows"], "Find them all before you buy anything."),
        Z("rule", "Warm air leaks out at the {{top}} and pulls cold air in at the {{bottom}}. Moving parts get a {{strip}}, fixed ones get caulk.", ["middle", "nail"], "A house is a chimney with furniture."),
        back(C("answer", "Your feet are cold. What helps most?", ["Sealing gaps up in the attic", "Turning the heat up more", "Opening a window upstairs"], "The draft at your feet is made at the ceiling.", ["That makes the chimney pull harder.", "That opens the chimney wider."], review=False)),
        P(C("insulation", "Why seal the gaps before adding more fluffy insulation?", ["Air blows right through it", "It's cheaper by weight", "It looks better"], "A sweater keeps you warm until the wind blows. Then you need a jacket."), True),
        P(C("fire", "A fire in the fireplace makes the bedrooms colder. Why?", ["The chimney pulls warm air out", "Smoke is cold", "Bricks soak up all the heat"], "What goes up the chimney is replaced by cold air from outdoors.")),
        P(C("dryer", "Which opening should you never seal?", ["The furnace's exhaust vent", "The gap under the back door", "A crack in the window frame"], "Exhaust has to get out, or CO builds up.")),
        P(C("dollar", "You close a door on a dollar bill, and it slides out easily. What does it show?", ["The seal is worn", "The door is too heavy", "The bill is too thin"], "A good strip grips it.")),
        P(C("balloon", "Which everyday thing uses the same idea?", ["A hot-air balloon", "A bicycle pump", "A magnet"], "Warm air is lighter than cold air, so it rises.")),
        P(TF("outlet", "Cold air can come in through outlets on outside walls.", True, "Foam gaskets behind the cover plates close it. Switch off the breaker first.")),
    ], [("stack-effect", "Why does a warm house pull in cold air at floor level?", "Warm air **rises and leaks out at the top**, and something has to replace it."),
        ("strip-caulk", "Weatherstripping or caulk?", "**Strip** for things that move, **caulk** for things that don't.")])

    # ---------------------------------------------------------------- 8
    night = S("night", "The first cold night", "A house at night with three small alarms and a question mark.",
        [house("h", 170, 220, 220, 130, 'deep', 56, o=.8), ball("mo", 296, 40, 14, 'white'), rectc("a", 110, 150, 36, 14, 'white', 5), rectc("b", 170, 150, 36, 14, 'white', 5), rectc("d", 230, 150, 36, 14, 'white', 5), t("n", 170, 200, "Three alarms, one night", 'amber', 15)],
        F("You're watching a friend's old house for the winter. It's the first really cold night."),
        F("By morning, five things will have gone wrong. Each one has a first move."))
    c.lesson("air-mix", "Five alarms before breakfast", 6, "🌙", "A mixed review of the whole unit, told as one night.", [night,
        C("ten", "10 PM. An alarm marked “CO” sounds. Nobody feels ill. What do you do?", ["Get everyone out and call 911", "Open a window and wait", "Take out the battery"], "You can't smell it, and feeling fine proves nothing yet.", ["The source keeps making more.", "Then the only thing that can sense it is off."], variants=[{"prompt": "A CO alarm sounds, but nobody feels ill. What do you do?"}]),
        Q(C("cause", "The firefighters find the furnace's vent blocked by snow. Why did that matter?", ["The exhaust came back inside", "Snow cooled the furnace", "The filter got wet"], "Burnt gas has to get out.", ["Cold snow doesn't make CO.", "The filter is on the air side, indoors."])),
        Q(C("two", "2 AM. A single chirp every minute. What is it?", ["A smoke alarm's battery", "A gas leak", "The thermostat"], "One chirp is a battery or an old alarm. A real alarm is loud and doesn't stop.", ["Gas makes no sound at an alarm.", "Those are silent."])),
        C("six", "6 AM. You smell rotten eggs in the dark kitchen. What do you do first?", ["Walk out without touching a switch", "Turn on the light to look", "Light a match to test it"], "Then call from well away from the house.", ["The switch makes a spark.", "That's the worst thing you could do."], variants=[{"prompt": "You smell rotten eggs in a dark kitchen. What's the first thing you do?"}]),
        O("pan", "7 AM. The bacon pan catches fire. Put the moves in order.", ["Burner off", "Lid on from the side", "Leave it covered", "Let it cool completely"], "No water, no carrying."),
        Z("rule", "Out first for {{gas}} and {{CO}}. Lid first for a {{pan}} fire.", ["mold", "window"], "For things you can't see, leave. For a small thing you can cover, cover it."),
        P(C("filter", "8 AM. The rooms are cold and the furnace keeps starting and stopping. What do you check?", ["The filter", "The gas pipe", "The mold"], "Too little air makes it overheat and shut off.")),
        P(C("spots", "There are black spots in the bathroom. What do they need besides scrubbing?", ["The damp air to get out", "Two coats of paint", "A colder room"], "Fan on, and 20 minutes more after the shower.")),
        P(C("feet", "Your feet are cold all day. Where's the leak that matters most?", ["Up in the attic", "Under the sofa", "In the drain"], "Out at the top, in at the bottom.")),
        P(C("gen", "The power fails, and the neighbor starts a generator in his garage. What do you tell him?", ["Move it 20 feet from any house", "Open the garage door wider", "Turn it down"], "CO drifts, and an open door isn't enough.")),
        P(C("old-alarm", "The chirping alarm was made 12 years ago. What does it need?", ["Replacing", "A new battery only", "Cleaning"], "Ten years is the limit.")),
        P(C("sleeve", "A neighbor throws water on burning oil. What happens?", ["Steam throws burning oil around", "The fire goes out", "The oil sinks"], "Water sinks, boils and explodes.")),
    ], [("out-first", "For which two household dangers is the first move always to get out?", "A **gas smell** and a **CO alarm**. Call from outside.")])
