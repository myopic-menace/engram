"""Unit 8 · Electricity: voltage and current, resistance, circuits, power, grids, batteries."""
from phys import *


def bird(C):
    p = Sc("line", "Not a feather out of place", "A bird sits on a high-voltage power line between two poles.")
    p.path("pl", rr(30, 60, 10, 160, 2) + rr(300, 60, 10, 160, 2) + rr(16, 70, 38, 8, 2) + rr(286, 70, 38, 8, 2), "slate"); p.ground(220); p.path("w", "M35 78Q170 116 305 78", "white", line=3); p.path("b", "M-16 0Q-14 -18 4 -18Q8 -28 16 -26L26 -22L17 -18Q16 0 0 2L-26 8Z", "sand", x=170, y=94); p.path("lg", "M168 94v6M174 94v6", "amber", line=2.5); p.text("t", 170, 156, "13,000 volts", 18, "amber")
    p.frame("This wire carries 13,000 volts. Touch it from a ladder and you'd be dead. The bird is preening itself.")
    p.frame("It's not wearing boots, and birds aren't immune. What's the difference between you and the bird?")
    w = Sc("water", "Pressure and flow", "Two joined tanks: with a height difference water flows; when level it stops.")
    w.rect("t1", 40, 50, 80, 150, "slate", r=6, o=.5); w.rect("t2", 220, 50, 80, 150, "slate", r=6, o=.5); w.rect("w1", 44, 80, 72, 116, "sky", r=4); w.rect("w2", 224, 150, 72, 46, "sky", r=4); w.rect("w3", 44, 114, 72, 82, "sky", r=4, o=0); w.rect("w4", 224, 114, 72, 82, "sky", r=4, o=0); w.rect("p", 116, 176, 110, 16, "sky", r=0); w.arrow("a", 140, 160, 60, 0, "amber"); w.text("n", 170, 146, "flow", 15, "amber"); w.text("t", 170, 232, "higher here → water flows", 15)
    w.frame("Electricity is easier to picture as water. Join two tanks, and water flows from the high side to the low one.")
    w.frame("When both are level, nothing flows, however **high** they are. Only the **difference** matters.", mg(hide("w1", "w2", "a", "n"), show("w3", "w4"), tx(t="no difference, no flow")))
    w.frame("In a wire, the flow of charge is **current**, in amps. The difference that drives it is **voltage**, in volts. No difference between two points, no current.")
    q1 = Ch("legs", "Both the bird's feet are on the same wire. How big is the voltage between its left foot and its right foot?", ["Almost zero", "13,000 volts", "Half of 13,000"], "Both feet are at the same level, like two spots on a calm lake.", ["That's between the wire and the ground.", "There's no halfway here: both feet share one wire."])
    c = Sc("circ", "It needs a loop", "A battery, a bulb and a switch in a loop. With the switch open the bulb is dark.")
    c.wires("w1", (60, 110), (60, 60), (150, 60)); c.path("sw", "M150 60L190 34", "amber", line=4); c.path("sc", "M150 60H194", "amber", line=4, o=0); c.wires("w2", (194, 60), (280, 60), (280, 106)); c.wires("w3", (280, 150), (280, 200), (60, 200), (60, 160)); c.cell("b", 60, 136); c.ball("g", 280, 128, 26, "amber", o=0); c.ball("l0", 280, 128, 16, "slate"); c.ball("l1", 280, 128, 16, "amber", o=0); c.text("s", 170, 90, "open", 15); c.dots("d", [[60, 80], [100, 60], [230, 60], [280, 80], [280, 180], [230, 200], [170, 200], [110, 200], [60, 185]], 9, 5, "sky", o=0); c.text("t", 170, 238, "a gap: no current", 15)
    c.frame("Current also needs a complete loop, a **circuit**. The wire is full of electrons already, but with a gap nothing can move, anywhere.")
    c.frame("Close the switch and the whole ring of electrons starts to move at once, like a bicycle chain. The bulb lights **instantly**.", mg(hide("sw"), show("sc", "g", "l1", "d"), {"g": {"o": .3}}, tx(s="closed", t="the whole ring moves")))
    q2 = Ch("slow", "The electrons themselves drift slower than a snail. Why does the light come on at once?", ["They all start moving together", "The first ones race to the bulb", "The bulb stores a little light"], "Push one end of a bike chain and the far end moves too.", ["None of them race.", "It has no store."])
    h = Sc("you", "You on the ladder", "A person touching the wire while grounded: current flows through the body to the ground.")
    h.ground(214); h.path("w", "M14 50H326", "white", line=3); h.path("ld", "M150 214V90M180 214V90" + "".join("M150 {0}H180".format(y) for y in range(104, 212, 16)), "slate", line=4); h.man("m", 165, 100, "sand"); h.path("ar", "M170 82L182 52", "sand", line=6); h.path("z", "M182 52L170 90V122L165 212", "amber", line=4, o=0); h.text("a", 240, 40, "13,000 V", 15, "amber"); h.text("b", 250, 206, "ground: 0 V", 15); h.text("t", 170, 244, "", 15, "coral")
    h.frame("Now you, on a metal ladder. Your hand is at 13,000 volts and your feet are on the ground, at **zero**.")
    h.frame("There's a huge difference **across you**, so current runs through your body. That's what kills: a tenth of an amp through the heart is enough.", mg(show("z"), tx(t="current flows through you")))
    q3 = Ch("bird2", "What would put the bird in danger?", ["Touching the wire and the pole at once", "Hopping along to another spot on the wire", "Staying on the same wire the whole day"], "Now there's a difference across it. Large birds do get killed this way, wingtip to wire.", ["Same wire, same level.", "Time changes nothing without a difference."])
    q4 = N("amps", "A current is charge per second: 1 amp is 1 coulomb each second. A wire carries **{=a} amps** for **{=t} seconds**. How many coulombs pass?", "=a*t", "coulombs", "{=a} × {=t} = {=a*t}.", vars={"a": [2, 5, 10], "t": [6, 20, 60]}, review=False)
    rule = Z("rule", "{{Voltage}} is the push, a difference between two points. {{Current}} is the flow, in amps. It flows only in a complete {{loop}}.", ["Weight", "Heat", "line"], "Volts across, amps through.")
    back = Ch("answer", "So why is the bird fine?", ["There's no voltage difference across it", "There's rubbery skin on both of its feet", "There's too little power in that wire"], "Hang by both hands from one wire, touching nothing else, and you'd be fine too. Please don't.", ["Its feet are ordinary skin.", "Plenty for a neighborhood."], label="Back to the bird", review=False)
    L(C, "bird", "Why can birds sit on power lines?", 8, "🐦", "tell voltage from current, and say when current will flow.",
      [p, w, q1, c, q2, h, q3, q4, rule, back],
      [Ch("p1", "Which is the flow of charge?", ["Current", "Voltage", "Battery"], "Measured in amps.", ["That's the push.", "That provides the push."]),
       TF("p2", "A battery with nothing connected to it still has a voltage.", True, "Like a full tank with the tap closed: a push, but no flow."),
       Ch("p3", "A power line falls on your car. Why stay inside?", ["Nothing connects you to the ground", "The rubber seats soak up the voltage", "The car's battery cancels the current"], "Stepping out, with a foot on the ground and a hand on the car, puts the difference across you.", ["It isn't the seats.", "It can't."]),
       Ch("p4", "A bulb has one wire to a battery and nothing else. It…", ["stays dark", "glows dimly", "glows fully"], "No loop, no current.", ["Not even a little.", "It needs a way back."]),
       Ch("p5", "One string of lights is dark, and you find a cut in the wire near the end. Why are even the first bulbs out?", ["The loop is broken for all of them", "The electrons run out before the cut", "The bulbs near the cut take it all"], "One gap stops the whole ring.", ["They don't run out. They don't move at all.", "Nothing takes anything."]),
       Ch("p6", "Volts are to electricity as what is to water?", ["Height or pressure", "Liters per second", "Width of the pipe"], "The push.", ["That's current.", "That's resistance, roughly."])],
      ("volt-amp", "What's the difference between voltage and current?", "Voltage is the push: a difference between two points. Current is the flow of charge that results, in amps."),
      ("bird", "Why can a bird sit safely on a high-voltage wire?", "Both feet are at the same voltage. With no difference across it, no current flows through it."))


