"""Unit 1 · Below zero and in between: negative numbers and fractions."""
from kit import *


# ------------------------------------------------------------------ 1. below zero
def below_zero(C):
    p = Scene("night", "A cold night", "A number line from negative 10 to 10 with a marker at 5.")
    X = p.numline("n", -10, 10, every=5, y=160)
    p.path("h1", hop(X(5), X(0), 146, 24), "sky", line=3, o=0)
    p.text("h1t", X(2.5), 112, "5 colder", 14, "sky", o=0)
    p.ball("m", X(5), 160, 10, "mint")
    p.text("r", 170, 56, "5 °F at dinner", 21)
    p.frame("A winter evening. It's **5 °F** at dinner, and by dawn it will be **12 degrees colder**.")
    p.frame("Five degrees colder brings you to zero. But the night isn't done: there are 7 more degrees to fall. Where do they go?",
            {"m": {"x": X(0)}, "h1": {"o": 1}, "h1t": {"o": 1}, "r": {"text": "0 °F, and still falling"}})

    s = Scene("line", "The line keeps going", "A number line. The marker goes from 5 down past zero to negative 7.")
    X = s.numline("n", -10, 10, every=5, y=160)
    s.path("h1", hop(X(5), X(0), 146, 24), "sky", line=3)
    s.path("h2", hop(X(0), X(-7), 146, 28), "sky", line=3, o=0)
    s.text("h2t", X(-3.5), 108, "7 colder", 14, "sky", o=0)
    s.text("neg", X(-5), 226, "negative numbers", 14, "mint", o=0)
    s.text("pos", X(5), 226, "positive numbers", 14, o=0)
    s.ball("m", X(0), 160, 10, "mint")
    s.text("r", 170, 56, "0", 22)
    s.frame("Zero isn't the end of the line. It's one **marked point**, and the line runs on past it.")
    s.frame("Numbers left of zero are **negative**. They're written with a minus sign: −1, −2, −3. Say “negative three”.",
            {"neg": {"o": 1}, "pos": {"o": 1}})
    s.frame("Seven more degrees of cold land on **−7**. So 5 − 12 = −7: seven below zero.",
            {"m": {"x": X(-7)}, "h2": {"o": 1}, "h2t": {"o": 1}, "r": {"text": "5 − 12 = −7"}},
            ask="Is −7 a real temperature?", more="Yes. Zero on a Fahrenheit thermometer is just where its inventor put the mark. Nothing special happens to the air there, so the scale keeps going below it.")

    q1 = inp("drop", "It's **{=a} °F** and the temperature falls **{=d} degrees**. What is it now?", "=a-d",
             "{=a} of the drop gets you to zero. The other {=d-a} take you to {=a-d}.",
             vars={"a": [2, 3, 4], "d": [6, 8, 9]}, unit="°F",
             mistakes=[{"answer": "=d-a", "feedback": "That's how far below zero you end up. Below zero needs a minus sign."},
                       {"answer": "=a+d", "feedback": "Falling means moving left on the line, so subtract."}])

    o = Scene("less", "Which is colder?", "A number line with markers at negative 8 and negative 3.")
    X = o.numline("n", -10, 10, every=5, y=150)
    o.ball("a", X(-8), 150, 10, "sky")
    o.ball("b", X(-3), 150, 10, "mint")
    o.text("at", X(-8), 122, "−8", 18, "sky")
    o.text("bt", X(-3), 122, "−3", 18, "mint")
    o.path("d1", "M{} 204H{}".format(f1(X(-8)), f1(X(0))), "sky", line=4, o=0)
    o.path("d2", "M{} 230H{}".format(f1(X(-3)), f1(X(0))), "mint", line=4, o=0)
    o.text("d1t", X(0) + 10, 209, "8 from zero", 14, "sky", anchor="start", o=0)
    o.text("d2t", X(0) + 10, 235, "3 from zero", 14, "mint", anchor="start", o=0)
    o.text("r", 170, 56, "colder  ←      → warmer", 17)
    o.frame("Two cold mornings: **−8 °F** and **−3 °F**. Which is colder? On the line, **further left is always less**.")
    o.frame("−8 sits left of −3, so −8 is less, even though 8 is bigger than 3. The number without its sign tells you how **far from zero** you are.",
            {"d1": {"o": 1}, "d2": {"o": 1}, "d1t": {"o": 1}, "d2t": {"o": 1}, "r": {"text": "−8 is less than −3"}})

    q2 = choice("coldest", "Which of these temperatures is the coldest?", ["−15 °F", "−2 °F", "0 °F", "5 °F"],
                "−15 is furthest left on the line, so it's the least.",
                ["It's below zero, but only just. −15 is much further left.", "Zero isn't the bottom. Every negative number is less than zero.", "That's the warmest of the four."])

    a = Scene("warm", "Coming back up", "A number line. The marker goes from negative 7 up to 3.")
    X = a.numline("n", -10, 10, every=5, y=160)
    a.path("h1", hop(X(-7), X(0), 146, 28), "amber", line=3, o=0)
    a.path("h2", hop(X(0), X(3), 146, 18), "amber", line=3, o=0)
    a.path("h3", hop(X(0), X(5), 146, 24), "amber", line=3, o=0)
    a.text("h1t", X(-3.5), 108, "7", 16, "amber", o=0)
    a.text("h2t", X(1.5), 118, "3", 16, "amber", o=0)
    a.text("h3t", X(2.5), 112, "5", 16, "amber", o=0)
    a.ball("m", X(-7), 160, 10, "mint")
    a.text("r", 170, 56, "−7 °F at dawn", 21)
    a.frame("**Subtracting moves left. Adding moves right.** By noon it's 10 degrees warmer than −7.")
    a.frame("The first 7 degrees bring you back to zero.", {"m": {"x": X(0)}, "h1": {"o": 1}, "h1t": {"o": 1}, "r": {"text": "7 of the 10 used"}})
    a.frame("The 3 that are left land on **3**. So −7 + 10 = 3.", {"m": {"x": X(3)}, "h2": {"o": 1}, "h2t": {"o": 1}, "r": {"text": "−7 + 10 = 3"}})

    q3 = inp("rise", "It's **−{=a} °F** at dawn and **{=u} degrees** warmer by noon. What is it at noon?", "=u-a",
             "{=a} degrees get you up to zero. The {=u-a} left over land on {=u-a}.",
             vars={"a": [4, 5, 6], "u": [9, 10, 12]}, unit="°F",
             mistakes=[{"answer": "=a+u", "feedback": "You started below zero. Part of the warming is spent getting back up to zero."},
                       {"answer": "=a-u", "feedback": "Warmer means moving right. You end above zero here."}])

    q4 = inp("apart", "One town is at **−7 °F** and another is at **5 °F**. How many degrees apart are they?", 12,
             "From −7 up to zero is 7. From zero up to 5 is 5 more. 7 + 5 = 12.", unit="degrees",
             mistakes=[{"answer": 2, "feedback": "That's 7 − 5. The towns are on opposite sides of zero, so the two distances add."}],
             pic=pic("warm", 0, {"r": {"text": "how far from −7 to 5?"}}),
             after={"h1": {"o": 1}, "h1t": {"o": 1}, "h3": {"o": 1}, "h3t": {"o": 1}, "m": {"x": X(5)}, "r": {"text": "7 + 5 = 12"}})

    rule = cloze("rule", "Numbers left of zero are {{negative}}. Subtracting moves {{left}} on the number line, and adding moves {{right}}.",
                 ["positive", "up"], "Left is less, right is more, and zero is only a point on the way.")
    seq = order("sort", "Put these in order, coldest first.", ["−12 °F", "−5 °F", "0 °F", "3 °F"],
                "Read them off the line from left to right: −12, −5, 0, 3.", review=False)
    back = choice("answer", "It was 5 °F at dinner and 12 degrees colder at dawn. What did the thermometer say?",
                  ["−7 °F, seven below zero", "7 °F, the drop minus the start", "0 °F, it can't go lower"],
                  "5 down to zero, then 7 more: −7.",
                  ["7 is how far past zero it went. Past zero on the cold side is −7.", "Zero is a mark on the scale, not a floor."],
                  label="Back to the cold night", review=False)
    pool = [
        inp("bank", "You have **\\$40** in your account and a **\\$60** bill is paid from it. What does your balance say? Use a minus sign if it's below zero.", -20,
            "\\$40 of the bill empties the account. The other \\$20 puts it at −20: you owe the bank \\$20.", unit="dollars",
            mistakes=[{"answer": 20, "feedback": "It went \\$20 past zero. Below zero is written −20."}], pool=True, review=False),
        inp("elevator", "In a building, the lobby is floor 0 and the parking levels are −1 and −2. You get in on **floor 3** and ride down **5 floors**. Which floor are you on?", -2,
            "Three floors down is the lobby, floor 0. Two more is −2.", pool=True, review=False,
            mistakes=[{"answer": 2, "feedback": "You passed the lobby on the way down, so it's −2."}]),
        choice("lesser", "Which number is less: **−20** or **−3**?", ["−20", "−3", "They're equal"],
               "−20 is further left on the line. Owing \\$20 is worse than owing \\$3.",
               ["3 is the smaller distance from zero, but −3 sits to the right of −20.", "They're 17 apart."], pool=True, review=False),
        inp("valley", "The floor of Death Valley is about **−280 feet**: 280 feet below sea level. A hill nearby is at **120 feet**. How many feet higher is the hilltop than the valley floor?", 400,
            "280 feet up to sea level, then 120 more: 400.", unit="feet", pool=True, review=False,
            mistakes=[{"answer": 160, "feedback": "They're on opposite sides of zero, so add the two distances."}]),
        tf("greater", "−10 is greater than −2.", False, "−10 is further left, so it's less. −2 is the greater one.", pool=True, review=False),
        inp("sub", "A submarine is at **−300 feet** and rises **100 feet**. What is its depth now? Use a minus sign.", -200,
            "Rising is adding: −300 + 100 = −200. Still under water.", unit="feet", pool=True, review=False,
            mistakes=[{"answer": -400, "feedback": "Rising moves toward zero, not away from it."}]),
    ]
    C.lesson("below-zero", "What's colder than zero?", 8, "🥶",
             "After this you can add and subtract across zero on a number line, and tell which of two negative numbers is less.",
             [p, s, q1, o, q2, a, q3, q4, rule, seq, back] + pool,
             cards=[("left-less", "On a number line, which way is “less”?", "**Left.** So −8 is less than −3."),
                    ("far-from-zero", "What does a negative number tell you once you drop its sign?", "How **far from zero** it is. −7 is 7 steps left of zero.")])


