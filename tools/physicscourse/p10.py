"""Unit 10 · Waves and light: resonance, sound, strings, Doppler, refraction, lenses, the spectrum, interference."""
from phys import *


def resonance(C):
    p = Sc("march", "Break step!", "Soldiers marching in step across a thin bridge that starts to bounce.")
    p.path("b", "M20 160H320", "sand", line=8); p.path("b2", "M20 160Q170 200 320 160", "sand", line=8, o=0); p.path("c", "M20 160V60M320 160V60M20 60Q170 130 320 60", "slate", line=4)
    for k in range(4): p.man("m%d" % k, 80 + 60 * k, 134, "leaf")
    p.text("t", 170, 226, "left, right, left, right", 16)
    p.frame("In 1831, 74 soldiers marched in step across a bridge in England. It had carried far heavier loads.")
    p.frame("It began to bounce, higher with each step, and **collapsed**. Since then troops are told to break step on bridges. What did the marching do?", mg(hide("b"), show("b2"), {"m%d" % k: {"y": [150, 156, 156, 150][k]} for k in range(4)}, tx(t="higher with each step")))
    s = Sc("spring", "Everything has its own rhythm", "A weight bouncing on a spring at its own steady rate.")
    s.path("top", rr(90, 20, 160, 10, 3), "slate"); s.path("sp", "M170 30l0 6" + "".join("l{} 7".format(14 if k == 0 else (-28 if k % 2 else 28)) for k in range(11)) + "l-14 7v6", "white", line=3); s.crate("w", 170, 146, 46, 36, "sand", None); s.path("ar", "M230 116V176M230 116l-6 9M230 116l6 9M230 176l-6 -9M230 176l6 -9", "amber", line=3); s.text("a", 246, 150, "2 per second", 15, "amber", anchor="start"); s.text("t", 170, 226, "", 15)
    s.frame("Pull a weight on a spring and let go. It bobs at its **own** steady rate, whether you pull a little or a lot.")
    s.frame("A stiffer spring bobs faster. A heavier weight bobs slower. This is its **natural frequency**, counted in hertz: bobs per second.", tx(t="stiffer: faster · heavier: slower"))
    s.frame("Bridges, buildings, wine glasses and car bodies all have one. They're springs too, just stiff ones.")
    q1 = Ch("heavy", "You load your car's trunk with bricks. How does its bounce on the springs change?", ["It bounces more slowly", "It bounces more quickly", "It bounces the same way"], "More mass on the same springs, so a lower natural frequency.", ["That takes stiffer springs.", "The mass matters."])
    w = Sc("swing", "Push at the right moment", "A child on a swing: small pushes in time make it go higher and higher.")
    w.path("fr", "M120 30L90 210M120 30L150 210M120 30H220M220 30L190 210M220 30L250 210", "slate", line=5); w.path("r", "M0 0L0 130", "white", line=3, x=170, y=30, rot=20); w.path("k", "M-12 126H12V134H-12Z" + circ(0, 104, 9) + rr(-7, 112, 14, 16, 4), "sand", x=170, y=30, rot=20); w.path("r2", "M0 0L0 130", "white", line=3, x=170, y=30, rot=55, o=0); w.path("k2", "M-12 126H12V134H-12Z" + circ(0, 104, 9) + rr(-7, 112, 14, 16, 4), "sand", x=170, y=30, rot=55, o=0); w.text("t", 170, 240, "a small push…", 16)
    w.frame("Think of a child on a swing. A single push does little.")
    w.frame("But push **once every swing**, in time, and each push adds to the last. Soon they're flying, though you never pushed hard.", mg(hide("r", "k"), show("r2", "k2"), tx(t="…every time, in time")))
    w.frame("Matching something's natural frequency is called **resonance**. The soldiers' steps happened to match the bridge's.")
    q2 = Ch("out", "You push a swing at random moments, just as hard. What happens?", ["It never builds up much", "It builds up just the same", "It builds up even faster"], "Half your pushes work against it.", ["Only pushes in time add up.", "It's the timing that does it."])
    d = Sc("damp", "A 660-ton pendulum", "A skyscraper with a huge hanging ball near the top that swings against the building's sway.")
    d.ground(224); d.path("b", rr(-40, -190, 80, 190, 5), "slate", x=170, y=222); d.path("c", "M0 0V36", "white", line=3, x=170, y=44); d.ball("m", 170, 94, 18, "amber"); d.arrow("w", 40, 90, 70, 0, "sky"); d.text("wt", 72, 76, "wind", 15, "sky"); d.text("t", 278, 100, "", 15, "amber")
    d.frame("Tall towers sway in the wind, and gusts can come in time with the sway.")
    d.frame("So Taipei 101 hangs a steel ball of **660 tons** near its top. When the tower leans one way, the ball lags behind and pulls it back.", mg({"b": {"rot": 4}, "c": {"x": 184, "rot": 14}, "m": {"x": 176}}, tx(t="pulls back")))
    d.frame("That takes the energy out and turns it to heat: **damping**. Your car's shock absorbers do it to the springs. Without them you'd bounce for a block after each bump.")
    q3 = Ch("shock", "A car keeps bouncing long after a bump. What's worn out?", ["The shock absorbers", "The springs themselves", "The rubber on its tires"], "Springs bounce. Shocks are what stops the bounce.", ["If they were gone, the car would sag.", "They only smooth small bumps."])
    q4 = N("freq", "A footbridge bobs once every **half second**. How many times a second is that?", 2, "per second", "Two half seconds in a second: 2 hertz. People take about 2 steps a second, so engineers avoid this number.")
    rule = Z("rule", "Everything has a {{natural}} frequency. Small pushes {{in time}} build up a big swing: {{resonance}}. Damping drains it away.", ["maximum", "at random", "friction"], "It isn't how hard you push. It's when.")
    back = Ch("answer", "Why did the bridge fall under such light loads?", ["The steps kept time with its own bounce", "The steps were heavier than any wagon", "The steps wore through the wooden deck"], "Each step added a little more energy than the last bounce lost.", ["It had held much heavier things.", "It took minutes, not years."], label="Back to the bridge", review=False)
    L(C, "resonance", "How can marching knock down a bridge?", 9, "🪖", "say what resonance is, and how engineers calm things that shake.",
      [p, s, q1, w, q2, d, q3, q4, rule, back],
      [Ch("p1", "A washing machine shakes wildly only at one speed as it winds up. Why there?", ["That speed matches its natural frequency", "That speed is the fastest it ever reaches", "That speed is when the water drains out"], "It passes through and calms down on the other side.", ["It shakes less at top speed.", "Not the cause."]),
       TF("p2", "A singer can break a wine glass by holding just the right note.", True, "The note must match the glass's own ring, and be loud."),
       Ch("p3", "Shorter ruler, sticking out over a table's edge, and you twang it. It buzzes…", ["at a higher pitch", "at a lower pitch", "at the same pitch"], "Shorter is stiffer and lighter, so faster.", ["That's for a longer one.", "Length matters a lot."]),
       Ch("p4", "To get a stuck car out of a rut, people rock it back and forth. That's…", ["pushing in time with its rolling", "wearing the snow down with heat", "making the car a little lighter"], "Resonance, on purpose.", ["Too little heat.", "Its mass doesn't change."]),
       N("p5", "A tower sways back and forth once every 5 seconds. How many sways in a minute?", 12, "sways", "60 ÷ 5."),
       Ch("p6", "What does damping do?", ["Turns swinging into heat", "Turns heat into swinging", "Makes things swing longer"], "Energy leaves, and the motion dies away.", ["Backward.", "The opposite."])],
      ("resonance", "What is resonance?", "Small pushes that come in time with a thing's natural frequency build up into a big swing."),
      ("damping", "What does damping do?", "It drains the energy out of a vibration, usually as heat, so it dies away. Shock absorbers are dampers."))