def ohm(C):
    p = Sc("cord", "One wall, two very different things", "A phone charger and a kettle plugged into the same outlet.")
    p.rect("o", 130, 40, 80, 60, "white", r=8); p.path("oh", rr(152, 56, 6, 18, 2) + rr(182, 56, 6, 18, 2), "ink"); p.wires("w1", (150, 100), (150, 130), (80, 130), (80, 150)); p.wires("w2", (190, 100), (190, 130), (260, 130), (260, 150)); p.rect("ph", 60, 150, 40, 60, "slate", r=7); p.path("k", "M232 210L238 160Q260 142 282 160L288 210ZM286 170Q306 176 292 200", "sand"); p.text("a", 80, 234, "phone", 15); p.text("b", 260, 234, "kettle", 15); p.text("d", 170, 28, "120 volts", 15, "amber"); p.text("e", 124, 184, "", 14, "mint", anchor="start"); p.text("f", 216, 184, "", 14, "coral", anchor="end")
    p.frame("A phone charger and a kettle hang on the same outlet, with the same 120 volts.")
    p.frame("The kettle draws **100 times** the current. How does the wall know how much to give each one?", tx(e="0.1 A", f="12 A"))
    r = Sc("narrow", "How hard is it to get through?", "With the same voltage, a low resistance lets a big current through and a high resistance a small one.")
    r.cell("b", 50, 80); r.text("bv", 72, 86, "12 V", 15, anchor="start"); r.wires("w", (50, 54), (50, 34), (290, 34), (290, 128), (50, 128), (50, 104)); r.resistor("r", 170, 34, "2 ohms", w=80); r.arrow("a", 120, 110, 100, 0, "amber"); r.text("i", 170, 98, "6 amps", 18, "amber"); r.text("t", 170, 180, "12 ÷ 2 = 6", 20, "mint"); r.text("u", 170, 214, "current = voltage ÷ resistance", 15)
    r.frame("The wall doesn't decide. The kettle does. Everything resists current a bit; how much is its **resistance**, in ohms.")
    r.frame("Same push, less resistance: more flow. 12 volts across 2 ohms drives 6 amps. Across **6 ohms**, only 2.", mg(tx(rt="6 ohms", i="2 amps", t="12 ÷ 6 = 2"), {"a": {"s": .5}}))
    r.frame("This is **Ohm's law**. It runs both ways: to push a given current, **voltage = current × resistance**.", tx(t="V = I × R", u="I is current, R is resistance"))
    q1 = N("ohm1", "**{=r*i} volts** across **{=r} ohms**. How many amps flow?", "=i", "amps", "{=r*i} ÷ {=r} = {=i}.", [("=r*i*r", "Divide the volts by the ohms.")], vars={"r": [4, 6, 10], "i": [2, 3, 12]})
    q2 = N("ohm2", "A heater draws **{=i} amps** from **120 volts**. What is its resistance, in ohms?", "=120/i", "ohms", "Resistance = voltage ÷ current: 120 ÷ {=i} = {=120/i}.", vars={"i": [4, 6, 10, 12]})
    w = Sc("wire", "What sets it", "Wire: long and thin resists more; short and thick resists less.")
    for k, (y, h_, x1, t_) in enumerate([(70, 14, 170, "short, thick: 1 ohm"), (130, 14, 290, "twice as long: 2 ohms"), (190, 7, 170, "half the thickness: 4 ohms")]): w.rect("w%d" % k, 50, y - h_ / 2, x1 - 50, h_, "amber", r=3, o=0 if k else None); w.text("t%d" % k, 50, y - 16, t_, 15, anchor="start", o=0 if k else None)
    w.frame("In a wire, electrons bump along between the atoms. A wire of copper resists only a little.")
    w.frame("Twice as **long**, twice the bumping: double the resistance.", show("w1", "t1"))
    w.frame("Half as **thick** is a quarter of the area: 4 times the resistance. It's a pipe, really.", show("w2", "t2"))
    q3 = Ch("ext", "A long thin extension cord makes a power tool run weakly. Why?", ["The cord uses up part of the voltage", "The cord stores part of the current", "The cord slows the tool's own motor"], "The cord's resistance takes its share of the push. A thicker cord fixes it.", ["What goes in comes out.", "Only by starving it of voltage."])
    b = Sc("body", "Why wet hands matter", "Dry skin resists 100,000 ohms; wet skin about 1,000. At 120 volts that's 1 milliamp or 120.")
    for i, (n, o_, a_, c_) in enumerate([("dry hands", "100,000 ohms", "about 1 mA: a tingle", "mint"), ("wet hands", "1,000 ohms", "120 mA: deadly", "coral")]): b.text("n%d" % i, 40, 70 + 84 * i, n, 18, anchor="start", o=0 if i else None); b.text("o%d" % i, 300, 70 + 84 * i, o_, 15, anchor="end", o=0 if i else None); b.text("a%d" % i, 40, 98 + 84 * i, a_, 17, c_, anchor="start", o=0 if i else None)
    b.text("t", 170, 232, "at 120 volts", 15, "amber")
    b.frame("You have resistance too, mostly in dry skin: around 100,000 ohms. At 120 volts that lets through about a milliamp, a thousandth of an amp.")
    b.frame("Wet skin drops to about 1,000. Now it's 120 milliamps, enough to stop a heart. Same outlet, **100 times** the current.", show("n1", "o1", "a1"))
    q4 = Ch("short", "A metal fork bridges the two sides of an outlet: nearly zero resistance. What happens to the current?", ["It becomes enormous", "It drops to nothing", "It stays the same"], "120 divided by almost nothing. That's a **short circuit**: sparks, melted metal, and a tripped breaker.", ["That's for a huge resistance.", "Ohm's law says it depends on resistance."])
    rule = Z("rule", "Current = voltage {{divided by}} resistance. Long, {{thin}} wires resist more. More resistance means {{less}} current.", ["times", "thick", "more"], "V = I × R.")
    back = Ch("answer", "What decides how much current a device draws?", ["Its own resistance", "The size of the outlet", "The length of its cord"], "The wall offers 120 volts. The device's resistance decides the rest.", ["The outlet only sets a safe limit.", "A little, but not mainly."], label="Back to the outlet", review=False)
    L(C, "ohm", "How does the wall know what a kettle needs?", 9, "🔌", "use Ohm's law to find a current, a voltage or a resistance.",
      [p, r, q1, q2, w, q3, b, q4, rule, back],
      [N("p1", "A 9 V battery feeds a 3 ohm lamp. How many amps?", 3, "amps", "9 ÷ 3."),
       N("p2", "2 amps flow through 5 ohms. How many volts are across it?", 10, "volts", "2 × 5."),
       Ch("p3", "Double the voltage across the same resistor, and the current…", ["doubles", "halves", "stays the same"], "Twice the push, twice the flow.", ["That's for doubling the resistance.", "It follows the push."]),
       TF("p4", "A thicker wire has more resistance.", False, "More room for the electrons, so less."),
       Ch("p5", "Why are thick cables used to jump-start a car?", ["They carry a large current with little loss", "They raise the voltage of a tired battery", "They keep the cold air away from the wires"], "Hundreds of amps need very low resistance.", ["A cable can't raise it.", "Not that."]),
       Ch("p6", "A dimmer that adds resistance in series makes a lamp dimmer because…", ["less current flows", "more current flows", "the volts turn to light"], "More ohms, fewer amps.", ["The other way.", "Not in the dimmer."])],
      ("ohms-law", "What is Ohm's law?", "Current = voltage ÷ resistance. Or: voltage = current × resistance."),
      ("short-circuit", "What is a short circuit?", "A path with almost no resistance, so the current becomes enormous."))


