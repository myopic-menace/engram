"""Unit 9 · Magnets and electronics: motors, generators, transformers, semiconductors, logic, capacitors, feedback."""
from phys import *


def motor(C):
    p = Sc("drill", "It just wants to spin", "A cordless drill beside a battery, a coil of wire and a magnet.")
    p.path("d", rr(90, 70, 150, 50, 14) + rr(110, 116, 40, 84, 8) + rr(100, 190, 62, 26, 6), "sand"); p.path("b", "M240 90H262V84L306 95L262 106V100H240Z", "slate"); p.path("s", turn(284, 95, 30, -60, 200), "amber", line=4); p.text("t", 170, 244, "inside: wire, magnets, a battery", 15)
    p.frame("Pull the trigger on a cordless drill. A battery just pushes charge around a wire.")
    p.frame("So how does a **push along a wire** turn into something that spins hard enough to drive a screw through oak?")
    m = Sc("wire", "A current makes a magnet", "A coil of wire with current through it has a north and a south end, just like a bar magnet.")
    m.rect("co", 60, 112, 208, 24, "slate", r=4, o=0); m.path("c", "".join("M{0} 150C{0} 90 {1} 90 {1} 150".format(80 + 24 * k, 80 + 24 * k + 24) for k in range(7)), "amber", line=5); m.text("n", 40, 136, "N", 20, "coral", o=0); m.text("s", 300, 136, "S", 20, "sky", o=0); m.text("t", 170, 214, "a coil, current off", 16)
    m.frame("In 1820 a teacher noticed a compass needle twitch beside a wire. Electric current makes **magnetism**. Wind the wire into a coil, and it adds up.")
    m.frame("Switch it on, and the coil has a north and a south end, like any magnet. Switch off: gone. Reverse the current, and north and south **swap**.", mg(show("n", "s"), tx(t="current on: a magnet")))
    m.frame("Slip an iron core inside and it's hundreds of times stronger. That's an **electromagnet**. It can lift a car, and drop it at the flick of a switch.", mg(show("co"), tx(t="with an iron core")))
    q1 = Ch("strong", "What makes an electromagnet stronger?", ["More turns of wire, and more current", "A longer wire laid out in a straight line", "A plastic core instead of an iron one"], "Each turn adds its bit, and each amp makes every turn stronger.", ["Straightened out, the effect spreads thin.", "Plastic does nothing for it."])
    r = Sc("spin", "Push, turn, flip", "A coil between two magnets: its north side is pushed around by the fixed north magnet until the current is flipped.")
    r.rect("mn", 20, 80, 50, 100, "coral", r=5); r.text("mnt", 45, 136, "N", 22, "ink"); r.rect("ms", 270, 80, 50, 100, "sky", r=5); r.text("mst", 295, 136, "S", 22, "ink"); r.path("c", rr(-70, -14, 70, 28, 5), "coral", x=170, y=130); r.path("c2", rr(0, -14, 70, 28, 5), "sky", x=170, y=130); r.path("e", rr(-70, -14, 70, 28, 5), "coral", x=170, y=130, rot=-10, o=0); r.path("e2", rr(0, -14, 70, 28, 5), "sky", x=170, y=130, rot=-10, o=0); r.ball("a", 170, 130, 8, "white"); r.path("t1", turn(170, 130, 88, 300, 350), "amber", line=4); r.path("t2", turn(170, 130, 88, 120, 170), "amber", line=4); r.text("t", 170, 246, "like poles push apart", 15)
    r.frame("Now put the coil on an axle, between two fixed magnets. Its north end faces north. Like poles **push apart**, so it swings away.")
    r.frame("Its north is drawn to the fixed south. A half turn, and it would stop there, stuck.", mg({"c": {"rot": 170}, "c2": {"rot": 170}}, hide("t1", "t2"), tx(t="opposite poles: it wants to stay")))
    r.frame("Unless you **flip the current** at that very moment. Now north faces north again, and it gets pushed on. Flip every half turn, and it never stops.", mg(hide("c", "c2"), show("e", "e2", "t1", "t2"), tx(t="flip the current: pushed on again")))
    q2 = Ch("flip", "What would a simple motor do if the current never flipped?", ["Turn halfway and stop", "Spin at double the speed", "Spin the opposite way"], "It would settle with north next to south, like a compass needle.", ["Nothing would keep pushing it on.", "It would swing once and stay."])
    q3 = Ch("rev", "How can a drill run backward?", ["Reverse the battery's connection", "Turn down the battery's voltage", "Use a longer coil on the inside"], "Reverse the current, and every push reverses.", ["That only slows it.", "That's not something a switch can do."])
    f = Sc("force", "Where the strength comes from", "Force on a wire equals field strength times current times length.")
    for i, (a_, t_) in enumerate([("stronger magnets", "× 2"), ("more current", "× 2"), ("more turns of wire", "× 2")]): f.text("a%d" % i, 50, 76 + 44 * i, a_, 17, anchor="start", o=0 if i else None); f.text("b%d" % i, 290, 76 + 44 * i, t_, 19, "amber", anchor="end", o=0 if i else None)
    f.text("t", 170, 226, "", 17, "mint")
    f.frame("The twist of a motor grows in step with three things. Stronger magnets.")
    f.frame("More current. More turns of wire. Double all three, and the motor twists **8 times** as hard.", mg(show("a1", "b1", "a2", "b2"), tx(t="twist × 8")))
    f.frame("Bear down on the drill and it slows, then draws more current to push back. Jam it, and the current soars until it smokes.", tx(t="harder work = more current"))
    q4 = N("tq", "A motor gives **{=t} newton-meters** at 5 amps. What does it give at **{=5*k} amps**?", "=t*k", "N·m", "{=k} times the current, {=k} times the twist.", vars={"t": [2, 3, 4], "k": [2, 3, 4]})
    rule = Z("rule", "A current makes a {{magnet}}. Like poles {{push}} apart. Flip the current every {{half}} turn, and the motor keeps spinning.", ["battery", "pull", "tenth"], "Modern motors do the flipping with electronics, thousands of times a second.")
    back = Ch("answer", "What spins the drill?", ["Magnets pushing on a coil with current in it", "Charge blowing on the blades like the wind", "Heat from the battery pushing on a piston"], "The same thing spins fans, disk drives, washing machines and electric cars.", ["Electrons weigh next to nothing.", "That's an engine."], label="Back to the drill", review=False)
    L(C, "motor", "How does a battery make a drill spin?", 9, "🔩", "explain how current and magnets make a motor turn, and what makes it stronger.",
      [p, m, q1, r, q2, q3, f, q4, rule, back],
      [Ch("p1", "A junkyard crane lifts cars with an electromagnet. To drop one, the driver…", ["switches off the current", "turns up the current", "turns the magnet over"], "No current, no magnet.", ["It would hold tighter.", "The other pole pulls iron just as well."]),
       TF("p2", "Two north poles pull on each other.", False, "Like poles push apart. Opposite ones pull."),
       Ch("p3", "A loudspeaker is a coil glued to a paper cone, near a magnet. Changing current makes the cone…", ["shake back and forth", "spin faster and faster", "glow with a dim light"], "Push, pull, push, pull: sound. It's a motor that never turns.", ["It isn't on an axle.", "It isn't a lamp."]),
       N("p4", "Twice the current and twice the magnet strength. How many times the twist?", 4, "times", "2 × 2."),
       Ch("p5", "A fan's motor is jammed by a toy. Why does it get hot?", ["It draws far more current when stopped", "It stops drawing any current when stopped", "It turns the air around it into heat"], "Unplug it before you reach in.", ["Then it would cool.", "The air isn't moving."]),
       Ch("p6", "Which metal does a magnet pull on strongly?", ["Iron", "Aluminum", "Copper"], "Also nickel and cobalt.", ["Barely at all.", "Barely at all."])],
      ("electromagnet", "What is an electromagnet?", "A coil of wire that acts as a magnet while current flows. An iron core makes it far stronger."),
      ("motor-flip", "Why must a motor's current keep flipping?", "Otherwise the coil would line up with the magnets after half a turn and stop."))