def thunder(C):
    p = Sc("storm", "How far away?", "Lightning strikes far off; a person at a house counts seconds until the thunder.")
    p.ground(214); p.path("cl", circ(250, 60, 26) + circ(284, 56, 22) + circ(220, 66, 18) + rr(206, 60, 100, 26, 12), "slate"); p.path("z", "M254 88L236 138H252L238 206L274 126H256L268 88Z", "amber"); p.thing("h", HOUSE, 70, 212, "sand", scale=.9); p.man("m", 130, 192); p.text("t", 100, 60, "1… 2… 3… 4… 5…", 16, "mint")
    p.frame("A flash of lightning. You count: one, two, three, four, five. **Boom.**")
    p.frame("The flash and the bang happened at the very same moment. Your count tells you how far off it was. How?")
    a = Sc("push", "A squeeze that travels", "Air particles bunch together and spread apart as a sound wave passes along.")
    import random; rn = random.Random(5); xs = []
    for k in range(90):
        x = 40 + 280 * k / 90; xs.append([f1(x + 11 * math.sin(2 * math.pi * (x - 40) / 70)), f1(rn.uniform(76, 146))])
    even = [[f1(rn.uniform(40, 318)), f1(rn.uniform(76, 146))] for _ in range(90)]
    a.dots("e", even, 90, 3, "sky"); a.dots("d", xs, 90, 3, "sky", o=0); a.path("s", "M14 92H24L36 78V144L24 130H14Z", "sand"); a.path("wv", wave(40, 320, 200, 20, 70, .25), "mint", line=4, o=0); a.text("t", 170, 246, "still air", 15); a.text("u", 170, 50, "", 15, "amber")
    a.frame("Sound starts with a shove. A loudspeaker pushes the air beside it, which pushes the air beside that.")
    a.frame("The squeeze runs on, though each bit of air only jiggles in place. That's a **wave**: the pattern travels, not the stuff.", mg(hide("e"), show("d", "wv"), tx(t="squeezed, stretched, squeezed", u="→ 340 meters each second")))
    a.frame("In air it moves about **340 meters a second**, a mile in 5 seconds. Light covers that mile in 5 millionths of a second. So you see it first.")
    q1 = N("miles", "You see a flash and hear the thunder **{=5*m} seconds** later. How many miles away was it?", "=m", "miles", "5 seconds for each mile: {=5*m} ÷ 5 = {=m}.", [("=5*m", "That's the seconds. Sound needs 5 of them per mile.")], vars={"m": [2, 3, 4]})
    q2 = Ch("space", "Two spaceships collide in a movie with a huge boom. What's wrong?", ["There's no air to carry the sound", "There's no light to carry the sound", "There's too much cold for any sound"], "A squeeze needs something to squeeze.", ["Light doesn't carry sound.", "Cold air carries it fine."])
    l = Sc("len", "How long is a wave?", "Speed equals frequency times wavelength: a low note has long waves and a high note short ones.")
    l.path("a", wave(30, 310, 80, 22, 140), "sky", line=4); l.path("b", wave(30, 310, 170, 22, 35), "amber", line=4); l.text("ta", 30, 44, "low note: 100 a second", 15, "sky", anchor="start"); l.text("tb", 30, 136, "high note: 400 a second", 15, "amber", anchor="start"); l.path("m", "M65 112H205M65 106V118M205 106V118", "white", line=2, o=0); l.text("mt", 214, 118, "3.4 m", 14, anchor="start", o=0); l.text("t", 170, 232, "", 16, "mint")
    l.frame("The number of squeezes per second is the **frequency**, in hertz. More of them sounds higher. You hear from about 20 to 20,000.")
    l.frame("At 340 meters a second and 100 waves a second, each wave is 3.4 meters long. **Speed = frequency × wavelength**.", mg(show("m", "mt"), tx(t="340 = 100 × 3.4")))
    l.frame("Long waves bend around walls and corners. Short ones don't. That's why your neighbor's party reaches you as mostly **bass**.")
    q3 = N("wl", "Sound goes 340 m/s. How long, in meters, is a wave of **{=f} hertz**?", "=340/f", "meters", "340 ÷ {=f} = {=340/f}.", vars={"f": [34, 68, 170, 340]})
    m = Sc("speeds", "Faster in stiff stuff", "Speed of sound: air 340 meters per second, water 1,500, steel 5,000.")
    for i, (n, v, c) in enumerate([("air", 340, "sky"), ("water", 1500, "deep"), ("steel", 5000, "slate")]): m.text("n%d" % i, 74, 82 + 50 * i, n, 16, anchor="end"); m.rect("b%d" % i, 86, 64 + 50 * i, v * .036, 26, c, r=5); m.text("v%d" % i, 94 + v * .036 if i < 2 else 178, 82 + 50 * i, "{:,} m/s".format(v), 15, "mint" if i < 2 else None, anchor="start" if i < 2 else "middle")
    m.frame("The stiffer the stuff, the faster it hands on a shove. Water carries sound over 4 times as fast as air, and steel nearly 15 times.")
    m.frame("Ships and bats use echoes: send out a ping, time the return, and halve it. That's **sonar**. A fish finder does it a hundred times a minute.")
    q4 = N("sonar", "A ship's ping comes back from the seabed after **{=2*t} seconds**. Sound goes 1,500 m/s in water. How deep is it, in meters?", "=1500*t", "meters", "Half of it is the trip down: {=t} s × 1,500 = {=1500*t}.", [("=3000*t", "That's down **and** back. Halve it.")], vars={"t": [1, 2, 3, 4]})
    rule = Z("rule", "Sound is a {{squeeze}} traveling through stuff. In air it needs about {{5}} seconds per mile. Speed = frequency × {{wavelength}}.", ["light", "50", "loudness"], "No stuff, no sound.")
    back = Ch("answer", "Why does the thunder come after the flash?", ["Sound is a million times slower than light", "Sound starts a few seconds after the light", "Sound has to go up to the cloud and back"], "Under 30 seconds means it's within 6 miles, close enough to strike you next. Go inside.", ["They start together.", "It comes straight to you."], label="Back to the storm", review=False)
    L(C, "thunder", "How far away is the lightning?", 8, "🌩️", "work out distances from an echo or a flash, and say what a sound wave is.",
      [p, a, q1, q2, l, q3, m, q4, rule, back],
      [N("p1", "Thunder comes 10 seconds after the flash. How many miles?", 2, "miles", "10 ÷ 5."),
       TF("p2", "When a sound crosses a room, the air beside the speaker travels to your ear.", False, "Each bit only jiggles. The squeeze does the traveling."),
       Ch("p3", "In old movies, someone puts an ear to the rail to hear a train. That works because steel…", ["carries sound faster and farther", "makes every sound much deeper", "stores up sound from yesterday"], "Little is lost along the rail.", ["The pitch doesn't change.", "Sound doesn't keep."]),
       N("p4", "You shout at a cliff and hear the echo after 2 seconds. How many meters away is it? Use 340 m/s.", 340, "meters", "One second there, one back."),
       Ch("p5", "Which sound bends best around a corner?", ["A low hum", "A high whistle", "A bat's squeak"], "Long waves wrap around things.", ["Short waves go straight.", "The shortest of the three."]),
       Ch("p6", "Turn the volume up. What changes in the wave?", ["The squeezes get stronger", "The squeezes come faster", "The squeezes run faster"], "Loudness is size, pitch is how often.", ["That's pitch.", "The speed stays at 340."])],
      ("thunder", "How do you tell how far away lightning is?", "Count the seconds until the thunder and divide by 5. That's the distance in miles."),
      ("wave-eq", "How are a wave's speed, frequency and wavelength related?", "Speed = frequency × wavelength."))


