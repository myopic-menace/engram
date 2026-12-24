"""Home repair, unit 1: Walls."""
from kit import *


def build(c):
    c.unit("walls", "Walls", "Nail holes, doorknob holes, stains, and what a wall can really hold.")

    # ---------------------------------------------------------------- 1
    ghost = S("ghost", "You filled the hole and painted it. Why can you still see it?", "A painted wall. A filled nail hole shows as a dull patch.",
        [rect("w", 20, 20, 300, 200, 'sky'), hole("h", circ(5), 170, 120), rectc("sp", 170, 120, 46, 30, 'lav', 14, o=0), rectc("du", 170, 120, 54, 38, 'deep', 18, o=0), t("l", 170, 246, "A nail hole")],
        F("You take down a picture. You fill the nail hole, sand it and paint over it with the same paint."),
        F("When the light comes from the side, a dull spot still shows. Painters call it **flashing**. The color is right, so what's wrong?", {"h": {"o": 0}, "du": {"o": .5}, "l": {"text": "A dull spot"}}))
    def sec(): return [rect("a", -10, 120, 160, 70, 'white', 4), rect("b", 190, 120, 160, 70, 'white', 4), rect("pa", -10, 110, 156, 11, 'sky', 3), rect("pb", 194, 110, 156, 11, 'sky', 3)]
    fill = S("fill", "Filling a small hole", "A cut through the wall. Filler goes into the hole, shrinks, and is sanded flat.",
        [sec(), poly("r1", [(140, 112), (150, 98), (156, 104), (150, 122)], 'white'), poly("r2", [(200, 112), (190, 98), (184, 104), (190, 122)], 'white'),
         path("f1", "M150 190V108Q170 92 190 108V190Z", 'lav', o=0), path("f2", "M150 190V110Q170 120 190 110V190Z", 'lav', o=0), path("f3", "M150 190V110H190V190Z", 'lav', o=0),
         t("t1", 60, 160, "Drywall", 'ink'), t("t2", 60, 98, "Paint", 'sky'), t("t3", 170, 84, "Raised edge", 'amber'), t("t4", 170, 222, "Filler", 'lav', o=0)],
        F("Pulling a nail leaves a raised edge around the hole. Scrape or press it flat first, or it will always show."),
        F("Press **spackle** in with a putty knife and leave it a little proud, which means slightly higher than the wall.", mix(off("r1", "r2", "t3"), on("f1", "t4")), "What is spackle?", "A soft paste that dries hard, made for small holes. For anything under about half an inch it's all you need."),
        F("It shrinks as it dries. If you had filled it level, you'd now have a dent.", {"f1": {"o": 0}, "f2": {"o": 1}, "t4": {"text": "Filled level, it dries low"}}),
        F("Filled proud, it dries high. A few light strokes with fine sandpaper bring it down flush. **House from before 1978?** Test the paint for lead before you sand. Lesson 4 shows how.", {"f2": {"o": 0}, "f3": {"o": 1}, "t4": {"text": "Proud, then sanded flush"}}))
    soak = S("soak", "The thirsty patch", "A cut through a painted wall. Wet paint sits on the old paint but sinks into the filler.",
        [sec(), path("f", "M150 190V110H190V190Z", 'lav'), rect("np", -10, 96, 360, 13, 'sky', 5, o=0), flow("d1", 160, 112, [0, 58], 'sky', o=0), flow("d2", 180, 112, [0, 58], 'sky', o=0),
         rect("pr", 144, 100, 52, 9, 'mint', 4, o=0), t("t1", 60, 160, "Drywall", 'ink'), t("t2", 170, 80, "New paint", 'sky', o=0), t("t3", 170, 222, "Filler", 'lav')],
        F("Old paint is a sealed skin. Fresh filler is full of tiny holes, like a dry sponge."),
        F("Paint over both and the filler drinks the liquid out of the paint. What's left on top dries dull and thin.", mix(on("np", "d1", "d2", "t2"))),
        F("**Primer** goes on first. It soaks in, dries and seals the filler, so the paint dries the same everywhere.", mix(off("np", "d1", "d2", "t2"), on("pr"), {"t2": {"o": 1, "text": "Primer"}}), "Is paint-and-primer in one enough?", "For one or two nail holes it often gets by with two coats. For anything bigger, a separate primer is the sure way."))
    c.lesson("nail-holes", "Why the patch shows through the paint", 7, "🔨", "After this you can fill a nail hole so that it disappears.", [ghost, fill,
        C("proud", "Why leave the filler a little higher than the wall?", ["It shrinks as it dries", "It sticks better when thick", "It dries faster that way"], "You can sand a bump flat. A dent needs a second fill.",
          pic=("fill", 0, off("r1", "r2", "t3")), shows={1: (on("f1"), "Extra height doesn't help it grip. It grips the sides of the hole."), 2: (on("f1"), "Thicker filler dries **slower**.")}, after=mix(on("f3", "t4"), {"t4": {"text": "Room to shrink, then sand"}})),
        soak,
        C("dull", "What makes the patch look dull?", ["The filler soaked up the paint", "The filler is a darker color", "The paint is too old"], "The filler drinks the paint's liquid, so the shine is lost there.", ["White filler or gray, the paint covers the color. It's the shine that differs.", "Old paint can change shade, but this happens with fresh paint too."], pic=("soak", 1)),
        Z("rule", "Fill it {{proud}}, sand it {{flush}}, then seal it with {{primer}} before you paint.", ["low", "caulk"], "Proud, flush, primer, paint. Skip one and the patch shows."),
        O("steps", "Put the job in order.", ["Scrape the raised edge flat", "Press in the spackle", "Let it dry", "Sand it flush", "Prime", "Paint"], "Sanding comes before primer, because sanding would take the seal off again."),
        back(C("answer", "The spot shows only when light comes from the side. What do you do now?", ["Prime the spot, then paint again", "Add more filler", "Buy a darker paint"], "The shape is fine and the color is right. It only needs a seal under the paint.", ["The surface is already flat. It's how the paint dried that differs.", "The color already matches. Darker paint would make it stand out."], review=False)),
        P(C("roller", "A wall was painted with a roller. You touch up a spot with a brush, and it shows. Why?", ["A brush leaves a different texture", "Brushes hold less color", "The wall was still wet"], "Rollers leave a fine bumpy surface. Touch up with a small roller to match it.", ["The paint has the same color either way.", "It would show on a dry wall too."])),
        P(C("dent", "After drying, your filled hole is a shallow dent. What's best?", ["Add a second thin layer", "Sand the wall around it down", "Hide it with thick paint"], "It shrank. One more thin layer, left proud, fixes it.", ["That makes a wider dent.", "Paint follows the shape under it."])),
        P(C("wood", "Bare wood gets primed before painting for the same reason. Which one?", ["It soaks up paint unevenly", "It's too smooth for paint", "It's usually too wet"], "Bare wood is thirsty too, and some parts more than others."), True),
        P(TF("same-day", "You can usually sand spackle as soon as it feels dry on top.", False, "The middle dries last. Sand too early and it tears out. Many spackles change color when they're ready.")),
        P(C("glossy", "Which finish hides a patch best?", ["Flat", "Satin", "High gloss"], "Shiny paint reflects every small bump. That's why most ceilings are flat.", ["Satin has some shine, so it shows more than flat.", "Gloss shows everything."])),
        P(C("toothpaste", "Someone fills nail holes with toothpaste. What goes wrong?", ["It shrinks and never hardens properly", "It makes the paint shinier", "It dissolves the drywall"], "It works for a quick look, not for years. Spackle costs a few dollars and lasts.")),
    ], [("spackle-proud", "Why do you leave spackle slightly higher than the wall?", "It **shrinks** as it dries. A bump can be sanded flat, a dent has to be refilled."),
        ("flashing", "A painted patch looks dull next to the rest of the wall. What was skipped?", "**Primer.** Bare filler soaks up the paint unless it's sealed first.")])

    # ---------------------------------------------------------------- 2
    def studs(o=1): return [rect("w", 10, 20, 320, 180, 'white', 6)] + [rectc("s%d" % n, x, 110, 16, 180, 'sand', 3, o=o) for n, x in enumerate((42, 127, 212, 297))]
    heavy = S("blank", "You want to hang something heavy. Where?", "A blank wall. Behind it stand vertical wood posts.",
        [studs(0), t("q", 170, 116, "A blank wall", 'ink')],
        F("Drywall is chalky plaster between two sheets of paper. It's about half an inch thick, and heavy things pull right out of it."),
        F("Behind it stand vertical wood posts called **studs**. A screw into a stud holds. So how do you find one through the paint?", mix(on("s0", "s1", "s2", "s3"), off("q"), {"w": {"o": .3}})))
    space = S("space", "Studs keep a rhythm", "Studs evenly spaced, 16 inches from the middle of one to the middle of the next.",
        [studs(), arrow("a1", 84, 224, [-38, 0], 'mint'), arrow("a2", 85, 224, [38, 0], 'mint'), t("m", 84, 248, "16 in", 'mint'), line("tk", "M42 206V236M127 206V236", 'mint', 2),
         ball("h1", 212, 60, 5, 'slate', o=0), ball("h2", 212, 104, 5, 'slate', o=0), ball("h3", 212, 148, 5, 'slate', o=0), rectc("mg", 212, 104, 24, 24, 'amber', 6, o=0), t("mt", 226, 88, "Magnet", 'amber', anchor='start', o=0),
         ],
        F("In most American houses, studs stand **16 inches** apart, measured from the middle of one to the middle of the next.", {"w": {"o": .3}}, "Always?", "Not always. Some walls use 24 inches, and there are extra studs beside doors, windows and corners. The rhythm tells you where to look, and then you check."),
        F("The drywall is screwed to the studs. A strong magnet slid slowly over the wall sticks where a screw is.", {"w": {"o": .3}, **on("h1", "h2", "h3", "mg", "mt")}),
        F("Check above and below. Screws in a vertical line mean a stud. Now count 16 inches to either side for the next ones.", {"mg": {"y": 148}, "mt": {"y": 130}}))
    danger = S("behind", "What else is behind there", "A wall with a cable running straight up from an outlet, and a pipe above a sink.",
        [rect("w", 10, 20, 320, 200, 'white', 6, o=.35), line("cb", "M90 150V20", 'coral', 6, o=0), outlet("o", 90, 176), line("pp", "M250 128V20", 'sky', 12, o=0), rect("sk", 206, 128, 88, 30, 'slate', 12), t("sl", 250, 176, "Sink"), t("c", 118, 60, "Cable", 'coral', anchor='start', o=0), t("p", 238, 60, "Pipe", 'sky', anchor='end', o=0)],
        F("Cables usually run straight up or down from outlets and switches. Pipes run behind sinks, tubs and toilets.", on("cb", "pp", "c", "p")),
        F("So **don't drill straight above or below an outlet or switch**. Use a short screw, and stop if the bit suddenly meets metal.", None, "Why metal?", "Builders nail steel plates over studs where a cable or pipe passes close to the surface. If the bit skates on metal, that plate may be protecting something."))
    c.lesson("find-stud", "Find the stud behind the paint", 7, "🧲", "After this you can find a stud with a magnet and a tape measure, and know where not to drill.", [heavy, space,
        C("what-magnet", "What does the magnet actually find?", ["The screws in the stud", "The wood itself", "The cables in the wall"], "Magnets ignore wood. They find the steel screws that hold the drywall to it.", ["Wood isn't magnetic.", "Copper cable isn't magnetic either."], pic=("space", 0, {"w": {"o": 1}, "a1": {"o": 0}, "a2": {"o": 0}, "m": {"o": 0}, "tk": {"o": 0}}), after=mix(on("h1", "h2", "h3", "mg"), {"w": {"o": .3}})),
        N("next", "You find a stud **{=a} inches** from the corner. The studs are 16 inches apart. How far from the corner is the next one?", "=a+16", "inches", "{=a} + 16 = {=a+16} inches.", {"a": [14, 20, 30, 34]}, [("=a+24", "That's 24-inch spacing. This wall uses 16.")]),
        danger,
        C("drill-where", "You want to hang a shelf right above an outlet. What's the risk?", ["Hitting the cable that feeds it", "Making the outlet too hot", "Weakening the outlet box"], "The cable very often runs straight up from the box. Move the hole sideways to another stud.", ["A shelf above doesn't heat it.", "The screws don't touch the box. They could touch the cable."], pic=("behind", 0, off("cb", "pp", "c", "p")), after=on("cb", "c")),
        Z("rule", "Studs are usually {{16}} inches apart, center to center. Find one with a {{magnet}}, and never drill in line with an {{outlet}}.", ["12", "level"], "Find, count, check, and stay clear of the cable's path."),
        back(O("steps", "You're about to hang something heavy. Put the steps in order.", ["Slide a magnet until it sticks", "Check for more screws above and below", "Mark the middle of the stud", "Drill a thin test hole", "Drive the screw"], "The thin test hole proves it. Wood dust and steady resistance mean stud. If the bit pops through into nothing, you missed.")),
        P(C("pops", "Your test bit goes in half an inch, then suddenly pops through. What did you hit?", ["The empty space between studs", "The middle of a stud", "A steel plate"], "In a stud the bit keeps biting into wood. Fill the small hole and try an inch to the side.", ["Wood would keep resisting.", "Metal would stop it, not let it through."])),
        P(C("knock", "You knock along the wall. Where does it sound dull instead of hollow?", ["Over a stud", "Between the studs", "Near the floor only"], "Solid wood behind the drywall deadens the knock. It's a rough check, so confirm with a magnet."), True),
        P(N("third", "Studs are 16 inches apart. You find one. How many inches along is the **third** stud, counting the first as one?", 32, "inches", "First to second is 16, second to third is 16 more. That's 32.", None, [(48, "That's the fourth stud. From the first to the third there are two gaps.")])),
        P(C("tv-width", "A TV mount is 32 inches wide. Why is that a handy size?", ["Both ends can meet a stud", "It matches most TV screens", "It leaves room for cables"], "Two gaps of 16 inches make 32, so both ends land on wood.")),
        P(C("skates", "Your drill bit hits something hard and shiny a half inch in. What do you do?", ["Stop and move the hole", "Push harder", "Switch to a metal bit"], "That's probably a plate protecting a cable or pipe.", ["The plate is there to stop you.", "Cutting the plate opens the way to whatever it protects."])),
        P(TF("window", "Next to a window you can expect extra studs.", True, "The wall needs more support around openings, so the framing is doubled there.")),
    ], [("stud-spacing", "How far apart are wall studs in most American houses?", "**16 inches**, measured center to center. Some walls use 24."),
        ("no-drill-zone", "Where in a wall are cables most likely to run?", "Straight up or down from **outlets and switches**. Don't drill there.")])

    # ---------------------------------------------------------------- 3
    knob = S("knob", "The doorknob went through the wall", "A wall with a round hole the size of a doorknob.",
        [rect("w", 20, 16, 300, 200, 'white', 6), hole("h", sp([(150, 92), (172, 84), (196, 96), (200, 120), (184, 140), (160, 138), (144, 118)])), t("l", 170, 244, "3 inches across")],
        F("Spackle alone won't do it. It would fall through into the empty space behind."),
        F("A hole needs something to hold the filler. What you use depends on the **size**.", {"l": {"text": "What can hold the filler?"}}))
    sizes = S("sizes", "Three sizes, three repairs", "Three holes: a small one filled, a middle one covered with mesh, a big one cut square with a new piece.",
        [rect("w", 6, 40, 328, 120, 'white', 6), hole("a", circ(5), 50, 100), hole("b", sp([(136, 78), (166, 72), (186, 92), (180, 124), (152, 130), (132, 108)])), hole("c", box(226, 62, 92, 76, 4)),
         rectc("af", 50, 100, 18, 18, 'lav', 9, o=0), rectc("bm", 160, 101, 80, 80, 'slate', 4, o=0), line("bg", "".join("M%d 63V139M122 %dH198" % (x, x - 59) for x in range(130, 197, 11)), 'white', 1.5, o=0), rect("cp", 229, 65, 86, 70, 'white', 3, o=0),
         t("l1", 50, 188, "Under", None, 14), t("l1b", 50, 206, "half an inch", None, 14), t("l2", 160, 188, "Up to about", None, 14), t("l2b", 160, 206, "6 inches", None, 14), t("l3", 272, 188, "Bigger", None, 14)],
        F("Under about half an inch: spackle, as you know.", on("af")),
        F("From there up to about 6 inches: a **self-adhesive mesh patch**. It sticks over the hole and holds the filler like a net.", on("bm", "bg")),
        F("Bigger than that, the mesh would flex and crack. You cut the hole square and screw in a **new piece of drywall**.", on("cp")))
    newp = S("piece", "Putting in a new piece", "Seen from the front: a square hole, two wood strips behind it, and a new piece screwed on.",
        [rect("w", 10, 16, 320, 196, 'white', 6), hole("h", box(110, 54, 120, 110, 3)),
         rect("s1", 116, 40, 22, 138, 'sand', 3, o=0), rect("s2", 202, 40, 22, 138, 'sand', 3, o=0), rect("np", 113, 57, 114, 104, 'white', 2, o=0),
         dots("sc", 0, [0, 0, 1, 1], 'slate', 4, 8, at=[[127, 47], [213, 47], [127, 171], [213, 171], [127, 70], [213, 70], [127, 148], [213, 148]]), line("tp", "M110 54H230V164H110Z", 'lav', 13, o=0), t("l", 170, 242, "Cut it square")],
        F("Look inside first with a flashlight, for cables and pipes. In a house from before 1978, test for lead and asbestos before you cut. Then cut the ragged hole into a neat square with a drywall saw, in short strokes."),
        F("Slip two strips of wood inside, a little longer than the hole. Hold each one and screw through the wall into it.", mix(on("s1", "s2"), {"sc": {"n": 4}, "l": {"text": "Wood strips behind"}})),
        F("Cut a new piece slightly smaller than the hole and screw it to the strips.", {"np": {"o": 1}, "sc": {"n": 8}, "l": {"text": "New piece"}}),
        F("Cover the seams with **joint tape** and joint compound. Without tape, a crack opens along the seam.", {"tp": {"o": 1}, "l": {"text": "Tape on every seam"}}, "Why does it crack?", "The wall moves a little with heat, damp and slamming doors. Compound is brittle. The tape bridges the seam and takes the pull."))
    c.lesson("doorknob-hole", "A doorknob went through the wall", 8, "🚪", "After this you can pick the right repair for any hole and patch it.", [knob, sizes,
        M("which", "Match the hole to the repair.", [("Nail hole", "Spackle"), ("Doorknob hole, 3 inches", "Mesh patch"), ("Shoulder-sized hole", "New piece of drywall")], "The bigger the hole, the more support the filler needs."),
        C("why-not-mesh", "Why not use mesh on a 12-inch hole?", ["It would flex and crack", "It won't stick to paint", "It's too expensive"], "Mesh is a net, not a wall. Lean on it and the middle gives.", ["It sticks to clean paint just fine.", "It's cheap. The trouble is strength."], pic=("sizes", 0, off("af")), after=on("cp")),
        newp,
        C("strips", "What do the wood strips do?", ["Give the new piece something to screw into", "Keep sound from passing through", "Stop damp from getting in"], "There may be no stud behind the hole, so you make your own support.", ["They're too small for that.", "Damp isn't the problem here."], pic=("piece", 0), after=on("s1", "s2")),
        O("order", "Put a big repair in order.", ["Check inside for cables and pipes", "Cut the hole square", "Screw in wood strips", "Screw on the new piece", "Tape the seams", "Coat, sand, prime, paint"], "Checking comes first. The saw can't tell a cable from drywall."),
        Z("rule", "Small holes get spackle, middle ones a {{mesh patch}}, and big ones a new piece of {{drywall}}. Seams always get {{tape}}.", ["glue", "wallpaper"], "Tape is what keeps a repaired seam from cracking."),
        back(C("answer", "So what does the 3-inch doorknob hole need?", ["A mesh patch and joint compound", "Spackle packed in deep", "A new sheet of drywall"], "Three inches is in the middle range. Then put a door stop on the wall, or it happens again.", ["There's nothing behind the hole to hold it.", "That works, but it's far more work than a hole this size needs."], review=False)),
        P(C("crack", "A year later a straight crack appears along the edge of a patch. What was probably left out?", ["Tape", "Primer", "A second coat of paint"], "Straight cracks along a seam mean the seam wasn't bridged.", ["Without primer you'd see a dull spot, not a crack.", "Paint is too thin to hold a seam together."]), True),
        P(C("first-look", "Before sawing into a wall, what do you do first?", ["Look inside with a flashlight", "Wet the drywall", "Turn on the lights in the room"], "The hole is already there, so use it to look for cables and pipes.")),
        P(C("bathroom", "A towel bar tore out and left two 1-inch holes. Which repair?", ["Mesh patch", "New piece of drywall", "Paint alone"], "Over half an inch, under 6 inches. Then mount the bar somewhere solid.", ["Far more work than two 1-inch holes need.", "Paint can't fill a hole."])),
        P(TF("bigger", "Cutting a ragged hole into a larger square makes the repair easier.", True, "A square is easy to match with a new piece, and straight edges tape well.")),
        P(C("trailer", "Why is the strip of wood longer than the hole?", ["It needs to grip the wall on both sides", "It has to reach the floor", "It keeps the hole square"], "The ends are screwed to solid drywall above and below the hole.")),
        P(C("door-stop", "What stops the doorknob from doing it again?", ["A door stop", "A thicker patch", "Glossier paint"], "Stop the door before the knob reaches the wall.")),
    ], [("patch-size", "Up to what size can a stick-on mesh patch cover a hole?", "About **6 inches**. Bigger holes need a new piece of drywall."),
        ("seam-tape", "Why does a drywall seam need tape?", "Compound is brittle. Tape **bridges the seam**, so it doesn't crack when the wall moves.")])

    # ---------------------------------------------------------------- 4
    def flatwall(): return [rect("a", -10, 150, 180, 60, 'white', 2), rect("b", 173, 150, 180, 60, 'white', 2), t("dl", 60, 186, "Drywall", 'ink')]
    lump = S("lump", "One thick coat, one day saved. Or not?", "A cut through a wall with a thick lump of compound over a seam. It cracks.",
        [flatwall(), path("m", "M110 150Q170 96 230 150Z", 'lav'), line("ck", "M168 126L172 134L166 142M190 134L184 144M146 136L152 146", 'ink', 3, o=0), t("l", 170, 60, "One thick coat")],
        F("You've patched the wall. Now the seams get covered with **joint compound**, a smooth paste people call mud. Why not do it in one thick coat?"),
        F("The next day it's full of cracks, and it's still soft inside.", {"ck": {"o": 1}, "m": {"s": 1}, "l": {"text": "Cracked by morning"}}))
    water = S("mudwater", "Mud is wet stone powder", "Compound full of water drops. The drops leave and the compound shrinks.",
        [flatwall(), path("m", "M80 0Q0 -62 -80 0Z", 'lav', 170, 150), dots("d", 14, [120, 122, 100, 24], 'sky', 4, 14), flow("u", 170, 112, [0, -60], 'sky', o=0), line("ck", "M158 130L166 138L160 146M184 128L178 140", 'ink', 3, o=0)],
        F("Compound is fine powder mixed with water. To harden, the water has to get out."),
        F("As the water leaves, the mud **shrinks**. The skin dries first while the middle is still wet, so a thick coat tears itself apart.", {"u": {"o": 1}, "d": {"n": 3}, "ck": {"o": 1}}, "Does all mud dry this way?", "The bucket kind does. A powder called setting compound hardens by a chemical reaction instead, so it shrinks less and is good for deep fills. It's much harder to sand."),
        F("Thin coats dry right through and shrink very little. Each one fills what the last one left.", {"u": {"o": 0}, "ck": {"o": 0}, "d": {"n": 0}, "m": {"s": .55}}))
    wide = S("wide", "Every coat wider than the last", "Three coats over a seam, each wider and thinner at the edges.",
        [flatwall(), path("c3", "M20 150Q170 122 320 150Z", 'sky', o=0), path("c2", "M62 150Q170 128 278 150Z", 'white', o=0), path("c1", "M112 150Q170 136 228 150Z", 'lav'),
         t("k1", 170, 118, "6-inch knife", 'lav'), t("k2", 170, 92, "10-inch knife", None, o=0), t("k3", 170, 66, "12-inch knife", 'sky', o=0), t("note", 170, 240, "Height exaggerated", 'slate', 13)],
        F("The first coat beds the tape. Use a knife about 6 inches wide and scrape it tight."),
        F("Let it dry. The second coat goes wider, with a knife of about 10 inches.", on("c2", "k2")),
        F("The third is wider still and very thin at the edges. That's called **feathering**. The bump is still there, but spread so wide that no eye can find it.", on("c3", "k3")))
    dust = S("dust", "Before you sand", "A sanding block making dust, and a year mark of 1978.",
        [rect("w", 10, 120, 320, 60, 'white', 3), rectc("bk", 120, 106, 70, 26, 'sand', 6), dots("ds", 0, [70, 20, 200, 74], 'white', 3, 26), t("y", 250, 226, "Before 1978?", 'amber', 17, o=0), t("h", 90, 226, "Damp sponge", 'mint', 17, o=0)],
        F("Sanding mud makes very fine dust. Wear a dust mask rated N95, or skip the dust and smooth the edges with a **damp sponge**.", {"ds": {"n": 26}}),
        F("Check the age of the house. Paint from **before 1978** can contain lead, and old joint compound from around then can contain asbestos. Test first, and don't dry-sand it.", mix(on("y", "h"), {"ds": {"n": 0}}), "How do I test?", "Paint: a certified lead inspector or a lab. Compound, plaster and textured ceilings: a lab tests a small sample for asbestos. Both dusts do their harm by being breathed in or swallowed, and lead is worst for young children."))
    c.lesson("mudding", "Three thin coats beat one thick one", 8, "🪣", "After this you can cover a seam so that it can't be seen, and sand it safely.", [lump, water,
        C("why-crack", "Why does a thick coat crack?", ["Its outside dries and shrinks first", "It's too heavy for the wall", "It soaks up water from the air"], "The skin shrinks over a middle that's still wet, and tears.", ["A coat of mud weighs very little.", "It's losing water, not gaining it."], pic=("mudwater", 0), after=mix(on("ck"), {"u": {"o": 1}, "d": {"n": 4}})),
        wide,
        C("why-wider", "Why is each coat wider?", ["To spread the bump until you can't see it", "To make the wall stronger", "To use up the mud"], "A bump one inch wide catches the light. The same bump spread over a foot doesn't.", ["The tape does the holding. Width is for the eye.", "Leftover mud keeps in a closed bucket."], pic=("wide", 0), after=on("c2", "c3", "k2", "k3")),
        O("coats", "Put the finish in order.", ["Tape in a tight first coat", "Let it dry", "Second coat, wider", "Let it dry", "Third coat, feathered thin", "Sand lightly"], "Dry in between, wider each time, sand at the end."),
        dust,
        C("old-house", "Your house was built in 1965. What do you do before sanding the wall?", ["Have the paint and compound tested", "Open a window and start", "Sand fast to get it over with"], "Both lead paint and asbestos compound were common then. The danger is in the dust.", ["An open window doesn't keep the dust out of the house.", "Faster sanding makes more dust."]),
        Z("rule", "Use thin coats, let each one {{dry}}, make each one {{wider}}, and test before sanding in a house from before {{1978}}.", ["narrower", "1998"], "Thin, dry, wider."),
        back(C("answer", "So does one thick coat save a day?", ["No, it cracks and has to be redone", "Yes, if you use a fan", "Yes, on small seams"], "Three thin coats over two or three days is the short way.", ["A fan dries the skin even faster, which makes the cracks worse.", "The size of the seam doesn't change how mud dries."], review=False)),
        P(C("lake", "A dried mud puddle has the same cracks. Why?", ["The top dried and shrank first", "The sun burned it", "Rain washed parts away"], "Same physics. The skin shrinks while the wet mud below doesn't."), True),
        P(C("light", "How do you check whether a seam is really smooth?", ["Shine a light along the wall", "Look at it straight on", "Paint it and see"], "Light from the side makes a shadow behind every bump.", ["Straight on, bumps cast no shadow.", "Then you'd have to sand through paint."])),
        P(C("deep", "You have a hole an inch deep to fill. Which mud is best?", ["Setting compound, mixed from powder", "Bucket mud in one go", "Several coats of paint"], "It hardens by a reaction, so it can be thicker without cracking.", ["That thick, it would shrink and crack.", "Paint has no body."])),
        P(C("mask", "Which mask helps against sanding dust?", ["An N95", "A cloth mask", "A scarf"], "An N95 is made to filter fine dust. Cloth lets most of it through.")),
        P(TF("edges", "The edges of a coat should be thicker than its middle.", False, "Feather the edges down to nothing. A thick edge leaves a ridge.")),
        P(C("sponge", "What's the point of a damp sponge instead of sandpaper?", ["No dust in the air", "It dries the mud faster", "It hardens the surface"], "The mud softens a little and wipes smooth.")),
    ], [("thin-coats", "Why is joint compound put on in thin coats?", "It **shrinks as the water leaves**. A thick coat dries on the outside first and cracks."),
        ("year-1978", "What should you test for before sanding walls in a house from before 1978?", "**Lead** in the paint, and asbestos in the old joint compound.")])

    # ---------------------------------------------------------------- 5
    def wallv(): return [rect("dw", 60, 10, 16, 220, 'white', 2), t("dl", 68, 252, "Wall", None, 14)]
    hold = S("tv", "Will it hold the TV?", "A wall seen from the side, with a heavy screen hanging from a bracket.",
        [wallv(), rect("br", 76, 88, 30, 12, 'slate', 3), rect("tv", 106, 40, 16, 116, 'deep', 5), arrow("g", 114, 164, [0, 44], 'coral'), t("gl", 134, 196, "40 pounds", 'coral', anchor='start')],
        F("The TV weighs 40 pounds. The package of wall anchors says 50 pounds each. Is that enough?"),
        F("That number is for a load hanging **flat against the wall**. A TV on an arm does something else.", {"br": {"x": 0}}))
    pry = S("pry", "A bracket is a pry bar", "A shelf bracket. The weight pushes down at the front and the top screw is pulled out of the wall.",
        [wallv(), rect("up", 76, 70, 12, 72, 'slate', 3), rect("arm", 76, 66, 150, 10, 'slate', 3), arrow("d", 214, 80, [0, 54], 'coral'), t("dt", 214, 158, "20 lb", 'coral'), arrow("pl", 92, 48, [52, 0], 'amber', o=0), t("pt", 154, 53, "Pull on the top screw", 'amber', 14, anchor='start', o=0),
         line("m1", "M82 186H214M82 180V192M214 180V192", 'mint', 2, o=0), t("m1t", 148, 210, "12 in out", 'mint', 14, o=0), line("m2", "M44 72V138M38 72H50M38 138H50", 'mint', 2, o=0), t("m2t", 24, 110, "6 in", 'mint', 14, o=0)],
        F("Push down on the front of a shelf and the bracket turns around its bottom edge. The **top screw is pulled straight out** of the wall.", on("pl", "pt")),
        F("How hard? Compare two distances. The weight sits 12 inches out. The bracket is 6 inches tall.", on("m1", "m1t", "m2", "m2t")),
        F("12 is twice 6, so the pull is twice the weight: 20 × 12 ÷ 6 = **40 pounds**. Farther out is worse. A taller bracket is better.", {"pt": {"text": "40 lb of pull"}}, "Where does that rule come from?", "It's a seesaw. Weight times its distance has to balance pull times its distance. The pivot is the bottom of the bracket."))
    anch = S("anchors", "What's holding on in there", "Three fixings in a wall seen from the side: a plastic plug, a toggle spread open behind the drywall, and a screw deep in a stud.",
        [rect("dw", 80, 6, 26, 240, 'white', 2), screw("s1", 122, 46, 50, rot=180), rectc("pl", 90, 46, 30, 16, 'lav', 6), screw("s2", 122, 126, 78, rot=180, o=0), rectc("tg", 68, 126, 12, 58, 'slate', 4, o=0), rect("st", 6, 186, 74, 50, 'sand', 3, o=0), screw("s3", 122, 210, 92, rot=180, o=0),
         t("l1", 146, 42, "Plastic anchor", None, 15, anchor='start'), t("l1b", 146, 60, "Pictures, towel hooks", 'slate', 13, anchor='start'), t("l2", 146, 122, "Toggle bolt", None, 15, anchor='start', o=0), t("l2b", 146, 140, "Shelves, curtain rods", 'slate', 13, anchor='start', o=0), t("l3", 146, 206, "Screw in a stud", None, 15, anchor='start', o=0), t("l3b", 146, 224, "TVs, cabinets, grab bars", 'slate', 13, anchor='start', o=0)],
        F("A plastic anchor swells and squeezes the chalky drywall around it. Fine for light things that hang flat."),
        F("A **toggle** opens behind the wall. To pull out, it would have to tear a wide piece of drywall with it.", on("s2", "tg", "l2", "l2b")),
        F("A screw in a stud bites into solid wood. For anything heavy, anything on an arm, and anything a person might grab, **use the studs**.", on("st", "s3", "l3", "l3b")))
    c.lesson("hold-tv", "Will the wall hold it?", 9, "📺", "After this you can choose between an anchor, a toggle and a stud, and work out the pull on a bracket.", [hold, pry,
        N("pull", "A shelf holds **{=w} pounds**, 12 inches out from the wall. Its bracket is 4 inches tall. How hard is the top screw pulled?", "=3*w", "pounds", "12 is 3 times 4, so the pull is 3 × {=w} = {=3*w} pounds.", {"w": [10, 20, 30]}, [("=w", "That's the weight. The bracket multiplies it, because the load sits farther out than the bracket is tall.")], pic=("pry", 0, off("dt"))),
        C("better", "Which change makes the pull on the top screw smaller?", ["A taller bracket", "A deeper shelf", "A thicker shelf board"], "A taller bracket gives the screw more leverage against the load.", ["That puts the weight farther out, which makes it worse.", "That only adds weight."]),
        anch,
        M("match", "Match the job to the fixing.", [("Small picture", "Plastic anchor"), ("Loaded bookshelf with no stud", "Toggle bolts"), ("TV on a swinging arm", "Studs")], "Light and flat, medium, heavy or on an arm."),
        C("toggle", "Why does a toggle hold more than a plastic plug?", ["It spreads the pull over a wide area", "It's made of harder material", "It goes into the stud"], "Drywall crumbles under a small point. Spread the pull and it holds.", ["The drywall fails first, not the anchor.", "It works in the empty space between studs."], pic=("anchors", 0), after=on("s2", "tg", "l2", "l2b")),
        Z("rule", "A load far from the wall {{multiplies}} the pull on the top screw. Heavy things and anything a person might grab go into {{studs}}.", ["cancels", "drywall"], "The number on the package is for a load hanging flat."),
        back(C("answer", "The anchors are rated for 50 pounds, the TV weighs 40. Do you use them?", ["No, mount it on studs", "Yes, 50 is more than 40", "Yes, with twice as many anchors"], "The arm multiplies the pull, and pushing or turning the TV adds more. Studs settle it.", ["The rating is for a load flat on the wall, not on an arm.", "The top anchors still take nearly all the pull."], review=False)),
        P(C("grab-bar", "Where does a shower grab bar have to be fastened?", ["Into studs or solid blocking", "Into tile with plastic anchors", "Anywhere, with strong glue"], "It has to catch a falling adult. Blocking is a piece of wood added between studs for exactly this.", ["Anchors in drywall behind tile tear out.", "Glue on a tile only holds as well as the tile does."]), True),
        P(C("door", "Why is a door easier to push at the handle than near the hinge?", ["More distance from the pivot", "The handle side is lighter", "The hinge side is stiffer"], "The same lever that helps you there works against a bracket.")),
        P(N("book", "A 10-pound load sits 12 inches out on a bracket 12 inches tall. What's the pull on the top screw?", 10, "pounds", "12 ÷ 12 is 1, so the pull equals the weight. That's why tall brackets are worth it.", None, [(120, "Divide by the bracket's height too: 10 × 12 ÷ 12.")])),
        P(C("tipping", "Why should a tall dresser be strapped to a stud?", ["A child climbing the drawers can tip it", "It keeps the wall straight", "It stops the drawers from sticking"], "Open drawers and a climbing child move the weight out front. The strap takes the pull.")),
        P(C("loose", "A plastic anchor spins and won't tighten. What now?", ["Use a toggle, which works in the bigger hole", "Pack toothpicks in and hope", "Turn it until it bites"], "The drywall around it has crumbled. A toggle doesn't rely on it.")),
        P(TF("two-studs", "A long shelf is stronger with its brackets on two studs than on one stud and one plastic anchor.", True, "The weakest fixing gives first, so make both strong.")),
    ], [("bracket-pull", "What does a load far out on a bracket do to the top screw?", "It **pulls it straight out**, harder the farther out the load sits and the shorter the bracket is."),
        ("toggle-why", "Why does a toggle bolt hold better in drywall than a plastic plug?", "It opens behind the wall and **spreads the pull** over a wide area.")])

    # ---------------------------------------------------------------- 6
    stain = S("stain", "You painted the brown stain. A month later it's back.", "A ceiling with a brown ring that shows through new paint.",
        [rect("w", 20, 20, 300, 180, 'white', 6), blob("s1", [(120, 90), (160, 66), (214, 78), (232, 112), (204, 146), (150, 148), (112, 124)], 'sand'), blob("s2", [(138, 98), (166, 84), (202, 92), (212, 112), (192, 132), (156, 132), (134, 118)], 'white', o=.7), t("l", 170, 232, "A ring on the ceiling")],
        F("You cover it with two coats of white. It looks perfect."),
        F("A month later the ring is back in the same place. Two separate things can be wrong.", {"l": {"text": "Back again"}}))
    trail = S("trail", "Water doesn't drip where it leaks", "A cut through a roof and ceiling. Water runs along a sloping beam before it drips.",
        [poly("rf", [(0, 96), (300, 6), (330, 6), (330, 26), (0, 122)], 'slate'), rect("cl", 0, 190, 340, 18, 'white', 2), ball("lk", 262, 30, 6, 'coral', o=0), line("rn", "M262 32L92 86", 'mint', 5, o=0), flow("dr", 92, 92, [0, 90], 'mint', o=0), blob("st", [(70, 199), (92, 193), (116, 199), (92, 206)], 'sand'),
         t("a", 262, 62, "Leak", 'coral', o=0), t("b", 92, 234, "Stain", 'sand')],
        F("First: the leak may still be there. Water gets in, runs along a beam or pipe, and drips where it can go no further.", on("lk", "rn", "dr", "a")),
        F("So look **uphill** from the stain, sometimes many feet away. Check it on a rainy day, with a flashlight.", None, "What if it's under a bathroom?", "Then suspect the plumbing. If it's wet all the time, think of a supply pipe. If it's wet only after someone showers or flushes, think of a drain, or the seal around the tub."))
    bleed = S("bleed", "Why paint can't hide it", "A stain under a layer of water-based paint seeps up. Under a stain-blocking primer it stays put.",
        [rect("w", -10, 140, 360, 60, 'white', 2), rect("st", 120, 128, 100, 13, 'sand', 5), rect("pt", -10, 112, 360, 15, 'sky', 4), flow("up", 170, 132, [0, -36], 'sand', o=0), rect("bl", 100, 118, 140, 10, 'mint', 4, o=0), t("l", 170, 88, "Wall paint", 'sky')],
        F("Second: the stain itself. Its brown color dissolves in water, and wall paint is mostly water."),
        F("So the color soaks up through every new coat.", on("up")),
        F("A **stain-blocking primer** seals it in. Then the paint stays white.", mix(off("up"), on("bl"), {"l": {"text": "Primer, then paint"}, "pt": {"y": -8}})))
    bulge = S("bulge", "When the ceiling sags", "A ceiling bulging downward, full of water, next to a light.",
        [rect("cl", 0, 60, 340, 14, 'white', 2), path("bg", "M90 70Q170 150 250 70Z", 'white', o=0), path("wt", "M104 72Q170 134 236 72Z", 'mint', o=0), t("l", 170, 200, "Keep out from under it", 'coral', 16, o=0), ball("bulb", 300, 90, 13, 'amber'), t("ll", 300, 124, "Light", None, 14)],
        F("Wet drywall turns soft and heavy. A bulge means water is pooling on top of it, and it can come down all at once.", on("bg", "wt", "l")),
        F("Keep people out from under it. Shut off the water, and the power to that room, because **water and wiring meet up there**.", {"bulb": {"o": .25}}, "Then what?", "Once the water is stopped, get it dried within a day or two, before mold starts. Drywall that has gone soft or crumbly doesn't recover. Cut it out and patch it like any big hole."))
    c.lesson("stain", "The brown stain came back", 8, "💧", "After this you can trace a stain to its leak, and cover it so it stays covered.", [stain, trail,
        C("where", "The stain is on the bedroom ceiling. Where is the leak?", ["Often somewhere uphill of it", "Always straight above it", "In the bedroom wall"], "Water follows beams and pipes downhill before it lets go.", ["Sometimes, but don't count on it. Water travels.", "The water came down from above."], pic=("trail", 0, off("lk", "rn", "dr", "a")), after=on("lk", "rn", "dr", "a")),
        C("shower", "The stain gets wet only after someone showers upstairs. What do you suspect?", ["A drain or the tub's seal", "A supply pipe", "The roof"], "Supply pipes are under pressure all day, so they'd leak all day. Drains carry water only when someone uses them.", ["That would drip all day long.", "A roof leaks when it rains."]),
        bleed,
        C("why-back", "Why did two coats of paint not hide it?", ["The stain dissolved into the wet paint", "The paint was too thin", "White paint always yellows"], "A third and fourth coat would go brown as well. It needs a primer that blocks stains.", ["More of the same paint soaks up the stain too.", "Only this one ring turned brown."], pic=("bleed", 0), after=on("up")),
        bulge,
        O("first", "A ceiling is bulging with water. What comes first?", ["Get people out from under it", "Shut off the water and the power to the room", "Find and fix the leak", "Dry everything within a day or two", "Replace the soft drywall"], "People first, then stop the damage, then repair."),
        Z("rule", "Fix the {{leak}} first, let it dry, then seal the stain with a stain-blocking {{primer}}.", ["wallpaper", "sandpaper"], "Paint first and you only hide a leak that keeps going."),
        back(C("answer", "The stain is back. What's the first thing to find out?", ["Whether it's wet right now", "Which white was used", "How many coats went on"], "A damp stain means an active leak. A dry one just needs the right primer.", ["The shade doesn't matter while water may be coming in.", "No number of coats stops a leak or a stain."], review=False)),
        P(C("knot", "A knot in a pine board keeps showing yellow through white paint. Same fix?", ["Yes, seal it with a stain-blocking primer", "No, wood needs more paint", "No, sand the knot out"], "Resin from the knot bleeds just like a water stain does."), True),
        P(C("meter", "All taps are off, but the water meter keeps turning. What does that tell you?", ["Water is leaking somewhere", "The meter needs replacing", "The water pressure is high"], "It's the quickest check for a hidden supply leak. A toilet that runs is the usual one.")),
        P(C("soft", "You press on a dried-out ceiling and it crumbles. What now?", ["Cut it out and put in new drywall", "Prime it twice", "Leave it, it's dry now"], "Its strength is gone. No coating brings that back.")),
        P(C("rain", "The stain grows only when it rains with wind from the west. Where do you look?", ["The west side of the roof or wall", "The bathroom pipes", "The water heater"], "Match the leak to when it happens, and you've done half the detective work.")),
        P(TF("mold-time", "Things that stay wet for more than a day or two can start growing mold.", True, "The usual advice is to have it dry within 24 to 48 hours.")),
        P(C("circle", "You draw a pencil line around a stain and write the date. Why?", ["To see whether it's growing", "To mark where to cut", "To help the primer stick"], "If the brown passes the line, the leak is still going.")),
    ], [("leak-uphill", "Where do you look for the leak behind a ceiling stain?", "**Uphill** of it. Water runs along beams and pipes before it drips."),
        ("stain-block", "Why does a water stain come back through fresh paint?", "Its color **dissolves in water-based paint**. Seal it with a stain-blocking primer.")])

    # ---------------------------------------------------------------- 7
    room = S("room", "The last tenant's living room", "A wall with a nail hole, a hole the size of a fist, a stain and a shelf hanging crooked.",
        [rect("w", 10, 16, 320, 200, 'white', 6), hole("n", circ(5), 60, 60), hole("f", sp([(100, 150), (126, 144), (140, 162), (130, 184), (106, 182), (94, 166)])), blob("s", [(230, 22), (268, 20), (300, 26), (292, 52), (256, 56), (232, 44)], 'sand'), rectc("sh", 250, 130, 110, 10, 'slate', 4, rot=8), rect("bk", 210, 126, 8, 30, 'slate', 2), rect("bk2", 284, 136, 8, 30, 'slate', 2),
         t("l1", 60, 90, "1", 'ink', 18), t("l2", 118, 212, "2", 'ink', 18), t("l3", 266, 78, "3", 'ink', 18), t("l4", 250, 188, "4", 'ink', 18)],
        F("You've just moved in. One wall, four problems: a nail hole, a fist-sized hole, a brown stain, and a shelf that's tearing out."),
        F("You have a free weekend. Work out what each one needs, and what can't wait."))
    c.lesson("walls-mix", "One wall, four problems", 6, "🏠", "A mixed review of the whole unit, told as one job.", [room,
        Q(C("urgent", "Which one do you look into first?", ["The brown stain", "The nail hole", "The fist-sized hole"], "Holes wait patiently. A stain may mean water is still coming in.", ["It'll look the same next year.", "Ugly, but it isn't getting worse."], pic=("room", 1))),
        C("shelf", "The shelf is on plastic anchors, 12 inches deep, with short brackets. Why did it tear out?", ["The load pulled on the top anchors", "The anchors rusted", "The wall was painted"], "A deep shelf on short brackets multiplies the pull, and drywall crumbles.", ["Plastic doesn't rust, and rust takes years.", "Paint doesn't change what the wall holds."], pic=("room", 1), variants=[{"prompt": "A deep shelf on short brackets and plastic anchors tears out of the wall. Why?"}]),
        N("studs", "You found a stud 10 inches from the corner. Studs are 16 inches apart. How far from the corner is the next one?", 26, "inches", "10 + 16 = 26.", None, [(32, "Count from the stud you found: 10 + 16.")], review=False),
        Q(C("fist", "The fist hole is 4 inches across. Which repair?", ["Mesh patch and compound", "Spackle", "New drywall and wood strips"], "Between half an inch and 6 inches, mesh does it.", ["It would fall through the hole.", "It would work, but it's more than you need."])),
        O("whole", "Put the weekend in order.", ["Make sure the leak is fixed", "Patch the holes", "Coat, dry, coat again wider", "Sand", "Prime the patches and the stain", "Paint the wall"], "Water first, shape second, seal third, color last."),
        Z("rule", "Work from the water to the {{shape}} to the {{seal}} to the {{color}}.", ["floor", "door"], "Each step hides nothing from the one before."),
        P(C("dull", "After painting, one patch looks dull. What did you skip there?", ["Primer", "Tape", "The third coat of mud"], "Unsealed mud drinks the paint.")),
        P(C("crack", "After a year there's a straight crack beside the patch. What was skipped?", ["Tape", "Primer", "Sanding"], "Tape bridges the seam. Mud alone cracks.")),
        P(C("above", "The best stud for the new shelf is in line with an outlet. What do you do?", ["Move over one stud", "Use a longer screw", "Drill at an angle"], "The cable probably climbs along that stud.")),
        P(C("sixties", "The house is from 1960. What changes?", ["Test for lead and asbestos before sanding", "Use thicker mud", "Skip the primer"], "The dust from old paint and old compound can do real harm.")),
        P(C("thick", "You're in a hurry and put on one thick coat. What do you find in the morning?", ["Cracks", "A perfect wall", "Stains"], "The skin shrank over a wet middle.")),
        P(N("lever", "A 15-pound load sits 12 inches out on a bracket 6 inches tall. How hard is the top screw pulled?", 30, "pounds", "12 is twice 6, so 2 × 15 = 30.", None, [(15, "That's the weight. The load sits twice as far out as the bracket is tall.")])),
    ], [("wall-order", "In what order do you fix a damaged wall with a water stain?", "Stop the water, repair the shape, seal with primer, then paint.")])
