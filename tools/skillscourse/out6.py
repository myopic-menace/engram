"""Bushcraft and survival, unit 6: First aid far from help."""
from kit import *


def build(c):
    c.unit("aid", "First aid far from help", "Bleeding, ankles, burns, bites, and a heart that has stopped.")

    # ---------------------------------------------------------------- 1
    axe = S("axe", "The ax glanced off", "A leg with a deep, bleeding cut.",
        [rectc("lg", 170, 130, 280, 60, 'sand', 28), path("ct", "M196 104Q210 116 206 134Q196 124 196 104Z", 'coral'), dots("bl", 14, [186, 150, 60, 60], 'coral', 6, 14), t("n", 170, 60, "It won't stop", 'coral', 17)],
        F("The ax hit a knot and slid into a lower leg. Blood is pumping out and soaking the pants. The road is an hour away."),
        F("Someone can bleed to death in **five minutes** or less. An ambulance isn't coming that fast. You are the help.", {"n": {"text": "Five minutes"}}))
    press = S("press", "Press, and don't peek", "Hands pressing cloth onto the wound, then gauze packed into it.",
        [rectc("lg", 170, 150, 280, 60, 'sand', 28), path("ct", "M170 124Q186 138 180 158Q168 144 170 124Z", 'coral'), dots("bl", 10, [150, 176, 60, 40], 'coral', 6, 14), rectc("cl", 176, 136, 74, 26, 'white', 8, o=0), rectc("h1", 160, 112, 62, 24, 'lav', 12, o=0), rectc("h2", 188, 92, 62, 24, 'lav', 12, o=0), arrow("a", 176, 30, [0, 44], 'amber', o=0), t("n", 74, 60, "Call 911", None, 16)],
        F("Have someone call **911**. Put on gloves if you have them. Find where the blood is coming from."),
        F("Press a cloth on it with **both hands**, arms straight, your whole weight. Keep pressing. Don't lift it to look.", mix(on("cl", "h1", "h2", "a"), {"bl": {"n": 3}, "n": {"text": "Hard, both hands"}})),
        F("Is it deep? **Pack** gauze or clean cloth right into the wound until it's full, and then press again.", {"bl": {"n": 0}, "n": {"text": "Pack it, press"}}))
    tq = S("tq", "Still pumping? A tourniquet", "A tourniquet on the leg, two to three inches closer to the body than the wound.",
        [rectc("lg", 170, 150, 280, 60, 'sand', 28), path("ct", "M210 124Q226 138 220 158Q208 144 210 124Z", 'coral'), dots("bl", 12, [190, 178, 60, 40], 'coral', 6, 14), t("bd", 46, 208, "Body side", None, 13), rectc("tq", 140, 150, 26, 76, 'ink', 6, o=0), rectc("tr", 140, 104, 60, 9, 'white', 4, o=0), line("ds", "M156 96H212", 'mint', 3, o=0), t("dt", 248, 100, "2 to 3 in", 'mint', 14, o=0), t("n", 170, 44, "Arm or leg only")],
        F("On an **arm or leg**, when pressing isn't enough or the blood is spurting: use a **tourniquet**."),
        F("Put it **2 to 3 inches** from the wound, on the side toward the body, never on a knee or elbow.", mix(on("tq", "ds", "dt"), {"n": {"text": "Between wound and body"}})),
        F("Pull it tight and turn the rod **until the bleeding stops**. It will hurt badly. That's normal.", mix(on("tr"), {"bl": {"n": 0}, "n": {"text": "Turn until it stops"}})),
        F("Write down the **time**. Don't loosen it. That's a doctor's job.", {"n": {"text": "On at 3:40"}}, "Will they lose the leg?", "Very unlikely if they reach a hospital within a couple of hours, and people have kept limbs after longer. Bleeding to death takes minutes. A real tourniquet is best: thin cords and belts often don't get tight enough. Free Stop the Bleed classes let you practice."))
    c.lesson("bleeding", "The ax glanced off", 8, "🩸", "After this you can stop a bleed that would kill in minutes.", [axe, press,
        C("peek", "You've been pressing for a minute. Do you lift the cloth to check?", ["No, keep pressing", "Yes, every minute", "Yes, to put on a fresh one"], "Lifting it tears away the clot. If it soaks through, add more on top.", ["Each look starts the bleeding again.", "Add it on top of the old one."], pic=("press", 1)),
        tq,
        C("place", "The wound is just under the knee. Where does the tourniquet go?", ["On the thigh, over the knee", "Right on the knee", "Under the wound, by the ankle"], "On a joint, the bone shields the artery.", ["It can't press the artery shut there.", "The blood comes from the body's side."]),
        C("loosen", "It has been on for 20 minutes. Do you loosen it to let some blood through?", ["No, leave it for the hospital", "Yes, for a minute", "Yes, if the foot is cold"], "Old books said so. It costs blood and can bring on shock.", ["That's the old advice, and it was wrong.", "A cold foot is expected."]),
        O("steps", "The blood is spurting from an arm. Put it in order.", ["Call 911 or send someone", "Press hard with both hands", "Tourniquet 2 to 3 inches from the wound", "Turn the rod until it stops", "Write down the time"], "Pressing starts at once, while others get things ready."),
        Z("rule", "{{Press}} hard, {{pack}} deep wounds, and for an arm or leg use a tourniquet {{2}} to 3 inches from the wound, and note the {{time}}.", ["Wash", "10"], "Don't stop until help takes over."),
        back(C("answer", "Help is an hour away. Can you wait for it?", ["No, start pressing now", "Yes, if the leg is raised", "Yes, bleeding stops by itself"], "Minutes decide this one.", ["Raising it doesn't stop an artery.", "Small cuts do. This isn't one."], review=False)),
        P(C("neck", "The bleeding is in the groin or the shoulder. A tourniquet doesn't fit. What do you do?", ["Pack the wound and press hard", "Put it on as close as you can", "Wait for the ambulance"], "Cloth right down into it, and your weight on top."), True),
        P(C("object", "A branch is sticking out of the leg. Pull it out?", ["No, leave it and press around it", "Yes, and then press on the hole", "Yes, if it comes out easily"], "It may be the plug that's holding back the blood.")),
        P(C("shock", "They're pale, cold and dizzy, but the bleeding has stopped. What now?", ["Lay them down and keep them warm", "Give them coffee and a snack", "Make them walk around a bit"], "That's shock. Cold makes blood clot badly.")),
        P(C("small", "A small cut, hardly bleeding. What does it need?", ["Clean water, then a bandage", "A tourniquet, to be safe", "Mud, to seal it"], "Rinse it for several minutes. Dirt is the danger there.")),
        P(C("nose", "A nosebleed. How do you hold your head?", ["Forward, and pinch the soft part", "Back, so it runs down", "Between the knees"], "Ten minutes without letting go.")),
        P(TF("belt", "A thin shoelace makes a good tourniquet.", False, "It cuts in and doesn't close the artery. It has to be wide, with a rod to twist.")),
    ], [("bleed-first", "Someone is bleeding heavily. What do you do first?", "**Press hard** with both hands, and don't lift to look. Have someone call 911."),
        ("tq-where", "Where does a tourniquet go?", "**2 to 3 inches** from the wound, toward the body, never on a joint. Note the time.")])

    # ---------------------------------------------------------------- 2
    pop = S("pop", "Something popped", "A foot with a swollen ankle.",
        [rectc("lg", 130, 100, 56, 150, 'sand', 24), path("ft", "M104 160H200Q262 168 262 196Q262 210 240 210H116Q100 208 102 186Z", 'sand'), ball("sw", 158, 164, 0, 'coral', o=0), t("n", 246, 80, "Four miles to go")],
        F("A loose stone, a twist, a pop. The ankle swells up like an egg. The car is four miles away."),
        F("Sprain or break? You have no X-ray. But two simple questions tell you a lot.", mix(on("sw"), {"sw": {"r": 26}, "n": {"text": "Sprain or break?"}})))
    test = S("test", "Four steps and a finger", "The same foot with the bony bumps marked.",
        [rectc("lg", 130, 100, 56, 150, 'sand', 24), path("ft", "M104 160H200Q262 168 262 196Q262 210 240 210H116Q100 208 102 186Z", 'sand'), t("n", 252, 60, "1. Four steps?", 'mint'), ring("r1", 132, 158, 17, 'coral', 4, o=0), ring("r2", 196, 190, 15, 'coral', 4, o=0)],
        F("**Can they take four steps**, limping allowed? Right after it happened, and now?"),
        F("**Does the bone hurt** when you press it? On the bumps at both sides of the ankle, or in the middle of the foot's edges?", mix(on("r1", "r2"), {"n": {"text": "2. Does the bone hurt?"}})),
        F("Four steps and no pain on the bone: very likely a **sprain**. Otherwise, treat it as **broken** until it's been X-rayed.", {"n": {"text": "Any doubt: broken"}}, "Where does that come from?", "Doctors use these questions, the Ottawa ankle rules, to decide who needs an X-ray. They miss very few breaks. A bent shape, a numb or blue foot, or bone you can see needs no test: get help."))
    splint = S("splint", "Keep it from moving", "The ankle wrapped with padding and stiff sticks on both sides.",
        [rectc("lg", 130, 100, 56, 150, 'sand', 24), path("ft", "M104 160H200Q262 168 262 196Q262 210 240 210H116Q100 208 102 186Z", 'sand'), rectc("pd", 134, 142, 84, 100, 'lav', 24, o=0), rectc("s1", 92, 124, 12, 150, 'slate', 5, o=0), rectc("s2", 178, 124, 12, 150, 'slate', 5, o=0), line("t1", "M88 70H184", 'amber', 8, o=0), line("t2", "M88 116H184", 'amber', 8, o=0), line("t3", "M88 176H184", 'amber', 8, o=0), t("n", 258, 70, "Support it")],
        F("**Sprain:** leave the boot on for support if you must walk. Otherwise rest it, cool it, wrap it firmly, put it up."),
        F("**Maybe broken:** pad it with a jacket and tie something **stiff** on both sides. Hold the joints on both sides of the break still.", mix(on("pd", "s1", "s2", "t1", "t2", "t3"), {"n": {"text": "Pad and splint"}})),
        F("Then check the **toes**: warm, pink, and can they feel your touch? If not, loosen it. Don't try to straighten the leg.", {"n": {"text": "Toes warm?"}}))
    c.lesson("ankle", "Something popped, four miles from the car", 7, "🦶", "After this you can judge an ankle and support it for the way out.", [pop, test,
        C("steps4", "They can't take four steps, and it hurts on the bony bump. What do you assume?", ["It's broken", "It's a light sprain", "It's a cramp"], "Until an X-ray says otherwise.", ["With a sprain, most people can hobble four steps.", "Cramps are in the muscle, not on the bone."], pic=("test", 0), after=on("r1", "r2")),
        splint,
        C("toes", "You've put on a splint. Ten minutes later the toes are cold and tingling. What do you do?", ["Loosen the wrap", "Tighten the wrap", "Put on a warm sock"], "Too tight cuts off the blood. Check every quarter hour.", ["Even less blood would get through.", "It hides the problem."]),
        C("bent", "The leg is bent where there's no joint. What do you do?", ["Splint it the way it is, call for help", "Pull it straight, then splint it", "Let them try to stand on it"], "Moving it can cut nerves and blood vessels.", ["Leave that to people with training.", "That makes a bad break worse."]),
        O("steps", "Maybe broken. Put your help in order.", ["Stop, and sit them down", "Look: shape, color, bleeding", "Check whether the toes feel your touch", "Pad it and splint it", "Check the toes again"], "Before and after, or you won't know what changed."),
        Z("rule", "{{Four}} steps and no pain on the {{bone}}: probably a sprain. If in doubt, {{splint}} it and check the {{toes}}.", ["Ten", "walk"], "Two questions, one splint."),
        back(C("answer", "Four miles to the car. It's a mild sprain. How do they get out?", ["Boot on, poles, slowly, no pack", "Boot off, and barefoot", "Quickly, before it swells"], "The others carry the pack.", ["The boot is their best support, and it may not go back on.", "Hurry is how the first one happened."], review=False)),
        P(C("boot", "Why not take the boot off just to look, if they have to walk out?", ["It may not go back on", "It gets dirty inside", "It's bad for the boot"], "Swelling fills it. If you suspect a break or numb toes, you do need to look."), True),
        P(C("what-splint", "What makes a decent splint in the woods?", ["A rolled sleeping pad or straight sticks", "Two thin green twigs", "A wet T-shirt"], "Stiff, long enough, and padded.")),
        P(C("ice", "How do you cool a sprain at a creek?", ["Wet cloth, 15 to 20 minutes at a time", "Snow right on the skin for an hour", "Foot in the ice water until it's numb"], "Never put ice or snow straight on the skin.")),
        P(C("arm", "It's a wrist this time. What's the easiest support?", ["A sling from a jacket or scarf", "Letting it hang down", "Holding it over the head"], "Tuck the hand into a buttoned shirt if you've nothing else.")),
        P(C("head", "They also hit their head, and now they vomit and seem confused. What changes?", ["It's an emergency now", "Nothing, look after the ankle first", "They should lie down and sleep"], "Head injuries that get worse can't wait.")),
        P(TF("walk-off", "The best cure for a twisted ankle is to walk it off.", False, "Not with pain on the bone. You could turn a crack into a break.")),
    ], [("ankle-test", "Which two questions tell a sprain from a break?", "**Can they take four steps?** Does the **bone** hurt when pressed?"),
        ("splint-check", "What do you check after splinting?", "**Toes or fingers:** warm, pink, and can they feel?")])

    # ---------------------------------------------------------------- 3
    pan = S("panhandle", "The pot tipped over", "A hand with a red burn beside a pot.",
        [rectc("ar", 96, 170, 200, 56, 'sand', 26), rectc("hd", 214, 168, 66, 66, 'sand', 26), blob("bn", [(150, 156), (190, 146), (230, 158), (224, 184), (180, 190), (150, 178)], 'coral'), rectc("pt", 276, 80, 70, 46, 'slate', 10, rot=38), t("n", 120, 60, "Boiling water on a hand")],
        F("Boiling water over the back of a hand. It's red, it stings, and someone runs up with butter."),
        F("Someone else says ice, and a third says toothpaste. They're all wrong, and the clock is running.", {"n": {"text": "Butter? Ice?"}}))
    cool = S("coolwater", "Cool, running, long", "Water running over the burned hand with a clock.",
        [rectc("ar", 96, 170, 200, 56, 'sand', 26), rectc("hd", 214, 168, 66, 66, 'sand', 26), blob("bn", [(150, 156), (190, 146), (230, 158), (224, 184), (180, 190), (150, 178)], 'coral'), flow("w1", 180, 60, [0, 84], 'mint'), flow("w2", 206, 60, [0, 84], 'mint'), t("n", 170, 40, "At least 10 minutes", 'mint', 17), rectc("cv", 190, 168, 100, 60, 'white', 14, o=0)],
        F("The skin goes on cooking after the pot is gone. **Cool running water** stops it. At least **10 minutes**, 20 is better."),
        F("**Not ice**: it freezes skin that's already hurt. **Not butter**: it keeps the heat in and the dirt.", {"n": {"text": "No ice, no butter"}}),
        F("Take off **rings** before it swells. Then cover it loosely with something clean that doesn't stick. Leave **blisters** closed.", mix(on("cv"), off("w1", "w2"), {"n": {"text": "Clean, loose cover"}})),
        F("Get help for burns that are white or black, bigger than **3 inches**, or on the face, hands, feet, joints or groin.", {"n": {"text": "Hand: have it seen"}}))
    blister = S("blister", "The other kind of blister", "A heel with a hot spot and a ring of padding around it.",
        [blob("hl", [(60, 60), (150, 50), (190, 120), (240, 180), (200, 224), (100, 220), (64, 150)], 'sand'), ball("sp", 156, 168, 17, 'coral'), ring("rg", 156, 168, 28, 'lav', 13, o=0), t("n", 262, 80, "A warm spot", 'coral')],
        F("On the trail most blisters come from **rubbing**. First you feel a warm spot on the heel. That's the moment to stop."),
        F("Dry it, and put tape or a **ring of padding** around it, so that nothing touches it. Change into dry socks.", mix(on("rg"), {"n": {"text": "A ring around it"}})),
        F("Is there a blister already? Leave it closed if you can. If it opens, wash it and cover it, and watch for spreading **redness**.", {"n": {"text": "Keep it closed"}}))
    c.lesson("burns", "Butter, ice or toothpaste?", 7, "🍳", "After this you can treat a burn and stop a blister before it starts.", [pan, cool,
        C("what", "Boiling water on a hand. What goes on it?", ["Cool running water", "Ice from the cooler", "Butter or an oily cream"], "Right away, for 10 minutes or longer.", ["Too cold. It does more damage.", "It seals in the heat."], pic=("panhandle", 1)),
        C("pop-b", "A blister has formed on the burn. Do you open it?", ["No, it protects the skin", "Yes, to let out the heat", "Yes, with a clean needle"], "Skin is the best bandage there is.", ["The heat is long gone. Germs get in instead.", "Even clean, you're opening a door."]),
        C("ring-b", "Why do the rings come off first?", ["The fingers will swell", "Metal gets hot in water", "They could get lost"], "In half an hour they might have to be cut off.", ["Not in cool water.", "That's the smallest problem here."], review=False),
        blister,
        C("warm-spot", "Two miles in, your heel feels warm. The others want to go on. What do you do?", ["Stop and tape it now", "Tape it at the camp tonight", "Loosen the laces and go on"], "Two minutes now, or two days of limping.", ["By tonight it's a blister.", "A loose shoe rubs more."], pic=("blister", 0), after=on("rg")),
        O("steps", "Treat a burn. Put it in order.", ["Get away from the heat", "Take off rings and watches", "Cool water for 10 minutes or more", "Cover it loosely with something clean", "Decide whether a doctor should see it"], "The water starts as soon as possible, even while you pull off the ring."),
        Z("rule", "Cool {{running}} water for {{10}} minutes or more. No {{ice}}, no {{butter}}, and leave blisters {{closed}}.", ["2", "open"], "Water first, everything else later."),
        P(C("size", "Which burn needs a doctor?", ["A palm-sized one on the hand", "A red dot on the forearm", "Mild sunburn on the shoulders"], "Bigger than 3 inches, or on hands, face, feet, joints or groin."), True),
        P(C("clothes", "Someone's sleeve is on fire. What do they do?", ["Stop, drop and roll", "Run to the lake", "Wave the arm to put it out"], "Running fans the flames.")),
        P(C("stuck", "Cloth is stuck to a deep burn. Pull it off?", ["No, cool it and leave it", "Yes, quickly", "Yes, after wetting it"], "Cut around it. The hospital does the rest.")),
        P(C("no-tap", "There's no tap in the woods. How do you cool a burn?", ["Creek or bottle water, poured slowly", "Snow pressed onto it", "Mud from the bank"], "If you have only a little, use wet cloths and keep changing them. Creek water isn't sterile, so rinse with clean water at the end.")),
        P(C("sock", "What prevents blisters best?", ["Boots that fit, and dry socks", "New boots on the big day", "Two pairs of cotton socks"], "Wear in new boots on short walks.")),
        P(TF("white", "A burn that doesn't hurt is a mild one.", False, "Very deep burns destroy the nerves. White, leathery and painless is serious.")),
    ], [("burn-first", "What do you put on a burn?", "**Cool running water** for at least 10 minutes. No ice, no butter."),
        ("hotspot", "You feel a warm spot on your heel. What do you do?", "**Stop and tape it now**, before it's a blister.")])

    # ---------------------------------------------------------------- 4
    rattle = S("rattle", "It rattled, and then it bit", "A coiled snake next to a boot.",
        [rect("gr", 0, 214, 340, 36, 'sand', 4), curve("sn", [(210, 206), (270, 210), (290, 190), (250, 176), (212, 186), (228, 164), (262, 160), (246, 140), (216, 146)], 'leaf', 13), ball("sh", 212, 146, 10, 'leaf'), rectc("lg", 90, 110, 44, 170, 'sky', 18), path("bt", "M66 170H114V188Q150 190 152 214H66Z", 'slate'), ball("b1", 114, 150, 4, 'coral'), ball("b2", 114, 160, 4, 'coral'), t("n", 226, 60, "Two small holes")],
        F("Two small holes just over the boot. It's already burning. In films, someone now takes a knife and sucks out the poison."),
        F("Almost everything people do in films makes it worse. What helps is dull, and it works.", {"n": {"text": "Cut? Suck? Tie it off?"}}))
    wait = S("calm", "Calm, still, hospital", "A person sitting with the bitten leg resting level and a line drawn around the swelling.",
        [rect("gr", 0, 200, 340, 50, 'sand', 4), person("p", 90, 200, 1.4), rectc("lg", 190, 186, 160, 26, 'sky', 13), blob("sw", [(204, 176), (236, 172), (256, 184), (236, 200), (206, 198)], 'coral', o=0), line("ml", "M200 170Q194 186 200 204", 'ink', 4, o=0), t("mt", 214, 150, "4:10", 'white', 15, o=0), t("n", 210, 50, "Back away. Sit. Call 911", None, 15)],
        F("Get away from the snake. Sit down, stay **calm**, and call **911**. The cure is **antivenom**, and only a hospital has it."),
        F("Take off rings, watch and tight shoes. Rest the limb in a comfortable, **level** position.", {"n": {"text": "Rings and shoes off"}}),
        F("**Mark** the edge of the swelling with a pen and write the time next to it. That tells the doctors how fast it spreads.", mix(on("sw", "ml", "mt"), {"n": {"text": "Mark it, note the time"}})),
        F("**Don't** cut, suck, ice, or tie it off. Don't take ibuprofen or aspirin. Don't catch the snake. A photo from afar is plenty.", {"n": {"text": "No cutting, no ice, no tying"}}))
    tick = S("tickpull", "The tick behind the knee", "Fine tweezers holding a tick right at the skin and pulling straight up.",
        [rect("sk", 0, 180, 340, 70, 'sand', 4), blob("tb", [(152, 160), (160, 128), (180, 122), (192, 140), (184, 166), (168, 174)], 'slate'), line("tl", "M156 150L138 144M154 160L138 162M188 150L206 146M186 160L204 164", 'slate', 4), ball("th", 168, 178, 6, 'ink'), line("t1", "M96 60L160 176", 'white', 6, o=0), line("t2", "M240 60L176 176", 'white', 6, o=0), arrow("a", 290, 150, [0, -80], 'mint', o=0), t("n", 100, 40, "Small as a poppy seed")],
        F("Ticks are the bite you're far more likely to get. Some carry Lyme disease. The sooner it's off, the lower the risk."),
        F("Grip it with fine tweezers **as close to the skin** as you can. Pull **straight out**, slowly and steadily. Don't twist.", mix(on("t1", "t2", "a"), {"n": {"text": "Close to the skin, straight"}})),
        F("No match, no petroleum jelly, no nail polish. Clean the spot. If you get a **rash or fever** in the next weeks, see a doctor.", {"n": {"text": "Watch it for weeks"}}))
    c.lesson("bites", "It rattled, and then it bit", 8, "🐍", "After this you know what to do, and what not to do, for snakes and ticks.", [rattle, wait,
        C("tie", "Someone wants to tie off the leg to keep in the venom. What do you say?", ["No, it can cost them the leg", "Yes, very tight, right away", "Yes, but loosen it every hour"], "It traps the venom in one place, where it destroys the tissue.", ["That's for heavy bleeding, not for bites.", "That's worse than nothing."], pic=("rattle", 1)),
        C("snake-id", "Should you catch the snake so the doctors know which one it was?", ["No, a photo from afar will do", "Yes, alive in a bag", "Yes, but kill it first"], "The same antivenom works for most pit vipers in the US.", ["Now there may be two people bitten.", "Even a dead snake's head can bite."]),
        O("snake-do", "Snakebite. Put it in order.", ["Step away from the snake", "Sit down and call 911", "Take off rings, watch and tight shoes", "Mark the swelling and the time", "Go to the hospital, but don't drive yourself"], "Dull, and right."),
        tick,
        C("match", "What's wrong with holding a hot match to a tick?", ["It can make it spit germs into you", "It takes too long to work", "It leaves a mark on the skin"], "Tweezers, and nothing else.", ["Time matters, but the germs are the problem.", "It might, and that's still not the main thing."]),
        Z("rule", "Snake: stay {{calm}}, mark the {{swelling}}, get to a hospital. Tick: tweezers close to the {{skin}}, straight {{out}}.", ["cut", "around"], "Forget the films."),
        back(C("answer", "Cut, suck, tie it off?", ["None of them", "Suck, but don't cut", "All of them, quickly"], "The hospital has what works.", ["It gets out next to nothing and adds germs.", "Three ways to make it worse."], review=False)),
        P(C("where-snakes", "How do most people get bitten?", ["Reaching or stepping where they can't see", "Walking in the middle of a wide path", "Sitting in a closed tent"], "Look before you put a hand on a ledge or step over a log."), True),
        P(C("dry", "It bit, but nothing hurts and nothing swells. Go home?", ["No, still go to the hospital", "Yes, it was a dry bite", "Yes, and check again tomorrow"], "Signs can take hours to appear.")),
        P(C("tick-head", "A bit of the tick's mouth stays in the skin. What do you do?", ["Leave it, it comes out by itself", "Dig it out with a knife", "Burn it out with a match"], "Clean it and keep an eye on it.")),
        P(C("tick-check", "Where do you look for ticks after a walk?", ["Everywhere, above all in warm folds and hair", "Only on the legs", "Only on the arms"], "Behind the knees, waist, armpits, ears, scalp. Shower soon after.")),
        P(C("sting", "Someone is stung by a bee. Now their lips swell and they can hardly breathe. What now?", ["EpiPen if there is one, and 911", "Ice on the lips and wait", "Antihistamine and a nap"], "That's a severe allergic reaction. It can kill in minutes.")),
        P(TF("ice-snake", "Ice on a snakebite slows the venom and helps.", False, "It adds cold damage to skin that's already hurt.")),
    ], [("snake-do-card", "What do you do for a venomous snakebite?", "Move away, stay **calm**, call **911**, rings off, **mark the swelling**. No cutting, sucking, ice or tying off."),
        ("tick-out", "How do you take out a tick?", "Fine tweezers, **close to the skin, straight out**. Watch for a rash or fever.")])

    # ---------------------------------------------------------------- 5
    down = S("down", "He just fell over", "A person lying on the ground, not moving.",
        [rect("gr", 0, 196, 340, 54, 'leaf', 4), person("p", 184, 196, 1.9, lying=True), t("n", 170, 80, "“Hey! Are you OK?”")],
        F("A man on the trail in front of you drops to the ground. You shake his shoulder and shout. Nothing."),
        F("He isn't breathing, or he only gasps now and then. His heart has stopped. For every minute without help, his chances fall by about a tenth.", {"n": {"text": "No breath. Only gasps."}}))
    pump = S("pump", "You are his heart", "Hands pressing down on the middle of a chest.",
        [rect("gr", 0, 206, 340, 44, 'leaf', 4), rectc("ch", 170, 176, 240, 60, 'sky', 26), ball("hr", 170, 178, 13, 'coral'), rectc("hd", 170, 132, 56, 24, 'sand', 10), line("ar", "M150 26L164 124M190 26L176 124", 'sand', 16), arrow("a", 270, 60, [0, 60], 'amber'), t("n", 66, 60, "Hard and fast", 'amber')],
        F("Call **911** on speaker. Send someone for an **AED**. Kneel beside him, heel of your hand on the **middle of the chest**, the other on top."),
        F("Arms straight, press down at least **2 inches**, and let the chest come all the way up again.", {"hd": {"y": 142}, "ar": {"y": 10}, "ch": {"s": .97}, "n": {"text": "At least 2 inches"}}),
        F("**100 to 120** a minute. That's the beat of “Stayin' Alive”. Don't stop until help takes over or he moves.", {"hd": {"y": 132}, "ar": {"y": 0}, "ch": {"s": 1}, "n": {"text": "100 to 120"}}),
        F("Every push moves blood to his brain. Trade places every **two minutes**. It's exhausting.", {"n": {"text": "Swap: 2 minutes"}}, "And the breaths?", "If you've learned it: 30 pushes, 2 breaths. For drowning, for children, and when help is far off, breaths matter a lot. If you haven't learned it, or don't want to, just push. That's far better than nothing."))
    aed = S("aed", "The box that talks", "An AED with two pads, one under the right collarbone, one on the left side.",
        [rectc("ch", 210, 134, 180, 170, 'sky', 40), rectc("p1", 172, 92, 42, 34, 'white', 8, o=0), rectc("p2", 262, 164, 42, 34, 'white', 8, o=0), rect("bx", 20, 90, 74, 84, 'amber', 10), t("bt", 57, 138, "AED", 'ink', 18), line("w1", "M94 116L151 96", 'slate', 4, o=0), line("w2", "M94 150Q160 214 241 170", 'slate', 4, o=0), t("n", 96, 40, "Turn it on, and listen")],
        F("An **AED** can restart the rhythm. Open it, turn it on, and do what it **says**."),
        F("Bare, dry chest. One pad under his right collarbone, the other on his left side under the armpit. The box has pictures.", mix(on("p1", "p2", "w1", "w2"), {"n": {"text": "Two pads, bare skin"}})),
        F("When it says “stand clear”, nobody touches him. It only shocks if it finds a rhythm that needs it. Then go straight back to **pushing**.", {"n": {"text": "Stand clear"}}))
    c.lesson("cpr", "He just fell over", 8, "❤️", "After this you can keep someone's brain alive until help comes.", [down, pump,
        C("gasp", "He doesn't respond, and gasps every ten seconds or so. Is he breathing?", ["No, start CPR", "Yes, put him on his side", "Yes, wait and watch"], "Those gasps come from a dying brain, not from breathing.", ["That's for people who breathe normally.", "Each minute costs a tenth of his chance."], pic=("down", 0), after={"n": {"text": "No breath. Only gasps."}}),
        C("hurt", "You're afraid of hurting him. What's true?", ["Without CPR he's dead, so push", "Better to wait for professionals", "Push only lightly, to be safe"], "Ribs can crack. They heal. Good Samaritan laws protect people who help.", ["By then it's usually too late.", "Under 2 inches hardly moves any blood."]),
        N("rate", "You count **{=n} pushes** in 15 seconds. How many is that in a minute?", "=n*4", "a minute", "{=n} × 4 = {=n*4}. The goal is 100 to 120.", {"n": [25, 28, 30]}, review=False),
        aed,
        C("aed-harm", "Could an AED shock someone who doesn't need it?", ["No, it checks the rhythm first", "Yes, so only doctors use it", "Yes, if you press the button"], "It won't let you.", ["It's built for people without training.", "The button does nothing unless a shock is needed."]),
        O("steps", "He doesn't respond and isn't breathing. Put it in order.", ["Call 911 on speaker, send for an AED", "Hands on the middle of the chest", "Push 2 inches, 100 to 120 a minute", "Put on the AED when it comes", "Go back to pushing after the shock"], "Pause as little as possible."),
        Z("rule", "Call 911. Push {{hard}} and {{fast}}: {{2}} inches, {{100}} to 120 a minute, in the middle of the chest.", ["5", "gently"], "Four numbers and words that save lives."),
        P(C("alone", "You're alone with your phone. In which order?", ["Call on speaker, then push while you talk", "Push for ten minutes, then call", "Run for help first"], "The dispatcher will count with you."), True),
        P(C("breathing", "Someone is unconscious but breathing normally. What do you do?", ["Roll them on their side and call 911", "Start CPR right away", "Sit them up and give water"], "On the side, the tongue and vomit don't block the airway.")),
        P(C("drown", "You pull someone from a lake. They aren't breathing. What's special here?", ["They need breaths as well as pushes", "Press the water out of the belly", "Hang them head down first"], "Their body has run out of oxygen.")),
        P(C("cold-cpr", "It's a person found in the snow, ice cold. Does CPR make sense?", ["Yes, cold protects the brain", "No, it's too late", "Only after warming them for an hour"], "“Nobody is dead until they're warm and dead.”")),
        P(C("choke", "Someone eating suddenly can't speak, cough or breathe. What do you do?", ["5 blows on the back, 5 thrusts on the belly", "Give them water to wash it down", "Wait until they cough it out"], "Repeat until it comes out. If they pass out, start CPR.")),
        P(TF("class", "Reading about CPR is as good as taking a class.", False, "Practice on a dummy. It takes a couple of hours, and your hands will remember.")),
    ], [("cpr-num", "How hard and how fast is CPR?", "At least **2 inches** deep, **100 to 120** a minute, middle of the chest."),
        ("cpr-gasp", "Someone doesn't respond and only gasps. What do you do?", "**CPR.** Gasping isn't breathing. Call 911, get an AED.")])

    # ---------------------------------------------------------------- 6
    kit_ = S("kitlist", "One weekend, five emergencies", "A first aid kit with five situations listed.",
        [rect("bx", 40, 26, 260, 200, 'white', 14), line("cr", "M170 44V76M154 60H186", 'coral', 9), [t("t%d" % n, 170, 108 + n * 26, s, 'ink', 15) for n, s in enumerate(("Deep cut", "Swollen ankle", "Hot soup on a wrist", "Tick on the neck", "Someone collapses"))]],
        F("Twelve people, one lake, one weekend. You're the one who took the first aid course."),
        F("Five things happen. For some you have all the time in the world, for one you have less than a minute."))
    c.lesson("aid-mix", "One weekend, five emergencies", 6, "⛑️", "A mixed review of first aid, told as one weekend.", [kit_,
        O("urgent", "Which can't wait? Most urgent first.", ["Not breathing", "Blood spurting from an arm", "Hot soup on a wrist", "A swollen ankle", "A tick"], "Breath, blood, burn, bone, bug."),
        C("cut", "The cut soaks through the cloth you're pressing on it. What now?", ["Another cloth on top, press harder", "Take off the wet one and look", "Rinse it under the tap"], "And get the tourniquet ready.", ["You'd tear off the clot.", "Later, when it has stopped."], variants=[{"prompt": "You're pressing a cloth on a bad cut, and blood soaks through. What do you do?"}]),
        C("soup", "Hot soup on a wrist, and she's wearing a bracelet. What do you do?", ["Bracelet off, cool water for 10 minutes", "Ice cubes in a towel, bracelet stays", "Cream first, then a tight bandage"], "Before it swells.", ["Too cold, and soon too tight.", "It keeps the heat in."], variants=[{"prompt": "Hot soup spills on the wrist of someone wearing a bracelet. What do you do first?"}]),
        N("cpr", "At least how many inches deep do you push in CPR on an adult?", 2, "inches", "At least 2, and let the chest rise again.", None, None),
        Z("rule", "Bleeding: {{press}}. Burn: cool {{water}}. Ankle: {{four}} steps. No breath: {{push}}.", ["ice", "wait"], "Four problems, four words."),
        P(C("tick", "The tick is on the neck. What do you use?", ["Tweezers, straight out", "A drop of oil", "A hot needle"], "Close to the skin, slowly.")),
        P(C("ankle", "He limps five steps and the bone doesn't hurt. What is it, most likely?", ["A sprain", "A break", "A snakebite"], "Rest, cool, wrap, raise.")),
        P(C("tq-time", "You've put on a tourniquet. What do you write down?", ["The time", "The blood type", "The weather"], "On the strap or on their forehead.")),
        P(C("snake", "A child comes running: “Something bit me in the grass!” Two holes, and it's swelling. What do you do?", ["Keep them calm and still, call 911", "Tie off the leg over the bite", "Search the grass for the snake"], "And carry them. Don't let them run.")),
        P(C("collapse", "Someone collapses and isn't breathing. There's an AED at the ranger station. Who goes?", ["Someone else, while you push", "You, as you know where it is", "Nobody, it takes too long"], "Pushing doesn't stop.")),
        P(C("kit", "What belongs in a first aid kit for the woods?", ["Gauze, tape, tourniquet, tweezers, gloves", "Butter, a razor blade and whiskey", "Only a pack of small bandages"], "And know how to use each of them.")),
    ], [("urgent-order", "Several people are hurt. Who's first?", "**Not breathing**, then **heavy bleeding**. Loud isn't the same as urgent.")])