def strings(C):
    p = Sc("gtr", "Six strings, four dozen notes", "A guitar neck with a finger pressing a string.")
    p.rect("n", 20, 90, 300, 80, "sand", r=6); p.path("f", "".join("M{} 90V170".format(x) for x in (60, 104, 144, 180, 212, 242, 268, 292)), "slate", line=3); p.path("s", "".join("M20 {0}H320".format(100 + 12 * k) for k in range(6)), "white", line=2); p.ball("fg", 162, 124, 10, "coral", o=0); p.text("t", 170, 210, "a guitar's neck", 16)
    p.frame("A guitar has only six strings, and nobody retunes it in the middle of a song.")
    p.frame("The player presses a string against the neck, and the note jumps **up**. What did the finger change?", mg(show("fg"), tx(t="press here: a higher note")))
    s = Sc("half", "Half the string", "A full string vibrating slowly and a half-length string vibrating twice as fast.")
    s.path("a", "M30 80Q170 30 310 80M30 80Q170 130 310 80", "sky", line=4); s.path("b", "M30 180Q100 145 170 180M30 180Q100 215 170 180", "mint", line=4, o=0); s.path("e", "M30 62V98M310 62V98M30 162V198", "white", line=4); s.path("e2", "M170 162V198", "coral", line=4, o=0); s.text("ta", 170, 34, "whole string: 110 a second", 15, "sky"); s.text("tb", 190, 186, "half: 220 a second", 15, "mint", anchor="start", o=0); s.text("t", 170, 236, "", 15, "amber")
    s.frame("A plucked string swings back and forth as a whole, fixed at both ends. This one does it 110 times a second.")
    s.frame("Press it in the middle, and only **half** can swing. It goes **twice** as fast: 220. We hear the same note, one **octave** higher.", mg(show("b", "e2", "tb"), tx(t="half the length = one octave up")))
    q1 = N("oct", "An open string plays **{=f} hertz**. You press it so that it's **{=k} times** shorter. What does it play, in hertz?", "=f*k", "hertz", "{=k} times shorter, {=k} times faster.", vars={"f": [110, 200], "k": [2, 4]})
    t = Sc("three", "Three knobs", "Pitch goes up with a shorter string, a tighter string or a lighter string.")
    for i, (a_, b_, c_) in enumerate([("shorter", "higher", "press a fret"), ("tighter", "higher", "turn the peg"), ("thicker, heavier", "lower", "bass strings")]): t.text("a%d" % i, 26, 76 + 52 * i, a_, 17, anchor="start", o=0 if i else None); t.text("b%d" % i, 178, 76 + 52 * i, b_, 17, "mint" if i < 2 else "sky", anchor="start", o=0 if i else None); t.text("c%d" % i, 316, 76 + 52 * i, c_, 14, "amber", anchor="end", o=0 if i else None)
    t.text("u", 170, 232, "", 15)
    t.frame("Length is one of three knobs. Make a string shorter, and it swings faster.")
    t.frame("**Tighten** it, and it's pulled back harder, so it's faster too. That's tuning. Make it **heavier**, and it's sluggish: that's why bass strings are wound with metal.", mg(show("a1", "b1", "c1", "a2", "b2", "c2"), tx(u="4 times the pull = twice the pitch")))
    q2 = Ch("tune", "A guitar string sounds too low. What do you do?", ["Tighten the peg", "Loosen the peg", "Pluck it harder"], "More pull, faster swing, higher note.", ["It would go lower still.", "It gets louder, not higher."])
    h = Sc("harm", "More than one at once", "A string also swings in two, three and four parts at the same time.")
    for k in range(3): n = k + 1; h.path("a%d" % k, "".join("M{0} {1}Q{2} {3} {4} {1}M{0} {1}Q{2} {5} {4} {1}".format(f1(30 + 200 * j / n), 60 + 64 * k, f1(30 + 200 * (j + .5) / n), 60 + 64 * k - 40 / (1 + .3 * k), f1(30 + 200 * (j + 1) / n), 60 + 64 * k + 40 / (1 + .3 * k)) for j in range(n)), ["sky", "mint", "amber"][k], line=4, o=0 if k else None); h.text("t%d" % k, 246, 66 + 64 * k, "%d hertz" % (110 * n), 15, ["sky", "mint", "amber"][k], anchor="start", o=0 if k else None)
    h.text("u", 170, 244, "", 15)
    h.frame("Here's a secret: a real string doesn't do just this.")
    h.frame("At the same time it swings in **two** halves, three thirds and so on, more quietly. These extra tones are its **harmonics**.", show("a1", "t1", "a2", "t2"))
    h.frame("The mix is what makes a guitar sound like a guitar and a flute like a flute, on the very same note. It's called **timbre**.", tx(u="same note, different mix"))
    q3 = N("harm3", "A string's main note is **{=f} hertz**. What's the frequency when it swings in **{=n} parts**?", "=f*n", "hertz", "{=n} times the main note.", vars={"f": [100, 110, 200], "n": [3, 4, 5]})
    b = Sc("box", "Why the body is hollow", "A thin string moves little air; the wooden body moves much more.")
    b.path("g", circ(110, 130, 62) + circ(200, 130, 46), "sand"); b.ball("h", 150, 130, 17, "ink"); b.path("n", "M150 130H326", "white", line=3); b.path("w1", arc(110, 130, 76, -60, 60) + arc(110, 130, 90, -60, 60), "mint", line=3); b.text("t", 170, 232, "the box moves the air", 15)
    b.frame("A string alone is nearly silent: it's too thin to push much air. It shakes the wooden top, and that big surface **shoves the air** for it.")
    b.frame("The energy is the same, only handed over faster. So a guitar is loud but dies away, while an electric one without its box can ring for ages.")
    q4 = Ch("pipe", "Organ pipes are strings made of air. Which one plays the deepest note?", ["The longest pipe", "The shortest pipe", "The shiniest pipe"], "Long pipe, long wave, low note. The biggest are over 10 meters tall.", ["That one squeaks.", "The metal hardly matters."])
    rule = Z("rule", "A string plays higher when it's {{shorter}}, {{tighter}} or lighter. Half the length is one {{octave}} up.", ["louder", "looser", "hertz"], "Twice the frequency is always one octave.")
    back = Ch("answer", "What does pressing a guitar string do?", ["It shortens the part that swings", "It makes the string much heavier", "It turns the volume up a little"], "Each metal fret shortens it by about 6%. Twelve frets later you're at half the string.", ["It weighs the same.", "The note changes, not the loudness."], label="Back to the guitar", review=False)
    L(C, "strings", "How do six strings play so many notes?", 8, "🎸", "say what sets a string's pitch, and why instruments sound different on the same note.",
      [p, s, q1, t, q2, h, q3, b, q4, rule, back],
      [N("p1", "Middle A is 440 hertz. What's the A one octave lower?", 220, "hertz", "Half."),
       Ch("p2", "Why does your voice go up when you're nervous?", ["Your vocal cords are pulled tighter", "Your vocal cords grow much longer", "Your vocal cords become heavier"], "Tighter means faster.", ["Longer would be lower.", "That happens with a cold, and makes it lower."]),
       TF("p3", "Plucking a string harder makes the note noticeably higher.", False, "Just louder. Its frequency is its own."),
       Ch("p4", "Fill a bottle partway and blow across it. More water gives…", ["a higher note", "a lower note", "the same note"], "Less air above, a shorter column.", ["A shorter column is faster.", "The air's length changes."]),
       Ch("p5", "A piano and a violin play the same A. What differs?", ["The mix of harmonics", "The speed of the sound", "The main frequency"], "That's timbre.", ["340 m/s for both.", "Then it'd be another note."]),
       Ch("p6", "Why are piano strings for low notes long and wrapped in copper?", ["Long and heavy means slow", "Long and heavy means loud", "Long and heavy lasts longer"], "Slow swing, low note.", ["Loudness comes from the hammer and the board.", "Not the reason."])],
      ("pitch", "What three things set a string's pitch?", "Length, tightness and weight. Shorter, tighter and lighter strings play higher."),
      ("octave", "What is an octave?", "Twice the frequency. Half the string length gives it."))