def lights(C):
    p = Sc("xmas", "One dies, all die", "An old string of lights: one bulb burned out, and all are dark.")
    xs = [40 + 52 * k for k in range(6)]
    p.path("w", "M14 90Q170 130 326 90", "leaf", line=4); ys = [98, 106, 109, 109, 106, 98]
    for k in range(6): p.ball("g%d" % k, xs[k], ys[k] + 14, 20, "amber", o=.28); p.ball("b%d" % k, xs[k], ys[k] + 14, 11, "amber")
    for k in range(6): p.ball("d%d" % k, xs[k], ys[k] + 14, 11, "slate", o=0)
    p.path("x", "M{0} {1}l12 12m0 -12l-12 12".format(xs[3] - 6, ys[3] + 8), "coral", line=3, o=0); p.text("t", 170, 200, "an old string of lights", 16)
    p.frame("Grandma's string of holiday lights glows on the porch.")
    p.frame("One bulb burns out, and **all** of them go dark. Yet when a lamp dies in your living room, the TV stays on. What's wired differently?", mg({"g%d" % k: {"o": 0} for k in range(6)}, show(*["d%d" % k for k in range(6)]), show("x"), tx(t="one bulb burned out")))
    s = Sc("ser", "One after another", "Two bulbs in series: one loop through both, 12 volts shared as 6 and 6.")
    s.cell("b", 50, 130, None); s.wires("w", (50, 104), (50, 60), (290, 60), (290, 200), (50, 200), (50, 153)); s.bulb("l1", 130, 60); s.bulb("l2", 220, 60); s.text("v1", 130, 104, "", 15, "mint"); s.text("v2", 220, 104, "", 15, "mint"); s.text("v", 74, 135, "12 V", 15, "amber", anchor="start"); s.text("t", 170, 178, "in series: one path", 16)
    s.frame("In **series**, the current has one path, through every bulb in turn. The same current runs through them all.")
    s.frame("The voltage is **shared**. Two equal bulbs on 12 volts get 6 each, so both are dim. Break one, and the loop is broken.", tx(v1="6 V", v2="6 V"))
    q1 = N("share", "**{=n} equal bulbs** are in series on **{=n*v} volts**. How many volts does each get?", "=v", "volts", "{=n*v} ÷ {=n} = {=v}.", [("=n*v", "In series they share it.")], vars={"n": [3, 4, 10], "v": [3, 12]})
    r = Sc("par", "Side by side", "Two bulbs in parallel: each on its own branch with the full 12 volts.")
    r.cell("b", 50, 130, None); r.text("v", 74, 135, "12 V", 15, "amber", anchor="start"); r.wires("w", (50, 104), (50, 50), (290, 50), (290, 210), (50, 210), (50, 153)); r.wires("w2", (190, 50), (190, 210)); r.bulb("l1", 190, 130); r.bulb("l2", 290, 130); r.text("v1", 158, 135, "", 15, "mint", anchor="end"); r.text("v2", 258, 135, "", 15, "mint", anchor="end"); r.text("t", 170, 240, "in parallel: a path each", 16)
    r.frame("In **parallel**, each bulb has its own branch across the battery.")
    r.frame("Each gets the **full** 12 volts and shines at full strength. Break one, and the other doesn't notice.", tx(v1="12 V", v2="12 V"))
    r.frame("The price: the battery must feed both. If each bulb draws 1 amp, it supplies **2**. Your house is wired this way.", tx(t="1 A + 1 A = 2 A from the battery"))
    q2 = N("sum", "**{=n} lamps** in parallel each draw **{=i} amps**. How many amps does the supply give?", "=n*i", "amps", "The branch currents add up: {=n} × {=i} = {=n*i}.", vars={"n": [3, 4, 5], "i": [2, 3]})
    q3 = Ch("add", "You plug in one more lamp at home. What happens to the total resistance the wall sees?", ["It goes down", "It goes up", "It stays put"], "One more path makes it easier for current to get through, like opening another checkout lane.", ["In series it would. At home, each device adds a new path.", "The total current rises, so it must have changed."])
    m = Sc("mixed", "Which is which?", "A flashlight with two batteries in series, 1.5 volts each, making 3 volts.")
    m.cell("a", 90, 110, None); m.cell("b", 90, 160, None); m.text("t1", 124, 114, "1.5 V", 16, "amber", anchor="start"); m.text("t2", 124, 164, "1.5 V", 16, "amber", anchor="start"); m.path("br", "M190 88H200V184H190", "white", line=2.5, o=0); m.text("s", 212, 142, "3 V", 22, "mint", anchor="start", o=0); m.text("t", 170, 226, "batteries in a flashlight", 15)
    m.frame("Batteries can be stacked too. Put two in series, plus to minus, and their voltages **add**.")
    m.frame("Two of 1.5 volts give 3. Side by side in parallel they'd stay at 1.5 volts, but last **twice as long**.", show("br", "s"))
    q4 = Ch("car", "Inside an electric car, thousands of 3.7 V cells must give 400 V. How are they mainly joined to get the voltage?", ["Long chains in series", "All of them in parallel", "One wire for each cell"], "About 108 in a row makes 400 V. Then rows are put side by side for more capacity.", ["That stays at 3.7 V.", "They need to work as one."])
    q5 = Ch("switch", "Where should a lamp's switch go?", ["In series with the lamp", "In parallel with the lamp", "Anywhere near the lamp"], "It must be able to break the lamp's one path.", ["Closed, it would be a short circuit across the lamp.", "It has to be in the loop."])
    rule = Z("rule", "In series, the {{voltage}} is shared and one break stops everything. In {{parallel}}, each part gets the full voltage and the {{currents}} add up.", ["weight", "sequence", "colors"], "Homes are wired in parallel.")
    back = Ch("answer", "Why did the whole string go dark?", ["The bulbs were in one single loop", "The bulbs all burned out together", "The bulbs had used up the current"], "Newer strings put a tiny bypass in each bulb, so a dead one lets the current past.", ["Only one died.", "Current isn't used up."], label="Back to the porch", review=False)
    L(C, "lights", "Why does one dead bulb kill the string?", 9, "🎄", "tell series from parallel, and work out the voltage and current in each.",
      [p, s, q1, r, q2, q3, m, q4, q5, rule, back],
      [Ch("p1", "Two bulbs, one battery. Which way are they brighter?", ["In parallel", "In series", "Both the same"], "Each gets the full voltage.", ["They share the voltage and dim.", "Quite different."]),
       N("p2", "Four 1.5 V batteries in series. How many volts?", 6, "volts", "4 × 1.5."),
       TF("p3", "In a series circuit, the current is smaller after the first bulb than before it.", False, "It's the same all around. Current isn't used up. Energy is."),
       Ch("p4", "Your house outlets are in parallel, so turning off the TV…", ["leaves the fridge running", "shuts off the fridge too", "makes the fridge run faster"], "Each has its own path.", ["That would be series.", "Its voltage stays the same."]),
       N("p5", "A kettle takes 10 A and a toaster 8 A on the same circuit. How many amps in the wire feeding both?", 18, "amps", "They add up."),
       Ch("p6", "A fuse must stop all the current when it blows. So it's wired…", ["in series", "in parallel", "either way"], "Everything has to pass through it.", ["Current would just go around.", "Only one way works."])],
      ("series", "What happens to voltage and current in series?", "The current is the same everywhere, and the voltage is shared. One break stops it all."),
      ("parallel", "What happens to voltage and current in parallel?", "Each branch gets the full voltage, and the branch currents add up."))