def generator(C):
    p = Sc("dam", "Falling water, bright lights", "Water falls through a dam and spins a wheel. Lights go on in a town.")
    p.rect("w", 14, 60, 90, 154, "deep", r=2); p.path("d", poly((104, 46), (122, 46), (170, 214), (104, 214)), "slate"); p.path("f", "M100 150Q150 150 186 196", "sky", line=6); p.wheel("wh", 206, 186, 22, "sky", 6); p.ground(216); p.path("l", "M230 186Q262 120 290 120", "amber", line=2.5); p.thing("h", HOUSE, 296, 214, "sand", scale=.7); p.ball("g", 296, 196, 8, "amber"); p.text("t", 190, 40, "no fuel, no flame", 16, anchor="start")
    p.frame("Water falls through a dam and spins a wheel. A hundred miles away, your lights come on.")
    p.frame("No fire, no battery. How does **spinning** become electricity?")
    m = Sc("ind", "Run the motor backward", "A magnet moves into a coil and a meter's needle swings; when the magnet rests, the needle rests.")
    m.path("c", "".join(arc(230 + 9 * k, 130, 34, 0, 359.5) for k in range(6)), "amber", line=3); mg_ = m.magnet("m", 80, 130, 90, 30); m.path("me", arc(250, 230, 34, -70, 70), "white", line=3); m.path("ne", "M0 0V-26", "coral", line=3, x=250, y=232); m.text("t", 90, 214, "magnet at rest: nothing", 15)
    m.frame("Hold a magnet beside a coil of wire. Nothing happens, for as long as you like.")
    m.frame("**Move** it in, and a current runs through the coil.", mg(mg_.at(x=190), {"ne": {"rot": 50}}, tx(t="moving in: current!")))
    m.frame("Pull it out, and the current runs the **other** way. It's the change that counts. This is **induction**, and Michael Faraday found it in 1831.", mg(mg_.at(x=110), {"ne": {"rot": -50}}, tx(t="moving out: reversed")))
    q1 = Ch("still", "A strong magnet sits still inside a coil. How much voltage does the coil give?", ["None", "A steady trickle", "The most it can"], "Only a **changing** magnetism makes a voltage.", ["It would be free energy forever.", "Strength alone does nothing. It has to change."])
    q2 = N("fast", "A generator gives **{=v} volts** at 100 turns a minute. The voltage grows in step with the speed. How many volts at **{=100*k} turns**?", "=v*k", "volts", "{=k} times as fast, {=k} times the voltage.", vars={"v": [6, 12, 20], "k": [2, 3, 5]})
    a = Sc("ac", "Round and round makes back and forth", "A turning coil gives a voltage that swings up and down like a wave: alternating current.")
    a.path("ax", "M30 130H316", "white", line=2); a.path("w", wave(30, 310, 130, 56, 140), "mint", line=5); a.text("p", 60, 62, "+170 V", 14, anchor="start"); a.text("n", 130, 208, "−170 V", 14); a.text("t", 170, 238, "one turn = one wave", 15); a.text("u", 226, 40, "", 15, "amber")
    a.frame("Spin a magnet inside a coil. North sweeps past, then south, so the push goes one way, then the other. That's **alternating current**, AC.")
    a.frame("In America the grid swings back and forth **60 times** a second. In most of the world, 50. A battery's steady flow is direct current, DC.", tx(u="60 hertz", t="60 waves each second"), ask="Why 170 volts, not 120?", more="The push keeps swinging between 0 and 170. It heats a toaster just as much as a steady 120 volts would, so that is the number on the label.")
    w = Sc("crank", "Nothing for free", "Turning a crank is easy with the lamp off and hard with it on.")
    w.wheel("wh", 90, 130, 40, "slate", 4); w.path("h", "M90 130L118 158", "sand", line=8); w.wires("w", (130, 130), (200, 130), (200, 96)); w.ball("g", 200, 80, 30, "amber", o=0); w.ball("b0", 200, 80, 18, "slate"); w.ball("b1", 200, 80, 18, "amber", o=0); w.path("t1", turn(90, 130, 58, -60, 60), "mint", line=4); w.text("t", 170, 220, "lamp off: easy", 17, "mint")
    w.frame("Turn a hand generator with nothing connected, and it spins freely.")
    w.frame("Switch the lamp on, and the crank suddenly gets **heavy**. The current makes its own magnetism, which always pushes back on what's moving it.", mg(show("b1"), {"g": {"o": .3}}, tx(t="lamp on: hard work")))
    w.frame("So your arm pays for the light, joule for joule. When a city turns on its lamps, the dam's wheels need **more water**.", tx(t="more light, more push"))
    q3 = Ch("bike", "Why does a bike with a wheel-powered lamp get harder to pedal when the lamp is on?", ["The current pushes back on the magnet", "The lamp's light pushes back on the bike", "The lamp adds more weight to the wheel"], "Energy isn't free. You pay in pedaling.", ["Light pushes, but immeasurably little.", "It weighs the same on or off."])
    s = Sc("src", "One trick, many wheels", "Coal, gas, nuclear, wind and falling water all spin a generator; solar panels do not.")
    for i, (n, h_) in enumerate([("gas, coal, nuclear", "steam, hot gas"), ("wind", "moving air"), ("dam", "falling water")]): s.text("a%d" % i, 24, 64 + 42 * i, n, 15, anchor="start"); s.text("b%d" % i, 180, 64 + 42 * i, h_, 15, "sky", anchor="start"); s.path("c%d" % i, "M294 {0}h20m0 0l-7 -5m7 5l-7 5".format(59 + 42 * i), "amber", line=2.5)
    s.text("t", 170, 206, "all of them spin the same machine", 15, "mint"); s.text("u", 170, 234, "", 15)
    s.frame("Nearly every power plant is just a different way to turn the same machine. A nuclear plant boils water to spin a wheel.")
    s.frame("The big exception is **solar panels**. Nothing moves in them at all. We'll get to those later.", tx(u="solar: no wheel"))
    q4 = Ch("brake", "An electric car slows by using its motor as a generator. What does the car get?", ["Braking and some charge back", "Braking, but at a cost in charge", "More speed and more charge"], "The push-back slows the car, and the current refills the battery. It's called regenerative braking.", ["It gains charge.", "You can't have both."])
    rule = Z("rule", "A {{changing}} magnetism makes a voltage in a coil. That's {{induction}}. A generator is a {{motor}} run backward.", ["steady", "friction", "battery"], "Faster change, more volts.")
    back = Ch("answer", "How does the dam make electricity?", ["The water spins magnets past coils", "The water rubs charge off the pipes", "The water carries charge to the town"], "The falling water does the pushing, and the current pushes back.", ["Rubbing makes sparks, not power for a city.", "The water runs on down the river."], label="Back to the dam", review=False)
    L(C, "generator", "How does a dam make electricity?", 9, "🏞️", "explain how motion becomes current, and why it's never free.",
      [p, m, q1, q2, a, w, q3, s, q4, rule, back],
      [Ch("p1", "A shake-up flashlight has a magnet sliding through a coil. It lights because the magnet…", ["keeps moving past the coil", "is very strong and stays put", "warms the coil by rubbing it"], "Change makes voltage.", ["Staying put gives nothing.", "The heat is tiny and doesn't light it."]),
       TF("p2", "Spinning a generator with nothing connected takes a lot of effort.", False, "With no current there's nothing to push back, apart from a little friction."),
       Ch("p3", "The current from a wall outlet…", ["switches direction many times a second", "always flows the same steady way around", "flows only when it's dark outside"], "120 flips a second in America: 60 there and 60 back.", ["That's a battery.", "No."]),
       N("p4", "A generator is turned with 500 watts and wastes 50 as heat. How many watts of electricity come out?", 450, "watts", "What goes in must come out."),
       Ch("p5", "Which plant doesn't spin a generator?", ["Solar panels", "Wind farm", "Coal plant"], "Light does the job directly.", ["The wind spins it.", "Steam spins it."]),
       Ch("p6", "A guitar's steel string vibrates over a magnet with a coil around it. The coil gives…", ["a small voltage that follows the string", "a steady voltage whatever the string does", "no voltage unless the guitar is moved"], "That signal goes to the amplifier. Nylon strings wouldn't work.", ["Only change makes voltage.", "The string's motion is enough."])],
      ("induction", "What is electromagnetic induction?", "A changing magnetism makes a voltage in a coil. A magnet sitting still makes none."),
      ("acdc", "What's the difference between AC and DC?", "AC keeps switching direction, 60 times a second on the American grid. DC flows one way, as from a battery."))


