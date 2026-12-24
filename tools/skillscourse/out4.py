"""Bushcraft and survival, unit 4: Water and food."""
from kit import *


def build(c):
    c.unit("water", "Water and food", "Which water is safe, which plants aren't, and who else is hungry.")

    # ---------------------------------------------------------------- 1
    clear = S("clear", "The clearest stream you've ever seen", "A clear mountain stream with a cup beside it.",
        [blob("bk", [(-20, 260), (-20, 170), (80, 150), (200, 170), (360, 140), (360, 260)], 'slate'), path("st", "M-10 196Q90 176 190 196T350 186V226Q250 240 170 224T-10 232Z", 'mint'), path("cp", "M246 118H290L282 160H254Z", 'white'), t("n", 130, 80, "Cold, clear, no smell")],
        F("It runs over clean stones, ice cold. You can see every pebble. Your bottle is empty."),
        F("Three days later, you can't get off the toilet. What was in it?", {"n": {"text": "What was in it?"}}))
    germs = S("germs", "Too small to see", "A magnified drop of clear water with parasites, bacteria and viruses.",
        [ball("dr", 170, 128, 100, 'sky', o=.28), ball("p1", 128, 96, 17, 'amber', o=0), ball("p2", 214, 158, 17, 'amber', o=0), dots("b", 0, [104, 80, 130, 100], 'coral', 6, 12), dots("v", 0, [100, 70, 140, 110], 'lav', 2.5, 22), t("n", 170, 248, "One clear drop", None, 14)],
        F("Upstream, a deer or a hiker used the bathroom. What they left behind is far too small to see."),
        F("**Parasites** like Giardia are the biggest: a hundredth of a millimeter. They're common in clear mountain water.", mix(on("p1", "p2"), {"n": {"text": "Parasites", "x": 170}})),
        F("**Bacteria** are ten times smaller. **Viruses** are smaller still, and come mostly from people.", {"b": {"n": 12}, "v": {"n": 22}, "n": {"text": "Parasites, bacteria, viruses"}}),
        F("Clear, cold and running fast tells you **nothing** about any of them. So treat all of it.", None, "Why didn't they get sick right away?", "Giardia takes one to two weeks to show up, so people often blame yesterday's dinner. Others act within hours or days."))
    boil = S("boil", "Boil it", "A pot with bubbles over a flame and a clock showing one minute.",
        [path("pt", "M100 96H240V176Q240 196 220 196H120Q100 196 100 176Z", 'slate'), rect("wt", 108, 116, 124, 72, 'mint', 10), dots("bu", 18, [116, 122, 108, 60], 'white', 5, 18), flame("f", 170, 228, .7), t("n", 170, 60, "Rolling boil: 1 minute", 'amber', 17)],
        F("The surest way: bring it to a **rolling boil** for **1 minute**. That kills parasites, bacteria and viruses."),
        F("High in the mountains water boils at a lower temperature. Above 6,500 feet, boil it for **3 minutes**.", {"n": {"text": "Over 6,500 feet: 3 minutes"}}),
        F("Cloudy water? Let it settle and pour it through a cloth first. Then boil it."))
    c.lesson("stream", "The clearest stream you've ever seen", 7, "🏔️", "After this you can judge water, and make it safe with a pot.", [clear, germs,
        C("clear-q", "The water is crystal clear and moving fast. What does that tell you about germs?", ["Nothing", "There are only a few", "The current washed them away"], "You can't see them, smell them or taste them.", ["One sick beaver upstream is enough.", "It brings new ones all the time."], pic=("germs", 0), after=mix(on("p1", "p2"), {"b": {"n": 12}, "v": {"n": 22}})),
        boil,
        N("low", "You're at 3,000 feet. How many minutes of rolling boil?", 1, "minute", "One minute is enough up to 6,500 feet.", None, [(3, "That's for higher than 6,500 feet.")]),
        C("high", "Why boil it longer high in the mountains?", ["Water boils at a lower temperature there", "There are more germs in thin air", "The flame has less air to burn"], "Boiling there is less hot, so it needs more time.", ["The air doesn't put germs in the water.", "That slows the cooking, but boiling is boiling."]),
        O("steps", "Muddy pond, one pot. What's the order?", ["Let the mud settle", "Pour it through a cloth", "Bring it to a rolling boil", "Keep it boiling for a minute", "Let it cool with the lid on"], "The cloth takes out mud, not germs."),
        Z("rule", "Clear isn't {{clean}}. Boil for {{1}} minute, or {{3}} minutes over 6,500 feet.", ["cold", "10"], "Treat all of it."),
        back(C("answer", "The clearest stream you've ever seen. Drink?", ["Only after treating it", "Yes, if it's ice cold", "Yes, near the middle"], "Two weeks of cramps aren't worth saving five minutes.", ["Cold keeps germs alive.", "They're in the middle, too."], review=False)),
        P(C("cloth", "You pour stream water through a clean T-shirt. Safe to drink?", ["No, germs go right through", "Yes, if it comes out clear", "Yes, after doing it twice"], "Germs are far smaller than the gaps in cloth."), True),
        P(C("snow", "Is fresh snow safe to drink once it's melted?", ["Boil it if you can, and don't eat it cold", "Yes, always, snow is pure", "No, never, not even boiled"], "Eating snow cools you from the inside. Melt it first.")),
        P(C("source", "You can choose. Where do you fill the bottle?", ["Upstream of camps and animals", "Right below the pasture", "From a still, green pool"], "And treat it anyway. You're just giving your filter less work.")),
        P(C("dead", "There's a dead elk lying in the creek, just upstream. What do you do?", ["Go upstream of it or find another source", "Boil it a little longer than usual", "Take water from the other bank"], "Start with the best water you can find.")),
        P(C("dishes", "You wash your cup in the stream and then drink boiled water from it. What did you do?", ["Put germs back in", "Cooled the water faster", "Made the cup cleaner"], "Use treated water for brushing your teeth, too.")),
        P(TF("fast", "Water that runs over stones for a hundred feet cleans itself.", False, "An old saying, and it's wrong.")),
    ], [("boil-time", "How long do you boil water to make it safe?", "**1 minute** at a rolling boil, **3 minutes** above 6,500 feet."),
        ("clear-clean", "Does clear mountain water need treating?", "**Yes.** You can't see Giardia, bacteria or viruses.")])

    # ---------------------------------------------------------------- 2
    shop = S("shop", "A filter, tablets, or a light?", "A water filter, tablets and a UV light in a store.",
        [rectc("f", 66, 120, 44, 110, 'sky', 14), t("a", 66, 200, "Filter"), [ball("tb%d" % n, 154 + (n % 2) * 32, 104 + (n // 2) * 32, 12, 'white') for n in range(4)], t("b", 170, 200, "Tablets"), rectc("u", 274, 120, 24, 110, 'lav', 10), t("d", 274, 200, "UV light"), t("n", 170, 40, "“Kills 99.9%”", 'amber')],
        F("Three products, all saying 99.9%. One lets viruses through. One barely touches a common parasite. One fails in cloudy water."),
        F("You don't need the best one. You need the one that fits **where you're going**."))
    sieve = S("sieve", "A filter is a sieve", "Parasites and bacteria stopped at a filter wall while viruses slip through.",
        [rect("w1", 150, 20, 22, 62, 'sky', 4), rect("w2", 150, 94, 22, 62, 'sky', 4), rect("w3", 150, 168, 22, 62, 'sky', 4), ball("p1", 106, 88, 17, 'amber'), ball("p2", 110, 164, 17, 'amber'), dots("b", 9, [30, 40, 60, 170], 'coral', 7, 9), dots("v", 12, [20, 30, 110, 190], 'lav', 2.5, 12), dots("v2", 0, [186, 40, 130, 170], 'lav', 3, 16), t("n", 250, 120, "Clean side")],
        F("A backpacking **filter** has holes so small that parasites and bacteria get stuck. It works at once, and the water tastes good."),
        F("**Viruses** are smaller than the holes. They slip through.", {"v2": {"n": 16}, "n": {"text": "Viruses get through", "y": 238, "x": 244}}),
        F("In the backcountry of the US, viruses are rarely the problem, and a filter does the job. Where many people live upstream, add a second step."))
    chem = S("chem", "Tablets take time", "Three clocks and three kinds of germs, with ticks for what chlorine dioxide and bleach can kill.",
        [t("h1", 178, 50, "Bleach, iodine", None, 13), t("h2", 286, 50, "Chlorine dioxide", None, 13), t("r1", 60, 98, "Viruses", 'lav'), t("r2", 60, 146, "Bacteria", 'coral'), t("r3", 60, 194, "Parasites", 'amber'), tick("a1", 178, 94, .9), tick("a2", 178, 142, .9), cross("a3", 178, 190, 9), tick("b1", 286, 94, .9, o=0), tick("b2", 286, 142, .9, o=0), t("b3", 286, 196, "Mostly, in hours", 'amber', 13, o=0)],
        F("**Bleach and iodine** kill viruses and bacteria, but do poorly against parasites, above all one called **Crypto**."),
        F("**Chlorine dioxide** tablets do better. They kill Giardia, and can deal with Crypto if you wait as long as the package says, often **four hours**.", on("b1", "b2", "b3")),
        F("A **UV light** gets all three kinds, but only in **clear** water, and only while its battery lasts.", None, "What about chemicals?", "None of these removes fuel, pesticides, metals or the poison of blue-green algae. Boiling even makes them stronger. If the water has an oily film, smells of chemicals, or is covered in green scum, leave it."))
    c.lesson("treat", "Filter, tablets or light?", 8, "🚰", "After this you can pick the right way to treat water for each trip.", [shop, sieve,
        C("through", "What gets through a normal hiking filter?", ["Viruses", "Giardia", "Bacteria"], "They're smaller than its holes.", ["That's the largest of the three. It gets stuck.", "They get stuck as well, in a filter made for them."], pic=("sieve", 0), after={"v2": {"n": 16}, "n": {"text": "Viruses get through", "y": 238, "x": 244}}),
        chem,
        C("hurry", "You drop in a chlorine dioxide tablet and drink ten minutes later. What's the risk?", ["Parasites are still alive", "The tablet is poisonous", "The water is too warm"], "Read the package. For Crypto it's hours, not minutes.", ["In the right dose it's safe.", "Temperature isn't the problem, though cold water takes longer."]),
        M("match", "Match the method to its weak spot.", [("Filter", "Viruses"), ("Bleach", "Crypto"), ("UV light", "Cloudy water"), ("Boiling", "Takes fuel and time")], "Two methods together cover almost everything."),
        C("algae", "The only pond has green scum on it. Which method makes it safe?", ["None, find other water", "Boiling for ten minutes", "A filter and two tablets"], "Some algae make poisons that survive boiling.", ["That kills germs, but leaves the poison.", "Neither catches the poison reliably."]),
        Z("rule", "Filters miss {{viruses}}. Tablets need {{time}}. UV needs {{clear}} water. Nothing here removes {{chemicals}}.", ["parasites", "salt"], "Know the weak spot."),
        back(C("answer", "A weekend in the mountains of Colorado, far from towns. What do you pack?", ["A filter, and a few tablets as backup", "Only a bottle of bleach", "Nothing, it's snowmelt"], "Fast, tasty, and a second way if it breaks.", ["Parasites are the main worry there.", "Animals live up there, too."], review=False)),
        P(C("freeze", "It's 20 degrees at night. What do you do with your filter?", ["Sleep with it in your sleeping bag", "Leave it filled outside the tent", "Hang it in a tree"], "Ice cracks the tiny tubes, and you can't see it."), True),
        P(C("travel", "You travel where tap water comes from a crowded river. What's safest?", ["Boiling, or a filter plus tablets", "A filter on its own", "Letting it stand overnight"], "Many people upstream means viruses.")),
        P(C("uv", "The river is brown after a storm. You have a UV light. What now?", ["Clear the water first, then use it", "Hold it in twice as long", "Stir faster"], "Germs hide in the shadow of the mud.")),
        P(C("slow", "Your filter is getting slower every day. What does it need?", ["Rinsing backward, as its guide says", "A stronger squeeze", "A bit of soap in the pouch"], "Its holes are full of what it caught. That's good news.")),
        P(C("salt", "You're by the sea with a filter. Can you drink filtered seawater?", ["No, salt goes through", "Yes, if it tastes fine", "Yes, but only a cup"], "Drinking it makes you thirstier.")),
        P(TF("bleach-crypto", "A few drops of bleach reliably kill every parasite.", False, "Crypto shrugs it off. Boil or filter.")),
    ], [("filter-weak", "What does an ordinary hiking filter miss?", "**Viruses.** They're smaller than its holes."),
        ("treat-chem", "Which method removes poison from algae or fuel?", "**None** of them. Find other water.")])

    # ---------------------------------------------------------------- 3
    half = S("half", "Half a bottle and a long way back", "A half-full bottle and a trail through dry land.",
        [ball("sn", 288, 46, 24, 'amber'), rect("gr", 0, 206, 340, 50, 'sand', 4), rectc("bt", 90, 146, 50, 110, 'slate', 14, o=.5), rect("wt", 70, 150, 40, 48, 'mint', 8), t("n", 200, 120, "Half a quart, 5 miles")],
        F("It's 90 degrees. You have half a quart left and five miles to go. Your mouth is dry."),
        F("Sip slowly and save the rest? Drink it now? People have been found dead with water still in their bottles.", {"n": {"text": "Sip or drink?"}}))
    sweat = S("sweat", "Ration your sweat, not your water", "Two paths: walking at noon loses a quart an hour, resting in shade loses much less.",
        [person("a", 90, 196, 1.2, 'coral'), dots("s1", 14, [56, 90, 70, 100], 'mint', 5, 14), t("la", 90, 222, "Walking in the sun", None, 14), t("va", 90, 60, "A quart an hour", 'coral'), rect("sh", 196, 74, 110, 12, 'leaf', 6, o=0), person("b", 250, 196, 1.2, 'sky', 0), dots("s2", 0, [216, 100, 70, 90], 'mint', 5, 4), t("lb", 250, 222, "Resting in the shade", None, 14, o=0), t("vb", 250, 60, "Far less", 'mint', o=0)],
        F("Walking in the heat you can sweat out a **quart an hour**. Sipping can't keep up with that."),
        F("Sit in the shade, and you lose only a fraction. Walk in the **evening** instead, and the same bottle takes you much farther.", mix(on("sh", "bh", "bb", "lb", "vb"), {"s2": {"n": 3}})),
        F("So **drink when you're thirsty**. Water in your body keeps you thinking clearly. Water in the bottle doesn't."),
        F("Slow down, keep your shirt on, breathe through your nose, and don't eat dry, salty food: digesting it takes water.", None, "What about cactus or urine?", "Neither helps. Most cactus juice makes you sick, and urine gives back the salt your body just got rid of. Seawater does the same, only worse."))
    find = S("find", "Where water hides", "A dry valley with green trees at its lowest bend.",
        [blob("hl", [(-20, 260), (-20, 90), (60, 100), (130, 180), (190, 196), (250, 170), (360, 80), (360, 260)], 'sand'), tree("a", 176, 194, .7, 0), tree("b", 204, 196, .6, 0), path("wt", "M158 200Q186 212 214 200Q206 214 186 214T158 200Z", 'mint', o=0), arrow("d", 84, 84, [50, 60], 'mint'), t("n", 200, 60, "Down")],
        F("Water goes **down**. Look at the bottoms of valleys and in the shade of rocks."),
        F("Bright **green** in dry land means roots have found it. So do buzzing insects, and birds flying low at dusk.", mix(on("al", "at", "bl", "bt"), {"n": {"text": "Green in the brown"}})),
        F("In a dry stream bed, dig on the **outside of a bend**, where the last water stood. Treat whatever you find.", mix(on("wt"), {"n": {"text": "Dig at the bend"}})))
    c.lesson("ration", "Half a bottle and five miles to go", 7, "🌵", "After this you know what to do when the water runs low.", [half, sweat,
        C("sip", "Your bottle is half full and you're very thirsty. What do you do?", ["Drink, then rest in the shade", "One tiny sip every hour", "Wait until you feel dizzy"], "Save sweat, not water.", ["You'd dry out with water on your back.", "By then your judgment is gone."], pic=("sweat", 0), after=mix(on("sh", "bh", "bb", "lb", "vb"), {"s2": {"n": 3}})),
        N("lose", "You sweat **{=n} quarts** an hour and walk for {=h} hours. How many quarts do you lose?", "=n*h", "quarts", "{=n} × {=h} = {=n*h}.", {"n": [1, 1.5], "h": [2, 4]}, None, review=False),
        C("when", "It's noon. Five hot miles to go, and nobody is waiting. When do you walk?", ["In the evening, when it's cooler", "Now, to get it over with", "Now, but at a run"], "The same water takes you much farther.", ["You'd need several quarts for that.", "Even more sweat, even less time."]),
        find,
        C("green", "You're looking at dry brown hills. Where do you search for water?", ["At the green line in the valley", "On the highest ridge", "In the middle of the flat sand"], "Plants with leaves have found it.", ["Water leaves the high places first.", "It sinks away or dries there."], pic=("find", 0), after=mix(on("al", "at", "bl", "bt"), {"n": {"text": "Green in the brown"}})),
        Z("rule", "Ration your {{sweat}}, not your water. {{Drink}} when you're thirsty, and walk when it's {{cool}}.", ["food", "hot"], "Water works inside you."),
        back(C("answer", "Half a quart, five miles, 90 degrees. The plan?", ["Shade now, walk in the evening", "Sip and walk through the noon heat", "Leave the bottle for the way back"], "And the next time: carry more, and turn around when half is gone.", ["That's the one that kills people.", "You're on the way back."], review=False)),
        P(C("plan", "About how much water do you pack for a hot day hike?", ["About a quart for every two hours or less", "One small bottle for the whole day", "None, if there's a creek on the map"], "Half a quart an hour is a usual start, more in heat. Creeks on maps can be dry."), True),
        P(C("shirt", "Why keep your shirt on in the hot sun?", ["It slows down how fast sweat is lost", "It hides you from the insects", "It makes you sweat more"], "Loose and light. That's how desert peoples dress.")),
        P(C("cactus", "In films they cut open a cactus and drink. Good idea?", ["No, most make you vomit", "Yes, they're full of clean water", "Yes, if you boil it"], "Vomiting costs you more water than you got.")),
        P(C("dizzy", "Dark urine, headache, dizzy when you stand. What is it?", ["You're short of water", "You've had too much", "You need more sun"], "Rest in the shade and drink.")),
        P(C("turn-half", "On a hike without water on the way, when do you turn around?", ["Before half your water is gone", "When the bottle is empty", "When you see the top"], "The way back is as long and often hotter.")),
        P(TF("urine", "Drinking your urine helps when there's nothing else.", False, "It puts the salt right back into you.")),
    ], [("ration-sweat", "Water is running low in the heat. What do you save?", "**Your sweat**: shade now, walk when it's cool. Drink when you're thirsty."),
        ("find-water", "Where do you look for water in dry land?", "**Down**, and where it's **green**.")])

    # ---------------------------------------------------------------- 4
    carrot = S("carrot", "It smells like a carrot. It looks like a carrot.", "Two nearly identical white-flowered plants.",
        [[line("s" + k, "M%d 220V110M%d 150L%d 124M%d 160L%d 134" % (x, x, x - 26, x, x + 26), 'leaf', 5) for k, x in (("a", 96), ("b", 244))], [dots("f" + k, 18, [x - 40, 74, 80, 44], 'white', 5, 18) for k, x in (("a", 96), ("b", 244))], t("la", 96, 244, "?"), t("lb", 244, 244, "?"), t("n", 170, 40, "Which one is dinner?")],
        F("Lacy leaves, a flat white bunch of flowers. One is wild carrot. The other killed Socrates."),
        F("Poison **hemlock** and wild carrot can grow side by side. A few bites of the wrong one can stop your breathing.", {"la": {"text": "Wild carrot"}, "lb": {"text": "Hemlock"}}))
    myths = S("myths", "Four rules that kill", "Four sayings about safe wild food, crossed out one by one.",
        [[line("r%d" % n, "M50 %dH290" % (45 + n * 52), 'deep', 40) for n in range(4)], [t("t%d" % n, 156, 50 + n * 52, s, None, 14) for n, s in enumerate(("“Animals eat it, so I can”", "“Poison tastes bitter”", "“Cooking makes it safe”", "“Try a little and wait”"))], [cross("x%d" % n, 288, 45 + n * 52, 9, o=0) for n in range(4)]],
        F("**Animals** eat things that would kill you. Squirrels eat mushrooms that kill people.", on("x0")),
        F("**Taste** tells you nothing. People who survived death caps said that they were delicious.", on("x1")),
        F("**Cooking** doesn't destroy those poisons.", on("x2")),
        F("**Trying a little** isn't a test. Death caps make you ill after 6 to 12 hours, then you feel better, and then your liver fails.", on("x3"), "What about the “universal edibility test”?", "It's an old army method: touch it, taste it, wait hours, eat a little more. Some plants and mushrooms are deadly in the amount it has you swallow, and it takes a whole day per plant. You can last weeks without food. Don't gamble."))
    c.lesson("wild-food", "It smells like a carrot", 7, "🌿", "After this you know why “a little taste” is the wrong test.", [carrot, myths,
        C("deer", "You watch a deer eat red berries. Can you eat them?", ["No, animals can eat things you can't", "Yes, deer are mammals like us", "Yes, if the deer looks fine later"], "Their gut handles poisons that ours can't.", ["Their stomachs work very differently.", "It will be fine. You might not."], pic=("myths", 0), after=on("x0")),
        C("sure", "You're about 95% sure it's a wild onion. What do you do?", ["Leave it", "Eat only half of it", "Cook it well, then eat it"], "Death camas looks like a wild onion, too. 95% means one in twenty goes wrong.", ["Half can be enough.", "Heat doesn't help against it."]),
        C("why-not", "You're lost, without food, for one or two days. Why not eat plants?", ["Hunger can't kill you in that time, plants can", "Plants never have any energy in them", "Rangers might fine you for picking them"], "Food is weeks away on the list.", ["Some do. That's not worth the risk here.", "That's the least of your worries."]),
        O("ate", "Someone ate an unknown mushroom an hour ago and feels fine. What do you do, in order?", ["Stop everyone from eating more", "Call Poison Control, 1-800-222-1222", "Keep a piece of it to show", "Go to the hospital if they tell you to"], "Don't wait for symptoms. With death caps they come too late."),
        Z("rule", "Only eat what you can name with {{100}}% certainty. {{Taste}}, {{cooking}} and watching animals prove nothing.", ["90", "Books"], "When in doubt, leave it out."),
        back(C("answer", "It smells like a carrot. Is that enough?", ["No, not for anything you'd swallow", "Yes, hemlock has no smell", "Yes, if the root is orange"], "Smell is one clue of many. Learn it from someone local, in person.", ["It has one, and people have mistaken it.", "Wild carrot's root is white."], review=False)),
        P(C("app", "A phone app says “edible, 92%”. Do you eat it?", ["No, apps get it wrong too often", "Yes, over 90% is very good", "Yes, if two apps agree"], "In one study, apps recognized poisonous plants far too rarely."), True),
        P(C("learn", "How do people learn to forage safely?", ["With an expert, a few plants at a time", "By tasting many different ones", "From one good photo online"], "Start with one plant nobody can confuse where you live.")),
        P(C("better", "Someone was very sick from mushrooms last night and feels fine this morning. What now?", ["Hospital, the worst may still be coming", "Good, it's over, let them rest", "Give them a big breakfast"], "Feeling better on day two is typical of the deadliest ones.")),
        P(C("berry", "“White berries are bad, blue ones are good.” Would you trust it?", ["No, there are exceptions to every such rule", "Yes, colors are a warning from nature", "Yes, but only for the blue ones"], "Color rules help until the one time they don't.")),
        P(C("fuel", "You have two candy bars and you're cold. What do you do?", ["Eat one now, for heat", "Trade them for berries", "Save both for next week"], "Known food, eaten early, keeps you warm.")),
        P(TF("cooked", "Boiling a poisonous mushroom makes it safe.", False, "The poison of the death cap survives cooking.")),
    ], [("wild-rule", "When can you eat a wild plant or mushroom?", "Only if you know it with **100% certainty**."),
        ("poison-line", "What's the number of Poison Control in the US?", "**1-800-222-1222**, day and night. Don't wait for symptoms.")])

    # ---------------------------------------------------------------- 5
    snack = S("snack", "A granola bar in the tent", "A tent at night with a large animal shape nearby.",
        [rect("gr", 0, 212, 340, 40, 'leaf', 4), poly("tn", [(40, 212), (110, 110), (180, 212)], 'amber'), ball("mo", 294, 44, 18, 'white'), path("br", sp([(224, 206), (222, 168), (246, 150), (282, 150), (312, 166), (316, 208), (298, 210), (290, 190), (256, 190), (248, 210)]), 'slate'), ball("bh", 224, 152, 17, 'slate'), ball("be", 216, 138, 6, 'slate'), t("n", 130, 60, "Sniff, sniff")],
        F("Half a granola bar and some toothpaste are in your pack, at your feet. It's only a snack."),
        F("A bear can smell it from more than a mile away. And it won't open the zipper. What should you have done?", {"n": {"text": "A mile away"}}))
    space = S("space", "Sleep here, cook there", "A triangle with the tent at one corner, the kitchen at another and the food at the third, each about 100 yards apart.",
        [line("tr", "M170 62L66 200H274Z", 'slate', 3), poly("tn", [(146, 66), (170, 30), (194, 66)], 'amber'), t("a", 238, 50, "Sleep"), flame("fi", 66, 190, .7, o=0), t("b", 66, 240, "Cook", 'amber', o=0), rectc("cn", 274, 192, 36, 42, 'slate', 10, o=0), t("d", 274, 240, "Store", 'mint', o=0), t("y", 170, 222, "100 yards", None, 14, o=0)],
        F("Bears come for **smells**. So nothing that smells belongs where you sleep: food, trash, toothpaste, sunscreen."),
        F("Cook and eat about **100 yards** away, downwind. That's a football field.", on("fi", "b")),
        F("Store everything with a smell another 100 yards from the tent, in a **bear canister**, a locker, or hung properly where that's allowed.", on("cn", "d", "y"), "Why does it matter so much?", "A bear that finds food near people once will come back, and gets bolder each time. In the end it's usually the bear that's killed. “A fed bear is a dead bear.”"))
    meet = S("meet", "If you meet one", "A person standing tall with raised arms, facing a bear at a distance.",
        [rect("gr", 0, 212, 340, 40, 'leaf', 4), person("p", 70, 214, 1.2), line("ar", "M56 156L34 118M84 156L106 118", 'sky', 9), path("br", sp([(224, 208), (222, 170), (246, 152), (282, 152), (312, 168), (316, 210), (298, 212), (290, 192), (256, 192), (248, 212)]), 'sand'), ball("bh", 224, 154, 17, 'sand'), ball("be", 216, 140, 6, 'sand'), t("n", 176, 50, "Don't run")],
        F("**Don't run**, and don't climb a tree. Bears do both better than you. Talk calmly, stand tall, and back away slowly."),
        F("If a **black bear** attacks: **fight back**, with everything, at the face.", {"n": {"text": "Black bear: fight back"}}),
        F("If a **grizzly** attacks: **play dead**. Flat on your stomach, hands behind your neck, pack on, legs apart. If it goes on and on, fight.", {"n": {"text": "Grizzly: play dead"}}),
        F("**Bear spray** stops most charges. Carry it on your belt, not in your pack. And anything that comes into your **tent** at night: always fight.", {"n": {"text": "In your tent: fight"}}))
    c.lesson("bears", "A granola bar in the tent", 8, "🐻", "After this you can keep a camp that bears don't visit.", [snack, space,
        C("paste", "Which of these can stay in the tent?", ["A flashlight", "Toothpaste", "An empty snack wrapper"], "If it smells, it goes in the canister.", ["Mint smells like candy to a bear.", "Empty for you, interesting for a bear."], pic=("space", 0)),
        N("yards", "Tent, kitchen, and food store are each 100 yards apart. How many yards do you walk from tent to kitchen to store and back?", 300, "yards", "Three sides of 100.", None, [(200, "Don't forget the way back to the tent.")], review=False),
        meet,
        C("run", "A bear is standing 50 yards away and looks at you. What do you do?", ["Talk calmly and back away slowly", "Run to the nearest tree", "Shout, and throw a stick at it"], "Most bears just want to know what you are.", ["Running makes you look like prey, and bears can run 30 miles an hour.", "There's no need to start a fight."]),
        M("which", "Match the attack to what you do.", [("Black bear attacks", "Fight back"), ("Grizzly attacks", "Play dead"), ("Any bear in your tent", "Fight hard")], "A grizzly mostly defends. A black bear that attacks, or a bear in your tent, may be after food."),
        Z("rule", "Cook and store food {{100}} yards from your tent. Never {{run}}. Black bear: {{fight}}. Grizzly: play {{dead}}.", ["10", "talk"], "The first part means you'll rarely need the rest."),
        back(C("answer", "Half a granola bar in the pack. What now?", ["Get up and put it in the canister", "Eat it quickly in the tent", "Zip the pack closed"], "It's cold outside, and it's worth it.", ["The crumbs and your hands still smell.", "Plastic and zippers don't stop a smell."], review=False)),
        P(C("cub", "You see a cute bear cub by the trail. What does it mean?", ["Its mother is close, leave the way you came", "It's lost, stay with it until help comes", "It's safe, since cubs are small"], "Getting between them is the most dangerous place there is."), True),
        P(C("noise", "How do you avoid surprising a bear?", ["Talk and clap where you can't see far", "Walk silently in single file", "Hike at dawn, alone"], "Bears move off when they hear you.")),
        P(C("spray", "Where does your bear spray belong?", ["On your belt, ready in seconds", "At the bottom of your pack", "On your clothes, like bug spray"], "It's for the bear's face, at about 30 feet. Never spray it on yourself or your tent.")),
        P(C("park", "You're planning a trip to a park with bears. What do you check first?", ["The park's rules for storing food", "Which bears are the friendliest", "Whether bears sleep at night"], "Many parks require canisters and don't allow hanging.")),
        P(C("dishes", "Where do you pour your dishwater?", ["Far from camp, scattered, and 200 feet from water", "Right behind the tent", "Into the creek"], "It smells like dinner.")),
        P(TF("small", "Mice and raccoons are a reason for a canister, too.", True, "They chew through packs far more often than bears do.")),
    ], [("bear-food", "How far from the tent do you keep food?", "About **100 yards**, with everything else that smells."),
        ("bear-attack", "Black bear or grizzly attacks: what do you do?", "Black: **fight back**. Grizzly: **play dead**. In your tent: always fight.")])

    # ---------------------------------------------------------------- 6
    lake = S("lake", "Day two at the lake", "A lake with a tent, a pot and a pack.",
        [path("lk", "M-10 180Q80 164 170 176T350 170V260H-10Z", 'mint'), poly("tn", [(210, 168), (256, 104), (302, 166)], 'amber'), rectc("pt", 80, 146, 54, 38, 'slate', 8), path("gs", "M214 180Q280 186 350 174V204Q280 214 222 200Z", 'leaf', o=0), t("n", 150, 60, "8,000 feet, one pot, no filter")],
        F("The filter froze last night. You're at 8,000 feet with a pot, a stove and a hungry group."),
        F("The lake is clear on this side. Around the corner, a green skin floats on it.", {"gs": {"o": 1}, "n": {"text": "Drink from here?"}}))
    c.lesson("water-mix", "Day two at the lake", 6, "🫗", "A mixed review of water and food, told as one day.", [lake,
        C("frozen", "Why not just use the filter after it has thawed?", ["Ice may have cracked it inside", "It now tastes of plastic", "It only works when it's cold"], "You can't see the crack. Germs find it.", ["Taste isn't the danger.", "It works at any temperature over freezing."], variants=[{"prompt": "A hiking filter froze solid overnight. Why don't you trust it after it thaws?"}]),
        N("boil", "You boil lake water at 8,000 feet. For how many minutes?", 3, "minutes", "Over 6,500 feet it's 3 minutes.", None, [(1, "That's for lower down. Water boils cooler up here.")]),
        C("scum", "Could you boil the water from the green side as well?", ["No, some algae poisons survive it", "Yes, for ten minutes", "Yes, after a cloth"], "Take water far from the scum, or from the stream that feeds the lake.", ["Boiling can even concentrate them.", "Poison goes through cloth."], pic=("lake", 1), review=False),
        O("camp", "Evening. Put it in order.", ["Cook 100 yards from the tent", "Eat, and wash up away from the lake", "Put all food and toothpaste in the canister", "Store it 100 yards from the tent", "Check the tent for wrappers"], "Smells stay out of the bedroom."),
        Z("rule", "Clear isn't {{clean}}, algae means {{leave}}, and only {{certain}} plants are food.", ["boil", "green"], "Three quick rules."),
        P(C("onion", "Someone brings a handful of “wild onions” for the soup. Nobody knows them well. What do you say?", ["Leave them out", "Boil them for longer", "Everyone tries one"], "Death camas looks almost the same.")),
        P(C("heat", "Tomorrow will be hot, with no water for eight miles. When do you start?", ["At dawn", "At noon", "After lunch"], "Sweat is what you save.")),
        P(C("bear", "At dusk a black bear sniffs around the kitchen, 80 yards off. What do you do?", ["Stand together, make noise, give it a way out", "Run for the tent and zip it up", "Throw it some bread to calm it"], "Never feed it, never corner it, never run.")),
        P(C("tab", "You find some chlorine dioxide tablets. When can you drink?", ["After the time on the package", "As soon as they've dissolved", "When the taste is gone"], "For Crypto it's hours.")),
        P(C("thirst", "A friend saves water “for later” and has a headache. What do you say?", ["Drink now, and rest in the shade", "Good, that's how it lasts", "Take one sip an hour"], "It only works inside the body.")),
        P(TF("rinse", "If you boil your drinking water, you can brush your teeth with lake water.", False, "You swallow enough of it to get sick.")),
    ], [("altitude-boil", "Why boil water longer high up?", "It boils at a **lower temperature** there, so it needs **3 minutes**.")])