def breaker(C):
    p = Sc("click", "Click. Dark.", "A space heater and a hair dryer on one outlet, and a breaker that trips.")
    p.rect("h", 40, 110, 80, 90, "coral", r=8); p.path("hg", "M54 130H106M54 150H106M54 170H106", "amber", line=5); p.path("d", rr(190, 110, 80, 40, 18) + rr(214, 146, 20, 54, 6), "sky"); p.text("a", 80, 222, "heater", 15); p.text("b", 230, 222, "hair dryer", 15); p.text("a2", 80, 96, "1,500 W", 16, "amber"); p.text("b2", 230, 96, "1,200 W", 16, "amber"); p.text("t", 170, 50, "", 24, "coral")
    p.frame("Cold morning. The space heater is on. You turn on the hair dryer.")
    p.frame("**Click.** Everything goes dark. Neither one is broken. What did you do wrong?", mg({k: {"o": .3} for k in ("h", "hg", "d", "a2", "b2")}, tx(t="click")))
    w = Sc("pow", "Watts", "Power is voltage times current: 120 volts times 10 amps is 1,200 watts.")
    w.text("a", 60, 80, "volts", 15, "sky"); w.text("b", 170, 80, "amps", 15, "amber"); w.text("c", 280, 80, "watts", 15, "mint"); w.text("a1", 60, 120, "120", 28, "sky"); w.text("x", 115, 118, "×", 22); w.text("b1", 170, 120, "10", 28, "amber"); w.text("e", 225, 118, "=", 22); w.text("c1", 280, 120, "1,200", 28, "mint"); w.text("t", 170, 184, "a hair dryer", 16)
    w.frame("How fast does a device use energy? That's its **power**, in watts. It's the push times the flow: **watts = volts × amps**.")
    w.frame("Turn it around to get the current: **amps = watts ÷ volts**. A 1,200-watt hair dryer on 120 volts draws 10 amps.", tx(t="1,200 ÷ 120 = 10 amps"))
    q1 = N("draw", "On **120 volts**, how many amps does a **{=120*i}-watt** device draw?", "=i", "amps", "{=120*i} ÷ 120 = {=i}.", vars={"i": [2, 5, 10, 15]})
    b = Sc("limit", "The wire has a limit", "A wire's heat grows with the square of the current: 10 amps gives 1, 20 amps gives 4.")
    b.path("w1", "M40 90H200", "amber", line=8); b.path("w2", "M40 170H200", "coral", line=8, o=0); b.text("a", 120, 68, "10 amps", 15); b.text("c", 120, 148, "20 amps", 15, o=0); b.text("h1", 220, 95, "heat: 1", 17, "mint", anchor="start"); b.text("h2", 220, 175, "heat: 4", 17, "coral", anchor="start", o=0); b.text("t", 170, 234, "", 15)
    b.frame("Current warms every wire it runs through. Twice the current makes **four times** the heat: twice the flow, and each bit pushed twice as hard.", show("w2", "c", "h2"))
    b.frame("Inside your walls the wires are hidden and can't cool well. A typical circuit is safe up to **15 amps**. Beyond that, insulation cooks and houses burn.", tx(t="heat = current² × resistance"))
    b.frame("So a **breaker** sits at the start of each circuit. Too many amps, and it snaps the loop open. It protects the wire, not you.", tx(t="15 A breaker: click"))
    q2 = N("heatq", "A wire makes **{=h} watts** of heat at 5 amps. How many watts at **{=5*k} amps**?", "=h*k*k", "watts", "{=k} times the current: {=k} × {=k} = {=k*k} times the heat.", [("=h*k", "Heat goes with the current **squared**.")], vars={"h": [2, 3], "k": [2, 3]})
    s = Sc("sum", "Add up the morning", "Heater 12.5 amps plus hair dryer 10 amps is 22.5, over the limit of 15.")
    s.rect("bk", 30, 110, 280, 30, "slate", r=6, o=.5); s.rect("h", 30, 110, 140, 30, "coral", r=6); s.rect("d", 172, 110, 112, 30, "sky", r=6, o=0); s.path("l", "M198 96V154", "white", line=4); s.text("lt", 198, 86, "limit: 15", 15); s.text("a", 100, 166, "heater 12.5", 14, "coral"); s.text("b", 236, 166, "dryer 10", 14, "sky", o=0); s.text("t", 170, 214, "", 18, "amber")
    s.frame("The heater alone: 1,500 ÷ 120 = **12.5 amps**. Under the limit of 15.")
    s.frame("Add the hair dryer's 10, and the wire carries **22.5**. The breaker did its job.", mg(show("d", "b"), tx(t="22.5 amps: too much")))
    q3 = Ch("fix", "How do you run both safely?", ["Plug one into a different circuit", "Swap the breaker for a bigger one", "Join them with a power strip"], "Another room is usually on another breaker.", ["Never. The wire in the wall would overheat with nothing to stop it.", "Same circuit, same total, same click."])
    c = Sc("gfci", "The outlet that watches for you", "Current going out and coming back should match; if some leaks, the outlet cuts off.")
    c.text("a", 90, 70, "out", 15); c.text("b", 250, 70, "back", 15); c.arrow("x", 40, 100, 100, 0, "amber"); c.arrow("y", 300, 100, -100, 0, "amber"); c.text("a1", 90, 134, "5.000 A", 18, "amber"); c.text("b1", 250, 134, "5.000 A", 18, "amber"); c.text("t", 170, 190, "equal: all is well", 16, "mint"); c.text("u", 170, 226, "", 15)
    c.frame("A breaker won't save you from a shock: a deadly 0.1 amps is far below 15. Bathroom outlets have something else, a **GFCI**.")
    c.frame("It compares the current going out with the current coming back. If even **0.005 amps** goes missing, perhaps through you, it cuts off in a fortieth of a second.", mg({"b1": {"text": "4.990 A"}, "t": {"text": "some is leaking: cut off"}}))
    q4 = N("cost", "Energy is power × time. A **{=p},000-watt** oven runs for **{=h} hours**. How many kilowatt-hours is that?", "=p*h", "kWh", "{=p} kilowatts × {=h} hours = {=p*h}.", vars={"p": [2, 3], "h": [2, 3, 5]})
    rule = Z("rule", "Watts = volts × {{amps}}. A wire's heat grows with the current {{squared}}. A breaker opens to protect the {{wire}}.", ["ohms", "halved", "person"], "1,500 watts on 120 volts is 12.5 amps.")
    back = Ch("answer", "Why did the lights go out?", ["Together they drew too much current", "Together they lowered the voltage to zero", "Together they used up the day's power"], "Two big heaters on one 15-amp circuit is one too many.", ["The breaker cut it, on purpose.", "There's no daily limit."], label="Back to the cold morning", review=False)
    L(C, "breaker", "Why does the breaker trip?", 9, "⚡", "work out the amps a device draws, and say how much one circuit can take.",
      [p, w, q1, b, q2, s, q3, c, q4, rule, back],
      [N("p1", "How many watts does a 12 V, 5 A pump use?", 60, "watts", "12 × 5."),
       Ch("p2", "Which likely trips a 15 A, 120 V circuit?", ["A heater and a toaster oven", "A laptop and a television", "Ten LED bulbs and a fan"], "Each is over 10 amps. Anything that makes heat is hungry.", ["About 2 amps.", "Under 2 amps."]),
       N("p3", "What's the most power, in watts, on a 15 A circuit at 120 V?", 1800, "watts", "15 × 120."),
       TF("p4", "A breaker protects you from getting a shock.", False, "It guards the wires. A GFCI guards you."),
       Ch("p5", "In Europe outlets give 230 V. A kettle of the same power draws…", ["about half the current", "about twice the current", "the very same current"], "Twice the volts, half the amps for the same watts.", ["The other way around.", "Watts are the same, so amps must drop."]),
       N("p6", "A 10-watt LED runs 100 hours. How many kWh?", 1, "kWh", "10 × 100 = 1,000 watt-hours.")],
      ("watts", "How do you get watts from volts and amps?", "Watts = volts × amps. So amps = watts ÷ volts."),
      ("breaker", "What does a circuit breaker do?", "It opens the circuit when the current is too high for the wires. It protects the wiring from fire, not people from shock."))