def transformer(C):
    p = Sc("pad", "No wire, no plug", "A phone lies on a charging pad and charges.")
    p.rect("pd", 70, 160, 200, 22, "slate", r=11); p.rect("ph", 90, 136, 160, 20, "sand", r=8); p.path("bo", "M176 66L160 92H172L166 112L186 84H174Z", "amber"); p.text("t", 170, 214, "charging", 17, "mint")
    p.frame("Lay your phone on a pad, and it charges. No metal touches metal: there's glass and plastic between them.")
    p.frame("So how does the energy get across the gap?")
    t = Sc("two", "One coil talks to another", "An alternating current in one coil makes changing magnetism, which makes a current in a second coil.")
    el = lambda cx: "".join("M{} {}a40 11 0 1 0 80 0a40 11 0 1 0 -80 0Z".format(cx - 40, 92 + 18 * k) for k in range(6)); t.path("a", el(90), "amber", line=4); t.path("b", el(250), "mint", line=4); t.path("f", "M140 112H200M140 136H200M140 160H200", "lav", line=3, o=0); t.text("ta", 90, 212, "coil 1: AC in", 15, "amber"); t.text("tb", 250, 212, "", 15, "mint"); t.text("tc", 170, 58, "", 15, "lav")
    t.frame("Two coils sit side by side, not touching. Feed **alternating** current into the first.")
    t.frame("Its magnetism swings back and forth all the time. The second coil feels that change, and a change makes a **voltage**. Energy has crossed the gap.", mg(show("f"), tx(tc="changing magnetism", tb="coil 2: AC out")))
    t.frame("That's your charging pad, and your electric toothbrush. It's also a **transformer**: the same two coils, wound on one iron ring so that nothing leaks.")
    q1 = Ch("dc", "What happens if you feed steady DC into the first coil?", ["Nothing comes out of the second coil", "The second coil gives steady DC too", "The second coil gives twice the voltage"], "Steady current, steady magnetism, no change. This is why the grid was built on AC.", ["It needs a change.", "Not without a change."])
    n = Sc("turns", "Count the turns", "A transformer with 10 turns on one side and 100 on the other multiplies voltage by 10.")
    n.path("co", rr(108, 78, 124, 94, 8), "slate", line=34); n.path("a", "".join("M84 {0}H132".format(104 + 14 * k) for k in range(4)), "amber", line=5); n.path("b", "".join("M208 {0}H256".format(98 + 6 * k) for k in range(10)), "mint", line=3); n.text("ta", 66, 120, "100", 16, "amber", anchor="end"); n.text("tb", 274, 120, "1,000", 16, "mint", anchor="start"); n.text("ua", 66, 140, "turns", 13, anchor="end"); n.text("ub", 274, 140, "turns", 13, anchor="start"); n.text("va", 80, 222, "120 V", 18, "amber"); n.text("vb", 260, 222, "", 18, "mint")
    n.frame("Now the clever part. Every turn of the second coil picks up the same bit of voltage, and the turns **add up**.")
    n.frame("Ten times the turns, **ten times the volts**: 120 in, 1,200 out. Fewer turns, fewer volts. That's how the grid steps up and down.", tx(vb="1,200 V"))
    n.frame("Free power? No. Ten times the volts comes with a **tenth** of the amps. Volts × amps stays the same. It's a lever for electricity.", tx(va="120 V, 10 A", vb="1,200 V, 1 A"))
    q2 = N("ratio", "A transformer has **{=n} turns** in and **{=n*k} turns** out. You feed it **{=v} volts**. How many volts come out?", "=v*k", "volts", "{=k} times the turns, {=k} times the volts.", vars={"n": [100, 200], "k": [2, 5, 10], "v": [12, 120]})
    q3 = N("amps", "A transformer turns **120 V at 1 A** into **{=120/k} V**. With nothing wasted, how many amps can it give?", "=k", "amps", "120 watts in, 120 watts out: 120 ÷ {=120/k} = {=k}.", [("=1/k", "Volts went down, so amps go up.")], vars={"k": [2, 5, 10, 24]})
    d = Sc("brick", "Inside a charger", "A phone charger: 120 volts AC goes in, is stepped down, straightened, and comes out as 5 volts DC.")
    names = [("120 V AC", "from the wall", "amber"), ("step down", "transformer", "slate"), ("one way", "diodes", "slate"), ("5 V DC", "to the phone", "mint")]
    for i, (a_, b_, c_) in enumerate(names): d.rect("r%d" % i, 40, 30 + 54 * i, 130, 36, c_, r=8); d.text("a%d" % i, 105, 53 + 54 * i, a_, 15, "ink" if c_ != "slate" else None); d.text("b%d" % i, 190, 53 + 54 * i, b_, 15, anchor="start")
    d.path("ar", "".join("M105 {}v12m0 0l-5 -6m5 6l5 -6".format(68 + 54 * i) for i in range(3)), "white", line=2.5)
    d.frame("The little block on your charger is a whole power station in miniature. It lowers the voltage, then turns AC into the one-way DC your phone wants.")
    d.frame("Old ones were heavy lumps of iron. New ones first chop the current **100,000 times** a second. Faster change needs a much smaller transformer.")
    q4 = Ch("cook", "An induction stove heats the pan but not the glass. How?", ["Its coil makes currents in the iron pan", "Its glass passes heat up from a flame", "Its glass top is a very hot heater"], "The changing magnetism drives current around in the pan's own metal, and that heats it. A glass bowl stays cold.", ["There's no flame.", "The glass only gets warm from the pan."])
    rule = Z("rule", "A transformer needs {{changing}} current. More turns means more {{volts}} and fewer {{amps}}. The power stays the same.", ["steady", "watts", "coils"], "Volts follow the turns.")
    back = Ch("answer", "What carries the energy from the pad to the phone?", ["Changing magnetism between two coils", "A tiny spark that jumps through the glass", "Warmth that flows from pad to phone"], "That's also why the phone must sit in the right spot: the coils have to line up.", ["No spark is needed.", "Any warmth is waste."], label="Back to the pad", review=False)
    L(C, "transformer", "How can a phone charge without a wire?", 8, "📱", "say how energy crosses a gap between coils, and work out what a transformer gives.",
      [p, t, q1, n, q2, q3, d, q4, rule, back],
      [N("p1", "240 V goes into 800 turns. The other coil has 40 turns. How many volts come out?", 12, "volts", "A twentieth of the turns: 240 ÷ 20."),
       TF("p2", "A transformer that doubles the voltage also doubles the power.", False, "It halves the current. Power stays the same, minus a little waste."),
       Ch("p3", "Why does a transformer hum?", ["Its iron shakes with the changing magnetism", "Its fan blows air through the metal box", "Its wires rub on each other as they spin"], "You hear twice the grid's 60 hertz: 120.", ["Most have no fan.", "Nothing spins."]),
       Ch("p4", "Why won't an aluminum or glass pan work well on many induction stoves?", ["The stove needs a magnetic metal like iron", "The stove needs something with a flat lid", "The stove needs a much heavier kind of pan"], "Try a fridge magnet: if it sticks, the pan works.", ["Lids don't matter.", "Weight doesn't matter."]),
       N("p5", "A step-up transformer has 50 turns in and 500 out. It's fed 10 amps. How many amps come out?", 1, "amps", "Ten times the volts, a tenth of the amps."),
       Ch("p6", "A metal detector finds a coin by…", ["making currents in it, and sensing them", "smelling the metal in the soil around it", "pulling on it with a strong magnet"], "The coin's own little current gives it away.", ["No nose needed.", "Most coins aren't magnetic."])],
      ("transformer", "How does a transformer change voltage?", "AC in one coil makes changing magnetism, which makes a voltage in the other. More turns give more volts and fewer amps."),
      ("dc-trans", "Why doesn't a transformer work on DC?", "Steady current makes steady magnetism. Without change there's no induction."))