# ------------------------------------------------------------------ 2. debts
def debts(C):
    fmt = lambda v: ("−" + str(abs(int(v))) if v < 0 else str(int(v)))
    p = Scene("wallet", "A debt disappears", "Two cards: plus 20 in cash and minus 50 owed to a friend.")
    p.chip("c", 36, 96, 120, 64, "+20", "mint", 26)
    p.chip("d", 184, 96, 120, 64, "−50", "coral", 26)
    p.text("cl", 96, 186, "cash in your pocket", 14)
    p.text("dl", 244, 186, "owed to a friend", 14)
    p.text("r", 170, 56, "What are you worth?", 20)
    p.frame("You have **\\$20** in your pocket, and you owe a friend **\\$50**.")
    p.frame("Your friend says, “Forget the \\$50.” Nobody hands you a cent. Did you just get richer? And by how much?",
            {"d": {"o": .25}, "dt": {"o": .3}, "dl": {"o": .4}, "r": {"text": "Debt canceled. Richer?"}})

    a = Scene("adding", "A debt is a negative", "A number line. The marker goes from 20 down to negative 30.")
    X = a.numline("n", -60, 60, step=10, every=2, y=160, fmt=fmt)
    a.path("h", hop(X(20), X(-30), 146, 32), "coral", line=3, o=0)
    a.text("ht", X(-5), 100, "+ (−50)", 15, "coral", o=0)
    a.ball("m", X(20), 160, 10, "mint")
    a.text("r", 170, 52, "20 in cash", 21)
    a.frame("A debt is a **negative** amount of money. \\$20 in cash with a \\$50 debt is 20 + (−50).", {"r": {"text": "20 + (−50)"}})
    a.frame("Adding a negative pulls you **left**, exactly like subtracting: 20 − 50 = **−30**. All told, you're worth −\\$30.",
            {"m": {"x": X(-30)}, "h": {"o": 1}, "ht": {"o": 1}, "r": {"text": "20 + (−50) = −30"}})

    q1 = inp("add-neg", "You have **\\${=a}** in cash and a debt of **\\${=d}**. What is {=a} + (−{=d})?", "=a-d",
             "Adding −{=d} moves {=d} to the left: {=a} − {=d} = {=a-d}.", vars={"a": [10, 20, 30], "d": [40, 50, 70]},
             mistakes=[{"answer": "=d-a", "feedback": "It ends below zero, so it needs a minus sign."},
                       {"answer": "=a+d", "feedback": "A debt pulls left. Subtract it."}])

    c = Scene("cancel", "Taking a debt away", "A number line. A minus 50 card fades and the marker moves from negative 30 up to 20.")
    X = c.numline("n", -60, 60, step=10, every=2, y=170, fmt=fmt)
    c.chip("d", 226, 22, 88, 40, "−50", "coral", 19)
    c.path("h", hop(X(-30), X(20), 156, 32), "mint", line=3, o=0)
    c.text("ht", X(-5), 110, "50 to the right", 14, "mint", o=0)
    c.ball("m", X(-30), 170, 10, "mint")
    c.text("r", 26, 48, "−30 − (−50)", 20, anchor="start")
    c.frame("You're at −30, and the −50 debt is part of what put you there. Canceling it means **taking it away**: −30 − (−50).")
    c.frame("Take away something that was pulling you left, and you move **right** by the same amount. −30 − (−50) = **20**.",
            {"d": {"o": 0}, "dt": {"o": 0}, "m": {"x": X(20)}, "h": {"o": 1}, "ht": {"o": 1}, "r": {"text": "−30 − (−50) = 20"}})
    c.frame("So **subtracting a negative is adding**. Two minus signs side by side act like one plus: −30 + 50 = 20.",
            {"r": {"text": "− (−50)  is  + 50"}})

    q2 = choice("seven", "What is 7 − (−2)?", ["9", "5", "−9", "−5"],
                "Taking away −2 is adding 2: 7 + 2 = 9.",
                ["That's 7 − 2. The second minus sign turns it into adding.", "Start at positive 7 and move 2 to the right.", "Start at positive 7. Taking away a negative moves right."])
    q3 = inp("cancel-q", "You're worth **−{=a}** and a debt of **{=b}** is canceled. What is −{=a} − (−{=b})?", "=b-a",
             "Taking away −{=b} is adding {=b}: −{=a} + {=b} = {=b-a}.", vars={"a": [20, 30, 40], "b": [50, 60, 90]},
             mistakes=[{"answer": "=0-a-b", "feedback": "That piles the debt on again. Canceling it moves you right."}])

    t = Scene("pattern", "Is that a trick?", "Five subtractions in a column. The answers go up by one each line.")
    ids = t.eqlines("l", 150, 60, [("5 − 2", "3"), ("5 − 1", "4"), ("5 − 0", "5"), ("5 − (−1)", "6"), ("5 − (−2)", "7")], size=21, gap=36, shown=3)
    t.text("s1", 272, 88, "one more", 14, "mint")
    t.text("s2", 272, 107, "each time", 14, "mint")
    t.frame("Check it with a pattern. Each line takes away **one less** than the line before, so each answer is **one more**.")
    t.frame("After taking away 0 comes taking away −1. The pattern says the answer goes up again: 5 − (−1) = **6**.", show(ids[3]))
    t.frame("And 5 − (−2) = **7**. The rule isn't a trick. It's the only way the pattern can carry on past zero.", show(ids[4]))

    q4 = inp("ten", "Keep the pattern going. What is **10 − (−{=n})**?", "=10+n",
             "Taking away −{=n} adds {=n}: 10 + {=n} = {=10+n}.", vars={"n": [3, 4, 6]},
             mistakes=[{"answer": "=10-n", "feedback": "That's 10 − {=n}. The second minus sign flips it to adding."}])
    rule = cloze("rule", "Adding a negative moves {{left}}. Subtracting a negative moves {{right}}, so it is the same as {{adding}}.",
                 ["subtracting", "down"], "A debt added pulls you down. A debt removed lifts you by the same amount.")
    q5 = inp("both", "You're worth **−30**. A debt of **50** is canceled, then you borrow **10** more. What are you worth now? That's −30 − (−50) + (−10).", 10,
             "−30 + 50 = 20. Then the new debt: 20 − 10 = 10.", review=False,
             mistakes=[{"answer": -90, "feedback": "Canceling the 50 moves you right, to 20. Only the new 10 pulls left."}])
    back = choice("answer", "Your friend cancels the \\$50 you owe. Nobody hands you any cash. Did you get richer?",
                  ["Yes, by \\$50. You went from −30 to 20", "No. You still have only \\$20 in cash", "No. You're \\$50 poorer"],
                  "What you're worth is cash plus debts. Taking away −50 moved you 50 to the right.",
                  ["The cash didn't change, but the −50 that counted against you is gone.", "A debt going away can only help."],
                  label="Back to the debt", review=False)
    pool = [
        inp("feels", "The air is **10 °F**. The wind adds **−25** to how cold it feels. What does it feel like? That's 10 + (−25).", -15,
            "Adding −25 moves 25 to the left: 10 − 25 = −15.", unit="°F", pool=True, review=False,
            mistakes=[{"answer": 15, "feedback": "It ends up below zero. Don't lose the minus sign."}, {"answer": 35, "feedback": "The wind makes it feel colder. Adding a negative moves left."}]),
        inp("refund", "Your account is at **−15** dollars. The bank takes back a **35**-dollar fee it charged by mistake. What is −15 − (−35)?", 20,
            "Taking away −35 adds 35: −15 + 35 = 20.", pool=True, review=False,
            mistakes=[{"answer": -50, "feedback": "The fee is being removed, not charged again."}]),
        choice("same", "Which is the same as **9 − (−4)**?", ["9 + 4", "9 − 4", "−9 − 4"],
               "Subtracting a negative is adding.", ["One minus sign would give that. Here there are two side by side.", "The 9 is positive, and so is the result: 13."], pool=True, review=False),
        inp("zero", "What is **−6 − (−6)**?", 0, "Take away exactly what you owe and you're at zero: −6 + 6 = 0.", pool=True, review=False,
            mistakes=[{"answer": -12, "feedback": "That adds another −6. Taking −6 away moves right, to zero."}]),
        tf("more", "Subtracting a negative number always leaves you with more than you started with.", True,
           "It moves you to the right on the line, every time.", pool=True, review=False),
        inp("mixed", "What is **8 + (−12)**?", -4, "Adding −12 moves 12 left: 8 − 12 = −4.", pool=True, review=False,
            mistakes=[{"answer": 4, "feedback": "You pass zero on the way, so the answer is negative."}, {"answer": 20, "feedback": "Adding a negative moves left."}]),
    ]
    C.lesson("debts", "Why canceling a debt makes you richer", 8, "💸",
             "After this you can add and subtract negative numbers, and say why subtracting a negative adds.",
             [p, a, q1, c, q2, q3, t, q4, rule, q5, back] + pool,
             cards=[("sub-neg", "What does subtracting a negative number do?", "The same as **adding**: 5 − (−3) = 5 + 3 = 8."),
                    ("add-neg", "What does adding a negative number do?", "The same as **subtracting**: 20 + (−50) = 20 − 50 = −30.")])


