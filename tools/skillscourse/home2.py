"""Home repair, unit 2: Water and pipes."""
from kit import *


def valve(i, x, y, c='amber', **k):
    """A quarter-turn handle lying along a pipe. rot 90 closes it."""
    return rectc(i, x, y, 40, 9, c, 4, **k)


def build(c):
    c.unit("water", "Water and pipes", "Stop a flood, quiet a toilet, clear a drain, and keep pipes from bursting.")

    # ---------------------------------------------------------------- 1
    flood = S("flood", "A pipe breaks. Water is pouring onto the floor.", "Water spraying from a broken pipe and rising on a floor.",
        [line("p", "M0 70H150M186 70H340", 'slate', 16), flow("a", 160, 78, [-6, 110], 'mint'), flow("b", 176, 78, [8, 110], 'mint'), rect("w", 0, 222, 340, 40, 'mint', 4, o=.6), t("l", 170, 40, "About 8 gallons a minute")],
        F("An open half-inch pipe can let out many gallons a minute. In ten minutes that's a flooded room."),
        F("You can't fix it with your hands. The only thing that helps is **turning the water off**. Where?", {"w": {"y": -26}, "l": {"text": "Where do you turn it off?"}}))
    route = S("route", "One pipe feeds the whole house", "A pipe enters the house, passes a meter and the main valve, then branches to a heater, a sink and a toilet.",
        [house("h", 210, 236, 230, 150, 'deep', 50, o=.5), line("p", "M0 214H120V150H300M210 150V190M300 150V190M150 150V116", 'mint', 9), ball("m", 62, 214, 15, 'slate', text=""), valve("v", 120, 184, 'amber', rot=90), rectc("wh", 150, 98, 34, 44, 'slate', 10), rectc("sk", 210, 198, 48, 18, 'white', 6), rectc("to", 300, 198, 34, 24, 'white', 8),
         ring("s1", 210, 172, 9, 'amber', 3, o=0), ring("s2", 300, 172, 9, 'amber', 3, o=0),
         t("tm", 62, 250, "Meter", None, 14), t("tv", 88, 170, "Main", 'amber', 14, anchor='end'), t("tv2", 88, 187, "valve", 'amber', 14, anchor='end'), t("th", 196, 94, "Heater", None, 14), t("ts", 210, 226, "Sink", None, 13), t("tt", 300, 230, "Toilet", None, 13)],
        F("All your water comes in through one pipe. Near where it enters is the **main shutoff valve**. Close it and the whole house is off."),
        F("Look near the meter, in the basement or crawl space, in the garage, or in a box by the street.", None, "What if I live in an apartment?", "There may be one valve for your unit, often under the kitchen sink, by the water heater or in a closet. Ask the building manager before you need it."),
        F("Most sinks and toilets also have their own small **stop valve** on the wall or floor. If only one thing is leaking, close just that one.", on("s1", "s2")))
    kinds = S("kinds", "Two kinds of valve", "A lever valve, open along the pipe and closed across it, and a round wheel valve.",
        [line("p1", "M20 80H320", 'mint', 14), rectc("b1", 170, 80, 40, 32, 'slate', 8), rectc("lv", 192, 80, 76, 11, 'amber', 5), t("l1", 170, 34, "Handle along the pipe: open", 'mint'),
         line("p2", "M20 180H320", 'mint', 14), rectc("b2", 170, 180, 40, 32, 'slate', 8), ring("wl", 170, 148, 20, 'amber', 7), t("l2", 170, 228, "Wheel: turn it clockwise to close")],
        F("A **lever** valve closes with a quarter turn. Along the pipe means open."),
        F("**Across the pipe means closed.**", {"lv": {"rot": 90, "x": 170, "y": 66}, "l1": {"text": "Handle across the pipe: closed", "y": 22}, "p1": {"o": .5}}),
        F("A **wheel** valve needs several full turns clockwise. Old ones can stick or leak, so try yours gently once a year, before you need it.", None, "What if it won't turn?", "Don't force it, because an old stem can snap. Know where the street valve is and who to call, and have the old valve replaced on a calm day."))
    c.lesson("shutoff", "Water is pouring out. Where do you turn it off?", 8, "🚰", "After this you can shut off the water to one fixture or the whole house.", [flood, route,
        C("which-valve", "The toilet's supply hose has split. What's the quickest fix?", ["Close the toilet's stop valve", "Close the main valve", "Flush to empty the tank"], "The stop valve is right there. If it's stuck, go to the main.", ["That works too, but it's farther away while water runs.", "The tank would only refill."], pic=("route", 1), after=on("s2")),
        C("no-stop", "A pipe inside the wall has burst. Which valve?", ["The main valve", "The nearest sink's stop valve", "The heater's valve"], "The break is before any stop valve, so only the main helps.", ["That only shuts off that sink.", "That only shuts off the hot side, after water has already come in."], pic=("route", 1)),
        kinds,
        C("lever", "The lever stands straight **across** the pipe. Is the water on?", ["No, it's closed", "Yes, it's fully open", "It's half open"], "Picture the handle as a gate. Across the pipe, it's in the way.", ["Open is when the lever lies along the pipe.", "Halfway would be at an angle."]),
        O("after", "A pipe has burst. Put the steps in order.", ["Close the main valve", "Turn off power near the water, if you can reach the panel on dry floor", "Open the lowest and highest taps to drain the pipes", "Mop up and dry things out", "Repair the pipe"], "Open taps let the leftover water run into a sink instead of onto your floor. Never stand in water to reach a breaker panel."),
        Z("rule", "One {{main}} valve shuts off the house, a {{stop}} valve shuts off one fixture, and a lever {{across}} the pipe means closed.", ["along", "drain"], "Find both kinds today, while everything is dry."),
        back(C("answer", "Water is pouring out. What decides how bad it gets?", ["How fast you reach the right valve", "How good your mop is", "How soon a plumber can come"], "A plumber may take an hour. Knowing your valve takes seconds.", ["A mop can't keep up with gallons a minute.", "At 8 gallons a minute, an hour is almost 500 gallons."], review=False)),
        P(N("minutes", "A broken pipe lets out 8 gallons a minute. How many gallons in **{=m} minutes**?", "=8*m", "gallons", "8 × {=m} = {=8*m} gallons.", {"m": [5, 10, 20]}, [("=8+m", "Multiply. Every minute adds 8 more.")])),
        P(C("washer", "Water is spreading from the washing machine. Where's its valve?", ["On the wall behind it", "Under the drum", "At the drain"], "A hot and a cold tap feed its two hoses. Close both.")),
        P(C("vacation", "You're leaving for two weeks. What's a cheap way to avoid a flood?", ["Close the main valve", "Leave a tap open", "Unplug the fridge"], "No supply, no flood. In freezing weather keep the heat on too.", ["That wastes water and stops nothing.", "That doesn't touch the water."]), True),
        P(C("wheel", "Which way do you turn a wheel valve to close it?", ["Clockwise", "Counterclockwise", "A quarter turn"], "Righty-tighty. Keep going until it stops, without forcing it.")),
        P(C("heater-leak", "The water heater itself is leaking. What do you close?", ["The cold valve on top of it", "The kitchen stop valve", "The toilet's valve"], "That stops new water going in. Then turn off its power or set its gas to off.")),
        P(TF("tag", "It helps to hang a tag on the main valve and show everyone in the house.", True, "You may not be the one at home when it happens.")),
    ], [("main-valve", "Where do you look for a house's main water shutoff?", "Near where the pipe **enters**: by the meter, in the basement, crawl space or garage, or in a box by the street."),
        ("lever-across", "A lever handle stands across the pipe. Open or closed?", "**Closed.** Along the pipe means open.")])

    # ---------------------------------------------------------------- 2
    def tank(o=0): return [line("tk", "M60 40V200Q60 212 72 212H268Q280 212 280 200V40", 'white', 6), path("wa", box(64, 84, 212, 124, 8), 'mint', o=.45), line("ov", "M170 208V72", 'slate', 14), rectc("fl", 206, 206, 46, 9, 'coral', 4), line("fv", "M100 210V62", 'slate', 9), rectc("ft", 100, 88, 34, 22, 'amber', 8)]
    hiss = S("hiss", "Every few minutes the toilet hisses by itself", "A toilet tank cut open, with water, a float, an overflow tube and a flapper.",
        [tank(), t("l", 170, 246, "Inside the tank")],
        F("Nobody flushed, but the tank refills. Somewhere, water is slipping away, day and night."),
        F("A worn part here can waste thousands of gallons a year. The good news: it's usually a cheap rubber part, and you can swap it yourself.", {"l": {"text": "Lift the lid and look"}}))
    parts = S("parts", "Three parts do all the work", "The same tank with its flapper, float and overflow tube named.",
        [tank(), t("a", 206, 190, "Flapper", 'coral', o=0), t("b", 126, 78, "Float", 'amber', anchor='start', o=0), t("d", 182, 66, "Overflow tube", None, 13, anchor='start', o=0), flow("dn", 206, 214, [0, 36], 'mint', o=0), flow("up", 82, 70, [-2, 60], 'mint', o=0)],
        F("The **flapper** is a rubber lid over the drain hole. Flushing lifts it, and the water rushes into the bowl.", mix(on("a", "dn"), {"fl": {"rot": -40, "x": 214, "y": 192}, "wa": {"s": 1, "o": .3}, "a": {"y": 158}})),
        F("It drops shut again. The tank fills, and the **float** rises with the water until it turns the water off.", mix(off("dn"), on("b", "up"), {"fl": {"rot": 0, "x": 206, "y": 206}, "a": {"y": 190}, "wa": {"o": .45}})),
        F("If the float is set too high, extra water runs down the **overflow tube** into the bowl. That's better than your floor.", mix(on("d"), off("up")), "How high should the water be?", "Usually about an inch below the top of the overflow tube. Many tanks have a line marked inside."))
    dye = S("dye", "Which part is it? Ask the water.", "Colored water in the tank and a toilet bowl below it.",
        [line("tk", "M90 24V108Q90 118 100 118H240Q250 118 250 108V24", 'white', 5), path("wa", box(94, 52, 152, 62, 6), 'amber', o=.7), rectc("fl", 170, 116, 40, 8, 'coral', 4), path("bo", "M96 146H244Q240 214 190 222H150Q100 214 96 146Z", 'white'), path("bw", "M112 160H228Q222 200 184 208H156Q118 200 112 160Z", 'mint', o=.8), path("bc", "M112 160H228Q222 200 184 208H156Q118 200 112 160Z", 'amber', o=0), flow("lk", 170, 122, [0, 40], 'amber', o=0),
         t("l1", 290, 80, "Tank", None, 14), t("l2", 290, 190, "Bowl", None, 14)],
        F("Put a few drops of food coloring in the **tank**. Don't flush. Wait 10 minutes."),
        F("Color in the bowl? Then water is leaking past the **flapper**.", on("lk", "bc")),
        F("No color, but the tank is spilling into the overflow tube? Then the water is set too high, or the fill valve doesn't shut off.", off("lk", "bc")))
    c.lesson("toilet", "The toilet that never stops running", 8, "🚽", "After this you can find out why a toilet runs and fix it.", [hiss, parts,
        M("jobs", "Match the part to its job.", [("Flapper", "Lets water into the bowl"), ("Float", "Shuts the water off when full"), ("Overflow tube", "Keeps the tank from spilling")], "Three parts, three jobs."),
        dye,
        C("color", "After 10 minutes there's color in the bowl. Which part do you replace?", ["The flapper", "The float", "The whole toilet"], "The color could only get there past the flapper. Rubber stiffens with age and stops sealing.", ["A float set too high sends water down the overflow tube instead, and you'd see it spilling there.", "It's a rubber part that costs a few dollars."], pic=("dye", 0), after=on("lk", "bc")),
        O("swap", "Put a flapper swap in order.", ["Close the stop valve", "Flush to empty the tank", "Unhook the old flapper and its chain", "Hook on the new one", "Open the valve and test with dye"], "Leave a little slack in the chain. Too tight and the flapper can't close. Too loose and it gets caught underneath."),
        Z("rule", "Color in the bowl means the {{flapper}} leaks. Water spilling into the {{overflow tube}} means the {{float}} is set too high.", ["handle", "seat"], "Two leaks, two different fixes."),
        back(C("answer", "Why does a leaking toilet hiss only every few minutes?", ["The tank has to drop before the float opens the water", "The valve needs time to warm up", "The bowl fills and empties"], "It leaks slowly all the time. The float only notices once enough has gone.", ["Temperature has nothing to do with it.", "The bowl stays at the same level."], review=False)),
        P(C("jiggle", "You have to jiggle the handle to stop it running. What's the likely cause?", ["The chain is caught under the flapper", "The water pressure is low", "The bowl is clogged"], "Shorten or straighten the chain so that it can't slip under the rubber."), True),
        P(C("lowfloat", "The dye test is clear, but water trickles into the overflow tube. What do you try first?", ["Lower the float", "Replace the flapper", "Tighten the tank bolts"], "A small screw or clip sets its height.", ["The dye test just cleared the flapper.", "Those keep the tank on the bowl."])),
        P(N("waste", "A toilet leaks half a gallon a minute. How many gallons is that in an hour?", 30, "gallons", "60 minutes × ½ gallon = 30 gallons.", None, [(120, "Half of 60, not double.")])),
        P(C("floor-water", "Water sits on the floor around the base after every flush. Is it the flapper?", ["No, the seal under the toilet", "Yes, replace it", "No, the float is too low"], "The wax ring between toilet and floor has failed. The toilet has to come up to change it.", ["The flapper leaks into the bowl, never onto the floor.", "A low float only gives a weak flush."])),
        P(C("tablets", "Why do bleach tablets in the tank cause leaks?", ["They harden the rubber flapper", "They raise the water level", "They clog the overflow tube"], "The rubber sits in strong bleach all day and goes stiff.")),
        P(TF("tank-clean", "The water in the tank is clean, so it's fine to put your hand in.", True, "It's the same water that comes out of your tap. Only the bowl is dirty.")),
    ], [("dye-test", "How do you test a toilet for a silent leak?", "Food coloring in the **tank**, wait 10 minutes. Color in the bowl means the flapper leaks."),
        ("float-level", "How high should the water in a toilet tank stand?", "About **an inch below** the top of the overflow tube.")])

    # ---------------------------------------------------------------- 3
    def ub(): return [line("pp", "M40 60H130V190Q130 214 154 214H186Q210 214 210 190V120H330", 'slate', 34), line("wt", "M56 60H130V190Q130 214 154 214H186Q210 214 210 190V120H316", 'mint', 20, o=.8)]
    full = S("clog", "The sink fills up and doesn't drain", "A curved drain pipe with a plug of gunk in the bend.",
        [ub(), blob("cl", [(150, 204), (176, 200), (196, 206), (190, 222), (164, 226), (146, 218)], 'sand'), t("l", 60, 30, "Sink", None, 14), t("cx", 262, 200, "Clog", 'sand')],
        F("Somewhere past the drain there's a plug of hair, soap or grease. You push the plunger down, hard. Nothing."),
        F("The pushing isn't the part that matters most. And if air can get in, neither push nor pull does anything.", {"cl": {"x": 3}}))
    pull = S("pull", "Water won't squash", "A plunger over a drain. Pushing and pulling rocks the clog back and forth until it breaks up.",
        [ub(), path("cup", "M-34 14Q-34 -16 0 -18Q34 -16 34 14Z", 'coral', 52, 44), rectc("st", 52, 8, 9, 40, 'sand', 3), blob("cl", [(-26, -8), (0, -13), (24, -6), (20, 9), (-6, 13), (-28, 6)], 'sand', 172, 213), dots("bits", 0, [230, 110, 80, 20], 'sand', 4, 9),
         arrow("ps", 104, 24, [0, 30], 'amber', o=0), arrow("pu", 104, 54, [0, -30], 'amber', o=0), t("lb", 170, 30, "", 'amber', anchor='start')],
        F("Air is springy, water isn't. With water covering the cup, every push reaches the clog in full. So keep an inch or two of water in the sink.", {"cup": {"y": 50}, "st": {"y": 14}}),
        F("Push: the clog packs in a little.", mix(on("ps"), {"cup": {"y": 58}, "st": {"y": 24}, "cl": {"x": 180}, "lb": {"text": "Push"}})),
        F("**Pull**: suction yanks it back the other way. Rocking it back and forth is what breaks it up.", mix(on("pu"), off("ps"), {"cup": {"y": 44}, "st": {"y": 8}, "cl": {"x": 160}, "lb": {"text": "Pull"}})),
        F("After a dozen strokes, it lets go.", mix(off("pu"), {"cl": {"o": 0}, "bits": {"n": 9}, "lb": {"text": "Clear"}})))
    seal = S("seal", "Block the other opening", "A bathroom sink with an overflow hole that lets the push escape, then covered with a wet rag.",
        [path("bs", "M50 70H290Q284 170 200 182H140Q56 170 50 70Z", 'white'), path("wa", "M66 104H274Q262 160 198 168H142Q78 160 66 104Z", 'mint', o=.8), line("dr", "M170 182V250", 'slate', 26), line("of", "M262 92Q300 150 184 214", 'slate', 10), hole("oh", circ(8), 252, 90), path("cup", "M-34 14Q-34 -16 0 -18Q34 -16 34 14Z", 'coral', 170, 158), rectc("st", 170, 100, 9, 84, 'sand', 3), flow("es", 196, 206, [70, -104], 'amber', o=0), rectc("rg", 252, 90, 36, 24, 'sky', 8, o=0), t("l", 252, 58, "Overflow hole", 'amber', 14)],
        F("Bathroom sinks and tubs have a second hole near the rim. Your push goes down the drain and straight back out there.", on("es")),
        F("Hold a **wet rag** over it. Now all the force goes to the clog.", mix(off("es"), on("rg"), {"l": {"text": "Wet rag"}})))
    chem = S("chem", "Why not pour in drain cleaner?", "Two bottles, drain cleaner and bleach, with a warning cloud between them.",
        [rectc("b1", 80, 140, 60, 110, 'coral', 12), rectc("c1", 80, 76, 26, 20, 'white', 4), rectc("b2", 260, 140, 60, 110, 'sky', 12), rectc("c2", 260, 76, 26, 20, 'white', 4), t("l1", 80, 218, "Drain cleaner", None, 14), t("l2", 260, 218, "Bleach", None, 14), blob("cl", [(130, 110), (160, 80), (196, 88), (214, 118), (196, 150), (154, 152)], 'leaf', o=0), t("tx", 170, 122, "Toxic gas", 'ink', 14, o=0)],
        F("It's strong enough to burn skin and eyes. If it doesn't clear the clog, you now have a sink full of it. **Never plunge after using it**, because it splashes."),
        F("And **never mix cleaners**. Bleach with an acid or with ammonia makes a poisonous gas.", on("cl", "tx"), "What if it already happened?", "Get out into fresh air and leave the door open behind you. In the US, Poison Control answers day and night at 1-800-222-1222. Call 911 if anyone has trouble breathing."))
    c.lesson("clog", "Why the plunger works on the pull", 8, "🪠", "After this you can clear most clogged drains without chemicals.", [full, pull,
        C("why-water", "Why should water cover the plunger's cup?", ["Water passes on the push, air squashes", "Water softens the rubber", "Water dissolves the clog"], "Air in the cup acts like a spring and swallows your effort.", ["The rubber works fine dry. It's the air that's the problem.", "If water dissolved it, it wouldn't be there."], pic=("pull", 0)),
        seal,
        C("overflow", "You plunge a bathtub and nothing moves. Air hisses from the plate under the faucet. What now?", ["Cover that opening with a wet rag", "Push harder", "Let more water out"], "The hiss is your force escaping.", ["More force only means more hiss.", "You need water over the cup."], pic=("seal", 0)),
        chem,
        C("no-plunge", "Someone already poured drain cleaner in, and it didn't work. What do you do?", ["Don't plunge, and tell the plumber", "Plunge right away", "Add bleach to help it"], "Plunging splashes it into your face. A plumber needs to know what's in the pipe.", ["It would splash onto skin and eyes.", "Mixing cleaners can make a poisonous gas."]),
        O("steps", "Put it in order for a bathroom sink.", ["Take out the stopper and pull out any hair", "Cover the overflow hole with a wet rag", "Run water until it covers the cup", "Plunge about a dozen times, ending on a pull", "Run hot water to rinse"], "Hair on the stopper is the clog more often than not."),
        Z("rule", "Cover the cup with {{water}}, seal the {{overflow}}, and remember that the {{pull}} does as much as the push.", ["soap", "grease"], "Keep the air out and the pipe does the rest."),
        P(C("double", "A kitchen has two sinks side by side, on one drain. You plunge the left one. What about the right?", ["Plug its drain", "Fill it with soap", "Leave it open"], "Otherwise your push comes up on the other side."), True),
        P(C("snake", "Plunging doesn't help. What's the next tool?", ["A drain snake", "A hammer", "Drain cleaner"], "It's a long, bendy wire that hooks the clog or breaks it.", ["You'd crack the pipe.", "Then the next step, a snake or a plumber, gets dangerous."])),
        P(C("all-drains", "Every drain in the house backs up at the same time. Where's the clog?", ["In the main sewer line", "In each drain separately", "In the water meter"], "Stop using water and call a plumber. It can come up through the lowest drain.")),
        P(C("grease", "Why not pour hot bacon grease down the sink?", ["It cools and hardens in the pipe", "It boils the water", "It's bad for the plunger"], "Let it cool in a can, and throw it in the trash.")),
        P(TF("straw", "A drink through a straw rises because of the pull, just like a clog moves with the plunger.", True, "Lower the pressure on one side and the other side pushes it along.")),
        P(C("mix", "Which of these is safe with bleach?", ["Water", "Ammonia", "Vinegar"], "Ammonia and acids like vinegar both make poisonous gas with it.", ["Bleach and ammonia make a gas that damages your lungs.", "Vinegar is an acid, and acid plus bleach releases chlorine gas."])),
    ], [("plunge-water", "Why keep water over the plunger's cup?", "Water passes the push on. **Air squashes** and swallows it."),
        ("bleach-mix", "Which common cleaners must never be mixed with bleach?", "**Ammonia and acids**, like vinegar or some toilet cleaners. They make poisonous gas.")])

    # ---------------------------------------------------------------- 4
    def trap(): return [line("pp", "M110 20V150Q110 196 150 196Q190 196 190 150V120H330", 'slate', 34)]
    smell = S("smell", "The guest bathroom smells like a sewer", "A sink with a bent pipe under it.",
        [rect("sk", 60, 10, 100, 22, 'white', 8), trap(), line("wt", "M110 122V150Q110 196 150 196Q190 196 190 150V122", 'mint', 20, o=0), t("l", 262, 176, "Guest bathroom")],
        F("Nobody has used it for months. It's clean. Still, it smells."),
        F("The answer is in the strange bend under the sink. Every sink, tub, shower and floor drain has one.", {"l": {"text": "Why the bend?"}}))
    gas = S("seal", "A plug made of water", "A bent pipe holding water. Sewer gas from the right is stopped by the water. When the water dries up, the gas passes.",
        [trap(), line("wt", "M110 122V150Q110 196 150 196Q190 196 190 150V122", 'mint', 20), flow("g", 320, 120, [-112, 0], 'leaf', dot=True), flow("g2", 110, 150, [0, -120], 'leaf', dot=True, o=0), t("l1", 286, 92, "Sewer gas", 'leaf', 14), t("l2", 58, 160, "Water", 'mint', 14), t("lt", 150, 240, "The trap")],
        F("After every use, some water stays in the bend. This is the **trap**, and the water is a plug."),
        F("The pipe behind it leads to the sewer. Sewer gas can come this far and no farther."),
        F("Months without use, and the water **dries up**. Now nothing holds the gas back.", mix(off("wt", "l2"), on("g2"))),
        F("The fix: run the tap for a minute, and the trap is full again.", mix(on("wt", "l2"), off("g2")), "Is sewer gas dangerous?", "The smell is mostly hydrogen sulfide, and there can be methane, which burns. At household levels it's mostly a nuisance and a warning. If the smell stays after you refill the traps, have a plumber look."))
    clean = S("clean", "Opening the trap", "A trap held by two ring nuts, with a bucket under it.",
        [line("a", "M120 10V96", 'slate', 30), line("b", "M210 104H330", 'slate', 30), line("u", "M0 -26V24Q0 66 40 66Q84 66 84 24V6", 'white', 30, 120, 120), rectc("n1", 120, 92, 46, 20, 'amber', 5), rectc("n2", 206, 104, 20, 46, 'amber', 5), rect("bk", 96, 214, 128, 44, 'sky', 8), t("l1", 72, 97, "Nut", 'amber', 14, anchor='end'), ball("rg", 162, 236, 7, 'amber', o=0), t("l2", 284, 240, "Your ring", 'amber', 14, o=0)],
        F("Hair and rings end up here too. Stop using the sink and put a **bucket** underneath."),
        F("Turn the two large nuts counterclockwise by hand, or gently with pliers. The bend comes off, and the water drops into the bucket.", mix(on("rg", "l2"), {"u": {"y": 138, "o": .85}, "n1": {"y": 78}})),
        F("Clean it, put the washers back the way they were, and tighten the nuts **by hand**. Then run water and feel for drips.", mix(off("rg", "l2"), {"u": {"y": 120, "o": 1}, "n1": {"y": 92}})))
    c.lesson("trap", "Why there's a bend under every sink", 7, "🌀", "After this you can stop a sewer smell and open a trap.", [smell, gas,
        C("job", "What does the water in the trap do?", ["Blocks sewer gas", "Catches rings", "Slows the water down"], "Catching rings is a lucky side effect. The plug of water is the point.", ["It does that too, but nobody would plumb a house for it.", "It hardly slows it. It's there for the gas."], pic=("seal", 0, off("g")), after=on("g")),
        C("floor-drain", "The basement floor drain smells. What do you try first?", ["Pour a bucket of water in it", "Tape it shut", "Pour in drain cleaner"], "Floor drains dry out because nobody uses them.", ["Then it can't drain when the basement floods.", "There's no clog, only a dry trap."]),
        clean,
        O("steps", "Your ring went down the sink. Put the steps in order.", ["Turn off the tap", "Put a bucket under the trap", "Loosen the two nuts", "Empty the bend into the bucket", "Put it back and check for drips"], "Water off first. More water could wash the ring past the trap."),
        Z("rule", "A bend called a {{trap}} holds {{water}} that keeps {{sewer gas}} out. If it smells, run the tap.", ["vent", "air"], "Dry trap, open door for the smell."),
        back(C("answer", "So why did the unused bathroom smell?", ["The water in its trap dried up", "The pipes were clogged", "Mold grew in the sink"], "Months without use. A minute of running water fixes it.", ["A clog keeps water in, so it wouldn't dry out.", "Mold smells musty, not like a sewer."], review=False)),
        P(C("oil", "A house will stand empty all summer. How do you slow the drying in a drain?", ["Pour a little cooking oil on top of the water", "Leave the lights off", "Stuff a towel down the drain"], "Oil floats and barely evaporates, so it works like a lid.")),
        P(C("gurgle", "A sink gurgles when the toilet is flushed. What's pulling at its trap?", ["Suction in the drain pipe", "Pressure from the tap", "Heat from the pipe"], "Drains need air from a vent pipe on the roof. If it's blocked, the rushing water sucks at the traps.")),
        P(C("no-sink", "Someone wants to put in a sink with a straight pipe to the drain. What goes wrong?", ["Sewer gas comes into the room", "The water runs too slowly", "The tap loses pressure"], "No bend, no water plug.", ["A straight pipe runs faster, if anything.", "The tap is on the supply side."]), True),
        P(C("tighten", "Why tighten the trap's nuts by hand?", ["Too much force cracks plastic", "Tools make them leak at once", "So it's easy to remove"], "Hand-tight, then test. A small extra turn if it drips.")),
        P(TF("toilet-trap", "The water standing in a toilet bowl does the same job.", True, "A toilet has its trap built in. The water you see is the plug.")),
        P(C("flush-smell", "A smell comes only from the shower you never use. What's the plan?", ["Run it for a minute each month", "Replace the shower head", "Seal the window"], "It keeps the trap full.")),
    ], [("trap-job", "Why is there a U-shaped bend under every sink?", "It holds a **plug of water** that keeps sewer gas out of the room."),
        ("dry-trap", "An unused bathroom smells of sewer. What's the quickest fix?", "**Run the water** for a minute to refill the dry trap.")])

    # ---------------------------------------------------------------- 5
    dripS = S("drip", "Drip. Drip. Drip.", "A faucet with a drop falling from it into a bucket.",
        [line("fc", "M60 200V90Q60 50 110 50H170Q196 50 196 80V96", 'slate', 26), rectc("hd", 60, 70, 50, 14, 'white', 6), drop("d", 196, 124, 9), rect("bk", 150, 200, 94, 46, 'sky', 8), t("l", 280, 130, "1 drip a second", None, 13)],
        F("A faucet that drips once a second wastes more than 3,000 gallons a year.", {"d": {"y": 180}}),
        F("Turning the handle harder doesn't help for long. It wears out the very part that's failing.", {"l": {"text": "Harder?"}}))
    inside = S("inside", "What stops the water", "A cut through a faucet valve. A rubber washer presses on a seat. When worn, water slips past.",
        [line("in", "M170 250V176", 'slate', 40), line("inw", "M170 250V182", 'mint', 24), line("ou", "M196 140H320", 'slate', 30), line("ouw", "M196 140H320", 'mint', 14, o=0), rect("bd", 124, 112, 92, 66, 'slate', 10), hole("cv", box(136, 122, 68, 52, 6)), rectc("ws", 170, 164, 50, 12, 'coral', 5), rectc("sm", 170, 96, 12, 120, 'white', 4), rectc("hn", 170, 34, 84, 14, 'white', 6), ball("nk", 190, 166, 5, 'ink', o=0), flow("lk", 194, 160, [100, -20], 'mint', o=0),
         t("l1", 66, 168, "Rubber", 'coral', 14), t("l2", 66, 220, "Water in", 'mint', 14)],
        F("Inside every faucet, something soft presses against something hard. Here, a rubber washer sits on the pipe's opening."),
        F("Open the handle and it lifts. Water flows.", {"ws": {"y": 144}, "sm": {"y": 76}, "hn": {"y": 14}, "ouw": {"o": 1}}),
        F("After years, the rubber is worn. Even closed, a little gets past. **Replace the soft part and the drip stops.**", {"ws": {"y": 164}, "sm": {"y": 96}, "hn": {"y": 34}, "ouw": {"o": 0}, "nk": {"o": 1}, "lk": {"o": 1}}, "My faucet has one lever.", "Most newer faucets use a **cartridge** instead: one plug-in piece with its rubber seals built in. You pull out the old one and push in the same model. The idea is the same."))
    work = S("work", "The job, without the disaster", "A sink with a rag in the drain, two closed stop valves below, and parts laid out in a row.",
        [rect("sk", 60, 100, 220, 26, 'white', 8), line("a", "M120 126V180", 'mint', 10), line("b", "M220 126V180", 'mint', 10), rectc("v1", 120, 190, 40, 10, 'amber', 4), rectc("v2", 220, 190, 40, 10, 'amber', 4), t("lv", 170, 228, "Hot and cold stop valves", 'amber', 14), rectc("rg", 170, 98, 54, 18, 'sky', 8, o=0), t("lr", 170, 76, "Rag in the drain", 'sky', 14, o=0), rectc("p1", 80, 40, 30, 12, 'slate', 4, o=0), rectc("p2", 130, 40, 16, 16, 'slate', 4, o=0), rectc("p3", 176, 40, 34, 10, 'slate', 4, o=0), rectc("p4", 226, 40, 20, 14, 'coral', 6, o=0), t("lp", 170, 16, "Laid out in order", None, 14, o=0)],
        F("Close **both** stop valves under the sink. Then open the faucet to let the pressure out."),
        F("Put a rag in the drain. The one screw you drop will head straight for it.", on("rg", "lr")),
        F("Take a photo at every stage, and lay the parts in a row as they come off. Then take the old washer or cartridge to the store and match it.", on("p1", "p2", "p3", "p4", "lp")))
    c.lesson("drip", "The faucet that drips all night", 7, "💦", "After this you can stop a dripping faucet.", [dripS, inside,
        C("soft", "Why does the faucet drip even when it's closed?", ["The soft seal is worn", "The water pressure rose", "The spout is dirty"], "Rubber hardens and wears. Water finds the gap.", ["Pressure pushes harder at the gap, but a good seal holds it.", "A dirty spout sprays sideways. It doesn't drip."], pic=("inside", 0), after=on("nk", "lk")),
        C("lever", "Your faucet has a single lever. What's probably inside?", ["A cartridge", "A wheel valve", "Two washers and a spring clock"], "One piece with its seals built in. Match the brand and model.", ["That's the big shutoff kind, not a faucet part.", "No such thing. A cartridge does it all."]),
        work,
        O("steps", "Put the repair in order.", ["Close both stop valves", "Open the faucet to release the pressure", "Put a rag in the drain", "Take out the worn part", "Match it at the store", "Put it back together and open the valves slowly"], "Slowly, so that you can stop at the first sign of a leak."),
        C("forgot", "You closed the valves and the faucet still runs a little when opened. Why open it at all?", ["To let out the pressure in the pipe", "To check the color", "To rinse the drain"], "Take it apart under pressure and you get a face full of water.", ["The color tells you nothing here.", "The drain doesn't matter for this."], review=False),
        Z("rule", "A drip means a worn {{seal}}. Shut off the water {{below}} the sink, block the {{drain}}, and match the part.", ["handle", "window"], "It's nearly always the soft part."),
        back(C("answer", "It drips. Turn the handle harder?", ["No, that wears the seal faster", "Yes, until it stops", "Yes, but only at night"], "More force crushes the worn rubber against the seat.", ["It stops for a day, then drips worse.", "The seal doesn't know what time it is."], review=False)),
        P(C("hot", "The spout drips, and the drips are hot. Which side is worn?", ["The hot side", "The cold side", "Both"], "With two handles, the temperature tells you which seal to change.")),
        P(C("showerhead", "A shower drips for a minute after you turn it off, then stops. Is something broken?", ["No, the pipe is just emptying", "Yes, replace the cartridge", "Yes, the drain is clogged"], "Water left above the valve runs out. Only a drip that never ends is a worn seal.")),
        P(C("weak", "The faucet doesn't drip, but the stream is weak. Where do you look first?", ["The screen at the tip", "The drain", "The seal"], "The little screen, called an aerator, catches grit. Unscrew it and rinse it.", ["The drain takes water away. It can't weaken the stream.", "A worn seal lets water through, it doesn't hold it back."]), True),
        P(C("photo", "Why take photos as you go?", ["To put it back in the right order", "For the store's records", "To prove it was broken"], "A cartridge that goes in the wrong way around can swap hot and cold.")),
        P(C("stuck", "The stop valve under the sink won't close. What now?", ["Use the main valve", "Work quickly", "Skip the washer"], "Then replace the stuck stop valve too.")),
        P(TF("freezer", "A refrigerator door that won't seal is the same kind of problem: a worn soft part.", True, "Doors, jars, faucets: a soft ring against something hard.")),
    ], [("drip-cause", "What usually makes a faucet drip?", "A worn **soft seal**: a rubber washer, or the seals on a cartridge."),
        ("both-stops", "Before opening up a faucet, what do you do after closing both stop valves?", "**Open the faucet** to let the pressure out, and block the drain.")])

    # ---------------------------------------------------------------- 6
    burst = S("burst", "It froze last night. The pipe burst in the morning.", "A pipe in an outside wall with frost on it.",
        [line("p", "M0 130H340", 'slate', 46), line("w", "M0 130H340", 'mint', 30), rect("ic", 110, 115, 90, 30, 'white', 8, o=0), t("l", 170, 60, "10 degrees outside", 'sky')],
        F("Water swells by about a tenth when it turns to ice. So ice splits the pipe, right?"),
        F("Nearly. But pipes usually split **somewhere else**, not where the ice is. Why?", on("ic")))
    press = S("press", "The squeeze is between the ice and the tap", "A pipe with ice in the middle and a closed tap at the right. The water trapped between them is squeezed until the pipe splits.",
        [line("p", "M0 130H262", 'slate', 46), line("w1", "M0 130H100", 'mint', 30), line("w2", "M150 130H262", 'mint', 30), rectc("ic", 126, 130, 60, 30, 'white', 8), rectc("tp", 282, 130, 34, 62, 'amber', 8), arrow("a1", 170, 130, [44, 0], 'coral', o=0), t("tl", 282, 182, "Closed tap", 'amber', 14), t("il", 126, 96, "Ice", 'white', 14), t("pl", 214, 88, "Trapped water", 'coral', 14, o=0), line("cr", "M212 106L220 118L210 130L222 154", 'ink', 5, o=0), flow("sp", 216, 154, [6, 80], 'mint', o=0), flow("dr", 292, 162, [0, 70], 'mint', o=0)],
        F("Ice grows along the pipe like a cork. Behind it is a closed tap. The water in between is **trapped**.", on("pl")),
        F("The growing ice squeezes that water. Water doesn't squash, so the pressure climbs and climbs.", mix(on("a1"), {"ic": {"s": 1.25}})),
        F("The pipe splits at its weakest spot. And you don't notice until it **thaws** and the water runs.", mix(on("cr", "sp"), {"a1": {"o": 0}})),
        F("Now leave the tap open a trickle. The squeezed water has a way out, and the pressure never builds.", mix(off("cr", "sp", "tl"), on("dr"), {"pl": {"text": "No pressure"}, "ic": {"s": 1}}), "Doesn't moving water freeze?", "It can, only later. A trickle brings in slightly warmer water. But the relief from an open tap is what saves the pipe, even if ice does form."))
    thaw = S("thaw", "Thawing it safely", "A frozen pipe, an open tap, and warm air moving from the tap toward the ice.",
        [line("p", "M0 90H262", 'slate', 40), rectc("ic", 90, 90, 90, 26, 'white', 8), rectc("tp", 282, 90, 34, 56, 'amber', 8), rectc("hd", 200, 170, 60, 26, 'sky', 10), rectc("hh", 214, 194, 16, 36, 'sky', 5), arrow("h", 176, 154, [-30, -30], 'amber'), t("l", 268, 178, "Hair dryer", 'sky', 13, anchor='start'), flow("dr", 292, 120, [0, 50], 'mint', o=0), flame("fl", 90, 176, 1, o=0), cross("x", 90, 176, 24, o=0)],
        F("Open the tap first, so the melting water and steam can get out."),
        F("Warm the pipe with a hair dryer, a heating pad or hot towels. **Start near the tap** and work toward the ice.", {"hd": {"x": 160}, "hh": {"x": 174}, "h": {"x": 136}, "l": {"x": 200, "y": 202}, "ic": {"s": .7}, "dr": {"o": 1}}),
        F("**Never use a torch or any open flame.** It can boil the water inside so the pipe explodes, and it sets walls on fire.", on("fl", "x"), "Electric dryer near water?", "Stay dry yourself, don't stand in water, and plug it into an outlet with a test button, a GFCI. You'll meet those in the next unit. If a pipe has already split, shut off the water instead."))
    c.lesson("frozen", "Why a frozen pipe bursts", 8, "🧊", "After this you can keep pipes from bursting in a freeze, and thaw one safely.", [burst, press,
        C("where", "Where does a frozen pipe usually split?", ["Between the ice and the closed tap", "Right in the middle of the ice", "At the water meter"], "That's where the trapped water is squeezed.", ["Ice can grow along the pipe there. The trapped water can't go anywhere.", "The water there can be pushed back into the street main."], pic=("press", 0, off("pl")), after=mix(on("a1", "cr", "pl"))),
        C("drip", "How does a dripping tap save the pipe?", ["It lets the pressure out", "It keeps the tap from sticking", "It heats the pipe"], "No trapped water, no burst.", ["The tap isn't what fails.", "The trickle warms it a little, but the open end is what counts."], pic=("press", 1), after=mix(on("dr"), off("a1", "tl"), {"ic": {"s": 1}, "pl": {"text": "No pressure"}})),
        thaw,
        C("start", "Why start warming near the tap?", ["Melted water can run out", "The tap is the coldest part", "It's easier to reach"], "Start in the middle and you trap water between two plugs of ice.", ["The coldest part is where the ice is.", "Sometimes, but that isn't the reason."], pic=("thaw", 0)),
        O("night", "A deep freeze is coming tonight. Put these in order, outdoors to indoors.", ["Unhook the garden hose", "Close the outdoor tap's inside valve", "Open cabinet doors under sinks on outside walls", "Let those taps trickle"], "Open doors let warm room air reach the pipes. Keep the heat at the same setting day and night."),
        Z("rule", "Ice {{traps}} water against a closed tap. An {{open}} tap lets the pressure out, and you never thaw with a {{flame}}.", ["frozen", "towel"], "Pressure breaks the pipe, not the ice itself."),
        back(C("answer", "Why did the water only pour out in the morning?", ["The ice had been plugging the split", "Pipes only break in daylight", "The pressure was lower at night"], "It split at night. The thaw pulled the cork.", ["The time of day doesn't matter. The thaw does.", "It was at its highest while the ice was growing."], review=False)),
        P(C("away", "You leave for a week in January. How low can the heat go?", ["No lower than 55 °F", "Off, nobody's home", "40 °F is plenty"], "Pipes in outside walls are much colder than the room.", ["Then the pipes freeze and nobody is there to notice.", "The room may be 40, but inside the wall it can be below freezing."]), True),
        P(C("bottle", "A full glass bottle cracks in the freezer. A half-full plastic one doesn't. Why?", ["It has room for the ice to grow", "Plastic keeps the water warm", "Less water doesn't freeze"], "Give the ice space and nothing breaks.")),
        P(C("hose", "Why unhook the garden hose before winter?", ["It traps water in the tap", "Hoses attract frost", "It weighs down the tap"], "Trapped water freezes back into the pipe inside your wall.")),
        P(C("no-water", "On a freezing morning only the kitchen tap is dry. The other taps run. What happened?", ["Its pipe is frozen", "The main valve is closed", "The heater is broken"], "Open that tap, find the cold stretch, and warm it from the tap end.")),
        P(TF("torch", "A propane torch is fine for thawing if you keep it moving.", False, "No open flames at all. Walls catch fire from inside, where you can't see it.")),
        P(C("split-found", "You find a split, still frozen shut. What first?", ["Close the main valve", "Warm it quickly", "Tape it"], "Shut off the water before the ice lets go.")),
    ], [("burst-spot", "What actually bursts a frozen pipe?", "The **pressure of water trapped** between the ice and a closed tap."),
        ("thaw-how", "How do you thaw a frozen pipe?", "Open the tap, then warm it with a hair dryer or hot towels, **from the tap toward the ice**. Never a flame.")])

    # ---------------------------------------------------------------- 7
    hot = S("hot", "How hot is too hot?", "A thermometer beside a faucet, at 140 degrees.",
        [line("tb", "M70 40V180", 'white', 30), line("tr", "M70 176V84", 'coral', 14), ball("bb", 70, 200, 26, 'coral'), t("n", 150, 90, "140 °F", 'coral', 26, anchor='start'), t("m", 150, 120, "", None, 16, anchor='start')],
        F("Your water heater has a dial. Turn it up and the shower lasts longer. So why not turn it all the way?"),
        F("At 140 °F, water can burn an adult's skin deeply in about **6 seconds**.", {"m": {"text": "Bad burn in 6 seconds"}}))
    times = S("times", "Twenty degrees make a big difference", "Bars showing how long until a deep burn: 2 seconds at 150, 6 seconds at 140, 30 seconds at 130, 5 minutes at 120.",
        [t("a", 60, 52, "150 °F", 'coral', 16), t("b", 60, 102, "140 °F", 'coral', 16), t("d", 60, 152, "130 °F", 'amber', 16), t("e", 60, 202, "120 °F", 'mint', 16),
         rect("ra", 104, 38, 8, 20, 'coral', 4), rect("rb", 104, 88, 14, 20, 'coral', 4), rect("rd", 104, 138, 44, 20, 'amber', 6, o=0), rect("re", 104, 188, 226, 20, 'mint', 8, o=0),
         t("ta", 122, 53, "2 seconds", None, 15, anchor='start'), t("tb", 128, 103, "6 seconds", None, 15, anchor='start'), t("td", 158, 153, "30 seconds", None, 15, anchor='start', o=0), t("te", 217, 203, "5 minutes", 'ink', 15, o=0), t("n", 170, 240, "Time to a deep burn, for most adults", 'slate', 13)],
        F("Hotter water burns much faster. At 150 °F you have two seconds."),
        F("At **120 °F** it takes about five minutes. That's time to pull your hand away.", on("rd", "td", "re", "te"), "And for children?", "Their skin is thinner, so they burn faster at every temperature. Test a bath with your wrist or elbow, and run the cold water last."),
        F("So 120 °F is the setting that the US product safety agency recommends for homes.", None, "Isn't there a germ that likes warm tanks?", "Yes, Legionella. It grows in warm, still water, and hotter tanks hold it back. If someone at home has a weak immune system, ask a doctor. A plumber can set the tank hotter and fit a mixing valve that keeps the taps at a safe temperature."))
    tankS = S("tank", "The valve that keeps it from exploding", "A water heater with a pipe running down its side from a small lever valve.",
        [rect("tk", 100, 40, 110, 190, 'slate', 26), path("w", box(108, 70, 94, 152, 18), 'coral', o=.45), line("in", "M130 40V6", 'sky', 10), line("ou", "M180 40V6", 'coral', 10), rectc("tp", 222, 70, 30, 16, 'amber', 5), line("dp", "M232 78V224", 'white', 9), t("l", 250, 66, "Relief valve", 'amber', 13, anchor='start'), t("l2", 250, 160, "Drain pipe", None, 13, anchor='start'), flow("fl", 232, 90, [0, 130], 'mint', o=0), t("c", 96, 20, "Cold in", 'sky', 13, anchor='end'), t("h", 196, 20, "Hot out", 'coral', 13, anchor='start')],
        F("Heated water swells. If the thermostat ever sticks, the pressure in a sealed tank keeps rising."),
        F("The **relief valve** opens before that gets dangerous, and lets the water out through the pipe on the side.", on("fl")),
        F("Never plug or cap that pipe, even if it drips. A drip means something is wrong, so have it looked at.", {"fl": {"o": 0}}))
    c.lesson("hot-water", "How hot should the water be?", 7, "🌡️", "After this you can set a water heater safely and know its warning signs.", [hot, times,
        C("set", "Where do you set the dial?", ["About 120 °F", "About 140 °F", "As hot as it goes"], "Hot enough for showers and dishes, slow enough to pull away.", ["Six seconds is too quick for a child or an older person.", "Two seconds to a deep burn, and a higher bill."]),
        N("how-much", "Water at 140 °F burns in 6 seconds. At 130 °F it takes 30. How many times longer is that?", 5, "times", "30 ÷ 6 = 5. Ten degrees buys you five times as long.", None, [(24, "That's the difference in seconds. Ask how many sixes fit in 30.")], review=False),
        tankS,
        C("plug", "The pipe on the side of the heater drips now and then. What do you do?", ["Have it checked, and leave it open", "Screw a cap on it", "Turn the heat up"], "That pipe is the tank's safety exit.", ["A capped relief valve can turn the tank into a bomb.", "More heat means more pressure."], pic=("tank", 0)),
        Z("rule", "Set the heater to {{120}} degrees, and never {{cap}} the relief valve's pipe.", ["160", "clean"], "Two rules that prevent the two big accidents."),
        O("measure", "You want to know how hot your water really is. Put the steps in order.", ["Open the hot tap nearest the heater", "Wait three minutes", "Hold a cooking thermometer in the stream", "Adjust the dial a little", "Check again the next day"], "Dials are rough. The thermometer at the tap tells the truth."),
        back(C("answer", "Showers run cold too fast. Is turning it up a good fix?", ["No, it raises the burn risk", "Yes, it's what the dial is for", "Yes, but only in winter"], "Try a low-flow shower head, or have the heater checked for sediment or a failed part.", ["It also shortens the time to a burn from minutes to seconds.", "A burn takes the same few seconds in winter."], review=False)),
        P(C("sink-order", "You fill a bath for a child. Which water do you run last?", ["Cold", "Hot", "It doesn't matter"], "Then the spout is cool, and there's no hot layer."), True),
        P(C("rumble", "The heater rumbles and pops. What's usually inside?", ["A layer of minerals at the bottom", "Air from the taps", "Loose screws"], "Water trapped under the crust boils. Flushing the tank once a year keeps it thin.")),
        P(C("rotten-elec", "You need to turn off an electric water heater. Where?", ["At its breaker", "At the relief valve", "At the shower"], "Turn the power off before draining the tank, or the heating rods burn out in the empty tank.")),
        P(C("coffee", "Fresh coffee is around 160 °F. What does that tell you?", ["A spill can burn almost at once", "It's safe to spill", "Burns need boiling water"], "Water burns long before it boils.")),
        P(TF("same-120", "At 120 °F, water can never burn you.", False, "It takes minutes instead of seconds, but a person who can't move away can still be burned.")),
        P(C("wet-floor", "There's a puddle under the heater, and the tank's own wall is wet. What's likely?", ["The tank has rusted through", "The dial is set too low", "The trap is dry"], "A leaking tank can't be patched. Shut off its water and power or gas, and plan a new one.")),
    ], [("heater-120", "What temperature should a home water heater be set to?", "About **120 °F**. At 140 °F, water can cause a deep burn in 6 seconds."),
        ("relief-valve", "What is the pipe on the side of a water heater for?", "It carries water from the **relief valve**, which keeps the tank from bursting. Never cap it.")])

    # ---------------------------------------------------------------- 8
    call = S("call", "A friend calls. There's water everywhere.", "A house with water on the floor and three question marks.",
        [house("h", 170, 214, 220, 120, 'deep', 56), rect("w", 62, 196, 216, 18, 'mint', 4), rectc("tk", 100, 170, 30, 50, 'slate', 8), rectc("sk", 170, 160, 60, 16, 'white', 6), rectc("to", 238, 170, 34, 30, 'white', 8), t("a", 100, 132, "Heater", None, 13), t("b", 170, 142, "Sink", None, 13), t("d", 238, 142, "Toilet", None, 13)],
        F("They just moved in, and it's the coldest week of the year. There's water on the bathroom floor, and it's spreading."),
        F("You're on the phone, an hour away. You have to work it out with questions."))
    c.lesson("water-mix", "A friend calls. There's water everywhere.", 6, "📞", "A mixed review of the whole unit, told as one phone call.", [call,
        C("first", "What do you tell them to do first?", ["Close the main water valve", "Find where it's coming from", "Start mopping"], "Stop the water, then play detective.", ["Good question, but every minute adds gallons. Close it first.", "It comes in faster than they can mop."], pic=("call", 1), variants=[{"prompt": "Water is spreading over a bathroom floor and nobody knows why. What comes first?"}]),
        Q(C("where-valve", "They ask where it is. Where do you send them?", ["To where the pipe enters the house", "To the kitchen drain", "To the breaker panel"], "By the meter, in the basement, crawl space or garage.", ["Drains take water out. The valve is on the way in.", "That's for electricity."])),
        Q(C("lever", "“There's a lever. It's lying along the pipe.” Is it closed?", ["No, turn it across the pipe", "Yes, leave it", "Yes, but turn it back a bit"], "Along the pipe is open.", ["Along means the water is flowing.", "It isn't closed at all yet."])),
        C("cause", "The split is in the outside wall, where it's coldest. What happened?", ["The pipe froze and pressure split it", "The drain clogged", "The faucet's washer wore out"], "Ice trapped water against a closed tap.", ["A clog backs up in a sink. It doesn't split a wall pipe.", "A worn washer drips from the spout."], pic=("call", 1), variants=[{"prompt": "On the coldest morning of the year, a pipe in an outside wall splits. What happened?"}]),
        O("tonight", "A pipe has split, and it'll freeze again tonight. Put the plan in order.", ["Repair the split", "Open the main valve slowly and check", "Open the cabinet doors on outside walls", "Leave a trickle running", "Keep the heat steady all night"], "Repair, test, then protect."),
        Z("rule", "First shut the {{water}} off, then find the {{cause}}, then keep it from happening {{again}}.", ["heat", "tap"], "It works for any leak."),
        P(C("dye", "“And the toilet hisses at night.” What test do you suggest?", ["Food coloring in the tank", "Bleach in the bowl", "A plunger"], "Color in the bowl after 10 minutes means the flapper leaks.")),
        P(C("smell", "“The basement shower smells like a sewer.” Nobody uses it. What do you say?", ["Run it for a minute", "Pour in drain cleaner", "Close the main"], "Its trap is dry.")),
        P(C("slow", "“The tub drains slowly.” What do they need besides the plunger?", ["A wet rag for the overflow", "Bleach", "A wrench"], "Seal the second opening, or the push escapes.")),
        P(C("dial", "“The shower is too cool, so I set the heater to 150.” What do you say?", ["Turn it back to 120", "Good idea in winter", "Go to 160"], "At 150 °F a deep burn takes two seconds.")),
        P(C("drip2", "“The faucet drips, but only hot water.” What's worn?", ["The hot side's seal", "The cold side's seal", "The drain"], "Close both stop valves, and replace that washer or the cartridge.")),
        P(N("hour", "Their toilet leaks half a gallon a minute. How many gallons in two hours?", 60, "gallons", "120 minutes × ½ = 60 gallons.", None, [(30, "That's one hour.")])),
    ], [("leak-order", "A leak, any leak. What are the three steps, in order?", "Shut the **water** off, find the **cause**, prevent the next one.")])
