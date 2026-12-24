"""Unit 10 · Chance and data: counting, probability, Bayes, expected value, spread, polls, tests and correlation."""
from kit import *


# ------------------------------------------------------------------ 1. counting
def passcode(C):
    p = Scene("phone", "Four digits", "A phone lock screen with a keypad and four empty circles.")
    p.rect("ph", 110, 14, 120, 220, "slate", r=18); p.dots("em", [[146, 48], [162, 48], [178, 48], [194, 48]], 4, 5, "white")
    for i in range(10):
        x, y = (170, 206) if i == 9 else (138 + 32 * (i % 3), 92 + 38 * (i // 3)); p.ball("k%d" % i, x, y, 13, "deep", text=str((i + 1) % 10), size=14)
    p.text("r", 284, 124, "", 15, "amber")
    p.frame("Your phone locks with a **4-digit** code. Someone finds it and starts guessing.")
    p.frame("How many codes are there? Listing them would take all day. There's a faster way to count.", {"r": {"text": "how many?"}})
    s = Scene("tree", "Choices multiply", "A tree: three shirts, each paired with two pairs of pants, giving six outfits.")
    for i, c in enumerate(("mint", "sky", "sand")):
        y = 56 + 68 * i; s.path("a%d" % i, "M54 124L128 {}".format(y), "white", line=2); s.ball("s%d" % i, 138, y, 13, c)
        for j, q in enumerate(("lav", "slate")):
            yy = y - 15 + 30 * j; s.path("b%d%d" % (i, j), "M152 {}L226 {}".format(y, yy), "white", line=2, o=0); s.ball("p%d%d" % (i, j), 238, yy, 10, q, o=0)
    s.ball("o", 46, 124, 7, "amber"); s.text("t1", 138, 26, "3 shirts", 14); s.text("t2", 238, 26, "2 pants", 14, o=0); s.text("r", 170, 246, "", 17, "amber")
    s.frame("Start small. You have 3 shirts. That's 3 choices.")
    s.frame("For **each** shirt there are 2 pairs of pants. So 3 × 2 = **6** outfits.", mg(show(*["b%d%d" % (i, j) for i in range(3) for j in range(2)], *["p%d%d" % (i, j) for i in range(3) for j in range(2)], "t2"), {"r": {"text": "3 × 2 = 6 outfits"}}))
    s.frame("That's the rule for counting: when you make one choice **and then** another, multiply.")
    q1 = inp("outfits", "A café has {=a} sandwiches, {=b} sides and 2 drinks. How many different lunches (one of each) are there?", "=2*a*b", "{=a} × {=b} × 2 = {=2*a*b}.", vars={"a": [4, 5], "b": [3, 5]}, mistakes=[{"answer": "=a+b+2", "feedback": "Every sandwich goes with every side and every drink. Multiply."}])
    w = working("codes", "Count the codes", "Working: ten choices for each of four digits, 10,000 codes. With no repeats, 10 × 9 × 8 × 7 is 5,040. Four known digits in unknown order: 24.", "a 4-digit code",
                [("any digits", "10 × 10 × 10 × 10"), ("", "10,000"), ("no repeats", "10 × 9 × 8 × 7 = 5,040"), ("4 known digits", "4 × 3 × 2 × 1 = 24")],
                [("Each of the four digits can be any of 10. So there are 10 × 10 × 10 × 10 = **10,000** codes.", 2), ("If no digit may repeat, the choices run down: 10, then 9 left, then 8, then 7. That's **5,040**. Banning repeats makes a code *easier* to guess.", 3),
                 ("Now look at the screen. Smudges on four keys give away the digits, but not their order. 4 × 3 × 2 × 1 = **24** codes to try.", 4), ("Ways to put things in order come up so often that they have a name: 4 × 3 × 2 × 1 is **4 factorial**, written 4!. An ordering is called a **permutation**.", 4)], x=138, size=17)
    q2 = inp("shelf", "In how many different orders can you line up 5 books?", 120, "5 × 4 × 3 × 2 × 1 = 120.", mistakes=[{"answer": 25, "feedback": "Once a book is placed, it's used up: 5, then 4, then 3…"}, {"answer": 15, "feedback": "Multiply the choices, don't add them."}])
    q3 = inp("podium", "8 runners race. In how many ways can gold, silver and bronze be handed out?", 336, "8 × 7 × 6 = 336.", mistakes=[{"answer": 512, "feedback": "That lets one runner win two medals. The choices run down: 8, 7, 6."}])
    q4 = choice("six-digit", "You switch from a 4-digit to a 6-digit code. How many times as many codes are there?", ["100 times", "1.5 times", "20 times"], "Two more digits, each × 10.", ["Six is 1.5 times four, but each digit multiplies the count by 10.", "Two extra digits multiply: 10 × 10."])
    q5 = order("grow", "Put these from fewest to most.", ["Orders of 4 smudged digits", "Outcomes of 10 coin flips", "4-digit codes with no repeats", "All 4-digit codes"], "24, then 1,024, then 5,040, then 10,000.", review=False)
    rule = cloze("rule", "Making one choice and then another? {{Multiply}} the numbers of choices. Putting n things in order can be done in n {{factorial}} ways: n × (n − 1) × … × 1.", ["Add", "squared"], "Choices multiply.")
    back = choice("answer", "Why is a 4-digit code with four clear smudges on the screen so weak?", ["Only the order is unknown: 24 codes", "The smudges show the order as well", "There are only 4 codes left to try"], "4! = 24, against 10,000.", ["They only show which keys. The order still has to be guessed.", "4 digits, but 4 × 3 × 2 × 1 orders."], label="Back to the phone", review=False)
    pool = last(
        inp("p1", "A coin is flipped 3 times. How many different results are there, such as heads-heads-tails?", 8, "2 × 2 × 2."), inp("p2", "What is 3!?", 6, "3 × 2 × 1."), inp("p3", "In how many orders can 3 people stand in line?", 6, "3 × 2 × 1."),
        choice("p4", "A license plate has 3 letters then 3 digits. How many plates is that?", ["26 × 26 × 26 × 10 × 10 × 10", "26 × 3 × 10 × 3", "26 + 26 + 26 + 10 + 10 + 10"], "One factor for each space.", ["Each space is its own choice of 26 or 10.", "Choices multiply."]),
        inp("p5", "A menu has 6 mains and 4 desserts. How many two-course meals?", 24, "6 × 4."), tf("p6", "Banning repeated digits makes a passcode harder to guess.", False, "It removes codes: 5,040 instead of 10,000."),
        inp("p7", "A bike lock has 3 dials with 10 digits each. You know the first digit. How many codes are left to try?", 100, "10 × 10."))
    C.lesson("passcode", "How safe is a four-digit passcode?", 8, "🔐", "After this you can count choices by multiplying, and count orders with factorials.",
             [p, s, q1, w, q2, q3, q4, q5, rule, back] + pool,
             cards=[("multiply-choices", "How do you count the results of one choice followed by another?", "**Multiply.** 3 shirts and 2 pants make 6 outfits. Four digits make 10 × 10 × 10 × 10 codes."), ("factorial", "How many ways can you put 5 things in order?", "**5! = 5 × 4 × 3 × 2 × 1 = 120.** The choices run down as things are used up.")])


# ------------------------------------------------------------------ 2. combinations
def toppings(C):
    p = Scene("pizza", "Pick any two", "A pizza and a list of five toppings.")
    p.ball("cr", 104, 118, 78, "sand"); p.dots("pp", [[84, 90], [124, 84], [70, 128], [110, 122], [142, 118], [92, 160], [128, 156]], 7, 9, "coral")
    for i, t in enumerate(("pepperoni", "mushroom", "olive", "onion", "pepper")): p.text("t%d" % i, 214, 62 + 28 * i, t, 16, anchor="start")
    p.text("r", 170, 236, "", 16, "amber")
    p.frame("Five toppings. You may pick **two** different ones.")
    p.frame("5 choices, then 4: that's 20. But is it? Pepperoni-then-olive is the same pizza as olive-then-pepperoni.", {"r": {"text": "5 × 4 = 20 … or fewer?"}})
    s = Scene("pairs", "Every pair, twice", "Five dots with a line between every two of them: ten lines, one for each pair.")
    pts = [(170 + 84 * math.sin(2 * math.pi * i / 5), 122 - 84 * math.cos(2 * math.pi * i / 5)) for i in range(5)]
    s.path("l0", "".join(seg(pts[0], pts[j]) for j in range(1, 5)), "amber", line=2.5); s.path("l1", "".join(seg(pts[i], pts[j]) for i in range(1, 5) for j in range(i + 1, 5)), "white", line=2, o=0)
    for i, c in enumerate(("coral", "sand", "leaf", "lav", "mint")): s.ball("b%d" % i, *pts[i], r=14, color=c)
    s.text("r", 170, 244, "", 17, "amber")
    s.frame("Let each dot be a topping, and each line a two-topping pizza. This one can pair with 4 others.")
    s.frame("5 dots × 4 lines each is 20 ends. But every line has **two** ends, so it got counted twice. There are 20 ÷ 2 = **10** pizzas.", mg(show("l1"), {"r": {"text": "5 × 4 ÷ 2 = 10"}}))
    s.frame("When order doesn't matter, count as if it did, then **divide by the repeats**. A choice where order doesn't matter is a **combination**.")
    q1 = inp("handshakes", "{=n} people all shake hands with each other once. How many handshakes?", "=n*(n-1)/2", "{=n} × {=n-1} ÷ 2 = {=n*(n-1)/2}.", vars={"n": [6, 8, 10]}, mistakes=[{"answer": "=n*(n-1)", "feedback": "Each handshake has two people in it, so that counts it twice. Halve it."}])
    w = working("three", "Pick three", "Working: choosing 3 of 5 in order gives 5 × 4 × 3 = 60. Each set of 3 appears in 3 × 2 × 1 = 6 orders. So there are 10 sets.", "3 toppings from 5",
                [("in order", "5 × 4 × 3 = 60"), ("each set", "3 × 2 × 1 = 6 orders"), ("pizzas", "60 ÷ 6 = 10")],
                [("Now pick **three**. In order, there are 5 × 4 × 3 = 60 ways.", 1), ("But any three toppings can be put in 3 × 2 × 1 = **6** orders, and they're all the same pizza.", 2), ("So divide by 6: **10** pizzas. It's written “5 choose 3”.", 3),
                 ("10 again! Picking the 3 to put **on** is the same as picking the 2 to leave **off**.", 3)], x=126, sign="→", size=18)
    q2 = inp("team", "How many teams of 3 can you pick from 6 people?", 20, "6 × 5 × 4 = 120, and each team turns up in 6 orders: 120 ÷ 6 = 20.", mistakes=[{"answer": 120, "feedback": "That counts the same team in every order. Divide by 3 × 2 × 1."}, {"answer": 60, "feedback": "Three people have 6 orders, not 2."}])
    q3 = choice("order-matters", "For which of these does the **order** matter?", ["Digits of a PIN", "Toppings on a pizza", "Cards in your hand"], "1234 and 4321 are different codes.", ["Olive and onion is the same as onion and olive.", "You hold the same hand however they were dealt."])
    a = Scene("any", "As many as you like", "Five toppings, each with a yes or no: 2 × 2 × 2 × 2 × 2 is 32 pizzas.")
    for i, (t, c) in enumerate(zip(("pep", "mush", "olive", "onion", "pepper"), ("coral", "sand", "leaf", "lav", "mint"))): a.ball("b%d" % i, 46 + 62 * i, 84, 20, c); a.text("t%d" % i, 46 + 62 * i, 126, t, 13); a.text("n%d" % i, 46 + 62 * i, 152, "yes/no", 13, "amber", o=0)
    a.text("r", 170, 208, "", 20, "mint")
    a.frame("What if you may have **any** number of toppings, from none to all five?")
    a.frame("Don't count pizzas. Ask about each topping: on, or off? That's 2 choices, five times over: 2 × 2 × 2 × 2 × 2 = **32**.", mg(show(*["n%d" % i for i in range(5)]), {"r": {"text": "2⁵ = 32 pizzas"}}))
    q4 = inp("burger", "A burger bar offers 6 extras, and each can be on or off. How many different burgers are there?", 64, "2⁶ = 64.", mistakes=[{"answer": 12, "feedback": "Two choices, six times over: 2 × 2 × 2 × 2 × 2 × 2."}])
    rule = cloze("rule", "If order doesn't matter, count as if it did, then {{divide}} by the number of {{orders}} each group can be put in. For pairs, that means {{halve}} it.", ["multiply", "double"], "Same group, counted several times.")
    back = choice("answer", "Five toppings, pick two different ones. How many pizzas?", ["10", "20", "25"], "5 × 4 ÷ 2.", ["That counts olive-onion and onion-olive as two pizzas.", "That allows double olive, and counts most pairs twice."], label="Back to the pizza", review=False)
    pool = last(
        inp("p1", "Each of 5 teams plays every other team once. How many games?", 10, "5 × 4 ÷ 2."), inp("p2", "How many ways can you choose 2 movies from 7?", 21, "7 × 6 ÷ 2."), choice("p3", "Choosing 8 people from 10 to come along gives as many options as…", ["choosing 2 to stay home", "choosing 5 to come", "putting 8 in order"], "Each choice of 8 leaves out exactly 2.", ["That's 252 ways, against 45.", "Order doesn't matter here."]),
        inp("p4", "3 light switches, each on or off. How many settings?", 8, "2 × 2 × 2."), choice("p5", "A president and a vice president from 10 people. How many ways?", ["90", "45", "100"], "The jobs differ, so order matters: 10 × 9.", ["That's for two equal seats.", "One person can't hold both."]),
        tf("p6", "Choosing 3 from 5 and choosing 2 from 5 give the same count.", True, "Picking 3 is the same as leaving out 2."), inp("p7", "There are 4 friends in a chat. How many different pairs are there?", 6, "4 × 3 ÷ 2."))
    C.lesson("toppings", "How many different pizzas can you order?", 8, "🍕", "After this you can count groups where order doesn't matter.",
             [p, s, q1, w, q2, q3, a, q4, rule, back] + pool,
             cards=[("combination", "How do you count groups when order doesn't matter?", "Count as if it did, then **divide by the orders** each group has. 2 from 5: 5 × 4 ÷ 2 = 10."), ("subsets", "8 extras, each on or off. How do you count all the possible combinations?", "**2 choices each, multiplied**: 2⁸ = 256.")])


# ------------------------------------------------------------------ 3. probability
def dice(C):
    def grid(sc, x0=78, y0=38, u=30):
        for i in range(6): sc.text("c%d" % i, x0 + u * i + u / 2, y0 - 8, str(i + 1), 13, "sky"); sc.text("r%d" % i, x0 - 12, y0 + u * i + u / 2 + 5, str(i + 1), 13, "sand")
        sc.path("g", "".join(rr(x0 + u * i + 1.5, y0 + u * j + 1.5, u - 3, u - 3, 5) for i in range(6) for j in range(6)), "slate", line=1.5, o=.8)
        return lambda f: "".join(rr(x0 + u * i + 1.5, y0 + u * j + 1.5, u - 3, u - 3, 5) for i in range(6) for j in range(6) if f(i + 1, j + 1))
    p = Scene("dice", "Two dice, one bet", "Two dice showing 3 and 4.")
    for k, (x, c, pips) in enumerate(((72, "sky", [(0, 0), (-1, -1), (1, 1)]), (188, "sand", [(-1, -1), (1, 1), (-1, 1), (1, -1)]))): p.rect("d%d" % k, x, 60, 80, 80, c, r=16); p.path("q%d" % k, "".join(circle(x + 40 + 22 * a, 100 + 22 * b, 7) for a, b in pips), "ink")
    p.text("r", 170, 204, "", 18, "amber")
    p.frame("Two dice are rolled, and you bet on the total. It could be anything from 2 to 12.")
    p.frame("Eleven possible totals. Is each as likely as the next? If not, which would you pick?", {"r": {"text": "2, 3, 4 … 11, 12?"}})
    s = Scene("grid", "All 36 rolls", "A 6 by 6 grid of all the rolls of two dice. Six of them total 7, along a diagonal. Only one totals 2 and one totals 12.")
    f = grid(s); s.path("h7", f(lambda i, j: i + j == 7), "mint", o=0); s.path("h2", f(lambda i, j: i + j in (2, 12)), "coral", o=0); s.text("r", 170, 246, "", 16, "amber")
    s.frame("Six ways for the blue die, six for the sand one: 36 rolls. Each square is one, and they're all **equally likely**.")
    s.frame("A total of 7 can happen **six** ways: 1 + 6, 2 + 5, 3 + 4, and those three swapped.", mg(show("h7"), {"r": {"text": "7: 6 of 36"}}))
    s.frame("A total of 2 happens only as 1 + 1, and 12 only as 6 + 6. One way each.", mg(show("h2"), {"r": {"text": "7: 6 of 36   ·   12: 1 of 36"}}))
    s.frame("**Probability** = the ways you win ÷ all the equally likely ways. For 7 it's 6 ÷ 36, one sixth. Bet on **7**.", mg(hide("h2"), {"r": {"text": "6 ÷ 36 = 1/6"}}))
    m = Scene("pic", "", "The grid of all 36 rolls of two dice, unmarked."); fm = grid(m); m.path("a4", fm(lambda i, j: i + j == 4), "mint", o=0)
    q1 = choice("four", "What is the probability of rolling a total of 4?", [F(3, 36), F(4, 36), F(1, 11)], "1 + 3, 2 + 2 and 3 + 1: three squares.", ["2 + 2 is only one square: both dice show 2.", "The eleven totals aren't equally likely. The 36 rolls are."], pic=own(m), after=show("a4"))
    n = Scene("scale", "From never to always", "A line from 0 to 1: 0 is impossible, a half is a coin flip, 1 is certain. Not happening is 1 minus happening.")
    X = n.numline("n", 0, 1, y=100, step=.25, zero=False, fmt=lambda v: {0: "0", .25: "¼", .5: "½", .75: "¾", 1: "1"}[v]); n.text("a", X(0) + 4, 70, "never", 14); n.text("b", X(.5), 70, "coin flip", 14); n.text("c", X(1) - 6, 70, "always", 14)
    n.path("k1", rr(X(0), 160, X(1 / 6) - X(0) - 2, 22, 5), "mint", o=0); n.path("k2", rr(X(1 / 6), 160, X(1) - X(1 / 6), 22, 5), "slate", o=0); n.text("k1t", X(1 / 12), 202, "7: 1/6", 14, "mint", o=0); n.text("k2t", X(.58), 202, "not 7: 5/6", 14, o=0)
    n.frame("A probability is a number from **0**, never, to **1**, always. Percents work too: ½ is 50%.")
    n.frame("Something either happens or it doesn't, so the two chances add up to 1. **Not** rolling a 7 has probability 1 − 1/6 = **5/6**.", show("k1", "k2", "k1t", "k2t"))
    q2 = inp("not", "There's a 30% chance of rain. What is the chance of **no** rain, in percent?", 70, "100% − 30%.", unit="%", review=False)
    i_ = working("both", "Two things in a row", "Working: the chance of heads and then a six is one half times one sixth, one twelfth. Two sixes: one thirty-sixth.", "this AND that",
                 [("heads", "½"), ("then a 6", "½ × 1/6 = 1/12"), ("6 and a 6", "1/6 × 1/6 = 1/36")],
                 [("Flip a coin, then roll a die. Heads comes up half the time.", 1), ("In a sixth of **those**, you also roll a 6. A sixth of a half: ½ × 1/6 = **1/12**.", 2), ("If one result doesn't affect the other, they're **independent**, and you multiply their chances.", 3),
                  ("A coin that just landed heads five times is still 50-50. It has no memory.", 3)], x=128, sign="→")
    q3 = inp("both-q", "A coin is flipped twice. What is the chance of heads both times? It's 1/?: give the bottom number.", 4, "½ × ½ = ¼.", mistakes=[{"answer": 2, "feedback": "That's one flip. Multiply by a half again."}])
    o = Scene("least", "At least one", "The grid of 36 rolls with every square containing a 6 marked: 11 squares. The other 25 have no 6.")
    f2 = grid(o); o.path("s", f2(lambda i, j: 6 in (i, j)), "mint"); o.path("ns", f2(lambda i, j: 6 not in (i, j)), "deep", o=0); o.text("r", 170, 246, "11 of 36", 16, "amber")
    o.frame("What's the chance of **at least one** 6 with two dice? Not 1/6 + 1/6 = 12/36. Double six would be counted twice. It's 11 of 36.")
    o.frame("The easy way: count the opposite. **No** 6 on either die is 5/6 × 5/6 = 25/36. So at least one 6 is 1 − 25/36 = **11/36**.", mg(show("ns"), {"r": {"text": "1 − 25/36 = 11/36"}}))
    q4 = choice("least-q", "Three coins are flipped. What is the chance of **at least one** head?", [F(7, 8), F(3, 8), F(3, 2)], "No heads at all is ½ × ½ × ½ = 1/8. Everything else has one.", ["That's the chance of exactly one head.", "½ three times adds to more than 1, and no chance can be."])
    q5 = choice("memory", "A roulette wheel has landed on red six times in a row. What's true of the next spin?", ["Red and black are as likely as ever", "Black is due", "Red is on a streak, so it's likelier"], "The wheel has no memory. Each spin is independent.", ["The past spins can't push the ball.", "Streaks happen by chance, and they don't last by any rule."])
    rule = cloze("rule", "Probability = ways to win ÷ all {{equally likely}} ways. For this **and** that, if they're independent, {{multiply}}. For “at least one”, take {{1 minus}} the chance of none.", ["possible", "add"], "Count, multiply, or flip it around.")
    back = choice("answer", "Which total should you bet on with two dice?", ["7, because it can happen the most ways", "12, because it's the biggest", "Any of them: there are 11 totals, all equal"], "Six squares of 36, more than any other.", ["Only one roll in 36 makes 12.", "The 36 rolls are equally likely. The totals aren't."], label="Back to the bet", review=False)
    pool = last(
        choice("p1", "A bag holds 3 red and 9 blue marbles. What is the chance of drawing red?", [F(1, 4), F(1, 3), F(3, 4)], "3 of 12.", ["That compares red with blue. Divide by all 12.", "That's the chance of blue."]), inp("p2", "What is the chance of **not** rolling a 6 with one die? It's ?/6: give the top number.", 5, "1 − 1/6."),
        inp("p3", "How many of the 36 rolls of two dice total 11?", 2, "5 + 6 and 6 + 5."), choice("p4", "Two engines each fail 1 time in 100, independently. How often do both fail?", ["1 in 10,000", "1 in 200", "1 in 50"], "1/100 × 1/100.", ["Both failing is rarer than either. Multiply.", "That's roughly how often at least one fails."]),
        tf("p5", "After five tails in a row, heads is more likely on the next flip.", False, "Still 50-50."), inp("p6", "An alarm wakes you 9 times in 10. You set two independent alarms. In percent, what's the chance that at least one works?", 99, "Both fail 1/10 × 1/10 = 1 in 100.", unit="%"),
        inp("p7", "You draw a card from 52. How many of them are aces or kings?", 8, "4 + 4. They can't both happen on one card, so just add."))
    C.lesson("dice", "Which total should you bet on?", 10, "🎲", "After this you can work out simple probabilities, combine independent ones, and handle “at least one”.",
             [p, s, q1, n, q2, i_, q3, o, q4, q5, rule, back] + pool,
             cards=[("probability", "How do you work out a probability by counting?", "**Ways to win ÷ all the equally likely ways.** A total of 7 on two dice: 6 of 36, or 1/6."), ("at-least-one", "What's the quick way to find the chance of “at least one”?", "**1 − the chance of none.** At least one 6 in two rolls: 1 − 5/6 × 5/6 = 11/36.")])


# ------------------------------------------------------------------ 4. birthdays
def birthday(C):
    p = Scene("room", "23 people in a room", "Twenty-three dots in a room.")
    at = [[52 + 40 * (i % 7) + (10 if (i // 7) % 2 else 0), 60 + 38 * (i // 7)] for i in range(23)]
    p.rect("rm", 24, 30, 292, 164, "slate", r=12, line=2.5); p.dots("pp", at, 23, 11, "sky"); p.text("r", 170, 228, "", 17, "amber")
    p.frame("There are **23 people** in a room, and 365 days in a year.")
    p.frame("What are the chances that two of them share a birthday? Most people say a few percent. The real answer is about **50%**.", {"r": {"text": "about 50%?"}})
    s = Scene("lines", "Count the pairs, not the people", "Six people with a line between every pair: 15 lines. With 23 people there are 253.")
    pts = [(120 + 82 * math.sin(math.pi * i / 3), 124 - 82 * math.cos(math.pi * i / 3)) for i in range(6)]
    s.path("l0", "".join(seg(pts[0], pts[j]) for j in range(1, 6)), "amber", line=2.5); s.path("l1", "".join(seg(pts[i], pts[j]) for i in range(1, 6) for j in range(i + 1, 6)), "white", line=1.5, o=0)
    for i, q in enumerate(pts): s.ball("b%d" % i, *q, r=12, color=("amber" if i == 0 else "sky"))
    s.text("a", 222, 80, "you: 5 pairs", 15, "amber", anchor="start"); s.text("b", 222, 112, "", 15, anchor="start"); s.text("c", 222, 156, "", 15, "mint", anchor="start"); s.text("d", 222, 180, "", 17, "mint", anchor="start")
    s.frame("The trap is thinking about **your** birthday. In a room of 6, you make 5 pairs with the others.")
    s.frame("But any two people can match. That's 6 × 5 ÷ 2 = 15 pairs.", mg(show("l1"), {"b": {"text": "everyone: 15"}}))
    s.frame("With 23 people: 23 × 22 ÷ 2 = **253 pairs**. That's 253 chances for a match, not 22.", {"c": {"text": "23 people:"}, "d": {"text": "253 pairs"}})
    q1 = inp("pairs30", "How many pairs are there in a class of {=n} people?", "=n*(n-1)/2", "{=n} × {=n-1} ÷ 2 = {=n*(n-1)/2}.", vars={"n": [10, 20, 30]}, mistakes=[{"answer": "=n-1", "feedback": "That's only the pairs with **you** in them."}])
    w = working("none", "The chance of no match", "Working: person 2 misses with chance 364 of 365, person 3 with 363 of 365, and so on. Multiplied for 23 people, about 0.49, so a match has chance about 0.51.", "nobody matches",
                [("person 2", "364/365"), ("person 3", "363/365"), ("… person 23", "343/365"), ("all of them", "about 0.49")],
                [("“At least one match” is hard to count, so count **no match**. People come in one at a time. Person 2 has 364 free days out of 365.", 1), ("Person 3 has to miss two birthdays: 363 out of 365. And so on, down to 343 for person 23.", 3),
                 ("Every one of them must miss, so multiply all 22 fractions. Each is close to 1, but together they shrink to about **0.49**.", 4), ("So the chance of at least one match is 1 − 0.49 = **0.51**: just better than a coin flip.", 4)], x=138, sign="→", size=18)
    q2 = choice("why-multiply", "Why does the chance of “no match” fall so fast as people arrive?", ["Each newcomer has to miss everyone already there", "Birthdays get used up", "More people are born on popular days"], "Each new fraction is a little smaller, and they all multiply.", ["Days are never used up. A repeat is exactly what we're after.", "That's slightly true, and it only makes a match likelier. It isn't why."])
    q3 = inp("onemin", "In a group of 40, the chance that **no** two share a birthday is about 0.11. What is the chance that at least two do, in percent?", 89, "1 − 0.11 = 0.89.", unit="%")
    c = Scene("curve", "How fast it climbs", "A graph of the chance of a shared birthday against the number of people: 12 percent at 10, 51 at 23, 97 at 50.")
    X, Y = c.axes("a", (0, 60), (0, 100), range(0, 61, 10), range(0, 101, 25), xname="people", yname="chance of a match (%)")
    def P_(n):
        q = 1
        for k in range(n): q *= (365 - k) / 365
        return 100 * (1 - q)
    c.path("cv", seg(*[(X(k), Y(P_(k))) for k in range(0, 61)]), "mint", line=3.5)
    for i, (k, t) in enumerate(((10, "12%"), (23, "51%"), (50, "97%"))): c.ball("b%d" % i, X(k), Y(P_(k)), 6.5, "amber", o=(None if i == 0 else 0)); c.text("t%d" % i, X(k) + (12 if i < 2 else 2), Y(P_(k)) + (6 if i < 2 else 26), t, 14, "amber", anchor="start", o=(None if i == 0 else 0))
    c.frame("With 10 people a match is unlikely: 12%.")
    c.frame("At 23 it passes a half. At 50 it's 97%: nearly certain.", show("b1", "t1", "b2", "t2"))
    c.frame("To be fully certain you'd need 366 people. But “nearly certain” comes amazingly early, because pairs grow with the **square** of the crowd.")
    g = graph("people", "The chance of a match, as a curve. **Slide to the number of people that makes it about 50-50.**", x=[-4, 64], y=[-12, 108], gridX=10, gridY=25, xLabel="people", yLabel="%", params=[{"name": "n", "label": "people", "min": 1, "max": 60, "value": 5, "step": 1, "digits": 0}],
              plots=[{"name": "p", "expr": "100*(1-e^(-x*(x-1)/730))", "color": MINT, "domain": ["1", "64"]}], points=[{"x": "n", "y": "p(n)", "color": AMBER, "drag": "n", "guides": True}], readouts=[{"label": "chance", "expr": "p(n)", "digits": 0, "unit": "%"}, {"label": "pairs", "expr": "n*(n-1)/2", "digits": 0}], goal={"expr": "abs(p(n)-50)", "below": 1.5, "text": "About 50-50"}, explain="23 people make 253 pairs, and that's enough.")
    q4 = choice("yours", "You're in a room with 22 other people. What's the chance that someone shares **your** birthday?", ["About 6%", "About 50%", "About 23%"], "Only 22 chances, each 1 in 365.", ["That's for any two people. You're in just 22 of the 253 pairs.", "22 chances of 1 in 365, not of 1 in 100."])
    rule = cloze("rule", "In a big group, coincidences are common, because the number of {{pairs}} grows like the {{square}} of the group's size. To find the chance of a match, start from the chance of {{no match}}.", ["people", "half"], "Someone, somewhere, will match.")
    back = choice("answer", "Why do 23 people have an even chance of a shared birthday?", ["They make 253 pairs, and any one of them could match", "23 is close to the number of days in a month", "Some birthdays are far more common than others"], "Many small chances add up to a big one.", ["The day of the month alone isn't enough: the month has to match too.", "They're nearly even, and it works out at about 50% even if they're all equal."], label="Back to the room", review=False)
    pool = last(
        inp("p1", "How many pairs are there among 5 people?", 10, "5 × 4 ÷ 2."), choice("p2", "Double the size of a group, and the number of pairs…", ["about quadruples", "doubles", "stays the same"], "Pairs grow like the square.", ["The people double. Pairs do more.", "More people, more pairs."]),
        inp("p3", "The chance of no match is 0.3. What is the chance of a match, in percent?", 70, "1 − 0.3.", unit="%"), choice("p4", "You think of an old friend and they call. Over a lifetime, that's…", ["likely to happen now and then", "proof of something strange", "impossible"], "Thousands of thoughts and calls: plenty of pairs.", ["With enough chances, unlikely things happen.", "Unlikely each time, but there are many times."]),
        tf("p5", "In a group of 366 people, two must share a birthday (ignoring February 29).", True, "Only 365 days to go around."), inp("p6", "10 computers must all be linked to each other directly. How many cables?", 45, "10 × 9 ÷ 2."),
        choice("p7", "A website gives users random ID numbers. To avoid two users getting the same one, it needs…", ["far more numbers than users", "as many numbers as users", "a few more numbers than users"], "The birthday problem: pairs pile up fast.", ["Matches would come almost at once.", "Still far too few. Think of 23 people and 365 days."]))
    C.lesson("birthday", "Do two people here share a birthday?", 9, "🎂", "After this you can explain why coincidences are common, by counting pairs.",
             [p, s, q1, w, q2, q3, c, g, q4, rule, back] + pool,
             cards=[("birthday-problem", "How many people does it take for a 50% chance of a shared birthday, and why so few?", "**23.** They make 253 **pairs**, and any pair could match."), ("pairs-square", "How does the number of pairs grow with a group's size?", "Like its **square**: n × (n − 1) ÷ 2. Twice the people, about four times the pairs.")])


# ------------------------------------------------------------------ 5. Bayes
def positive(C):
    at = grid_at(68, 32, 10, 10, 22.6, 19)
    p = Scene("result", "The test says yes", "A test result card reading positive.")
    p.rect("c", 90, 40, 160, 110, "white", r=12); p.text("a", 170, 82, "test result", 15, "ink"); p.text("b", 170, 116, "POSITIVE", 24, "ink"); p.text("r", 170, 200, "", 17, "amber")
    p.frame("A disease affects **1 person in 100**. The test never misses it. But 5% of healthy people get a false alarm. Your test comes back **positive**.")
    p.frame("So is it 95% certain that you have it? No. It isn't even close.", {"r": {"text": "95% sure?"}})
    s = Scene("hundred", "Picture 100 people", "A hundred dots. One is sick and tests positive. Five of the 99 healthy ones test positive as well. So one positive in six is really sick.")
    s.dots("h", at, 100, 7.5, "slate"); s.dots("f", [at[i] for i in (12, 37, 58, 74, 91)], 5, 7.5, "amber", o=0); s.dots("k", [at[45]], 1, 7.5, "coral", o=0); s.text("r", 170, 240, "", 16, "amber")
    s.frame("Don't juggle percents. Picture **100 people** like you, all tested.")
    s.frame("**One** has the disease. The test catches them.", mg(show("k"), {"r": {"text": "1 sick, tests positive"}}))
    s.frame("Of the 99 healthy ones, 5% get a false alarm: about **5** people.", mg(show("f"), {"r": {"text": "5 healthy, also positive"}}))
    s.frame("That's 6 positives, and only 1 is sick. Your chance is **1 in 6**, about 17%. The disease is so rare that false alarms outnumber real cases.", {"r": {"text": "1 real out of 6 positives"}})
    q1 = choice("count", "1 person in 100 is sick. The test catches them, and 5 healthy people get false alarms. You're one of the 6 positives. What is the chance you're sick?", ["1 in 6", "5 in 6", "1 in 100"], "1 real case among 6 positives.", ["That's the chance it's a false alarm.", "That was before the test. The result did tell you something."])
    w = working("thousand", "The same, with 1,000 people", "Working: of 1,000 people, 100 are sick and 900 healthy. The test finds 90 of the sick and wrongly flags 90 of the healthy. So half the positives are real.", "a commoner disease: 10%",
                [("sick", "100 → 90 test positive"), ("healthy", "900 → 90 test positive"), ("real cases", "90 out of 180 = ½")],
                [("Another disease affects 10%. Its test catches 90% of cases, and gives 10% false alarms. Picture 1,000 people: 100 are sick, and 90 of them test positive.", 1), ("900 are healthy, and 10% of those, 90, test positive too.", 2),
                 ("180 positives, 90 of them real: **a half**. The starting rate matters as much as the test does. Finding a chance this way is called **Bayes' rule**.", 3)], x=106, size=17, sign=":")
    q2 = inp("spam", "Out of 1,000 emails, 200 are spam and 800 aren't. A filter flags 180 of the spam and 20 of the good ones. What percent of flagged emails are really spam?", 90, "180 of 200 flagged.", unit="%", mistakes=[{"answer": 18, "feedback": "Divide by the flagged emails, 200, not by all 1,000."}])
    r = Scene("swap", "Two different questions", "Two cards. If you're sick, the chance of a positive test is 100 percent. If you test positive, the chance you're sick is 17 percent.")
    r.rect("a", 24, 32, 292, 76, "sky", r=14); r.text("a1", 170, 64, "if sick, chance of testing positive", 15, "ink"); r.text("a2", 170, 92, "100%", 20, "ink"); r.rect("b", 24, 124, 292, 76, "sand", r=14, o=0); r.text("b1", 170, 156, "if positive, chance of being sick", 15, "ink", o=0); r.text("b2", 170, 184, "17%", 20, "ink", o=0); r.text("n", 170, 234, "", 16, "amber")
    r.frame("Here's the trap. “If you're sick, how likely is a positive?” is one question. The test's maker answers that one.")
    r.frame("“If it's positive, how likely are you sick?” is another. That's the one **you** care about.", show("b", "b1", "b2"))
    r.frame("They're written P(positive | sick) and P(sick | positive). The bar is read “**given**”. Swap the two sides and the answer changes.", {"n": {"text": "P(A given B) isn't P(B given A)"}})
    q3 = choice("swap-q", "Nearly all professional basketball players are tall. So if someone is tall, they're probably a pro player. What's wrong?", ["It swaps “tall, given pro” with “pro, given tall”", "Some players are short", "Being tall can't be measured fairly"], "Almost all pros are tall, but almost no tall people are pros.", ["True, but it would fail even if every player were tall.", "It can. The mistake is in the logic."])
    q4 = inp("retest", "After one positive, 1 in 6 is really sick: say 100 sick and 500 healthy people. All take a second, independent test. All 100 sick test positive, and 5% of the healthy do. How many healthy people test positive **twice**?", 25, "5% of 500 = 25. So now 100 of 125 positives are real: 80%.", hint="10% of 500 is 50. Halve it.")
    g = graph("rate", "Across: how common the disease is among those tested. Up: how sure a positive makes you. Same test throughout: no misses, 5% false alarms. **How common must it be before a positive means about 50%?**", x=[-1.8, 31], y=[-13, 110], gridX=5, gridY=25, xLabel="% sick", yLabel="% sure",
              params=[{"name": "r", "label": "% sick", "min": 0, "max": 30, "value": 1}], plots=[{"name": "s", "expr": "100*x/(x+0.05*(100-x))", "color": MINT, "domain": ["0", "31"]}], points=[{"x": "r", "y": "s(r)", "color": AMBER, "drag": "r", "guides": True}], readouts=[{"label": "a positive means", "expr": "s(r)", "digits": 0, "unit": "%"}],
              goal={"expr": "s(r)", "equals": 50, "tolerance": 1.6, "text": "About 50% sure"}, explain="When about 5% are sick, real cases match the 5% false alarms. That's why doctors test people with symptoms, not everyone: it raises the starting rate.")
    rule = cloze("rule", "To see what a positive result means, picture a crowd. Count the {{true}} positives, count the {{false}} ones, and divide. When something is {{rare}}, most positives can be false alarms.", ["large", "common"], "Bayes' rule, with people instead of percents.")
    back = choice("answer", "1 in 100 have it, the test never misses, 5% false alarms. Your test is positive. How likely are you to have it?", ["About 17%", "95%", "5%"], "1 real case among about 6 positives.", ["That answers a different question: how often healthy people test negative.", "That's the false-alarm rate."], label="Back to your result", review=False)
    pool = last(
        inp("p1", "In a crowd, 10 sick people and 40 healthy ones test positive. What percent of positives are really sick?", 20, "10 of 50.", unit="%"), choice("p2", "Everyone in town is tested for a very rare disease. Most positives will be…", ["false alarms", "real cases", "missed cases"], "Few real cases, many healthy people to alarm.", ["There are hardly any to find.", "A missed case tests negative."]),
        choice("p3", "Smoke alarms go off for toast far more often than for fires. That's because…", ["toast is far more common than fire", "the alarms are broken", "fires make less smoke"], "Rare events drown in false alarms, even with a good detector.", ["They're working. The base rates differ.", "They make more."]),
        inp("p4", "Of 1,000 people, 2% are sick. How many is that?", 20, "2% of 1,000."), tf("p5", "P(wet street, given rain) equals P(rain, given wet street).", False, "Rain nearly always wets the street, but sprinklers do too."),
        inp("p6", "A test wrongly flags 1% of healthy people. Out of 5,000 healthy people, how many are flagged?", 50, "1% of 5,000."), choice("p7", "A second, independent positive test makes you…", ["much surer", "no surer", "less sure"], "Few false alarms happen twice.", ["Each result adds evidence.", "It points the same way as the first."]))
    C.lesson("positive", "The test is positive. How worried should you be?", 10, "🧪", "After this you can work out what a positive result really means, by picturing a crowd.",
             [p, s, q1, w, q2, r, q3, q4, g, rule, back] + pool,
             cards=[("bayes", "A disease is rare and a test has a few false alarms. Why are most positives wrong?", "There are far more **healthy** people to give false alarms than sick ones to find. Picture 100 people: 1 real case, 5 false alarms."), ("given-swap", "Is P(sick, given positive) the same as P(positive, given sick)?", "**No.** Nearly all pro basketball players are tall, but hardly any tall people are pros.")])


# ------------------------------------------------------------------ 6. expected value
def lottery(C):
    p = Scene("ticket", "A two-dollar dream", "A lottery ticket: 2 dollars, a jackpot of 100 million, odds of 1 in 292 million.")
    p.rect("t", 50, 40, 240, 120, "leaf", r=12); p.text("a", 170, 80, "$100,000,000", 24, "ink"); p.text("b", 170, 112, "1 chance in 292 million", 15, "ink"); p.text("c", 170, 140, "price: $2", 15, "ink"); p.text("r", 170, 210, "", 17, "amber")
    p.frame("A big national lottery: a ticket costs \\$2, and the odds of the jackpot are about **1 in 292 million**.")
    p.frame("The jackpot is \\$100 million today. Is the ticket worth its price? What would have to change for the answer to be yes?", {"r": {"text": "worth $2?"}})
    s = working("raffle", "Start with a raffle", "Working: 1,000 tickets, one 500 dollar prize. All the tickets together win 500 dollars, so each is worth 50 cents on average.", "1,000 tickets, one $500 prize",
                [("buy them all", "win $500"), ("per ticket", "500 ÷ 1,000 = $0.50"), ("or", "500 × 0.001 = $0.50")],
                [("Take a smaller one: 1,000 tickets, one prize of \\$500. If you bought **every** ticket, you'd win exactly \\$500.", 1), ("Spread over 1,000 tickets, that's **50 cents** each. No single ticket ever pays 50 cents. It's the average.", 2),
                 ("The same sum the other way around: prize × chance. This average is called the **expected value**. If a ticket costs \\$1, you lose 50 cents a ticket in the long run.", 3)], x=128, size=18, sign="→")
    q1 = inp("raffle-q", "A raffle has 200 tickets and one prize of \\${=p}. What is a ticket worth on average, in dollars?", "=p/200", "{=p} ÷ 200 = {=p/200}.", vars={"p": [400, 1000, 600]}, unit="dollars")
    w = working("game", "Several outcomes", "Working: a die game pays 12 dollars for a six and 3 for a five. 12 times one sixth is 2, 3 times one sixth is 0.50, total 2.50.", "roll a die: 6 pays $12, 5 pays $3",
                [("a 6", "12 × 1/6 = 2.00"), ("a 5", "3 × 1/6 = 0.50"), ("the rest", "0"), ("expected", "$2.50 a roll")],
                [("With several outcomes, multiply each payout by its chance. A 6 pays \\$12, one time in six: worth \\$2.", 1), ("A 5 pays \\$3, one time in six: 50 cents. The rest pay nothing.", 3), ("Add them: **\\$2.50** a roll. If it costs \\$3 to play, the house earns 50 cents a roll. One night anything can happen. Over a million rolls, it's as steady as a salary.", 4)], x=122, size=18, sign="→")
    q2 = inp("coin-game", "Heads wins you \\$10. Tails loses you \\$4. What is the expected value of one flip, in dollars?", 3, "10 × ½ = 5, and −4 × ½ = −2. Together, 3.", unit="dollars", mistakes=[{"answer": 6, "feedback": "Each outcome happens half the time: 5 − 2."}])
    q3 = choice("meaning", "A bet has an expected value of −\\$0.50. What does that mean?", ["In the long run you lose 50 cents a play", "You will lose exactly 50 cents this time", "You have no chance at all of winning"], "It's a long-run average.", ["This one play might win or lose something else entirely.", "You can. Just not often enough to pay for the rest."], review=False)
    m = Scene("big", "Now the big one", "Working: 100 million divided by 292 million is about 34 cents. Small prizes add about 32 cents. So a 2 dollar ticket is worth about 66 cents.")
    ids = m.eqlines("l", 128, 60, [("jackpot", "100 ÷ 292 ≈ $0.34"), ("small prizes", "about $0.32"), ("worth", "about $0.66"), ("price", "$2.00")], size=19, gap=38, shown=1, sign="→"); m.text("r", 170, 226, "", 16, "amber")
    m.frame("The jackpot: 100 million × 1/292 million is about **34 cents**.")
    m.frame("All the smaller prizes add about 32 cents. So a \\$2 ticket is worth about **66 cents**.", show(ids[1], ids[2], ids[3]))
    m.frame("When the jackpot passes about \\$500 million, the sum seems to reach \\$2. But taxes take a share, and at that size many people play and winners **split** it. It rarely gets there.", {"r": {"text": "a dream with a $1.34 cover charge"}})
    fair = graph("fair", "A raffle sells 500 tickets at \\$5 each. **Set the prize that makes the raffle exactly fair:** a ticket worth what it costs.", x=[-180, 3300], y=[-0.9, 7.4], gridX=500, gridY=1, xLabel="prize", yLabel="worth", params=[{"name": "p", "label": "prize", "min": 0, "max": 3000, "value": 500, "snap": 100}],
                 plots=[{"name": "v", "expr": "x/500", "color": MINT, "domain": ["0", "3200"]}, {"expr": "5", "color": SKY, "dashed": True}], points=[{"x": "p", "y": "v(p)", "color": AMBER, "drag": "p", "guides": True}], readouts=[{"label": "a ticket is worth $", "expr": "v(p)", "digits": 2}], goal={"expr": "v(p)", "equals": 5, "tolerance": 0.05, "text": "Worth exactly $5"}, explain="500 × 5 = 2,500: the raffle pays out everything it takes in. Real ones keep some.")
    ins = Scene("insure", "When a losing bet is wise", "Fire insurance costs 1,000 dollars a year; the expected loss is 500. It loses money on average but avoids a ruinous loss.")
    ins.chip("a", 24, 44, 292, 46, "insurance: $1,000 a year", "sky", 16); ins.chip("b", 24, 104, 292, 46, "fire: $500,000 × 1/1,000 = $500", "coral", 16); ins.text("r", 170, 204, "", 17, "amber")
    ins.frame("Your house would cost \\$500,000 to rebuild, and burns down 1 year in 1,000. The expected loss is \\$500 a year. Insurance costs \\$1,000. So it's a bad bet?")
    ins.frame("On average, yes. But you only live once, not a thousand times. Losing \\$500 more a year is fine. Losing everything isn't. Averages leave out **how bad** the worst case is.", {"r": {"text": "average isn't everything"}})
    q4 = choice("insure-q", "Which of these should you **not** buy insurance for?", ["A \\$20 toaster: just replace it", "Your house", "A medical emergency abroad"], "Skip insurance for losses you can easily absorb. On average you come out ahead.", ["A total loss would ruin most people, so the average isn't the point.", "Bills like that can be ruinous. Pay a bit extra to be safe."])
    rule = cloze("rule", "Expected value = each {{payout}} × its {{chance}}, all added up. It's the {{average}} result over many plays.", ["price", "best"], "What it's worth in the long run.")
    back = choice("answer", "A \\$2 ticket, a \\$100 million jackpot, 1 chance in 292 million. Is it worth \\$2?", ["No, it's worth about 66 cents with all prizes counted", "Yes, because 100 million is far more than 2", "It's worth nothing, since you'll never win"], "34 cents of jackpot and about 32 of smaller prizes.", ["Multiply by the chance first: about 34 cents.", "Someone does win. On average that's worth cents, not zero."], label="Back to the ticket", review=False)
    pool = last(
        inp("p1", "A 10% chance of winning \\$50 is worth how much on average?", 5, "50 × 0.1.", unit="dollars"), inp("p2", "Roll a die and win its number in dollars. What is the average win?", 3.5, "(1 + 2 + 3 + 4 + 5 + 6) ÷ 6 = 21 ÷ 6.", unit="dollars"),
        choice("p3", "A casino game has an expected value of −5 cents per dollar. Who profits in the long run?", ["The casino, almost surely", "Skilled players", "It's even"], "Millions of plays average out.", ["In a pure game of chance there's no skill to use.", "Minus 5 cents, every dollar."]),
        inp("p4", "1 flight in 50 is canceled, costing you \\$300. What is the average cost per flight?", 6, "300 ÷ 50.", unit="dollars"), tf("p5", "The expected value is the most likely result.", False, "A raffle ticket worth 50 cents on average never pays 50 cents."),
        choice("p6", "Bet A: a sure \\$40. Bet B: a 50% chance of \\$100. Which has the higher expected value?", ["B, at \\$50", "A, at \\$40", "They're equal"], "100 × ½ = 50. Though a sure \\$40 may still suit you.", ["40 is less than 50.", "100 × ½ is 50."]), inp("p7", "An extended warranty costs \\$60. One in 10 needs a \\$200 repair. What is the warranty worth on average?", 20, "200 × 1/10.", unit="dollars"))
    C.lesson("lottery", "Is a lottery ticket ever worth it?", 10, "🎟️", "After this you can work out what a gamble is worth on average, and when the average isn't what matters.",
             [p, s, q1, w, q2, q3, m, fair, ins, q4, rule, back] + pool,
             cards=[("expected-value", "What is expected value?", "Each payout × its chance, added up: the **average** result over many plays. \\$500 at 1 in 1,000 is worth 50 cents."), ("insurance", "Insurance loses money on average. Why can it still be wise?", "The average ignores **how bad the worst case is**. A small steady cost beats a loss that would ruin you.")])


# ------------------------------------------------------------------ 7. averages, spread, the normal curve
def typical(C):
    p = Scene("office", "Average, but not typical", "Six people: five earn 40 thousand dollars and the boss earns 400 thousand.")
    for i in range(6):
        h = 16 if i < 5 else 160; p.rect("b%d" % i, 38 + 46 * i, 196 - h, 34, h, ("mint" if i < 5 else "amber"), r=4); p.text("t%d" % i, 55 + 46 * i, 216, ("40" if i < 5 else "400"), 14)
    p.text("n", 170, 240, "salary, in thousands", 13); p.text("r", 130, 50, "average: $100,000", 18, "amber")
    p.frame("“The average salary here is \\$100,000!” Five people earn \\$40,000. The boss earns \\$400,000.")
    p.frame("The sum is right: 600 ÷ 6 = 100. But nobody earns anything like it. What's a fair way to say what's **typical**, and how do you tell what's unusual?")
    s = Scene("middle", "Two kinds of average", "Seven numbers in order: 3, 4, 4, 5, 6, 8, 40. The middle one is 5; the mean is 10.")
    for i, v in enumerate((3, 4, 4, 5, 6, 8, 40)): s.ball("b%d" % i, 38 + 44 * i, 92, 18, "slate", text=str(v), size=16)
    s.ball("m", 38 + 44 * 3, 92, 20, "mint", text="5", size=17, o=0); s.text("a", 170, 160, "", 18, "amber"); s.text("b", 170, 196, "", 18, "mint")
    s.frame("Seven people's minutes on hold: 3, 4, 4, 5, 6, 8 and 40. The **mean** adds them up and shares them out: 70 ÷ 7 = 10.", {"a": {"text": "mean: 70 ÷ 7 = 10"}})
    s.frame("The **median** lines them up and takes the middle one: 5. Half waited less, half more.", mg(show("m"), hide("b3"), {"b": {"text": "median: the middle one, 5"}}))
    s.frame("One wait of 40 dragged the mean up but didn't budge the median. When a few huge values are possible, as with pay or house prices, the median is the fairer “typical”.")
    q1 = inp("median", "House sales on a street, in thousands: 200, 210, 220, 230, 2,000. What is the median, in thousands?", 220, "The middle of five.", mistakes=[{"answer": 572, "feedback": "That's the mean, dragged up by the mansion."}])
    q2 = inp("mean", "What is the mean of 2, 4, 6 and 12?", 6, "24 ÷ 4.", review=False)
    d = Scene("spread", "Same average, different spread", "Two sets of bus arrival times, both averaging 0 minutes late. One is bunched near 0, the other spreads widely.")
    for k, (y, xs, c, t) in enumerate(((70, (-3, -2, -1, 0, 0, 1, 2, 3), "mint", "bus A"), (160, (-14, -10, -5, -1, 2, 6, 10, 12), "sky", "bus B"))):
        d.path("l%d" % k, "M30 {}H310".format(y + 14), "white", line=2); d.dots("d%d" % k, [[170 + 9 * v, y] for v in xs], 8, 7, c); d.text("t%d" % k, 30, y - 18, t, 15, c, anchor="start")
    d.path("z", "M170 46V190", "amber", line=1.5); d.text("zt", 170, 206, "on time", 13, "amber"); d.text("r", 170, 238, "", 16, "amber")
    d.frame("Both buses are on time **on average**. You'd still rather take bus A.")
    d.frame("What differs is the **spread**: how far things typically stray from the mean. The usual measure is the **standard deviation**, SD for short. Bus A's is about 2 minutes. Bus B's is about 9.", {"r": {"text": "SD: about 2 against about 9"}}, ask="How is it worked out?", more="Take each value's distance from the mean, square it, average the squares, then take the square root. It's close to a typical distance from the mean, with big misses counting extra.")
    q3 = choice("spread-q", "Two classes both average 75 on a test. Class A's SD is 5, and class B's is 20. Where are you likelier to find a score of 98?", ["Class B", "Class A", "Equally likely in both"], "98 is about one SD from B's mean, but nearly five from A's.", ["In A, 98 would be nearly five typical distances out.", "The averages match. The spreads don't."])
    n = Scene("bell", "The bell curve", "A bell-shaped curve of men's heights centered on 69 inches with marks every 3 inches. 68 percent lie within one standard deviation and 95 percent within two.")
    X = lambda v: 170 + (v - 69) * 14; f = lambda v: math.exp(-(v - 69) ** 2 / 18); Y = lambda q: 190 - q * 140
    reg = lambda a, b: poly((X(a), Y(0)), *[(X(a + (b - a) * i / 30), Y(f(a + (b - a) * i / 30))) for i in range(31)], (X(b), Y(0)))
    n.path("s2", reg(63, 75), "deep", o=0); n.path("s1", reg(66, 72), "sky", o=0); n.path("ax", "M24 190H316", "white", line=2); n.path("cv", curve(X, Y, f, 59.4, 78.6, 60), "mint", line=3.5)
    for i, v in enumerate((60, 63, 66, 69, 72, 75, 78)): n.text("x%d" % i, X(v), 208, str(v), 13)
    n.text("xn", 170, 228, "height in inches", 13, "mint"); n.text("a", 170, 146, "", 17, "ink"); n.text("r", 170, 30, "", 16, "amber")
    n.frame("Measure many American men and plot how many are each height. You get this bell: the **normal curve**. The mean is about 69 inches, and the SD about 3.")
    n.frame("About **68%** are within **1 SD** of the mean: 66 to 72 inches.", mg(show("s1"), {"a": {"text": "68%"}, "r": {"text": "within 1 SD"}}))
    n.frame("About **95%** are within **2 SDs**: 63 to 75. Only 1 in 20 is outside that.", mg(show("s2"), {"r": {"text": "within 2 SDs: 95%"}}))
    n.frame("Bells turn up whenever many small, independent things add together: genes for height, errors in measuring, totals of dice.")
    q4 = inp("above75", "Men's heights: mean 69 inches, SD 3. About 95% are between 63 and 75. About what percent are **taller** than 75?", 2.5, "5% are outside, split evenly between the two ends.", unit="%", mistakes=[{"answer": 5, "feedback": "Half of those are the very short ones."}])
    q5 = inp("howmany", "A commute averages 30 minutes, with an SD of 4. Today took 42. How many SDs longer than the mean is that?", 3, "42 − 30 = 12, and 12 ÷ 4 = 3. Very unusual.", unit="SDs")
    g = graph("bellg", "Heights again: mean 69, SD 3. Widen the band around the mean. **Find the width that catches 95% of men.**", x=[58, 80], y=[-0.022, 0.15], gridX=3, gridY=0.05, xLabel="inches", params=[{"name": "w", "label": "± inches", "min": 0.5, "max": 10, "value": 2}],
              plots=[{"name": "f", "expr": "exp(-(x-69)^2/18)/(3*sqrt(2*pi))", "color": MINT}], shade=[{"fn": "f", "from": "69-w", "to": "69+w", "color": "sky"}], readouts=[{"label": "inside", "expr": "100*area(f,69-w,69+w)", "digits": 0, "unit": "%"}], goal={"expr": "100*area(f,69-w,69+w)", "equals": 95, "tolerance": 0.7, "text": "95% inside"}, explain="About 6 inches either side: 2 SDs.")
    rule = cloze("rule", "The {{median}} is the middle value, and a few huge numbers don't move it. The {{standard deviation}} measures spread. On a bell curve, about 95% of values are within {{2}} of them.", ["mean", "1"], "Typical, and how far from typical.")
    back = choice("answer", "Five people earn \\$40,000 and one earns \\$400,000. Which number describes a typical worker there?", ["The median, \\$40,000", "The mean, \\$100,000", "The highest, \\$400,000"], "The middle of the line-up is \\$40,000.", ["Nobody there earns near it. One salary dragged it up.", "That's one person."], label="Back to the office", review=False)
    pool = last(
        inp("p1", "What is the median of 9, 1, 5?", 5, "In order: 1, 5, 9.", mistakes=[{"answer": 1, "feedback": "Put them in order first."}]), inp("p2", "What is the mean of 10, 20 and 60?", 30, "90 ÷ 3."),
        choice("p3", "A billionaire walks into a café. What happens to the customers' average wealth?", ["The mean leaps, the median barely moves", "The median leaps, the mean barely moves", "The mean and the median both leap"], "One huge value drags only the mean.", ["The mean shares out the billion. The middle person is still an ordinary customer.", "The middle person is still an ordinary customer."]),
        inp("p4", "Bags of flour average 5 pounds with an SD of 0.1. About 95% weigh between 4.8 and how many pounds?", 5.2, "Two SDs up: 5 + 0.2.", unit="pounds"), tf("p5", "Two groups with the same mean must be alike.", False, "Their spreads can be completely different."),
        choice("p6", "A result 4 SDs from the mean on a bell curve is…", ["extremely rare", "fairly common", "a sure mistake"], "About 1 in 16,000.", ["95% are within 2.", "Rare isn't impossible, though it's worth a second look."]), inp("p7", "Test scores: mean 500, SD 100. How many SDs higher than the mean is 650?", 1.5, "150 ÷ 100."))
    C.lesson("typical", "What's typical, and what's unusual?", 10, "📏", "After this you can choose between a mean and a median, and use the standard deviation to say how unusual something is.",
             [p, s, q1, q2, d, q3, n, q4, q5, g, rule, back] + pool,
             cards=[("mean-median", "When is the median a better “typical” than the mean?", "When a few values are huge, as with pay or house prices. They drag the mean, but not the **middle** value."), ("two-sd", "On a bell curve, how much lies within 1 and within 2 standard deviations of the mean?", "About **68%** within 1, and about **95%** within 2.")])


# ------------------------------------------------------------------ 8. sampling
def poll(C):
    p = Scene("map", "1,000 people for 330 million", "A headline: 52 percent support the plan. Poll of 1,000 people, margin of error 3 points.")
    p.rect("c", 34, 34, 272, 130, "white", r=10); p.text("a", 170, 74, "52% support the plan", 22, "ink"); p.text("b", 170, 108, "poll of 1,000 people", 16, "ink"); p.text("d", 170, 136, "margin of error: ± 3 points", 16, "ink"); p.text("r", 170, 212, "", 17, "amber")
    p.frame("A poll asked **1,000** people, in a country of 330 million. It claims to be within 3 points.")
    p.frame("Nobody asked you, or anyone you know. How can so few speak for so many?", {"r": {"text": "1 person in 330,000"}})
    s = Scene("soup", "One spoonful", "Two pots of soup, a small one and a huge one, each tasted with the same spoon.")
    s.path("p1", rr(40, 110, 80, 74, 12), "sand"); s.path("p2", rr(160, 54, 156, 130, 16), "sand"); s.path("s1", "M80 100V52", "white", line=4); s.ball("k1", 80, 104, 9, "white"); s.path("s2", "M238 44V10", "white", line=4); s.ball("k2", 238, 48, 9, "white"); s.text("r", 170, 226, "same spoon, same answer", 17, "amber")
    s.frame("How do you know if soup needs salt? You taste a **spoonful**. A bigger pot doesn't need a bigger spoon.")
    s.frame("It works on one condition: the pot was **stirred**. A sample has to be picked at **random**, so that everyone has the same chance of being in it.")
    q1 = choice("bigpot", "A city of 1 million and a country of 300 million are both polled, at random. For the same accuracy, the country's sample needs to be…", ["about the same size", "300 times as big", "about 17 times as big"], "Same spoon, bigger pot.", ["What matters is the size of the spoon, not the pot.", "Even the square root of 300 isn't needed. The population's size drops out."])
    e = Scene("table", "How far off can luck put you?", "A table of margins of error: 100 people about 10 points, 400 about 5, 1,000 about 3, 10,000 about 1. The margin is about 1 over the square root of the sample.")
    t = table(e, "t", [100, 240], [("people asked", "margin"), ("100", "± 10 points"), ("400", "± 5 points"), ("1,000", "± 3 points"), ("10,000", "± 1 point")], y=44, gap=34, size=17, shown=2); e.text("r", 170, 226, "", 18, "amber")
    e.frame("Even a fair sample has luck in it. Ask 100 people, and you'll usually land within about **10 points** of the truth.")
    e.frame("Ask 400 and it's 5. Ask 1,000 and it's about 3.", show(t[2], t[3]))
    e.frame("The rule of thumb: margin ≈ **1 ÷ √n**, where n is how many you ask. √100 = 10, and 1 ÷ 10 is 0.10, 10 points.", mg(show(t[4]), {"r": {"text": "margin ≈ 1 ÷ √n"}}))
    e.frame("The square root is a hard bargain. To **halve** the margin, ask **four times** as many. That's why most polls stop near 1,000. “Usually” here means about 95% of the time.")
    q2 = inp("margin", "A random poll asks {=n} people. About what is its margin of error, in points? (100 ÷ √{=n})", "=100/sqrt(n)", "√{=n} = {=sqrt(n)}, and 100 ÷ {=sqrt(n)} = {=100/sqrt(n)}.", vars={"n": [400, 2500, 625]}, unit="points")
    q3 = choice("halve", "A poll of 1,000 has a margin of 3 points. How many people would bring it down to about 1.5?", ["4,000", "2,000", "1,500"], "Half the margin needs four times the people.", ["Twice the people only shrinks it by a factor of √2, to about 2.1.", "The margin shrinks with the square root, much more slowly."])
    r = Scene("close", "Reading a close race", "Two bars with error ranges: 52 percent plus or minus 3 and 48 plus or minus 3. The ranges overlap.")
    X = lambda v: 40 + (v - 42) * 16
    r.path("ax", "M40 180H312", "white", line=2)
    for i, v in enumerate(range(44, 59, 2)): r.text("x%d" % i, X(v), 200, str(v), 13)
    r.path("a", "M{} 80H{}M{} 72V88M{} 72V88".format(X(49), X(55), X(49), X(55)), "mint", line=4); r.ball("ab", X(52), 80, 8, "mint"); r.text("at", X(52), 60, "plan A: 52", 15, "mint")
    r.path("b", "M{} 140H{}M{} 132V148M{} 132V148".format(X(45), X(51), X(45), X(51)), "sky", line=4); r.ball("bb", X(48), 140, 8, "sky"); r.text("bt", X(45.5), 120, "plan B: 48", 15, "sky"); r.path("ov", rr(X(49), 66, X(51) - X(49), 88, 4), "amber", line=2, o=0); r.text("r", 170, 232, "", 16, "amber")
    r.frame("Plan A is at 52, plan B at 48. With a margin of 3, A's true support is likely between 49 and 55. B's is between 45 and 51.")
    r.frame("The ranges **overlap**. This poll can't tell you who's ahead. A 4-point lead sounds clear, but here it's within luck's reach.", mg(show("ov"), {"r": {"text": "overlap: too close to call"}}))
    b = Scene("bias", "A big sample can still be wrong", "In 1936 a magazine polled over two million people and called the election for the loser.")
    b.chip("a", 24, 44, 292, 50, "1936: 2.4 million replies → wrong", "coral", 16); b.chip("b", 24, 112, 292, 50, "a small random sample → right", "mint", 16, o=0); b.text("r", 170, 214, "", 16, "amber")
    b.frame("In 1936 a US magazine got **2.4 million** replies and announced that Landon would beat Roosevelt. Roosevelt won 46 of 48 states.")
    b.frame("It had mailed car owners and phone owners, who were better off, and only the keenest wrote back. George Gallup, with a far smaller but more balanced sample, got it right.", mg(show("b", "bt"), {"r": {"text": "stirred beats big"}}))
    q4 = choice("bias-q", "A radio show asks listeners to call in and vote, and 50,000 do. What's the main problem?", ["Only keen listeners of that show are in the sample", "50,000 is too few", "50,000 is too many to count properly"], "It wasn't stirred. No margin of error can fix that.", ["At random, 50,000 would be accurate to half a point.", "Counting is the easy part."])
    g = graph("margin-g", "Across: people asked. Up: the margin of error. **How many people get you down to about 4 points?**", x=[-150, 2650], y=[-2.4, 21], gridX=500, gridY=5, xLabel="people", yLabel="points", params=[{"name": "n", "label": "people", "min": 25, "max": 2500, "value": 100, "snap": 25}],
              plots=[{"name": "m", "expr": "100/sqrt(x)", "color": MINT, "domain": ["23", "2600"]}], points=[{"x": "n", "y": "m(n)", "color": AMBER, "drag": "n", "guides": True}], readouts=[{"label": "margin", "expr": "m(n)", "digits": 1, "unit": "points"}], goal={"expr": "m(n)", "equals": 4, "tolerance": 0.06, "text": "About 4 points"}, explain="√625 = 25, and 100 ÷ 25 = 4. Look how flat the curve gets: after that, each extra point costs far more people.")
    rule = cloze("rule", "A random sample's margin of error is about 1 ÷ the {{square root}} of its size. To halve it, ask {{four}} times as many. If the sample isn't {{random}}, size doesn't help.", ["two", "large"], "Stir first, then taste.")
    back = choice("answer", "How can 1,000 people speak for 330 million?", ["Picked at random, luck puts them only about 3 points off", "They're experts on the country", "The other 330 million are phoned later"], "1 ÷ √1,000 is about 0.03.", ["They should be ordinary people, picked blindly.", "No need. One stirred spoonful is enough."], label="Back to the headline", review=False)
    pool = last(
        inp("p1", "A random poll of 100 people: about what is the margin of error, in points?", 10, "1 ÷ √100 = 0.1.", unit="points"), choice("p2", "What makes a sample trustworthy?", ["It's chosen at random", "It's huge", "Everyone in it volunteered"], "Everyone needs the same chance of being picked.", ["The 1936 poll was huge, and wrong.", "Volunteers are rarely typical."]),
        inp("p3", "A margin is 6 points with 280 people. Roughly how many people would make it 3?", 1120, "Four times as many: 280 × 4."), choice("p4", "Candidate A has 51%, B has 49%, with a margin of 3 points. Who's ahead?", ["You can't tell from this poll", "A, for certain", "B, probably"], "The gap is well within the margin.", ["A is a slight favorite at best.", "Nothing here favors B."]),
        tf("p5", "Online reviews are a random sample of customers.", False, "Mostly the delighted and the furious write them."), choice("p6", "To check a truckload of apples, you look only at the top layer. The danger is…", ["the bottom may be different", "apples aren't people", "the truck is too big"], "Not stirred.", ["Sampling works for apples too.", "The size of the pot doesn't matter."]),
        inp("p7", "What is 100 ÷ √10,000? (√10,000 = 100.)", 1, "10,000 people give a margin of about 1 point."))
    C.lesson("poll", "How can 1,000 people speak for millions?", 10, "🗳️", "After this you can estimate a poll's margin of error, and spot a sample that can't be trusted.",
             [p, s, q1, e, q2, q3, r, b, q4, g, rule, back] + pool,
             cards=[("margin-error", "About how big is a random poll's margin of error?", "**1 ÷ √n.** 1,000 people: about 3 points. To halve it, ask **four times** as many."), ("sample-bias", "Why can a poll of millions be worse than a poll of 1,000?", "If people aren't picked **at random**, more of them just repeats the same mistake.")])


# ------------------------------------------------------------------ 9. hypothesis tests
def rigged(C):
    p = Scene("coin", "Nine heads", "Ten coins in a row: nine heads and one tail.")
    for i in range(10): p.ball("c%d" % i, 50 + 60 * (i % 5), 74 + 66 * (i // 5), 24, ("sand" if i != 6 else "slate"), text=("H" if i != 6 else "T"), size=20)
    p.text("r", 170, 216, "", 17, "amber")
    p.frame("A friend always calls heads. You flip their coin 10 times, and it lands heads **9** times.")
    p.frame("Is it rigged, or were they lucky? You can't see inside the coin. But you can work out how lucky they'd have to be.", {"r": {"text": "rigged or lucky?"}})
    comb = [math.comb(10, k) for k in range(11)]
    s = Scene("bars", "If the coin were fair", "A bar chart of the number of heads in 10 flips of a fair coin, out of 1,024 results: 252 give 5 heads, 10 give 9 and 1 gives 10.")
    X = lambda k: 26 + k * 27; Y = lambda v: 186 - v * .55
    s.path("b", "".join(rr(X(k), Y(comb[k]), 21, max(1.5, 186 - Y(comb[k])), 2) for k in range(9)), "sky"); s.path("t", "".join(rr(X(k), Y(comb[k]) - (0 if k == 9 else 1), 21, 186 - Y(comb[k]) + (0 if k == 9 else 1), 1) for k in (9, 10)), "amber")
    for k in range(11): s.text("x%d" % k, X(k) + 10.5, 204, str(k), 13)
    s.text("xn", 170, 226, "heads in 10 flips", 13, "mint"); s.text("a", X(5) + 10, 38, "252", 13); s.text("r", 250, 90, "", 15, "amber"); s.text("r2", 250, 112, "", 15, "amber")
    s.path("ar", "M268 124V172", "amber", line=2, o=0)
    s.frame("Suppose the coin is **fair**. Ten flips can come out 2 × 2 × … × 2 = **1,024** ways, all equally likely. Most give 4, 5 or 6 heads.")
    s.frame("9 heads happens 10 ways, since the one tail can be any of the ten flips. All 10 heads happens 1 way. That's **11** out of 1,024.", mg(show("ar"), {"r": {"text": "9 or more:"}, "r2": {"text": "11 of 1,024"}}))
    s.frame("So a fair coin does this well only about **1 time in 100**. That number is called the **p-value**: how often pure luck would give a result at least this extreme.", {"r2": {"text": "about 1%"}})
    q1 = inp("three", "A fair coin is flipped {=n} times. In how many of the {=2^n} equally likely results is it **all** heads?", 1, "Only one: heads every time. So the chance is 1 in {=2^n}.", vars={"n": [3, 4, 5]}, review=False)
    q2 = inp("fivep", "Someone claims to predict coin flips, and gets 5 out of 5. If they're only guessing, the chance of that is 1 in what?", 32, "2 × 2 × 2 × 2 × 2 = 32: about 3%.", mistakes=[{"answer": 10, "feedback": "Each flip halves the chance: 2⁵."}])
    q3 = choice("pmean", "A p-value of 1% means…", ["if only luck were at work, a result this extreme would come up 1% of the time", "there's only a 1% chance that the coin is a fair one after all", "in the long run, the coin lands on tails just 1% of the time"], "It starts by **assuming** luck, then asks how surprising the result is.", ["That swaps the question, the same trap as with the medical test.", "It's about the whole result, not a single flip."])
    d = Scene("cutoff", "How surprised is surprised enough?", "A line from likely to unlikely with a cutoff at 5 percent. Results beyond it are called statistically significant.")
    d.path("a", rr(30, 90, 210, 30, 6), "sky"); d.path("b", rr(244, 90, 66, 30, 6), "amber"); d.text("a1", 135, 110, "luck explains it", 15, "ink"); d.text("b1", 277, 110, "hmm…", 14, "ink"); d.text("c", 242, 76, "5%", 15, "amber"); d.text("r", 170, 170, "", 17, "mint"); d.text("r2", 170, 204, "", 15)
    d.frame("Researchers often draw the line at **5%**. If luck alone would do this less than 1 time in 20, they call it **statistically significant**.")
    d.frame("Nine heads, at 1%, is past the line. It's good reason to suspect the coin. It isn't proof.", {"r": {"text": "1% → suspicious"}})
    d.frame("It doesn't say how **big** an effect is, either. With enough flips, even a coin that lands heads 50.1% of the time will show up as “significant”.", {"r": {"text": "significant ≠ important"}})
    q4 = choice("weak", "You flip a coin 10 times and get 6 heads. Luck gives 6 or more about 38% of the time. What do you conclude?", ["This is no evidence that it's rigged", "It's rigged slightly", "It's proven fair"], "Luck does this all the time.", ["A fair coin does this in more than a third of tries.", "A slightly bent coin could easily give 6 too. You just can't tell."])
    m = Scene("many", "Try enough coins", "A hundred fair coins, each flipped ten times. By luck, one or so shows nine or more heads.")
    at = grid_at(68, 30, 10, 10, 22.6, 18.5); m.dots("a", at, 100, 7.5, "slate"); m.dots("b", [at[63]], 1, 7.5, "amber", o=0); m.text("r", 170, 238, "100 honest coins, 10 flips each", 15)
    m.frame("Here's how to fool yourself. Take **100 honest coins** and flip each one 10 times.")
    m.frame("At 1% each, you expect about **one** to give 9 or more heads. Show people only that coin, and it looks rigged.", mg(show("b"), {"r": {"text": "one looks rigged, by luck"}}))
    m.frame("The same happens when someone tests 20 foods for a link with headaches and reports the one that “worked”. Ask how many things were tried. Then **test the winner again**, fresh.")
    q5 = inp("twenty", "20 useless vitamins are each tested, with a 5% cutoff. About how many will look “significant” by luck?", 1, "5% of 20.")
    rule = cloze("rule", "Assume it was only {{luck}}, then ask how often luck would do this. That's the {{p-value}}. If it's tiny, doubt the luck. But if you try {{many}} things, one will look special by chance.", ["skill", "average"], "Surprise, measured.")
    back = choice("answer", "Nine heads out of ten. What's the fair conclusion?", ["Suspicious: a fair coin does that about 1 time in 100, so test it again", "Certain: nine heads in ten flips proves that it's rigged", "Nothing: anything can happen by luck, so ignore it"], "Strong evidence, not proof. More flips would settle it.", ["Luck does do it, about once in 100 tries.", "True, but some things rarely do, and that's information."], label="Back to the coin", review=False)
    pool = last(
        choice("p1", "Which result makes a coin look most suspicious?", ["60 heads in 100 flips", "6 heads in 10 flips", "3 heads in 5 flips"], "The same 60%, but luck evens out over many flips.", ["Luck does this often.", "The most ordinary result there is."]), inp("p2", "A fair coin is flipped 4 times. All heads has a chance of 1 in what?", 16, "2 × 2 × 2 × 2."),
        tf("p3", "“Statistically significant” means the effect is large.", False, "Only that luck is an unlikely explanation."), inp("p4", "100 useless treatments are tested with a 5% cutoff. About how many look like they work?", 5, "5% of 100."),
        choice("p5", "A newsletter correctly predicted the market 6 times in a row. Before paying for it, ask…", ["how many other versions were sent out", "how many years it has been running", "how rich its writer has become"], "Send 64 different versions and one is right six times running.", ["Age isn't the catch here.", "That tells you nothing about luck."]),
        choice("p6", "A p-value of 40% means…", ["luck alone would easily produce this", "the effect is 40% strong", "it's 40% proven"], "Two times in five.", ["It isn't a size.", "It isn't a degree of proof."]), inp("p7", "How many equally likely results are there for 6 coin flips?", 64, "2⁶."))
    C.lesson("rigged", "Is this coin rigged?", 10, "🪙", "After this you can say what a p-value means, and why trying many things turns up false winners.",
             [p, s, q1, q2, q3, d, q4, m, q5, rule, back] + pool,
             cards=[("p-value", "What does a p-value of 1% mean?", "**If only luck were at work**, a result at least this extreme would turn up 1% of the time. It isn't the chance that luck was the cause."), ("many-tests", "You test 20 useless things with a 5% cutoff. What happens?", "About **one** looks like it works, by luck alone. Test the winner again.")])


# ------------------------------------------------------------------ 10. correlation
def icecream(C):
    pts = [(62, 2.0), (65, 2.6), (68, 2.5), (71, 3.4), (74, 3.6), (76, 4.4), (79, 4.3), (82, 5.2), (85, 5.4), (88, 6.3), (91, 6.2), (94, 7.1)]
    ice = [(1.6, 1.9), (2.2, 2.8), (2.9, 2.4), (3.4, 3.6), (4.1, 3.5), (4.6, 4.6), (5.3, 4.4), (5.9, 5.4), (6.5, 5.3), (7.1, 6.5), (7.8, 6.2), (8.4, 7.3)]
    p = Scene("dots", "Ice cream and drowning", "A scatter plot of weekly ice cream sales against drownings. The dots climb together.")
    X, Y = p.axes("a", (0, 10), (0, 8), range(0, 11, 2), range(0, 9, 2), xname="ice cream sold (thousands)", yname="drownings"); p.dots("d", [[f1(X(a)), f1(Y(b))] for a, b in ice], 12, 6.5, "mint")
    p.path("ln", seg((X(.8), Y(1.5)), (X(9.2), Y(7.6))), "amber", line=2.5, o=0)
    p.frame("Each dot is a week in an imaginary beach town. In weeks when more **ice cream** is sold, more people **drown**.")
    p.frame("The dots climb together. Should the town ban ice cream?", show("ln"))
    s = Scene("r", "How closely do they move together?", "Three scatter plots: close to a rising line, r near 1; a shapeless cloud, r near 0; close to a falling line, r near −1.")
    import random
    R = random.Random(5)
    for i, (k, lab, c) in enumerate(((1, "r ≈ 0.9", "mint"), (0, "r ≈ 0", "slate"), (-1, "r ≈ −0.9", "sky"))):
        x0 = 22 + 104 * i; at = []
        for j in range(14):
            u = j / 13; v = (.5 + k * (u - .5) * .85 + R.uniform(-.11, .11)) if k else R.uniform(.05, .95); at.append([f1(x0 + 6 + 76 * (u if k else R.random())), f1(168 - 6 - 76 * v)])
        o = None if i == 0 else 0
        s.path("b%d" % i, "M{} 80V168H{}".format(x0, x0 + 90), "white", line=2, o=o); s.dots("d%d" % i, at, 14, 4.5, c, o=o); s.text("t%d" % i, x0 + 45, 196, lab, 16, "amber", o=o)
    s.text("h", 170, 40, "correlation, r", 17, "mint")
    s.frame("When two things rise and fall together, they're **correlated**. The strength is a number called **r**. Near 1, the dots hug a rising line.")
    s.frame("Near 0, there's no pattern. Near −1, they hug a **falling** line: as one goes up, the other goes down.", show("b1", "d1", "t1", "b2", "d2", "t2"))
    s.frame("r tells you how **tightly** the dots follow a line. It doesn't tell you **why**.")
    q1 = choice("rneg", "The older a car is, the lower its price. The correlation r is…", ["negative", "positive", "zero"], "One goes up as the other goes down.", ["Positive means they rise together.", "Zero would mean age tells you nothing about price."])
    z = Scene("lurk", "The hidden third thing", "Hot weather points to both ice cream sales and swimming, and swimming leads to drownings.")
    z.chip("h", 110, 26, 120, 46, "hot weather", "amber", 16, o=0); z.chip("a", 18, 140, 124, 46, "ice cream", "sand", 16); z.chip("b", 198, 140, 124, 46, "drownings", "sky", 16)
    z.path("e", "M146 163H194", "coral", line=2.5); z.text("q", 170, 150, "?", 16, "coral"); z.path("a1", arrowline(140, 76, 88, 134), "white", line=3, o=0); z.path("a2", arrowline(200, 76, 252, 134), "white", line=3, o=0); z.text("sw", 262, 108, "swimming", 14, o=0, anchor="start"); z.text("r", 170, 226, "", 15, "amber")
    z.frame("Does ice cream cause drowning? Does drowning sell ice cream? Neither makes sense.")
    z.frame("**Hot weather** does both. It sells ice cream, and it sends people swimming. A hidden third thing like this is called a **confounder**.", mg(show("h", "ht", "a1", "a2", "sw"), hide("e", "q")))
    z.frame("Compare only weeks that were equally hot, and the link disappears. **Correlation isn't causation.**", {"r": {"text": "correlation isn't causation"}})
    q2 = choice("shoes", "Children with bigger shoes read better. Why?", ["They're older", "Big feet help reading", "Reading makes feet grow"], "Age drives both.", ["Buy a six-year-old big shoes and see.", "Then adults who read would need new shoes every year."])
    q3 = choice("reverse", "Towns with more police tend to have more crime. Which is the best explanation?", ["Towns with more crime hire more police", "Police cause crime", "It must be a coincidence"], "Sometimes the arrow points the other way.", ["Check the direction first: which one came first?", "A steady pattern across many towns needs a reason."])
    x = Scene("trial", "How to find out for sure", "Forty people split at random by coin flip into two equal groups; only one gets the treatment.")
    at = grid_at(40, 60, 6, 5, 18, 22); at2 = [[a + 172, b] for a, b in at]
    x.dots("a", at, 30, 7, "mint"); x.dots("b", at2, 30, 7, "sky"); x.text("t1", 85, 184, "new pill", 15, "mint"); x.text("t2", 257, 184, "dummy pill", 15, "sky"); x.text("h", 170, 30, "a coin flip decides", 16, "amber"); x.text("r", 170, 226, "", 15)
    x.frame("To show that a pill **works**, flip a coin for each person: new pill, or dummy pill.")
    x.frame("Chance spreads everything evenly: age, wealth, diet, and things nobody thought of. The groups differ in **one** way only.", {"r": {"text": "same mix of people on both sides"}})
    x.frame("So if one group does better by more than luck explains, the pill did it. It's called a **randomized trial**, and it's the best tool there is for telling cause from coincidence.")
    q4 = choice("trial-q", "People who take vitamins are healthier. To learn whether the vitamins do it, you should…", ["assign vitamins by coin flip and compare", "survey more vitamin takers", "ask them why they take vitamins"], "Otherwise you're mostly comparing people who already look after themselves.", ["More of the same people keeps the same hidden differences.", "Interesting, but it can't separate the pill from the person."])
    g = graph("fit", "Dots with a line through them can **predict**, even without a cause. **Tilt and raise the line until it runs through all four dots.**", x=[-0.6, 9.6], y=[-1, 11], gridX=1, gridY=1, params=[{"name": "m", "label": "slope", "min": 0, "max": 2, "value": 0.2}, {"name": "b", "label": "start", "min": 0, "max": 6, "value": 5}],
              plots=[{"expr": "m*x+b", "color": MINT}], points=[{"x": "1", "y": "2.5", "color": AMBER}, {"x": "3", "y": "3.5", "color": AMBER}, {"x": "6", "y": "5", "color": AMBER}, {"x": "8", "y": "6", "color": AMBER}], goal={"expr": "abs(m-0.5)+abs(b-2)", "below": 0.06, "text": "Through all four dots"}, explain="y = 0.5x + 2. Real dots never line up this neatly, so a computer picks the line with the smallest total of squared misses: the **line of best fit**.")
    rule = cloze("rule", "Two things that move together are {{correlated}}. That could be cause, a hidden {{third}} thing, or the arrow running backward. A {{randomized}} trial can tell.", ["equal", "larger"], "Together isn't because.")
    back = choice("answer", "Should the town ban ice cream to prevent drownings?", ["No: hot weather drives both", "Yes: the correlation is strong", "Yes, but only on hot days"], "Lifeguards on hot days would help. Ice cream bans wouldn't.", ["Strong, but it isn't a cause.", "On a hot day it's the swimming that matters."], label="Back to the beach", review=False)
    pool = last(
        choice("p1", "r = −0.95 describes dots that…", ["lie close to a falling line", "have almost no pattern", "lie close to a rising line"], "The sign is the direction, the size is the tightness.", ["That's r near 0.", "The minus means falling."]), tf("p2", "If two things are strongly correlated, one must cause the other.", False, "There may be a hidden third thing."),
        choice("p3", "Hospitals are full of sick people. Do hospitals make people sick?", ["No, being sick brings people in", "Yes, as the numbers clearly show", "There's no link between the two"], "Check which way the arrow points.", ["Compare sick people who go with sick people who don't.", "There is, and it runs backward."]),
        choice("p4", "Coffee drinkers once seemed to get more lung cancer. The hidden cause was…", ["smoking", "caffeine", "hot cups"], "Smokers drank more coffee.", ["Among non-smokers the link vanished.", "The heat reaches the throat, not the lungs."]), inp("p5", "A line of best fit is y = 3x + 10. What does it predict when x = 5?", 25, "15 + 10."),
        choice("p6", "Why flip a coin to split people in a trial?", ["It spreads hidden differences evenly", "It's faster", "It makes the pill stronger"], "Even the ones nobody thought of.", ["Speed isn't the reason.", "The pill doesn't know."]), choice("p7", "r = 0 between shoe size and salary among adults means…", ["neither predicts the other", "everyone earns the same pay", "everyone wears the same size"], "No straight-line pattern.", ["Salaries can vary widely.", "Sizes can vary too."]))
    C.lesson("icecream", "Does ice cream cause drowning?", 9, "🍦", "After this you can read a correlation, look for the hidden cause, and say how a trial settles it.",
             [p, s, q1, z, q2, q3, x, q4, g, rule, back] + pool,
             cards=[("correlation", "What does a correlation r near 1, 0 or −1 mean?", "**1**: they rise together, close to a line. **0**: no line. **−1**: one falls as the other rises. It never says why."), ("confounder", "Two things rise together. Name two explanations besides “A causes B”.", "**B causes A**, or a hidden **third thing** causes both, the way hot weather sells ice cream and fills beaches.")])


# ------------------------------------------------------------------ 11. review
def chance_mix(C):
    p = Scene("fair", "The county fair", "A fairground with a striped tent and a prize wheel.")
    p.path("gr", "M16 206H324", "white", line=2.5); p.path("tn", poly((40, 120), (100, 60), (160, 120)), "coral"); p.rect("tb", 48, 120, 104, 86, "sand", r=2); p.path("wl", circle(240, 126, 56), "slate")
    for i, c in enumerate(("mint", "sky", "sand", "lav", "leaf", "pink")): p.path("w%d" % i, wedge(240, 126, 50, 60 * i + 1.5, 60 * i + 58.5), c)
    p.path("pt", poly((232, 60), (248, 60), (240, 78)), "amber"); p.path("st", "M240 182V206", "white", line=5); p.text("r", 170, 240, "games, prizes and claims", 15)
    p.frame("The county fair: a prize wheel, a guess-the-weight stand, a miracle tonic, and a booth taking a poll.")
    p.frame("Every question uses this unit: counting, probability, false alarms, averages, spread, samples and causes.")
    qs = [
        inp("ice", "The ice cream stand has 8 flavors and 3 cones. How many one-scoop choices is that?", 24, "8 × 3."),
        inp("two-scoops", "How many different pairs of flavors can you pick from 8?", 28, "8 × 7 ÷ 2.", mistakes=[{"answer": 56, "feedback": "That counts mint-lemon and lemon-mint separately. Halve it."}]),
        choice("wheel", "The wheel has 6 equal wedges, and one wins. What is the chance of winning at least once in 2 spins?", [F(11, 36), F(2, 6), F(1, 36)], "1 − 5/6 × 5/6 = 1 − 25/36.", ["Adding counts the double win twice.", "That's winning both times."]),
        inp("worth", "The wheel pays \\$9 on one wedge of 6. What is a spin worth on average, in dollars?", 1.5, "9 ÷ 6.", unit="dollars"),
        inp("cows", "Guesses at a pig's weight, in pounds: 180, 190, 200, 210 and 900. What is the median?", 200, "The middle of five.", unit="pounds"),
        choice("tonic", "“9 of the 10 people who came back for more tonic felt better!” What's the main problem?", ["Those who felt no better didn't come back", "10 is a strange number of people to ask", "It should have been 10 of 10"], "The sample picked itself.", ["Small, yes, but the way they were picked is worse.", "Even a perfect score would prove nothing here."]),
        inp("poll2", "The booth asks 400 people at random. About what is the margin of error, in points? (100 ÷ √400)", 5, "√400 = 20.", unit="points", review=False),
        choice("detector", "A metal detector beeps for every one of the 2 people with a knife, and for 38 others with keys. It beeps for you. The chance you have a knife is…", ["1 in 20", "certain", "1 in 2"], "2 of 40 beeps.", ["It also beeps for keys.", "38 innocent beeps outnumber the 2."], review=False),
    ]
    pool = last(
        inp("p1", "In how many orders can 4 riders board a ride one at a time?", 24, "4!."), inp("p2", "The chance of rain is 0.2 each day, independently. What is the chance of rain on both days, in percent?", 4, "0.2 × 0.2 = 0.04.", unit="%"),
        choice("p3", "On a bell curve, about what share is within 2 SDs of the mean?", ["95%", "68%", "50%"], "And 68% within 1.", ["That's within 1 SD.", "Half is on each side of the mean."]), inp("p4", "What is the mean of 3, 5 and 10?", 6, "18 ÷ 3."),
        tf("p5", "A coin that lands heads four times in a row is due for tails.", False, "It has no memory."), choice("p6", "A p-value is worked out by assuming that…", ["only luck is at work", "the claim is true", "the sample is huge"], "Then it asks how surprising the data would be.", ["It starts from the opposite.", "It works for small samples too."]), inp("p7", "How many pairs are there among 6 people?", 15, "6 × 5 ÷ 2."))
    C.lesson("chance-mix", "The county fair", 7, "🎠", "A mixed review. After this you can choose between counting, chances, averages and samples.", [p] + qs + pool)


def build(C):
    C.unit("chance", "Chance and data", "How likely things are, what evidence is worth, and how numbers mislead.")
    for f in (passcode, toppings, dice, birthday, positive, lottery, typical, poll, rigged, icecream, chance_mix): f(C)
