"""Home repair, unit 3: Electricity."""
from kit import *


def build(c):
    c.unit("power", "Electricity", "Breakers, outlets and switches, and the one check that keeps you alive.")

    # ---------------------------------------------------------------- 1
    trip = S("trip", "The heater and the hair dryer together. Click. Dark.", "A heater and a hair dryer plugged into one circuit. The breaker trips.",
        [outlet("o", 60, 120), rectc("ht", 170, 70, 84, 50, 'amber', 8), t("lh", 170, 115, "Heater", None, 14), rectc("hd", 170, 170, 70, 26, 'coral', 10), t("ld", 170, 204, "Hair dryer", None, 14), line("w1", "M88 100H128", 'coral', 4), line("w2", "M88 140Q110 170 134 170", 'coral', 4), rectc("bk", 286, 120, 44, 84, 'slate', 8), rectc("sw", 286, 102, 20, 32, 'mint', 5), t("lb", 286, 186, "Breaker", None, 14)],
        F("Each one alone is fine. Together, the whole room goes dark.", {"sw": {"y": 138}, "ht": {"o": .4}, "hd": {"o": .4}}),
        F("Nothing is broken. A switch called a **circuit breaker** just did its job. What job is that?"))
    heat = S("heat", "Wires are like water pipes", "A wire carrying more and more current gets hot.",
        [line("w", "M20 120H320", 'slate', 20), flow("f", 34, 120, [270, 0], 'amber', dot=True, count=3), line("hw", "M20 120H320", 'coral', 26, o=0), t("a", 170, 80, "Current, in amps", 'amber'), t("b", 170, 170, "Wire in the wall", 'slate'), flame("fl", 170, 206, .9, 'coral', o=0)],
        F("Electricity flowing through a wire is called **current**. It's measured in **amps**."),
        F("More current makes the wire warmer. Too much, for too long, and it can set the wall on fire.", mix(on("hw", "fl"), {"b": {"o": 0}})),
        F("The breaker watches the current. Past the limit, usually **15 or 20 amps**, it switches off before the wire gets dangerous.", mix(off("hw", "fl"), {"b": {"o": 1, "text": "Breaker: off at 15 amps"}})))
    math_ = S("math", "How much fits on one circuit?", "A 1,800-watt bar filled with a heater of 1,500 watts and a dryer that doesn't fit.",
        [t("e1", 170, 36, "amps × volts = watts", 'mint', 19), t("e2", 170, 70, "15 × 120 = 1,800 watts", None, 18, o=0), line("bx", box(30, 110, 230, 50, 8), 'white', 3, o=0), rect("h", 33, 113, 188, 44, 'amber', 6, o=0), t("hl", 126, 142, "Heater 1,500", 'ink', 15, o=0), rect("d", 224, 113, 110, 44, 'coral', 6, o=0), t("dl", 284, 184, "Dryer 1,500", 'coral', 14, o=0), t("lm", 145, 196, "Limit 1,800", None, 14, o=0)],
        F("Labels show **watts**, how much power something uses. In American homes, ordinary outlets give 120 **volts**, the push behind the current."),
        F("So a 15-amp circuit can carry 15 × 120 = **1,800 watts**.", on("e2", "bx", "lm")),
        F("A space heater takes 1,500 of them, all by itself.", on("h", "hl")),
        F("Add a 1,500-watt hair dryer and you need 3,000. Click.", on("d", "dl"), "How full is too full?", "For things that run for hours, like heaters, electricians plan for no more than 80% of the limit. That's 1,440 watts on a 15-amp circuit, so a big heater really wants a circuit to itself."))
    c.lesson("breaker", "Why the heater and the hair dryer trip the breaker", 8, "⚡", "After this you can work out what fits on one circuit and reset a breaker.", [trip, heat,
        C("protects", "What does a breaker protect?", ["The wires, from overheating", "The appliances, from wear", "You, from every shock"], "It guards the wire in the wall. For shocks there's another device, and that's the next lesson.", ["The appliances are fine. It's the wire that carries the total.", "A deadly shock is far too small to trip a breaker."], pic=("heat", 0)),
        math_,
        N("fit", "A 15-amp circuit carries 1,800 watts. A heater uses 1,500. How many watts are left?", 300, "watts", "1,800 − 1,500 = 300 watts. Enough for a few lamps, not for a hair dryer.", None, [(3300, "Subtract. The heater uses up part of the 1,800.")]),
        N("amps", "A kettle uses 1,200 watts at 120 volts. How many amps is that?", 10, "amps", "Watts ÷ volts: 1,200 ÷ 120 = 10 amps.", None, [(100, "One zero too many: 1,200 ÷ 120 = 10.")]),
        O("reset", "The breaker has tripped. Put the steps in order.", ["Unplug something big", "Find the breaker that sits out of line", "Push it firmly to OFF", "Push it to ON"], "A tripped breaker stops in the middle. It has to go all the way off before it will stay on."),
        Z("rule", "Watts = amps × {{volts}}. A {{breaker}} switches off before the {{wires}} overheat.", ["lamps", "outlet"], "It's a warning, not a nuisance."),
        back(C("answer", "How do you run both the heater and the dryer?", ["On two different circuits", "On one power strip", "With a bigger breaker"], "Usually a different room does it.", ["Same circuit, same total. And a heater can melt a power strip.", "Then the wire overheats before the breaker reacts. That's how house fires start."], review=False)),
        P(C("again", "You unplug everything, reset the breaker, and it trips at once. What now?", ["Leave it off and call an electrician", "Hold it in the ON position", "Swap in a 30-amp breaker"], "With nothing plugged in, the fault is in the wiring itself.", ["Modern breakers trip anyway, and you shouldn't stand there testing it.", "That removes the only protection the wire has."]), True),
        P(C("strip", "Why plug a space heater straight into the wall?", ["Its steady high current overheats strips and cords", "It needs the ground wire", "Cords make it slower"], "Thin cords and cheap contacts get hot enough to burn.")),
        P(N("twenty", "A kitchen circuit has 20 amps at 120 volts. How many watts can it carry?", 2400, "watts", "20 × 120 = 2,400.", None, [(1800, "That's a 15-amp circuit.")])),
        P(C("kitchen", "The toaster and the microwave trip the breaker together. Best habit?", ["Use one after the other", "Turn both to low", "Unplug the fridge"], "Each needs around 1,000 watts or more.")),
        P(C("lights-dim", "The lights dim whenever the vacuum starts. What does that suggest?", ["They share a circuit", "The bulbs are old", "The vacuum is broken"], "A brief dip is common. If lights flicker for no reason, have the wiring checked.")),
        P(TF("bigger", "If a breaker trips often, swapping in a larger one solves it.", False, "The breaker is matched to the thickness of the wire. A larger one lets the wire overheat.")),
    ], [("watts", "How do you work out watts from amps and volts?", "**Amps × volts.** A 15-amp circuit at 120 volts carries 1,800 watts."),
        ("breaker-job", "What does a circuit breaker protect?", "The **wires** in the wall from overheating. It won't save you from a shock.")])

    # ---------------------------------------------------------------- 2
    def loop(): return [rectc("g", 60, 130, 60, 100, 'white', 10), rectc("bt", 60, 122, 24, 12, 'coral', 3), rectc("br", 60, 140, 24, 12, 'ink', 3), rectc("ap", 280, 130, 56, 56, 'slate', 12), line("hot", "M90 100H280V104", 'coral', 5), line("neu", "M280 156V166H90", 'white', 5), flow("fo", 104, 100, [160, 0], 'amber', dot=True), flow("fb", 264, 166, [-160, 0], 'amber', dot=True)]
    button = S("button", "Why does the bathroom outlet have buttons?", "An outlet with a test and a reset button in the middle.",
        [rectc("p", 170, 116, 120, 180, 'white', 14), line("s", "M150 56V74M190 56V74M170 84V86M150 160V178M190 160V178M170 188V190", 'ink', 7), rectc("t1", 170, 106, 56, 16, 'ink', 4), rectc("t2", 170, 130, 56, 16, 'coral', 4), t("a", 246, 111, "Test", None, 14, anchor='start'), t("b", 246, 136, "Reset", 'coral', 14, anchor='start')],
        F("You find them near sinks, tubs, washing machines and outside. Everywhere there's **water**."),
        F("The breaker lets 15 amps through before it acts. Your heart can be stopped by about a tenth of one amp. So who protects you?"))
    count = S("count", "It counts what goes out and what comes back", "Current goes out to an appliance and the same amount returns. When a person touches a live part, some goes to the ground instead, and the outlet switches off.",
        [loop(), person("p", 206, 246, .8, 'sky', o=0), flow("lk", 214, 176, [0, 66], 'amber', dot=True, o=0), t("a", 180, 86, "Out", 'coral', 14), t("b", 130, 188, "Back", None, 14), t("n", 180, 58, "5 out, 5 back", 'mint', 17)],
        F("Electricity runs in a loop: out through one wire, through the appliance, back through the other. What goes out must come back."),
        F("Now the dryer gets wet and you touch it. A little current takes a shortcut **through you** to the ground.", mix(on("ph", "pb", "lk"), {"n": {"text": "5 out, 4 back"}})),
        F("Out and back no longer match. The outlet notices a gap of about **5 thousandths** of an amp and cuts the power in a fraction of a second.", mix(off("lk", "fo", "fb"), {"hot": {"o": .3}, "neu": {"o": .3}, "n": {"text": "Off"}})))
    name = S("name", "Its name, and its limits", "A person touching both wires at once, so out and back still match.",
        [loop(), person("p", 200, 212, .8, 'sky', o=0), t("n", 170, 28, "Ground fault circuit interrupter", 'mint', 16), t("m", 170, 50, "GFCI", 'mint', 16), t("w", 170, 246, "", 'coral', 15)],
        F("It's called a **GFCI**. A ground fault is current escaping to the ground."),
        F("One GFCI often protects the ordinary outlets after it, too. That's why a dead outlet in the garage may be waiting for a reset in the bathroom."),
        F("Touch **both** wires at once and you become part of the loop. Out and back still match, so it sees nothing. It helps, but it doesn't make you safe.", mix(on("ph", "pb"), {"w": {"text": "Out and back still match"}})))
    c.lesson("gfci", "The button that saves you in the bathroom", 7, "🛁", "After this you can say what a GFCI does, test one, and know its limits.", [button, count,
        C("notice", "What makes a GFCI switch off?", ["Less comes back than went out", "The total current is too high", "The outlet gets wet"], "It compares the two numbers all the time.", ["That's what the breaker watches.", "Water alone does nothing. It's the current leaking through it that counts."], pic=("count", 0), after=mix(on("ph", "pb", "lk"), {"n": {"text": "5 out, 4 back"}})),
        C("which", "A radio falls into a full sink. Which device acts in time?", ["The GFCI", "The breaker", "The main switch"], "The leak is far too small for a breaker, but plenty for a GFCI. Unplug it at the wall before you reach into the water anyway.", ["It waits for 15 amps. A body is hurt by far less.", "Nobody would reach it in time."]),
        name,
        O("test", "Put the monthly test in order.", ["Plug in a lamp and turn it on", "Press TEST", "See the lamp go out", "Press RESET", "See the lamp come back on"], "If the lamp stays on after TEST, the outlet no longer protects you. Have it replaced."),
        C("garage", "The outside outlet is dead. No breaker has tripped. What do you check?", ["A GFCI elsewhere in the house", "The light bulbs", "The water heater"], "One GFCI can protect outlets in other rooms. Look in bathrooms, the garage, the kitchen and the basement.", ["They're on their own.", "It has its own circuit."]),
        Z("rule", "A {{breaker}} protects the wires. A {{GFCI}} protects people, by comparing what goes out with what comes {{back}}.", ["fuse", "down"], "Two devices, two jobs."),
        back(C("answer", "So why the buttons?", ["To check that it still protects you", "To save power", "To dry the outlet"], "They wear out quietly. Test them once a month.", ["It uses next to nothing either way.", "It can't dry anything."], review=False)),
        P(C("deck", "You're using an electric trimmer outside, on damp grass. What do you plug it into?", ["A GFCI outlet", "Any outlet with a long cord", "A power strip"], "Wet ground makes you an easy path. If there isn't one, buy a plug-in GFCI adapter."), True),
        P(C("trips-hairdryer", "One old hair dryer trips the GFCI every time, in every bathroom. What does that mean?", ["The dryer leaks current", "All the GFCIs are bad", "The dryer uses too many watts"], "Throw it out. The outlets are telling you the truth.", ["All of them at once is unlikely. The dryer is what they share.", "That would trip the breaker, not the GFCI."])),
        P(C("both", "When can a GFCI not help you?", ["When you touch both wires at once", "When you're barefoot", "When it's raining"], "The current goes out and back through you, and the numbers match.")),
        P(C("old-house", "Your old house has no GFCI near the kitchen sink. What do you do?", ["Have one put in", "Keep the counter dry", "Use longer cords"], "It's one of the cheapest safety upgrades there is.")),
        P(TF("breaker-shock", "A 15-amp breaker trips if you get a dangerous shock.", False, "A deadly shock can be a tenth of an amp. The breaker doesn't notice.")),
        P(C("water-first", "A plugged-in dryer falls into the bath. What do you do before anything else?", ["Cut the power, without touching the water", "Grab it quickly", "Drain the bath"], "Unplug it if the outlet is dry, or switch off the breaker.")),
    ], [("gfci-how", "How does a GFCI know something is wrong?", "It compares the current going **out** with the current coming **back**. A tiny gap means it's leaking, maybe through a person."),
        ("gfci-test", "How often should you test a GFCI outlet?", "**Once a month.** Press TEST, the power should go off. Press RESET, it comes back.")])

    # ---------------------------------------------------------------- 3
    sure = S("sure", "You switched off the breaker. Is the wire dead?", "A breaker switched off and a cable to an open switch box.",
        [rectc("pn", 60, 110, 70, 150, 'slate', 10), rectc("b1", 60, 70, 36, 18, 'mint', 4), rectc("b2", 60, 100, 36, 18, 'coral', 4), rectc("b3", 60, 130, 36, 18, 'mint', 4), t("l1", 60, 210, "Panel", None, 14), line("w", "M96 100H240", 'coral', 5), rectc("bx", 270, 110, 60, 90, 'white', 8), t("l2", 270, 182, "Switch", None, 14)],
        F("You turned off the breaker labeled “bedroom”. The light is out. You're about to touch the wires."),
        F("Labels are often wrong. One box can hold wires from **two** circuits. And a lamp that's off proves only that the lamp is off."))
    def tester(i, x, y, **k): return [rectc(i + "b", x, y, 24, 96, 'amber', 10, **k), poly(i + "t", [(-7, -48), (0, -72), (7, -48)], 'white', x, y, **k)]
    three = S("three", "Test the tester, test the wire, test the tester", "A pen-shaped tester touches a working outlet, then the wire, then the working outlet again.",
        [outlet("g", 70, 100), rectc("bx", 270, 100, 56, 88, 'slate', 10), line("w", "M256 74V94M284 74V94", 'coral', 6), tester("p", 100, 200), ball("lt", 100, 180, 7, 'slate'), ball("lg", 100, 180, 9, 'coral', o=0), t("l1", 70, 48, "Known to work", 'mint', 14), t("l2", 270, 48, "Your wire", None, 14), t("s", 198, 200, "1. It lights up", 'mint', 16, anchor='start')],
        F("A **voltage tester** lights up or beeps near a live wire. First try it on an outlet you know works. It should light.", mix(on("lg"))),
        F("Now the wires you want to touch, **every one of them**. It should stay dark.", {"pb": {"x": 236}, "pt": {"x": 236}, "lt": {"x": 236}, "lg": {"x": 236, "o": 0}, "s": {"x": 40, "text": "2. It stays dark"}}),
        F("Then back to the good outlet. Lights up again? Then the tester was working all along, and the dark meant something.", {"pb": {"x": 100}, "pt": {"x": 100}, "lt": {"x": 100}, "lg": {"x": 100, "o": 1}, "s": {"x": 198, "text": "3. It lights up"}}, "Why the third step?", "A battery can die between step one and step two. Then a live wire would look dead. Electricians call this live, dead, live."))
    guard = S("guard", "Keep it off", "A breaker with tape over it and a note.",
        [rectc("pn", 170, 110, 120, 170, 'slate', 12), rectc("b2", 170, 100, 60, 26, 'coral', 5), rectc("tp", 170, 100, 88, 14, 'white', 2, o=0), rectc("nt", 170, 154, 92, 34, 'amber', 4, o=0), t("nl", 170, 159, "Working!", 'ink', 15, o=0), t("l", 170, 226, "Someone comes home…")],
        F("The other danger is a person. They find the light out, go to the panel and flip it back on."),
        F("Tape the breaker down and leave a note. Tell everyone in the house.", mix(on("tp", "nt", "nl"), {"l": {"text": "Tape and a note"}})),
        F("And know when to stop. **Aluminum** wiring, common in homes from about 1965 to 1973, burned or crumbly wires, or anything you can't identify: call an electrician.", {"l": {"text": "Not sure? Stop."}}, "Is it legal to do my own wiring?", "It depends on where you live, and renters usually may not. Many places let owners swap a switch or outlet but want a permit for anything new. Check first."))
    c.lesson("dead-wire", "Is this wire really dead?", 8, "🔌", "After this you can prove that a wire is dead before you touch it.", [sure,
        C("lamp-off", "The lamp is off. What does that prove?", ["Nothing about the wires", "The circuit is dead", "The breaker was the right one"], "The bulb may have burned out, or the switch may be off, or another circuit may share the box.", ["Only a tester can tell you that.", "Labels and guesses are often wrong."]),
        three,
        O("steps", "Put the check in order.", ["Switch off the breaker", "Try the tester on a live outlet", "Test every wire in the box", "Try the tester on the live outlet again", "Touch the wires"], "Live, dead, live. Then hands."),
        C("why-third", "Why test the good outlet a second time?", ["The tester may have died in between", "The outlet may have changed", "To charge the tester"], "A dead tester looks exactly like a dead wire.", ["The outlet isn't what's in doubt.", "It runs on its own battery."], pic=("three", 1), after={"pb": {"x": 100}, "pt": {"x": 100}, "lt": {"x": 100}, "lg": {"x": 100, "o": 1}, "s": {"x": 198, "text": "Still working"}}),
        guard,
        C("alu", "You open the box and the wires are dull silver, not copper. What do you do?", ["Close it up and call an electrician", "Clean them and carry on", "Wrap them in tape"], "That may be aluminum. It loosens and overheats at connections, and needs special methods.", ["Scraping makes a weak wire weaker.", "Tape hides the problem and doesn't cool it."], variants=[{"prompt": "Behind a light switch in a 1968 house, the wires are silver-colored instead of copper. What do you do?"}]),
        Z("rule", "Test on something {{live}}, then the {{wire}}, then something {{live}} again.", ["off", "wet"], "Live, dead, live."),
        back(C("answer", "The breaker labeled “bedroom” is off. Safe to touch?", ["Not until the tester says so", "Yes, the label says so", "Yes, with dry hands"], "Trust the test, not the label.", ["Labels get copied, guessed and outdated.", "Dry hands lower the risk. They don't remove it."], review=False)),
        P(C("two-circuits", "The tester stays dark on two wires and lights up on a third in the same box. What does that mean?", ["A second circuit runs through the box", "The tester is broken", "The third wire is thicker"], "Find and switch off the other breaker too, then start the test over."), True),
        P(C("dark-everywhere", "The tester stays dark on the outlet you know works. What do you do?", ["Get a working tester", "Go on, everything's dead", "Test your wire twice"], "Then it can't tell you anything today.")),
        P(C("parachute", "Which habit is the same idea?", ["Checking that a smoke alarm beeps", "Buying two umbrellas", "Reading a label twice"], "You prove the detector works before you trust its silence.")),
        P(C("roommate", "What stops someone from switching the breaker back on?", ["Tape and a note on it", "Closing the panel door", "Working quietly"], "And telling them. Say it, tape it, write it.")),
        P(TF("switch-enough", "To change a light fixture, it's enough to turn off the wall switch.", False, "In some boxes the live wire goes to the lamp first. Always use the breaker, then test.")),
        P(C("wet", "The floor by the panel is wet. What do you do?", ["Stay away and call the power company or an electrician", "Stand on a towel", "Use one hand"], "Water and panels don't mix, and nothing in there is worth it.")),
    ], [("live-dead-live", "What does “live, dead, live” mean?", "Test the tester on a **live** outlet, test your **wire**, then test the live outlet **again**."),
        ("aluminum", "Why stop if you find aluminum wiring?", "Its connections **loosen and overheat**. It needs an electrician and special methods.")])

    # ---------------------------------------------------------------- 4
    def cable(): return [line("jk", "M0 130H90", 'white', 44), line("k", "M90 116C140 100 160 60 220 60", 'coral', 9), line("w", "M90 130H220", 'white', 9), line("g", "M90 144C140 160 160 200 220 200", 'leaf', 9)]
    openS = S("open", "Behind the switch: three wires. Which is which?", "A cable splitting into three wires.",
        [cable(), t("l", 170, 28, "Colors tell you their jobs")],
        F("The old light switch has cracked. You've switched off the breaker and tested every wire. Now you're looking at colors."),
        F("Those colors are a language. Learn three words of it, and outlets and switches make sense."))
    jobs = S("jobs", "Out, back, and just in case", "A cable with a black, a white and a bare wire. Each has a job.",
        [cable(), t("a", 232, 58, "Hot", 'coral', 17, anchor='start'), t("a2", 232, 78, "black or red", None, 14, anchor='start'), t("b", 232, 128, "Neutral", None, 17, anchor='start', o=0), t("b2", 232, 148, "white", None, 14, anchor='start', o=0), t("d", 232, 198, "Ground", 'leaf', 17, anchor='start', o=0), t("d2", 232, 218, "green or bare", None, 14, anchor='start', o=0), t("n", 60, 230, "Drawn in coral here", 'slate', 13)],
        F("**Hot** brings the power. It's black, sometimes red. Our picture draws it in coral so that you can see it."),
        F("**Neutral** carries it back and closes the loop. It's white.", on("b", "b2")),
        F("**Ground** normally carries nothing. It's green or bare copper.", on("d", "d2"), "Can I trust the colors?", "Mostly, never completely. In some switch boxes a white wire is used as a hot one, and old houses have surprises. That's why you test every wire, whatever its color."))
    ground = S("ground", "What the ground wire is waiting for", "A toaster with a loose hot wire touching its metal case. The ground wire carries the current away and the breaker trips.",
        [rectc("ts", 190, 110, 130, 80, 'slate', 14), line("h", "M20 90H150", 'coral', 6), line("lo", "M150 90L158 74", 'coral', 6, o=0), line("g", "M20 140H126", 'leaf', 6), flow("fl", 122, 140, [-96, 0], 'amber', dot=True, o=0), t("a", 190, 116, "Metal case", None, 15), t("b", 58, 78, "Hot", 'coral', 14), t("d", 58, 166, "Ground", 'leaf', 14), person("p", 296, 206, 1, 'sky'), t("n", 160, 226, "", 'mint', 15)],
        F("The ground wire is joined to the metal case of an appliance."),
        F("One day a hot wire comes loose inside and touches the case. Now the whole case is live.", mix(on("lo"), {"n": {"text": "Live case"}})),
        F("The ground wire gives that current an easy way out. So much flows that the breaker trips at once, before you touch it.", mix(on("fl"), {"h": {"o": .3}, "n": {"text": "Breaker trips"}})))
    swap = S("swap", "Changing the switch", "A switch with two brass screws holding hot wires, and a green screw for the ground.",
        [rectc("sw", 170, 118, 84, 150, 'white', 12), rectc("tg", 170, 118, 20, 48, 'slate', 5), ball("s1", 222, 80, 9, 'amber'), ball("s2", 222, 150, 9, 'amber'), ball("s3", 118, 180, 9, 'leaf'), line("w1", "M340 60Q270 60 226 80", 'coral', 7), line("w2", "M340 180Q270 180 226 150", 'coral', 7), line("w3", "M0 210Q70 210 114 182", 'leaf', 7), t("a", 280, 120, "Brass: hot", 'amber', 14), t("b", 60, 176, "Green: ground", 'leaf', 13)],
        F("A simple switch sits in the hot wire, like a drawbridge. Two brass screws take the two hot wires. The green screw takes the ground."),
        F("Take a **photo**. Loosen the screws and move the wires over **one at a time**, each to the same place on the new switch."),
        F("Hook each wire around its screw **clockwise**, so tightening pulls it in. Tug every wire. A loose one gets hot.", None, "More than two hot wires?", "Then the light has a second switch somewhere. That's a three-way switch, and it has one screw of a different, darker color. The wire on it must go to the dark screw of the new one. If the photo doesn't make it obvious, get help."))
    c.lesson("three-wires", "Three wires, three jobs", 9, "🎚️", "After this you can name the wires in a cable and say how a switch is changed.", [openS, jobs,
        M("match", "Match the wire to its job.", [("Black", "Brings the power"), ("White", "Carries it back"), ("Green or bare", "Waits for a fault")], "Hot, neutral, ground."),
        ground,
        C("round-pin", "Someone snapped off the round third pin of a plug to make it fit. What did they lose?", ["The path that trips the breaker in a fault", "Some of the power", "Nothing, it's a spare"], "The appliance still works, and that's the trap. The protection is gone.", ["Power uses the two flat pins.", "It does nothing until the day it saves you."], pic=("ground", 0), after=mix(on("lo"), {"g": {"o": .15}, "d": {"o": .2}, "n": {"text": "Case stays live"}})),
        swap,
        O("order", "Put the whole job in order.", ["Breaker off, and test every wire", "Take a photo", "Move the wires over one at a time", "Tug each wire to check it's tight", "Fold the wires in and screw it down", "Breaker on, and try it"], "The test comes before everything else, every single time."),
        Z("rule", "{{Hot}} brings the power, {{neutral}} takes it back, and {{ground}} catches a fault.", ["Cold", "spare"], "Black, white, green."),
        back(C("answer", "The white wire is neutral. So can you touch it without testing?", ["No, test every wire", "Yes, it's only the return", "Yes, if the light is off"], "White is sometimes used as a hot wire in switch boxes, and a neutral can carry current too.", ["The return carries just as much current as the way out.", "With the switch off, the hot wire is still live up to the switch."], review=False)),
        P(C("loose", "A switch plate is warm and crackles. What's likely behind it?", ["A loose wire", "A ground wire that's too long", "A bulb that's too dim"], "A poor contact makes heat and sparks. Breaker off, and get it fixed today."), True),
        P(C("bridge", "Why does a switch go in the hot wire, not the neutral?", ["So the lamp is dead when it's off", "Because hot wires are shorter", "So it saves more power"], "Switch the neutral and the lamp goes dark, but its socket stays live.")),
        P(C("adapter", "An old outlet has only two slots. Your tool has a three-pin plug. What's the right fix?", ["Have the outlet updated", "Break off the pin", "Use a thinner cord"], "An electrician can add a ground or a GFCI.")),
        P(C("clockwise", "Why hook the wire clockwise around the screw?", ["Tightening pulls it in", "It carries more current", "It looks neater"], "The other way, the screw pushes the loop out.")),
        P(C("photo2", "Halfway through, you forget which wire went where. What would have saved you?", ["A photo at the start", "A bigger screwdriver", "New wire"], "Every electrician's phone is full of them.")),
        P(TF("ground-works", "In normal use, the ground wire carries as much current as the hot wire.", False, "Normally it carries nothing. It's there for faults.")),
    ], [("wire-colors", "In American house wiring, what do black, white and green or bare mean?", "**Hot, neutral, ground.** Test every wire anyway."),
        ("ground-job", "What does the ground wire do when a hot wire touches a metal case?", "Gives the current an easy path, so the **breaker trips** at once.")])

    # ---------------------------------------------------------------- 5
    dead = S("dead", "The outlet is dead. Now what?", "A row of outlets, one of them dark.",
        [outlet("a", 70, 110), outlet("b", 170, 110, 'slate'), outlet("d", 270, 110), t("n", 170, 196, "Dead", 'coral', 16)],
        F("The lamp works in the hall but not here. It could be five different things."),
        F("Don't open the wall yet. Go from the **easiest and safest** check to the hardest."))
    tree_ = S("steps", "Easy checks first", "Four steps going down: another lamp, wall switch, GFCI, breaker.",
        [rect("r1", 30, 40, 280, 42, 'deep', 10), t("t1", 170, 67, "1  Try another lamp here"), rect("r2", 30, 92, 280, 42, 'deep', 10, o=0), t("t2", 170, 119, "2  Flip the wall switches", o=0), rect("r3", 30, 144, 280, 42, 'deep', 10, o=0), t("t3", 170, 171, "3  Reset every GFCI", o=0), rect("r4", 30, 196, 280, 42, 'deep', 10, o=0), t("t4", 170, 223, "4  Look for a tripped breaker", o=0)],
        F("Is it the outlet or the lamp? Try something you know works."),
        F("Some outlets are run by a **wall switch**, so that you can turn on a lamp from the door. Often only one half of the outlet is.", on("r2", "t2")),
        F("A **GFCI** in another room may be protecting this outlet. Press RESET on all of them.", on("r3", "t3")),
        F("Then the breaker panel. If all of that fails, the fault is in the box or the wall.", on("r4", "t4")))
    signs = S("signs", "Signs that mean stop", "An outlet with scorch marks, heat and smoke.",
        [outlet("a", 170, 110), blob("sc", [(140, 60), (170, 48), (204, 58), (198, 78), (150, 80)], 'ink', o=.8), flow("sm", 170, 50, [0, -44], 'slate', dot=True), t("l1", 66, 70, "Scorched", 'coral', 14), t("l2", 280, 70, "Warm", 'coral', 14), t("l3", 66, 160, "Buzzing", 'coral', 14), t("l4", 280, 160, "Burnt smell", 'coral', 14), t("n", 170, 226, "Breaker off. Call an electrician.", 'amber', 15, o=0)],
        F("Heat, buzzing, crackling, brown marks, a burnt or fishy smell, a tingle when you touch it: these mean something is **burning slowly**."),
        F("Turn off that breaker and leave it off until an electrician has been. If you see smoke or flames, get out and call 911.", on("n"), "Why fishy?", "Some plastics in outlets and breakers give off a fishy smell when they overheat. Many people look for a dead fish and miss the real warning."))
    c.lesson("dead-outlet", "The dead outlet", 7, "🔎", "After this you can track down why an outlet is dead, and know when to stop.", [dead, tree_,
        C("half", "The top half of an outlet works, the bottom half doesn't. What do you try?", ["The wall switches", "A new breaker", "A brighter lamp"], "Half-switched outlets are common in bedrooms and living rooms.", ["A breaker would take out both halves.", "The lamp isn't the problem if it works in the top half."], pic=("steps", 0), after=on("r2", "t2")),
        O("order", "Put the checks in order.", ["Try a lamp you know works", "Flip the wall switches", "Reset the GFCIs", "Check the breaker panel", "Call an electrician"], "From free and safe to costly."),
        signs,
        C("warm", "An outlet cover feels warm, with only a phone charger plugged in. What do you do?", ["Turn off its breaker and call an electrician", "Plug the charger in somewhere else", "Leave the cover off to cool it"], "A small load shouldn't warm anything. A loose connection is heating up in the wall.", ["The fault is in the outlet, and it's still live.", "That leaves live parts open to touch."], pic=("signs", 0, off("n")), after=on("n")),
        TF("fishy", "A fishy smell near an outlet can be overheating plastic.", True, "Take it seriously. Unplug things, turn off the breaker, and have it checked."),
        Z("rule", "Check from the {{easiest}} to the hardest. Heat, buzzing or a burnt {{smell}} means {{stop}}.", ["newest", "reset"], "No outlet is worth a fire."),
        back(C("answer", "Four outlets on one wall died at the same moment. What's most likely?", ["A GFCI or breaker tripped", "All four wore out", "The lamp is broken"], "Things that fail together share something. Look upstream.", ["Four at once would be a strange coincidence.", "A lamp can't fail in four outlets."], review=False)),
        P(C("wiggle", "A plug hangs loosely and sparks when you move it. What does the outlet need?", ["To be replaced", "A thicker plug", "Tape around it"], "The springs inside have worn out. Loose contacts make heat."), True),
        P(C("neighbors", "The whole house is dark. What do you check first?", ["Whether the neighbors have power", "Every outlet in turn", "The light bulbs"], "If the street is dark too, it isn't yours to fix.")),
        P(C("logic", "Your car won't start. Which check follows the same rule?", ["Is there fuel, is it in park?", "Take out the engine", "Buy a new battery"], "Easy, free and safe comes first.")),
        P(C("tingle", "You feel a tingle when you touch the washing machine. What is it?", ["Current leaking to its case", "Normal static", "Cold metal"], "Don't touch it again. Turn off its breaker and have it checked. Its ground may be missing.", ["Static snaps once. A tingle that lasts is current.", "Cold doesn't tingle."])),
        P(C("reset-again", "The GFCI won't reset. What does it mean?", ["There's still a leak, or it has no power", "It needs a harder push", "It's too cold"], "Unplug everything on it and try once more. Still no? Leave it to an electrician.")),
        P(C("flames", "You see flames at an outlet. What do you do?", ["Get out and call 911", "Throw water on it", "Pull out the plug"], "Water conducts, and the fire may already be inside the wall.")),
    ], [("outlet-checks", "An outlet is dead. What do you check, in order?", "Another **lamp**, the wall **switches**, every **GFCI**, then the **breakers**."),
        ("stop-signs", "Which signs at an outlet mean: breaker off, call an electrician?", "**Heat, buzzing, scorch marks**, a burnt or fishy smell, or a tingle.")])

    # ---------------------------------------------------------------- 6
    eve = S("evening", "Thanksgiving, 5 PM. The kitchen goes dark.", "A kitchen counter with an oven, a kettle and a toaster, and a dark lamp above.",
        [rect("ct", 10, 160, 320, 18, 'sand', 4), rectc("a", 70, 138, 60, 44, 'slate', 8), rectc("b", 170, 134, 44, 50, 'coral', 14), rectc("d", 264, 140, 62, 38, 'amber', 8), ball("lm", 170, 40, 16, 'slate'), t("ta", 70, 200, "Fryer", None, 14), t("tb", 170, 200, "Kettle", None, 14), t("td", 264, 200, "Toaster", None, 14)],
        F("Ten guests, one kitchen. The fryer, the kettle and the toaster are all on, and then the counter goes dead."),
        F("Everyone looks at you."))
    c.lesson("power-mix", "The kitchen goes dark at dinner", 6, "🦃", "A mixed review of the whole unit, told as one evening.", [eve,
        N("sum", "The fryer uses 1,500 watts, the kettle 1,200 and the toaster 900. How many watts together?", 3600, "watts", "1,500 + 1,200 + 900 = 3,600.", None, [(2700, "That's without the toaster.")], review=False),
        C("why", "The counter's circuit has 20 amps at 120 volts, so 2,400 watts. What happened?", ["The breaker stopped an overload", "The GFCI found a leak", "A fuse blew in the toaster"], "3,600 is well over 2,400.", ["A GFCI looks for current that doesn't come back. The sum alone explains this one.", "Then only the toaster would be dead."], pic=("evening", 1), variants=[{"prompt": "A fryer, a kettle and a toaster need 3,600 watts on a circuit that carries 2,400. What happens?"}]),
        O("fix", "Put the rescue in order.", ["Unplug the kettle and the toaster", "Find the breaker that sits out of line", "Push it to OFF", "Push it to ON", "Boil the water on the stove"], "Take the load off before you reset."),
        Q(C("splash", "Ten minutes later someone splashes the counter, and one outlet dies. The breakers are fine. What was it?", ["A GFCI", "The main switch", "The oven"], "Water let a little current escape. Dry it, then press RESET.", ["Then the whole house would be dark.", "It's on its own circuit."])),
        C("warm", "The outlet behind the toaster is hot and smells burnt. What do you do?", ["Turn off its breaker and leave it off", "Move the toaster to another outlet and go on", "Cool it with a damp cloth"], "Dinner can wait. Slow burning in a wall doesn't.", ["The hot outlet is still live and still heating.", "Water on a live outlet can kill you."], variants=[{"prompt": "An outlet is hot to the touch and smells burnt. What do you do?"}]),
        Z("rule", "The {{breaker}} guards the wires, the {{GFCI}} guards people, and the {{tester}} tells you when it's safe to touch.", ["bulb", "tape"], "Three protections, three jobs."),
        P(C("next-day", "The next day you replace the burnt outlet. The breaker is off. What's next?", ["Live, dead, live", "Loosen the screws", "Buy a bigger breaker"], "Prove it's dead before you touch it.")),
        P(C("silver", "Inside you find silver-colored wires. What now?", ["Stop, and call an electrician", "Twist them tighter", "Paint them black"], "It may be aluminum, which overheats at its connections.")),
        P(C("guest", "A guest snaps the round pin off a plug to fit an old outlet. What's gone?", ["The ground", "The neutral", "The hot"], "In a fault, the case could stay live.")),
        P(C("oops", "Your uncle offers a 30-amp breaker so that it won't trip again. What do you say?", ["No, the wires would overheat", "Yes, problem solved", "Yes, but only for holidays"], "The breaker has to match the wire.")),
        P(N("heater", "How many amps does a 1,200-watt kettle draw at 120 volts?", 10, "amps", "1,200 ÷ 120 = 10.", None, [(12, "Divide by 120, not by 100.")])),
        P(C("test-day", "Which button do you press once a month?", ["TEST on every GFCI", "RESET on the breaker", "The doorbell"], "They can fail without any sign.")),
    ], [("two-guards", "What's the difference between a breaker and a GFCI?", "A breaker trips on **too much** current and protects wires. A GFCI trips on **leaking** current and protects people.")])