def doppler(C):
    p = Sc("siren", "Eeeeee-ohhhhh", "An ambulance passes a person on the sidewalk.")
    p.ground(190); am = p.truck("a", 90, 172, "white"); p.path("cr", "M66 156H84M75 147V165", "coral", line=5); p.man("m", 220, 168); p.path("w", arc(150, 160, 14, 40, 140) + arc(150, 160, 26, 40, 140), "mint", line=3); p.text("t", 170, 232, "coming: high", 17, "mint")
    p.frame("An ambulance races toward you, its siren wailing high.")
    p.frame("The moment it passes, the pitch **drops**. The driver hears no change at all. What happened to the sound?", mg(am.at(x=290), {"cr": {"x": 200}, "w": {"o": 0}, "m": {"x": 160}}, tx(t="going: low")))
    c = Sc("circ", "Bunched in front", "Rings of sound from a moving source are close together ahead and spread out behind.")
    r = [16, 36, 56, 76, 96]
    c.path("s", "".join(circ(170, 126, v) for v in r), "sky", line=3); c.ball("b", 170, 126, 8, "coral"); c.path("m", "".join(circ(196 - v * .55, 126, v) for v in r), "sky", line=3, o=0); c.ball("bm", 196, 126, 8, "coral", o=0); c.arrow("a", 208, 126, 60, 0, "amber", o=0); c.text("l", 44, 132, "", 14); c.text("t", 170, 248, "standing still: even rings", 15); c.text("f", 268, 40, "", 14, "mint")
    c.frame("A siren sends out squeezes, one after another. Standing still, they spread in even rings.")
    c.frame("Now it moves. Each new ring starts a bit farther along, so the rings **bunch up** in front and stretch out behind.", mg(hide("s", "b"), show("m", "bm", "a"), tx(t="behind: stretched · ahead: bunched")))
    c.frame("Ahead, more rings reach your ear each second: a **higher** note. Behind, fewer: a lower one. That's the **Doppler effect**.", tx(f="more per second"))
    q1 = Ch("run", "You drive toward a parked car whose horn is stuck on. You hear a note that's…", ["higher than normal", "lower than normal", "exactly normal"], "You meet the squeezes sooner. It doesn't matter which of you moves.", ["That's when driving away.", "Your own motion counts too."])
    q2 = Ch("pass", "A race car goes by. When exactly does its pitch drop?", ["As it passes you", "As it speeds up", "As it gets far off"], "Coming turns into going.", ["The engine does change then, but that's another matter.", "By then it's low and just getting quieter."])
    d = Sc("radar", "The speed gun", "A radar gun sends waves at a car; they return bunched up because the car moves toward it.")
    d.ground(180); d.car("c", 270, 162, "sand"); d.path("g", "M30 126H70V146H54L48 172H36L40 146H30Z", "slate"); d.path("o", wave(80, 220, 110, 12, 35), "sky", line=4); d.path("i", wave(80, 220, 146, 12, 25), "mint", line=4, o=0); d.arrow("v", 236, 166, -30, 0, "amber"); d.text("t1", 150, 84, "sent", 14, "sky"); d.text("t2", 150, 220, "", 15, "mint")
    d.frame("A police radar gun does it with radio waves. It sends a wave at your car.")
    d.frame("The wave bounces off and comes back **bunched up**. The faster you come, the more it's bunched. The gun does the arithmetic, and you get a ticket.", mg(show("i"), tx(t2="back: bunched by your speed")))
    q3 = N("shift", "A radar gun reads 70 more hertz for each mph of speed. The echo is **{=70*v} hertz** higher than what was sent. How fast is the car going, in mph?", "=v", "mph", "{=70*v} ÷ 70 = {=v}.", vars={"v": [30, 50, 60, 80]})
    b = Sc("boom", "Faster than its own sound", "A plane faster than sound outruns its rings, which pile up into a cone: the sonic boom.")
    b.path("r", "".join(circ(230 - 26 * k, 100, 4 + 14 * k) for k in range(1, 6)), "sky", line=2.5); b.thing("p", PLANE, 252, 100, "white", scale=.6); b.path("cn", "M262 100L60 10M262 100L36 200", "coral", line=5, o=0); b.ground(202); b.text("t", 170, 236, "", 15, "coral")
    b.frame("What if you fly **faster** than sound? Then you outrun your own rings.")
    b.frame("They pile up along a cone, all pressed into one wall of sound. When it sweeps over you: **boom**. It follows the plane the whole way.", mg(show("cn"), tx(t="the wall reaches the ground")))
    q4 = Ch("star", "Light has a color instead of a pitch. Light from distant galaxies is shifted toward red, the low end. So they are…", ["moving away from us", "moving toward us", "standing still in space"], "Nearly all of them. That's how we learned that the universe is growing.", ["That would shift it to blue.", "Then nothing would shift."])
    h = Sc("heart", "Listening to blood", "An ultrasound probe hears the shift from moving blood.")
    h.rect("v", 30, 120, 280, 50, "coral", r=10, o=.5); h.dots("c", [[50 + 32 * k, 134 + 11 * (k % 3)] for k in range(8)], 8, 8, "coral"); h.path("p", rr(130, 40, 36, 60, 8), "slate"); h.path("w", wave(0, 44, 0, 6, 12), "mint", line=3, x=166, y=98); h.arrow("a", 120, 200, 100, 0, "amber"); h.text("t", 170, 232, "faster flow, bigger shift", 15)
    h.frame("Doctors aim ultrasound at an artery. The echo from the moving blood is shifted, and the shift gives its speed. The *whoosh* of an unborn baby's heart is a Doppler shift you can hear.")
    rule = Z("rule", "When a source comes {{toward}} you, its waves bunch up and the pitch is {{higher}}. Going away, they {{stretch}} and it's lower.", ["past", "louder", "bunch"], "The source itself never changes its note.")
    back = Ch("answer", "Why does the siren drop as it passes?", ["Its waves go from bunched to stretched", "Its driver switches to a lower siren", "Its waves slow down as they reach you"], "At 60 mph, a siren drops by about 2 or 3 notes.", ["The driver hears one steady tone.", "Sound keeps its speed."], label="Back to the sidewalk", review=False)
    L(C, "doppler", "Why does a siren drop as it passes?", 8, "🚑", "explain the Doppler effect, and how radar guns and doctors use it.",
      [p, c, q1, q2, d, q3, b, q4, h, rule, back],
      [TF("p1", "A person riding in the ambulance hears the siren drop too.", False, "They move along with it, so nothing bunches or stretches."),
       Ch("p2", "A train whistles while moving away from you. You hear…", ["a lower note", "a higher note", "a louder note"], "Stretched waves.", ["That's coming.", "It fades."]),
       Ch("p3", "The pitch of a bee doesn't change as it hovers in place because…", ["it isn't moving toward or away", "it's much too small to be heard", "it flaps at a different speed"], "No motion between you, no shift.", ["You hear it well.", "Its flapping sets the note, not a change."]),
       Ch("p4", "A weather radar can tell wind speed in a storm because…", ["raindrops shift the echo as they move", "raindrops glow brighter in the wind", "raindrops get much colder in the wind"], "Two neighboring spots, one coming and one going, warn of a tornado.", ["They don't glow.", "Radar can't feel that."]),
       N("p5", "You stand still, and 400 squeezes a second leave a parked horn. How many reach you each second?", 400, None, "No motion, no change."),
       Ch("p6", "When does a jet flying faster than sound make its boom?", ["All along its path", "Only as it crosses that speed", "Only when it slows down again"], "Everyone it passes hears one.", ["A common belief, but the cone trails it all the way.", "No."])],
      ("doppler-card", "What is the Doppler effect?", "Waves from something coming toward you arrive bunched up, so the pitch is higher. Going away, they're stretched and lower."),
      ("boom", "What causes a sonic boom?", "A plane faster than sound outruns its own waves. They pile up into one cone-shaped wall that sweeps the ground."))


