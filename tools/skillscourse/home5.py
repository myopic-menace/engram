"""Home repair, unit 5: Doors, screws and ladders."""
from kit import *


def build(c):
    c.unit("fix", "Doors, screws and ladders", "Fasten it, glue it, seal it, level it, and climb up safely.")

    # ---------------------------------------------------------------- 1
    strip = S("strip", "The screw won't go in, and now its head is ruined", "A screw stuck halfway into a board, its head chewed round.",
        [rect("wd", 120, 60, 210, 140, 'sand', 6), screw("s", 84, 130, 130, 'slate'), ring("r", 76, 130, 18, 'coral', 4, o=0), t("n", 170, 236, "Stuck halfway")],
        F("You lean on the drill. The screw stops halfway and the bit starts to rattle and slip."),
        F("Now the cross in its head is a round hole, and it won't go in or out. Two small things would have prevented it.", mix(on("r"), {"n": {"text": "Stripped"}})))
    pilot = S("pilot", "Make room first", "A screw forced into wood splits it. With a pilot hole the threads bite and the wood stays whole.",
        [rect("wd", 130, 60, 200, 140, 'sand', 6), line("ck", "M214 130L250 122L276 132L328 124", 'ink', 4, o=0), hole("ph", box(130, 126, 100, 8, 3), o=0), screw("s", 34, 130, 96, 'slate'), t("n", 230, 230, "No hole", None)],
        F("A screw is a wedge with a thread around it. Driven into solid wood, it has to push the wood aside."),
        F("Near the end of a board there's nowhere to push, so the wood **splits**. Deeper in, the screw jams.", mix(on("ck"), {"s": {"x": 138}, "n": {"text": "Split"}})),
        F("So drill a **pilot hole** first, a thin hole for the core of the screw. The threads still bite into the sides.", mix(off("ck"), on("ph"), {"s": {"x": 34}, "n": {"text": "Pilot hole"}})),
        F("How thick a bit? Hold it in front of the screw. The core should hide behind the bit, and the threads should show on both sides.", mix(off("ph"), {"s": {"x": 138}, "n": {"text": "In, and not split"}})))
    bit = S("bit", "The bit has to fit", "A driver bit too small for the screw head rattles; the right one fills the cross.",
        [ball("h1", 96, 110, 52, 'slate'), hole("x1", box(-32, -8, 64, 16, 3) + box(-8, -32, 16, 64, 3), 96, 110), path("b1", box(-17, -4.5, 34, 9, 2) + box(-4.5, -17, 9, 34, 2), 'amber', 96, 110), ball("h2", 244, 110, 52, 'slate', o=0), hole("x2", box(-32, -8, 64, 16, 3) + box(-8, -32, 16, 64, 3), 244, 110, o=0), path("b2", box(-30, -7, 60, 14, 2) + box(-7, -30, 14, 60, 2), 'amber', 244, 110, o=0), t("l1", 96, 190, "Too small", 'coral'), t("l2", 244, 190, "Fits", 'mint', o=0)],
        F("A bit that's too small touches only a few points. It slips, and grinds the cross round."),
        F("The right bit fills the head and doesn't wobble. Most common screws take a **number 2** Phillips.", on("h2", "x2", "b2", "l2")),
        F("Push hard, turn slowly. If your drill has a ring with numbers, start low. That's the **clutch**. It clicks and lets go before the screw is ruined.", None, "It's already stripped. How do I get it out?", "Put a wide rubber band flat between the bit and the head, push hard and turn slowly. If the head sticks out, grab it with locking pliers. Or use a screw extractor, a bit that bites in backward."))
    c.lesson("screws", "Why the screw keeps stripping", 7, "🪛", "After this you can drive a screw without splitting the wood or ruining the head.", [strip, pilot,
        C("why-split", "Why does wood split near the end of a board?", ["The screw pushes it apart and the end can't hold", "The wood is drier there", "The screw is too short"], "In the middle, wood all around holds it together.", ["Dry wood does split more easily, but the push of the screw is the cause.", "Length isn't it. Thickness is."], pic=("pilot", 0), after=mix(on("ck"), {"s": {"x": 138}, "n": {"text": "Split"}})),
        C("size", "How thick should a pilot hole be?", ["Like the core of the screw, without the threads", "Like the whole screw", "Half as thick as the head"], "Core fits, threads bite.", ["Then the threads have nothing to grip.", "The head has nothing to do with it."]),
        bit,
        C("rattle", "The bit rattles in the screw's head. What do you do?", ["Stop and get a bit that fits", "Go faster", "Push from the side"], "Every slip rounds the head a little more.", ["Speed grinds it out in a second.", "Tilting makes the bit climb out."], pic=("bit", 0), after=on("h2", "x2", "b2", "l2")),
        O("steps", "Put it in order.", ["Mark the spot", "Drill the pilot hole", "Pick the bit that fits", "Set the clutch low", "Push hard and turn slowly"], "Two extra minutes, and no ruined screws."),
        Z("rule", "Drill a {{pilot}} hole as thick as the screw's {{core}}, use a bit that {{fits}}, push hard and go slow.", ["head", "spins"], "Make room, then hold on."),
        back(C("answer", "What were the two small things?", ["A pilot hole and a bit that fits", "Glue and a longer screw", "Speed and a stronger drill"], "Less resistance, better grip.", ["Glue holds things, but it doesn't help the screw go in.", "More power ruins the head faster."], review=False)),
        P(C("nail-screw", "What holds better against being pulled straight out?", ["A screw", "A nail", "They're the same"], "The threads grip the wood. Nails are good when the load goes across them, as in house framing."), True),
        P(C("loose-hole", "A hinge screw just turns in its hole. What's the quick fix?", ["Glue wooden toothpicks into the hole", "Use a shorter screw", "Oil the screw"], "The threads get fresh wood to bite. Let the glue dry first.")),
        P(C("soap", "A long screw squeaks and gets hard to turn, even with a pilot hole. What helps?", ["Rub wax on the threads", "Wet the wood", "Hammer it in"], "Wax or a bit of candle cuts the friction.")),
        P(C("outside", "Which screws do you use outdoors?", ["Coated or stainless steel", "Drywall screws", "Any, if painted"], "Plain steel rusts and stains the wood.")),
        P(C("tv", "Drywall screws are thin and brittle. What should you not use them for?", ["Hanging heavy things", "Fixing drywall to studs", "Holding up a patch"], "Under a sideways load, they snap.")),
        P(TF("left", "To loosen an ordinary screw, turn it to the left.", True, "Righty-tighty, lefty-loosey.")),
    ], [("pilot-size", "How thick should a pilot hole be?", "As thick as the screw's **core**, so the threads still bite."),
        ("stripped", "How do you get a stripped screw out?", "A rubber band between bit and head, **push hard, turn slowly**. Or pliers, or an extractor.")])

    # ---------------------------------------------------------------- 2
    def door(): return [line("fr", "M88 236V30H252V236", 'slate', 14), rectc("dr", 169, 136, 142, 192, 'sand', 3), ball("kn", 224, 142, 8, 'slate'), rectc("h1", 97, 68, 12, 26, 'amber', 3), rectc("h2", 97, 136, 12, 26, 'amber', 3), rectc("h3", 97, 204, 12, 26, 'amber', 3)]
    stick = S("stick", "The bedroom door won't close", "A door in its frame, touching at the top corner on the handle side.",
        [door(), ring("r", 236, 44, 18, 'coral', 4, o=0), t("n", 296, 60, "", 'coral', 14)],
        F("It rubs at the top, on the handle side. You could plane some wood off. But it worked fine for ten years."),
        F("So the door didn't grow. Something **moved**. Find that, and you may need nothing but a screwdriver.", mix(on("r"), {"n": {"text": "Rubs here"}})))
    sag = S("sag", "A door hangs from its top hinge", "The top hinge pulls loose, the door tilts, and the far corner drops against the frame.",
        [door(), arrow("a", 170, 130, [0, 60], 'coral', o=0), ring("r1", 97, 68, 20, 'amber', 4, o=0), ring("r2", 236, 46, 18, 'coral', 4, o=0), t("n", 296, 72, "", 'amber', 13)],
        F("The whole weight pulls on the **top hinge**. Over the years its screws work loose.", mix(on("a", "r1"))),
        F("Then the door leans out at the top and sags on the handle side. It rubs at the top corner or drags on the floor.", mix(off("a"), on("r2"), {"dr": {"rot": 2}})),
        F("Open the door and lift it by the handle. If it moves up and down, the hinge is loose.", {"r2": {"o": 0}, "dr": {"rot": 0}, "n": {"text": "Lift and feel"}}))
    longs = S("long", "One long screw", "Seen from above: a short screw only reaches the thin frame board. A 3-inch screw reaches the stud behind.",
        [rect("jb", 120, 60, 34, 140, 'sand', 3), hole("gp", box(154, 60, 22, 140, 1)), rect("st", 176, 60, 110, 140, 'sand', 3), rectc("hg", 110, 130, 14, 110, 'amber', 4), screw("s1", 96, 104, 56), screw("s2", 96, 156, 150, o=0), t("l1", 137, 48, "Frame", None, 14), t("l2", 231, 48, "Stud", None, 14), t("n", 170, 236, "Short screw: only the thin board")],
        F("First tighten every hinge screw by hand. Often, that's the whole repair."),
        F("If one just spins, its hole is worn out. The short screw only ever reached the thin board of the frame."),
        F("Swap one screw in the top hinge for a **3-inch** one. It goes through the frame into the stud and pulls the door back up.", mix(on("s2"), {"n": {"text": "3 inches: into the stud"}}), "And if the door is really too big?", "In damp summers wood swells. Rub chalk on the edge, close the door, and see where the chalk comes off. Sand only there, then seal the bare wood with paint so that it doesn't swell again. In houses from before 1978, test for lead first."))
    c.lesson("door", "The door that won't close anymore", 7, "🚪", "After this you can find out why a door sticks and fix it with a screwdriver.", [stick, sag,
        C("hinge", "The door rubs at the top corner on the handle side. Which hinge do you check first?", ["The top one", "The middle one", "The bottom one"], "The weight pulls the top hinge away from the frame.", ["It carries little of the pull.", "The bottom one is pushed into the frame, not pulled out."], pic=("stick", 1), after=on("r")),
        C("lift", "How do you test for a loose hinge?", ["Open the door and lift it by the handle", "Knock on the door", "Close it hard"], "Play up and down means loose screws.", ["You'd hear wood, not a loose screw.", "That makes the damage worse."]),
        longs,
        C("why3", "Why does a 3-inch screw work where the short one failed?", ["It reaches the stud", "It weighs more", "It's harder steel"], "The stud holds the whole house up. It can hold a door.", ["Weight doesn't help.", "Any good steel does. Reach is what counts."], pic=("long", 0), after=mix(on("s2"), {"n": {"text": "3 inches: into the stud"}})),
        O("order", "Put the repair in order, easiest first.", ["Look where it rubs", "Tighten all the hinge screws", "Put one long screw in the top hinge", "Mark the tight spot with chalk", "Sand only that spot, and paint it"], "Sanding is last, because you can't put wood back."),
        Z("rule", "A door that sticks has usually {{sagged}}. Check the {{top}} hinge, and use a {{3-inch}} screw to reach the stud.", ["grown", "bottom"], "Screwdriver before sandpaper."),
        back(C("answer", "It worked for ten years. Do you plane the edge?", ["Not before checking the hinges", "Yes, right away", "Yes, on both sides"], "Plane it and then fix the hinge, and you have a gap for good.", ["You'd be cutting the door to fit the fault.", "The hinge side isn't the tight one."], review=False)),
        P(C("latch", "The door closes, but doesn't click shut. What's a likely cause?", ["The latch misses the hole in its plate", "The knob is too big", "The lock is frozen"], "A sagging door puts the latch too low. Fix the hinge first, then file the plate a little if needed."), True),
        P(C("squeak", "A hinge squeaks. What do you do?", ["Lift out the pin, clean it, grease it lightly", "Tighten the screws until it stops", "Paint over it"], "Metal rubs on metal. A little grease or petroleum jelly ends it.")),
        P(C("swing", "A door swings open by itself. What does that tell you?", ["Its hinges aren't straight above each other", "There's a draft from the lock", "It's too light"], "It rolls downhill, like a ball on a tilted table.")),
        P(C("summer", "A wooden door sticks only in August. Why?", ["Damp air makes the wood swell", "Heat shrinks the frame", "The hinges melt"], "Wait for dry weather before you sand, or it'll be loose in winter.")),
        P(C("cabinet", "A kitchen cabinet door hangs crooked. What do you look for?", ["Adjustment screws in the hinge", "A new door", "A plane"], "Modern cabinet hinges move in and out, and up and down, with a screwdriver.")),
        P(TF("glue-hole", "Glued toothpicks in a worn screw hole can hold a hinge screw again.", True, "It's fresh wood for the threads. A long screw into the stud is even better.")),
    ], [("door-sag", "A door rubs at the top corner. What do you check first?", "The screws of the **top hinge**. The door hangs from it."),
        ("door-screw", "Why use a 3-inch screw in a loose hinge?", "It goes through the frame **into the stud**.")])

    # ---------------------------------------------------------------- 3
    glue = S("glue", "The chair leg came off. Again.", "A chair with one leg lying beside it.",
        [rect("s", 90, 110, 130, 16, 'sand', 5), rect("b", 90, 30, 14, 84, 'sand', 4), rect("l1", 98, 124, 14, 90, 'sand', 4), rectc("l2", 262, 200, 90, 14, 'sand', 4), t("n", 170, 244, "Glued twice already")],
        F("Someone glued it with superglue. It held for a week. They glued it again, thicker. It held for a day."),
        F("Glue isn't just sticky stuff. Each kind holds in its own way. So what does a chair need?", {"n": {"text": "What does a chair need?"}}))
    grip = S("grip", "Wood glue grows into the wood", "Two pieces of wood. Glue soaks into the pores of both and locks them together. A thick layer or old glue blocks it.",
        [rect("a", 60, 30, 220, 70, 'sand', 4), rect("b", 60, 150, 220, 70, 'sand', 4), rect("g", 60, 118, 220, 12, 'lav', 4), dots("p1", 0, [70, 62, 200, 34], 'lav', 4, 14), dots("p2", 0, [70, 148, 200, 34], 'lav', 4, 14), arrow("c1", 170, 6, [0, 22], 'amber', o=0), arrow("c2", 170, 256, [0, -30], 'amber', o=0), rect("og", 60, 104, 220, 12, 'slate', 4, o=0), t("n", 304, 128, "Glue", 'lav', 14)],
        F("Wood is full of tiny tubes. **Wood glue** soaks into both sides and hardens there, like roots."),
        F("Pressed tight with a **clamp**, only a thin film is left between. That joint is stronger than the wood beside it.", {"a": {"y": 21}, "b": {"y": -21}, "g": {"y": 0, "s": 1}, "p1": {"n": 14, "y": 21}, "p2": {"n": 14, "y": -21}, "c1": {"o": 1, "y": 24}, "c2": {"o": 1, "y": 232}}),
        F("Over **old glue**, the tubes are plugged. The new glue only sticks to the old. So scrape down to bare wood first.", {"a": {"y": 4}, "b": {"y": -20}, "p1": {"n": 0}, "p2": {"n": 14, "y": -16}, "og": {"o": 1}, "c1": {"o": 0}, "c2": {"o": 0}}))
    kinds = S("kinds", "Pick the glue for the job", "Three glue bottles with what they're good for.",
        [rectc("b1", 60, 92, 58, 90, 'sand', 12), rectc("b2", 170, 92, 58, 90, 'lav', 12, o=0), rectc("b3", 280, 92, 58, 90, 'sky', 12, o=0), t("l1", 60, 160, "Wood glue", None, 14), t("m1", 60, 182, "wood on wood", 'mint', 13), t("l2", 170, 160, "Epoxy", None, 14, o=0), t("m2", 170, 182, "metal, stone,", 'mint', 13, o=0), t("m2b", 170, 198, "gaps", 'mint', 13, o=0), t("l3", 280, 160, "Superglue", None, 14, o=0), t("m3", 280, 182, "small, tight,", 'mint', 13, o=0), t("m3b", 280, 198, "china", 'mint', 13, o=0)],
        F("**Wood glue** for wood on wood, when you can clamp it."),
        F("**Epoxy** is two parts you mix. It hardens by a reaction, so it fills gaps and bonds metal and stone.", on("b2", "l2", "m2", "m2b")),
        F("**Superglue** is strong but brittle. It's good for a broken cup handle, and bad for anything that flexes, like a chair.", on("b3", "l3", "m3", "m3b"), "What about superglue on skin?", "It bonds skin in seconds. Don't pull. Soak in warm soapy water and roll the skin apart gently. If it gets in an eye or on the lips, get medical help."))
    c.lesson("glue", "The chair leg came off again", 7, "🪑", "After this you can pick the right glue and make a joint that lasts.", [glue, grip,
        C("thick", "Is more glue between the pieces better?", ["No, a thin film pressed tight is strongest", "Yes, twice as thick, twice as strong", "Yes, if it dries longer"], "The strength is in the wood, where the glue has soaked in. Thick glue just cracks.", ["The layer in between is the weak part.", "Time doesn't help a thick layer much."], pic=("grip", 0), after={"a": {"y": 21}, "b": {"y": -21}, "p1": {"n": 14, "y": 21}, "p2": {"n": 14, "y": -21}}),
        C("why-fail", "Why did gluing it again fail even faster?", ["The new glue sat on the old glue", "The glue was too fresh", "The chair was too heavy"], "The wood's pores were already plugged.", ["Fresh glue is better glue.", "A good joint carries a grown adult easily."]),
        kinds,
        M("match", "Match the job to the glue.", [("Loose chair rung", "Wood glue and a clamp"), ("Metal hook on a stone wall", "Epoxy"), ("Broken cup handle", "Superglue")], "Porous, gappy, small and tight."),
        O("steps", "Repair the chair. Put the steps in order.", ["Scrape off all the old glue", "Fit it dry, without glue, to check", "Spread a thin coat on both sides", "Clamp it and wipe off the extra", "Leave it alone for a day"], "Most wood glue can come out of the clamp sooner, but it needs about 24 hours for full strength."),
        Z("rule", "Bare wood, a {{thin}} coat, a {{clamp}}, and {{24}} hours.", ["thick", "2"], "The clamp does as much as the glue."),
        back(C("answer", "So what does the chair need?", ["Bare wood, wood glue and a clamp", "Superglue, but more of it", "Tape around the leg"], "Done right, the wood will break before the joint does.", ["It's brittle, and a chair flexes every time you sit.", "Tape stretches."], review=False)),
        P(C("noclamp", "You have no clamp. What works?", ["A strap or rope twisted tight around it", "Holding it for a minute", "Extra glue"], "Anything that presses hard for hours. Heavy books do it for flat things."), True),
        P(C("plastic", "Glue won't stick to a plastic food container. Why?", ["Its surface is too smooth and slippery", "It's too thin", "It's too cold"], "Some plastics repel nearly every glue. Replace it.")),
        P(C("dishwasher", "A mug's glued handle holds hot coffee. What's the risk?", ["Heat weakens the glue and it lets go", "The coffee tastes sour", "The mug shrinks"], "Keep it as a pencil holder.")),
        P(C("wet-wood", "Why let damp wood dry before gluing?", ["Water fills the pores", "Glue freezes", "The wood gets heavier"], "No room for the glue to soak in.")),
        P(C("endgrain", "What tells you a glue joint was good, once it's broken?", ["Wood tore off on both sides", "The glue came off clean", "It broke silently"], "The wood gave up before the glue did.")),
        P(TF("superglue-fast", "The glue that sets fastest is always the strongest choice.", False, "Fast is handy, but superglue is brittle. Strength depends on the job.")),
    ], [("wood-glue", "What makes a wood glue joint strong?", "Bare wood, a **thin film**, and a **clamp** until it's dry."),
        ("superglue-bad", "Why is superglue wrong for a chair?", "It's **brittle**, and a chair flexes.")])

    # ---------------------------------------------------------------- 4
    def corner(): return [rect("wl", 200, 10, 130, 150, 'sky', 4), path("tb", "M10 160H214V178H60Q50 236 10 240Z", 'white')]
    peel = S("peel", "The bathtub's white line has turned black", "A gap between a tub and tiled wall with a dark, peeling seal.",
        [corner(), path("ck", "M176 160L200 134V160Z", 'slate'), t("l1", 264, 90, "Tile", 'ink'), t("l2", 110, 172, "Tub", 'ink', 13), t("n", 120, 96, "Peeling and moldy")],
        F("The soft line between tub and wall is **caulk**. It keeps shower water out of the wall."),
        F("Yours has peeled. You run a new line right over the old one. In two months it's peeling again. Why?", {"n": {"text": "New over old?"}}))
    stickS = S("sticks", "It sticks to clean and dry, and to nothing else", "New caulk over old caulk leaves a path for water. On clean tile and tub it seals.",
        [corner(), path("ol", "M180 160L200 138V160Z", 'slate'), path("nw", "M166 160L200 122V138L180 160Z", 'lav', o=0), path("cl", "M170 160L200 128V160Z", 'lav', o=0), flow("w", 196, 60, [-2, 66], 'mint', o=0), t("n", 100, 96, "Old caulk", None, 15)],
        F("Bathroom caulk is **silicone**, a rubber that nothing sticks to well. Not even more silicone."),
        F("So a new line over an old one is only lying on top. Water gets behind it, and mold follows.", mix(on("nw", "w"), {"n": {"text": "Water gets behind"}})),
        F("Cut out **all** the old caulk with a plastic scraper. Wipe with rubbing alcohol. Let it dry for a day.", mix(off("ol", "nw", "w"), {"n": {"text": "Clean and dry"}})),
        F("Now the new caulk grips both sides and stretches when they move.", mix(on("cl"), {"n": {"text": "Sealed"}})))
    fill = S("filltub", "Fill the tub first", "A tub full of water sinks slightly and opens the gap to the wall. Caulk goes in while it's open.",
        [rect("wl", 262, 10, 60, 230, 'sky', 4), path("tb", "M40 130H256V146H240Q236 214 206 214H90Q60 214 56 146H40Z", 'white'), path("wa", "M66 150H230Q226 204 204 204H92Q70 204 66 150Z", 'mint', o=0), arrow("a", 150, 96, [0, 26], 'amber', o=0), path("ck", "M240 128L262 112V136H240Z", 'lav', o=0), t("n", 140, 60, "Empty")],
        F("A tub sinks a tiny bit when it's full. Water and a person can weigh 500 pounds, and the gap to the wall **opens**."),
        F("Caulk an empty tub, and the first bath rips the line. So fill it first, and caulk with the gap at its widest.", mix(on("wa", "a", "ck"), {"n": {"text": "Full, gap open"}, "tb": {"y": 5}, "wa": {"y": 5}})),
        F("Tape both sides, pull the caulk along in one go, smooth it with a wet finger, and peel off the tape while it's wet. Leave the water in until the caulk has set, usually a day.", {"a": {"o": 0}, "n": {"text": "Tape, fill, smooth, peel"}}))
    c.lesson("caulk", "Why the bathtub caulk keeps peeling", 7, "🛀", "After this you can seal a tub so that it stays sealed.", [peel, stickS,
        C("over", "Why does new caulk over old caulk peel?", ["Hardly anything sticks to silicone", "The old one is too thick", "The colors don't match"], "It has to touch bare tile and bare tub.", ["Even a thin old layer does it.", "They could match perfectly and still peel."], pic=("sticks", 0), after=mix(on("nw", "w"), {"n": {"text": "Water gets behind"}})),
        C("alcohol", "Why wipe the gap with rubbing alcohol?", ["To remove soap and grease", "To kill the smell", "To soften the tile"], "A film of soap is as bad as old caulk.", ["The smell isn't what stops it from sticking.", "Nothing softens tile, luckily."]),
        fill,
        C("full", "Why caulk while the tub is full?", ["The gap is at its widest", "Water softens the caulk", "It keeps the tub clean"], "After that, the caulk only ever gets squeezed, never torn.", ["Water never touches the wet caulk.", "It does nothing for that."], pic=("filltub", 0), after=mix(on("wa", "ck"), {"n": {"text": "Full, gap open"}, "tb": {"y": 5}, "wa": {"y": 5}})),
        O("steps", "Put the job in order.", ["Cut out all the old caulk", "Clean with alcohol and let it dry", "Fill the tub", "Tape both edges", "Run the line and smooth it", "Peel the tape while it's wet"], "Tape comes off wet, or it tears the edge."),
        Z("rule", "Take out {{all}} the old caulk, let the gap {{dry}}, and {{fill}} the tub before you seal it.", ["half of", "empty"], "Clean, dry, full."),
        back(C("answer", "New line, peeling after two months. What went wrong?", ["The old caulk was still there", "Too little water in the tub", "The caulk was white"], "An hour of scraping saves doing it again every spring.", ["That tears it, but peeling means it never stuck.", "Any color sticks to clean tile."], review=False)),
        P(C("which", "You're sealing around a window frame that you want to paint. Which caulk?", ["Paintable latex caulk", "Pure silicone", "Wood glue"], "Paint beads up on silicone. Read “paintable” on the tube."), True),
        P(C("grout", "Between two tiles there's hard grout. Why is it caulk in the corner?", ["Corners move, and caulk stretches", "Caulk is cheaper", "Grout doesn't come in white"], "Where two walls meet, hard grout cracks.")),
        P(C("tip", "How wide do you cut the tube's tip?", ["About as wide as the gap", "As wide as it goes", "As small as a pin"], "Too wide, and you spend an hour wiping.")),
        P(C("shower-when", "The tube says 24 hours to cure. When can you shower?", ["Tomorrow", "In an hour", "When it feels dry on top"], "The skin sets first. Water under it ruins the bond.")),
        P(C("soft-wall", "Pulling off the old caulk, you find the wall behind it soft and crumbly. What now?", ["Find out how far the damage goes", "Caulk over it quickly", "Paint the wall"], "Water has been getting in for a while. Sealing it now would lock the damp in.")),
        P(TF("bottom", "Leaving a bit of old caulk in the corner makes no difference.", False, "That's the spot where water gets in.")),
    ], [("caulk-old", "Why must all old silicone caulk come out first?", "**Nothing sticks to silicone**, not even new silicone."),
        ("caulk-tub", "Why fill the bathtub before caulking it?", "The weight **opens the gap** to its widest, so the caulk never gets torn.")])

    # ---------------------------------------------------------------- 5
    shelf = S("shelf", "You measured from the floor. The shelf is crooked.", "A shelf on a wall, sloping, with equal distances to a sloping floor.",
        [poly("fl", [(10, 214), (330, 236), (330, 250), (10, 250)], 'slate'), rectc("sh", 170, 104, 220, 12, 'sand', 4, rot=4), line("m1", "M80 104V212", 'mint', 2), line("m2", "M260 118V226", 'mint', 2), t("a", 50, 162, "48 in", 'mint', 14), t("b", 292, 178, "48 in", 'mint', 14)],
        F("You measured 48 inches up on the left and 48 on the right. You even checked twice. And still it slopes."),
        F("Your measuring was perfect. The **floor** isn't level. Few floors are.", {"fl": {"o": 1}}))
    lev = S("level", "Let the bubble decide", "A level with a bubble. When the bubble sits between the two lines, the shelf is level.",
        [rectc("lv", 170, 120, 240, 40, 'amber', 8), rectc("vi", 170, 120, 76, 22, 'mint', 10), ball("bu", 194, 120, 9, 'white'), line("ml", "M157 108V132M183 108V132", 'ink', 3), t("n", 170, 190, "Bubble right: the right end is too high")],
        F("A **level** has a curved tube with a bubble in it. The bubble always floats to the highest point."),
        F("Off to the right? The right end is too high. Lower it.", {"bu": {"x": 194}}),
        F("Between the two lines, it's **level**: flat, whatever the floor does.", {"bu": {"x": 170}, "n": {"text": "In the middle: level"}}, "And for straight up and down?", "That's called plumb. Turn the level upright and use the small tube at its end. Your phone has a level too, good enough for a picture."))
    sq = S("square", "3, 4, 5", "A triangle with sides 3, 4 and 5 feet in the corner of a deck.",
        [line("a", "M80 210H240", 'sand', 9), line("b", "M80 210V90", 'sand', 9), line("d", "M80 90L240 210", 'mint', 5, o=0), t("l1", 160, 238, "4 feet"), t("l2", 48, 154, "3 feet"), t("l3", 190, 136, "5 feet?", 'mint', o=0), rect("cr", 80, 192, 18, 18, 'amber', 2, o=0)],
        F("You're building a frame, and the corner has to be **square**, exactly like the corner of a sheet of paper."),
        F("Measure 3 feet along one side and 4 feet along the other. Now measure straight across.", on("d", "l3")),
        F("Exactly **5 feet**? Then the corner is square. Less than 5, and it's too closed. More, and it's too open.", mix(on("cr"), {"l3": {"text": "5 feet!"}}), "Why does it work?", "It's the Pythagorean theorem: 3 × 3 + 4 × 4 = 25, and 5 × 5 = 25. It works with 6, 8 and 10 as well, which is more accurate for something big."))
    c.lesson("level", "Measured twice, still crooked", 7, "📐", "After this you can hang something level and check that a corner is square.", [shelf, lev,
        C("bubble", "The bubble sits to the left. What do you do?", ["Lower the left end", "Raise the left end", "Turn the level over"], "The bubble floats to the high side.", ["It's already the high side.", "It would still show the same tilt."], pic=("level", 2, {"bu": {"x": 147}, "n": {"text": "Bubble to the left"}}), shows={1: ({"bu": {"x": 141}, "n": {"text": "Even further off"}}, "Raising the high side sends the bubble farther away.")}, after={"bu": {"x": 170}, "n": {"text": "Left end down, bubble back to the middle"}}),
        C("reference", "What do you measure from when you hang a long shelf?", ["A level line drawn on the wall", "The floor", "The ceiling"], "Mark one end, draw a line with the level, then measure from the line.", ["Floors slope.", "So do ceilings."]),
        sq,
        N("diag", "You mark 6 feet on one side and 8 feet on the other. How far across, if the corner is square?", 10, "feet", "Twice 3, 4, 5 is 6, 8, 10.", None, [(14, "That's 6 + 8, the way around. Straight across is shorter.")]),
        C("less", "Across measures a bit less than 5 feet. What does that mean?", ["The corner is too closed", "The corner is square", "The corner is too open"], "Push the ends apart until it reads 5.", ["Only exactly 5 is square.", "Open it wider and the distance grows. Yours is too short."], pic=("square", 1), after={"l3": {"text": "Under 5"}}),
        Z("rule", "The bubble goes to the {{high}} side. A corner is square when 3 and 4 give {{5}}.", ["low", "7"], "Trust the bubble, not the floor."),
        back(C("answer", "How should you have hung the shelf?", ["One end by height, the other by the level", "Both ends by height", "By eye"], "One measurement, then let the bubble find the other end.", ["That copies the slope of the floor.", "Eyes are fooled by a sloping ceiling."], review=False)),
        P(C("fridge", "A fridge door won't stay closed. How might you fix it?", ["Raise the front feet a little", "Raise the back", "Put a level inside"], "Tilt it slightly back, and the door falls shut by itself."), True),
        P(C("frames", "Two identical pictures side by side. How do you get them level with each other?", ["Hang both from one level line", "Measure each from the ceiling", "Hang them by eye"], "Remember that the hook may sit lower than the top of the frame.")),
        P(C("washer", "A washing machine walks across the floor when it spins. What do you check?", ["Whether it stands level", "Whether it's full", "Whether the door is closed"], "Turn its feet until all four stand firm and the bubble is centered.")),
        P(C("gutter", "Which of these should not be level?", ["A gutter", "A shelf", "A pool table"], "It needs a slight slope to the downspout.")),
        P(N("nine", "On a big deck you mark 9 feet and 12 feet. How far across for a square corner?", 15, "feet", "Three times 3, 4, 5.", None, [(21, "That's 9 + 12.")])),
        P(TF("twice", "Measure twice, cut once, because you can't put wood back.", True, "A second look costs ten seconds.")),
    ], [("bubble", "The bubble in a level sits to the right. Which end is too high?", "The **right** end. The bubble floats to the high side."),
        ("345", "How do you check that a corner is square with only a tape measure?", "3 feet, 4 feet, and **5 feet** straight across.")])

    # ---------------------------------------------------------------- 6
    lad = S("lad", "It's only one gutter", "A ladder against a house with a person near the top.",
        [rect("hs", 210, 50, 130, 190, 'slate', 4), rect("gt", 194, 44, 146, 14, 'white', 4), line("ld", "M176 240L204 30", 'amber', 8), rect("gr", 0, 238, 340, 20, 'leaf', 4), ball("hd", 184, 92, 12, 'sand'), line("bd", "M178 106L170 144", 'sky', 20), t("n", 90, 120, "Too steep?", None, 16)],
        F("Leaves in the gutter, ladder against the wall, five minutes of work."),
        F("Falls from ladders send hundreds of thousands of Americans to the emergency room every year. Most of them were doing something small.", {"n": {"text": "Only five minutes"}}))
    angle = S("angle", "Out one for every four up", "A ladder touching a wall 12 feet up, with its foot 3 feet out.",
        [rect("wl", 226, 20, 104, 220, 'slate', 4), rect("gr", 0, 238, 340, 20, 'leaf', 4), line("ld", "M212 238L224 60", 'amber', 8), line("l2", "M180 238L224 60", 'amber', 8, o=0), line("l3", "M80 238L224 60", 'amber', 8, o=0), line("hv", "M250 60V236M244 60H256M244 236H256", 'mint', 2), t("h", 288, 152, "12 feet", 'mint'), t("b", 130, 222, "", 'mint', 14), t("n", 100, 60, "Too steep: tips back", 'coral', 14)],
        F("Too **steep**, and it tips backward when you lean."),
        F("Too **flat**, and its feet slide out.", mix(off("ld"), on("l3"), {"n": {"text": "Too flat: slides", "x": 70}})),
        F("The rule is **4 to 1**. For every 4 feet up, put the foot 1 foot out. 12 feet up means 3 feet out.", mix(off("l3"), on("l2"), {"n": {"text": "4 up, 1 out"}, "b": {"text": "3 feet out"}})),
        F("Quick test: stand with your toes at its feet and stretch out your arms. Your palms should just reach the rungs.", {"n": {"text": "Arms straight, palms on a rung", "x": 108}}))
    rules = S("rules", "On the way up", "A ladder reaching past a roof edge, with a person holding on with both hands and one foot.",
        [poly("rf", [(200, 110), (340, 60), (340, 240), (200, 240)], 'slate'), rect("gr", 0, 238, 340, 20, 'leaf', 4), line("ld", "M150 238L212 40", 'amber', 8), ball("hd", 158, 122, 12, 'sand'), line("bd", "M154 138L146 176", 'sky', 20), line("am", "M158 142L178 146", 'sky', 7), t("a", 96, 60, "3 feet past the edge", 'mint', 14), line("ar", "M168 58L206 52", 'mint', 2), t("b", 72, 160, "3 points", None, 15), t("d", 284, 36, "", 'coral', 14)],
        F("If you're stepping onto a roof, the ladder should reach **3 feet past** the edge, so that you have something to hold."),
        F("Keep **three points** on it: two feet and a hand, or two hands and a foot. Tools go in a belt or a bucket on a rope."),
        F("Keep your belt buckle between the rails. If you have to lean, climb down and move the ladder."),
        F("Look up before you raise it. A metal ladder that touches a **power line** kills. Stay at least 10 feet away.", {"d": {"text": "Power lines?"}}))
    c.lesson("ladder", "Five minutes on a ladder", 7, "🪜", "After this you can set a ladder at the right angle and climb it safely.", [lad, angle,
        N("foot", "The ladder touches the wall **{=4*n} feet** up. How far out should its foot be?", "=n", "feet", "{=4*n} ÷ 4 = {=n} feet.", {"n": [2, 4, 5]}, [("=16*n", "Divide by 4. The foot is much closer than the top is high.")]),
        C("flat", "The foot of a ladder is too far from the wall. What happens?", ["Its feet slide away", "It tips backward", "It sinks into the wall"], "The flatter it is, the harder it pushes outward.", ["That's a ladder that's too steep.", "The wall isn't the weak point."], pic=("angle", 2, off("b", "n")), after=mix(on("l3", "n"), {"l2": {"o": 0}, "n": {"text": "Too flat: slides"}})),
        rules,
        C("reach", "The last leaves are just out of reach. What do you do?", ["Climb down and move the ladder", "Lean out with one foot in the air", "Hop the ladder sideways"], "Most ladder falls begin with reaching.", ["Your weight leaves the rails, and the ladder goes with it.", "People do this, and hospitals know them well."], pic=("rules", 1)),
        O("order", "Put it in order.", ["Look up for power lines", "Set the feet on firm, level ground", "Set the angle, 4 to 1", "Check that the locks are closed", "Climb facing the ladder, three points on"], "The dangerous part is decided before you climb."),
        Z("rule", "For every {{4}} feet up, go 1 foot out. Keep {{three}} points on the ladder, and your belt between the {{rails}}.", ["2", "rungs"], "Four to one, three points, no leaning."),
        P(C("top-step", "Can you stand on the very top of a stepladder?", ["No, there's nothing left to hold", "Yes, if someone holds it", "Yes, for a moment"], "It's marked on nearly every one. Get a taller ladder.", ["A helper can't stop a fall from the top.", "Falling takes less than a moment."]), True),
        P(C("closed", "Is it all right to lean a closed stepladder against a wall?", ["No, its feet aren't made for it", "Yes, it's safer that way", "Yes, on carpet"], "It stands on edges and slides.")),
        P(C("soft", "One foot of the ladder sinks into soft ground. What now?", ["Put a wide board under both feet", "Put a brick under one", "Climb quickly"], "Both feet level, on something that can't tip.")),
        P(C("alone", "You're hurt after a fall, and it was only four feet. You hit your head and feel sleepy. What do you do?", ["Get medical help now", "Take a nap", "Finish the gutter"], "Sleepiness, vomiting, confusion or a worsening headache after a blow are emergencies.")),
        P(C("door-ladder", "You have to set up a ladder in front of a door. What do you do?", ["Lock or block the door", "Work fast", "Leave a note on the ladder"], "Someone opening it knocks you down.")),
        P(TF("fiberglass", "Near electricity, a fiberglass ladder is safer than an aluminum one.", True, "Aluminum conducts. Even so, keep any ladder well away from power lines.")),
    ], [("ladder-angle", "How far from the wall does a ladder's foot go?", "**1 foot out for every 4 feet up.**"),
        ("ladder-lean", "What starts most falls from ladders?", "**Reaching** too far. Keep your belt buckle between the rails.")])

    # ---------------------------------------------------------------- 7
    list_ = S("list", "Saturday, one list, five jobs", "A checklist with five lines.",
        [rect("pp", 60, 16, 220, 220, 'white', 8)] + [t("t%d" % n, 100, 56 + n * 38, s, 'ink', 16, anchor='start') for n, s in enumerate(("Bathroom door", "Chair leg", "Tub caulk", "Shelf in the hall", "Gutter"))] + [line("b%d" % n, box(74, 44 + n * 38, 15, 15, 3), 'ink', 2) for n in range(5)],
        F("It's a dry Saturday. You have a drill, a level, glue, caulk and a ladder."),
        F("One of the jobs has to start first, because something needs time to dry. And one of them can really hurt you."))
    c.lesson("fix-mix", "One Saturday, five repairs", 6, "🗒️", "A mixed review of the whole unit, told as one Saturday.", [list_,
        Q(C("first", "Which jobs do you start early in the day?", ["The ones with glue and caulk", "The shelf", "The door"], "They dry while you do the rest.", ["They're done as soon as they hang.", "Hinge screws don't need to dry."], pic=("list", 1))),
        C("door", "The bathroom door rubs at the top corner. What do you pick up first?", ["A screwdriver", "Sandpaper", "Glue"], "Tighten the top hinge. Then one 3-inch screw into the stud, if needed.", ["Sanding is the last thing to try.", "Nothing is broken off."], variants=[{"prompt": "A door that worked for years now rubs at its top corner. Which tool do you pick up first?"}]),
        C("chair", "The chair's joint is full of old glue. What does it need before the new glue?", ["Scraping down to bare wood", "A thicker coat", "A little water"], "Glue holds by soaking in.", ["Thick glue is weak glue.", "Water fills the pores."], variants=[{"prompt": "A loose chair joint is full of old glue. What do you do before gluing it again?"}]),
        N("ladder", "The gutter is 16 feet up. How far out does the ladder's foot go?", 4, "feet", "16 ÷ 4 = 4.", None, [(64, "Divide by 4.")], review=False),
        O("tub", "You're putting new caulk around a tub. Put the steps in order.", ["Scrape out all the old caulk", "Clean it and let it dry", "Fill the tub with water", "Run the new line", "Wait a day before you shower"], "Full tub, wide gap."),
        Z("rule", "Things that dry come {{first}}. The {{ladder}} gets your full attention, never the last {{tired}} hour.", ["last", "sunny"], "Order is half the work."),
        P(C("shelf", "The hall floor slopes. How do you get the shelf straight?", ["Use the bubble, not the floor", "Measure both ends from the floor", "Follow the ceiling"], "Floors and ceilings both lie.")),
        P(C("screw", "The shelf's screw jams halfway. What did you skip?", ["The pilot hole", "The glue", "The paint"], "Make room for the core first.")),
        P(C("brackets", "The shelf will hold books. What do the screws go into?", ["Studs", "Plastic anchors", "Tape"], "Books are heavy, and shelves pull.")),
        P(C("cup", "A cup's handle broke off cleanly. Which glue?", ["Superglue", "Wood glue", "Caulk"], "Small, tight and stiff is what it's for. Use the cup for pencils.")),
        P(C("wind", "At four o'clock the wind picks up. The gutter isn't done. What do you do?", ["Leave it for tomorrow", "Hurry", "Tie yourself to the ladder"], "Wind and ladders don't mix.")),
        P(N("square", "You check a frame: 3 feet, 4 feet. What should it measure across?", 5, "feet", "3, 4, 5 makes a square corner.", None, [(7, "That's 3 + 4.")])),
    ], [("job-order", "Several repairs in one day. Which ones do you start first?", "The ones with something that has to **dry or cure**.")])
