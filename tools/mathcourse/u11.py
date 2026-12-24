"""Unit 11 · Many numbers at once: vectors, the dot product, matrices, systems, eigenvectors and gradients."""
from kit import *

ID = ((1, 0), (0, 1))
FF = [(0, 0), (0, 2), (1.3, 2), (1.3, 1.55), (.45, 1.55), (.45, 1.2), (1.05, 1.2), (1.05, .75), (.45, .75), (.45, 0)]


def go(m, p):
    """Where a matrix sends a point."""
    return m[0][0] * p[0] + m[0][1] * p[1], m[1][0] * p[0] + m[1][1] * p[1]


def shape(X, Y, m=ID, pts=FF):
    """The letter F (or any outline), after the matrix m."""
    return poly(*[(X(a), Y(b)) for a, b in (go(m, p) for p in pts)])


def plane_icon(sc, id, x, y, rot=0, o=None):
    sc.path(id, "M0 -20Q4 -16 4 -6L20 6V11L4 6V14L9 19V22L0 19L-9 22V19L-4 14V6L-20 11V6L-4 -6Q-4 -16 0 -20Z", "mint", x=x, y=y, rot=rot, o=o)


# ------------------------------------------------------------------ 1. vectors
def crosswind(C):
    p = Scene("sky", "Pointed north, going where?", "A small plane pointing straight up the picture, with a wind blowing from left to right.")
    plane_icon(p, "pl", 170, 190); p.arrow("v", 170, 160, 0, -110, "mint"); p.text("vt", 184, 104, "120 mph", 16, "mint", anchor="start")
    for i in range(3): p.arrow("w%d" % i, 26, 70 + 50 * i, 62, 0, "sky")
    p.text("wt", 57, 208, "50 mph", 16, "sky"); p.text("r", 266, 178, "", 16, "amber")
    p.frame("Your little plane flies at **120 mph**, pointed due north. A **50 mph** wind blows from the west, pushing you east.")
    p.frame("Which way do you really go, and how fast? It isn't 120. It isn't 170 either.", {"r": {"text": "how fast?"}})
    s = Scene("add", "Tip to tail", "The plane's arrow goes 12 squares up. The wind's arrow starts at its tip and goes 5 right. The sum runs from the start to the end.")
    X, Y = s.axes("a", (0, 14), (0, 14), range(0, 15, 2), range(0, 15, 2), x0=60, x1=264, y0=222, y1=18, xfmt=lambda v: str(v * 10), yfmt=lambda v: str(v * 10), xname="east (mph)", yname="north (mph)")
    s.path("v", arrowline(X(0), Y(0), X(0), Y(12)), "mint", line=5); s.path("w", arrowline(X(0), Y(12), X(5), Y(12)), "sky", line=5, o=0); s.path("g", arrowline(X(0), Y(0), X(5), Y(12)), "amber", line=5, o=0)
    s.text("t1", X(7), Y(8), "(0, 120)", 16, "mint", anchor="start"); s.text("t2", X(7), Y(6.4), "+ (50, 0)", 16, "sky", anchor="start", o=0); s.text("t3", X(7), Y(4.8), "= (50, 120)", 16, "amber", anchor="start", o=0)
    s.frame("A speed with a direction is an arrow, called a **vector**. Write it as two numbers: how much east, how much north. The plane is (0, 120).")
    s.frame("The wind is (50, 0). It acts at the same time, so put its arrow at the tip of the first.", show("w", "t2"))
    s.frame("The total runs from start to finish. In numbers, just **add the parts**: (0 + 50, 120 + 0) = (50, 120).", show("g", "t3"))
    q1 = choice("add-q", "(3, −1) + (2, 5) = ?", ["(5, 4)", "(5, 6)", "(2, 7)"], "East with east, north with north: 3 + 2 and −1 + 5.", ["−1 + 5 is 4.", "Add first to first and second to second."])
    w = working("length", "How long is the arrow?", "Working: the length squared is 50 squared plus 120 squared, 16,900, so the length is 130.", "the length of (50, 120)",
                [("length^2", "50^2 + 120^2"), ("", "2,500 + 14,400"), ("", "16,900"), ("length", "130")],
                [("The parts are the two short sides of a right triangle. The arrow is the long side. That's Pythagoras.", 1), ("2,500 + 14,400 = 16,900.", 3), ("√16,900 = **130**. You move at 130 mph, drifting east of north. The wind helped a little and pushed a lot.", 4)], x=130)
    q2 = inp("len", "How long is the vector (6, 8)?", 10, "√(36 + 64) = √100 = 10.", mistakes=[{"answer": 14, "feedback": "You'd walk 14 going around the corner. The arrow is the straight way: square, add, take the root."}])
    a = Scene("aim", "Aim into the wind", "Aiming left of north: the plane's arrow is 30 left and 40 up, the wind is 30 right, and the total points straight up, 40 long.")
    P0, Q0 = (190, 222), 4.2
    A = lambda e, n: (P0[0] + e * Q0, P0[1] - n * Q0)
    a.path("ax", "M190 24V228", "slate", line=2); a.path("v", arrowline(*A(0, 0), *A(-30, 40)), "mint", line=5); a.path("w", arrowline(*A(-30, 40), *A(0, 40)), "sky", line=5, o=0); a.path("g", arrowline(*A(0, 0), *A(0, 40)), "amber", line=5, o=0)
    a.text("t1", 72, 166, "(−30, 40)", 16, "mint"); a.text("t2", 118, 42, "(30, 0)", 16, "sky", o=0); a.text("t3", 206, 140, "(0, 40)", 16, "amber", anchor="start", o=0)
    a.frame("To go **straight** north, point the nose into the wind. Say a drone flies at 50 mph, and the wind is 30 mph toward the east. Aim it (−30, 40): still 50 long.")
    a.frame("The wind adds (30, 0). East and west **cancel**.", show("w", "t2"))
    a.frame("What's left is (0, 40): due north, at 40 mph. Pilots call this **crabbing**. The nose points one way and the plane goes another.", show("g", "t3"))
    q3 = inp("river", "You row at 5 mph across a river that flows at 3 mph. You aim upstream so that you land straight across. How fast do you cross, in mph?", 4, "3 of your 5 cancels the river. √(25 − 9) = 4.", unit="mph", mistakes=[{"answer": 2, "feedback": "You aren't rowing straight against it. It's the triangle with long side 5 and one side 3."}])
    g = graph("aim-g", "The plane flies at 50. The wind adds 30 to the east. The slider turns the nose left of north. **Turn it until the plane goes straight up the middle.**", x=[-46, 46], y=[-6, 58], gridX=10, gridY=10,
              params=[{"name": "t", "label": "nose left", "min": 2, "max": 70, "value": 8, "step": 1, "digits": 0}],
              plots=[{"expr": "-x*cos(t*pi/180)/sin(t*pi/180)", "color": MINT, "domain": ["-50*sin(t*pi/180)", "0"], "width": 4}, {"expr": "50*cos(t*pi/180)", "color": SKY, "domain": ["-50*sin(t*pi/180)", "30-50*sin(t*pi/180)"], "width": 4}],
              points=[{"x": "0", "y": "0", "color": "mist"}, {"x": "30-50*sin(t*pi/180)", "y": "50*cos(t*pi/180)", "color": AMBER, "label": "you"}], readouts=[{"label": "drift east", "expr": "30-50*sin(t*pi/180)", "digits": 0}, {"label": "north", "expr": "50*cos(t*pi/180)", "digits": 0}],
              goal={"expr": "abs(30-50*sin(t*pi/180))", "below": 0.6, "text": "No drift"}, explain="At about 37°, the nose cancels exactly 30 of wind. The other 40 carries you north.")
    q4 = inp("wagon", "You pull a wagon's handle with 40 pounds of force, at 60° to the ground. cos 60° = 0.5. How many pounds pull it **forward**?", 20, "The forward part is 40 × cos 60° = 20. The rest lifts.", unit="pounds", mistakes=[{"answer": 40, "feedback": "Only part of the pull points forward."}])
    rule = cloze("rule", "A vector has a length and a {{direction}}. To add two, add the matching {{parts}}. Its length comes from {{Pythagoras}}.", ["weight", "lengths"], "Arrows, tip to tail.")
    back = choice("answer", "Plane 120 mph north, wind 50 mph east. How fast do you move over the ground?", ["130 mph", "170 mph", "120 mph"], "√(120² + 50²), and a bit east of north.", ["That's only if the wind pushed the same way you point.", "The wind carries you too."], label="Back to the plane", review=False)
    pool = last(
        inp("p1", "How long is the vector (3, 4)?", 5, "√(9 + 16)."), choice("p2", "Walk (4, 0), then (0, 3), then (−4, 0). Where are you, from the start?", ["(0, 3)", "(8, 3)", "(0, 11)"], "The 4 and the −4 cancel.", ["The −4 takes you back.", "4, 3 and 4 is how far you walked, not where you are."]),
        choice("p3", "2 × (3, −1) = ?", ["(6, −2)", "(6, −1)", "(5, 1)"], "Twice as long, same direction.", ["Both parts double.", "Multiply, don't add."]), inp("p4", "A 200 mph plane has a 40 mph wind straight behind it. What's its ground speed, in mph?", 240, "Same direction, so the lengths just add.", unit="mph"),
        choice("p5", "Which of these is a vector?", ["Wind: 20 mph from the north", "Temperature: 70°F", "Weight of a suitcase: 40 pounds on the scale's screen"], "It has a size and a direction.", ["A temperature points nowhere.", "The screen shows just a number."]),
        tf("p6", "Adding two arrows that are each 5 long always gives an arrow 10 long.", False, "Only if they point the same way. Opposite ones give 0."), choice("p7", "What must you add to (7, −2) to get (0, 0)?", ["(−7, 2)", "(7, −2)", "(−7, −2)"], "The same arrow, turned around.", ["That doubles it.", "−2 + 2 is 0, so the second part is +2."]))
    C.lesson("crosswind", "Where does a crosswind take you?", 9, "🛩️", "After this you can add arrows by their parts and find how long the result is.",
             [p, s, q1, w, q2, a, q3, g, q4, rule, back] + pool,
             cards=[("vector-add", "How do you add two vectors?", "**Add the matching parts.** (0, 120) + (50, 0) = (50, 120). As arrows: put them tip to tail."), ("vector-length", "How long is the vector (a, b)?", "**√(a² + b²).** The parts are the short sides of a right triangle.")])