# ------------------------------------------------------------------ 3. two negatives
def two_negatives(C):
    fmt = lambda v: ("−" + str(abs(int(v))) if v < 0 else str(int(v)))

    def base(sc, y=164):
        X = sc.numline("n", -40, 40, step=10, y=y, fmt=fmt, size=13)
        sc.text("cap", 170, y + 56, "balance, compared with today", 13)
        return X

    p = Scene("gym", "A monthly payment", "A number line of your balance compared with today. A marker sits at zero.")
    X = base(p)
    p.ball("m", X(0), 164, 10, "mint")
    p.text("r", 170, 56, "−10 every month", 21)
    p.frame("A gym membership takes **\\$10** out of your account every month. Each month changes your balance by **−10**.")
    p.frame("Three months from now you'll be \\$30 lower than today. That part is easy. But where was your balance three months **ago**?",
            {"r": {"text": "3 months ago: higher or lower?"}})

    f = Scene("forward", "Three months ahead", "Three hops to the left, from zero to negative 30.")
    X = base(f)
    for i in range(3):
        f.path("h%d" % i, hop(X(-10 * i), X(-10 * i - 10), 150, 20), "coral", line=3, o=(None if i == 0 else 0))
    f.ball("m", X(-10), 164, 10, "mint")
    f.text("r", 170, 56, "1 × (−10) = −10", 21)
    f.frame("One month ahead is one hop of −10.")
    f.frame("Three months is three hops: (−10) + (−10) + (−10). Multiplying is repeated adding, so that's 3 × (−10) = **−30**.",
            {"h1": {"o": 1}, "h2": {"o": 1}, "m": {"x": X(-30)}, "r": {"text": "3 × (−10) = −30"}})
    f.frame("A positive number times a negative number is **negative**.", {"r": {"text": "positive × negative = negative"}})

    q1 = inp("fwd", "A streaming plan takes **\\${=p}** a month. How does your balance change in **{=n} months**? That's {=n} × (−{=p}).", "=0-n*p",
             "{=n} hops of −{=p} make −{=n*p}.", vars={"p": [5, 10, 20], "n": [3, 4, 6]},
             mistakes=[{"answer": "=n*p", "feedback": "The money is leaving, so the change is negative."}])

    t = Scene("table", "Now run it backward", "A column of multiplications by negative 10. The answers rise by 10 each line.")
    rows = [("3 × (−10)", "−30"), ("2 × (−10)", "−20"), ("1 × (−10)", "−10"), ("0 × (−10)", "0"), ("(−1) × (−10)", "10"), ("(−2) × (−10)", "20"), ("(−3) × (−10)", "30")]
    ids = t.eqlines("l", 150, 44, rows, size=18, gap=30, shown=4)
    t.text("s1", 276, 82, "10 more", 14, "mint")
    t.text("s2", 276, 101, "each line", 14, "mint")
    t.frame("Count the months down toward today. Each line is one month earlier, and each answer is **10 more** than the one above it.")
    t.frame("Don't stop at today. One month **ago** is month −1, and the pattern says 10 more again: (−1) × (−10) = **10**.", show(ids[4]))
    t.frame("Three months ago: (−3) × (−10) = **30**. You had \\$30 more than today. A negative times a negative is **positive**.", show(ids[5], ids[6]),
            ask="Why does going back undo it?", more="Each payment made your balance lower. Step back in time before a payment and that drop hasn't happened yet, so the balance is higher. Reversing a loss is a gain.")

    q2 = choice("neg-neg", "What is (−4) × (−5)?", ["20", "−20", "−9", "9"], "4 × 5 = 20, and two negatives give a positive.",
                ["The size is right, but two negatives multiply to a positive.", "That's (−4) + (−5). This is multiplying.", "Multiply 4 by 5, then work out the sign."])

    g = Scene("signs", "All four cases", "Four lines showing the sign of a product for each pair of signs.")
    g.lines("a", 170, 58, ["positive × positive = positive", "negative × negative = positive"], size=17, gap=30, anchor="middle", color="mint", shown=2)
    g.lines("b", 170, 128, ["positive × negative = negative", "negative × positive = negative"], size=17, gap=30, anchor="middle", color="sky", shown=2)
    g.text("dv", 170, 214, "−30 ÷ (−10) = 3", 20, o=0)
    g.frame("**Same signs** give a positive. **Different signs** give a negative. That covers every case.")
    g.frame("Division undoes multiplication, so it follows the same rule. −30 ÷ (−10) = **3**, because 3 × (−10) = −30.", show("dv"))

    q3 = inp("div1", "What is **(−24) ÷ (−6)**?", 4, "24 ÷ 6 = 4, and the signs are the same, so it's positive.",
             mistakes=[{"answer": -4, "feedback": "Same signs give a positive."}])
    q4 = inp("div2", "What is **(−{=a*b}) ÷ {=b}**?", "=0-a", "{=a*b} ÷ {=b} = {=a}. The signs differ, so the answer is −{=a}.", vars={"a": [3, 5, 6], "b": [2, 4]},
             mistakes=[{"answer": "=a", "feedback": "One number is negative and one is positive. Different signs give a negative."}], review=False)
    q5 = choice("which-neg", "Which of these comes out **negative**?", ["(−3) × 5", "(−3) × (−5)", "3 × 5", "(−15) ÷ (−5)"],
                "It's the only one where the two signs differ.", ["Same signs: positive 15.", "Both are positive: 15.", "Same signs: positive 3."], review=False)
    rule = cloze("rule", "Multiply or divide two numbers with the {{same}} sign and the answer is positive. With {{different}} signs it is {{negative}}.",
                 ["zero", "larger"], "Same signs, positive. Different signs, negative.")
    q6 = inp("three", "What is **(−2) × (−3) × (−1)**?", -6, "(−2) × (−3) = 6. Then 6 × (−1) = −6. Two of the minus signs cancel and the third is left over.",
             mistakes=[{"answer": 6, "feedback": "Two of the negatives pair off into a positive. The third still counts."}], review=False)
    back = choice("answer", "The membership changes your balance by −10 a month. Compared with today, where was your balance 3 months ago?",
                  ["\\$30 higher: (−3) × (−10) = 30", "\\$30 lower: 3 × (−10) = −30", "The same as today"],
                  "Three payments hadn't happened yet, so you still had that \\$30.",
                  ["That's three months from now. Going back in time undoes the payments.", "Three payments have left your account since then."],
                  label="Back to the gym", review=False)
    pool = [
        inp("diver", "A diver sinks **4 feet every second**, a change of −4 a second. Compared with now, where is she after **5 seconds**? Use a minus sign for lower.", -20,
            "5 × (−4) = −20.", unit="feet", pool=True, review=False, mistakes=[{"answer": 20, "feedback": "She's going down, so the change is negative."}]),
        inp("diver-ago", "A diver sinks 4 feet every second, a change of −4 a second. How many feet **higher** was she **5 seconds ago**?", 20,
            "(−5) × (−4) = 20. Going back in time undoes the sinking.", unit="feet", pool=True, review=False),
        inp("square", "What is **(−7) × (−7)**?", 49, "7 × 7 = 49, and the signs match, so it's positive.", pool=True, review=False,
            mistakes=[{"answer": -49, "feedback": "Same signs give a positive."}]),
        tf("div-neg", "A negative number divided by a negative number is negative.", False, "Same signs give a positive: −30 ÷ (−10) = 3.", pool=True, review=False),
        inp("freezer", "A freezer cools by **3 degrees an hour**, a change of −3 an hour. It reads **0°** now. What did it read **4 hours ago**?", 12,
            "(−4) × (−3) = 12. Four hours ago it was 12 degrees warmer.", unit="°", pool=True, review=False,
            mistakes=[{"answer": -12, "feedback": "That's 4 hours from now. Earlier, it hadn't cooled yet."}]),
        choice("same-as", "Which has the same answer as **(−6) × (−2)**?", ["6 × 2", "(−6) × 2", "6 × (−2)"],
               "Both are 12. Two negatives multiply to a positive.", ["One negative: that's −12.", "One negative: that's −12."], pool=True, review=False),
        inp("forty", "What is **(−40) ÷ 8**?", -5, "40 ÷ 8 = 5, and the signs differ, so it's −5.", pool=True, review=False,
            mistakes=[{"answer": 5, "feedback": "Different signs give a negative."}]),
    ]
    C.lesson("two-negatives", "Why two negatives make a positive", 8, "✖️",
             "After this you can multiply and divide with negative numbers, and explain where the sign rule comes from.",
             [p, f, q1, t, q2, g, q3, q4, q5, rule, q6, back] + pool,
             cards=[("neg-times-neg", "Why is (−3) × (−10) positive?", "Losing 10 a month, three months **ago** you had 30 **more**. Same signs give a positive."),
                    ("sign-rule", "What sign do you get when you multiply or divide two numbers with different signs?", "**Negative.** 4 × (−5) = −20.")])