def diode(C):
    p = Sc("led", "Ten times less power", "An old bulb uses 60 watts and is hot; an LED uses 8 watts and is cool, with the same light.")
    p.bulb("a", 90, 100, r=26); p.bulb("b", 250, 100, r=26, color="mint"); p.text("ta", 90, 160, "old bulb", 15); p.text("tb", 250, 160, "LED", 15); p.text("wa", 90, 190, "60 watts", 18, "coral"); p.text("wb", 250, 190, "8 watts", 18, "mint"); p.text("t", 170, 236, "the same light", 15)
    p.frame("An old bulb heats a wire until it glows. Nine tenths of its power comes out as **heat**.")
    p.frame("An LED gives the same light for 8 watts and stays cool enough to touch. It has no hot wire, no gas, nothing you can see. What's glowing?")
    s = Sc("si", "Neither yes nor no", "A grid of silicon atoms. A few added atoms leave loose electrons, or leave holes.")
    pts = [[76 + 46 * c, 60 + 44 * q] for q in range(4) for c in range(5)]
    s.path("g", "".join("M{} {}H{}".format(76, 60 + 44 * q, 260) for q in range(4)) + "".join("M{} 60V192".format(76 + 46 * c) for c in range(5)), "slate", line=3); s.dots("a", pts, 20, 12, "slate"); s.ball("x", 168, 104, 12, "lav", o=0); s.ball("e", 192, 82, 6, "sky", o=0); s.text("t", 170, 232, "pure silicon: hardly conducts", 15)
    s.frame("Copper has plenty of loose electrons, and glass has none. **Silicon** sits between: a semiconductor. In pure form it hardly conducts.")
    s.frame("Add one odd atom per million, with an electron to spare. Now it conducts. This kind is called **n-type**, for negative.", mg(show("x", "e"), tx(t="n-type: a spare electron")))
    s.frame("Add a different atom that's one electron **short**, and you get holes that electrons can hop into. That's **p-type**.", mg(hide("e"), {"x": {"o": 1}}, tx(t="p-type: a missing electron")))
    j = Sc("pn", "A one-way street", "P-type beside n-type. Current passes one way; reversed, the middle empties and nothing passes.")
    j.rect("p", 50, 90, 120, 80, "coral", r=5); j.rect("n", 170, 90, 120, 80, "sky", r=5); j.text("tp", 80, 80, "p: holes", 14, "coral"); j.text("tn", 256, 80, "n: electrons", 14, "sky"); j.dots("h", [[70 + 26 * c, 112 + 36 * q] for q in range(2) for c in range(4)], 8, 6, "ink"); j.dots("e", [[192 + 26 * c, 112 + 36 * q] for q in range(2) for c in range(4)], 8, 6, "white"); j.rect("gap", 128, 90, 84, 80, "slate", r=0, o=0); j.arrow("a", 90, 200, 160, 0, "mint"); j.text("t", 170, 236, "this way: current flows", 16, "mint")
    j.frame("Press a p and an n together. Push current one way, and electrons and holes stream toward each other and meet in the middle.")
    j.frame("Push the other way, and both are pulled **back** from the middle. It's left empty, and nothing gets through. It's a one-way valve: a **diode**.", mg(show("gap"), {"a": {"o": 0}}, tx(t="other way: blocked")))
    q1 = Ch("rev", "You put a battery in backward, and a gadget with a diode at its input…", ["stays off, unharmed", "runs in reverse", "runs just as well"], "The diode blocks the wrong direction. That's a cheap way to protect a circuit.", ["Nothing flows at all.", "Current can't pass."])
    q2 = Ch("rect", "The wall gives AC, back and forth. What does a single diode let through?", ["Only the pushes in one direction", "Only the biggest of the pushes", "Nothing, as they all cancel out"], "Four diodes in a clever square turn the other half around too. That's how chargers make DC.", ["Direction is what counts.", "Half of them get through."])
    l = Sc("light", "Where they meet, light", "In an LED an electron falls into a hole and gives off a flash of light; a bigger fall gives bluer light.")
    for i, (x, h_, c, n_) in enumerate([(70, 50, "coral", "red"), (170, 76, "leaf", "green"), (270, 104, "sky", "blue")]): l.path("s%d" % i, "M{0} {1}H{2}M{0} 190H{2}".format(x - 32, 190 - h_, x + 32), "white", line=3); l.ball("e%d" % i, x - 14, 190 - h_ - 8, 7, "amber"); l.arrow("a%d" % i, x - 14, 194 - h_, 0, h_ - 16, "amber"); l.path("w%d" % i, wave(x, x + 34, 168, 7, 12), c, line=3); l.text("n%d" % i, x, 216, n_, 15, c)
    l.text("t", 170, 244, "bigger fall, bluer light", 15)
    l.frame("In the right material, each time an electron drops into a hole it gives up its energy as a tiny flash of **light**. That's an LED: a light-emitting diode.")
    l.frame("The size of the drop sets the **color**. Red is a small drop. Blue is a big one, and so hard to make that the people who managed it won a Nobel Prize.")
    q3 = Ch("volt", "Which LED needs the highest voltage to light up?", ["Blue", "Green", "Red"], "The biggest drop needs the biggest push: about 3 volts, against 2 for red.", ["In between.", "The smallest drop."])
    q4 = N("save", "You swap **{=n} bulbs** of 60 watts for LEDs of 10 watts. How many watts do you save?", "=n*50", "watts", "50 watts each: {=n} × 50 = {=n*50}.", vars={"n": [4, 6, 10]})
    rule = Z("rule", "A {{diode}} lets current through one way only. In an LED, electrons fall into {{holes}} and give off light. A bigger fall gives {{bluer}} light.", ["magnet", "wires", "slower"], "Run it backward, letting light push the electrons up, and you have a solar cell.")
    back = Ch("answer", "Why does an LED stay so cool?", ["It makes light directly, not by heating", "It uses a very thin and cold gas inside", "It has a small fan hidden in its base"], "An old bulb must be white-hot to glow at all.", ["There's no gas.", "No fan either."], label="Back to the bulbs", review=False)
    L(C, "diode", "Why does an LED use so little power?", 9, "💡", "explain what a semiconductor is, how a diode blocks current, and how an LED makes light.",
      [p, s, j, q1, q2, l, q3, q4, rule, back],
      [Ch("p1", "What makes silicon useful for electronics?", ["Its conducting can be controlled", "It conducts better than copper", "It never conducts anything"], "A pinch of other atoms, or a nearby voltage, turns it from a poor conductor into a good one.", ["Far worse.", "Then it'd be glass."]),
       TF("p2", "An LED lights up whichever way round you connect it.", False, "It's a diode. Backward, no current flows."),
       Ch("p3", "A solar panel has a diode in its line to the battery. Why?", ["To stop the battery draining at night", "To make the panel shine after dark", "To raise the battery's voltage by day"], "Current can go in but not back out.", ["You wouldn't want that.", "It can't."]),
       Ch("p4", "White LEDs usually are…", ["blue LEDs with a yellow coating", "a tiny white-hot piece of wire", "old bulbs in a smaller package"], "Blue plus yellow looks white to your eye.", ["That's the old kind.", "Quite different inside."]),
       N("p5", "An LED uses 10 W for 5 hours a day. How many watt-hours in 10 days?", 500, "Wh", "10 × 5 × 10."),
       Ch("p6", "An electron falling into a hole gives off red light in one LED and infrared in another. In which is the fall bigger?", ["The red one", "The infrared one", "The same in both"], "Infrared is past red, with less energy still. Your TV remote uses it.", ["Less energy, so a smaller fall.", "Color comes from the size of the fall."])],
      ("semiconductor", "What is a semiconductor?", "A material like silicon that normally conducts poorly, but conducts well when a few other atoms are added or a voltage is applied."),
      ("diode-card", "What does a diode do?", "Lets current through in one direction only. An LED is a diode that gives off light."))