# ------------------------------------------------------------------ 2. dot product
def taste(C):
    p = Scene("movies", "Two numbers for taste", "You like jokes 4 and action 1. Two movies: Boom, with jokes 1 and action 5, and Giggle, with jokes 5 and action 1.")
    p.chip("y", 100, 16, 140, 60, "", "mint", 16); p.text("yt1", 170, 42, "you", 16, "ink"); p.text("yt2", 170, 64, "jokes 4, action 1", 15, "ink")
    p.chip("a", 16, 118, 146, 68, "", "sand", 16); p.text("at1", 89, 146, "Boom", 17, "ink"); p.text("at2", 89, 170, "jokes 1, action 5", 15, "ink")
    p.chip("b", 178, 118, 146, 68, "", "sky", 16); p.text("bt1", 251, 146, "Giggle", 17, "ink"); p.text("bt2", 251, 170, "jokes 5, action 1", 15, "ink"); p.text("r", 170, 226, "", 16, "amber")
    p.frame("A streaming app keeps two numbers about you: how much you like **jokes** and how much you like **action**. Every movie gets the same two.")
    p.frame("How does it turn those lists into one score, so it can put the best match on top?", {"r": {"text": "which one first?"}})
    w = working("dot", "Multiply the matches, add them up", "Working: you dot Boom is 4 × 1 + 1 × 5, 9. You dot Giggle is 4 × 5 + 1 × 1, 21.", "you = (4, 1)",
                [("Boom (1, 5)", "4 × 1 + 1 × 5 = 9"), ("Giggle (5, 1)", "4 × 5 + 1 × 1 = 21")],
                [("Jokes with jokes, action with action: multiply, then add. For Boom, 4 × 1 + 1 × 5 = 9.", 1), ("For Giggle, 4 × 5 + 1 × 1 = **21**. It goes on top.", 2), ("This is the **dot product**, written u · v. Two lists go in, and a single number comes out.", 2)], x=142, sign="→", size=18, gap=44)
    q1 = inp("dot-q", "What is (2, 3) · (4, 1)?", 11, "2 × 4 + 3 × 1 = 11.", mistakes=[{"answer": 10, "feedback": "Multiply inside each pair before adding: 8 + 3."}, {"answer": 24, "feedback": "Multiply inside each pair, then add the two results."}])
    q2 = inp("cart", "Prices are (2, 5, 10) dollars. You buy (3, 2, 1) of them. The bill is the dot product. How much?", 26, "6 + 10 + 10 = 26. Any receipt is a dot product.", unit="dollars", review=False)
    s = Scene("angle", "What the sign says", "Two arrows from one point. Pointing alike, the dot product is positive. At a right angle it is 0. Pointing apart, it is negative.")
    X, Y = plane(s, 4, labels=False, px=100, cy=120)
    for i, (v, t) in enumerate((((3, 1), "7: pointing alike"), ((-2, 4), "0: at right angles"), ((-3, -2), "−8: pointing apart"))):
        s.path("v%d" % i, arrowline(X(0), Y(0), X(v[0]), Y(v[1])), "sky", line=5, o=None if i == 0 else 0)
    s.path("u", arrowline(X(0), Y(0), X(2), Y(1)), "mint", line=5); s.text("r", 170, 248, "(2, 1) · (3, 1) = 7", 16, "amber")
    s.frame("As arrows, it measures **agreement**. These point nearly the same way: (2, 1) · (3, 1) = 6 + 1 = 7. Positive.")
    s.frame("Turn the second to a right angle: (2, 1) · (−2, 4) = −4 + 4 = **0**. Zero means perpendicular: nothing in common.", mg(hide("v0"), show("v1"), {"r": {"text": "(2, 1) · (−2, 4) = 0"}}))
    s.frame("Pointing away: (2, 1) · (−3, −2) = −6 − 2 = −8. **Negative**: opposite tastes.", mg(hide("v1"), show("v2"), {"r": {"text": "(2, 1) · (−3, −2) = −8"}}))
    q3 = choice("perp", "Which vector is at a right angle to (3, 2)?", ["(−2, 3)", "(3, −2)", "(2, 3)"], "3 × (−2) + 2 × 3 = 0. Swap the parts and flip one sign.", ["9 − 4 = 5, not 0.", "6 + 6 = 12, not 0."])
    g = graph("turn", "The mint arrow points at 45°. The slider turns the other one. **Turn it until the dot product is 0.**", x=[-5, 5], y=[-1.4, 5.2], gridX=1, gridY=1, params=[{"name": "t", "label": "angle", "min": 5, "max": 175, "value": 20, "step": 1, "digits": 0}],
              plots=[{"expr": "x", "color": MINT, "domain": ["0", "3"], "width": 4}, {"expr": "x*sin(t*pi/180)/cos(t*pi/180)", "color": SKY, "domain": ["min(0,4*cos(t*pi/180))", "max(0,4*cos(t*pi/180))"], "width": 4}],
              points=[{"x": "3", "y": "3", "color": MINT}, {"x": "4*cos(t*pi/180)", "y": "4*sin(t*pi/180)", "color": SKY}, {"x": "0", "y": "0", "color": "mist"}], readouts=[{"label": "dot product", "expr": "12*cos(t*pi/180)+12*sin(t*pi/180)", "digits": 1}],
              goal={"expr": "abs(12*cos(t*pi/180)+12*sin(t*pi/180))", "below": 0.2, "text": "Dot product 0"}, explain="135°, which is 45° + 90°. The score falls smoothly as the arrows part, reaches 0 at a right angle, then goes negative.")
    c = working("cos", "Fair to quiet people", "Working: the dot product equals the two lengths times the cosine of the angle. For (3, 4) and (4, 3) the cosine is 24 over 25, 0.96.", "u · v = length × length × cos",
                [("(3, 4) · (4, 3)", "12 + 12 = 24"), ("the lengths", "5 and 5"), ("cosine", "24 ÷ 25 = 0.96")],
                [("One catch: someone who gives everything high numbers gets high scores with everybody. Long arrows win.", 1), ("So divide by both lengths. What's left is the **cosine** of the angle between them.", 2), ("1 means the same direction, 0 a right angle, −1 opposite. Here 0.96: nearly the same taste. This is called **cosine similarity**.", 3),
                 ("AI models use this too. Each word becomes a list of hundreds of numbers, and words with close meanings point in close directions.", 3)], x=156, sign="→", size=18)
    q4 = choice("cos-q", "Two people's taste vectors have a cosine similarity of −1. What does that mean?", ["One loves what the other hates", "They have identical taste", "Their tastes are unrelated"], "The arrows point in opposite directions.", ["That would be 1.", "That would be 0."])
    q5 = choice("scaled", "Ana's tastes are (1, 2). Ben's are (3, 6). What's their cosine similarity?", ["1", "15", "0.33"], "Ben's arrow is three times as long and points the same way.", ["That's the dot product. Divide by the lengths.", "Length doesn't count here. Only direction does."])
    rule = cloze("rule", "Dot product: multiply the matching parts, then {{add}}. At a right angle it is {{0}}. Divided by both lengths, it's the {{cosine}} of the angle.", ["subtract", "1", "area"], "One number for agreement.")
    back = choice("answer", "You're (jokes 4, action 1). Which movie should be on top?", ["Doodle (4, 3): score 19", "Crash (2, 5): score 13", "Drone (1, 8): score 12"], "16 + 3 = 19.", ["8 + 5 = 13.", "4 + 8 = 12. All that action hardly counts for you."], label="Back to the couch", review=False)
    pool = last(
        inp("p1", "(1, 0) · (0, 1) = ?", 0, "East and north are at a right angle."), inp("p2", "(5, 2) · (2, −3) = ?", 4, "10 − 6."), choice("p3", "Two arrows have a dot product of −20. The angle between them is…", ["more than 90°", "less than 90°", "exactly 90°"], "Negative means pointing apart.", ["Then it would be positive.", "Then it would be 0."]),
        inp("p4", "You work 3 hours at \\$20 and 5 hours at \\$10. (3, 5) · (20, 10) gives your pay. How many dollars?", 110, "60 + 50.", unit="dollars"), tf("p5", "The dot product of a vector with itself is its length squared.", True, "(3, 4) · (3, 4) = 9 + 16 = 25 = 5²."),
        choice("p6", "Which has nothing in common with (1, 1)?", ["(4, −4)", "(4, 4)", "(−4, −4)"], "4 − 4 = 0.", ["Same direction.", "Exactly opposite: that's −8, not 0."]), inp("p7", "Two arrows of length 10 have a cosine of 0.5. What is their dot product?", 50, "10 × 10 × 0.5."))
    C.lesson("taste", "How does an app know what you'll like?", 9, "🍿", "After this you can score how well two lists match with the dot product.",
             [p, w, q1, q2, s, q3, g, c, q4, q5, rule, back] + pool,
             cards=[("dot-product", "What is the dot product of (4, 1) and (5, 2)?", "**22.** Multiply the matching parts and add: 4 × 5 + 1 × 2."), ("dot-sign", "What does the sign of a dot product tell you?", "**Positive**: the arrows point alike. **0**: a right angle. **Negative**: they point apart.")])