# ------------------------------------------------------------------ 4. the third-pound burger
BX, BW = 84, 232   # bars with a stacked fraction on their left


def third_pound(C):
    p = Scene("burgers", "Two burgers, one price", "Two cards: a third of a pound and a quarter of a pound, at the same price.")
    p.rect("a", 34, 84, 124, 78, "sand", r=14)
    p.frac("af", 84, 122, 1, 3, 22, "ink")
    p.text("al", 124, 130, "lb", 20, "ink")
    p.rect("b", 182, 84, 124, 78, "sand", r=14)
    p.frac("bf", 232, 122, 1, 4, 22, "ink")
    p.text("bl", 272, 130, "lb", 20, "ink")
    p.text("pr", 170, 200, "same price", 16)
    p.text("r", 170, 50, "Which is the better deal?", 19)
    p.frame("In the 1980s the A&W chain sold a **third-pound** burger for the same price as a rival's **quarter-pounder**. It sold badly.")
    p.frame("The owner later wrote that many customers thought " + F(1, 3) + " was **less** than " + F(1, 4) + ", because 3 is less than 4. Were they right?")

    s = Scene("parts", "Cut into equal parts", "A bar cut into 4 parts and a bar cut into 3 parts, with one part of each filled.")
    s.rect("w", 40, 62, 260, 46, "slate", r=6)
    s.bar("A", 40, 62, 260, 46, 4, 1, o=0)
    s.text("At", 170, 50, "one pound", 15)
    s.bar("B", 40, 164, 260, 46, 3, 1, o=0)
    s.text("Bt", 170, 152, "1 of 3 equal parts", 15, o=0)
    s.frame("Picture one pound of beef as a bar. A fraction starts by cutting the whole into **equal parts**.")
    s.frame("Cut it into 4 and take 1 part: that's " + F(1, 4) + ". The **bottom** number says how many equal parts. The **top** says how many you get.",
            {"w": {"o": 0}, "Ab": {"o": .8}, "Af": {"o": 1}, "At": {"text": "1 of 4 equal parts"}})
    s.frame("Cut the same pound into only 3 parts, and each part has to be **bigger**. So " + F(1, 3) + " is more than " + F(1, 4) + ".",
            {"Bb": {"o": .8}, "Bf": {"o": 1}, "Bt": {"o": 1}})

    q1 = choice("slices", "A pie is cut into equal slices. Which way of cutting gives the **biggest** single slice?",
                ["Into 5 slices", "Into 8 slices", "Into 12 slices"],
                "Fewer parts means bigger parts. " + F(1, 5) + " is more than " + F(1, 8) + " or " + F(1, 12) + ".",
                ["More slices, so each one is thinner than a fifth.", "Twelve slices are the thinnest of the three."])

    c = Scene("count", "The top number counts", "A bar with 3 of 4 parts filled, then a bar with 5 of 8 parts filled.")
    c.bar("A", 40, 62, 260, 46, 4, 3)
    c.text("At", 170, 50, "3 parts, each a quarter", 15)
    c.bar("B", 40, 164, 260, 46, 8, 5, o=0)
    c.text("Bt", 170, 152, "8 squares: 3 eaten, 5 left", 15, o=0)
    c.frame("The top number **counts** parts. " + F(3, 4) + " is three parts, each one a quarter. Say “three quarters” or “three fourths”.")
    c.frame("A chocolate bar has 8 squares and you eat 3. " + F(3, 8) + " is gone and " + F(5, 8) + " is left. Together they make all 8 parts.",
            {"Bb": {"o": .8}, "Bf": {"o": 1}, "Bt": {"o": 1}})

    q2 = inp("left", "A chocolate bar has **8** equal squares. You eat **{=e}** of them. What fraction is left? It's " + F("?", 8) + ": give the top number.", "=8-e",
             "8 − {=e} = {=8-e} squares are left, out of 8.", vars={"e": [1, 3, 5]},
             mistakes=[{"answer": "=e", "feedback": "That's the part you ate. The question asks what's left."}])

    e = Scene("same", "Same amount, new name", "Three bars: one half, two quarters and four eighths, all the same length.")
    for i, (n, k) in enumerate([(2, 1), (4, 2), (8, 4)]):
        y = 34 + i * 76
        e.bar("b%d" % i, BX, y, BW, 44, n, k, o=(None if i == 0 else 0))
        e.frac("f%d" % i, 44, y + 20, k, n, 18, o=(None if i == 0 else 0))
    e.frame("Half a bar: 1 of 2 parts.")
    e.frame("Cut every part in two. Now it's 2 of 4 parts, and exactly the **same amount** of chocolate.", mg({"b1b": {"o": .8}, "b1f": {"o": 1}}, fo("f1", 1)))
    e.frame("Cut again: 4 of 8. Doubling the top and bottom together changes the name, not the amount: " + F(1, 2) + " = " + F(2, 4) + " = " + F(4, 8) + ".",
            mg({"b2b": {"o": .8}, "b2f": {"o": 1}}, fo("f2", 1)),
            ask="Does it only work with doubling?", more="No. Multiply the top and bottom by 3, or 5, or anything else, as long as it's the same number for both. Dividing both works too. That's called **simplifying**: " + F(4, 8) + " simplifies to " + F(1, 2) + ".")

    q3 = inp("rename", F(1, 3) + " = " + F("?", "{=3*k}") + ". What is the top number?", "=k",
             "The bottom was multiplied by {=k}, so the top is too: 1 × {=k} = {=k}.", vars={"k": [2, 3, 4]})
    q4 = choice("simplify", "Which fraction is the same amount as " + F(6, 8) + "?", [F(3, 4), F(2, 3), F(6, 4)],
                "Divide the top and bottom by 2: " + F(6, 8) + " = " + F(3, 4) + ".",
                ["That's the same as " + F(6, 9) + ", not " + F(6, 8) + ".", "The bottom changed but the top didn't, so the amount changed too."])

    m = Scene("compare", "Which is more?", "Two thirds and three quarters as bars, then both recut into twelfths: 8 against 9.")
    m.bar("A", BX, 58, BW, 44, 3, 2, color="sky")
    m.bar("A2", BX, 58, BW, 44, 12, 8, color="sky", o=0)
    m.frac("fa", 44, 78, 2, 3, 18, "sky")
    m.frac("fa2", 44, 78, 8, 12, 18, "sky", o=0)
    m.bar("B", BX, 150, BW, 44, 4, 3)
    m.bar("B2", BX, 150, BW, 44, 12, 9, o=0)
    m.frac("fb", 44, 170, 3, 4, 18, "mint")
    m.frac("fb2", 44, 170, 9, 12, 18, "mint", o=0)
    m.text("r", 170, 236, "", 16)
    m.frame("Which is more, " + F(2, 3) + " or " + F(3, 4) + "? The parts are different sizes, so you can't just compare 2 with 3.")
    m.frame("Give both the same bottom number. 12 works, because 3 and 4 both go into it. " + F(2, 3) + " = " + F(8, 12) + " and " + F(3, 4) + " = " + F(9, 12) + ".",
            mg(hide("Ab", "Af", "Bb", "Bf"), {"A2b": {"o": .8}, "A2f": {"o": 1}, "B2b": {"o": .8}, "B2f": {"o": 1}}, fo("fa", 0), fo("fb", 0), fo("fa2", 1), fo("fb2", 1)))
    m.frame("Now the parts match, so compare the tops: 9 beats 8. " + F(3, 4) + " is more, by one twelfth.", {"r": {"text": "9 twelfths beats 8 twelfths"}})

    q5 = choice("which-more", "Which is more: " + F(3, 5) + " or " + F(1, 2) + "?", [F(3, 5), F(1, 2), "They're equal"],
                "In tenths: " + F(3, 5) + " = " + F(6, 10) + " and " + F(1, 2) + " = " + F(5, 10) + ". Six tenths wins.",
                ["Half is " + F(5, 10) + ". Three fifths is " + F(6, 10) + ".", "Rename both in tenths and compare the tops."])
    rule = cloze("rule", "The bottom number says how many equal {{parts}} make the whole. More parts means each one is {{smaller}}. Multiply the top and bottom by the same number and the amount stays the {{same}}.",
                 ["bigger", "double"], "Bottom: how many parts. Top: how many you have.")
    back = choice("answer", "So which burger had more meat?", ["The third-pounder", "The quarter-pounder", "Neither: they weigh the same"],
                  "A pound cut into 3 gives bigger parts than a pound cut into 4. Customers were being offered more beef for the same money.",
                  ["4 is more than 3, but the 4 counts parts. More parts, smaller burger.", "In twelfths, " + F(1, 3) + " = " + F(4, 12) + " and " + F(1, 4) + " = " + F(3, 12) + "."],
                  label="Back to the burgers", review=False)
    pool = [
        choice("largest", "Which is the largest?", [F(1, 2), F(1, 3), F(1, 6)], "Fewest parts, biggest parts.",
               ["Thirds are smaller than halves.", "Sixths are the smallest of the three."], pool=True, review=False),
        inp("tenths", F(2, 5) + " = " + F("?", 10) + ". What is the top number?", 4, "The bottom doubled, so the top doubles: 2 × 2 = 4.", pool=True, review=False),
        choice("wrench", "Two wrenches: " + F(3, 8) + " inch and " + F(1, 4) + " inch. Which is bigger?", [F(3, 8) + " inch", F(1, 4) + " inch", "They're the same size"],
               F(1, 4) + " = " + F(2, 8) + ", and 3 eighths beats 2 eighths.", ["A quarter is only 2 eighths.", "Rename the quarter in eighths."], pool=True, review=False),
        tf("four-sixths", F(4, 6) + " and " + F(2, 3) + " are the same amount.", True, "Divide the top and bottom of " + F(4, 6) + " by 2.", pool=True, review=False),
        inp("trip", "You've driven **30 miles** of a **40-mile** trip. What fraction is done? In its simplest form it's " + F("?", 4) + ": give the top number.", 3,
            F(30, 40) + ": divide the top and bottom by 10 to get " + F(3, 4) + ".", pool=True, review=False),
        choice("five-eighths", "Which is more: " + F(5, 8) + " or " + F(3, 4) + "?", [F(3, 4), F(5, 8), "They're equal"],
               F(3, 4) + " = " + F(6, 8) + ", and 6 eighths beats 5.", ["Rename " + F(3, 4) + " in eighths first.", "Three quarters is 6 eighths."], pool=True, review=False),
        choice("cup", "A recipe asks for " + F(2, 4) + " cup. Which measuring cup is that?", ["The " + F(1, 2) + " cup", "The " + F(1, 4) + " cup", "The " + F(1, 3) + " cup"],
               "Divide the top and bottom by 2.", ["That's only one of the two quarters.", "Two quarters make a half."], pool=True, review=False),
    ]
    C.lesson("third-pound", "Why a bigger burger lost to a smaller one", 9, "🍔",
             "After this you can read a fraction, tell which of two is bigger, and write the same amount with different numbers.",
             [p, s, q1, c, q2, e, q3, q4, m, q5, rule, back] + pool,
             cards=[("bottom-number", "In a fraction, what does the bottom number tell you?", "How many **equal parts** the whole is cut into. Bigger bottom, smaller parts."),
                    ("same-fraction", "How do you write a fraction as the same amount with a different bottom number?", "Multiply (or divide) the top and bottom by the **same** number: 1/2 = 2/4 = 4/8.")])