def fiber(C):
    p = Sc("cable", "The internet is a glass thread", "A cable across the ocean floor carrying light.")
    p.rect("w", 14, 60, 312, 160, "deep", r=3, o=.7); p.path("s", "M14 220V150Q60 150 90 190Q170 214 250 190Q290 150 326 150V220Z", "sand"); p.path("c", "M14 148Q60 148 90 188Q170 212 250 188Q290 148 326 148", "amber", line=5); p.text("a", 48, 130, "New York", 14); p.text("b", 296, 130, "London", 14); p.text("t", 170, 40, "4,000 miles of glass", 17, "amber")
    p.frame("Your video call to London travels as flashes of light, inside glass threads as thin as hair on the ocean floor.")
    p.frame("Light goes in straight lines, and the cable bends. Glass is clear. Why doesn't the light just **leak out** the side?")
    b = Sc("bend", "Light changes speed", "A beam bends as it goes from air into water, because it moves slower there.")
    b.rect("w", 14, 130, 312, 100, "deep", r=3, o=.8); b.path("n", "M170 40V220", "white", line=1.5, o=.5); b.path("i", "M60 40L170 130", "amber", line=5); b.path("r", "M170 130L226 220", "amber", line=5, o=0); b.path("st", "M170 130L280 220", "amber", line=2, o=.35); b.text("a", 40, 118, "air: fast", 15, anchor="start"); b.text("c", 40, 160, "water: slower", 15, anchor="start")
    b.frame("Light is quickest in empty space. In water it goes about ¾ as fast, and in glass about ⅔.")
    b.frame("When a beam enters at a slant, one side slows first, and the beam **turns**, like a cart with one wheel in the mud. That's **refraction**.", show("r"))
    b.frame("It's why a straw looks broken in a glass, and why a fish is deeper than it seems.")
    q1 = Ch("cart", "A shopping cart rolls at a slant from smooth floor onto thick carpet. What does it do?", ["Turns, since one wheel slows first", "Keeps going straight, only slower", "Turns, since the carpet is softer"], "Light does the same at the surface of water.", ["Only if it hits the edge square on.", "It's the uneven slowing that turns it."])
    q2 = N("speed", "Light covers 300,000 km a second in space. In glass it goes ⅔ as fast. How many **thousand** km a second is that?", 200, "thousand", "300 ÷ 3 × 2.")
    t = Sc("tir", "Too shallow to escape", "Beams inside water hitting the surface: a steep one gets out, a shallow one is reflected back completely.")
    t.rect("w", 14, 90, 312, 140, "deep", r=3, o=.8); t.path("a", "M110 220L150 90L180 30", "sky", line=4); t.path("b", "M60 220L170 90L326 84", "amber", line=4, o=0); t.path("c", "M30 180L190 90L326 168", "coral", line=5, o=0); t.text("t", 170, 250, "steep: it gets out", 15)
    t.frame("Now send light the other way, from water up into air. Steep beams get out, bending **away** as they speed up.")
    t.frame("Tilt the beam lower, and it bends more, until it only skims along the surface.", mg(show("b"), tx(t="lower: it skims the surface")))
    t.frame("Lower still, and there's no way out at all. **All** of it bounces back, better than from any mirror. That's **total internal reflection**.", mg(show("c"), {"a": {"o": .3}, "b": {"o": .3}}, tx(t="lower still: all of it stays in")))
    q3 = Ch("when", "When does light get trapped inside glass?", ["When it hits the edge at a low, grazing angle", "When it hits the edge straight on, at speed", "When the glass is colder than the air outside"], "Diamonds are cut so that light keeps meeting these angles. That's the sparkle.", ["Straight on, it goes right out.", "Temperature has little to do with it."])
    f = Sc("fib", "Down the thread", "Light zigzags along a glass fiber, bouncing off its edges even around a bend.")
    f.path("g", "M14 90H180Q280 90 300 190", "deep", line=44); f.path("z", "M14 90L60 74L110 106L160 74L206 100L236 92L258 124L286 136L280 168L312 200", "amber", line=4); f.text("t", 120, 160, "glass, thinner than a hair", 15); f.text("u", 120, 196, "", 15, "mint")
    f.frame("In a thin fiber, the light can only ever hit the sides at a grazing angle. So it bounces, and bounces, around every gentle bend.")
    f.frame("The glass is so pure that if the sea were made of it, you'd see the bottom. After **30 miles**, a tenth of the light is still there. Every 50 miles or so it gets a boost.", tx(u="50 miles between boosts"))
    q4 = N("lag", "Light covers 200,000 km a second in fiber. How many thousandths of a second does it need for **{=k*200} km**?", "=k", "ms", "200 km for each thousandth of a second: {=k*200} ÷ 200 = {=k}.", vars={"k": [5, 10, 28]})
    s = Sc("send", "Writing with light", "Light on for 1 and off for 0; several colors at once in one fiber.")
    for i, (c, bits) in enumerate([("coral", "1011001"), ("mint", "1101011"), ("sky", "0110110")]): s.path("r%d" % i, "".join(rr(50 + 36 * k, 60 + 42 * i, 30, 24, 4) for k, v in enumerate(bits) if v == "1"), c, o=0 if i else None); s.path("e%d" % i, "".join(rr(50 + 36 * k, 60 + 42 * i, 30, 24, 4) for k, v in enumerate(bits) if v == "0"), "slate", o=0 if i else .35)
    s.text("t", 170, 216, "on = 1, off = 0", 16)
    s.frame("The message is just light on, light off, tens of billions of times a second.")
    s.frame("And one thread carries dozens of **colors** at once, each with its own message. One fiber can hold millions of phone calls.", mg(show("r1", "r2"), {"e1": {"o": .35}, "e2": {"o": .35}}, tx(t="many colors, one thread")))
    rule = Z("rule", "Light {{bends}} where its speed changes. Hitting the edge of glass at a {{grazing}} angle, it all {{reflects}} back in.", ["stops", "square", "leaks"], "That traps it in the thread.")
    back = Ch("answer", "Why doesn't light leak out of a bent fiber?", ["It meets the wall at too shallow an angle", "It is held in by a silver coat on the glass", "It moves too fast to notice the wall at all"], "Bend it too sharply, though, and light does escape. That's why the cables have a minimum bend.", ["No metal needed. A silver mirror would lose far more.", "Speed isn't it."], label="Back to the ocean floor", review=False)
    L(C, "fiber", "How does light stay inside a glass thread?", 9, "🧵", "say why light bends, when it's trapped, and how a fiber carries the internet.",
      [p, b, q1, q2, t, q3, f, q4, s, rule, back],
      [Ch("p1", "A coin on the bottom of a pool looks…", ["closer than it is", "farther than it is", "exactly where it is"], "Light bends away as it leaves the water, so your eye is fooled.", ["The other way.", "Try to grab it."]),
       TF("p2", "Light bends when it enters glass straight on, square to the surface.", False, "It slows down but doesn't turn. Both sides slow together."),
       Ch("p3", "You're under water in a pool, looking up at a shallow angle. The surface looks like…", ["a mirror", "a window", "a lens"], "Beyond a certain angle no light gets through.", ["Only when you look steeply up.", "It's flat."]),
       Ch("p4", "Why do satellites give slower video calls than undersea fiber?", ["The trip up and down is far longer", "The light up there moves more slowly", "The clouds absorb most of the light"], "Up to 36,000 km up, and back down. Low satellites do better.", ["It's faster in space than in glass.", "Radio passes through."]),
       Ch("p5", "A prism splits white light because…", ["each color bends by a different amount", "each color is added by the glass itself", "each color weighs a different amount"], "Violet slows the most, red the least.", ["They were all in there.", "Light has no weight."]),
       N("p6", "In water, light is ¾ as fast as in space, 300,000 km/s. How many thousand km/s?", 225, "thousand", "300 × 3 ÷ 4.")],
      ("refraction", "Why does light bend when it enters water or glass?", "It slows down. At a slant, one side slows first, so the beam turns."),
      ("tir", "How does an optical fiber hold light in?", "Light hits the glass wall at a grazing angle, so all of it reflects back in: total internal reflection."))