# ------------------------------------------------------------------ 3. matrices
def picture(C):
    T = ((0, -1), (1, 0))
    p = Scene("photo", "Turn it, stretch it", "A letter F on a grid, and the same letter turned a quarter turn to the left.")
    X, Y = plane(p, 3, labels=False, px=106, cy=118)
    p.path("f", shape(X, Y), "sand"); p.path("g", shape(X, Y, T), "mint", o=0); p.text("r", 170, 250, "", 16, "amber")
    p.frame("You tap “rotate” on a photo. A million points all have to move to the right place, at once.")
    p.frame("The phone doesn't store a million instructions. It stores **four numbers**. Which four?", mg(show("g"), {"r": {"text": "four numbers do it"}}))
    s = Scene("cols", "Follow two arrows", "Two arrows, (1, 0) in mint and (0, 1) in sky. After a quarter turn the first points up, (0, 1), and the second points left, (−1, 0). Written as columns, those are the matrix.")
    X, Y = plane(s, 2, labels=False, px=84, cx=104, cy=124)
    s.path("f", shape(X, Y), "sand", o=.35); s.path("e1", arrowline(X(0), Y(0), X(1), Y(0)), "mint", line=5); s.path("e2", arrowline(X(0), Y(0), X(0), Y(1)), "sky", line=5)
    s.path("g", shape(X, Y, T), "sand", o=0); s.path("n1", arrowline(X(0), Y(0), X(0), Y(1)), "mint", line=5, o=0); s.path("n2", arrowline(X(0), Y(0), X(-1), Y(0)), "sky", line=5, o=0)
    s.text("t1", 226, 62, "(1, 0)", 17, "mint", anchor="start"); s.text("t2", 226, 88, "(0, 1)", 17, "sky", anchor="start"); s.text("u1", 226, 62, "(1, 0) → (0, 1)", 15, "mint", o=0, anchor="start"); s.text("u2", 226, 88, "(0, 1) → (−1, 0)", 15, "sky", o=0, anchor="start")
    ids = matrix(s, "m", 270, 160, T, 24, o=0)
    s.frame("Watch only two arrows: one step right, (1, 0), and one step up, (0, 1).")
    s.frame("After a quarter turn left, the first points up: (0, 1). The second points left: (−1, 0).", mg(hide("f", "e1", "e2", "t1", "t2"), show("g", "n1", "n2", "u1", "u2")))
    s.frame("Write the two landing spots as **columns**. That grid of numbers is a **matrix**, and it's the whole instruction.", show(*ids))
    q1 = choice("double", "Which matrix makes a picture twice as wide and leaves its height alone?", [MX(2, 0, 0, 1), MX(1, 0, 0, 2), MX(2, 2, 0, 0)], "(1, 0) goes to (2, 0): that's the first column. (0, 1) stays put.", ["That one makes it twice as tall.", "The second column says where (0, 1) lands. It should stay at (0, 1)."])
    w = Scene("apply", "Where does any point go?", "Working: the matrix with columns (2, 1) and (−1, 1) sends the point (3, 2) to 3 times the first column plus 2 times the second: (4, 5).")
    matrix(w, "m", 82, 62, ((2, -1), (1, 1)), 22); w.text("pt", 134, 70, "acts on (3, 2)", 18, "amber", anchor="start")
    ids = w.eqlines("l", 84, 132, [("(3, 2)", "3 right + 2 up"), ("lands at", "3 × (2, 1) + 2 × (−1, 1)"), ("", "(6, 3) + (−2, 2) = (4, 5)")], size=17, gap=38, sign="→")
    for i in ids: 
        for k in i: w.ids[k]["o"] = 0
    w.frame("Here's another matrix. Where does it send the point (3, 2)? That point is 3 steps right and 2 steps up.", show(ids[0]))
    w.frame("The steps have moved. A step right is now (2, 1), and a step up is now (−1, 1). Take 3 of one and 2 of the other.", show(ids[1]))
    w.frame("(6, 3) + (−2, 2) = **(4, 5)**. Every point in the picture works this way.", show(ids[2]))
    q2 = choice("apply-q", "Where does " + MX(1, 3, 0, 2) + " send the point (2, 1)?", ["(5, 2)", "(2, 2)", "(4, 2)"], "2 × (1, 0) + 1 × (3, 2) = (5, 2).", ["The step up leans over too: it adds 3 to the right.", "2 × 1 + 1 × 3 is 5."])
    d = Scene("det", "How much bigger?", "A unit square becomes a slanted box with sides (3, 1) and (1, 2). Its area is 5.")
    X, Y = d.axes("a", (0, 5), (0, 4), range(6), range(5), x0=36, x1=211, y0=172, y1=32)
    d.path("u", shape(X, Y, ID, [(0, 0), (1, 0), (1, 1), (0, 1)]), "sand"); d.path("q", shape(X, Y, ((3, 1), (1, 2)), [(0, 0), (1, 0), (1, 1), (0, 1)]), "slate", o=0); d.path("v1", arrowline(X(0), Y(0), X(3), Y(1)), "mint", line=4, o=0); d.path("v2", arrowline(X(0), Y(0), X(1), Y(2)), "sky", line=4, o=0)
    ids = matrix(d, "m", 276, 84, ((3, 1), (1, 2)), 22, o=0); d.text("t", 170, 236, "area 1", 17, "amber")
    d.frame("One more thing hides in the four numbers. Start with a square of area 1.")
    d.frame("This matrix turns it into a slanted box. How much bigger is it?", mg(hide("u"), show("q", "v1", "v2", *ids), {"t": {"text": "area = ?"}}))
    d.frame("Multiply down the diagonal, subtract the other diagonal: 3 × 2 − 1 × 1 = **5**. This is the **determinant**, and every shape in the picture grows by it.", {"t": {"text": "3 × 2 − 1 × 1 = 5"}})
    d.frame("If it's 0, the picture is squashed flat onto a line. If it's negative, the picture has been flipped, like in a mirror.")
    q3 = inp("det-q", "What is the determinant of " + MX(4, 1, 2, 3) + "?", 10, "4 × 3 − 1 × 2 = 10.", mistakes=[{"answer": 14, "feedback": "Subtract the second diagonal, don't add it."}])
    g = graph("box-g", "The two sides of the box are the matrix's columns: (a, 1) and (1, 2). **Slide a until the area is 7.**", x=[-0.8, 6.4], y=[-0.9, 4.2], gridX=1, gridY=1, params=[{"name": "a", "label": "a", "min": 1, "max": 5, "value": 1.5}],
              plots=[{"expr": "x/a", "color": MINT, "domain": ["0", "a"], "width": 4}, {"expr": "2x", "color": SKY, "domain": ["0", "1"], "width": 4}, {"expr": "2+(x-1)/a", "color": "mist", "domain": ["1", "a+1"]}, {"expr": "1+2(x-a)", "color": "mist", "domain": ["a", "a+1"]}],
              points=[{"x": "a", "y": "1", "color": AMBER, "drag": "a"}], readouts=[{"label": "area", "expr": "2*a-1", "digits": 1}], goal={"expr": "2*a-1", "equals": 7, "tolerance": 0.05, "text": "Area 7"}, explain="a × 2 − 1 × 1 = 7, so a = 4.")
    q4 = choice("flat", MX(2, 4, 1, 2) + " has a determinant of 2 × 2 − 4 × 1 = 0. What does it do to a photo?", ["Squashes it onto one line", "Leaves it as it is", "Makes it disappear at once to a dot"], "Both columns point the same way, so everything lands on the line through (2, 1). There's no undoing that.", ["Leaving it alone is " + MX(1, 0, 0, 1) + ", with determinant 1.", "Only all zeros would do that. Here there's still a line."])
    rule = cloze("rule", "A matrix's {{columns}} say where (1, 0) and (0, 1) land. Its {{determinant}}, ad − bc, says how many times bigger every {{area}} gets.", ["rows", "angle"], "Two landing spots tell you everything.")
    back = choice("answer", "Which four numbers turn a photo a quarter turn to the left?", [MX(0, -1, 1, 0), MX(-1, 0, 0, 1), MX(1, 0, 0, 1)], "(1, 0) lands on (0, 1), and (0, 1) lands on (−1, 0). Read the columns.", ["That sends (1, 0) to (−1, 0): a mirror image.", "That leaves everything alone."], label="Back to the photo", review=False)
    pool = last(
        choice("p1", "Where does " + MX(5, 2, 7, 1) + " send (1, 0)?", ["(5, 7)", "(5, 2)", "(2, 1)"], "The first column.", ["That's the first row. Read down.", "That's where (0, 1) goes."]), inp("p2", "What is the determinant of " + MX(3, 0, 0, 3) + "?", 9, "Three times as wide and three times as tall: 9 times the area."),
        choice("p3", MX(1, 0, 0, -1) + " does what to a picture?", ["Flips it upside down", "Turns it a quarter turn", "Shrinks it to half size"], "(0, 1) goes to (0, −1). Left and right stay.", ["A turn would move (1, 0) as well.", "The determinant is −1, so areas stay the same size."]),
        inp("p4", "A matrix has determinant 6. A logo of area 2 is sent through it. What's the new area?", 12, "2 × 6."), choice("p5", "Which matrix leaves every picture alone?", [MX(1, 0, 0, 1), MX(1, 1, 1, 1), MX(0, 0, 0, 0)], "Each arrow lands where it started.", ["Both arrows land on (1, 1): squashed flat.", "Everything lands on (0, 0)."]),
        choice("p6", "Where does " + MX(2, 0, 0, 3) + " send (4, 5)?", ["(8, 15)", "(6, 8)", "(8, 5)"], "4 × (2, 0) + 5 × (0, 3).", ["Multiply, don't add.", "The height triples too."]), tf("p7", "If a matrix has determinant 0, you can undo what it did.", False, "Many points land on the same spot, so you can't tell which one came from where."))
    C.lesson("picture", "How does a phone rotate a photo?", 10, "🖼️", "After this you can read a matrix by its columns, move points with it, and find how much it grows an area.",
             [p, s, q1, w, q2, d, q3, g, q4, rule, back] + pool,
             cards=[("matrix-columns", "What do the two columns of a 2 × 2 matrix tell you?", "Where **(1, 0)** lands and where **(0, 1)** lands. Every other point follows from those."), ("determinant", "What does the determinant ad − bc tell you?", "How many times bigger **areas** get. **0** means squashed flat. **Negative** means flipped.")])


