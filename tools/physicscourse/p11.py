"""Unit 11 · Atoms, light and time: photons and solar cells, nuclear power, half-life, fusion, medical imaging, relativity."""
from phys import *


def photon(C):
    p = Sc("panel", "Bright isn't enough", "A solar cell under a strong infrared heater gives nothing; under a weak blue lamp it gives current.")
    p.rect("s", 90, 160, 160, 16, "deep", r=3); p.path("w", "M100 176V210H150M240 176V210H190", "white", line=3); p.ball("m", 170, 210, 20, "slate"); p.path("ne", "M0 0V-14", "coral", line=3, x=170, y=214); p.ball("h", 170, 60, 30, "coral"); p.path("r", "M130 90L112 150M170 98V150M210 90L228 150", "coral", line=8); p.ball("b", 170, 60, 14, "sky", o=0); p.path("r2", "M160 80L150 150M180 80L190 150", "sky", line=3, o=0); p.text("t", 214, 64, "a big heater", 14, anchor="start"); p.text("u", 250, 216, "nothing", 16, anchor="start")
    p.frame("Hold a big electric heater, hot but not yet glowing, close to a solar cell. Hundreds of watts of infrared pour onto it. The meter reads **nothing**.")
    p.frame("Now try a feeble blue lamp. The needle **jumps**. Less light, more electricity. What does the cell see that you don't?", mg(hide("h", "r"), show("b", "r2"), {"ne": {"rot": 50}}, tx(t="dim blue lamp", u="current!")))
    a = Sc("pack", "Light comes in lumps", "Light arrives as packets: infrared packets are small, blue ones carry more energy each.")
    a.dots("i", [[40 + 30 * k, 80] for k in range(9)], 9, 6, "coral"); a.dots("b", [[70 + 90 * k, 160] for k in range(3)], 3, 13, "sky"); a.text("t1", 170, 54, "infrared: many small packets", 15, "coral"); a.text("t2", 170, 130, "blue: few big packets", 15, "sky"); a.text("u", 170, 222, "", 16, "amber")
    a.frame("In 1905 Einstein explained it. Light isn't a smooth stream. It arrives in separate packets, **photons**.")
    a.frame("What sets a photon's energy is its **color**. Blue ones carry more than red ones, and red more than infrared. Brighter light just means **more** of them.", tx(u="color = size of each packet"))
    s = Sc("step", "One photon, one electron", "An electron needs a full jump up a step; small photons fail, one big enough succeeds.")
    s.path("st", "M30 200H160V110H320", "white", line=4); s.ball("e", 130, 190, 9, "mint"); s.path("w1", wave(20, 104, 160, 7, 26), "coral", line=3); s.path("w2", wave(20, 104, 160, 9, 13), "sky", line=3, o=0); s.text("g", 172, 160, "a step of fixed height", 14, anchor="start"); s.text("t", 170, 238, "too small: nothing happens", 15)
    s.frame("In silicon, an electron must jump a step before it can flow. One photon hits one electron. If it's too small, the electron just drops back.")
    s.frame("It can't save up. A **million** small photons do nothing. A single big enough one does the job.", mg(hide("w1"), show("w2"), {"e": {"x": 240, "y": 100}}, tx(t="big enough: free to flow")))
    s.frame("Then a built-in one-way valve, a **diode**, sweeps the freed electron off through the wire. That's a **solar cell**: an LED run backward.")
    q1 = Ch("more", "Red light is too weak in color to free electrons from a certain metal. You make the red light 100 times brighter. Now…", ["still no electrons come out", "100 times the electrons come out", "a few electrons start to come out"], "100 times as many packets, each still too small.", ["100 times zero is zero.", "Not one of them has enough."])
    q2 = N("count", "Under blue light a cell frees **{=n} million** electrons a second. You make the light **{=k} times** as bright, same color. How many million now?", "=n*k", "million", "{=k} times the photons, {=k} times the electrons.", vars={"n": [2, 5, 8], "k": [2, 3, 5]})
    w = Sc("eff", "Where the sunlight goes", "Of 100 parts of sunlight: about 20 become electricity, 20 have photons too small, 30 is excess energy, 30 other losses.")
    parts = [("photons too small", 20, "slate"), ("photons too big: extra is heat", 30, "coral"), ("other losses", 28, "sand"), ("electricity", 22, "mint")]; y = 50
    for i, (n, v, c) in enumerate(parts): w.rect("b%d" % i, 40, y, 44, v * 1.6 - 3, c, r=3); w.text("t%d" % i, 98, y + v * .8 + 4, "%d  %s" % (v, n), 15, "mint" if i == 3 else None, anchor="start"); y += v * 1.6
    w.text("h", 170, 34, "of 100 parts of sunlight", 15, "amber")
    w.frame("Sunlight is a mix. Photons that are too small pass by. Big ones free an electron too, but their **extra** energy just becomes heat.")
    w.frame("So one plain silicon cell can never beat about a third. Good roof panels reach 22%. Stacking layers for different colors does better, and that's what satellites use.")
    q3 = N("panel1", "Strong sun gives 1,000 watts on each square meter. A panel is 20% efficient and **{=a} m²**. How many watts does it make?", "=a*200", "watts", "20% of 1,000 is 200 per square meter: {=a} × 200 = {=a*200}.", [("=a*1000", "That's the sunlight. Take 20% of it.")], vars={"a": [2, 5, 10]})
    q4 = Ch("hot", "A solar panel on a blazing hot day gives…", ["a little less than on a cool sunny day", "far more than on a cool sunny day", "nothing at all until it cools down"], "It runs on light, not heat. Hot silicon gives a lower voltage.", ["Heat doesn't help it.", "It loses about a tenth."])
    rule = Z("rule", "Light comes in packets called {{photons}}. The {{color}} sets each one's energy. Brighter light means {{more}} of them.", ["electrons", "speed", "bigger"], "Too small a photon does nothing, however many there are.")
    back = Ch("answer", "Why did the big heater make no current?", ["Each of its photons was too small", "Each of its photons was too slow", "It gave off too few photons in all"], "It gave far more photons than the blue lamp, all below the step.", ["All light goes at one speed.", "It gave plenty."], label="Back to the solar cell", review=False)
    L(C, "photon", "Why does dim blue light beat a big heater?", 9, "🌞", "say what a photon is, how a solar cell works, and what a panel can give.",
      [p, a, s, q1, q2, w, q3, q4, rule, back],
      [Ch("p1", "Which photon carries the most energy?", ["Violet", "Yellow", "Red"], "The shorter the wave, the bigger the packet.", ["In between.", "The least of the three."]),
       TF("p2", "Turning up a red lamp makes each of its photons stronger.", False, "It sends more of them. Each stays the same."),
       Ch("p3", "Old photo labs used red light because…", ["its photons couldn't affect the paper", "its photons were easier on the eyes", "its photons were cheaper to produce"], "The paper needed bigger packets. Dim red was harmless.", ["A side benefit.", "No."]),
       N("p4", "A 400-watt panel gets 5 good sun hours. How many watt-hours a day?", 2000, "Wh", "400 × 5."),
       Ch("p5", "A sunburn comes from UV and not from a warm heater because…", ["UV photons are big enough to break molecules", "UV photons come in much greater numbers", "UV photons are hotter when they touch you"], "It takes a big enough packet.", ["There are far fewer of them.", "Photons don't have a temperature you'd feel."]),
       Ch("p6", "Double the brightness on a solar cell. Its current…", ["about doubles", "stays the same", "drops by half"], "Twice the photons, twice the electrons.", ["Its voltage nearly does.", "No."])],
      ("photon-card", "What is a photon?", "A single packet of light. Its color sets its energy: blue packets carry more than red ones."),
      ("solar", "How does a solar cell work?", "A photon with enough energy knocks an electron free, and a built-in diode sweeps it out through the wire."))