def transistor(C):
    p = Sc("chip", "A thumbnail of sand", "A phone chip the size of a thumbnail, holding 15 billion switches.")
    p.rect("c", 110, 70, 120, 120, "slate", r=8); p.path("pi", "".join("M{0} 70V56M{0} 190V204".format(124 + 18 * k) for k in range(6)) + "".join("M110 {0}H96M230 {0}H244".format(84 + 18 * k) for k in range(6)), "amber", line=4); p.path("g", "".join(cells(122, 82, 96, 96, 8, 8, 3, 2)), "lav", o=.6); p.text("t", 170, 238, "15 billion switches", 17, "amber")
    p.frame("The chip in a phone is a sliver of purified sand. It plays video, knows your voice and beats you at chess.")
    p.frame("It does all that with one part, copied **15 billion** times: a switch. How can a switch think?")
    s = Sc("sw", "A switch with no finger", "A transistor: a gate voltage opens a channel between source and drain.")
    s.rect("b", 50, 140, 240, 60, "slate", r=6); s.rect("a", 60, 140, 60, 26, "sky", r=4); s.rect("d", 220, 140, 60, 26, "sky", r=4); s.rect("ox", 118, 130, 104, 9, "white", r=1); s.rect("g", 118, 102, 104, 27, "amber", r=4); s.text("gt", 170, 121, "gate", 15, "ink"); s.rect("ch", 118, 141, 104, 11, "sky", r=1, o=0); s.arrow("i", 100, 153, 136, 0, "mint", o=0); s.text("v", 170, 88, "gate: 0 V", 16); s.text("t", 170, 232, "OFF: nothing gets across", 16)
    s.frame("Here's the switch, a **transistor**. Two wires reach the silicon, with a gap between them. Above the gap, behind a sliver of glass, sits a third: the **gate**.")
    s.frame("Put about a volt on the gate. It pulls electrons up into the gap, and the gap **conducts**. The switch is on.", mg(show("ch", "i"), tx(v="gate: 1 V", t="ON: current flows")))
    s.frame("No moving parts, so it can flip **billions** of times a second. The gap is now under 20 nanometers, about a hundred atoms across.")
    q1 = Ch("gate", "What does a transistor's gate do?", ["A small voltage there turns the current on", "A small motor there moves the two wires", "A small light there heats up the silicon"], "One electric signal controls another. That's the whole secret.", ["Nothing moves.", "No light needed."])
    a = Sc("gates", "Switches that decide", "Two switches in a row pass current only if both are on: AND. Side by side, either will do: OR.")
    a.wires("w1", (30, 80), (90, 80)); a.wires("w2", (130, 80), (180, 80)); a.wires("w3", (220, 80), (270, 80)); a.path("s1", "M90 80L128 60", "amber", line=4); a.path("s2", "M180 80L218 60", "amber", line=4); a.ball("l", 286, 80, 14, "slate"); a.text("t1", 170, 40, "in a row: AND", 16, "mint"); a.wires("x1", (30, 180), (110, 180), (110, 156), (130, 156), o=0); a.wires("x2", (110, 180), (110, 204), (130, 204), o=0); a.wires("x3", (170, 156), (190, 156), (190, 204), (170, 204), o=0); a.wires("x4", (190, 180), (270, 180), o=0); a.path("s3", "M130 156L168 138", "amber", line=4, o=0); a.path("s4", "M130 204L168 186", "amber", line=4, o=0); a.ball("l2", 286, 180, 14, "slate", o=0); a.text("t2", 170, 238, "side by side: OR", 16, "mint", o=0)
    a.frame("Put two switches **in a row**. The lamp lights only if the first **and** the second are on. The wiring has made a decision.")
    a.frame("Put them **side by side**, and either one **or** the other will do. These are **logic gates**.", show("x1", "x2", "x3", "x4", "s3", "s4", "l2", "t2"))
    q2 = Ch("and", "A microwave runs only if the door is shut and the start button is pressed. How are the two switches wired?", ["In a row, as AND", "Side by side, as OR", "Either way will do"], "Both must be on for current to pass.", ["Then opening the door wouldn't stop it.", "Only one is safe."])
    q3 = Ch("or", "A car's inside light comes on when any door opens. Its door switches make…", ["an OR", "an AND", "neither one"], "One door is enough.", ["Then all doors would have to be open at once.", "It's a clear case of one of them."])
    b = Sc("add", "Now it can add", "Adding 1 and 1 in ones and zeros gives 10. An AND gate finds the carry.")
    rows = [("0 + 0", "0 0"), ("0 + 1", "0 1"), ("1 + 0", "0 1"), ("1 + 1", "1 0")]
    for i, (l_, r_) in enumerate(rows): b.text("a%d" % i, 90, 74 + 38 * i, l_, 20); b.text("e%d" % i, 150, 74 + 38 * i, "=", 20); b.text("c%d" % i, 200, 74 + 38 * i, r_[0], 22, "amber" if r_[0] == "1" else None); b.text("d%d" % i, 226, 74 + 38 * i, r_[2], 22, "mint" if r_[2] == "1" else None)
    b.path("bx", rr(186, 165, 28, 31, 6), "amber", line=2.5, o=0); b.text("t", 170, 36, "on = 1, off = 0", 16); b.text("u", 170, 236, "", 15, "amber")
    b.frame("Call on **1** and off **0**. With only two digits, 1 + 1 has to be written 10, as 9 + 1 is for us.")
    b.frame("Look at the left digit, the carry. It's 1 only when the first **and** the second are 1. An AND gate computes it. A few more gates do the other digit.", mg(show("bx"), tx(u="1 only if both are 1: an AND")))
    b.frame("Chain 64 of these adders, and you can add huge numbers in a billionth of a second. Everything else, pictures, words, chess, is built from such steps.")
    q4 = N("bits", "Each switch holds a 0 or a 1. How many different patterns can **{=n} switches** make?", "=2^n", "patterns", "Each switch doubles the count: 2 multiplied by itself {=n} times.", [("=2*n", "Each new switch **doubles** the patterns.")], vars={"n": [3, 4, 5]})
    h = Sc("heat", "Why chips get hot", "Each flip wastes a tiny bit of energy; billions of switches flipping billions of times a second make heat.")
    h.text("a", 170, 70, "one flip: almost nothing", 17); h.text("b", 170, 114, "× billions of switches", 17, o=0); h.text("c", 170, 152, "× billions of times a second", 17, o=0); h.text("d", 170, 204, "= a hot chip", 20, "coral", o=0)
    h.frame("Every flip shoves a little charge in and out, and wastes a hair of energy as heat.")
    h.frame("Multiply by billions, twice. That's why phones get warm and data centers need rivers of cooling. Cooling, not cleverness, often limits speed.", show("b", "c", "d"))
    rule = Z("rule", "A transistor is a switch turned on by a {{voltage}} on its gate. Two in a row make {{AND}}. Two side by side make {{OR}}.", ["magnet", "NOT", "ADD"], "Stack up enough of them and you get a computer.")
    back = Ch("answer", "So how can a switch think?", ["It can't, but switches wired together can calculate", "It can, because silicon behaves a lot like a brain", "It can, because each one stores its own little program"], "One is dumb. The wiring between billions of them is where the cleverness sits.", ["It's just purified sand.", "Each is only on or off."], label="Back to the chip", review=False)
    L(C, "transistor", "How can a piece of sand do math?", 9, "🧠", "explain what a transistor does, and build AND and OR out of switches.",
      [p, s, q1, a, q2, q3, b, q4, h, rule, back],
      [Ch("p1", "Two people must both turn a key to open a vault. That's an…", ["AND", "OR", "ADD"], "One key is not enough.", ["Then either key would do.", "Nothing is being added up."]),
       N("p2", "One byte is 8 switches. Each one doubles the patterns. 7 switches make 128. How many do 8 make?", 256, "patterns", "128 × 2."),
       TF("p3", "A transistor has a tiny arm that moves to close the circuit.", False, "Nothing moves but electrons. That's why it's fast and lasts for decades."),
       Ch("p4", "A small signal from a guitar controls a big current to a loudspeaker. The transistor works as…", ["an amplifier", "a battery", "a transformer"], "Partly on, it lets through a large copy of the small signal.", ["The energy comes from the power supply.", "No coils here."]),
       Ch("p5", "Why does a laptop slow down when it gets too hot?", ["It flips less often to make less heat", "It runs out of electrons in the heat", "It has to wait for its battery to cool"], "Fewer flips, less heat, less speed.", ["They don't run out.", "It's the chip's own limit."]),
       N("p6", "In ones and zeros, 1 + 1 is written with two digits. The left one is 1. What's the right one?", 0, None, "10 in binary means one two and no ones.")],
      ("transistor-card", "What is a transistor?", "An electric switch with no moving parts. A small voltage on its gate turns the current on or off."),
      ("logic", "How do you make AND and OR from switches?", "AND: two switches in a row, both must be on. OR: two side by side, either one will do."))