def lens(C):
    p = Sc("burn", "A dot of fire", "A magnifying glass focuses sunlight on a leaf, which smokes.")
    p.ground(220); p.path("l", "M90 100Q170 70 250 100Q170 130 90 100Z", "sky"); p.path("r", "M100 20V98M135 20V88M170 20V84M205 20V88M240 20V98", "amber", line=3); p.path("r2", "M100 100L170 214M135 110L170 214M170 116V214M205 110L170 214M240 100L170 214", "amber", line=3, o=0); p.ball("d", 170, 214, 7, "coral", o=0); p.text("t", 262, 160, "", 15, "coral", anchor="start")
    p.frame("Hold a magnifying glass up to the sun. The light that falls on it is only warm.")
    p.frame("Below it, a dot bright enough to **burn** a leaf. A piece of clear glass, with no power of its own. The same glass is in your phone's camera and in your eye. What does it do to light?", mg(show("r2", "d"), tx(t="hot!")))
    f = Sc("foc", "A shape that gathers", "Parallel rays bend at a lens and meet at one point, the focus.")
    f.path("ax", "M14 130H326", "white", line=1.5, o=.4); f.path("l", "M110 50Q140 130 110 210Q80 130 110 50Z", "sky", o=.9); f.path("i", "M14 80H110M14 105H110M14 155H110M14 180H110", "amber", line=3); f.path("o", "M110 80L250 130L306 150M110 105L250 130L306 140M110 155L250 130L306 120M110 180L250 130L306 110", "amber", line=3, o=0); f.ball("p", 250, 130, 6, "coral", o=0); f.text("t", 250, 100, "", 15, "coral"); f.path("m", "M110 226H250M110 220V232M250 220V232", "mint", line=2, o=0); f.text("mt", 180, 248, "", 14, "mint")
    f.frame("A lens is thicker in the middle. Light bends more the more slanted the glass is where it enters: a lot at the rim, not at all at the center.")
    f.frame("With the right curve, every ray meets at **one point**: the focus. All the light that hit the lens now lands on a dot.", mg(show("o", "p"), tx(t="focus")))
    f.frame("The distance to that point is the **focal length**. A fatter, rounder lens bends more, so its focal length is **shorter**.", mg(show("m"), tx(mt="focal length")))
    q1 = Ch("fat", "Which lens has the shortest focal length?", ["A small, very round one", "A wide, nearly flat one", "A flat pane of window glass"], "More curve, more bend, a closer meeting point.", ["It bends light gently, so the focus is far off.", "It bends nothing to a point."])
    q2 = N("conc", "A lens has **{=k} times** the width of the bright dot it makes. How many times as strong is the light in the dot?", "=k*k", "times", "Width counts in both directions: {=k} × {=k} = {=k*k}.", [("=k", "Area grows with the width **squared**.")], vars={"k": [5, 10, 20]})
    i = Sc("img", "A picture, upside down", "Light from a tree passes through a lens and makes a small upside-down tree on a screen.")
    i.path("t", circ(0, -44, 26) + rr(-5, -20, 10, 42, 2), "leaf", x=50, y=130); i.path("l", "M160 50Q184 110 160 170Q136 110 160 50Z", "sky", o=.9); i.path("r", "M50 60L160 74L270 146M50 60L160 110L270 146", "amber", line=2.5, o=0); i.path("r3", "M50 150L160 146L270 92M50 150L160 110L270 92", "mint", line=2.5, o=0); i.rect("sc", 276, 60, 8, 110, "white", r=2); i.path("t2", circ(0, 22, 13) + rr(-2.5, -12, 5, 22, 1), "leaf", x=270, y=112, o=0); i.text("u", 170, 214, "", 15)
    i.frame("Each point of a tree sends light in all directions. The lens catches some, and brings it back together at one point on the screen.")
    i.frame("Light from the top ends up at the bottom, and the other way around. The picture is **upside down**. So is the one in your eye; your brain is used to it.", mg(show("r", "r3", "t2"), tx(u="top goes to bottom")))
    i.frame("For things nearer by, the light meets farther behind the lens. To **focus**, a camera moves its lens. Your eye squeezes its lens fatter instead.", tx(u="focusing: move the lens or change its shape"))
    q3 = Ch("age", "After about 45, most people need reading glasses. What has changed?", ["The eye's lens has stiffened", "The eye has shrunk a little", "The eye sees less light"], "It can no longer get fat enough for close things. So a glass lens in front does part of the bending.", ["Its size hardly changes.", "Somewhat, but that isn't why near things blur."])
    g = Sc("glass", "Glasses fix the meeting point", "A nearsighted eye focuses in front of its screen; a hollow lens moves the focus back.")
    g.path("e", circ(230, 130, 62), "white", line=4); g.path("el", "M172 100Q188 130 172 160Q160 130 172 100Z", "sky"); g.path("a", "M14 112H172L262 130M14 148H172L262 130", "coral", line=3); g.ball("p", 262, 130, 5, "coral"); g.path("gl", "M100 84H128Q112 130 128 176H100Q116 130 100 84Z", "sky", o=0); g.path("b", "M14 116H114L172 106L292 130M14 144H114L172 154L292 130", "mint", line=3, o=0); g.ball("q", 292, 130, 5, "mint", o=0); g.text("t", 170, 232, "meets too early: far things blur", 15)
    g.frame("In a nearsighted eye, the light meets **before** the back of the eye, so distant things are smeared.")
    g.frame("A lens that's **thinner** in the middle spreads the light a little first. Now it meets right on the back. That's all glasses do.", mg(hide("a", "p"), show("gl", "b", "q"), tx(t="with glasses: sharp")))
    q4 = Ch("tele", "Why do astronomers want telescopes that are as **wide** as possible?", ["To gather more light and see finer detail", "To get closer to the stars in the night sky", "To keep the stars from moving out of view"], "Twice as wide gathers 4 times the light. The biggest use mirrors, which focus just as lenses do.", ["A few meters closer to something trillions of miles off.", "A motor does that."])
    rule = Z("rule", "A lens thick in the middle bends light to one point, the {{focus}}. A rounder lens has a {{shorter}} focal length. The picture is {{upside down}}.", ["prism", "longer", "in color"], "Cameras, eyes and telescopes all run on it.")
    back = Ch("answer", "Where does the heat in the burning dot come from?", ["All the light on the lens, put in one spot", "Warmth stored in the glass from the sun", "The air under it, squeezed until it is hot"], "The leaf gets the light meant for the whole glass.", ["The glass stays cool.", "Nothing squeezes the air."], label="Back to the leaf", review=False)
    L(C, "lens", "How does a piece of glass start a fire?", 9, "🔍", "say how a lens makes a point and a picture, and how glasses fix an eye.",
      [p, f, q1, q2, i, q3, g, q4, rule, back],
      [Ch("p1", "Cover half of a camera's lens with your hand. The picture is…", ["complete, but dimmer", "missing its left half", "missing its top half"], "Every part of the lens makes the whole picture.", ["Each point uses the entire lens.", "Same reason."]),
       TF("p2", "The picture on the back of your eye is upside down.", True, "Your brain has never known it any other way."),
       Ch("p3", "A nearsighted person's glasses are…", ["thinner in the middle", "thicker in the middle", "the same all across"], "They spread the light so it meets farther back.", ["Those are for farsighted people, and for reading.", "That would do nothing."]),
       N("p4", "A telescope 3 times as wide gathers how many times the light?", 9, "times", "3 × 3."),
       Ch("p5", "In bright light your pupil shrinks, and more of the scene looks sharp. Why?", ["Narrower beams smear less when out of focus", "Bright light makes the eye's lens stronger", "Less light leaves more room for the picture"], "It's why squinting helps, and why photographers use small openings for landscapes.", ["It's about the opening, not the lens.", "Light doesn't take up room."]),
       Ch("p6", "A solar oven's curved mirror cooks food because it…", ["gathers sunlight to one spot", "makes the sunlight last longer", "turns cold air into warm air"], "A mirror can focus too.", ["No.", "It heats the pot, not the air."])],
      ("focus", "What does a lens do to parallel light?", "A lens that's thicker in the middle bends it so it all meets at one point, the focus."),
      ("nearsighted", "What is wrong in a nearsighted eye?", "Light from far things meets before the back of the eye. Glasses thinner in the middle spread it so it meets on the back."))