def grid(C):
    p = Sc("pylon", "Why so dangerous?", "A row of tall pylons carrying wires across the country at 400,000 volts.")
    py = "M-24 130L-8 0H8L24 130M-34 26H34M-28 50H28M-18 90H18M-20 100L14 50M20 100L-14 50"
    for i, x in enumerate((70, 200, 300)): p.path("p%d" % i, py, "slate", line=4, x=x, y=80, scale=[1, .7, .45][i])
    p.path("w", "M36 106Q110 130 176 98Q230 112 285 92M104 106Q160 130 224 98Q270 108 315 92", "white", line=2); p.text("t", 170, 40, "400,000 volts", 20, "amber")
    p.frame("Your outlet gives 120 volts. The lines from the power plant carry 400,000: deadly from meters away, and they need giant towers.")
    p.frame("Nobody uses 400,000 volts for anything. It gets turned down again before it reaches you. So why bother?")
    a = Sc("same", "Two ways to send the same power", "One megawatt sent as 1,000 volts and 1,000 amps, or as 100,000 volts and 10 amps.")
    for i, (v, c, k) in enumerate([("1,000 V", "1,000 A", "coral"), ("100,000 V", "10 A", "mint")]): y = 80 + 84 * i; a.rect("b%d" % i, 24, y - 24, 292, 56, "slate", r=10, o=.45 if i == 0 else 0); a.text("v%d" % i, 90, y + 10, v, 18, "sky", o=0 if i else None); a.text("x%d" % i, 158, y + 10, "×", 18, o=0 if i else None); a.text("c%d" % i, 214, y + 10, c, 18, "amber", o=0 if i else None); a.text("e%d" % i, 284, y + 10, "1 MW", 14, anchor="middle", o=0 if i else None)
    a.text("t", 170, 236, "", 15, "mint")
    a.frame("Power is volts × amps. A megawatt for a small town could go out as 1,000 volts and 1,000 amps.")
    a.frame("Or at **100 times** the voltage, with a **hundredth** of the current. Same power delivered.", mg(show("v1", "x1", "c1", "e1"), {"b1": {"o": .45}}))
    a.frame("But wires heat up with the **current squared**. A hundredth of the current wastes 100 × 100 = **10,000 times** less.", tx(t="loss in the wire: 10,000 times less"))
    q1 = N("amps", "A town needs **{=p*100},000 watts**. The line runs at **{=v},000 volts**. How many amps?", "=p*100/v", "amps", "{=p*100},000 ÷ {=v},000 = {=p*100/v}.", vars={"p": [2, 4, 6], "v": [10, 20]})
    q2 = N("loss", "You raise a line's voltage **{=k} times**, for the same power. By how many times does the loss in the wire shrink?", "=k*k", "times", "Current falls {=k} times, and loss goes with the current squared: {=k} × {=k} = {=k*k}.", [("=k", "That's the current. Loss goes with its square.")], vars={"k": [2, 3, 10]})
    r = Sc("route", "Up, across, down", "Power plant at 20,000 volts, stepped up to 400,000, down to 13,000 for the street and 240/120 at the house.")
    pts = [("plant", "20,000 V", 200, 170), ("long line", "400,000 V", 300, 40), ("street", "13,000 V", 200, 170), ("home", "120 V", 90, 214)]
    ys = [168, 50, 158, 214]; xs = [44, 128, 222, 292]
    r.path("l", seg((14, 168), (76, 168), (92, 50), (166, 50), (182, 158), (244, 158), (260, 214), (326, 214)), "amber", line=4)
    for i in range(4): r.text("n%d" % i, xs[i], ys[i] - 12, pts[i][1], 14, "mint"); r.text("m%d" % i, xs[i], ys[i] + 22, pts[i][0], 14)
    r.frame("So the voltage goes **up** as soon as power leaves the plant, stays high for the long trip, and comes **down** in steps near you.")
    r.frame("The gray cans on street poles do the last step. They're **transformers**, and they work only with current that keeps changing direction. That's why the grid runs on AC. More on that in the next unit.")
    q3 = Ch("bar", "Why hang high-voltage lines so high and far apart?", ["Air must keep them from sparking over", "Air up there is much colder and drier", "Wire weighs a bit less up on a tower"], "The higher the voltage, the farther a spark can jump.", ["A few degrees at most.", "Not enough to matter."])
    s = Sc("bal", "No warehouse", "Supply and demand on a balance: they must match every second.")
    sc = Scale(s, cy=90); s.crate("g", 0, 0, 60, 34, "amber", None); s.crate("u", 0, 0, 60, 34, "sky", None); sc.put("L", "g", 0, -17); sc.put("R", "u", 0, -17); s.text("a", 66, 172, "made", 15, "amber"); s.text("b", 274, 172, "used", 15, "sky"); s.text("t", 170, 244, "must match, every second", 15)
    s.frame("The grid holds almost no energy itself. What's made each second must match what's used each second.")
    s.frame("Too much use, and every generator in the land slows a hair. Operators watch that number, 60 turns a second, and call in more plants or batteries.", mg(sc.tilt(9), tx(t="using more than is made: it slows down")))
    q4 = Ch("night", "What do big batteries do for a grid with lots of solar power?", ["Move daytime energy to the evening", "Make extra energy out of sunlight", "Raise the voltage of the long lines"], "Supply and demand must match at every moment, and the sun doesn't know when you cook.", ["They store it. They even lose a little.", "Transformers do that."])
    rule = Z("rule", "For the same power, more {{volts}} means fewer {{amps}}. Loss in the wire goes with the current {{squared}}, so long lines use high voltage.", ["ohms", "watts", "doubled"], "Up for the trip, down for the outlet.")
    back = Ch("answer", "Why do long lines run at 400,000 volts?", ["To waste less energy as heat in the wires", "To make the electricity travel much faster", "To scare people off from climbing towers"], "At 120 volts, a line from a distant plant would lose nearly everything.", ["It moves at nearly light speed anyway.", "A bonus at best."], label="Back to the pylons", review=False)
    L(C, "grid", "Why do power lines need 400,000 volts?", 8, "🗼", "say why power travels at high voltage, and work out what it saves.",
      [p, a, q1, q2, r, q3, s, q4, rule, back],
      [N("p1", "A line sends 100,000 W at 1,000 V. How many amps?", 100, "amps", "100,000 ÷ 1,000."),
       Ch("p2", "Same line, same power, but 10 times the voltage. Loss in the wire is…", ["a hundredth", "a tenth", "ten times"], "A tenth of the current, squared.", ["That's the current.", "It goes down, not up."]),
       TF("p3", "Making the wires thicker also cuts the loss.", True, "Less resistance. But thick wire is heavy and costly, so raising the voltage is cheaper."),
       Ch("p4", "An electric car charges faster at 800 V than at 400 V with the same cable because…", ["more power fits the same current", "more current fits the same wire", "the battery becomes much lighter"], "Watts = volts × amps. The cable limits the amps.", ["The current is what's held the same.", "Its weight doesn't change."]),
       Ch("p5", "On a hot summer evening everyone runs the air conditioner. What must happen?", ["More power must be made at once", "The wires must be cooled with water", "The voltage must fall to about half"], "Supply must follow demand within seconds.", ["They cool in the air.", "Your lights would dim badly."]),
       Ch("p6", "What wastes energy in a power line?", ["Its resistance", "Its height", "Its color"], "It turns current into heat.", ["No.", "No."])],
      ("high-voltage", "Why is power sent over long distances at high voltage?", "Higher voltage means less current for the same power. The heat lost in the wires goes with the current squared."))