def capacitor(C):
    p = Sc("flash", "A blink of lightning", "A small camera with a bright flash.")
    p.rect("c", 90, 110, 160, 96, "slate", r=12); p.path("l", circ(170, 160, 32), "ink"); p.path("l2", circ(170, 160, 20), "deep"); p.rect("f", 200, 90, 40, 24, "white", r=4); p.path("r", "M220 78V40M196 82L176 52M246 84L272 58M190 98L156 90M252 100H290", "amber", line=4, o=0); p.text("t", 170, 238, "one AA battery inside", 15)
    p.frame("A camera flash lights a whole room. For an instant it uses about **5,000 watts**.", show("r"))
    p.frame("It runs on one small battery that can barely give 3 watts. Where do the other 4,997 come from?", tx(t="battery: 3 watts at most"))
    c = Sc("plates", "A place to park charge", "Two metal plates facing each other. A battery piles electrons on one and takes them from the other.")
    c.rect("a", 100, 60, 14, 120, "slate", r=2); c.rect("b", 226, 60, 14, 120, "slate", r=2); c.dots("n", [[88, 72 + 16 * k] for k in range(7)], 0, 6, "sky"); c.dots("p", [[252, 72 + 16 * k] for k in range(7)], 0, 6, "coral"); c.path("f", "M124 90H216M124 120H216M124 150H216", "lav", line=3, o=0); c.text("m", 170, 44, "a thin gap", 15); c.text("t", 170, 220, "two plates, not touching", 16)
    c.frame("Meet the **capacitor**: two sheets of metal with a thin gap between them.")
    c.frame("Connect a battery. Electrons pile up on one plate and leave the other. They can't cross the gap, but they pull on each other across it.", mg({"n": {"n": 7}, "p": {"n": 7}}, show("f"), tx(t="charged")))
    c.frame("Take the battery away, and the charge **stays**, pressed up against the gap. Join the plates with a wire, and it all rushes back at once.", tx(m="", t="energy, waiting"))
    q1 = Ch("diff", "How does a capacitor differ from a battery?", ["It holds less but can release it far faster", "It holds more but lets it out quite slowly", "It makes its own charge from chemicals"], "No chemistry to wait for, just charge that wants to go home.", ["A battery of the same size holds hundreds of times more.", "That's the battery."])
    t = Sc("time", "Slow in, fast out", "Fifteen joules gathered over 5 seconds at 3 watts, then released in 3 thousandths of a second at 5,000 watts.")
    X, Y = t.axes("g", (0, 6), (0, 5), [0, 2, 4, 6], [0, 5], x0=60, x1=316, y0=170, y1=50, xl=(), yl=(), xname=None, yname="watts")
    t.path("a", poly((60, 166), (274, 166), (274, 170), (60, 170)), "sky"); t.rect("b", 276, 50, 5, 120, "amber", r=1, o=0); t.text("ta", 164, 156, "3 watts for 5 seconds", 14, "sky"); t.text("tb", 266, 66, "5,000 watts for 0.003 s", 14, "amber", anchor="end", o=0); t.text("u", 170, 216, "", 17, "mint")
    t.frame("**Power is energy per second.** The battery trickles 3 watts into the capacitor for 5 seconds. That's the whine you hear. It adds up to 15 joules.")
    t.frame("Then the capacitor lets all 15 go in 3 **thousandths** of a second. Same energy, 5,000 watts.", mg(show("b", "tb"), tx(u="3 × 5 = 5,000 × 0.003 = 15 joules")))
    q2 = N("fill", "A battery feeds a capacitor at **{=p} watts** for **{=t} seconds**. How many joules does it hold?", "=p*t", "joules", "{=p} × {=t} = {=p*t}.", vars={"p": [2, 3, 5], "t": [4, 6, 10]})
    q3 = N("defib", "A defibrillator releases **{=e} joules** in a hundredth of a second. How many watts is that?", "=e*100", "watts", "A hundred such bursts would fit in a second: {=e} × 100 = {=e*100}.", vars={"e": [150, 200, 300]})
    r = Sc("curve", "Fast at first", "A capacitor's voltage rises quickly, then more and more slowly toward full.")
    X, Y = r.axes("g", (0, 5), (0, 1), [0, 1, 2, 3, 4, 5], [0, .5, 1], x0=56, x1=316, y0=196, y1=36, xl=(), yl=(), xname="time", yname="charge")
    r.path("c", curve(X, Y, lambda v: 1 - math.exp(-v), 0, 5), "mint", line=5); r.text("a", 190, 130, "slower and slower", 14)
    r.frame("Filling starts fast. But the charge already on board pushes back at newcomers, so it slows, and slows, on the way to full.")
    r.frame("A resistor in the line sets how long it takes. Together they make a simple **timer**: the pause of your car's wipers, the blink of a light.")
    q4 = Ch("smooth", "A phone charger's current comes in pulses, but the phone needs a steady flow. How does a capacitor help?", ["It fills on each pulse and empties between", "It blocks every pulse from getting through", "It turns each of the pulses into warmth"], "Like a water tank fed by a hand pump: jerky in, smooth out.", ["Then nothing would charge.", "That would waste them."])
    w = Sc("warn", "It bites after dark", "A capacitor inside an unplugged appliance can stay charged for minutes or days.")
    w.rect("m", 80, 70, 180, 120, "slate", r=10); w.rect("d", 92, 84, 110, 92, "ink", r=6); w.path("z", "M236 90L220 126H232L224 160L250 116H238L246 90Z", "amber"); w.text("t", 170, 226, "unplugged, and still 2,000 volts inside", 15, "coral")
    w.frame("Pulling the plug doesn't empty a capacitor. The one in a microwave can hold a **deadly** charge long after. That's why the back says not to open it.")
    rule = Z("rule", "A capacitor stores {{charge}} on two plates. It holds {{less}} than a battery but lets go much {{faster}}.", ["light", "more", "slower"], "Power is energy ÷ time, so a short burst can be huge.")
    back = Ch("answer", "Where does the flash get its 5,000 watts?", ["From energy saved up over several seconds", "From a second battery that is hidden inside", "From the light that bounces off your face"], "That's why you wait between flashes.", ["One battery is enough, if you wait.", "That comes after."], label="Back to the camera", review=False)
    L(C, "capacitor", "How does a tiny battery make a huge flash?", 8, "📸", "say what a capacitor does, and turn energy and time into power.",
      [p, c, q1, t, q2, q3, r, q4, w, rule, back],
      [N("p1", "20 joules are released in a tenth of a second. How many watts?", 200, "watts", "Ten such bursts fit in a second: 20 × 10."),
       Ch("p2", "Best for running a radio all day:", ["A battery", "A capacitor", "Either one"], "Lots of energy, let out slowly.", ["It would be empty in moments.", "Quite different jobs."]),
       TF("p3", "Electrons jump across the gap inside a capacitor as it charges.", False, "They pile up on one side and leave the other. If they do jump, it has broken."),
       Ch("p4", "A city bus stores energy in big capacitors at each stop. What's the main plus?", ["It can charge in under a minute", "It can drive all day on one charge", "It can carry a lot more people"], "Fast in, fast out. But they hold little, so it must stop often.", ["That needs a battery.", "Seats aren't the point."]),
       Ch("p5", "A touchscreen knows where your finger is because…", ["your finger changes the charge stored there", "your finger warms the glass a little there", "your finger pushes a tiny button down there"], "Your finger and the screen make a small capacitor. That's why ordinary gloves don't work.", ["A warm sausage works, but so does a cold one.", "The glass doesn't bend."]),
       Ch("p6", "To make a capacitor hold more, make its plates…", ["bigger and closer together", "smaller and farther apart", "thicker and much heavier"], "More room, and a stronger pull across the gap.", ["Both make it hold less.", "Only the facing surface counts."])],
      ("cap", "What is a capacitor?", "Two metal plates with a thin gap. It stores charge, less than a battery, but can release it in an instant."),
      ("burst", "How can a 3-watt battery make a 5,000-watt flash?", "Save its energy in a capacitor for several seconds, then release it in a few thousandths of a second. Power = energy ÷ time."))