# ------------------------------------------------------------------ 4. products
def twomoves(C):
    T, L = ((0, -1), (1, 0)), ((-1, 0), (0, 1))
    LT, TL = ((0, 1), (1, 0)), ((0, -1), (-1, 0))
    p = Scene("order", "Turn, mirror. Mirror, turn.", "Two grids with the letter F. One is turned and then mirrored, the other mirrored and then turned. They end up in different places.")
    XY = []
    for k, cx in enumerate((88, 252)):
        X, Y = plane(p, 2.2, p="a%d" % k, labels=False, px=72, cx=cx, cy=108); XY.append((X, Y))
        p.path("s%d" % k, shape(X, Y), "sand"); p.text("t%d" % k, cx, 216, ("turn, then mirror", "mirror, then turn")[k], 15, "mint")
    for k, ms in enumerate(((T, LT), (L, TL))):
        for j, m in enumerate(ms): p.path("m%d%d" % (k, j), shape(*XY[k], m), ("sky", "mint")[j], o=0)
    p.text("r", 170, 246, "", 16, "amber")
    p.frame("Two moves: a quarter **turn** left, and a left-right **mirror**. On the left, turn comes first. On the right, mirror does.")
    p.frame("After the first move of each…", mg(show("m00", "m10"), hide("s0", "s1")))
    p.frame("…and after the second. Same two moves, different endings! With numbers, 3 × 5 = 5 × 3. What went wrong?", mg(show("m01", "m11"), hide("m00", "m10"), {"r": {"text": "not the same"}}))
    q0 = tf("socks", "“Put on socks, then shoes” gives the same result as “shoes, then socks”.", False, "The order of two actions often matters. That's normal, not an error.", review=False)
    s = Scene("track", "Two moves in one matrix", "Following the arrows. Turn: (1, 0) goes to (0, 1), and the mirror leaves it there. Turn: (0, 1) goes to (−1, 0), and the mirror sends it to (1, 0).")
    s.text("h1", 70, 40, "start", 15, "mint"); s.text("h2", 170, 40, "turn", 15, "mint", o=0); s.text("h3", 274, 40, "then mirror", 15, "mint", o=0)
    for i, (row, c) in enumerate(((("(1, 0)", "(0, 1)", "(0, 1)"), "mint"), (("(0, 1)", "(−1, 0)", "(1, 0)"), "sky"))):
        for j, t in enumerate(row): s.text("c%d%d" % (i, j), (70, 170, 274)[j], 78 + 34 * i, t, 18, c, o=None if j == 0 else 0)
        for j in (1, 2): s.arrow("w%d%d" % (i, j), (100, 204)[j - 1], 72 + 34 * i, 36, 0, "slate", o=0)
    ids = matrix(s, "m", 170, 184, LT, 24, o=0); s.text("t", 70, 192, "both at once:", 15, "amber", o=0)
    s.frame("A turn and then a mirror is one combined move, so it has its own matrix. Follow the two arrows through **both** steps.")
    s.frame("The turn sends (1, 0) to (0, 1), and (0, 1) to (−1, 0).", show("h2", "c01", "c11", "w01", "w11"))
    s.frame("The mirror flips left and right. (0, 1) stays where it is, and (−1, 0) becomes (1, 0).", show("h3", "c02", "c12", "w02", "w12"))
    s.frame("Those landing spots are the columns of the combined matrix. Finding it is called **multiplying matrices**.", show("t", *ids))
    q1 = choice("other", "Mirror left and right first, then a quarter turn left. Where does (1, 0) end up?", ["(0, −1)", "(0, 1)", "(−1, 0)"], "The mirror sends it to (−1, 0). A quarter turn left takes “left” to “down”.", ["That's turn first, then mirror.", "That's after the mirror. Now turn it."])
    w = Scene("mult", "The quick way", "Working: to multiply two matrices, each entry of the answer is a row of the left one dotted with a column of the right one.")
    matrix(w, "a", 66, 66, ((1, 2), (3, 0)), 22, colors=("white", "white")); matrix(w, "b", 168, 66, ((4, 1), (5, 2)), 22); w.text("eq", 221, 74, "=", 22); matrix(w, "c", 278, 66, ((14, 5), (12, 3)), 22); w.text("f", 66, 122, "second", 13, "slate"); w.text("g", 168, 122, "first", 13, "slate")
    for k in ("c00", "c01", "c10", "c11"): w.ids[k]["o"] = 0
    ls = [w.text("l%d" % i, 170, 158 + 30 * i, t, 17, c, o=0) for i, (t, c) in enumerate((("(1, 2) · (4, 5) = 4 + 10 = 14", "mint"), ("(3, 0) · (4, 5) = 12 + 0 = 12", "mint"), ("(1, 2) · (1, 2) = 5,  (3, 0) · (1, 2) = 3", "sky")))]
    w.frame("There's a quick way with numbers. The move done **first** is written on the **right**, next to the thing it moves.")
    w.frame("Top left: dot the left matrix's first **row** with the right one's first **column**. (1, 2) · (4, 5) = 14.", show("c00", ls[0]))
    w.frame("Second row, same column: (3, 0) · (4, 5) = 12. That finishes the first column.", show("c10", ls[1]))
    w.frame("Then both rows with the second column: 5 and 3. Row by column, four dot products.", show("c01", "c11", ls[2]))
    q2 = inp("entry", "In " + MX(2, 1, 0, 3) + MX(5, 1, 4, 2) + ", what number goes in the top left?", 14, "(2, 1) · (5, 4) = 10 + 4 = 14.", mistakes=[{"answer": 10, "feedback": "Use the whole row and the whole column: 2 × 5 **plus** 1 × 4."}, {"answer": 11, "feedback": "Go down the second matrix's first column: 5, then 4."}])
    q3 = choice("four", "A quarter turn, done four times, multiplies out to…", [MX(1, 0, 0, 1), MX(0, 0, 0, 0), MX(0, -4, 4, 0)], "Back where you started. This “do nothing” matrix is called the **identity**.", ["The picture doesn't vanish.", "Repeating a move means multiplying, not adding."])
    u = Scene("undo", "Undoing", "Undoing a move is its inverse. To undo socks then shoes, take off the shoes and then the socks.")
    for i, (t, c) in enumerate((("socks on", "sand"), ("shoes on", "sky"))): u.chip("a%d" % i, 30 + 150 * i, 40, 128, 44, t, c, 17)
    for i, (t, c) in enumerate((("shoes off", "sky"), ("socks off", "sand"))): u.chip("b%d" % i, 30 + 150 * i, 130, 128, 44, t, c, 17, o=0)
    u.arrow("w1", 160, 62, 16, 0, "white"); u.arrow("w2", 160, 152, 16, 0, "white", o=0); u.text("r", 170, 220, "", 17, "amber")
    u.frame("The matrix that undoes another is its **inverse**. The inverse of a quarter turn left is a quarter turn right.")
    u.frame("To undo **two** moves, undo the last one first. Shoes come off before socks.", mg(show("b0", "b0t", "b1", "b1t", "w2"), {"r": {"text": "last on, first off"}}))
    q4 = choice("inverse", "A photo is made 2 times wider and 4 times taller. Which matrix undoes it?", [MX("\\tfrac12", 0, 0, "\\tfrac14"), MX(-2, 0, 0, -4), MX(4, 0, 0, 2)], "Half the width, a quarter of the height.", ["That flips it and makes it even bigger.", "That stretches it more."])
    q5 = order("undo-q", "You **wrap** a gift, put it in a **box**, then **tape** the box. Put the undoing in order.", ["Cut the tape", "Open the box", "Unwrap the gift"], "Last in, first out.", review=False)
    rule = cloze("rule", "Multiplying matrices means doing one move after another. The move done first goes on the {{right}}. Each entry is a {{row}} dotted with a {{column}}, and the {{order}} usually matters.", ["left", "size"], "One matrix for the whole trip.")
    back = choice("answer", "Turn-then-mirror and mirror-then-turn gave different pictures. Why is that no mistake?", ["Matrix products depend on order", "One of the moves was done wrong", "Mirrors can't be written as matrices"], "AB and BA are usually different.", ["Both were done right.", "The mirror's matrix is " + MX(-1, 0, 0, 1) + "."], label="Back to the two moves", review=False)
    pool = last(
        choice("p1", "A game character's arm: rotate it, then move the result with the body. If R is the arm's turn and B the body's, the product is…", ["BR", "RB", "B + R"], "First move on the right.", ["That does the body first.", "Doing moves in a row is multiplying."]), inp("p2", "A matrix that doubles areas is followed by one that triples them. How many times bigger do areas get?", 6, "Determinants multiply: 2 × 3."),
        choice("p3", "What undoes a mirror?", ["The same mirror again", "A quarter turn", "Nothing can"], "Flip twice and you're back.", ["That moves other points.", "Its determinant is −1, not 0, so it can be undone."]), inp("p4", "What's the bottom right entry of " + MX(1, 0, 2, 3) + MX(4, 1, 0, 5) + "?", 17, "(2, 3) · (1, 5) = 2 + 15."),
        tf("p5", "Doubling a picture's size and then turning it gives the same as turning it and then doubling.", True, "Growing evenly in every direction doesn't care about turning. Order **usually** matters, but not always."), choice("p6", "Any matrix times the identity gives…", ["the same matrix", "the identity", "0"], "Doing nothing changes nothing.", ["The other move still happens.", "The identity does nothing. It doesn't erase."]),
        choice("p7", "A quarter turn left, twice, is…", [MX(-1, 0, 0, -1), MX(1, 0, 0, 1), MX(0, -2, 2, 0)], "A half turn: right becomes left, and up becomes down.", ["That takes four of them.", "Repeating multiplies, it doesn't add."]))
    C.lesson("twomoves", "Does it matter which move comes first?", 10, "🔀", "After this you can combine two moves into one matrix, and undo them in the right order.",
             [p, q0, s, q1, w, q2, q3, u, q4, q5, rule, back] + pool,
             cards=[("matrix-product", "How do you find an entry of a matrix product AB?", "**Row of A dotted with column of B.** It means: do B first, then A."), ("inverse-order", "You do move A and then move B. How do you undo both?", "Undo **B first**, then A. Shoes come off before socks.")])