# ------------------------------------------------------------------ 5. leftovers
def leftovers(C):
    p = Scene("boxes", "Two boxes of leftovers", "Half a pizza in one box and a third of a pizza in another.")
    p.pie("A", 92, 116, 62, 2, 1)
    p.pie("B", 248, 116, 62, 3, 1)
    p.frac("fa", 92, 216, 1, 2, 18)
    p.frac("fb", 248, 216, 1, 3, 18)
    p.text("pl", 170, 124, "+", 28)
    p.frame("Friday's leftovers: **half** a pizza in one box and **a third** of a pizza in the other.")
    p.frame("You'd like one box in the fridge, not two. Does " + F(1, 2) + " + " + F(1, 3) + " fit in one box? Adding tops and bottoms would give " + F(2, 5) + ". Is that right?")

    s = Scene("same-size", "Slices of the same size", "A pizza cut into sixths. One slice, then two more.")
    s.pie("P", 170, 112, 78, 6, 1)
    s.path("g", wedge(170, 112, 78, 61.8, 118.2) + wedge(170, 112, 78, 121.8, 178.2), "sky", o=0)
    s.text("r", 170, 232, "1 sixth", 18)
    s.frame("Start with the easy case. This pizza is cut into sixths, and one slice is left: " + F(1, 6) + ".")
    s.frame("Add two more slices of the **same size**. Just count them: 1 + 2 = 3 slices. " + F(1, 6) + " + " + F(2, 6) + " = " + F(3, 6) + ".",
            {"g": {"o": 1}, "r": {"text": "1 sixth + 2 sixths = 3 sixths"}})
    s.frame("The bottom number didn't change. It only names the size of slice you're counting, like the word “sixths”.")

    q1 = inp("eighths", F(2, 8) + " + " + F(3, 8) + " = " + F("?", 8) + ". What is the top number?", 5, "2 eighths + 3 eighths = 5 eighths.", review=False)
    q2 = tf("not-tenths", F(1, 5) + " + " + F(2, 5) + " = " + F(3, 10), False,
            "Count fifths: 1 + 2 = 3 fifths, so it's " + F(3, 5) + ". The bottom number names the slice size. It doesn't get added.")

    w = Scene("why-not", "Could it be two fifths?", "A half and two fifths as bars. Two fifths is shorter.")
    w.bar("A", BX, 58, BW, 44, 2, 1, color="sand")
    w.frac("fa", 44, 78, 1, 2, 18)
    w.bar("B", BX, 150, BW, 44, 5, 2, color="sky")
    w.frac("fb", 44, 170, 2, 5, 18, "sky")
    w.path("g", "M{} 44V208".format(f1(BX + BW / 2)), "amber", line=2, o=0)
    w.text("r", 170, 238, "", 15, "amber")
    w.frame("Now the leftovers. Could " + F(1, 2) + " + " + F(1, 3) + " really be " + F(2, 5) + "? Line " + F(2, 5) + " up against a half.")
    w.frame(F(2, 5) + " is **less** than a half. But you started with a half and added more pizza. So adding tops and bottoms can't be right.",
            {"g": {"o": 1}, "r": {"text": "2 fifths stops short of the halfway line"}})

    q3 = choice("why", "Why can't " + F(1, 2) + " + " + F(1, 3) + " equal " + F(2, 5) + "?",
                [F(2, 5) + " is less than " + F(1, 2) + ", and adding pizza can't leave you with less", "5 can't be a bottom number", "It can: add the tops, then add the bottoms"],
                "A quick size check catches the mistake: the total has to be more than either part.",
                ["Fifths are fine. They're just the wrong size here.", "That gives " + F(2, 5) + ", which is smaller than the half you started with."], review=False)

    r = Scene("recut", "Recut them to match", "The half and the third are both recut into sixths, then counted together: five sixths.")
    A, B, R = (92, 112), (248, 112), 62
    r.pie("A", A[0], A[1], R, 2, 1)
    r.pie("A6", A[0], A[1], R, 6, 3, o=0)
    r.path("Ag", wedge(A[0], A[1], R, 181.8, 238.2) + wedge(A[0], A[1], R, 241.8, 298.2), "sky", o=0)
    r.pie("B", B[0], B[1], R, 3, 1, color="sky")
    r.pie("B6", B[0], B[1], R, 6, 2, color="sky", o=0)
    r.text("la", A[0], 212, "a half", 17)
    r.text("lb", B[0], 212, "a third", 17, "sky")
    r.frame("Slices of different sizes can't be counted together. So recut both pizzas into the **same size** of slice.")
    r.frame("**Sixths** work, because 2 and 3 both go into 6. The half becomes 3 sixths. The third becomes 2 sixths.",
            mg(hide("Ab", "Af", "Bb", "Bf"), {"A6b": {"o": .8}, "A6f": {"o": 1}, "B6b": {"o": .8}, "B6f": {"o": 1}, "la": {"text": "3 sixths"}, "lb": {"text": "2 sixths"}}))
    r.frame("Now count: 3 sixths + 2 sixths = **5 sixths**. " + F(1, 2) + " + " + F(1, 3) + " = " + F(5, 6) + ".",
            {"Ag": {"o": 1}, "B6f": {"o": .2}, "la": {"text": "5 sixths, in one box"}, "lb": {"text": ""}})

    q4 = order("steps", "Put the steps for " + F(1, 4) + " + " + F(1, 2) + " in order.",
               ["Pick a bottom number both fit into: 4", "Rename " + F(1, 2) + " as " + F(2, 4), "Add the tops: 1 + 2 = 3", "Write the answer: " + F(3, 4)],
               "Same bottom number first, then add the tops.")
    q5 = inp("add8", F(1, 4) + " + " + F(3, 8) + " = " + F("?", 8) + ". What is the top number?", 5,
             F(1, 4) + " = " + F(2, 8) + ". Then 2 + 3 = 5 eighths.", mistakes=[{"answer": 4, "feedback": "Rename " + F(1, 4) + " as " + F(2, 8) + " first. Then add the tops."}])

    m = Scene("room", "Room to spare", "A pizza box with five of six slices filled, and one empty slice.")
    m.pie("P", 170, 112, 78, 6, 5)
    m.path("g", wedge(170, 112, 78, 301.8, 358.2), "mint", o=0)
    m.text("r", 170, 232, "a whole box is 6 sixths", 17)
    m.frame("Subtracting works the same way. A whole box is " + F(6, 6) + ". Take away the " + F(5, 6) + " that's pizza.")
    m.frame(F(6, 6) + " − " + F(5, 6) + " = " + F(1, 6) + ". One slice's worth of room to spare.", {"g": {"o": 1}, "r": {"text": "6 sixths − 5 sixths = 1 sixth"}})

    q6 = inp("sub", F(3, 4) + " − " + F(1, 2) + " = " + F("?", 4) + ". What is the top number?", 1,
             F(1, 2) + " = " + F(2, 4) + ". Then 3 − 2 = 1 quarter.", mistakes=[{"answer": 2, "feedback": "Rename the half as " + F(2, 4) + " before you subtract."}])
    rule = cloze("rule", "To add or subtract fractions, first give them the same {{bottom}} number. Then add or subtract the {{tops}}, and keep the bottom.",
                 ["bottoms", "whole"], "Match the slice size, then count slices.")
    back = choice("answer", "Half a pizza plus a third of a pizza. Does it all fit in one box?",
                  ["Yes. It's " + F(5, 6) + " of a pizza, with " + F(1, 6) + " of the box to spare", "Yes. It's " + F(2, 5) + " of a pizza", "No. It's more than one whole pizza"],
                  "3 sixths + 2 sixths = 5 sixths.",
                  ["It fits, but " + F(2, 5) + " is less than the half you started with.", "A half and a third are 5 sixths, just short of a whole."],
                  label="Back to the leftovers", review=False)
    pool = [
        inp("tank", "A gas tank is " + F(1, 4) + " full. You add half a tank. Now it's " + F("?", 4) + " full: give the top number.", 3,
            "Half a tank is " + F(2, 4) + ". 1 + 2 = 3 quarters.", pool=True, review=False),
        choice("hike", "You hike " + F(1, 2) + " of a trail before lunch and " + F(1, 3) + " after. What fraction is still ahead of you?", [F(1, 6), F(1, 5), F(5, 6)],
               F(1, 2) + " + " + F(1, 3) + " = " + F(5, 6) + " done. " + F(6, 6) + " − " + F(5, 6) + " = " + F(1, 6) + " left.",
               ["Fifths don't come into it. Work in sixths.", "That's how much is behind you."], pool=True, review=False),
        tf("thirds", F(1, 3) + " + " + F(1, 3) + " = " + F(2, 6), False,
           "Count thirds: it's " + F(2, 3) + ". And " + F(2, 6) + " is the same as " + F(1, 3) + ", which would mean you added nothing.", pool=True, review=False),
        inp("sub8", F(5, 8) + " − " + F(1, 4) + " = " + F("?", 8) + ". What is the top number?", 3, F(1, 4) + " = " + F(2, 8) + ". Then 5 − 2 = 3.", pool=True, review=False),
        choice("common", "You want to add " + F(1, 3) + " and " + F(1, 4) + ". Which bottom number works for both?", ["12", "7", "34"],
               "3 and 4 both go into 12.", ["That's 3 + 4. You need a number both 3 and 4 divide into.", "That's just the two digits side by side."], pool=True, review=False),
        inp("twelfths", F(1, 3) + " + " + F(1, 4) + " = " + F("?", 12) + ". What is the top number?", 7, F(4, 12) + " + " + F(3, 12) + " = " + F(7, 12) + ".", pool=True, review=False,
            mistakes=[{"answer": 2, "feedback": "Rename first: a third is 4 twelfths and a quarter is 3 twelfths."}]),
        inp("paint", "One paint can is " + F(2, 3) + " full and another is " + F(1, 6) + " full. Poured together they fill " + F("?", 6) + " of a can. What is the top number?", 5,
            F(2, 3) + " = " + F(4, 6) + ". Then 4 + 1 = 5 sixths.", pool=True, review=False),
    ]
    C.lesson("leftovers", "Will the leftovers fit in one box?", 9, "🍕",
             "After this you can add and subtract fractions, including ones with different bottom numbers.",
             [p, s, q1, q2, w, q3, r, q4, q5, m, q6, rule, back] + pool,
             cards=[("add-fractions", "Why can't you add 1/2 + 1/3 by adding tops and bottoms?", "The slices are different **sizes**. Rename both in sixths first: 3/6 + 2/6 = 5/6."),
                    ("whole", "How do you write one whole in sixths?", "**6/6.** So 1 − 5/6 = 1/6.")])