def control(C):
    p = Sc("hill", "A foot that isn't there", "A car on cruise control starts up a hill.")
    p.path("g", "M14 200H120Q180 200 230 150T326 100", "slate", line=5); p.car("c", 70, 180); p.text("s", 70, 140, "65 mph", 17, "mint"); p.text("t", 170, 238, "cruise control: set to 65", 15)
    p.frame("You set the cruise control to 65 and take your foot off the gas.")
    p.frame("The road tilts up. The car hesitates, the engine growls, and it's back to 65. **Nobody told it about the hill.** How did it know?", mg({"c": {"x": 208, "y": 146, "rot": -34}, "cw": {"x": 208, "y": 146, "rot": -34}, "s": {"x": 196, "y": 100}}, tx(s="64… 65 mph")))
    l = Sc("loop", "Measure, compare, correct", "A loop: sensor measures the speed, compare with the goal, push the gas, and around again.")
    for i, (x, y, t_, c_) in enumerate([(170, 48, "measure the speed", "sky"), (260, 130, "compare to 65", "amber"), (170, 212, "adjust the gas", "mint"), (80, 130, "speed changes", "sand")]): l.chip("b%d" % i, x - 66, y - 18, 132, 36, t_, c_, 14)
    l.path("a", "M240 56Q268 66 268 106m0 0l-6 -8m6 8l6 -8M268 152Q264 196 240 206m0 0l10 0m-10 0l5 -8M100 206Q74 196 72 152m0 0l-6 8m6 -8l6 8M72 108Q76 66 100 54m0 0l-10 0m10 0l-5 8", "white", line=2.5)
    l.frame("It doesn't know about hills at all. It only does this, many times a second: **measure** the speed, **compare** it with the goal, and **correct**.")
    l.frame("Too slow? More gas. Too fast? Less. The result feeds back into the next measurement. That's a **feedback loop**.")
    l.frame("The gap between where you are and where you want to be is called the **error**. Hills, wind, a full trunk: it needn't know the cause.")
    q1 = Or("steps", "Put the steps of cruise control in order.", ["Measure the speed", "Compare it with 65", "Change the gas a little", "Measure the speed again"], "Around and around, many times a second.")
    q2 = Ch("which", "Which of these uses feedback?", ["An oven that keeps itself at 350 °F", "A toaster that runs for two minutes", "A light that you switch on by hand"], "It measures the heat and corrects. A toaster just counts, so frozen bread comes out pale.", ["It never checks the toast.", "It does only what you do."])
    o = Sc("over", "Too eager, too shy", "Speed over time: a gentle controller creeps to the goal, an eager one overshoots and swings.")
    X, Y = o.axes("g", (0, 10), (0, 1.8), [0, 5, 10], [0, 1], x0=52, x1=316, y0=200, y1=30, xl=(), yl=(), xname="time", yname="speed")
    o.path("goal", "M52 {0}H316".format(f1(Y(1))), "amber", line=2); o.text("gt", 312, Y(1) + 18, "goal", 14, "amber", anchor="end"); o.path("a", curve(X, Y, lambda v: 1 - math.exp(-v * .28), 0, 10), "sky", line=4); o.path("b", curve(X, Y, lambda v: 1 - math.exp(-v * .16) * math.cos(1.9 * v), 0, 10, 90), "coral", line=4, o=0); o.path("c", curve(X, Y, lambda v: 1 - math.exp(-v * .95) * (1 + .6 * v), 0, 10), "mint", line=4, o=0); o.text("t", 184, 24, "gentle: slow to arrive", 15)
    o.frame("How hard should it correct? Too gently, and it takes forever to get there.")
    o.frame("Too hard, and it shoots past, then brakes too much, then speeds up again. It **swings** back and forth.", mg(show("b"), {"a": {"o": .25}}, tx(t="eager: overshoots and swings")))
    o.frame("The art is in between. Good controllers also watch **how fast** the error shrinks, and ease off early, as you do when you roll up to a stop sign.", mg(show("c"), {"b": {"o": .25}}, tx(t="well tuned: quick and calm")))
    q3 = N("gain", "A controller adds **{=k} units** of gas for every mph it's too slow. The car is **{=e} mph** under the goal. How many units does it add?", "=k*e", "units", "{=k} × {=e} = {=k*e}. The bigger the error, the bigger the push.", vars={"k": [2, 3, 5], "e": [2, 4, 6]})
    d = Sc("delay", "The hotel shower", "A shower whose water takes ten seconds to respond swings between scalding and icy.")
    d.path("s0", "M60 40H120V62", "slate", line=8); d.path("s", "M96 60H144L136 74H104Z", "slate"); d.path("w", "M108 82L100 150M120 82V150M132 82L140 150", "sky", line=4); d.path("h", "M108 82L100 150M120 82V150M132 82L140 150", "coral", line=4, o=0); d.man("m", 120, 192); d.path("pi", "M200 60H310", "slate", line=8); d.text("a", 256, 46, "a long pipe", 14); d.text("t", 170, 244, "cold… turn it up… still cold…", 16, "sky")
    d.frame("You know bad control from a hotel shower. It's cold, so you turn it hotter. Nothing. Hotter still.")
    d.frame("Ten seconds later: scalding. You wrench it back, and freeze. The trouble is **delay**. You keep correcting for something that's already on its way.", mg(hide("w"), show("h"), tx(t="…now it's boiling")))
    d.frame("The cure is the same for people and machines: smaller corrections, and wait to see what they did.", tx(t="turn a little, then wait"))
    q4 = Ch("slow", "Your house takes an hour to respond to its heater. What does a clever thermostat do?", ["Shuts off a bit before the goal", "Runs until well past the goal", "Heats harder near the goal"], "The heat already in the pipes will finish the job.", ["Then it overshoots.", "It should ease off."])
    x = Sc("ex", "It's everywhere", "Feedback loops: body temperature, drones, rockets, the grid.")
    x.lines("l", 40, 66, ["your body: sweat or shiver at 98.6 °F", "a drone: 4 motors, 500 checks a second", "a landing rocket: tilts its engine", "the grid: 60 turns a second"], 15, 40, shown=1)
    x.frame("Your body does it: too warm, you sweat; too cold, you shiver.", show("l0"))
    x.frame("A drone would tumble in half a second without it. A rocket balances on its flame like a broom on your hand. Much of engineering is a good loop.", show("l1", "l2", "l3"))
    rule = Z("rule", "Feedback: {{measure}}, compare, correct, repeat. Correct too {{hard}} and it swings. {{Delay}} makes that worse.", ["guess", "gently", "Speed"], "It needn't know the cause, only the error.")
    back = Ch("answer", "How did the car know about the hill?", ["It only noticed that its speed dropped", "It saw the hill ahead with its camera", "It had a map of all the hills stored"], "Newer cars do add maps and radar, but plain cruise control never needed them.", ["The plain kind has no camera.", "It has no map."], label="Back to the hill", review=False)
    L(C, "control", "How does cruise control know about hills?", 9, "🎛️", "spot a feedback loop, and say why some of them swing out of control.",
      [p, l, q1, q2, o, q3, d, q4, x, rule, back],
      [Ch("p1", "A microphone picks up its own loudspeaker, and the room fills with a screech. This feedback…", ["adds to the error each time around", "shrinks the error each time around", "has nothing to do with a loop"], "Louder makes louder. Useful loops push the other way.", ["Then it would fade.", "It's a loop, just the wrong kind."]),
       TF("p2", "A lawn sprinkler on a timer uses feedback.", False, "It never checks the soil. It waters in the rain."),
       Ch("p3", "A new driver steers in a zigzag. In control terms, they…", ["correct too hard and too late", "correct too little and too soon", "have no goal to steer toward"], "Overshoot and delay.", ["That gives a slow drift.", "They're trying to stay in the lane."]),
       Ch("p4", "What does a control loop need first?", ["A way to measure", "A strong motor", "A fast computer"], "You can't correct what you can't see.", ["Strength without measuring is blind.", "Old steam engines did it with spinning balls."]),
       N("p5", "A thermostat is set to 70. The room is at 64. How big is the error, in degrees?", 6, "degrees", "70 − 64."),
       Ch("p6", "A self-balancing scooter tips forward. Its controller…", ["drives the wheels forward", "drives the wheels backward", "locks both wheels in place"], "It puts the wheels back under you, like balancing a broom.", ["You'd fall on your face.", "Same result."])],
      ("feedback", "What are the steps of a feedback loop?", "Measure, compare with the goal, correct, and repeat."),
      ("overshoot", "Why does a control system swing back and forth?", "It corrects too hard, or its measurements come too late, so it keeps overshooting."))