def battery(C):
    p = Sc("camp", "A weekend off the grid", "A tent with a lamp, a phone and a cooler running off a battery.")
    p.path("t", poly((30, 200), (100, 90), (170, 200)), "leaf"); p.ground(204); p.rect("b", 210, 150, 80, 50, "slate", r=6); p.path("bt", rr(222, 142, 12, 9, 2) + rr(266, 142, 12, 9, 2), "white"); p.text("bl", 250, 172, "12 V", 15); p.text("b2", 250, 190, "50 Ah", 15); p.text("q", 170, 60, "how long will it last?", 17, "amber")
    p.frame("You're taking a lithium battery camping. The label says **12 V, 50 Ah**. You want lights, a phone, and a small cooler, from Friday to Sunday.")
    p.frame("Will it last? The label tells you, once you can read it.")
    a = Sc("tank", "Reading the label", "50 amp-hours: 1 amp for 50 hours, or 5 amps for 10.")
    a.rect("e", 60, 50, 90, 150, "slate", r=10, o=.6); a.rect("f", 68, 60, 74, 132, "leaf", r=6); a.text("n", 105, 132, "50 Ah", 18, "ink"); a.lines("l", 180, 84, ["1 amp for 50 hours", "5 amps for 10 hours", "10 amps for 5 hours"], 16, 34, shown=1); a.text("t", 170, 232, "", 16, "mint")
    a.frame("**Amp-hours** are how much charge the battery holds. 50 Ah can give 1 amp for 50 hours.")
    a.frame("Or 5 amps for 10 hours, or 10 amps for 5. **Hours = amp-hours ÷ amps**.", show("l1", "l2"))
    a.frame("Multiply by the voltage, and you get energy: 12 × 50 = **600 watt-hours**. That's a 60-watt cooler for 10 hours.", tx(t="12 V × 50 Ah = 600 Wh"))
    q1 = N("hours", "A battery of **{=i*h} Ah** runs a load of **{=i} amps**. How many hours does it last?", "=h", "hours", "{=i*h} ÷ {=i} = {=h}.", vars={"i": [2, 4, 5], "h": [10, 20]})
    q2 = N("wh", "A battery is **{=v} V** and **{=c} Ah**. How many watt-hours does it hold?", "=v*c", "Wh", "{=v} × {=c} = {=v*c}.", vars={"v": [12, 24], "c": [10, 50, 100]})
    c = Sc("chem", "A pump, not a tank", "Inside a lithium battery: ions cross from one side to the other through the middle while electrons go around the outside.")
    c.rect("l", 40, 90, 90, 110, "slate", r=6); c.rect("r", 210, 90, 90, 110, "coral", r=6); c.rect("m", 130, 90, 80, 110, "deep", r=0, o=.5); c.dots("i", [[64 + 22 * k, 120 + 26 * j] for k in range(3) for j in range(3)], 9, 7, "mint"); c.dots("j", [[232 + 22 * k, 120 + 26 * j] for k in range(3) for j in range(3)], 0, 7, "mint"); c.wires("w", (85, 90), (85, 40), (255, 40), (255, 90)); c.bulb("b", 170, 40, lit=False); c.ball("bl", 170, 40, 15, "amber", o=0); c.arrow("a", 146, 146, 46, 0, "mint", o=0); c.text("t", 170, 232, "full", 16)
    c.frame("No electricity is stored inside. What's stored is **chemistry**. In a lithium battery, lithium sits crowded on one side and would rather be on the other.")
    c.frame("Its charged atoms can cross the middle. The electrons can't, so they must go around **through your wire**, and do work on the way.", mg(show("a", "bl"), {"i": {"n": 5}, "j": {"n": 4}}, tx(t="in use")))
    c.frame("When all have moved, it's flat. Charging pushes them back.", mg(hide("a", "bl"), {"i": {"n": 0}, "j": {"n": 9}}, tx(t="flat")))
    q3 = Ch("flat", "When a battery goes flat, what has run out?", ["The chemicals ready to react", "The electrons in the battery", "The voltage stored in the wire"], "Just as many electrons are in it as before. They've only moved to the other side.", ["Every one that leaves comes back at the other end.", "Voltage isn't stuff."])
    s = Sc("add", "Plan the weekend", "Lights 5 watts for 10 hours: 50; phone 20; cooler 50 watts for 8 hours: 400. Total 470 of 600 watt-hours.")
    for i, (n, w_, t_) in enumerate([("lamp", "5 W × 10 h", "50"), ("phone", "2 charges", "30"), ("cooler", "50 W × 8 h", "400")]): s.text("n%d" % i, 40, 60 + 38 * i, n, 17, anchor="start"); s.text("w%d" % i, 130, 60 + 38 * i, w_, 15, anchor="start"); s.text("t%d" % i, 300, 60 + 38 * i, t_ + " Wh", 17, "amber", anchor="end")
    s.path("ln", "M210 150H304", "white", line=2, o=0); s.text("s", 300, 176, "480 Wh", 19, "mint", anchor="end", o=0); s.text("u", 170, 226, "", 15)
    s.frame("Now the plan. For each thing: **watts × hours**.")
    s.frame("Together 480 of your 600 watt-hours. It fits, with a little to spare. The cooler takes nearly all of it, so that's what to turn down.", mg(show("ln", "s"), tx(u="battery: 600 Wh")))
    q4 = N("plan", "A **{=w}-watt** fan runs **{=h} hours** a night for **{=n} nights**. How many watt-hours in all?", "=w*h*n", "Wh", "{=w} × {=h} × {=n} = {=w*h*n}.", vars={"w": [10, 20], "h": [5, 10], "n": [2, 3]})
    d = Sc("dens", "Why not a battery plane?", "Energy in each kilogram: gasoline 12,000 watt-hours, lithium battery 250, car battery 40.")
    for i, (n, v, w_, c_) in enumerate([("gasoline", "12,000 Wh", 200, "coral"), ("lithium battery", "250 Wh", 5, "mint"), ("lead car battery", "40 Wh", 2, "slate")]): d.text("n%d" % i, 40, 70 + 58 * i, n, 15, anchor="start"); d.rect("b%d" % i, 40, 80 + 58 * i, w_, 18, c_, r=2 if w_ < 10 else 5); d.text("v%d" % i, 48 + w_, 95 + 58 * i, v, 14, "amber", anchor="start")
    d.text("t", 170, 36, "in each kilogram", 15)
    d.frame("Per kilogram, gasoline holds nearly **50 times** what a good battery does. An electric motor wins some back, since it wastes far less.")
    d.frame("For cars that's good enough. For a jet across the ocean, the batteries would weigh more than the plane can lift.")
    rule = Z("rule", "Amp-hours ÷ {{amps}} gives hours. {{Volts}} × amp-hours gives watt-hours, the {{energy}} it holds.", ["ohms", "Watts", "weight"], "Add up watts × hours for everything you'll run.")
    back = Ch("answer", "Will the 600 Wh battery run a 50-watt cooler all weekend, 48 hours nonstop?", ["No, that needs 2,400 Wh", "Yes, it has 120 Wh left over", "Yes, but only on 6 volts"], "50 × 48 = 2,400. It would last 12 hours. Bring ice, or a solar panel.", ["Multiply the watts by the hours.", "The voltage doesn't create energy."], label="Back to the tent", review=False)
    L(C, "battery", "How long will the battery last?", 9, "🔋", "read a battery's label, and plan what it can run and for how long.",
      [p, a, q1, q2, c, q3, s, q4, d, rule, back],
      [N("p1", "A 60 Wh laptop battery feeds a 15 W laptop. How many hours?", 4, "hours", "60 ÷ 15."),
       N("p2", "A 100 Wh battery is 20 V. How many amp-hours?", 5, "Ah", "100 ÷ 20."),
       TF("p3", "Two 12 V batteries in parallel give 24 volts.", False, "Still 12, but twice the amp-hours. In series they'd give 24."),
       Ch("p4", "Why does a battery act weak in deep cold?", ["Its chemistry slows down", "Its electrons freeze solid", "Its wires become longer"], "Warm it up and much of its strength returns.", ["Electrons don't freeze.", "They shrink a hair, and it doesn't matter."]),
       Ch("p5", "Which tells you how much energy a battery holds?", ["Watt-hours", "Volts", "Amps"], "Power times time.", ["Only the push.", "Only the flow right now."]),
       N("p6", "An electric car uses 30 kWh for 100 miles. How many miles on a 75 kWh battery?", 250, "miles", "75 ÷ 30 = 2.5 hundreds.")],
      ("amp-hours", "A battery is 12 V and 50 Ah. How much energy does it hold?", "12 × 50 = 600 watt-hours: enough for 60 watts for 10 hours."),
      ("battery-in", "What does a battery store?", "Chemicals that want to react. The reaction pushes electrons through the outside wire. It doesn't store electricity itself."))