# ------------------------------------------------------------------ 6. half a recipe
def recipe(C):
    p = Scene("milk", "Half a batch", "A measuring cup shown as a bar, three quarters full.")
    p.bar("M", 50, 96, 240, 64, 4, 3, color="sky")
    p.text("t", 170, 82, "one cup", 15)
    p.text("r", 170, 206, "the recipe: three quarters of a cup", 16)
    p.frame("A pancake recipe needs " + F(3, 4) + " cup of milk. You only want **half** a batch.")
    p.frame("So you need half **of** three quarters. In math, “of” means **times**: " + F(1, 2) + " × " + F(3, 4) + ".", {"r": {"text": "half of three quarters = ?"}})

    a = Scene("area", "Cut it the other way", "A cup cut into 4 columns with 3 full, then cut across into 8 pieces with 3 kept.")
    x, y, w, h = 50, 40, 240, 150
    col = cells(x, y, w, h, 4, 1)
    cel = cells(x, y, w, h, 4, 2)
    a.path("c4", "".join(col), "slate", line=2, o=.8)
    a.path("m4", "".join(col[:3]), "sky")
    a.path("c8", "".join(cel), "slate", line=2, o=0)
    a.path("m8", "".join(cel[i] for i in (0, 1, 2, 4, 5, 6)), "sky", o=0)
    a.path("hf", "".join(cel[:3]), "mint", o=0)
    a.text("r", 170, 228, "3 of 4 columns", 18)
    a.frame("Here's the milk: 3 of the 4 columns are full. That's " + F(3, 4) + " of the cup.")
    a.frame("To take half, cut straight across. The cup is now in **8** equal pieces.",
            {"c4": {"o": 0}, "m4": {"o": 0}, "c8": {"o": .8}, "m8": {"o": 1}, "r": {"text": "8 equal pieces"}})
    a.frame("Half of the milk is **3** of those pieces. " + F(1, 2) + " × " + F(3, 4) + " = " + F(3, 8) + ".", {"hf": {"o": 1}, "r": {"text": "3 of 8 pieces"}})
    a.frame("Look at the numbers. Tops multiplied: 1 × 3 = 3. Bottoms multiplied: 2 × 4 = 8. That's the whole rule.", {"r": {"text": "1 × 3 = 3,  2 × 4 = 8"}})

    q1 = inp("half-third", "What is half of " + F(1, 3) + "? It's " + F(1, "?") + ": give the bottom number.", 6,
             F(1, 2) + " × " + F(1, 3) + ": tops 1 × 1 = 1, bottoms 2 × 3 = 6.", mistakes=[{"answer": 5, "feedback": "Multiply the bottoms. Don't add them."}])
    q2 = inp("two-thirds", F(2, 3) + " × " + F(1, 2) + " = " + F("?", 6) + ". What is the top number?", 2,
             "Tops: 2 × 1 = 2. Bottoms: 3 × 2 = 6. And " + F(2, 6) + " is the same as " + F(1, 3) + ".", review=False)

    s = Scene("smaller", "Times can make it smaller", "Twenty dots in four columns. Three of the columns are filled: 15 dots.")
    at = [[f1(74 + c * 64), f1(52 + r_ * 34)] for c in range(4) for r_ in range(5)]
    s.dots("all", at, 20, 11, "slate")
    s.dots("k", at, 0, 11, "mint")
    s.text("r", 170, 232, "20, in 4 equal groups", 17)
    s.frame("Multiplying doesn't always make things bigger. " + F(3, 4) + " of 20 means: split 20 into 4 equal groups, then take 3 of them.")
    s.frame("Each group is 5, so three groups are **15**. Multiply by a fraction less than 1 and you end up with **less** than you started with.",
            {"k": {"n": 15}, "r": {"text": "3 groups of 5 = 15"}})

    q3 = inp("of20", "What is " + F(3, 4) + " of **{=4*n}**?", "=3*n", "A quarter of {=4*n} is {=n}. Three quarters is 3 × {=n} = {=3*n}.", vars={"n": [3, 5, 10]},
             mistakes=[{"answer": "=n", "feedback": "That's one quarter. You want three of them."}])

    d = Scene("fit", "How many fit?", "Three cups in a row, cut into twelve quarters, then grouped in threes to make four batches.")
    flat = [rr(26 + c * 100 + j * 22, 78, 20, 64, 4) for c in range(3) for j in range(4)]
    cups = [rr(26 + c * 100, 78, 86, 64, 6) for c in range(3)]
    d.path("cups", "".join(cups), "sky")
    d.path("all", "".join(flat), "sky", o=0)
    for g in range(4):
        d.path("g%d" % g, "".join(flat[g * 3:g * 3 + 3]), ("mint" if g % 2 == 0 else "amber"), o=0)
    for c in range(3):
        d.text("c%d" % c, 69 + c * 100, 64, "cup %d" % (c + 1), 14)
    d.text("r", 170, 204, "3 cups of milk", 18)
    d.frame("Dividing by a fraction asks **how many fit**. You have 3 cups of milk, and a batch takes " + F(3, 4) + " cup. How many batches?")
    d.frame("Cut the 3 cups into quarters: 12 of them. Each batch uses 3 quarters, so 12 ÷ 3 = **4** batches.",
            mg(show("g0", "g1", "g2", "g3"), {"cups": {"o": 0}, "r": {"text": "12 quarters ÷ 3 = 4 batches"}}))
    d.frame("The shortcut: **flip** the fraction and multiply. 3 ÷ " + F(3, 4) + " = 3 × " + F(4, 3) + " = " + F(12, 3) + " = 4.", {"r": {"text": "flip, then multiply"}},
            ask="Why does flipping work?", more="Multiplying by 4 counts how many quarters you have. Dividing by 3 puts them in groups of three. “Times 4, divided by 3” is the same as times " + F(4, 3) + ".")

    q4 = inp("servings", "How many " + F(1, 2) + "-cup servings are in **4 cups**?", 8, "4 ÷ " + F(1, 2) + " = 4 × 2 = 8. Two halves fit in every cup.",
             mistakes=[{"answer": 2, "feedback": "That's 4 × " + F(1, 2) + ". Dividing asks how many halves fit, and two fit in each cup."}])
    q5 = choice("six", "What is 6 ÷ " + F(2, 3) + "?", ["9", "4", "3"], "Flip and multiply: 6 × " + F(3, 2) + " = " + F(18, 2) + " = 9.",
                ["That's 6 × " + F(2, 3) + ". Dividing by a fraction less than 1 gives more, not less.", "Flip the fraction to " + F(3, 2) + ", then multiply by 6."], review=False)
    rule = cloze("rule", "To multiply fractions, multiply the {{tops}} and multiply the {{bottoms}}. To divide by a fraction, {{flip}} it and multiply.",
                 ["add", "halve"], "“Of” means times. Dividing asks how many fit.")
    back = choice("answer", "The recipe needs " + F(3, 4) + " cup of milk and you're making half a batch. How much milk?",
                  [F(3, 8) + " cup", F(3, 2) + " cups", F(1, 4) + " cup"],
                  F(1, 2) + " × " + F(3, 4) + " = " + F(3, 8) + ". In the kitchen that's 6 tablespoons, since a cup holds 16.",
                  ["That's double the recipe. Half a batch needs less than " + F(3, 4) + ".", "Half of three quarters is one and a half quarters, a little more than this."],
                  label="Back to the pancakes", review=False)
    pool = [
        inp("tour", "A third of the **24** people on a tour are under 18. How many people is that?", 8, "24 ÷ 3 = 8.", pool=True, review=False),
        inp("half-half", "What is " + F(1, 2) + " × " + F(1, 2) + "? It's " + F(1, "?") + ": give the bottom number.", 4, "Half of a half is a quarter: 2 × 2 = 4.", pool=True, review=False,
            mistakes=[{"answer": 1, "feedback": "Half of a half is smaller than a half. Multiply the bottoms: 2 × 2."}]),
        choice("board", "A board is **6 feet** long. How many " + F(3, 4) + "-foot pieces can you cut from it?", ["8", "4", "6"],
               "6 ÷ " + F(3, 4) + " = 6 × " + F(4, 3) + " = " + F(24, 3) + " = 8.",
               ["Each piece is shorter than a foot, so you get more than 6 of them.", "Each piece is shorter than a foot, so you get more pieces than feet."], pool=True, review=False),
        tf("div-half", "Dividing by " + F(1, 2) + " gives the same answer as multiplying by 2.", True, "Flip " + F(1, 2) + " and you get 2.", pool=True, review=False),
        inp("fifth", "You leave a tip of " + F(1, 5) + " of a **\\$40** bill. How many dollars is that?", 8, "40 ÷ 5 = 8.", unit="dollars", pool=True, review=False),
        choice("prod", "What is " + F(2, 3) + " × " + F(3, 4) + "?", [F(1, 2), F(5, 7), F(6, 7)],
               "Tops: 2 × 3 = 6. Bottoms: 3 × 4 = 12. " + F(6, 12) + " is " + F(1, 2) + ".",
               ["That adds the tops and adds the bottoms. Multiply them.", "The top is right, but the bottoms multiply to 12."], pool=True, review=False),
        inp("quarters", "How many quarter-hours are there in **2 hours**?", 8, "2 ÷ " + F(1, 4) + " = 2 × 4 = 8.", pool=True, review=False),
    ]
    C.lesson("recipe", "How to cut a recipe in half", 9, "🥞",
             "After this you can multiply fractions, and divide by a fraction.",
             [p, a, q1, q2, s, q3, d, q4, q5, rule, back] + pool,
             cards=[("of-means-times", "In “half of 3/4”, what does “of” tell you to do?", "**Multiply.** 1/2 × 3/4 = 3/8: tops times tops, bottoms times bottoms."),
                    ("divide-fraction", "What question does 3 ÷ 3/4 ask?", "**How many** 3/4s fit into 3. Flip and multiply: 3 × 4/3 = 4.")])