# ------------------------------------------------------------------ 5. systems
def tickets(C):
    p = Scene("box", "Count the adults", "A ticket stub: 10 tickets sold for 62 dollars. Adults 8, kids 5.")
    p.rect("t", 60, 34, 220, 132, "sand", r=14); p.text("a", 170, 72, "10 tickets sold", 19, "ink"); p.text("b", 170, 104, "total: $62", 19, "ink"); p.text("c", 170, 142, "adult $8 · kid $5", 16, "ink"); p.text("r", 170, 214, "", 17, "amber")
    p.frame("The till says 10 tickets sold, for \\$62 in all. Adults pay \\$8 and kids pay \\$5.")
    p.frame("Nobody wrote down who came. But the two numbers together already know.", {"r": {"text": "how many adults?"}})
    w = working("elim", "Make one letter vanish", "Working: a + k = 10 and 8a + 5k = 62. Five times the first is 5a + 5k = 50. Subtract: 3a = 12, so a = 4 and k = 6.", None,
                [("8a + 5k", "62"), ("a + k", "10"), ("5a + 5k", "50"), ("3a", "12"), ("a", "4,  so k = 6")],
                [("Two unknowns, two facts. 8a + 5k = 62 counts the money, and a + k = 10 counts the people.", 2), ("Multiply the second fact by 5, so that the k's match: 5a + 5k = 50.", 3), ("Now **subtract** it from the first. The k's vanish: 3a = 12.", 4), ("So a = 4, and the other 6 are kids. Check: 32 + 30 = 62. This is called **elimination**.", 5)], x=150, y=48, gap=42)
    q1 = inp("elim-q", "x + y = 9 and 3x + y = 19. Subtract the first from the second. What is x?", 5, "2x = 10, so x = 5 (and y = 4).", mistakes=[{"answer": 10, "feedback": "That's 2x."}, {"answer": 4, "feedback": "That's y."}])
    q2 = inp("coffee", "2 coffees and 1 muffin cost \\$11. 1 coffee and 1 muffin cost \\$7. What does a coffee cost, in dollars?", 4, "Take one order from the other: one coffee is 11 − 7 = 4. The muffin is \\$3.", unit="dollars", mistakes=[{"answer": 3, "feedback": "That's the muffin."}])
    q3 = inp("cows", "A farm has chickens and cows: 7 heads and 20 legs. How many cows?", 3, "If all 7 were chickens, there'd be 14 legs. The 6 extra legs come two per cow: 3 cows.", mistakes=[{"answer": 4, "feedback": "4 cows and 3 chickens make 22 legs."}, {"answer": 5, "feedback": "5 cows have 20 legs with no chickens at all."}])
    s = Scene("trouble", "When two facts aren't two", "First, 2a + 2b = 14 next to a + b = 7, the same line. Then a + b = 7 next to a + b = 9, two parallel lines that never meet.")
    X, Y = s.axes("a", (0, 10), (0, 10), range(0, 11, 2), range(0, 11, 2), x0=44, x1=226, y0=214, y1=32, xname="a", yname="b")
    s.path("l1", ln(X, Y, 0, 7, lambda v: 7 - v), "mint", line=4); s.path("l2", ln(X, Y, 0, 7, lambda v: 7 - v), "sky", line=1.8); s.path("l3", ln(X, Y, 0, 9, lambda v: 9 - v), "sky", line=4, o=0)
    s.text("t1", 236, 66, "a + b = 7", 15, "mint", anchor="start"); s.text("t2", 236, 92, "2a + 2b = 14", 14, "sky", anchor="start"); s.text("t3", 236, 92, "a + b = 9", 15, "sky", anchor="start", o=0); s.text("r", 236, 130, "one line", 15, "amber", anchor="start")
    s.frame("Sometimes the second fact is no help. “2 of each cost \\$14” is just “1 of each costs \\$7” said twice. **Endless** answers fit.")
    s.frame("Or the facts fight: one receipt says a + b is 7, another says 9. The lines are parallel. **No** answer fits.", mg(hide("l2", "t2"), show("l3", "t3"), {"r": {"text": "never meet"}}))
    s.frame("Put the numbers beside the letters in a matrix. In both cases its **determinant is 0**. If it isn't 0, there's exactly one answer.", {"r": {"text": "1 − 1 = 0"}})
    q4 = choice("howmany", "3x + 6y = 12 and x + 2y = 4. How many answers?", ["Endlessly many", "None at all", "Exactly one"], "The first is 3 times the second. Determinant: 3 × 2 − 6 × 1 = 0.", ["They'd have to disagree. These two agree completely.", "That needs two different facts."])
    g = graph("par", "The dashed line is x + y = 6. Yours starts at height 3. **Tilt your line until the two have no answer in common.**", x=[-1, 8], y=[-3, 8], gridX=1, gridY=1, params=[{"name": "m", "label": "slope", "min": -2, "max": 1, "value": 0.5}],
              plots=[{"expr": "6-x", "color": "mist", "dashed": True}, {"expr": "3+m*x", "color": MINT}], points=[{"x": "3/(m+1.000001)", "y": "3+m*3/(m+1.000001)", "color": AMBER}], readouts=[{"label": "slope", "expr": "m", "digits": 2}],
              goal={"expr": "m", "equals": -1, "tolerance": 0.015, "text": "Never meet"}, explain="At slope −1 the lines are parallel. Just before that, the crossing races off toward infinity.")
    c = Scene("scan", "Seeing inside", "A 2 by 2 grid of hidden numbers. The rows add to 7 and 4, the columns to 6 and 5, and one diagonal to 8. Together they force 5, 2, 1 and 3.")
    for i, (x, y) in enumerate(((96, 40), (162, 40), (96, 106), (162, 106))): c.rect("c%d" % i, x, y, 62, 62, "slate", r=8, o=.7); c.text("n%d" % i, x + 31, y + 39, "?", 24)
    c.text("r1", 262, 78, "→ 7", 18, "mint"); c.text("r2", 262, 144, "→ 4", 18, "mint"); c.text("k1", 127, 194, "6", 18, "sky"); c.text("k2", 193, 194, "5", 18, "sky"); c.path("dg", "M88 32L232 176", "amber", line=2.5, o=0); c.text("d", 244, 194, "8", 18, "amber", o=0); c.text("r", 170, 238, "", 16, "amber")
    c.frame("A CT scanner does this too. It can't see inside you. It sends X-rays through, and each one reports only a **total** along its path.")
    c.frame("Here are the totals for a tiny body of 4 cells. Rows and columns alone leave several answers.")
    c.frame("Add one diagonal, 8, and just one fits: 5, 2, 1, 3. Real scans solve hundreds of thousands of unknowns this way.", mg(show("d"), {"dg": {"o": .45}, "n0": {"text": "5"}, "n1": {"text": "2"}, "n2": {"text": "1"}, "n3": {"text": "3"}, "r": {"text": "many shadows, one picture"}}))
    q5 = inp("scan-q", "Three hidden weights: A + B = 10, B + C = 7, and A + B + C = 12. What is C?", 2, "A + B is 10 of the 12.", mistakes=[{"answer": 5, "feedback": "That's B."}])
    rule = cloze("rule", "Two unknowns need two {{different}} facts. Scale one so that a letter matches, then {{subtract}} to make it vanish. If the determinant is {{0}}, there isn't exactly one answer.", ["large", "divide", "1"], "One letter at a time.")
    back = choice("answer", "10 tickets, \\$62, adults \\$8 and kids \\$5. A shortcut: if all 10 were kids, the till would have \\$50. So the number of adults is…", ["12 ÷ 3 = 4", "12 ÷ 8, so 1 or 2", "62 ÷ 8, about 8"], "Each adult instead of a kid adds \\$3. The missing \\$12 is 4 of them.", ["Each swap adds 3 dollars, not 8.", "That ignores the kids."], label="Back to the till", review=False)
    pool = last(
        inp("p1", "x + y = 12 and x − y = 2. What is x?", 7, "Add the two: 2x = 14."), inp("p2", "3 pens and 2 pads cost \\$12. 3 pens and 1 pad cost \\$9. How many dollars is a pad?", 3, "One extra pad, \\$3 more.", unit="dollars"),
        choice("p3", "x + y = 5 and x + y = 8. How many answers?", ["None", "One", "Endless"], "The same sum can't be both.", ["No pair makes both 5 and 8.", "They'd have to say the same thing."]), inp("p4", "A bat and a ball cost \\$110. The bat costs \\$100 more than the ball. How many dollars is the ball?", 5, "Ball b, bat b + 100: 2b + 100 = 110. The tempting answer is 10.", unit="dollars", mistakes=[{"answer": 10, "feedback": "Then the bat would be 110, and together they'd be 120."}]),
        inp("p5", "Bikes and trikes: 6 riders, 14 wheels. How many trikes?", 2, "6 bikes would have 12 wheels, and there are 2 more."), choice("p6", "To find 3 unknowns, how many different facts do you usually need?", ["3", "2", "1"], "One for each unknown.", ["Two leave one unknown free.", "One can't pin down three."]),
        choice("p7", "Which second fact helps with x + 3y = 10?", ["2x + 3y = 14", "2x + 6y = 20", "3x + 9y = 30"], "It's new. The others are the first one, scaled.", ["That's the first fact doubled.", "That's the first fact tripled."]))
    C.lesson("tickets", "How many adults bought a ticket?", 9, "🎟️", "After this you can solve two facts with two unknowns, and tell when they don't have one answer.",
             [p, w, q1, q2, q3, s, q4, g, c, q5, rule, back] + pool,
             cards=[("elimination", "How do you solve a + k = 10 and 8a + 5k = 62?", "**Make one letter vanish.** Five times the first is 5a + 5k = 50. Subtract: 3a = 12, so a = 4 and k = 6."), ("no-one-answer", "When do two equations with two unknowns *not* have exactly one answer?", "When the lines are **parallel**: the same fact twice (endless answers) or two that clash (none). The determinant is 0.")])