def fission(C):
    p = Sc("pellet", "A pencil eraser of fuel", "A tiny uranium pellet beside a huge pile of coal.")
    p.ground(214); p.rect("p", 56, 196, 12, 16, "amber", r=3); p.path("c", "M130 212L160 150L200 120L240 96L280 130L310 180L322 212Z", "slate"); p.text("a", 62, 180, "1 pellet", 15, "amber"); p.text("b", 226, 180, "1 ton of coal", 16); p.text("t", 170, 244, "same energy", 16, "mint")
    p.frame("A pellet of uranium the size of a pencil eraser gives as much energy as a **ton** of coal.")
    p.frame("Burning coal rearranges the outsides of atoms. That pellet does something else. What's in there?")
    n = Sc("split", "Splitting the core", "A neutron hits a uranium core, which splits into two parts and frees three more neutrons.")
   
    def blob(cx, cy, r, k):
        out = []
        for i in range(k):
            a_ = i * 2.4; d_ = r * math.sqrt((i + .5) / k); out.append([f1(cx + d_ * math.cos(a_)), f1(cy + d_ * math.sin(a_))])
        return out
    big = blob(170, 120, 40, 36); n.dots("u", big, 36, 8, "sand"); n.dots("u2", big[::2], 18, 8, "coral"); n.ball("n0", 40, 120, 8, "sky"); n.arrow("a0", 54, 120, 50, 0, "sky")
    l_, r_ = blob(110, 90, 26, 16), blob(236, 150, 26, 16); n.dots("l", l_, 16, 8, "sand", o=0); n.dots("l2", l_[::2], 8, 8, "coral", o=0); n.dots("r", r_, 16, 8, "sand", o=0); n.dots("r2", r_[::2], 8, 8, "coral", o=0); n.dots("nn", [[180, 60], [200, 100], [150, 190]], 3, 8, "sky", o=0); n.path("na", "M190 54l22 -14M210 96l26 -8M146 200l-12 24", "sky", line=3, o=0); n.text("t", 170, 246, "a uranium core, hit by a neutron", 15)
    n.frame("At an atom's center sits a tiny **nucleus**, held by a force millions of times stronger than any chemical bond. Uranium's is so big it barely holds.")
    n.frame("One stray **neutron** hits it, and it splits in two. That's **fission**. The halves fly apart, and that's the heat. And out come two or three **more** neutrons.", mg(hide("u", "u2", "n0", "a0"), show("l", "l2", "r", "r2", "nn", "na"), tx(t="two halves, lots of heat, more neutrons")))
    n.frame("The pieces weigh a hair **less** than before. The missing bit became energy. That's Einstein's $E = mc^2$: a gram of mass is worth 25 million kilowatt-hours.", tx(t="a thousandth of the mass is gone"))
    q1 = Ch("mass", "In fission, where does the energy come from?", ["A bit of the mass is turned into energy", "The uranium burns up with oxygen in it", "The neutrons bring it all in with them"], "About a thousandth of the mass.", ["No oxygen needed: that's why a submarine can run for months under water.", "They only knock."])
    c = Sc("chain", "One, two, four, eight", "Each split sets off two more: 1, 2, 4, 8.")
    for g in range(4):
        k = 2 ** g; ys = [130 + (j - (k - 1) / 2) * (200 / k) for j in range(k)]
        c.dots("g%d" % g, [[40 + 80 * g, f1(y)] for y in ys], k, [15, 13, 10, 8][g], "sand", o=0 if g else None)
        if g:
            prev = [130 + (j - (k / 2 - 1) / 2) * (200 / (k / 2)) for j in range(k // 2)]; c.path("l%d" % g, "".join("M{} {}L{} {}".format(56 + 80 * (g - 1), f1(prev[j // 2]), 28 + 80 * g, f1(ys[j])) for j in range(k)), "sky", line=2, o=0)
    c.text("t", 170, 248, "", 15, "amber")
    c.frame("Now the new neutrons hit other nuclei. If each split sets off two more, it goes 1, 2, 4, 8…", show("g1", "l1", "g2", "l2", "g3", "l3"))
    c.frame("After 80 doublings in a millionth of a second, that's a bomb. If each sets off **exactly one** more, it's steady: a power plant.", tx(t="one more each: steady heat"))
    c.frame("Plants keep it at one with **control rods** that soak up neutrons. Slide them in, and it dies out. Power fuel is also far too diluted to ever go off like a bomb.", tx(t="rods in: it stops"))
    q2 = N("dbl", "Each split sets off 2 more. Starting from 1, how many splits happen in the **{=n}th** round after the first?", "=2^n", "splits", "Double {=n} times.", [("=2*n", "It doubles every round.")], vars={"n": [4, 5, 6]})
    q3 = Ch("rods", "Operators lower the control rods into the core. What happens?", ["Fewer neutrons are left to split atoms", "More neutrons are made to split atoms", "The uranium turns into harmless lead"], "The chain falls below one for one and dies.", ["The rods absorb them.", "Not for billions of years."])
    r = Sc("plant", "The rest is a kettle", "A reactor heats water; steam spins a turbine; a generator makes electricity.")
    for i, (t_, u_, c_) in enumerate([("splitting atoms", "heat", "coral"), ("boiling water", "steam", "sky"), ("turbine", "spin", "slate"), ("generator", "electricity", "mint")]): r.rect("b%d" % i, 40, 30 + 52 * i, 140, 36, c_, r=8); r.text("t%d" % i, 110, 53 + 52 * i, t_, 15, None if c_ == "slate" else "ink"); r.text("u%d" % i, 204, 53 + 52 * i, "→ " + u_, 16, anchor="start")
    r.frame("After that it's an old-fashioned plant: boil water, spin a turbine, turn a generator.")
    r.frame("Even after shutdown, the split halves keep giving off heat for days, 1% of full power after a few hours. Losing the **cooling** is the real danger. That's what happened at Fukushima.")
    q4 = Ch("cool", "A reactor has been shut down. Why must pumps keep running?", ["The leftover pieces still give off heat", "The uranium keeps on splitting as before", "The turbines must be kept turning slowly"], "The fission has stopped. The decay of the pieces hasn't.", ["The rods stopped that.", "It's the core that needs it."])
    rule = Z("rule", "{{Fission}} splits a big nucleus and frees more {{neutrons}}. A steady plant keeps the chain at {{one}} new split for each split.", ["Fusion", "electrons", "two"], "A bit of mass turns into a lot of energy.")
    back = Ch("answer", "Why does a pellet match a ton of coal?", ["It taps the nucleus, not the outer electrons", "It weighs as much as a ton of coal would", "It burns at a much hotter flame than coal"], "The grip inside a nucleus is millions of times stronger, so that much more is let go.", ["It weighs a few grams.", "Nothing burns."], label="Back to the pellet", review=False)
    L(C, "fission", "How can a pellet replace a ton of coal?", 9, "☢️", "explain fission, a chain reaction, and what keeps a reactor steady and safe.",
      [p, n, q1, c, q2, q3, r, q4, rule, back],
      [Ch("p1", "What starts a uranium nucleus splitting?", ["A neutron hitting it", "A spark near the fuel", "A sharp drop in heat"], "It has no charge, so nothing pushes it away.", ["That lights fires.", "No."]),
       TF("p2", "A nuclear power plant can blow up like a nuclear bomb.", False, "Its fuel is far too diluted. The dangers are steam, hydrogen, and leaking radioactive stuff."),
       Ch("p3", "The clouds over a plant's big towers are…", ["tiny drops of water", "radioactive smoke", "burned uranium"], "Just the cold side of a heat engine. Coal plants have them too.", ["There's no smoke.", "Nothing burns."]),
       Ch("p4", "If each split sets off less than one other split, the reaction…", ["dies out", "stays steady", "speeds up"], "Fewer each round.", ["That's exactly one.", "That's more than one."]),
       N("p5", "In a chain of doublings, how many splits come in the round after 64?", 128, "splits", "Twice 64."),
       Ch("p6", "A nuclear submarine can stay under water for months because its reactor…", ["needs no air", "makes no heat", "weighs very little"], "Nothing burns, so no oxygen is used. Food runs out first.", ["It makes a lot.", "It's very heavy."])],
      ("fission-card", "What is nuclear fission?", "A big nucleus splits after a neutron hits it, giving off a lot of energy and two or three more neutrons."),
      ("critical", "What keeps a reactor steady?", "Each split must set off exactly one more. Control rods soak up the extra neutrons."))


def halflife(C):
    p = Sc("room", "Is it safe yet?", "A sealed room with a warning sign and a count of radioactivity: 800.")
    p.rect("w", 70, 50, 200, 160, "slate", r=6); p.rect("d", 130, 90, 80, 120, "sand", r=4); p.path("s", circ(170, 130, 24), "amber"); p.path("s2", wedge(170, 130, 20, -30, 30) + wedge(170, 130, 20, 90, 150) + wedge(170, 130, 20, 210, 270), "ink"); p.ball("s3", 170, 130, 5, "amber"); p.ground(212); p.text("t", 170, 240, "800 clicks a second", 17, "coral")
    p.frame("Some radioactive iodine spilled in a hospital lab. A counter in the room ticks 800 times a second. The lab may open again at 100.")
    p.frame("You've wiped up what you can. What's left can't be cooled down or switched off. All you can do is **wait**. For how long?")
    a = Sc("dec", "Popcorn atoms", "A grid of 56 unstable atoms; each period half of the remaining ones change.")
    import random; rn = random.Random(8); g = [[f1(66 + 30 * c), f1(48 + 24 * q)] for q in range(7) for c in range(8)]; rn.shuffle(g)
    a.dots("old", g, 56, 8, "slate"); a.dots("n", g, 56, 8.5, "amber"); a.text("t", 170, 232, "at the start: all of them", 16)
    a.frame("An unstable atom will one day spit out a bit of itself and change into something calmer. That's **radioactive decay**.")
    a.frame("Nobody can say when a given atom will go. But in a crowd, it's as regular as clockwork: in 8 days, **half** of the iodine is gone.", mg({"n": {"n": 28}}, tx(t="8 days: half left")))
    a.frame("In the next 8 days, half of **what's left**. Not the rest. This time is the **half-life**.", mg({"n": {"n": 14}}, tx(t="16 days: a quarter left")))
    q1 = N("left", "A sample reads **{=c} clicks** a second. Its half-life is 8 days. What does it read after **{=8*n} days**?", "=c/2^n", "clicks", "{=8*n} days is {=n} half-lives. Halve {=c} that many times.", vars={"c": [800, 1600, 400], "n": [2, 3]})
    q2 = N("room1", "The lab reads 800, and it must fall to 100. The half-life is 8 days. How many days must you wait?", 24, "days", "800 → 400 → 200 → 100: three half-lives, 3 × 8.", [(3, "That's the number of half-lives. Each is 8 days."), (56, "It isn't a steady drop. Each 8 days halves it.")])
    h = Sc("long", "Short and fierce, long and faint", "Half-lives: iodine 8 days, cesium 30 years, plutonium 24,000 years, uranium 4.5 billion years.")
    for i, (n, t_, u_) in enumerate([("iodine-131", "8 days", "fierce"), ("cesium-137", "30 years", "strong"), ("plutonium-239", "24,000 years", "weaker"), ("uranium-238", "4.5 billion years", "faint")]): h.text("n%d" % i, 20, 62 + 44 * i, n, 15, anchor="start"); h.text("t%d" % i, 140, 62 + 44 * i, t_, 15, "amber", anchor="start"); h.text("u%d" % i, 320, 62 + 44 * i, u_, 15, "coral", anchor="end")
    h.text("k", 170, 238, "for the same number of atoms", 14)
    h.frame("A **long** half-life sounds scary, but it means the atoms go off **slowly**. Atom for atom, the short-lived ones are the fierce ones, and they're soon gone.")
    h.frame("The awkward ones are in between, like cesium: strong enough to harm and around for a lifetime. After ten half-lives, about a **thousandth** is left.")
    s = Sc("ray", "Three kinds, three shields", "Alpha rays are stopped by paper, beta by a thin sheet of aluminum, gamma only by thick lead or concrete.")
    for x, w_, c_, n_ in [(130, 5, "white", "paper"), (200, 9, "slate", "aluminum"), (270, 30, "slate", "lead")]: s.rect("w%d" % x, x, 40, w_, 150, c_, r=2); s.text("n%d" % x, x + w_ / 2, 210, n_, 14)
    for i, (n_, x_, c_) in enumerate([("alpha", 128, "coral"), ("beta", 198, "amber"), ("gamma", 290, "lav")]): s.text("a%d" % i, 20, 70 + 46 * i, n_, 15, c_, anchor="start"); s.arrow("r%d" % i, 74, 65 + 46 * i, x_ - 78, 0, c_)
    s.text("t", 170, 244, "", 15, "mint")
    s.frame("What comes out differs. **Alpha** is a heavy lump, stopped by paper or your skin. **Beta** is a fast electron, stopped by a thin sheet of aluminum. **Gamma** is light, stopped only by thick lead or concrete.")
    s.frame("So to stay safe, use **time, distance and shielding**: be quick, stand back, put something heavy between. Twice as far is a quarter of the dose.", tx(t="twice as far: a quarter"))
    q3 = N("dist", "At 1 meter you'd get **{=d} units** of radiation an hour. How much at **{=k} meters**?", "=d/(k*k)", "units", "{=k} times as far spreads it over {=k} × {=k} = {=k*k} times the area.", [("=d/k", "It spreads in two directions, so divide by {=k} twice.")], vars={"d": [3600], "k": [2, 3, 10]})
    q4 = Ch("swallow", "Why is an alpha source harmless on your palm but deadly if swallowed?", ["Your dead outer skin stops it, your insides can't", "Your stomach acid makes it far more radioactive", "Your body heat makes it shoot out a lot faster"], "Alpha dumps all its energy in a hair's width of living tissue. That's why radon gas in basements matters.", ["Chemistry can't change a nucleus.", "Warmth does nothing to a nucleus."])
    rule = Z("rule", "In each {{half-life}}, half of what's {{left}} decays. Safety is time, {{distance}} and shielding.", ["week", "gone", "washing"], "Ten half-lives leave about a thousandth.")
    back = Ch("answer", "The iodine in the lab fades within months. Why does the waste from a power plant need so long?", ["Some of it has half-lives of many centuries", "Some of it grows stronger as the years pass", "Some of it can turn back into fresh uranium"], "Fuel rods hold a whole mix, from days to tens of thousands of years.", ["It only ever fades.", "It doesn't go back."], label="Back to the lab", review=False)
    L(C, "halflife", "How long until the room is safe?", 9, "⏳", "use a half-life to say what's left, and how to protect yourself.",
      [p, a, q1, q2, h, s, q3, q4, rule, back],
      [N("p1", "Half-life 2 hours. You start with 80 units. How many after 6 hours?", 10, "units", "80, 40, 20, 10."),
       TF("p2", "After two half-lives, all of it is gone.", False, "A quarter is left."),
       Ch("p3", "Can you make something less radioactive by heating it?", ["No, nothing chemical reaches the nucleus", "Yes, if you get it hot enough to melt it", "Yes, but only if it is under high pressure"], "Only time, or another nuclear reaction.", ["The atoms melt together, still unstable.", "Pressure doesn't reach it."]),
       Ch("p4", "Nurses step behind a wall during an X-ray, though patients don't. Why?", ["They would get it many times each day", "They are much more sensitive to X-rays", "They would blur the picture by moving"], "One chest X-ray is about as much as a couple of long flights. Thousands add up.", ["Same bodies.", "They're out of the picture."]),
       Ch("p5", "The best material to stop gamma rays is…", ["thick lead", "thin aluminum", "heavy paper"], "Lots of heavy atoms in the way.", ["Stops beta.", "Stops alpha."]),
       N("p6", "A sample drops from 1,000 to 125 in 30 days. How long is its half-life, in days?", 10, "days", "Three halvings in 30 days.")],
      ("half-life", "What is a half-life?", "The time in which half of the unstable atoms that are left decay. After two half-lives a quarter remains."),
      ("alara", "What three things protect you from radiation?", "Less time, more distance, and shielding. Twice the distance gives a quarter of the dose."))


def fusion(C):
    p = Sc("sun", "Four billion years on one tank", "The sun shining on the Earth.")
    p.ball("g", 110, 120, 86, "amber", o=.25); p.ball("s", 110, 120, 64, "amber"); p.ball("e", 280, 120, 5, "sky"); p.text("t", 280, 100, "Earth", 14); p.text("u", 170, 236, "no air, no fire, 4.6 billion years", 15)
    p.frame("If the sun were a ball of burning coal, it would have gone out in about 5,000 years.")
    p.frame("It has shone for 4.6 **billion**, and it's not half done. What's it running on?")
    f = Sc("join", "Small ones, joined", "Two hydrogen nuclei approach and push apart; at high speed they touch and join.")
    f.ball("a", 60, 100, 17, "coral", "+", 18); f.ball("b", 280, 100, 17, "coral", "+", 18); f.arrow("va", 84, 100, 40, 0, "amber"); f.arrow("vb", 256, 100, -40, 0, "amber"); f.ball("j", 170, 100, 42, "amber", o=0); f.ball("a2", 160, 100, 17, "coral", o=0); f.ball("b2", 182, 100, 17, "sand", o=0); f.text("t", 170, 200, "both positive: they push apart", 16)
    f.frame("Not splitting, **joining**. Press two hydrogen nuclei together, and they fuse into something heavier. Again a bit of mass vanishes and comes out as energy.")
    f.frame("But both are positive, and they shove each other away. Only when they come **incredibly fast** do they get close enough for the strong grip to grab.", mg(hide("a", "b", "va", "vb"), show("j", "a2", "b2"), {"j": {"o": .4}}, tx(t="fast enough: they join")))
    f.frame("Fast atoms means hot: 15 million degrees in the sun's core. This is **fusion**. Every second the sun turns 4 million tons of itself into light.", tx(t="4 million tons a second into light"))
    q1 = Ch("diff", "What's the difference between fission and fusion?", ["Fission splits big nuclei, fusion joins small ones", "Fission joins small nuclei, fusion splits big ones", "Fission is chemical burning, fusion is nuclear"], "Both end up nearer to iron, the most tightly bound of all.", ["Swapped.", "Both are nuclear."])
    b = Sc("bottle", "Holding a star", "A ring-shaped magnetic bottle holds hot gas away from its walls.")
    b.path("o", circ(170, 120, 92), "slate", line=10); b.path("i", circ(170, 120, 34), "slate", line=10); b.path("pl", circ(170, 120, 62), "coral", line=20); b.path("m", "".join("M{} {}L{} {}".format(f1(170 + 40 * math.cos(t)), f1(120 + 40 * math.sin(t)), f1(170 + 86 * math.cos(t)), f1(120 + 86 * math.sin(t))) for t in [k * math.pi / 6 for k in range(12)]), "lav", line=3); b.text("t", 170, 244, "hot gas, touching nothing", 15)
    b.frame("Why no fusion plants yet? On Earth we lack the sun's crushing weight, so it must be even hotter: **150 million** degrees.")
    b.frame("No wall could hold that. But gas that hot is charged, and **magnets** can hold it in mid-air, in a ring. The hard part is to get more energy out than the machine eats.")
    q2 = Ch("wall", "Why hold the hot gas with magnets rather than walls?", ["Touching a wall would cool it at once", "Touching a wall would set off an explosion", "Magnets make the gas much heavier to lift"], "People fear it would melt through. In fact there's so little gas that it would simply go out.", ["It just fizzles. That's what makes fusion safe.", "They don't change its weight."])
    s = Sc("life", "A long balance", "In the sun, gravity pulls inward and the pressure of hot gas pushes outward, in balance.")
    s.ball("s", 170, 120, 60, "amber"); [s.arrow("i%d" % k, f1(170 + 108 * math.cos(t)), f1(120 + 108 * math.sin(t)), f1(-34 * math.cos(t)), f1(-34 * math.sin(t)), "sky") for k, t in enumerate([0, math.pi / 2 * .999, math.pi, -math.pi / 2])]; [s.arrow("o%d" % k, f1(170 + 20 * math.cos(t)), f1(120 + 20 * math.sin(t)), f1(32 * math.cos(t)), f1(32 * math.sin(t)), "coral") for k, t in enumerate([math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4])]
    s.text("t", 60, 40, "gravity in", 15, "sky"); s.text("u", 284, 40, "pressure out", 15, "coral")
    s.frame("Why doesn't the sun blow up? It's a feedback loop. If fusion speeds up, the core swells and cools, and fusion slows. If it slows, gravity squeezes it hotter.")
    s.frame("Big stars squeeze harder, burn faster and die young. When they blow apart, they scatter the iron, oxygen and calcium they made. That's what **you're** built of.")
    q3 = Ch("big", "A star 10 times as heavy as the sun lives…", ["much shorter", "10 times longer", "just as long"], "It burns thousands of times brighter. The fuel is gone in some 20 million years.", ["More fuel, but it's burned far, far faster.", "Weight changes everything."])
    q4 = N("frac", "Fusing 1,000 grams of hydrogen leaves **993 grams** of helium. How many grams became energy?", 7, "grams", "That bit would power a town for a year.")
    rule = Z("rule", "{{Fusion}} joins small nuclei. They must be very {{hot}}, because both are {{positive}} and push apart.", ["Fission", "heavy", "neutral"], "The sun does it with weight. We try with magnets.")
    back = Ch("answer", "What keeps the sun shining?", ["Hydrogen joining into helium in its core", "Hydrogen burning with oxygen on its surface", "Uranium splitting in the middle of its core"], "Enough is left for another 5 billion years.", ["There's hardly any oxygen, and it would be long gone.", "It has very little of it."], label="Back to the sun", review=False)
    L(C, "fusion", "What is the sun burning?", 8, "☀️", "explain fusion, why it needs such heat, and why it's so hard on Earth.",
      [p, f, q1, b, q2, s, q3, q4, rule, back],
      [TF("p1", "The sun is on fire, like a huge campfire.", False, "Fire needs oxygen. The sun runs on joining nuclei."),
       Ch("p2", "Why do nuclei need high speed to fuse?", ["To get past their electric push", "To get rid of all their electrons", "To get heavier before they meet"], "Like charges repel. Speed carries them through.", ["They've lost those long before.", "Not at these speeds."]),
       Ch("p3", "Which fuel does fusion on Earth want to use?", ["Heavy hydrogen, found in sea water", "Uranium, dug from deep rock mines", "Helium, taken from party balloons"], "There's enough for millions of years.", ["That's for fission.", "Helium is what comes out."]),
       Ch("p4", "What would happen if a fusion machine broke down?", ["The gas would cool and stop", "The gas would chain react", "The gas would keep going"], "It takes enormous effort to keep it going at all.", ["There's no chain.", "It can't without the heat."]),
       Ch("p5", "Where was the iron in your blood made?", ["Inside stars", "Inside Earth", "Inside plants"], "Long before the sun was born.", ["Earth only collected it.", "They take it from soil."]),
       Ch("p6", "What stops gravity from crushing the sun?", ["Pressure from its hot gas", "Pull from the planets", "Its fast spinning"], "Inward pull and outward push, in balance.", ["Far too weak.", "It spins once a month."])],
      ("fusion-card", "What is nuclear fusion?", "Small nuclei, like hydrogen, join into a heavier one and give off energy. It powers the sun and needs millions of degrees."),
      ("fis-fus", "Fission or fusion: which is which?", "Fission splits big nuclei such as uranium. Fusion joins small ones such as hydrogen."))


def scans(C):
    p = Sc("arm", "Four ways to look inside", "A person's body with a question mark; four machines are waiting.")
    p.man("m", 170, 130, "sand", scale=3); p.text("q", 262, 120, "?", 60, "amber"); p.text("t", 170, 238, "broken bone? bleed? baby? tumor?", 15)
    p.frame("A patient comes in hurting. The doctor can pick an X-ray, a CT, an ultrasound or an MRI.")
    p.frame("Each uses a different piece of physics, sees different things, and misses others. How would you choose?")
    x = Sc("xray", "X-ray: a shadow", "X-rays pass through flesh, are partly stopped by bone and leave a shadow.")
    x.path("s", "M30 80H60V160H30Z", "slate"); x.path("r", "".join("M64 {0}H288".format(y) for y in (62, 80, 160, 178)), "lav", line=3); x.path("r2", "M64 110H160M64 130H160", "lav", line=3); x.rect("f", 130, 50, 80, 140, "coral", r=30, o=.4); x.rect("b", 158, 50, 24, 140, "white", r=6); x.rect("d", 290, 40, 14, 160, "slate", r=3); x.rect("sh", 290, 100, 14, 40, "white", r=2, o=.9); x.text("t", 170, 232, "bone stops more, so it shows white", 15)
    x.frame("**X-rays** go through flesh, but calcium in bone stops many of them. The picture is a **shadow**. Quick and cheap: best for bones and lungs.")
    x.frame("A **CT** takes hundreds of X-rays from all sides, and a computer works out a slice. It shows bleeding in the brain in seconds, at a dose of about 100 plain X-rays.", tx(t="CT: hundreds of shadows, one slice"))
    q1 = Ch("ribs", "Why does lung look dark and bone look white on an X-ray?", ["Bone stops more of the rays than air does", "Bone gives off more of its own light than air", "Bone is painted white by the X-ray machine"], "Dark is where rays got through and hit the film.", ["Nothing in you glows with X-rays.", "It's a shadow."])
    u = Sc("us", "Ultrasound: echoes", "A probe sends sound pulses that reflect from layers inside the body; the delay gives depth.")
    u.rect("p", 140, 20, 60, 36, "slate", r=8); u.rect("s", 40, 60, 260, 150, "coral", r=8, o=.3); u.path("l", "M60 120Q170 100 280 120", "white", line=4); u.path("l2", "M110 180Q170 150 230 180", "white", line=4); u.path("d", "M156 60V104m0 0l-6 -8m6 8l6 -8M156 60V104", "sky", line=3); u.path("e", "M184 104V62m0 0l-6 8m6 -8l6 8", "mint", line=3, o=0); u.text("t", 170, 240, "", 15, "mint")
    u.frame("**Ultrasound** is a squeak at 5 million hertz, far above hearing. It goes in, and wherever tissue changes, a bit of it echoes.")
    u.frame("The time of each echo gives the depth: sonar, for babies. No radiation, live pictures, fits in a pocket. But it can't get through **bone or air**.", mg(show("e"), tx(t="later echo = deeper")))
    q2 = N("depth1", "Sound goes 1.5 mm in a millionth of a second in the body. An echo comes back after **{=2*t} millionths**. How deep is the layer, in mm?", "=1.5*t", "mm", "Half the time is the way in: {=t} × 1.5 = {=1.5*t}.", [("=3*t", "That's down and back. Halve it.")], vars={"t": [20, 40, 60]})
    m = Sc("mri", "MRI: tiny magnets in water", "Hydrogen nuclei line up in a strong magnet, are tipped by a radio pulse, and sing back as they realign.")
    m.path("t", circ(170, 110, 84), "slate", line=26); m.arrow("f", 40, 110, 0, -50, "lav"); arrs = [(140, 90), (170, 90), (200, 90), (140, 130), (170, 130), (200, 130)]
    m.path("a", "".join("M{0} {1}V{2}m0 0l-5 7m5 -7l5 7".format(x_, y_ + 14, y_ - 12) for x_, y_ in arrs), "sky", line=3); m.path("b", "".join("M{0} {1}H{2}m0 0l-7 -5m7 5l-7 5".format(x_ - 12, y_, x_ + 12) for x_, y_ in arrs), "amber", line=3, o=0); m.text("n", 170, 232, "in the magnet: lined up", 15)
    m.frame("You're mostly water, and every hydrogen nucleus is a tiny magnet. An **MRI** puts you in a field 60,000 times Earth's, and they line up.")
    m.frame("A **radio** pulse at just the right frequency tips them over. Resonance again! As they swing back they send out their own faint radio signal.", mg(hide("a"), show("b"), tx(n="radio pulse: tipped over")))
    m.frame("Fat, muscle, brain and tumor swing back at different speeds. That gives wonderful pictures of **soft tissue**, with no harmful rays. But it's slow, loud, and no place for metal.", mg(show("a"), hide("b"), tx(n="swinging back: they sing")))
    q3 = Ch("metal", "Why must nobody carry an oxygen tank of steel into an MRI room?", ["The magnet would hurl it at the patient", "The magnet would make the oxygen explode", "The magnet would drain the oxygen from it"], "The field never switches off, even at night. People have been killed.", ["It's the steel that matters.", "The gas stays in."])
    q4 = Ma("pick", "Which scan fits best?", [["A possible broken wrist", "X-ray"], ["A baby at 12 weeks", "Ultrasound"], ["A torn knee ligament", "MRI"], ["A car crash victim, unconscious", "CT"]], "Speed matters in a crash. Soft tissue needs MRI. A baby gets no X-rays.")
    rule = Z("rule", "X-ray and CT see {{shadows}}. Ultrasound hears {{echoes}}. MRI uses magnets and {{radio}} to read the water in you.", ["colors", "heat", "lasers"], "Bone: X-ray. Bleeding: CT. Baby: ultrasound. Soft tissue: MRI.")
    back = Ch("answer", "Head injury, minutes count, and you suspect a bleed. Which one?", ["CT", "MRI", "Ultrasound"], "It takes seconds and shows blood clearly.", ["Superb pictures, but half an hour in a loud tube.", "It can't see through the skull."], label="Back to the patient", review=False)
    L(C, "scans", "How do doctors see inside you?", 9, "🩻", "say how each kind of scan works, and which one fits the case.",
      [p, x, q1, u, q2, m, q3, q4, rule, back],
      [Ch("p1", "Which scan uses no radiation that can harm cells, and shows a beating heart live?", ["Ultrasound", "CT", "X-ray"], "Just sound.", ["It uses many X-rays.", "It does use them, though few."]),
       TF("p2", "An MRI uses X-rays.", False, "Magnets and radio waves only."),
       Ch("p3", "Why does the technician put gel on your skin before an ultrasound?", ["Even a thin layer of air blocks the sound", "The gel keeps the probe from getting too cold", "The gel makes the sound louder on its own"], "Air and skin are so different that nearly all of it would bounce.", ["It's often cold itself.", "It only lets it pass."]),
       Ch("p4", "Which is the worst choice for looking at a lung?", ["Ultrasound", "X-ray", "CT"], "Full of air, so the sound can't get in.", ["A classic use.", "Even better."]),
       Ch("p5", "Patients drink a chalky liquid before some X-rays of the stomach. Why?", ["It stops X-rays, so the stomach shows up", "It calms the stomach down so it lies still", "It protects the stomach from the X-rays"], "Barium is a heavy atom, like calcium but more so.", ["Not its job.", "It doesn't shield anything that matters."]),
       Ch("p6", "MRI pictures are built mostly from which atoms?", ["Hydrogen, in water and fat", "Calcium, in bones and teeth", "Iron, in the blood cells"], "That's why dry bone looks dark on it.", ["That's X-ray's strength.", "There's far too little."])],
      ("xray-mri", "What does an X-ray show best, and what does an MRI show best?", "X-ray: bones, as shadows. MRI: soft tissue, by reading hydrogen in water with magnets and radio."),
      ("us-card", "How does ultrasound make a picture?", "It sends in high sound and times the echoes. Later echo, deeper layer. Bone and air block it."))


def gps(C):
    p = Sc("map", "The blue dot", "A phone receives signals from four satellites.")
    p.path("e", "M14 230Q170 170 326 230V250H14Z", "leaf"); p.rect("ph", 158, 170, 24, 38, "slate", r=4)
    for i, (x, y) in enumerate([(50, 60), (130, 34), (220, 40), (296, 72)]): p.path("s%d" % i, rr(x - 7, y - 7, 14, 14, 2) + rr(x - 28, y - 4, 18, 8, 1) + rr(x + 10, y - 4, 18, 8, 1), "sand")
    p.path("l", "M50 72L164 168M130 46L168 166M220 52L174 166M296 84L178 168", "sky", line=2, o=.8)
    p.frame("Your phone knows where you are to within a few steps. It never sends anything to the satellites. It only **listens** to four of them.")
    p.frame("They orbit 12,500 miles up. And to get it right, engineers had to correct for something Einstein worked out in 1915: up there, **time itself** runs faster.")
    t = Sc("time", "Distance from a clock", "A satellite sends its time; the delay times the speed of light gives the distance; circles from several satellites cross at one point.")
    t.path("c1", circ(90, 90, 70), "sky", line=3); t.path("c2", circ(230, 80, 88), "mint", line=3, o=0); t.path("c3", circ(170, 210, 81.5), "amber", line=3, o=0); t.ball("s1", 90, 90, 6, "sky"); t.ball("s2", 230, 80, 6, "mint", o=0); t.ball("s3", 170, 210, 6, "amber", o=0); t.ball("x", 146.6, 131.6, 8, "coral", o=0); t.text("t", 120, 134, "", 15, "coral")
    t.frame("Each satellite sends out: *it is now exactly this time*. Your phone sees how late the message is. Light goes 300,000 km a second, so the delay gives the **distance**.")
    t.frame("One distance puts you somewhere on a circle. A second and a third leave **one point** where they all cross. (The fourth fixes your phone's own cheap clock.)", mg(show("c2", "c3", "s2", "s3", "x"), tx(t="you")))
    q1 = N("late", "Light covers 300 km in a thousandth of a second. A signal arrives **{=t} thousandths** late. How many km away is the satellite?", "=300*t", "km", "{=t} × 300 = {=300*t}.", vars={"t": [70, 80]})
    q2 = N("err", "Light goes 300 meters in a **millionth** of a second. If a satellite's clock is off by **{=e} millionths**, how many meters is your distance off?", "=300*e", "meters", "{=e} × 300 = {=300*e}. So the clocks must be right to billionths.", vars={"e": [2, 5, 10]})
    c = Sc("speed", "Nothing can catch light", "Two clocks: the moving one ticks slower as seen from the ground.")
    def clock(id, x, y, r, a0, col, o=None): c.path(id, circ(x, y, r), "white", line=4, o=o); c.path(id + "h", "M0 0V{}".format(-r + 8), col, line=4, x=x, y=y, rot=a0, o=o)
    clock("a", 90, 120, 44, 0, "mint"); clock("b", 250, 120, 44, 0, "coral"); c.text("ta", 90, 190, "yours", 16, "mint"); c.text("tb", 250, 190, "moving fast", 16, "coral"); c.arrow("v", 216, 52, 70, 0, "amber"); c.text("t", 170, 236, "", 15)
    c.frame("Light has a strange habit: everyone measures the **same** speed for it, even while chasing it. For that to work, something else must give. It's time.")
    c.frame("A **moving** clock ticks slower than yours. On a plane it's billionths of a second. Near the speed of light, years can shrink to days. This is **special relativity**.", mg({"ah": {"rot": 90}, "bh": {"rot": 60}}, tx(t="moving clocks run slow")))
    c.frame("And a clock deep in **gravity** runs slower than one high up. That's **general relativity**. Your head ages a hair faster than your feet.", tx(tb="closer to Earth", t="lower clocks run slow"))
    q3 = Ch("twin", "One twin flies off at nearly light speed and comes back years later. Who's older?", ["The twin who stayed at home", "The twin who flew the rocket", "They're still the same age"], "Less time passed for the traveler. It's been checked with atomic clocks on planes.", ["The moving clock ran slow.", "That's common sense, but nature disagrees."])
    s = Sc("sum", "The two effects in orbit", "Orbital speed slows the clock by 7 millionths a day; weaker gravity speeds it up by 45; the sum is 38 fast.")
    for i, (a_, b_, c_) in enumerate([("moving fast", "− 7", "coral"), ("less gravity up there", "+ 45", "sky"), ("in total", "+ 38", "mint")]): s.text("a%d" % i, 30, 70 + 48 * i, a_, 17, anchor="start", o=0 if i == 2 else None); s.text("b%d" % i, 300, 70 + 48 * i, b_, 20, c_, anchor="end", o=0 if i == 2 else None)
    s.path("l", "M230 136H304", "white", line=2, o=0); s.text("t", 170, 220, "millionths of a second, each day", 15, "amber")
    s.frame("A GPS clock moves at 8,700 mph, which slows it a little. But it's far from Earth's pull, which speeds it up more.")
    s.frame("Together it gains **38 millionths** of a second a day. At 300 meters each, that's over **11 kilometers** of error. Every day. So the clocks are built to tick a touch slow.", mg(show("a2", "b2", "l"), tx(t="38 × 300 m = 11,400 m a day")))
    q4 = Ch("noein", "What if nobody had corrected for relativity?", ["GPS would drift by miles within a day", "GPS would be off by an inch or two", "GPS would work just fine at walking speed"], "In 1977 the first test satellite flew with the correction switched off, to see. Einstein was right.", ["It adds up fast.", "It's the satellite's time that goes wrong, not yours."])
    rule = Z("rule", "GPS turns a time {{delay}} into a distance. A fast clock runs {{slow}}, and a clock far from gravity runs {{fast}}.", ["speed", "backward", "still"], "Without the correction: 11 km off per day.")
    back = Ch("answer", "How does your phone find you?", ["By how late the satellites' time signals are", "By asking the satellites to look for your phone", "By measuring how strong Earth's magnetism is"], "Four signals, four distances, one spot.", ["They don't know you exist.", "That's only its compass."], label="Back to the blue dot", review=False)
    L(C, "gps", "Why does GPS need Einstein?", 9, "🛰️", "explain how GPS finds you, and how speed and gravity change time.",
      [p, t, q1, q2, c, q3, s, q4, rule, back],
      [TF("p1", "Your phone sends a signal up to the GPS satellites.", False, "It only listens. That's why billions of phones can use it at once."),
       Ch("p2", "You need several satellites because one distance only tells you…", ["a whole circle of places you might be", "exactly which street you're standing on", "which country's satellite it came from"], "Three narrow it to a point.", ["Not nearly.", "Not useful."]),
       Ch("p3", "Which clock runs slowest, seen from the ground?", ["One flying past very fast", "One standing next to you", "One on top of a mountain"], "Moving clocks run slow.", ["Same as yours.", "A hair fast."]),
       Ch("p4", "Why does GPS struggle between tall buildings?", ["Signals bounce, so they come late", "Signals get stuck in the traffic", "Signals fall faster near concrete"], "A longer path looks like a longer distance.", ["Cars aren't the trouble.", "Light doesn't fall like that."]),
       N("p5", "Light goes 30 cm in a billionth of a second. A clock error of 10 billionths puts you how many cm off?", 300, "cm", "10 × 30: three meters."),
       Ch("p6", "You drive with your headlights on at 100 km/h. A person ahead measures the light's speed. It's…", ["the usual speed of light", "100 km/h more than usual", "100 km/h less than usual"], "Always the same, for everyone. That's the odd fact everything else follows from.", ["It works for thrown balls, not for light.", "No."])],
      ("gps-card", "How does GPS find your position?", "Satellites send exact times. The delay × the speed of light gives each distance, and the distances cross at one point."),
      ("time-dil", "What two things change how fast a clock runs?", "Speed: moving clocks run slow. Gravity: clocks closer to a big mass run slow."))


def modern_mix(C):
    p = Sc("probe", "A robot beyond Jupiter", "A space probe with a dish, far from a small sun.")
    p.ball("s", 40, 50, 9, "amber"); p.path("st", "".join(circ(x, y, 1.6) for x, y in [(100, 40), (160, 90), (280, 50), (310, 160), (60, 180), (130, 220), (250, 214), (210, 36)]), "white"); p.path("d", "M150 110Q190 60 230 110Z", "white"); p.rect("b", 168, 110, 44, 44, "sand", r=5); p.path("bm", "M212 132H280", "slate", line=6); p.rect("r", 272, 120, 34, 24, "coral", r=4); p.text("t", 170, 246, "1.8 billion km from home", 15)
    p.frame("You're designing a probe to go far beyond Jupiter. Sunlight there is a hundred times weaker, and nobody can come to fix it.")
    steps = [p, N("m1", "At Earth a panel makes 500 watts. Ten times as far from the sun, light is spread over 10 × 10 times the area. How many watts does the panel make there?", 5, "watts", "500 ÷ 100. So solar is out.", [(50, "It spreads in two directions: divide by 10 twice.")]),
             Ch("m2", "You power it with warm plutonium instead. Where does its heat come from?", ["Its atoms decaying one by one", "Its atoms burning very slowly", "Its atoms joining into heavier ones"], "Radioactive decay. No chain reaction, nothing to switch on, no moving parts.", ["There's no oxygen out there.", "That's fusion."], pic=pic("probe", 0)),
             N("m3", "The plutonium's half-life is 88 years. The probe starts with 400 watts of heat. How many watts are left after 88 years?", 200, "watts", "Half."),
             Ch("m4", "Its rays are alpha. How much shielding do the electronics need against them?", ["Hardly any, a thin casing stops them", "A thick wall of lead on every side", "A tank of water all around the core"], "Alpha is stopped by paper. That's why this kind of plutonium was chosen.", ["Far too heavy, and it's for gamma.", "Not for alpha."]),
             N("m5", "At 1.8 billion km, a radio command takes 6,000 seconds to arrive. How many minutes is that?", 100, "minutes", "6,000 ÷ 60. By the time it hears you, it's long past the rock."),
             Ch("m6", "A radio command takes 100 minutes to reach the probe. How must it dodge a rock?", ["Its own sensors and feedback loops", "A pilot steering live from Earth", "A faster kind of radio signal"], "Measure, compare, correct, all on board.", ["A 200-minute round trip.", "Nothing beats light."]),
             Ch("m7", "The probe's clock is compared with Earth's after a fast trip. Its clock shows…", ["very slightly different time", "exactly the same time, always", "time running backward"], "Speed and gravity both nudge it. Navigators correct for that.", ["Not once it has moved at high speed.", "Never that."], review=False)]
    L(C, "modern-mix", "How do you power a probe past Jupiter?", 8, "🪐", "A mixed review. After this you can use light, decay and relativity on one space mission.", steps,
      [N("p1", "160 clicks a second, half-life 3 days. How many after 9 days?", 20, "clicks", "160, 80, 40, 20."),
       Ch("p2", "What is lost when nuclei split or join?", ["A little mass", "A little charge", "A little time"], "It becomes energy: $E = mc^2$.", ["Charge is always kept.", "No."]),
       Ch("p3", "A photon of which color can knock out an electron that green light just barely can't?", ["Blue", "Red", "Infrared"], "More energy per packet.", ["Less than green.", "Less still."]),
       TF("p4", "Fusion plants would need a chain reaction like fission plants do.", False, "They need heat and tight holding. Lose either, and it stops."),
       N("p5", "Three times as far from a source, the dose of 90 units becomes how many?", 10, "units", "90 ÷ 9."),
       Ch("p6", "Which scan would you pick for a sprained ankle with a possible break?", ["X-ray", "MRI", "Ultrasound"], "Quick, cheap, and bone is what matters.", ["Later, if the ligaments are in doubt.", "It can't see into bone."])],
      ("inverse", "You move three times as far from a lamp or a radioactive source. How much reaches you?", "A ninth. It spreads over the distance squared."))


def build(C):
    C.unit("modern", "Atoms, light and time", "Solar cells, nuclear power, scans and GPS: the physics of the last hundred years.")
    for f in (photon, fission, halflife, fusion, scans, gps, modern_mix): f(C)