def spectrum(C):
    p = Sc("wall", "Through the wall", "A Wi-Fi router's signal passes a wall that stops the light from a lamp.")
    p.rect("w", 160, 40, 22, 170, "sand", r=2); p.ground(212); p.bulb("l", 70, 80, r=14); p.path("lr", "M98 70H156M98 86H156", "amber", line=4); p.rect("r", 44, 170, 50, 16, "slate", r=4); p.path("an", "M52 170V146M86 170V146", "slate", line=3); p.path("wv", wave(104, 156, 172, 9, 26) , "mint", line=3); p.path("wv2", wave(186, 270, 172, 7, 26), "mint", line=3, o=0); p.rect("ph", 282, 150, 26, 46, "slate", r=5); p.text("t", 250, 90, "dark here", 15)
    p.frame("A lamp in the next room doesn't light yours. The wall stops it cold.")
    p.frame("The Wi-Fi from that room comes right through. Yet Wi-Fi and lamplight are **the same stuff**. How can that be?", show("wv2"))
    s = Sc("spec", "One family", "The electromagnetic spectrum from long radio waves to tiny gamma rays, with visible light a thin slice in the middle.")
    names = [("radio", "a football field"), ("microwave", "a finger"), ("infrared", "a cell"), ("visible", "a germ"), ("ultraviolet", "a virus"), ("X-ray", "an atom")]
    cols = ["slate", "deep", "coral", "amber", "lav", "sky"]
    for i, (n, z_) in enumerate(names): s.rect("b%d" % i, 20, 40 + 32 * i, 110, 26, cols[i], r=5); s.text("n%d" % i, 75, 58 + 32 * i, n, 14, "ink" if i > 1 else None); s.text("z%d" % i, 146, 58 + 32 * i, "as long as " + z_, 14, anchor="start")
    s.frame("Light is a wave of electric and magnetic pushes. It needs nothing to travel in, and always goes 300,000 km a second in space.")
    s.frame("The only difference is **wavelength**. Your eyes catch a sliver of it, waves half a thousandth of a millimeter long. All the rest is the same thing, unseen.")
    s.frame("Shorter waves shake faster, and each packet of them carries **more energy**. That's why X-rays and ultraviolet can damage your cells, and radio can't.")
    q1 = Or("order", "Put these in order, from the longest wave to the shortest.", ["Radio", "Infrared", "Visible light", "X-ray"], "And from the least energy per packet to the most.")
    w = Sc("why", "Why the wall is choosy", "Matter absorbs the wavelengths that match its own rhythms and lets others pass.")
    for i, (a_, b_, c_) in enumerate([("a brick wall", "stops light, passes Wi-Fi", "sand"), ("window glass", "passes light, stops heat rays", "sky"), ("your body", "stops light, passes X-rays", "coral"), ("metal", "stops nearly all of it", "slate")]): w.rect("r%d" % i, 20, 40 + 48 * i, 14, 34, c_, r=3); w.text("a%d" % i, 46, 54 + 48 * i, a_, 16, anchor="start"); w.text("b%d" % i, 46, 73 + 48 * i, b_, 14, "mint", anchor="start")
    w.frame("Whether a wave gets through depends on whether it can shake something in the material. Match, and it's soaked up. No match, and it passes.")
    w.frame("Light can shake the electrons in brick, so brick stops it. Wi-Fi's slow wiggle finds little to grab, so most slips by. Resonance again.")
    q2 = Ch("bars", "Your phone shows no bars in an elevator. Why?", ["Metal walls stop radio waves", "Concrete walls stop all sound", "Moving fast breaks up the waves"], "Loose electrons in metal move with the wave and throw it back. A box of metal is called a Faraday cage.", ["It isn't sound.", "You can call from a train."])
    q3 = N("wlen", "Radio goes 300 million meters a second. An FM station sends **{=f} million** waves a second. How many meters long is each one?", "=300/f", "meters", "300 ÷ {=f} = {=300/f}. An antenna works best at a half or a quarter of that.", vars={"f": [100, 75, 150]})
    m = Sc("micro", "Cooking with radio", "A microwave oven's waves twist water molecules in the food back and forth.")
    m.rect("b", 40, 50, 260, 150, "slate", r=10); m.rect("d", 54, 64, 180, 122, "ink", r=6); m.path("w", wave(62, 226, 90, 12, 54), "coral", line=4); m.path("bw", "M100 146H190Q186 178 145 178Q104 178 100 146Z", "sand"); m.dots("wt", [[120, 158], [145, 164], [168, 157]], 3, 5, "sky"); m.path("ho", "".join(circ(246 + 14 * a, 90 + 14 * b, 3) for a in range(3) for b in range(5)), "ink"); m.text("t", 170, 232, "holes too small for a 12 cm wave", 15)
    m.frame("A microwave oven is a radio in a metal box. Its waves are 12 cm long and flip 2.4 billion times a second. Water molecules twist along, and jostle themselves hot.")
    m.frame("The door's metal net has holes a few millimeters wide. Light gets out, so you can watch. The long waves **can't fit** through.")
    q4 = Ch("harm", "Which of these can damage your DNA?", ["Ultraviolet from the sun", "Radio from a phone tower", "Infrared from a warm stove"], "Each packet of UV has enough energy to break a chemical bond. Packets of radio have a millionth of that, however many there are.", ["Far too weak per packet. It can only warm you, a tiny bit.", "It can burn you by heating, but doesn't snap bonds."])
    rule = Z("rule", "Radio, light and X-rays are the same kind of wave with a different {{wavelength}}. Shorter waves carry {{more}} energy in each packet. {{Metal}} stops nearly all of them.", ["speed", "less", "Glass"], "All of them travel at the speed of light.")
    back = Ch("answer", "Why does Wi-Fi pass a wall that stops light?", ["Its longer waves find little to shake", "Its waves are much stronger than light", "Its waves go through cracks in the wall"], "Some is lost, which is why it's weaker two rooms away.", ["A router sends out less power than a night light.", "Light would too."], label="Back to the wall", review=False)
    L(C, "spectrum", "Why does Wi-Fi go through walls?", 9, "📡", "place radio, light and X-rays in one family, and say what gets through what.",
      [p, s, q1, w, q2, q3, m, q4, rule, back],
      [TF("p1", "Radio waves travel at the same speed as light.", True, "They are light, only longer."),
       Ch("p2", "Which has the shortest waves?", ["X-rays", "Microwaves", "Red light"], "About the size of an atom.", ["Centimeters.", "Much longer than X-rays."]),
       Ch("p3", "Why do you wrap a car key fob in foil to stop thieves copying its signal?", ["Metal blocks its radio waves", "Metal cools down its battery", "Metal makes its signal louder"], "A pocket-size Faraday cage.", ["No need.", "Quite the reverse."]),
       Ch("p4", "Sunglasses should block UV because it…", ["can harm your eyes unseen", "makes everything look blue", "heats up the frame of the glasses"], "Dark glasses without UV protection are worse than none, since your pupils open up.", ["You can't see it.", "Not noticeably."]),
       Ch("p5", "A thermal camera sees you in the dark because you glow in…", ["infrared", "ultraviolet", "microwaves only"], "Anything at body temperature does.", ["You'd need to be thousands of degrees.", "A bit there too, but mostly infrared."]),
       N("p6", "A walkie-talkie uses 150 million waves a second. How many meters long is each? Light covers 300 million meters a second.", 2, "meters", "300 ÷ 150.")],
      ("em", "What do radio, light and X-rays have in common?", "They're all the same electromagnetic wave at the speed of light. Only the wavelength differs."),
      ("uv", "Why can UV damage DNA but radio can't?", "Shorter waves carry more energy in each packet. A UV packet can break a chemical bond; a radio packet is about a million times too weak."))