def elec_mix(C):
    p = Sc("van", "Wire the van", "A camper van with a solar panel on its roof and a battery inside.")
    p.ground(204); p.path("v", rr(50, 90, 200, 96, 14) + "M250 120H284Q300 124 308 156V186H250Z", "sand"); p.path("wi", rr(72, 106, 50, 34, 5) + rr(138, 106, 50, 34, 5) + "M258 128H282L294 154H258Z", "ink"); p.path("wh", circ(96, 188, 17) + circ(266, 188, 17), "slate"); p.rect("s", 84, 72, 120, 12, "sky", r=2); p.path("sg", "M114 72V84M144 72V84M174 72V84", "ink", line=2); p.ball("sun", 290, 42, 16, "amber"); p.text("t", 170, 240, "12 V battery, 100 Ah", 16, "mint")
    p.frame("You're fitting out a camper van: a 12-volt battery of 100 amp-hours, a solar panel on the roof, lights, a fridge and a water pump.")
    steps = [p, N("m1", "How many watt-hours does a 12 V, 100 Ah battery hold?", 1200, "Wh", "12 × 100."),
             Ch("m2", "The lights, fridge and pump must each work on their own. How do you wire them?", ["In parallel", "In series", "In one long chain"], "Each gets the full 12 volts, and one can fail alone.", ["They'd share 12 volts, and one switch would cut all.", "A chain is series."]),
             N("m3", "The fridge uses 48 watts at 12 volts. How many amps does it draw?", 4, "amps", "48 ÷ 12."),
             N("m4", "At 4 amps, how many hours does the full 100 Ah battery run the fridge?", 25, "hours", "100 ÷ 4."),
             Ch("m5", "The pump sits at the far end of a long thin wire and runs weakly. What fixes it?", ["A thicker wire", "A longer wire", "A bigger fuse"], "Less resistance, so less voltage lost on the way.", ["That makes it worse.", "It only lets more current through before blowing."]),
             N("m6", "A wall-style hair dryer needs 1,200 watts. On 12 volts, how many amps is that?", 100, "amps", "1,200 ÷ 12. Ten times what it draws at home, so it needs cables as thick as your finger."),
             N("m7", "The solar panel gives 100 watts for 5 good hours a day. How many watt-hours is that?", 500, "Wh", "100 × 5. A bit less than half of what the fridge takes running nonstop.")]
    L(C, "elec-mix", "Can you live in a van on one battery?", 8, "🚐", "A mixed review. After this you can use volts, amps, watts, wiring and battery life on one job.", steps,
      [N("p1", "24 volts across 8 ohms. How many amps?", 3, "amps", "24 ÷ 8."),
       Ch("p2", "In series, two different lamps always share the same…", ["current", "voltage", "power"], "One path, one flow.", ["They share it out, not always equally.", "The higher resistance takes more."]),
       N("p3", "A wire's current triples. Its heat goes up how many times?", 9, "times", "3 × 3."),
       TF("p4", "Current is used up as it passes through a bulb.", False, "What goes in comes out. Energy is what the bulb takes."),
       Ch("p5", "You need the same power through a thinner wire. Raise the…", ["voltage", "current", "resistance"], "Fewer amps for the same watts.", ["That heats the wire.", "That wastes more."]),
       Ch("p6", "Touching both ends of a 12 V car battery with dry hands is harmless because…", ["your skin's resistance keeps the current tiny", "a car battery can only give a small current", "a car battery has no loop when it's in a car"], "12 ÷ 100,000 ohms is nothing. But drop a wrench across it and it can give hundreds of amps.", ["It can weld metal.", "You'd be the loop."])],
      ("i2r", "Current through a wire doubles. What happens to the heat it makes?", "It goes up 4 times. Heat goes with the current squared."))


def build(C):
    C.unit("electricity", "Electricity", "Volts, amps and watts: wiring a house, a van and a country.")
    for f in (bird, ohm, lights, breaker, grid, battery, elec_mix): f(C)