# ------------------------------------------------------------------ 7. mixed review
def numbers_mix(C):
    p = Scene("camp", "One freezing camping trip", "A tent under a moon on a cold night.")
    p.path("g", "M30 196H310", "white", line=2.5)
    p.path("t", poly((104, 196), (170, 104), (236, 196)), "sand")
    p.path("d", poly((158, 196), (170, 150), (182, 196)), "slate")
    p.ball("mo", 268, 62, 20, "white")
    p.text("r", 30, 60, "−12 °F tonight", 19, anchor="start")
    p.frame("A January camping trip for four: cold nights, a part-full gas tank and a recipe to cut down.")
    p.frame("Everything you need is in this unit: numbers below zero, and fractions. Take it one question at a time.", {"r": {"text": "one question at a time"}})
    qs = [
        inp("swing", "The forecast low is **−12 °F** and the high is **15 °F**. How many degrees apart are they?", 27,
            "12 up to zero, then 15 more: 27.", unit="degrees", mistakes=[{"answer": 3, "feedback": "They're on opposite sides of zero, so the distances add."}]),
        choice("bags", "Your sleeping bag is rated to **−5 °F**. Your friend's is rated to **−20 °F**. Whose bag handles colder nights?",
               ["Your friend's", "Yours", "They're the same"], "−20 is further left on the line: colder.",
               ["−5 is warmer than −20.", "They're 15 degrees apart."], review=False),
        inp("tank", "The tank is " + F(3, 4) + " full. The drive up burns " + F(1, 2) + " a tank. Now it's " + F("?", 4) + " full: give the top number.", 1,
            F(1, 2) + " = " + F(2, 4) + ". Then 3 − 2 = 1 quarter."),
        inp("beans", "The chili recipe serves 8 and takes " + F(2, 3) + " cup of beans. For 4 people you need half of that: " + F(1, 2) + " × " + F(2, 3) + " = " + F(1, "?") + ". Give the bottom number.", 3,
            "Tops: 1 × 2 = 2. Bottoms: 2 × 3 = 6. " + F(2, 6) + " is " + F(1, 3) + ".", review=False),
        inp("wood", "You packed **3** bundles of firewood. Each night's fire burns " + F(3, 4) + " of a bundle. How many nights will the wood last?", 4,
            "3 ÷ " + F(3, 4) + " = 3 × " + F(4, 3) + " = 4.", unit="nights"),
        choice("falling", "After dark the temperature changes by **−4 degrees an hour**. It's **0 °F** at midnight. What was it at 9 pm, three hours before midnight?",
               ["12 °F", "−12 °F", "4 °F"], "(−3) × (−4) = 12. Three hours earlier it was 12 degrees warmer.",
               ["That's three hours after midnight. Earlier, it hadn't cooled yet.", "It cools 4 degrees every hour, for three hours."]),
        inp("noon", "At dawn it's **−9 °F**. By noon it's **20 degrees** warmer. What's the temperature at noon?", 11,
            "9 degrees get you up to zero. The other 11 land on 11.", unit="°F", review=False),
        order("sort", "Put these in order, smallest first.", [F(1, 4), F(1, 2), F(2, 3), F(3, 4)], "In twelfths they are 3, 6, 8 and 9.", review=False),
    ]
    pool = [
        inp("five", "What is **5 − (−5)**?", 10, "Subtracting −5 adds 5.", pool=True, review=False, mistakes=[{"answer": 0, "feedback": "That's 5 − 5. The second minus sign turns it into adding."}]),
        inp("prod", "What is **(−3) × (−4)**?", 12, "3 × 4 = 12, and same signs give a positive.", pool=True, review=False),
        inp("eighths", F(1, 2) + " + " + F(1, 8) + " = " + F("?", 8) + ". What is the top number?", 5, F(1, 2) + " = " + F(4, 8) + ". Then 4 + 1 = 5.", pool=True, review=False),
        choice("bigger", "Which is bigger: " + F(2, 3) + " or " + F(3, 5) + "?", [F(2, 3), F(3, 5), "They're equal"],
               "In fifteenths: " + F(10, 15) + " against " + F(9, 15) + ".", ["Rename both in fifteenths and compare the tops.", "They differ by one fifteenth."], pool=True, review=False),
        inp("forgiven", "You're worth **−40** dollars. A debt of **25** is forgiven. What are you worth now?", -15,
            "−40 − (−25) = −40 + 25 = −15.", unit="dollars", pool=True, review=False, mistakes=[{"answer": -65, "feedback": "A forgiven debt moves you right, toward zero."}]),
        inp("patties", "How many quarter-pound burgers can you make from **2 pounds** of beef?", 8, "2 ÷ " + F(1, 4) + " = 2 × 4 = 8.", pool=True, review=False),
        tf("third", F(1, 3) + " of a pound is more than " + F(1, 4) + " of a pound.", True, "Fewer parts, bigger parts.", pool=True, review=False),
    ]
    C.lesson("numbers-mix", "One freezing camping trip", 7, "⛺",
             "A mixed review. After this you can use negative numbers and fractions together on one real trip.",
             [p] + qs + pool)


def build(C):
    C.unit("numbers", "Below zero and in between", "Negative numbers and fractions: the numbers that fill in the rest of the line.")
    for f in (below_zero, debts, two_negatives, third_pound, leftovers, recipe, numbers_mix):
        f(C)