def magnet_mix(C):
    p = Sc("car", "Inside an electric car", "An electric car with its battery, controller and motor.")
    p.ground(190); p.car("c", 170, 158, "sand", scale=3.2); p.rect("b", 110, 166, 96, 14, "leaf", r=3); p.text("bt", 158, 232, "battery", 14, "leaf"); p.path("l1", "M158 220V184", "leaf", line=2); p.ball("m", 232, 170, 9, "amber"); p.text("mt", 266, 232, "motor", 14, "amber"); p.path("l2", "M262 220L236 180", "amber", line=2); p.text("t", 170, 60, "no engine, no exhaust", 15)
    p.frame("An electric car: a battery, a box of electronics, and a motor the size of a watermelon that out-pulls a big engine.")
    steps = [p, Ch("m1", "The battery gives DC, but the motor needs its magnetism to keep swinging around. What does the box of electronics do?", ["Turns the current on, off and around", "Raises the battery's stored energy", "Turns the motor's heat into current"], "Transistors flip it thousands of times a second. It's a motor's flipping switch with no moving parts.", ["Nothing can add energy for free.", "That's not possible here."]),
             N("m2", "The motor gives 100 N·m at 200 amps. You floor it, and it gets 600 amps. How many N·m now?", 300, "N·m", "Three times the current, three times the twist."),
             Ch("m3", "You lift your foot, and the car slows by itself. Why?", ["The motor is now a generator", "The motor is now a heavy fan", "The motor locks its magnets"], "The wheels turn it, and the current it makes pushes back.", ["No blades.", "Magnets don't lock."]),
             N("m4", "At home a transformer feeds the charger. It has 300 turns in at 120 volts. How many turns out for 240 volts?", 600, "turns", "Twice the volts, twice the turns."),
             Ch("m5", "Which part keeps the car in its lane by itself?", ["A camera and a feedback loop", "A stronger magnet and a diode", "A timer and a large capacitor"], "Measure where the lines are, compare, steer, repeat.", ["Nothing there can see.", "A timer can't see the road."]),
             Ch("m6", "The car should start only if the brake is pressed and the key is inside. That's an…", ["AND", "OR", "either one"], "Both are needed.", ["Then the key alone would do.", "They're quite different."]),
             N("m7", "Braking gives back 60% of 500 kJ. How many kJ return to the battery?", 300, "kJ", "0.6 × 500.")]
    L(C, "magnet-mix", "What's inside an electric car?", 8, "🚙", "A mixed review. After this you can explain an electric car with motors, coils, switches and loops.", steps,
      [Ch("p1", "A magnet rests inside a coil. The coil gives…", ["no voltage", "a small voltage", "a large voltage"], "It must change.", ["None at all.", "None at all."]),
       Ch("p2", "Which lets current through one way only?", ["A diode", "A resistor", "A capacitor"], "A one-way street.", ["It slows both ways.", "It stores charge."]),
       N("p3", "10 joules in a hundredth of a second. How many watts?", 1000, "watts", "10 × 100."),
       TF("p4", "Generators and motors are basically the same machine.", True, "Spin it and get current, or give it current and it spins."),
       Ch("p5", "A small voltage switches a big current with nothing moving. That's a…", ["transistor", "transformer", "battery"], "The part that computers are made of.", ["It changes voltage with coils.", "It supplies the push."]),
       Ch("p6", "A drone wobbles more and more until it crashes. Its loop probably…", ["corrects too hard", "corrects too little", "has too small a battery"], "Each correction overshoots.", ["It would drift away, not wobble.", "It would sink, not wobble."])],
      ("regen", "How does an electric car charge itself while slowing down?", "Its motor runs as a generator. Making current pushes back on the wheels, which slows the car."))


def build(C):
    C.unit("electronics", "Magnets and electronics", "Motors, generators, chips and controllers: how current does things.")
    for f in (motor, generator, transformer, diode, transistor, capacitor, control, magnet_mix): f(C)