# ------------------------------------------------------------------ 6. steady states
def ranking(C):
    pos = {"A": (90, 58), "B": (250, 58), "C": (170, 178)}
    def web(sc, nums=None):
        sc.path("ab", arrowline(118, 58, 221, 58), "slate", line=3); sc.path("ac", arrowline(104, 83, 151, 154), "slate", line=3); sc.path("bc", arrowline(236, 84, 191, 152), "slate", line=3)
        sc.path("ca", "M143 188Q50 170 78 90" + seg((69, 96), (78.5, 88), (84, 100)), "slate", line=3)
        for k, c in zip("ABC", ("mint", "sky", "sand")): sc.ball(k, *pos[k], r=27, color=c, text=(k if nums is None else str(nums["ABC".index(k)])), size=20)
    p = Scene("web", "Three pages", "Three web pages. A links to B and to C. B links to C. C links to A.")
    web(p); p.text("r", 170, 240, "", 16, "amber")
    p.frame("Three web pages. A links to B and C. B links to C. C links back to A.")
    p.frame("Thousands of pages match your search. Which one goes on top? The founders of Google had an idea: let the **links** vote.", {"r": {"text": "which page matters most?"}})
    s = Scene("surf", "A crowd of clickers", "120 people start with 40 on each page. After each click the numbers change: 40, 20, 60, then 60, 20, 40, and they settle at 48, 24, 48.")
    web(s, (40, 40, 40)); s.text("la", 90, 22, "A", 15, "mint"); s.text("lb", 250, 22, "B", 15, "sky"); s.text("lc", 214, 192, "C", 15, "sand", anchor="start"); s.text("r", 170, 240, "start: 40 each", 16, "amber")
    st = lambda a, b, c, t: {"A": {"text": str(a)}, "B": {"text": str(b)}, "C": {"text": str(c)}, "r": {"text": t}}
    s.frame("Imagine 120 people, 40 on each page. Every minute, each clicks a random link on their page.")
    s.frame("A's 40 split: 20 go to B and 20 to C. All of B's 40 go to C, and all of C's go to A. Now it's 40, 20, 60.", st(40, 20, 60, "after 1 click"))
    s.frame("Again: C's 60 go to A. A's 40 split. B's 20 go to C, making 20 + 20 = 40.", st(60, 20, 40, "after 2 clicks"))
    s.frame("Keep going, and it wobbles less and less. It settles at **48, 24, 48**. People still click, but the numbers stop changing.", st(48, 24, 48, "after many clicks"))
    s.frame("That's a **steady state**, and it's the ranking. A gets only one link, but it comes from C, a page that matters.")
    q1 = inp("check", "Check it: 48, 24, 48. After one more click, how many are on C? (Half of A, plus all of B.)", 48, "24 + 24 = 48. Nothing changes, though everybody moved.", mistakes=[{"answer": 72, "feedback": "Only half of A's people go to C."}])
    q2 = inp("vans", "Rental vans: each week half of the city's vans end up at the airport, and all of the airport's go back to the city. In the steady state the airport has half as many as the city. Of 90 vans, how many are in the city?", 60, "60 and 30. Check: half of 60 leaves and 30 come back.", mistakes=[{"answer": 45, "feedback": "The city should have twice as many as the airport."}])
    w = working("eig", "The list the matrix can't move", "Working: the matrix with rows 2, 1 and 1, 2 sends (1, 0) to (2, 1), which has turned, but sends (1, 1) to (3, 3), three times as long in the same direction.", "stretch: columns (2, 1) and (1, 2)",
                [("(1, 0)", "(2, 1)  turned"), ("(1, 1)", "(3, 3) = 3 × (1, 1)"), ("(1, −1)", "(1, −1) = 1 × (1, −1)")],
                [("A matrix usually **turns** an arrow. With these columns, (1, 0) lands on (2, 1): a new direction.", 1), ("But a few arrows keep their direction. (1, 1) lands on (3, 3), just 3 times as long.", 2), ("Such an arrow is an **eigenvector**, and its stretch, 3, is its **eigenvalue**. *Eigen* is German for “own”.", 3),
                 ("One click is a matrix too. The ranking 48, 24, 48 is its eigenvector with eigenvalue **1**: it comes out unchanged.", 3)], x=112, sign="→", size=18, gap=42)
    q3 = choice("eig-q", MX(3, 1, 0, 2) + " sends (1, −1) to (2, −2). So (1, −1) is…", ["an eigenvector with eigenvalue 2", "an eigenvector with eigenvalue 3", "not an eigenvector"], "Same direction, twice as long.", ["3 is where (1, 0) goes: it's a different eigenvector's stretch.", "It kept its direction, so it is one."])
    g = graph("eig-g", "The sky arrow goes into the matrix with columns (2, 1) and (1, 2). The mint one comes out. **Turn the first until both point the same way.**", x=[-0.6, 3.6], y=[-0.5, 3.1], gridX=1, gridY=1, params=[{"name": "t", "label": "angle", "min": 2, "max": 85, "value": 10, "step": 1, "digits": 0}],
              plots=[{"expr": "x*(cos(t*pi/180)+2*sin(t*pi/180))/(2*cos(t*pi/180)+sin(t*pi/180))", "color": MINT, "domain": ["0", "2*cos(t*pi/180)+sin(t*pi/180)"], "width": 4}, {"expr": "x*tan(t*pi/180)", "color": SKY, "domain": ["0", "cos(t*pi/180)"], "width": 4}],
              points=[{"x": "2*cos(t*pi/180)+sin(t*pi/180)", "y": "cos(t*pi/180)+2*sin(t*pi/180)", "color": MINT, "label": "out"}, {"x": "cos(t*pi/180)", "y": "sin(t*pi/180)", "color": SKY, "label": "in"}],
              readouts=[{"label": "in", "expr": "t", "digits": 0, "unit": "°"}, {"label": "out", "expr": "atan2(cos(t*pi/180)+2*sin(t*pi/180),2*cos(t*pi/180)+sin(t*pi/180))*180/pi", "digits": 0, "unit": "°"}], goal={"expr": "t", "equals": 45, "tolerance": 0.5, "text": "Same direction"}, explain="45° is the direction of (1, 1), the eigenvector. It comes out 3 times as long.")
    q4 = choice("power", "You put a random arrow through the matrix with columns (2, 1) and (1, 2), again and again. Which direction does it drift toward?", ["(1, 1), the one that is stretched most", "(1, −1), the one that is stretched least", "It never settles"], "The part along (1, 1) triples every time and drowns out the rest. That's why the clicks settled, too.", ["That part stays the same size while the other triples.", "The biggest stretch wins in the end."])
    q5 = choice("spam", "A cheat makes 1,000 junk pages that all link to his shop. Why doesn't that work well?", ["Nobody visits the junk pages, so their votes weigh little", "Links from new pages are banned until they're a year old", "1,000 pages is too few. A million would do it"], "A vote counts for as much as the page that casts it. (Real search engines now use many other signals as well.)", ["No ban is needed: unvisited pages have few people to send on.", "Even a million empty pages carry little weight."], review=False)
    rule = cloze("rule", "Repeat the same step and many systems settle into a {{steady}} state. An arrow that a matrix only stretches is an {{eigenvector}}, and the stretch is its {{eigenvalue}}.", ["random", "determinant"], "Moving, yet unchanged.")
    back = choice("answer", "In the steady state A and C tie at 48, though C gets two links and A only one. Why?", ["A's one link brings everyone from a busy page", "A has the most links going out", "It's a coincidence of starting with 40 each"], "All of C's visitors go on to A.", ["Links out don't raise your own score.", "Any start settles to the same shares."], label="Back to the search", review=False)
    pool = last(
        inp("p1", "A matrix sends (2, 1) to (10, 5). What is the eigenvalue?", 5, "5 times as long, same direction."), choice("p2", "Which arrow is an eigenvector of " + MX(4, 0, 0, 7) + "?", ["(1, 0)", "(1, 1)", "(2, 3)"], "It lands on (4, 0): same direction.", ["It lands on (4, 7): turned.", "It lands on (8, 21): turned."]),
        inp("p3", "Each year 100 renters in a town buy a home, and 1 in 20 owners goes back to renting. When the number of owners holds steady, how many owners are there?", 2000, "100 is 1 in 20 of 2,000. The flows match, so nothing changes."),
        tf("p4", "In a steady state, nobody moves.", False, "People move, but as many arrive as leave."), choice("p5", "A quarter turn has no eigenvectors among ordinary arrows. Why?", ["It turns every arrow", "It makes every arrow longer", "Its determinant is 0"], "None keeps its direction.", ["Lengths stay the same.", "Its determinant is 1."]),
        choice("p6", "An animal's population is multiplied by the same matrix each year. Its biggest eigenvalue is 0.9. In the long run it…", ["shrinks 10% a year", "grows 90% a year", "stays steady"], "The biggest stretch takes over, and this one is less than 1.", ["Multiplying by 0.9 makes it smaller.", "That needs an eigenvalue of 1."]),
        choice("p7", "Page D gets a single link, from the most visited page on the web, which has only that one link. D ranks…", ["very high", "very low", "exactly average"], "It gets all of that page's visitors.", ["One link can be worth a million others.", "Its rank depends on who links to it."]))
    C.lesson("ranking", "How does a search engine rank pages?", 10, "🔎", "After this you can find where a repeated step settles, and say what an eigenvector is.",
             [p, s, q1, q2, w, q3, g, q4, q5, rule, back] + pool,
             cards=[("eigenvector", "What is an eigenvector?", "An arrow that a matrix **stretches without turning**. The stretch is its eigenvalue."), ("steady-state", "What is a steady state?", "Things keep moving, but the totals **stop changing**, because as much comes in as goes out.")])