def cancel(C):
    p = Sc("plane", "Silence at 30,000 feet", "A passenger with headphones in a roaring plane.")
    p.path("r", wave(20, 130, 120, 26, 44), "coral", line=4); p.path("h", circ(220, 110, 44), "sand"); p.path("b", arc(220, 110, 56, -80, 80), "slate", line=8); p.rect("e", 160, 90, 22, 44, "slate", r=9); p.rect("e2", 258, 90, 22, 44, "slate", r=9); p.path("sh", rr(166, 160, 108, 60, 24), "leaf"); p.text("t", 74, 180, "engine roar", 15, "coral")
    p.frame("A jet cabin roars. You press a button on your headphones, and the roar melts away.")
    p.frame("The trick isn't thick padding. The headphones are making **more** sound. How can sound plus sound make silence?", tx(t="roar + ? = quiet"))
    a = Sc("add", "Waves add up", "Two waves in step add to a bigger wave; two exactly out of step cancel to nothing.")
    a.path("a", wave(30, 310, 60, 20, 93), "sky", line=4); a.path("b", wave(30, 310, 120, 20, 93), "mint", line=4); a.path("b2", wave(30, 310, 120, 20, 93, .5), "mint", line=4, o=0); a.path("s", wave(30, 310, 190, 34, 93), "amber", line=5); a.path("s2", "M30 190H310", "amber", line=5, o=0); a.text("t", 170, 250, "in step: twice as big", 15, "amber"); a.text("p", 14, 96, "+", 18); a.text("e", 14, 160, "=", 18)
    a.frame("When two waves meet, their pushes simply **add**. In step, crest on crest, they make a wave twice as tall.")
    a.frame("Now shift one by half a wave, so that crests meet **dips**. One pushes while the other pulls. The sum is **nothing**.", mg(hide("b", "s"), show("b2", "s2"), tx(t="out of step: gone")))
    a.frame("This is **interference**. It happens to sound, water, radio and light. The energy isn't destroyed; it goes elsewhere, or is never let out.")
    q1 = N("sum", "Two equal waves, each **{=h} cm** high, meet exactly in step. How high is the sum, in cm?", "=2*h", "cm", "{=h} + {=h}.", vars={"h": [3, 5, 8]})
    q2 = N("diff", "A wave **{=h} cm** high meets one of **{=k} cm**, exactly out of step. How high is what's left, in cm?", "=h-k", "cm", "{=h} − {=k} = {=h-k}. They cancel fully only when equal.", vars={"h": [7, 9, 10], "k": [2, 4, 6]})
    h = Sc("head", "Listen, flip, play", "A headphone's microphone hears the noise, a chip flips it, and the speaker plays the flipped wave.")
    for i, (t_, c_) in enumerate([("a tiny mic hears the roar", "coral"), ("a chip flips it upside down", "lav"), ("the speaker plays the flip", "mint"), ("in your ear: near silence", "amber")]): h.chip("c%d" % i, 50, 30 + 54 * i, 240, 36, t_, c_, 15, o=0 if i else None)
    h.path("ar", "".join("M170 {}v12m0 0l-5 -6m5 6l5 -6".format(68 + 54 * i) for i in range(3)), "white", line=2.5, o=0)
    h.frame("A microphone on the outside hears the roar an instant before you do.", show("c0", "c0t"))
    h.frame("A chip works out the **upside-down** wave, and the speaker plays it just as the roar arrives. All in less than a thousandth of a second.", show("ar", "c1", "c1t", "c2", "c2t", "c3", "c3t"))
    q3 = Ch("steady", "Noise-canceling headphones wipe out engine hum but not a baby's cry. Why?", ["Low steady waves are easier to match in time", "High waves are too strong for a small speaker", "The chip is told to let all of the voices past"], "A high wave is so short that being a hair late ruins the match. Padding handles those instead.", ["It isn't strength.", "Some have such a mode, but the limit is timing."])
    f = Sc("film", "Colors on a bubble", "Light reflects from the front and back of a thin film; for some colors the two reflections cancel.")
    f.rect("f", 30, 130, 280, 40, "sky", r=0, o=.5); f.path("i", "M60 40L130 130", "white", line=4); f.path("r1", "M130 130L200 40", "coral", line=4); f.path("r2", "M130 130L150 170L170 130L240 40", "mint", line=4); f.text("t", 170, 204, "a soap film, 100 times thinner than a hair", 15); f.text("u", 170, 234, "", 15, "amber")
    f.frame("Light does it too. Some bounces off the front of a soap film and some off the back, and the two meet again.")
    f.frame("Depending on the film's thickness, some **colors** cancel and others grow. That's the shimmer on bubbles and oil puddles.", tx(u="some colors cancel, some grow"))
    f.frame("Glasses and camera lenses wear a film of exactly the right thickness, so that reflections **cancel**. What doesn't bounce goes through.", tx(u="no reflection, clearer view"))
    q4 = Ch("dead", "Two loudspeakers play the same steady tone. As you walk across the room, it gets louder and softer. Why?", ["In some spots the two waves are out of step", "In some spots the air is a little bit thicker", "In some spots your ears get tired of the tone"], "Walk on and you're back in step. Builders of concert halls fight these dead spots.", ["The air is even.", "It would fade steadily, not come and go."])
    rule = Z("rule", "When waves meet, they {{add}}. In step they grow, and exactly out of step they {{cancel}}. This is {{interference}}.", ["stop", "break", "friction"], "Noise canceling plays the roar upside down.")
    back = Ch("answer", "How do the headphones make quiet?", ["They play the roar's exact opposite", "They play music that hides the roar", "They pump the air out of your ears"], "Push meets pull, and your eardrum stays still.", ["It works with no music at all.", "That would hurt."], label="Back to the cabin", review=False)
    L(C, "cancel", "How can adding sound make silence?", 8, "🎧", "add waves in and out of step, and spot where interference is used.",
      [p, a, q1, q2, h, q3, f, q4, rule, back],
      [Ch("p1", "Two equal waves meet crest on dip. You get…", ["nothing", "a wave twice as tall", "two separate waves"], "They cancel.", ["That's crest on crest.", "Where they overlap, they add."]),
       TF("p2", "Two lights shining on the same wall can cancel and leave it dark, using ordinary lamps.", False, "Ordinary light is a jumble that never stays in step. A laser split in two can do it."),
       Ch("p3", "Stealth planes wear a coating that…", ["makes radar echoes cancel or fade", "makes the plane fly a bit quieter", "makes the plane hard to see by day"], "Reflections from the front and back of the layer cancel.", ["Not its job.", "That's just paint."]),
       Ch("p4", "Camera lenses often look purple or green because…", ["their coating cancels only the middle colors", "their glass is made from a colored kind of sand", "their coating is there to look nice in the shop"], "What little still bounces is the leftover color.", ["The glass is clear.", "It has a real job."]),
       N("p5", "Waves of 6 cm and 6 cm meet exactly out of step. How many cm are left?", 0, "cm", "6 − 6."),
       Ch("p6", "One speaker of a stereo is wired backward. The bass sounds…", ["thin and weak", "deep and loud", "just the same"], "One pushes while the other pulls, and long waves cancel best.", ["The opposite.", "You'd hear it at once."])],
      ("interference", "What is interference?", "When waves meet, they add. In step they make a bigger wave; exactly out of step they cancel."),
      ("anc", "How does noise canceling work?", "A mic hears the noise, a chip flips the wave, and the speaker plays the flipped copy so the two cancel."))


def waves_mix(C):
    p = Sc("hall", "A hall for music", "A concert hall in cross section with a stage, sloped seats and a ceiling.")
    p.path("h", "M20 210V70L170 40L320 90V210Z", "slate", o=.5); p.ground(212); p.rect("st", 26, 180, 80, 30, "sand", r=3); p.man("m", 66, 158, "coral"); p.path("se", "M130 210L310 150V210Z", "sand"); p.path("r1", "M70 140L170 172", "mint", line=3); p.path("r2", "M70 134L150 46L210 162", "amber", line=3, o=0); p.text("t", 170, 244, "stage on the left, seats on the right", 14)
    p.frame("You're designing a small concert hall. Every seat should hear well, and nothing should rattle.")
    steps = [p, N("m1", "The back row is 34 meters from the stage. Sound goes 340 m/s. How many **thousandths** of a second does it take?", 100, "ms", "34 ÷ 340 is a tenth of a second.", review=False),
             Ch("m2", "Sound also bounces off the ceiling. If it arrives much later than the direct sound, people hear…", ["an echo", "a higher note", "a louder bass"], "Within about 50 thousandths of a second it just sounds fuller. Later, it's a separate echo.", ["The pitch stays.", "Not especially."], pic=pic("hall", 0, {"r2": {"o": 1}})),
             Ch("m3", "In a few seats, one organ note almost vanishes. What's the likely reason?", ["Reflections cancel it there", "Those seats are far too soft", "The organ leaks air on that note"], "Interference. Bumpy walls scatter the sound and break up the dead spots.", ["Seats soak up all notes a bit.", "Then it would be weak everywhere."]),
             N("m4", "A chandelier swings once every 2 seconds. A fan pushes on it 30 times a minute. How many pushes come per swing?", 1, "push", "30 a minute is one every 2 seconds: exactly in time. Resonance! Move the fan.", review=False),
             Ch("m5", "The balcony bounces when the crowd claps in time. What's the best cure?", ["Add dampers to soak up the bounce", "Add more seats to make it heavier", "Add a loud drum to cover the noise"], "Dampers turn the bouncing into heat.", ["It may land right on another beat.", "The balcony would still bounce."]),
             Ch("m6", "Wireless microphones cut out behind the steel stage tower. Why?", ["Metal blocks radio waves", "Music drowns the radio", "Steel is too cold for them"], "Radio passes brick and wood, but not metal.", ["Radio isn't sound.", "Temperature doesn't matter."]),
             N("m7", "A flute's lowest note is 262 hertz. What's the note two octaves up, in hertz?", 1048, "hertz", "Double, and double again.", [(524, "That's one octave.")])]
    L(C, "waves-mix", "Can you design a concert hall?", 8, "🎼", "A mixed review. After this you can use sound, resonance, interference and radio on one building.", steps,
      [N("p1", "Thunder follows the flash by 15 seconds. How many miles?", 3, "miles", "15 ÷ 5."),
       Ch("p2", "A car horn sounds lower than it should. The car is…", ["driving away", "coming closer", "parked beside you"], "Stretched waves.", ["Then it would be higher.", "Then it'd be normal."]),
       Ch("p3", "Light enters water at a slant and…", ["slows and turns", "speeds up and turns", "keeps straight on"], "One side slows first.", ["That's on the way out.", "Only if it's square to the surface."]),
       TF("p4", "X-rays are a kind of light.", True, "With waves the size of an atom."),
       N("p5", "A guitar string of 200 hertz is pressed at the middle. What does it play, in hertz?", 400, "hertz", "Half the length, twice the frequency."),
       Ch("p6", "A rounder lens brings light together…", ["closer to the lens", "farther from the lens", "nowhere at all"], "A short focal length.", ["That's for a flatter one.", "It bends light more strongly."])],
      ("speed-sound", "How fast is sound in air?", "About 340 meters a second, or a mile in 5 seconds."))


def build(C):
    C.unit("waves", "Waves and light", "Sound, music, light and radio, and what happens when waves meet.")
    for f in (resonance, thunder, strings, doppler, fiber, lens, spectrum, cancel, waves_mix): f(C)
