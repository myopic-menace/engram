"""Unit 4 · Letters for numbers: formulas, simplifying, equations, rearranging, inequalities."""
from kit import *


def note(sc, id, x, y, text, o=None, color="mint", size=13, anchor="start"):
    return sc.text(id, x, y, text, size, color, anchor=anchor, o=o)


# ------------------------------------------------------------------ 1. the plumber's quote
def plumber(C):
    p = Scene("quote", "A price with two parts", "A 50 dollar call-out card, then a 40 dollar card for each of three hours.")
    p.chip("fee", 40, 52, 260, 50, "$50 to come out", "sand", 18)
    for i in range(3):
        p.chip("h%d" % i, 40 + i * 90, 126, 80, 46, "$40", "mint", 18)
        p.text("l%d" % i, 80 + i * 90, 192, "hour %d" % (i + 1), 13)
    p.text("r", 170, 234, "a 3-hour job: 50 + 40 + 40 + 40", 16)
    p.frame("A plumber charges **\\$50** to come out, plus **\\$40** for every hour of work.")
    p.frame("A 1-hour job, a 3-hour job, an all-day job: each has its own price. Is there one way to write the price of **any** job?", {"r": {"text": "any job: 50 + 40 × the hours"}})

    t = Scene("table", "One number changes", "Three jobs worked out, then the same sum with a letter h for the hours.")
    ids = t.eqlines("l", 108, 52, [("1 hour", "50 + 40 × 1 = 90"), ("2 hours", "50 + 40 × 2 = 130"), ("3 hours", "50 + 40 × 3 = 170")], size=18, gap=38, shown=3, sign="→")
    t.text("f", 170, 204, "", 24, "amber")
    t.frame("Work out a few jobs. Each time it's the same sum, and only one number changes: the **hours**.")
    t.frame("Put a letter where that number goes. Call the hours **h**: the cost is 50 + 40 × h. A letter that stands for a number is called a **variable**.", {"f": {"text": "cost = 50 + 40 × h"}})
    t.frame("The × sign is dropped next to a letter: **50 + 40h**. “40h” means 40 times h. It doesn't mean forty-something.", {"f": {"text": "cost = 50 + 40h"}})

    q1 = inp("eval", "Cost = 50 + 40h. What does a **{=h}-hour** job cost?", "=50+40*h", "40 × {=h} = {=40*h}. Then add the 50: {=50+40*h}.", vars={"h": [2, 4, 5]}, unit="dollars",
             mistakes=[{"answer": "=90*h", "feedback": "Multiply first: 40 × {=h}. Then add the 50 once."}])
    q2 = choice("meaning", "In the formula 50 + 40h, what does **40h** mean?", ["40 multiplied by h", "40 plus h", "A two-digit number that starts with 4"],
                "A number written right next to a letter is multiplied by it.", ["Adding is always written with a + sign.", "The h is a separate number, not a digit."])

    w = Scene("write", "Writing your own", "A gym's price in two parts: 30 dollars to join and 25 dollars every month.")
    w.chip("a", 36, 64, 124, 54, "30", "sand", 24)
    w.chip("b", 180, 64, 124, 54, "25 × m", "mint", 24)
    w.text("pl", 170, 100, "+", 26)
    w.text("la", 98, 142, "paid once", 14)
    w.text("lb", 242, 142, "paid every month", 14)
    w.text("r", 170, 208, "", 26, "amber")
    w.frame("Most real prices have the same two pieces: a **fixed** part you pay no matter what, and a part that grows with **how many**.")
    w.frame("A gym costs \\$30 to join, then \\$25 a month. After m months you've paid **30 + 25m**.", {"r": {"text": "cost = 30 + 25m"}})

    q3 = choice("taxi-f", "A taxi charges \\$3 to get in, plus \\$2 for every mile. Which formula gives the fare for m miles?", ["3 + 2m", "2 + 3m", "5m"],
                "\\$3 once, and \\$2 for each of the m miles.", ["That charges \\$3 for every mile and \\$2 to get in.", "That charges \\$5 for every mile and nothing to get in."])
    q4 = inp("taxi", "Fare = 3 + 2m. What is the fare for **{=m} miles**?", "=3+2*m", "2 × {=m} = {=2*m}. Then add 3: {=3+2*m}.", vars={"m": [4, 6, 10]}, unit="dollars", review=False)

    d = Scene("dist", "Formulas you already use", "Distance equals speed times time, written d = st, then worked out for 60 miles an hour and 3 hours.")
    d.text("a", 170, 74, "d = st", 34)
    d.text("b", 170, 112, "distance = speed × time", 15)
    d.text("c", 170, 190, "d = 60 × 3 = 180 miles", 22, "mint", o=0)
    d.frame("You already use formulas with letters. Distance = speed × time is written **d = st**. Two letters side by side are multiplied.")
    d.frame("At 60 miles an hour for 3 hours: d = 60 × 3 = **180 miles**. Swapping letters for numbers like this is called **substituting**.", show("c"))

    q5 = inp("dist-q", "d = st. What is d when s = 50 and t = {=t}?", "=50*t", "d = 50 × {=t} = {=50*t}.", vars={"t": [2, 3, 4]}, unit="miles")
    rule = cloze("rule", "A letter that stands for a number is called a {{variable}}. Writing 40h means 40 {{times}} h. To use a formula, {{substitute}} a number for the letter.",
                 ["plus", "constant"], "A formula is a sum with a gap in it, and the letter marks the gap.")
    q6 = inp("half", "Cost = 50 + 40h. A job takes **2.5 hours**. What is the bill?", 150, "40 × 2.5 = 100. Then add 50.", unit="dollars", review=False,
             mistakes=[{"answer": 225, "feedback": "Multiply 40 by 2.5 first, then add the 50 once."}])
    back = choice("answer", "The plumber charges \\$50 to come out plus \\$40 an hour. Which line gives the price of any job, of h hours?", ["50 + 40h", "90h", "40 + 50h"],
                  "\\$50 once, then \\$40 for each hour.", ["That charges the call-out fee again for every hour.", "That swaps the two: \\$40 to come out and \\$50 an hour."], label="Back to the plumber", review=False)
    pool = [
        inp("p1", "A streaming service costs \\$12 a month: cost = 12m. What do **6 months** cost?", 72, "12 × 6 = 72.", unit="dollars", pool=True, review=False),
        choice("p2", "Renting a truck costs \\$40 plus \\$1 a mile. Which formula gives the cost for m miles?", ["40 + m", "40m", "41m"], "\\$1 for each mile is 1 × m, written just m.",
               ["That charges \\$40 for every mile.", "That charges \\$41 for every mile."], pool=True, review=False),
        inp("p3", "Pay = 15h. What is the pay for **8 hours**?", 120, "15 × 8 = 120.", unit="dollars", pool=True, review=False),
        tf("p4", "In 7x, the 7 and the x are added together.", False, "Side by side means multiplied: 7 times x.", pool=True, review=False),
        inp("p5", "The area of a rectangle is A = lw: length times width. What is A when l = 6 and w = 4?", 24, "6 × 4 = 24.", pool=True, review=False),
        inp("p6", "Concert tickets: total = 10 + 8n, a \\$10 fee plus \\$8 a ticket. What do **5 tickets** cost?", 50, "8 × 5 = 40. Then add the 10.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 90, "feedback": "Multiply first: 8 × 5. Then add the \\$10 fee once."}]),
        choice("p7", "You start with \\$200 and save \\$50 a week. After w weeks you have…", ["200 + 50w", "50 + 200w", "250w"], "\\$200 to start, plus \\$50 for each week.",
               ["That starts at \\$50 and adds \\$200 a week.", "That adds \\$250 every week from nothing."], pool=True, review=False),
    ]
    C.lesson("plumber", "What a plumber's quote is really saying", 8, "🔧",
             "After this you can read a formula with a letter in it, write one from a description, and work it out for any number.",
             [p, t, q1, q2, w, q3, q4, d, q5, rule, q6, back] + pool,
             cards=[("variable", "What is a variable?", "A **letter that stands for a number**, often one that can change, like h for hours."),
                    ("next-to", "What does 40h mean?", "**40 times h.** A number written next to a letter is multiplied by it.")])


# ------------------------------------------------------------------ 2. the number trick
def number_trick(C):
    p = Scene("trick", "Think of a number", "The steps of a number trick, worked through starting from 5 and ending on 1.")
    p.eqlines("l", 204, 46, [("think of a number", "5"), ("add 3", "8"), ("double it", "16"), ("subtract 4", "12"), ("halve it", "6"), ("take away your number", "1")], size=17, gap=33, shown=6, sign="→")
    p.frame("Think of a number. Add 3. Double it. Subtract 4. Halve it. Take away the number you started with.")
    p.frame("You got **1**. So does everyone, whatever number they pick. How can a trick know the answer before you start?")

    b = Scene("box", "Put the number in a box", "A box for the unknown number and dots for ones, followed through every step of the trick.")
    for i, y in enumerate((84, 160)):
        b.rect("b%d" % i, 50, y, 60, 60, "amber", r=9, o=(None if i == 0 else 0))
        b.text("t%d" % i, 80, y + 39, "n", 24, "ink", o=(None if i == 0 else 0))
        b.dots("d%d" % i, [[150, y + 30], [200, y + 30], [250, y + 30]], 0, 14, "mint")
    b.text("r", 170, 50, "n", 26)
    b.frame("Let a box stand for the number you thought of. Nobody knows what's inside. Call it **n**.")
    b.frame("Add 3: one box and three ones. That's **n + 3**.", {"d0": {"n": 3}, "r": {"text": "n + 3"}})
    b.frame("Double it: two boxes and six ones. Doubling doubles **everything**, so 2 × (n + 3) = **2n + 6**.", {"b1": {"o": 1}, "t1": {"o": 1}, "d1": {"n": 3}, "r": {"text": "2n + 6"}})
    b.frame("Subtract 4: two boxes and two ones. **2n + 2**.", {"d0": {"n": 1}, "d1": {"n": 1}, "r": {"text": "2n + 2"}})
    b.frame("Halve it: one box and one. **n + 1**.", {"b1": {"o": 0}, "t1": {"o": 0}, "d1": {"n": 0}, "r": {"text": "n + 1"}})
    b.frame("Take away the box, your number. Just **1** is left. The box is gone, so what was in it never mattered.", {"b0": {"o": 0}, "t0": {"o": 0}, "r": {"text": "1"}})

    q1 = choice("double", "What is 2 × (n + 5), multiplied out?", ["2n + 10", "2n + 5", "n + 10"], "Two boxes and two fives: the 2 multiplies both parts.",
                ["The 5 gets doubled too.", "The box gets doubled too."])

    l = Scene("like", "What can be added together", "Three boxes plus two boxes make five boxes. Two boxes and three ones stay separate.")
    l.path("g1", "".join(rr(26 + i * 50, 76, 42, 42, 7) for i in range(3)), "amber")
    l.path("g2", "".join(rr(214 + i * 50, 76, 42, 42, 7) for i in range(2)), "amber")
    l.text("pl", 192, 106, "+", 26)
    l.path("h", "".join(rr(64 + i * 50, 76, 42, 42, 7) for i in range(2)), "amber", o=0)
    l.dots("hd", [[196, 97], [236, 97], [276, 97]], 3, 14, "mint", o=0)
    l.text("r", 170, 190, "3n + 2n = 5n", 26)
    l.frame("Three boxes plus two boxes is five boxes: 3n + 2n = **5n**. Parts with the same letter are called **like terms**, and they can be added.")
    l.frame("But boxes and ones are different things. **2n + 3** can't be squeezed into one term. It is not 5n, because nobody knows what's in the box.",
            mg(hide("g1", "g2", "pl"), show("h", "hd"), {"r": {"text": "2n + 3 stays as it is"}}))

    q2 = inp("collect", "Simplify **{=a}n + {=b}n**. The answer is ?n: give the number.", "=a+b", "{=a} boxes and {=b} boxes make {=a+b} boxes: {=a+b}n.", vars={"a": [4, 5, 6], "b": [2, 3]})
    q3 = choice("cant", "Which of these can be simplified to a single term?", ["6x + 2x", "6x + 2", "6 + 2x"], "Both parts count x's, so they add: 8x.",
                ["One part counts x's and the other is a plain number.", "One part is a plain number and the other counts x's."], review=False)
    q4 = choice("mixed", "Simplify 2n + 5 + 3n + 1.", ["5n + 6", "11n", "5n + 5"], "Boxes with boxes: 2n + 3n = 5n. Ones with ones: 5 + 1 = 6.",
                ["Only the n terms can join each other. The plain numbers stay plain.", "Don't lose the + 1."])

    e = Scene("expand", "Multiplying out a bracket", "Three rows, each a box and two ones: three boxes and six ones in all.")
    for i in range(3):
        e.rect("b%d" % i, 96, 34 + i * 58, 46, 46, "amber", r=8)
        e.dots("d%d" % i, [[186, 57 + i * 58], [234, 57 + i * 58]], 2, 13, "mint")
    e.text("x", 50, 128, "3 ×", 24)
    e.text("r", 170, 238, "3(n + 2)", 22)
    e.frame("3(n + 2) means three lots of “a box and two ones”.")
    e.frame("Count them up: three boxes and six ones. **3(n + 2) = 3n + 6**. The number outside multiplies **every** term inside.", {"r": {"text": "3(n + 2) = 3n + 6"}})

    q5 = inp("expand-q", "Multiply out **{=a}(n + {=b})**. It's {=a}n + ?: give the number.", "=a*b", "{=a} × {=b} = {=a*b}. The {=a} multiplies both the n and the {=b}.", vars={"a": [2, 4, 5], "b": [3, 6]},
             mistakes=[{"answer": "=b", "feedback": "The {=a} multiplies the {=b} as well."}])
    rule = cloze("rule", "Terms with the same letter are {{like}} terms, and they can be added. To multiply out a bracket, multiply {{every}} term inside by the number outside.",
                 ["unlike", "one"], "Boxes add to boxes, ones add to ones.")
    q6 = order("own", "The trick: add 3, double, subtract 4, halve, take away n. Starting from n, put what you have after each step in order.", ["n + 3", "2n + 6", "2n + 2", "n + 1", "1"],
               "Each line is the one before with one step done to it.")
    back = choice("answer", "Why does the trick give 1 for every starting number?", ["The steps cancel the number out: n + 1 − n = 1", "Most people pick the same number", "It only works for small whole numbers"],
                  "Follow a letter through instead of a number, and you can see the n disappear at the end.",
                  ["It works whatever you pick. The letter n stands for all of them at once.", "It works for every number, fractions and negatives included."], label="Back to the trick", review=False)
    pool = [
        inp("p1", "Simplify **5x + x**. The answer is ?x: give the number.", 6, "An x on its own is 1x. 5 + 1 = 6.", pool=True, review=False, mistakes=[{"answer": 5, "feedback": "The lone x counts as one more: 1x."}]),
        choice("p2", "Multiply out 2(3 + y).", ["6 + 2y", "6 + y", "5 + 2y"], "2 × 3 = 6 and 2 × y = 2y.", ["The y gets multiplied by 2 as well.", "2 × 3 is 6, not 5."], pool=True, review=False),
        inp("p3", "Simplify **7a − 2a**. The answer is ?a: give the number.", 5, "Seven of them take away two of them.", pool=True, review=False),
        tf("p4", "3x + 4 simplifies to 7x.", False, "3x counts x's and 4 is a plain number. They aren't like terms, so it stays 3x + 4.", pool=True, review=False),
        choice("p5", "A new trick: think of a number, double it, add 10, halve it, take away your number. What do you always get?", ["5", "10", "Your own number back"],
               "2n + 10, halved, is n + 5. Take away n and 5 is left.", ["Halving turns the 10 into 5.", "The last step removes your number."], pool=True, review=False),
        inp("p6", "Multiply out **5(n + 2)**. It's 5n + ?: give the number.", 10, "5 × 2 = 10.", pool=True, review=False),
        choice("p7", "Simplify 4b + 2 + b + 3.", ["5b + 5", "10b", "4b + 5"], "4b + b = 5b, and 2 + 3 = 5.", ["Plain numbers can't join the b terms.", "The lone b counts too: 4b + b is 5b."], pool=True, review=False),
    ]
    C.lesson("number-trick", "Why a number trick always works", 9, "🎩",
             "After this you can simplify an expression: collect like terms and multiply out brackets.",
             [p, b, q1, l, q2, q3, q4, e, q5, rule, q6, back] + pool,
             cards=[("like-terms", "Why can 3n + 2n be simplified but 2n + 3 can't?", "3n and 2n are **like terms**: both count n's, so they make 5n. A plain 3 isn't a number of n's."),
                    ("expand", "How do you multiply out 3(n + 2)?", "Multiply **every** term inside by 3: 3n + 6.")])


# ------------------------------------------------------------------ 3. the bill
BOX = rr(-9, -24, 18, 24, 4)


def solve_bill(C):
    p = Scene("bill", "The bill arrives", "A plumber's bill: 50 dollars call-out, an unknown number of hours at 40 dollars, total 210 dollars.")
    p.rect("rc", 70, 30, 200, 158, "sand", r=12)
    p.text("a", 90, 70, "Call-out", 17, "ink", anchor="start")
    p.text("a2", 250, 70, "$50", 17, "ink", anchor="end")
    p.text("b", 90, 108, "Hours × $40", 17, "ink", anchor="start")
    p.text("b2", 250, 108, "?", 20, "ink", anchor="end")
    p.path("ln", "M88 128H252", "ink", line=1.5)
    p.text("c", 90, 162, "Total", 19, "ink", anchor="start")
    p.text("c2", 250, 162, "$210", 19, "ink", anchor="end")
    p.text("r", 170, 228, "", 22, "amber")
    p.frame("The plumber's bill is **\\$210**. You know the deal: \\$50 to come out, plus \\$40 an hour.")
    p.frame("This time you know the total and want the hours. That's an **equation**: 50 + 40h = 210. Which h makes it true?", {"r": {"text": "50 + 40h = 210"}})

    s = Scene("balance", "An equation is a balance", "A balance with two boxes and three ones on the left and eleven ones on the right.")
    sc = Scale(s, cx=170, cy=58, arm=96, drop=42, pan=96)
    s.path("x1", BOX, "amber"); sc.put("L", "x1", -34)
    s.path("x2", BOX, "amber"); sc.put("L", "x2", -12)
    s.dots("ld", [[12, -7], [26, -7], [40, -7]], 3, 6.5, "mint"); sc.put("L", "ld")
    right = [[-35 + i * 14, -7] for i in range(6)] + [[-28 + i * 14, -20] for i in range(5)]
    right = right[:4] + right[4:6] + right[6:]          # the first four stay to the end
    s.dots("rd", right, 11, 6.5, "mint"); sc.put("R", "rd")
    s.text("r", 170, 238, "2x + 3 = 11", 22)
    s.frame("An equation says two things are **equal**, like a scale in balance. Two boxes and 3 weigh the same as 11: 2x + 3 = 11.")
    s.frame("Take 3 off the left pan only, and the scale tips. An equation only stays true if you do the same thing to **both sides**.",
            mg(sc.tilt(7), {"ld": {"n": 0}, "r": {"text": "one side only: it tips"}}))
    s.frame("So take 3 off the right as well. Level again: **2x = 8**.", mg(sc.tilt(0), {"ld": {"n": 0}, "rd": {"n": 8}, "r": {"text": "2x = 8"}}))
    s.frame("Two boxes weigh 8. Halve both sides: one box weighs 4. **x = 4**.", {"x2": {"o": 0}, "rd": {"n": 4}, "r": {"text": "x = 4"}})
    s.frame("Always check by putting the answer back into the equation you started with: 2 × 4 + 3 = 11. It balances.", {"r": {"text": "check: 2 × 4 + 3 = 11"}})

    q1 = inp("one-step", "Solve **x + {=a} = {=a+b}**.", "=b", "Take {=a} from both sides: x = {=a+b} − {=a} = {=b}.", vars={"a": [5, 7, 9], "b": [4, 6, 8]},
             mistakes=[{"answer": "=2*a+b", "feedback": "The {=a} is added, so undo it by subtracting {=a} from both sides."}])
    q2 = inp("times", "Solve **{=a}x = {=a*b}**.", "=b", "{=a}x means {=a} times x. Divide both sides by {=a}: x = {=b}.", vars={"a": [3, 4, 5], "b": [4, 6, 7]},
             mistakes=[{"answer": "=a*b-a", "feedback": "{=a}x is {=a} times x, so undo it by dividing, not subtracting."}])

    u = Scene("undo", "Undo it in reverse", "The bill's equation solved in two steps: subtract 50, then divide by 40.")
    u.text("n0", 170, 26, "+ and − undo each other", 13, "mint")
    u.text("n1", 170, 44, "× and ÷ undo each other", 13, "mint")
    ids = u.eqlines("l", 146, 92, [("50 + 40h", "210"), ("40h", "160"), ("h", "4")], size=23, gap=48, shown=1)
    note(u, "s1", 232, 116, "subtract 50", o=0, color="amber")
    note(u, "s2", 232, 164, "divide by 40", o=0, color="amber")
    u.text("ck", 170, 240, "", 15)
    u.frame("Every operation has an opposite that undoes it. To solve 50 + 40h = 210, undo things in reverse order. The 50 was added last, so it comes off first.")
    u.frame("Subtract 50 from both sides: **40h = 160**.", show(ids[1], "s1"))
    u.frame("40h means 40 times h. Undo a times by **dividing**: h = 160 ÷ 40 = **4**.", show(ids[2], "s2"))
    u.frame("Check it in the original: 50 + 40 × 4 = 50 + 160 = 210.", {"ck": {"text": "check: 50 + 40 × 4 = 210"}})

    q3 = inp("two-step", "Solve **{=a}x + {=b} = {=a*c+b}**.", "=c", "Subtract {=b}: {=a}x = {=a*c}. Divide by {=a}: x = {=c}.", vars={"a": [2, 3, 4], "b": [5, 6], "c": [3, 6, 7]},
             mistakes=[{"answer": "=a*c", "feedback": "That's {=a}x. Divide by {=a} to get x on its own."}])
    q4 = choice("first-step", "To solve 5x − 3 = 22, what is the best first step?", ["Add 3 to both sides", "Divide both sides by 5", "Subtract 3 from both sides"],
                "The − 3 was done last, so undo it first: 5x = 25.", ["You can, but the 3 turns into a fraction. Undo the − 3 first.", "The 3 is being subtracted. Undo it by adding."], review=False)
    q5 = inp("minus", "Solve **5x − 3 = 22**.", 5, "Add 3: 5x = 25. Divide by 5: x = 5.", mistakes=[{"answer": 25, "feedback": "That's 5x. Divide by 5."}])
    rule = cloze("rule", "An equation stays true if you do the same thing to {{both}} sides. To undo adding, {{subtract}}. To undo multiplying, {{divide}}.",
                 ["one", "add"], "Keep the scale level, and peel the equation back one step at a time.")
    q6 = order("steps", "Put the steps for solving **3x + 4 = 19** in order.", ["Subtract 4 from both sides: 3x = 15", "Divide both sides by 3: x = 5", "Check: 3 × 5 + 4 = 19"],
               "Undo the + 4, then the × 3, then check.", review=False)
    back = choice("answer", "The bill was \\$210, at \\$50 plus \\$40 an hour. How long was the plumber there?", ["4 hours", "5 and a quarter hours", "2 and a third hours"],
                  "50 + 40h = 210. Subtract 50: 40h = 160. Divide by 40: h = 4.",
                  ["That divides the whole \\$210 by 40. Take off the \\$50 call-out first.", "That divides by 90. The \\$50 is only charged once."], label="Back to the bill", review=False)
    pool = [
        inp("p1", "Solve **x − 9 = 6**.", 15, "Add 9 to both sides.", pool=True, review=False, mistakes=[{"answer": -3, "feedback": "The 9 is subtracted, so undo it by adding 9."}]),
        inp("p2", "A taxi fare is 3 + 2m dollars for m miles. The fare was **\\$19**. How many miles was the ride?", 8, "3 + 2m = 19. Subtract 3: 2m = 16. Divide by 2: m = 8.", unit="miles", pool=True, review=False),
        inp("p3", "Solve " + F("x", 4) + " = 5.", 20, "x is divided by 4. Undo that by multiplying both sides by 4.", pool=True, review=False),
        choice("p4", "Which value of x makes 4x + 1 = 21 true?", ["5", "5.5", "4"], "4 × 5 + 1 = 21.", ["That's 22 ÷ 4. Subtract the 1 before dividing.", "4 × 4 + 1 is 17."], pool=True, review=False),
        tf("p5", "If 2x = 10, then x = 8.", False, "2x is 2 times x. Divide by 2: x = 5.", pool=True, review=False),
        inp("p6", "A gym is \\$30 to join plus \\$25 a month. You've paid **\\$180** so far. How many months have you been a member?", 6, "30 + 25m = 180. Subtract 30: 25m = 150. Divide by 25: m = 6.", unit="months", pool=True, review=False),
        inp("p7", "Solve **7 + 3x = 25**.", 6, "Subtract 7: 3x = 18. Divide by 3.", pool=True, review=False),
    ]
    C.lesson("solve-bill", "How long was the plumber there?", 9, "⚖️",
             "After this you can solve an equation by undoing it step by step, and check your answer.",
             [p, s, q1, q2, u, q3, q4, q5, rule, q6, back] + pool,
             cards=[("both-sides", "What keeps an equation true while you change it?", "Doing the **same thing to both sides**, like keeping a scale level."),
                    ("solve-order", "To solve 2x + 5 = 17, which do you undo first?", "The **+ 5** (subtract 5), then the × 2 (divide by 2): x = 6. Undo in reverse order.")])


# ------------------------------------------------------------------ 4. two gyms
def two_plans(C):
    SB = rr(-8, -22, 16, 22, 4)
    p = Scene("gyms", "Two gyms", "Gym A: 90 dollars to join and 30 a month. Gym B: no joining fee and 45 a month.")
    for i, (name, l1, l2, col) in enumerate([("Gym A", "$90 to join", "$30 a month", "sand"), ("Gym B", "no joining fee", "$45 a month", "sky")]):
        x = 28 + i * 152
        p.rect("c%d" % i, x, 56, 132, 110, col, r=14)
        p.text("n%d" % i, x + 66, 88, name, 19, "ink")
        p.text("a%d" % i, x + 66, 120, l1, 15, "ink")
        p.text("b%d" % i, x + 66, 144, l2, 15, "ink")
    p.text("r", 170, 214, "", 18)
    p.frame("Gym A costs **\\$90 to join**, then **\\$30 a month**. Gym B has no joining fee, but costs **\\$45 a month**.")
    p.frame("At first B is cheaper. Stay long enough and A wins. In which month have you paid exactly the **same** at both?", {"r": {"text": "the same total, in which month?"}})

    t = Scene("table", "Try some months", "A table of total cost at each gym after 2, 4 and 6 months. They match at 6 months: 270 dollars.")
    for j, h in enumerate(["months", "Gym A", "Gym B"]):
        t.text("h%d" % j, 70 + j * 100, 44, h, 14, "mint")
    rows = [("2", "$150", "$90"), ("4", "$210", "$180"), ("6", "$270", "$270")]
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            t.text("v%d%d" % (i, j), 70 + j * 100, 88 + i * 42, v, 20, ("amber" if i == 2 and j else None), o=(None if i < 2 else 0))
    t.text("r", 170, 232, "", 20, "amber")
    t.frame("Try some months. A starts out behind because of its \\$90 fee, but B's total climbs faster.")
    t.frame("At month 6 they are level: \\$270 each. Trial and error works, but it's slow. Instead, set the two costs **equal**: 90 + 30m = 45m.",
            mg(show("v20", "v21", "v22"), {"r": {"text": "90 + 30m = 45m"}}))

    b = Scene("both", "A letter on both sides", "A balance with two boxes and six ones on the left and five boxes on the right.")
    sc = Scale(b, cx=170, cy=58, arm=96, drop=42, pan=100)
    for i in range(2):
        b.path("l%d" % i, SB, "amber"); sc.put("L", "l%d" % i, -38 + i * 19)
    b.dots("ld", [[8 + (i % 3) * 14, -7 - (i // 3) * 13] for i in range(6)], 6, 6, "mint"); sc.put("L", "ld")
    for i in range(5):
        b.path("r%d" % i, SB, "amber"); sc.put("R", "r%d" % i, -38 + i * 19)
    b.text("r", 170, 238, "2x + 6 = 5x", 22)
    b.frame("A letter on both sides is still a balance. Two boxes and 6 weigh the same as five boxes: 2x + 6 = 5x.")
    b.frame("Take **two boxes off each side**. It stays level, and now the boxes are all on one side: 6 = 3x.", mg(hide("l0", "l1", "r3", "r4"), {"r": {"text": "6 = 3x"}}))
    b.frame("Three boxes weigh 6, so one box weighs 2. **x = 2**. Check: 2 × 2 + 6 = 10, and 5 × 2 = 10.", mg(hide("r1", "r2"), {"ld": {"n": 2}, "r": {"text": "2 = x"}}))

    q1 = inp("both1", "Solve **5x = 2x + 12**.", 4, "Take 2x from both sides: 3x = 12. Divide by 3: x = 4.", mistakes=[{"answer": 12, "feedback": "After taking 2x from both sides you have 3x = 12. Divide by 3."}])
    q2 = choice("first", "To solve 7x = 3x + 20, what is a good first step?", ["Subtract 3x from both sides", "Subtract 7x from the left side only", "Divide 20 by 7"],
                "That leaves the letter on one side only: 4x = 20.", ["Whatever you do, do it to both sides.", "The 7 multiplies x, not the 20. Collect the x terms first."], review=False)

    g = Scene("gym-solve", "Back to the gyms", "The gym equation solved: 90 + 30m = 45m becomes 90 = 15m, so m = 6.")
    ids = g.eqlines("l", 150, 74, [("90 + 30m", "45m"), ("90", "15m"), ("6", "m")], size=23, gap=52, shown=1)
    note(g, "s1", 232, 100, "subtract 30m", o=0, color="amber")
    note(g, "s2", 232, 152, "divide by 15", o=0, color="amber")
    g.frame("The gyms cost the same when 90 + 30m = 45m.")
    g.frame("Subtract 30m from both sides. On the right, 45m − 30m = 15m. So **90 = 15m**.", show(ids[1], "s1"))
    g.frame("Divide both sides by 15: **m = 6**. They cost the same at 6 months. Before that B is cheaper, and after it A is.", show(ids[2], "s2"))

    q3 = inp("both2", "Solve **4x + 3 = x + 15**.", 4, "Take x from both sides: 3x + 3 = 15. Subtract 3: 3x = 12. Divide by 3: x = 4.", mistakes=[{"answer": 3, "feedback": "There's an x on the right too. Take x from both sides first: 3x + 3 = 15."}])
    q4 = choice("year", "You plan to stay **12 months**. Which gym costs less in total?", ["Gym A: \\$450 against \\$540", "Gym B: \\$540 against \\$450", "They cost the same"],
                "A: 90 + 30 × 12 = 450. B: 45 × 12 = 540. Past the 6-month mark, A is ahead.",
                ["\\$540 is B's total, and it's the higher one.", "They only match at 6 months."], review=False)
    rule = cloze("rule", "When the letter is on both sides, first {{subtract}} the smaller letter term from both sides. Then solve as usual. The answer is where the two sides are {{equal}}.",
                 ["add", "different"], "Get the letter onto one side, then undo what's left.")
    q5 = order("steps", "Put the steps for solving **6x = 2x + 20** in order.", ["Subtract 2x from both sides: 4x = 20", "Divide both sides by 4: x = 5", "Check: 6 × 5 = 30, and 2 × 5 + 20 = 30"],
               "Collect the x terms, divide, then check both sides.")
    back = choice("answer", "Gym A: \\$90 to join and \\$30 a month. Gym B: \\$45 a month. When have you paid the same at both?", ["After 6 months", "After 2 months", "After 3 months"],
                  "90 + 30m = 45m, so 90 = 15m and m = 6.", ["That's 90 ÷ 45. B gains on A by only \\$15 a month, not \\$45.", "That's 90 ÷ 30. The gap closes by \\$15 a month: 45 − 30."],
                  label="Back to the gyms", review=False)
    pool = [
        inp("p1", "Solve **3x + 10 = 5x**.", 5, "Take 3x from both sides: 10 = 2x. Divide by 2.", pool=True, review=False),
        inp("p2", "Car rental A costs \\$40 plus \\$1 a mile. Rental B costs \\$3 a mile. At how many miles do they cost the same? Solve 40 + m = 3m.", 20, "Take m from both sides: 40 = 2m. Divide by 2: m = 20.", unit="miles", pool=True, review=False),
        choice("p3", "Phone plan A is \\$20 plus \\$5 per gigabyte. Plan B is \\$10 per gigabyte. They cost the same at 4 gigabytes. When is A cheaper?", ["When you use more than 4 gigabytes", "When you use less than 4 gigabytes", "Never"],
               "A climbs more slowly, so past the crossing point it stays cheaper.", ["Below 4 gigabytes, A's \\$20 fee still outweighs its lower rate.", "A's lower rate wins once you pass 4 gigabytes."], pool=True, review=False),
        inp("p4", "Solve **8x − 5 = 3x + 20**.", 5, "Take 3x from both sides: 5x − 5 = 20. Add 5: 5x = 25. Divide by 5.", pool=True, review=False),
        tf("p5", "If 5x = 2x + 12, then 3x = 12.", True, "Subtract 2x from both sides.", pool=True, review=False),
        inp("p6", "You have \\$100 and save \\$20 a week. A friend has \\$20 and saves \\$30 a week. After how many weeks do you have the same? Solve 100 + 20w = 20 + 30w.", 8,
            "Take 20w from both sides: 100 = 20 + 10w. Subtract 20: 80 = 10w. Divide by 10.", unit="weeks", pool=True, review=False),
        inp("p7", "Solve **2x + 9 = 5x**.", 3, "Take 2x from both sides: 9 = 3x.", pool=True, review=False),
    ]
    C.lesson("two-plans", "When the pricier gym becomes the cheaper one", 9, "🏋️",
             "After this you can solve an equation with the letter on both sides, and say what the answer means.",
             [p, t, b, q1, q2, g, q3, q4, rule, q5, back] + pool,
             cards=[("letter-both-sides", "How do you start solving 5x = 2x + 12?", "**Subtract 2x from both sides**, so the letter is on one side only: 3x = 12."),
                    ("break-even", "Two costs are 90 + 30m and 45m. What does solving 90 + 30m = 45m tell you?", "The month where they cost the **same**: m = 6. Before it one is cheaper, after it the other.")])


# ------------------------------------------------------------------ 5. Celsius and Fahrenheit
def fahrenheit(C):
    def chain(sc, vals, ops, names):
        for i in range(3):
            sc.rect("c%d" % i, 18 + i * 120, 92, 64, 50, "slate", r=10, line=2.5)
            sc.text("v%d" % i, 50 + i * 120, 125, vals[i], 21)
            sc.text("n%d" % i, 50 + i * 120, 166, names[i], 13)
        for i in range(2):
            sc.arrow("a%d" % i, 88 + i * 120, 117, 44, 0, "amber")
            sc.text("o%d" % i, 110 + i * 120, 100, ops[i], 15, "amber")

    p = Scene("weather", "A forecast in Celsius", "20 degrees Celsius equals an unknown number of degrees Fahrenheit, with the formula F = 1.8C + 32.")
    p.text("a", 170, 94, "20 °C = ? °F", 32)
    p.text("b", 170, 168, "F = 1.8C + 32", 24, "amber")
    p.frame("A forecast in Canada says **20 °C**. The rule for turning Celsius into Fahrenheit is **F = 1.8C + 32**.")
    p.frame("That handles Celsius to Fahrenheit. But what if you have Fahrenheit and want Celsius? You'd like the same formula turned **around**.")

    f = Scene("forward", "Two steps, in order", "Twenty is multiplied by 1.8 to give 36, then 32 is added to give 68.")
    chain(f, ["20", "", ""], ["× 1.8", "+ 32"], ["°C", "", "°F"])
    f.frame("The formula is two steps in order: **times 1.8**, then **plus 32**.")
    f.frame("Start from 20. 20 × 1.8 = 36, then 36 + 32 = **68 °F**. A mild day.", {"v1": {"text": "36"}, "v2": {"text": "68"}},
            ask="How do I do × 1.8 in my head?", more="Double it, then take off a tenth of that. 20 doubled is 40, and 40 minus 4 is 36.")

    q1 = inp("fwd", "F = 1.8C + 32. What is **{=c} °C** in Fahrenheit?", "=18*c/10+32", "1.8 × {=c} = {=18*c/10}. Then add 32: {=18*c/10+32}.", vars={"c": [10, 30, 100]}, unit="°F",
             mistakes=[{"answer": "=c+32", "feedback": "Multiply by 1.8 first, then add 32."}])

    k = Scene("backward", "Now run it backward", "Sixty-eight has 32 taken away to give 36, which is divided by 1.8 to give 20.")
    chain(k, ["68", "", ""], ["− 32", "÷ 1.8"], ["°F", "", "°C"])
    k.text("r", 170, 222, "", 22, "mint")
    k.frame("To go backward, **undo the steps in reverse order**. The last thing done was + 32, so first take 32 away: 68 − 32 = 36.", {"v1": {"text": "36"}})
    k.frame("Then undo the × 1.8 by dividing: 36 ÷ 1.8 = 20. As a formula: **C = (F − 32) ÷ 1.8**. The brackets make the subtracting happen first.", {"v2": {"text": "20"}, "r": {"text": "C = (F − 32) ÷ 1.8"}})
    k.frame("This is solving an equation, with a letter where a number would be. It's called **rearranging** the formula.")

    q2 = inp("back1", "C = (F − 32) ÷ 1.8. What is **{=f} °F** in Celsius?", "=(f-32)*10/18", "{=f} − 32 = {=f-32}. Then {=f-32} ÷ 1.8 = {=(f-32)*10/18}.", vars={"f": [50, 68, 212]}, unit="°C",
             mistakes=[{"answer": "=f-32", "feedback": "That's F − 32. Now divide it by 1.8."}])
    q3 = choice("order-q", "To turn Fahrenheit into Celsius, which step comes first?", ["Subtract 32", "Divide by 1.8", "Add 32"],
                "Going forward, the + 32 was done last. Going back, it's undone first.", ["That's the second step. The 32 has to come off first.", "Adding 32 was the forward step. Undo it by subtracting."])

    o = Scene("other", "Any formula can be turned around", "Distance equals speed times time turned into time equals distance divided by speed. The plumber's formula turned around for the hours.")
    o.text("a", 170, 60, "d = st", 26)
    o.text("a2", 170, 96, "t = d ÷ s", 24, "mint")
    o.text("b", 170, 168, "cost = 50 + 40h", 22, o=0)
    o.text("b2", 170, 204, "h = (cost − 50) ÷ 40", 22, "mint", o=0)
    o.frame("Distance = speed × time: d = st. To get the time, undo the × s by dividing both sides by s: **t = d ÷ s**.")
    o.frame("The plumber's cost = 50 + 40h turns into **h = (cost − 50) ÷ 40**. One rearranged formula answers every “how long was he there?” at once.", show("b", "b2"))

    q4 = inp("time", "t = d ÷ s. How many hours does a **{=s*t}-mile** drive take at **{=s} miles per hour**?", "=t", "{=s*t} ÷ {=s} = {=t}.", vars={"s": [50, 60], "t": [2, 3, 4]}, unit="hours")
    q5 = choice("width", "The area of a rectangle is A = lw. Which formula gives the width?", ["w = A ÷ l", "w = A − l", "w = Al"], "The l multiplies w, so undo it by dividing both sides by l.",
                ["Multiplying is undone by dividing, not subtracting.", "That multiplies again. Divide to undo."])
    rule = cloze("rule", "To rearrange a formula, undo its steps in {{reverse}} order, on both sides. Undo + 32 by {{subtracting}} 32, and × 1.8 by {{dividing}} by 1.8.",
                 ["the same", "adding"], "Last step done, first step undone.")
    back = choice("answer", "The forecast says 20 °C. What is that in Fahrenheit?", ["68 °F: mild", "52 °F: chilly", "36 °F: near freezing"],
                  "20 × 1.8 = 36, then 36 + 32 = 68.", ["That adds 32 without multiplying by 1.8 first.", "That multiplies by 1.8 but leaves off the + 32."], label="Back to the forecast", review=False)
    pool = [
        inp("p1", "F = 1.8C + 32. What is **0 °C**, the freezing point of water, in Fahrenheit?", 32, "1.8 × 0 = 0. Then add 32.", unit="°F", pool=True, review=False),
        inp("p2", "C = (F − 32) ÷ 1.8. What is **32 °F** in Celsius?", 0, "32 − 32 = 0, and 0 ÷ 1.8 = 0.", unit="°C", pool=True, review=False),
        choice("p3", "The distance around a square is P = 4s, four times a side. Which formula gives the side?", ["s = P ÷ 4", "s = P − 4", "s = 4P"], "Undo the × 4 by dividing by 4.",
               ["Multiplying is undone by dividing.", "That multiplies by 4 again."], pool=True, review=False),
        inp("p4", "d = st. How far do you go in **3 hours** at **70 miles per hour**?", 210, "70 × 3 = 210.", unit="miles", pool=True, review=False),
        tf("p5", "To undo “multiply by 5, then add 2”, you divide by 5 and then subtract 2.", False, "Reverse the order as well: subtract 2 first, then divide by 5.", pool=True, review=False),
        inp("p6", "F = 1.8C + 32. What is **100 °C**, boiling water, in Fahrenheit?", 212, "1.8 × 100 = 180. Then add 32.", unit="°F", pool=True, review=False),
        inp("p7", "There is one temperature where both thermometers show the same number. Try C = −40: what is 1.8 × (−40) + 32?", -40, "1.8 × (−40) = −72. Then −72 + 32 = −40. At −40, Celsius and Fahrenheit agree.", pool=True, review=False,
            mistakes=[{"answer": 104, "feedback": "A positive times a negative is negative: −72. Then add 32."}]),
    ]
    C.lesson("fahrenheit", "Celsius to Fahrenheit, and back again", 9, "🌡️",
             "After this you can rearrange a formula to find a different letter.",
             [p, f, q1, k, q2, q3, o, q4, q5, rule, back] + pool,
             cards=[("rearrange", "How do you turn a formula around to find a different letter?", "Undo its steps in **reverse order**, on both sides. F = 1.8C + 32 becomes C = (F − 32) ÷ 1.8."),
                    ("c-to-f", "How do you turn Celsius into Fahrenheit?", "Multiply by 1.8, then add 32. 20 °C is 36 + 32 = **68 °F**.")])


# ------------------------------------------------------------------ 6. the budget
def budget(C):
    fmt = lambda v: ("−" + str(abs(int(v))) if v < 0 else str(int(v)))
    p = Scene("party", "A party on a budget", "A 100 dollar budget, 20 dollars already spent on drinks, and pizzas at 10 dollars each.")
    p.chip("bud", 40, 40, 260, 46, "$100 to spend", "sand", 18)
    p.chip("dr", 40, 104, 110, 44, "drinks $20", "coral", 15)
    for i in range(4):
        p.ball("z%d" % i, 182 + i * 36, 126, 15, "sand")
    p.text("zl", 236, 170, "pizzas, $10 each", 14)
    p.text("r", 170, 222, "how many pizzas?", 18)
    p.frame("You have **\\$100** for a party. Drinks have already cost **\\$20**, and pizzas are **\\$10** each.")
    p.frame("You don't have to spend exactly \\$100. You have to spend **no more than** \\$100. That isn't an equation. It's an **inequality**.", {"r": {"text": "no more than $100"}})

    s = Scene("signs", "Four signs", "The signs less than, more than, at most and at least, then a number line shaded up to 8.")
    s.text("a", 96, 62, "3 < 5", 30)
    s.text("b", 244, 62, "5 > 3", 30)
    s.text("c", 96, 112, "≤  at most", 19, "mint", o=0)
    s.text("d", 244, 112, "≥  at least", 19, "mint", o=0)
    X = s.numline("n", 0, 12, every=2, y=196, size=12, zero=False)
    line_ids = [i for i in s.ids if i.startswith("n") and i not in ("n",)]
    line_ids = [i for i in line_ids if i in ("nax", "ntk") or i.startswith("nl")]
    for i in line_ids: s.ids[i]["o"] = 0
    s.path("ray", "M{} 196H{}".format(f1(X(0)), f1(X(8))), "mint", line=7, o=0)
    s.ball("dot", X(8), 196, 9, "mint", o=0)
    s.text("lb", X(4), 170, "p ≤ 8", 18, "mint", o=0)
    s.frame("**<** means “less than” and **>** means “more than”. The open side always faces the bigger number: 3 < 5.")
    s.frame("A line under the sign adds “or equal to”. **≤** is “at most”. **≥** is “at least”.", show("c", "d"))
    s.frame("An equation usually has one answer. An inequality has many: p ≤ 8 means 8 or anything below it, every point on this stretch of the line.", show("ray", "dot", "lb", line_ids))

    q1 = choice("at-least", "“You must be **at least** 21 to enter.” Which inequality says that?", ["age ≥ 21", "age > 21", "age ≤ 21"], "At least 21 means 21 or more.",
                ["That shuts out someone who is exactly 21.", "That's “at most 21”."])
    q2 = choice("true-one", "Which of these is true?", ["−5 < 2", "−5 > 2", "2 < −5"], "−5 is to the left of 2 on the number line, so it's less.",
                ["The open side has to face the bigger number, and 2 is bigger.", "That says 2 is less than −5."], review=False)

    v = Scene("solve", "Solve it like an equation", "The budget inequality solved: 20 + 10p at most 100, then 10p at most 80, then p at most 8.")
    ids = v.eqlines("l", 146, 74, [("20 + 10p", "100"), ("10p", "80"), ("p", "8")], size=23, gap=52, shown=1, sign="≤")
    note(v, "s1", 232, 100, "subtract 20", o=0, color="amber")
    note(v, "s2", 232, 152, "divide by 10", o=0, color="amber")
    v.frame("Write the budget as an inequality: 20 + 10p ≤ 100. Then solve it exactly like an equation, doing the same to both sides.")
    v.frame("Subtract 20: 10p ≤ 80. Divide by 10: **p ≤ 8**. You can afford up to 8 pizzas.", show(ids[1], ids[2], "s1", "s2"))

    q3 = inp("solve1", "Solve **x + 4 ≤ 10**. The answer is x ≤ ?", 6, "Subtract 4 from both sides.", review=False)
    q4 = inp("solve2", "Solve **3x > 12**. The answer is x > ?", 4, "Divide both sides by 3.")
    q5 = inp("rides", "You have \\$60 at the fair. Parking is \\$10 and each ride ticket is \\$5, so 10 + 5t ≤ 60. What is the most tickets you can buy?", 10,
             "Subtract 10: 5t ≤ 50. Divide by 5: t ≤ 10.", unit="tickets", mistakes=[{"answer": 12, "feedback": "Take off the \\$10 for parking before dividing by 5."}])

    fl = Scene("flip", "One trap", "A number line. Markers at 2 and 5 move to negative 2 and negative 5, and their order swaps.")
    X = fl.numline("n", -6, 6, y=170, size=12, fmt=fmt)
    fl.ball("a", X(2), 170, 10, "mint")
    fl.ball("b", X(5), 170, 10, "sky")
    fl.text("at", X(2), 144, "2", 17, "mint")
    fl.text("bt", X(5), 144, "5", 17, "sky")
    fl.text("r", 170, 62, "2 < 5", 28)
    fl.frame("Start with something true: 2 < 5. Now multiply both sides by −1.")
    fl.frame("You get −2 and −5. On the line, −2 is to the **right** of −5. The order has swapped: −2 > −5.",
             {"a": {"x": X(-2)}, "b": {"x": X(-5)}, "at": {"x": X(-2), "text": "−2"}, "bt": {"x": X(-5), "text": "−5"}, "r": {"text": "−2 > −5"}})
    fl.frame("So when you multiply or divide both sides by a **negative** number, **flip the sign**. To solve −2x < 6, divide by −2 and flip: x > −3.", {"r": {"text": "−2x < 6  gives  x > −3"}},
             ask="Is that right? Check a number.", more="Try x = 0, which is more than −3. Then −2 × 0 = 0, and 0 < 6 is true. Try x = −5, which isn't: −2 × (−5) = 10, and 10 < 6 is false. The flipped answer holds up.")

    q6 = choice("flip-q", "Solve −3x > 12.", ["x < −4", "x > −4", "x < 4"], "Divide by −3 and flip the sign: x < −4.",
                ["Dividing by a negative flips the sign.", "12 ÷ (−3) is −4, not 4."])
    q7 = tf("no-flip", "When you subtract 5 from both sides of an inequality, the sign flips.", False, "Adding and subtracting never flip it. Only multiplying or dividing by a negative does.", review=False)
    rule = cloze("rule", "Solve an inequality like an equation. But if you multiply or divide both sides by a {{negative}} number, {{flip}} the sign. ≤ means “at {{most}}”.",
                 ["positive", "least"], "Same steps as an equation, with one trap.")
    back = choice("answer", "You have \\$100, drinks cost \\$20, and pizzas are \\$10 each. How many pizzas can you buy?", ["Up to 8", "Exactly 10", "Up to 12"],
                  "20 + 10p ≤ 100, so 10p ≤ 80 and p ≤ 8.", ["That spends the whole \\$100 on pizza and forgets the drinks.", "That adds the drinks money on instead of taking it off."], label="Back to the party", review=False)
    pool = [
        inp("p1", "An elevator holds at most 1,000 pounds, and each box weighs 50 pounds: 50b ≤ 1,000. What is the most boxes it can carry?", 20, "Divide both sides by 50.", unit="boxes", pool=True, review=False),
        choice("p2", "A sign says “Speed limit 65”. For your speed s, that means…", ["s ≤ 65", "s ≥ 65", "s < 65"], "At most 65, and exactly 65 is allowed.",
               ["That's “at least 65”.", "That would make exactly 65 illegal."], pool=True, review=False),
        inp("p3", "Solve **2x + 1 < 9**. The answer is x < ?", 4, "Subtract 1: 2x < 8. Divide by 2.", pool=True, review=False),
        choice("p4", "Solve −x ≥ 3.", ["x ≤ −3", "x ≥ −3", "x ≥ 3"], "Multiply both sides by −1 and flip the sign.", ["The sign flips when you multiply by a negative.", "Both the number and the sign change: x ≤ −3."], pool=True, review=False),
        tf("p5", "−10 > −3", False, "−10 is further left on the line, so it's less.", pool=True, review=False),
        inp("p6", "You need at least \\$500 for a trip. You have \\$200 and save \\$50 a week: 200 + 50w ≥ 500. What is the fewest weeks you must save?", 6,
            "Subtract 200: 50w ≥ 300. Divide by 50: w ≥ 6.", unit="weeks", pool=True, review=False),
        choice("p7", "Which numbers all make x > 2 true?", ["3, 4 and 10", "2, 3 and 4", "0, 1 and 2"], "Each of them is more than 2.", ["2 itself isn't more than 2.", "None of those is more than 2."], pool=True, review=False),
    ]
    C.lesson("budget", "How many can you afford?", 9, "🎉",
             "After this you can write and solve an inequality, and say when its sign flips.",
             [p, s, q1, q2, v, q3, q4, q5, fl, q6, q7, rule, back] + pool,
             cards=[("inequality-signs", "What do ≤ and ≥ mean?", "≤ is “at most”: less than or equal to. ≥ is “at least”: greater than or equal to."),
                    ("flip", "When does an inequality sign flip?", "When you multiply or divide both sides by a **negative** number: −2x < 6 becomes x > −3.")])


# ------------------------------------------------------------------ 7. mixed review
def letters_mix(C):
    p = Scene("move", "Moving day", "A moving truck on a road.")
    p.path("gr", "M20 196H320", "white", line=2.5)
    p.rect("box", 70, 92, 160, 84, "sand", r=10)
    p.rect("cab", 232, 122, 56, 54, "slate", r=10)
    p.ball("w1", 112, 182, 16, "deep")
    p.ball("w2", 256, 182, 16, "deep")
    p.text("r", 150, 142, "moving day", 18, "ink")
    p.frame("Moving day: a truck to rent, movers to hire and an elevator with a weight limit.")
    p.frame("Every question uses this unit: formulas, equations, rearranging and inequalities.")
    qs = [
        choice("formula", "A truck costs \\$40 for the day plus \\$2 a mile. Which formula gives the cost for m miles?", ["40 + 2m", "2 + 40m", "42m"], "\\$40 once, and \\$2 for each mile.",
               ["That charges \\$40 a mile.", "That charges \\$42 a mile and nothing for the day."]),
        inp("cost", "Cost = 40 + 2m. What does a **30-mile** day cost?", 100, "2 × 30 = 60. Then add 40.", unit="dollars", review=False),
        inp("miles", "Your truck budget is \\$120. Solve **40 + 2m = 120** to find how many miles that covers.", 40, "Subtract 40: 2m = 80. Divide by 2.", unit="miles",
            mistakes=[{"answer": 60, "feedback": "Take off the \\$40 day charge before dividing by 2."}]),
        choice("helpers", "Three helpers each carry b boxes and 2 bags on a trip. Altogether that's 3(b + 2). Multiplied out, that is…", ["3b + 6", "3b + 2", "b + 6"],
               "The 3 multiplies both the b and the 2.", ["The 2 bags get multiplied by 3 as well.", "The b boxes get multiplied by 3 as well."]),
        inp("movers", "Movers A charge \\$100 plus \\$50 an hour. Movers B charge \\$75 an hour. After how many hours do they cost the same? Solve 100 + 50h = 75h.", 4,
            "Take 50h from both sides: 100 = 25h. Divide by 25.", unit="hours"),
        choice("six-hours", "The move will take 6 hours. Which movers cost less?", ["Movers A: \\$400 against \\$450", "Movers B: \\$450 against \\$400", "They cost the same"],
               "A: 100 + 50 × 6 = 400. B: 75 × 6 = 450.", ["\\$450 is B's total, and it's the higher one.", "They only match at 4 hours."], review=False),
        inp("drive", "t = d ÷ s. The new place is **90 miles** away and the truck averages **45 miles per hour**. How long is the drive?", 2, "90 ÷ 45 = 2.", unit="hours", review=False),
        inp("elevator", "The elevator carries at most 600 pounds. You weigh 150 and each box weighs 30, so 150 + 30b ≤ 600. What is the most boxes you can take on one ride?", 15,
            "Subtract 150: 30b ≤ 450. Divide by 30: b ≤ 15.", unit="boxes", mistakes=[{"answer": 20, "feedback": "Take your own 150 pounds off first."}]),
    ]
    pool = [
        inp("p1", "Simplify **6n + 2n**. The answer is ?n: give the number.", 8, "Six of them and two more.", pool=True, review=False),
        inp("p2", "Solve **4x − 2 = 18**.", 5, "Add 2: 4x = 20. Divide by 4.", pool=True, review=False),
        choice("p3", "Solve −2x < 8.", ["x > −4", "x < −4", "x > 4"], "Divide by −2 and flip the sign.", ["Dividing by a negative flips the sign.", "8 ÷ (−2) is −4."], pool=True, review=False),
        tf("p4", "5(x + 1) = 5x + 1", False, "The 5 multiplies the 1 as well: 5x + 5.", pool=True, review=False),
        inp("p5", "Solve **7x = 4x + 21**.", 7, "Take 4x from both sides: 3x = 21.", pool=True, review=False),
        inp("p6", "F = 1.8C + 32. What is **30 °C** in Fahrenheit?", 86, "1.8 × 30 = 54. Then add 32.", unit="°F", pool=True, review=False),
        choice("p7", "A job pays \\$18 an hour plus a \\$50 bonus. Which formula gives the pay for h hours?", ["50 + 18h", "18 + 50h", "68h"], "The bonus once, plus \\$18 for each hour.",
               ["That pays \\$50 an hour.", "That pays the bonus again every hour."], pool=True, review=False),
    ]
    C.lesson("letters-mix", "Moving day", 7, "🚚",
             "A mixed review. After this you can use formulas, equations and inequalities together on one real day.", [p] + qs + pool)


def build(C):
    C.unit("letters", "Letters for numbers", "Formulas, equations and inequalities: how a letter lets you work with a number you don't know yet.")
    for f in (plumber, number_trick, solve_bill, two_plans, fahrenheit, budget, letters_mix):
        f(C)