# ------------------------------------------------------------------ 7. gradients
def hill(C):
    p = Scene("map", "Straight up, by map", "A map of a hill drawn as rings of equal height, with a hiker at one side.")
    def rings(sc, cx=170, cy=122, n=5):
        for i in range(n): sc.path("k%d" % i, "M{} {}A{} {} 0 1 1 {} {}A{} {} 0 1 1 {} {}Z".format(f1(cx - 26 * (i + 1) * 1.05), cy, f1(27.3 * (i + 1)), 20 * (i + 1), f1(cx + 27.3 * (i + 1)), cy, f1(27.3 * (i + 1)), 20 * (i + 1), f1(cx - 27.3 * (i + 1)), cy), "slate", line=2)
    rings(p); p.path("top", poly((170, 112), (178, 128), (162, 128)), "amber"); p.ball("me", 252, 178, 8, "mint"); p.text("m", 304, 208, "you", 15, "mint"); p.text("r", 170, 246, "", 16, "amber")
    p.frame("A hill on a map. Each ring joins points of the **same height**. You're on the slope, in thick fog.")
    p.frame("You can only feel the ground under your feet. Which way is steepest?", {"r": {"text": "which way is up?"}})
    s = Scene("two", "Two slopes are enough", "From your spot, a step east climbs 3 and a step north climbs 4. The arrow (3, 4) points up the steepest way, with slope 5.")
    X, Y = plane(s, 5, labels=False, px=100, cx=124, cy=124)
    s.path("e", arrowline(X(0), Y(0), X(3), Y(0)), "mint", line=5); s.path("n", arrowline(X(0), Y(0), X(0), Y(4)), "sky", line=5, o=0); s.path("gr", arrowline(X(0), Y(0), X(3), Y(4)), "amber", line=6, o=0); s.path("fl", seg((X(-4), Y(3)), (X(4), Y(-3))), "white", line=2.5, o=0); s.ball("me", X(0), Y(0), 7, "white")
    s.text("t1", 240, 70, "east: 3", 16, "mint", anchor="start"); s.text("t2", 240, 96, "north: 4", 16, "sky", anchor="start", o=0); s.text("t3", 240, 130, "steepest: 5", 16, "amber", anchor="start", o=0); s.text("t4", 240, 164, "flat this way", 15, anchor="start", o=0)
    s.frame("Feel two directions. One step **east** climbs 3 feet.")
    s.frame("One step **north** climbs 4. Each is a slope with the other direction held still: a **partial derivative**.", show("n", "t2"))
    s.frame("Put them together as an arrow: (3, 4). It's the **gradient**, and it points the steepest way up. Its length, √(9 + 16) = **5**, is how steep that is.", show("gr", "t3"))
    s.frame("At a right angle to it, the ground is **flat**. That's the direction of the map's ring.", show("fl", "t4"))
    q1 = inp("steep", "East climbs 5 feet a step, and north climbs 12. How many feet a step is the steepest climb?", 13, "√(25 + 144) = 13.", unit="feet", mistakes=[{"answer": 17, "feedback": "The parts are the short sides of a right triangle. Use Pythagoras."}])
    q2 = choice("down", "The gradient at your spot is (2, −1). Water spilled there runs toward…", ["(−2, 1)", "(2, −1)", "(1, 2)"], "Water takes the steepest way **down**: the exact opposite.", ["That's the steepest way up.", "That's a right angle to it: level ground."])
    w = working("partial", "One letter at a time", "Working: for h = x squared times y, treating y as a plain number gives 2xy, and treating x as a plain number gives x squared. At (3, 2) these are 12 and 9.", "h = x^2 × y",
                [("hold y still", "2x × y"), ("hold x still", "x^2"), ("at (3, 2)", "(12, 9)")],
                [("With a formula it's just as easy. To see how h changes with x, pretend y is a plain number, like 7.", 0), ("The slope of 7x² is 7 × 2x. So here it's y × 2x.", 1), ("Now hold x still. The slope of 9 × y is 9, so here it's x².", 2), ("At x = 3, y = 2 the gradient is (2 × 3 × 2, 3²) = (12, 9).", 3)], x=136, sign="→")
    q3 = choice("partial-q", "f = x² + 5y. What is its gradient at (3, 1)?", ["(6, 5)", "(9, 5)", "(6, 6)"], "2x = 6 with y held still, and 5 with x held still.", ["9 is x² itself. Its slope is 2x.", "The slope in y is just 5: the 6 from x doesn't join it."])
    d = Scene("learn", "Rolling downhill to learn", "A bowl-shaped curve of error. A ball at the left steps down along the slope, with smaller steps near the bottom.")
    X, Y = d.axes("a", (0, 8), (0, 18), range(0, 9, 2), range(0, 19, 6), x0=44, x1=318, y0=206, y1=24, xname="one setting", yname="error")
    f = lambda v: (v - 4) ** 2
    d.path("c", curve(X, Y, f, 0, 8), "mint", line=4)
    at = [0, 2, 3, 3.5]; d.dots("tr", [[f1(X(v)), f1(Y(f(v)))] for v in at[:-1]], 3, 5, "slate", o=0); d.ball("b", X(0), Y(16), 10, "amber"); d.text("t", 181, 60, "", 16, "amber")
    d.frame("Now flip the goal: go **down**. An AI model starts with random settings and a big error. The error is its hill.")
    d.frame("It checks the slope and takes a step downhill. Steep ground means a big step.", {"b": {"x": f1(X(2)), "y": f1(Y(4))}, "t": {"text": "step 1"}})
    d.frame("Again and again, with smaller steps as the ground levels off.", mg(show("tr"), {"b": {"x": f1(X(3.5)), "y": f1(Y(.25))}, "t": {"text": "step 3"}}))
    d.frame("This is **gradient descent**. Real models do it with billions of settings at once. The gradient is just a longer list.")
    q4 = inp("step", "The error is x², and you're at x = 5, where the slope is 10. You move by 0.1 × the slope, downhill. What's your new x?", 4, "5 − 0.1 × 10 = 4. The error drops from 25 to 16.", mistakes=[{"answer": 6, "feedback": "That's uphill. The slope is positive, so go left."}, {"answer": -5, "feedback": "Take a tenth of the slope, not all of it."}])
    g = graph("rate", "You stand at x = 7. The next step is (step size) × slope, downhill. **Pick the step size that lands you at the very bottom.** Then try a bigger one.", x=[-2.6, 8.6], y=[-2, 21], gridX=1, gridY=5, params=[{"name": "r", "label": "step size", "min": 0.05, "max": 1, "value": 0.1}],
              plots=[{"expr": "(x-3)^2", "color": MINT}], points=[{"x": "7", "y": "16", "color": "mist", "label": "you"}, {"x": "7-8*r", "y": "(4-8*r)^2", "color": AMBER, "label": "next"}], readouts=[{"label": "next x", "expr": "7-8*r", "digits": 1}], goal={"expr": "r", "equals": 0.5, "tolerance": 0.01, "text": "Land at the bottom"},
              explain="The slope at 7 is 8, and the bottom is 4 away. Smaller steps are slow. At 1 you jump clean over to x = −1, just as high as before, and never settle.")
    rule = cloze("rule", "Hold every letter but one still, and you get a {{partial}} derivative. All of them together are the {{gradient}}, which points the steepest way {{up}}.", ["total", "determinant", "down"], "A list of slopes, read as an arrow.")
    back = choice("answer", "You feel +3 a step east and +4 a step north. Which way is steepest?", ["Between them, a bit nearer north", "Due north, since 4 beats 3", "Due east"], "The arrow (3, 4) climbs 5 a step, more than either alone.", ["Leaning toward east as well climbs even faster.", "East is the gentler of the two."], label="Back to the fog", review=False)
    pool = last(
        inp("p1", "A gradient is (6, 8). How steep is the steepest way up?", 10, "√(36 + 64)."), choice("p2", "Walking along a ring on a hiking map, your height…", ["stays the same", "rises as fast as possible", "falls slowly"], "That's what a ring is.", ["That's straight across the rings.", "The ring joins equal heights."]),
        choice("p3", "Where the rings on a map are packed close together, the hill is…", ["steep", "flat", "high"], "A lot of height in a short distance.", ["There the rings are far apart.", "Rings say how fast height changes. The numbers on them say how high."]), choice("p4", "At the very top of a smooth hill, the gradient is…", ["(0, 0)", "as large as it gets", "pointing straight up"], "Flat in every direction. That's how you find a top or a bottom.", ["It's largest on the steep sides.", "It points along the map, not into the sky."]),
        inp("p5", "f = 4x + 7y. If x goes up by 1 and y stays, how much does f go up?", 4, "That's the partial derivative in x."), choice("p6", "f = x × y. Its gradient at (2, 5) is…", ["(5, 2)", "(2, 5)", "(10, 10)"], "Hold y at 5: the slope in x is 5. Hold x at 2: it's 2.", ["They swap: x's slope is y.", "10 is f itself."]),
        tf("p7", "Gradient descent always finds the lowest point there is.", False, "It can stop in a small dip and miss a deeper valley beyond the next ridge."))
    C.lesson("hill", "Which way is up, in the fog?", 10, "⛰️", "After this you can find a gradient, and say how a computer rolls downhill to learn.",
             [p, s, q1, q2, w, q3, d, q4, g, rule, back] + pool,
             cards=[("gradient", "What is a gradient?", "The list of **partial derivatives**, read as an arrow. It points the steepest way **up**, and its length is how steep."), ("gradient-descent", "How does gradient descent work?", "Measure the slope, take a step **downhill**, repeat. It's how AI models shrink their error.")])


# ------------------------------------------------------------------ 8. review
def dimensions_mix(C):
    p = Scene("depot", "The delivery drones", "A drone carrying a parcel over a grid of streets.")
    X, Y = plane(p, 5, labels=False, px=104, cy=120); p.ids["aax"]["o"] = 0; p.rect("bd", 146, 62, 48, 20, "slate", r=8); p.path("ar", "M128 58H152M188 58H212", "white", line=4); p.path("st", "M170 82V96", "white", line=2); p.rect("pk", 154, 96, 32, 26, "sand", r=4); p.ball("h", X(3), Y(-3), 9, "mint"); p.text("r", 170, 248, "a day at the drone depot", 15)
    p.frame("A day at the drone depot. Wind, orders, camera pictures and a fleet that has to be in the right place.")
    p.frame("Every question uses this unit: arrows, dot products, matrices, two facts at once, steady states and gradients.")
    qs = [
        choice("wind", "The drone's own speed is (−10, 30). The wind is (10, 10). How does it move over the ground?", ["(0, 40)", "(20, 40)", "(−20, 20)"], "Add the parts.", ["−10 + 10 is 0.", "Add the wind, don't subtract it."]),
        inp("dist", "A house is 9 blocks east and 12 blocks north. How many blocks is it as the drone flies?", 15, "√(81 + 144) = √225.", unit="blocks"),
        inp("weigh", "The parcels weigh (2, 5, 1) pounds, and you carry (3, 1, 4) of each. What's the load, in pounds?", 15, "6 + 5 + 4: a dot product.", unit="pounds"),
        choice("camera", "The camera is mounted upside down. Which matrix turns its pictures by half a turn?", [MX(-1, 0, 0, -1), MX(0, -1, 1, 0), MX(1, 0, 0, -1)], "Right goes to left, and up goes to down.", ["That's a quarter turn.", "That only flips up and down, like a mirror. Left and right stay."]),
        inp("zoom", "Zooming uses " + MX(3, 0, 0, 2) + ". A roof covers 5 square inches of the picture before. How many after?", 30, "The determinant is 6, and 5 × 6 = 30."),
        inp("fleet", "Big and small drones: 8 in all. Big ones carry 5 parcels, small ones 2. Together they carry 25. How many are big?", 3, "All small would carry 16. The 9 extra come 3 at a time.", mistakes=[{"answer": 5, "feedback": "That's the small ones."}]),
        inp("steady", "Every night a fifth of the North depot's drones end up South, and 12 of South's end up North. When nothing changes any more, how many are North?", 60, "A fifth must equal 12.", review=False),
        choice("signal", "The radio signal grows by 4 per block east and drops by 3 per block north. Which direction gains signal fastest?", ["(4, −3)", "(4, 3)", "(3, 4)"], "That's the gradient. It gains 5 per block that way.", ["North loses signal, so go south.", "That one is flat: 12 − 12 = 0."], review=False),
    ]
    pool = last(
        inp("p1", "How long is (8, 15)? (64 + 225 = 289 = 17²)", 17, "√289."), choice("p2", "Two arrows have a dot product of 0. They are…", ["at a right angle", "pointing the same way", "both zero long"], "Nothing in common.", ["Then it would be as large as possible.", "They can be any length."]),
        choice("p3", "The first column of a matrix tells you…", ["where (1, 0) lands", "where (0, 1) lands", "the area"], "And the second column does the same for (0, 1).", ["That's the second column.", "That's the determinant."]), inp("p4", "x + y = 20 and x − y = 6. What is x?", 13, "2x = 26."),
        tf("p5", "For matrices, AB always equals BA.", False, "Order usually matters."), inp("p6", "A matrix sends (1, 2) to (4, 8). What's the eigenvalue?", 4, "4 times as long, same direction."), choice("p7", "To make an error smaller, a computer steps…", ["against the gradient", "along the gradient", "at a right angle to it"], "The gradient points up.", ["That makes the error grow.", "That keeps the error the same."]))
    C.lesson("dimensions-mix", "The drone depot", 7, "📦", "A mixed review. After this you can pick the right tool for problems with many numbers.", [p] + qs + pool)


def build(C):
    C.unit("dimensions", "Many numbers at once", "Arrows, grids of numbers, and problems with several unknowns.")
    for f in (crosswind, taste, picture, twomoves, tickets, ranking, hill, dimensions_mix): f(C)
