"""Unit 3 · Order and powers."""
from kit import *


# ------------------------------------------------------------------ 1. two calculators
def calculators(C):
    def calc(sc, p, x, shown, name):
        sc.rect(p + "b", x, 52, 112, 172, "slate", r=16)
        sc.rect(p + "d", x + 12, 66, 88, 42, "sand", r=7)
        sc.text(p + "v", x + 92, 96, shown, 26, "ink", anchor="end")
        sc.dots(p + "k", [[f1(x + 28 + c * 28), f1(134 + r * 25)] for r in range(4) for c in range(3)], 12, 8, "deep")
        sc.text(p + "n", x + 56, 40, name, 15)

    p = Scene("two-calcs", "Same keys, two answers", "Two calculators after the same sum. One shows 20 and the other shows 14.")
    calc(p, "a", 40, "20", "basic calculator")
    calc(p, "b", 188, "14", "phone")
    p.frame("Type **2 + 3 × 4** into two calculators. A basic one says **20**. A phone says **14**.")
    p.frame("Neither is broken. They read the same keys in a different **order**. So which answer is right?")

    w = Scene("two-ways", "Two ways to read it", "The same sum worked two ways: adding first gives 20, multiplying first gives 14.")
    w.text("r", 170, 30, "", 16, "mint")
    for i, (t_, sz) in enumerate([("2 + 3 × 4", 22), ("5 × 4", 22), ("20", 26)]):
        w.text("a%d" % i, 88, 84 + i * 48, t_, sz)
    for i, (t_, sz) in enumerate([("2 + 3 × 4", 22), ("2 + 12", 22), ("14", 26)]):
        w.text("b%d" % i, 252, 84 + i * 48, t_, sz, o=0)
    w.path("ua", "M40 94H92", "amber", line=3)
    w.path("ub", "M246 94H300", "mint", line=3, o=0)
    w.text("na", 88, 222, "adds first", 14, "amber")
    w.text("nb", 252, 222, "multiplies first", 14, "mint", o=0)
    w.frame("The basic calculator works out each step as you press the keys. 2 + 3 = 5 comes first, then × 4. It says 20.")
    w.frame("The phone waits for the whole sum. It does 3 × 4 = 12 first, then adds the 2. It says 14.", show("b0", "b1", "b2", "ub", "nb"))
    w.frame("A written sum has to mean one thing to everyone. The agreed rule: **multiply and divide before you add and subtract**. So 14 is right.",
            {"r": {"text": "multiply before you add"}, "a2": {"o": .3}, "a1": {"o": .3}, "a0": {"o": .3}, "ua": {"o": .3}, "na": {"o": .3}},
            ask="Why that way round?", more="Multiplying is repeated adding: 3 × 4 is one chunk, 4 + 4 + 4. The rule keeps each chunk together. It also matches how we talk: “two, plus three fours”.")

    q1 = inp("first", "What is **{=a} + {=b} × {=c}**?", "=a+b*c", "Multiply first: {=b} × {=c} = {=b*c}. Then add {=a}: {=a+b*c}.", vars={"a": [4, 5, 10], "b": [2, 3], "c": [3, 4]},
             mistakes=[{"answer": "=(a+b)*c", "feedback": "That adds first. Multiply {=b} × {=c} first, then add the {=a}."}])
    q2 = inp("div", "What is **20 − 12 ÷ 4**?", 17, "Divide first: 12 ÷ 4 = 3. Then 20 − 3 = 17.", mistakes=[{"answer": 2, "feedback": "That subtracts first. Do 12 ÷ 4 first."}])

    b = Scene("brackets", "Brackets go first", "A sum with brackets: 2 plus 3 in brackets, times 4, is 20.")
    for i, (t_, sz) in enumerate([("(2 + 3) × 4", 26), ("= 5 × 4", 22), ("= 20", 24)]):
        b.text("a%d" % i, 170, 82 + i * 50, t_, sz)
    for i, (t_, sz) in enumerate([("3 × (4 + 2)", 26), ("= 3 × 6", 22), ("= 18 dollars", 24)]):
        b.text("b%d" % i, 170, 82 + i * 50, t_, sz, o=0)
    b.frame("What if you really do want the adding done first? Put it in **brackets**, also called parentheses. Whatever is in brackets always goes first.")
    b.frame("Three friends each order a \\$4 coffee and a \\$2 muffin. The total is 3 × (4 + 2) = 3 × 6 = **\\$18**.", mg(hide("a0", "a1", "a2"), show("b0", "b1", "b2")))

    q3 = inp("br", "What is **(8 − 3) × 2**?", 10, "Brackets first: 8 − 3 = 5. Then 5 × 2 = 10.", mistakes=[{"answer": 2, "feedback": "That's 8 − 3 × 2 without the brackets. The brackets say subtract first."}])
    q4 = choice("tickets", "Tickets cost \\$10 each, plus a \\$2 fee **on every ticket**. Which sum gives the cost of 4 tickets?", ["4 × (10 + 2)", "4 × 10 + 2", "4 + 10 × 2"],
                "Each ticket really costs 10 + 2. The brackets keep that together before multiplying by 4.",
                ["That charges the \\$2 fee only once.", "That multiplies the price by the fee."], review=False)

    l = Scene("ladder", "The whole order", "A sum worked left to right, then the full order of operations as four steps.")
    for i, (t_, sz) in enumerate([("10 − 4 + 2", 26), ("= 6 + 2", 22), ("= 8", 24)]):
        l.text("a%d" % i, 170, 82 + i * 50, t_, sz)
    for i, t_ in enumerate(["1 · brackets", "2 · powers, like 3²", "3 · × and ÷, left to right", "4 · + and −, left to right"]):
        l.rect("c%d" % i, 40, 26 + i * 54, 260, 42, "slate", r=10, o=0, line=2.5)
        l.text("t%d" % i, 58, 53 + i * 54, t_, 17, anchor="start", o=0)
    l.frame("Adding and subtracting have the same rank, so do them **left to right**: 10 − 4 + 2 is 6 + 2 = **8**. Multiplying and dividing work the same way.")
    l.frame("Here's the whole order, top to bottom. Powers are the next lesson: 3² means 3 × 3. Many people remember the order as **PEMDAS**.",
            mg(hide("a0", "a1", "a2"), show(*["c%d" % i for i in range(4)], *["t%d" % i for i in range(4)])),
            ask="What does PEMDAS stand for?", more="Parentheses, Exponents, Multiply and Divide, Add and Subtract. Multiply and divide share a rank, and so do add and subtract. Within a rank, go left to right.")

    q5 = inp("lr", "What is **12 − 5 + 3**?", 10, "Left to right: 12 − 5 = 7, then 7 + 3 = 10.", mistakes=[{"answer": 4, "feedback": "That adds first. With only + and −, work from left to right."}])
    q6 = order("steps", "Put the steps for **2 + (6 − 1) × 3** in the order you'd do them.", ["Brackets: 6 − 1 = 5", "Multiply: 5 × 3 = 15", "Add: 2 + 15 = 17"],
               "Brackets, then multiplying, then adding.")
    rule = cloze("rule", "Work out {{brackets}} first. Then multiply and divide, then {{add}} and subtract. Operations of the same rank go from {{left}} to right.",
                 ["right", "last"], "Brackets, powers, × ÷, + −.")
    back = choice("answer", "So which calculator was right about 2 + 3 × 4?", ["The phone: 14", "The basic calculator: 20", "Both. It depends on the device"],
                  "Multiply first, then add: 2 + 12 = 14. The basic calculator isn't wrong about its own steps: it just answers each key press as it comes.",
                  ["It added 2 + 3 before it ever saw the × 4.", "A written sum has one agreed meaning. That's the point of the rule."], label="Back to the calculators", review=False)
    pool = [
        inp("p1", "What is **6 + 4 ÷ 2**?", 8, "Divide first: 4 ÷ 2 = 2. Then 6 + 2 = 8.", pool=True, review=False, mistakes=[{"answer": 5, "feedback": "That adds first. Do 4 ÷ 2 first."}]),
        inp("p2", "What is **(6 + 4) ÷ 2**?", 5, "Brackets first: 10. Then 10 ÷ 2 = 5.", pool=True, review=False),
        choice("p3", "What is **8 ÷ 2 × 4**?", ["16", "1", "4"], "Same rank, so left to right: 8 ÷ 2 = 4, then 4 × 4 = 16.",
               ["That does 2 × 4 first. Multiply and divide have the same rank, so go left to right.", "Don't stop after 8 ÷ 2. There's still × 4."], pool=True, review=False),
        inp("p4", "You buy 2 shirts at \\$15 each and use one \\$5 coupon. What is **2 × 15 − 5**?", 25, "30 − 5 = 25.", unit="dollars", pool=True, review=False),
        tf("p5", "3 + 2 × 5 and (3 + 2) × 5 give the same answer.", False, "The first is 3 + 10 = 13. The second is 5 × 5 = 25.", pool=True, review=False),
        inp("p6", "What is **10 − 2 × 3 + 1**?", 5, "Multiply first: 2 × 3 = 6. Then left to right: 10 − 6 + 1 = 5.", pool=True, review=False,
            mistakes=[{"answer": 25, "feedback": "Do 2 × 3 before any adding or subtracting."}, {"answer": 3, "feedback": "After the multiplying, go left to right: 10 − 6 is 4, then + 1."}]),
        choice("p7", "Which of these equals 20?", ["(1 + 4) × 4", "1 + 4 × 4", "1 × 4 + 4"], "5 × 4 = 20.", ["That's 1 + 16 = 17.", "That's 4 + 4 = 8."], pool=True, review=False),
    ]
    C.lesson("calculators", "Why two calculators disagree", 8, "🧮",
             "After this you can work out a sum in the agreed order, and use brackets to change that order.",
             [p, w, q1, q2, b, q3, q4, l, q5, q6, rule, back] + pool,
             cards=[("order-ops", "In 2 + 3 × 4, which operation do you do first?", "The **multiplication**: 3 × 4 = 12, then 2 + 12 = 14."),
                    ("brackets", "What do brackets (parentheses) do in a sum?", "They say **do this part first**: (2 + 3) × 4 = 20.")])


# ------------------------------------------------------------------ 2. folding paper
def folding(C):
    def layers(n, top=150):
        return "".join(rr(86, top - (n - 1) * 5 + i * 10, 168, 7, 3) for i in range(n))

    p = Scene("paper", "Fold it in half", "A sheet of paper folded into 2 layers, then 4.")
    p.path("L2", layers(2), "white")
    p.path("L4", layers(4), "white", o=0)
    p.text("r", 170, 70, "1 fold: 2 layers", 20)
    p.frame("Take a sheet of paper and fold it in half. Now there are **2** layers.")
    p.frame("Fold again: **4** layers. Every fold doubles the count. If you could keep going for 10 folds, how thick would the stack be?",
            {"L2": {"o": 0}, "L4": {"o": 1}, "r": {"text": "2 folds: 4 layers"}})

    t = Scene("layers", "Count the layers", "A table of folds and layers: 2, 4, 8, 16, 32.")
    ids = t.eqlines("l", 150, 56, [("1 fold", "2 layers"), ("2 folds", "4 layers"), ("3 folds", "8 layers"), ("4 folds", "16 layers"), ("5 folds", "32 layers")], size=20, gap=38, shown=3, sign="→")
    t.frame("Every fold multiplies the layers by 2.")
    t.frame("After 5 folds there are 2 × 2 × 2 × 2 × 2 = **32** layers. Writing out all those 2s gets old fast.", show(ids[3], ids[4]))

    n = Scene("notation", "A shorthand for repeated multiplying", "A large 2 with a small raised 5, labeled base and exponent.")
    n.text("b", 140, 144, "2", 84)
    n.text("e", 190, 86, "5", 38, "amber")
    n.text("lb", 140, 198, "base", 15, o=0)
    n.text("le", 262, 82, "exponent", 15, "amber", o=0)
    n.path("ar", "M224 78H206", "amber", line=2.5, o=0)
    n.text("r", 170, 236, "= 2 × 2 × 2 × 2 × 2 = 32", 18)
    n.frame("So there's a shorthand. " + P(2, 5) + " means five 2s multiplied together. Say “2 to the power of 5”, or “2 to the fifth”.")
    n.frame("The big number is the **base**: what you multiply. The small raised one is the **exponent**: how many of them. It is **not** 2 × 5.", show("lb", "le", "ar"))

    q1 = inp("cube", "What is " + P(2, 3) + "?", 8, "Three 2s multiplied: 2 × 2 × 2 = 8.", mistakes=[{"answer": 6, "feedback": "That's 2 × 3. The exponent says to multiply three 2s together."}])
    q2 = inp("ten2", "What is " + P(10, 2) + "?", 100, "Two 10s multiplied: 10 × 10 = 100.", mistakes=[{"answer": 20, "feedback": "That's 10 × 2. Multiply two 10s together."}], review=False)
    q3 = choice("read", "What does " + P(3, 4) + " mean?", ["3 × 3 × 3 × 3", "3 × 4", "4 × 4 × 4"], "The base, 3, is multiplied. The exponent, 4, says how many 3s.",
                ["An exponent isn't an ordinary times.", "That's " + P(4, 3) + ": the base and exponent are swapped."])

    k = Scene("thousand", "Ten folds", "The doubling list carried on from 32 up to 1,024.")
    ids = k.eqlines("l", 150, 44, [("2^5", "32"), ("2^6", "64"), ("2^7", "128"), ("2^8", "256"), ("2^9", "512"), ("2^10", "1,024")], size=20, gap=31, shown=1)
    k.text("r", 170, 240, "", 16, "mint")
    k.frame("Keep doubling from 32: 64, 128, 256, 512…", show(ids[1], ids[2], ids[3], ids[4]))
    k.frame("…and the tenth fold makes **1,024** layers. Worth remembering: " + P(2, 10) + " is about a **thousand**.", mg(show(ids[5]), {"r": {"text": "ten doublings ≈ × 1,000"}}))
    k.frame("A pack of 500 sheets of printer paper is about 2 inches thick. So a thousand layers is about **4 inches**.", {"r": {"text": "1,024 layers ≈ 4 inches"}})

    q4 = inp("eleven", P(2, 10) + " is 1,024. What is " + P(2, 11) + "?", 2048, "One more doubling: 2 × 1,024 = 2,048.", mistakes=[{"answer": 1026, "feedback": "The next power doubles it. It doesn't add 2."}])
    q5 = choice("twenty", "Ten folds give about a thousand layers. About how many would **20 folds** give?", ["About a million", "About two thousand", "About twenty thousand"],
                "Ten more folds multiply by about a thousand again: 1,000 × 1,000.",
                ["That's one more fold, not ten more.", "Each fold doubles everything. Ten of them multiply by about a thousand."])

    a = Scene("add-exp", "Folds add up", "2 cubed times 2 squared, written out as five 2s: 2 to the fifth.")
    a.rich("a0", 170, 70, "2^3 × 2^2", 28)
    a.text("a1", 170, 128, "= (2 × 2 × 2) × (2 × 2)", 20, o=0)
    a2 = a.rich("a2", 170, 184, "= 2^5", 28, "mint", o=0)
    a.frame("Three folds, then two more folds, is five folds in all. In symbols: " + P(2, 3) + " × " + P(2, 2) + ".")
    a.frame("Write it out and count the 2s: three of them, then two more. So " + P(2, 3) + " × " + P(2, 2) + " = " + P(2, 5) + ". To multiply powers of the same base, **add** the exponents.", show("a1", a2),
            ask="What is 2 to the power 0?", more="Go down the list: 8, 4, 2. Each step back **halves** the number. One more step back from " + P(2, 1) + " = 2 gives " + P(2, 0) + " = 1. No folds, one layer.")

    q6 = inp("addexp", P(2, 4) + " × " + P(2, 3) + " = 2 to what power?", 7, "Four 2s times three 2s is seven 2s: 4 + 3 = 7.", mistakes=[{"answer": 12, "feedback": "Add the exponents. Don't multiply them."}])
    rule = cloze("rule", "In " + P(2, 5) + ", the 2 is the {{base}} and the 5 is the {{exponent}}. It means five 2s {{multiplied}} together.",
                 ["added", "root"], "A power is repeated multiplying.")
    back = choice("answer", "A sheet of paper folded 10 times. About how thick is the stack?", ["About 4 inches: over a thousand layers", "About a tenth of an inch: 20 layers", "About half an inch: 100 layers"],
                  P(2, 10) + " = 1,024 layers, and a thousand sheets are about 4 inches. In real life the paper gets too stiff to fold after 7 or 8 folds.",
                  ["Folding doesn't add 2 layers each time. It doubles them.", "That's 10 × 10. Ten doublings is " + P(2, 10) + "."], label="Back to the paper", review=False)
    pool = [
        inp("p1", "What is " + P(5, 2) + "?", 25, "5 × 5 = 25.", pool=True, review=False, mistakes=[{"answer": 10, "feedback": "That's 5 × 2. Multiply two 5s."}]),
        inp("p2", "What is " + P(3, 3) + "?", 27, "3 × 3 × 3: 9, then 27.", pool=True, review=False, mistakes=[{"answer": 9, "feedback": "That's 3 × 3. There's one more 3 to multiply by."}]),
        choice("p3", "Bacteria in a dish double every hour. Starting from 1, how many are there after **6 hours**?", ["64", "12", "36"], P(2, 6) + ": 2, 4, 8, 16, 32, 64.",
               ["That's 6 × 2. Doubling six times is " + P(2, 6) + ".", "That's " + P(6, 2) + ". The base is 2, because each hour doubles."], pool=True, review=False),
        tf("p4", P(4, 2) + " and " + P(2, 4) + " are equal.", True, "4 × 4 = 16, and 2 × 2 × 2 × 2 = 16. That's a coincidence: swapping the base and exponent usually changes the answer.", pool=True, review=False),
        inp("p5", "What is " + P(10, 3) + "?", 1000, "10 × 10 × 10 = 1,000.", pool=True, review=False),
        inp("p6", P(2, 5) + " × " + P(2, 5) + " = 2 to what power?", 10, "5 + 5 = 10. And 32 × 32 is indeed 1,024.", pool=True, review=False),
        choice("p7", "Which is bigger: " + P(2, 10) + " or " + P(10, 2) + "?", [P(2, 10), P(10, 2), "They're equal"], P(2, 10) + " is 1,024. " + P(10, 2) + " is 100.",
               ["Ten 2s multiplied come to much more than two 10s.", "1,024 against 100."], pool=True, review=False),
    ]
    C.lesson("folding", "How thick is paper folded 10 times?", 9, "📄",
             "After this you can read and work out a power, and say why doubling grows so fast.",
             [p, t, n, q1, q2, q3, k, q4, q5, a, q6, rule, back] + pool,
             cards=[("exponent", "What does 2⁵ mean?", "Five 2s **multiplied**: 2 × 2 × 2 × 2 × 2 = 32. It is not 2 × 5."),
                    ("two-ten", "Roughly how big is 2¹⁰?", "About a **thousand** (exactly 1,024). Ten doublings multiply by about 1,000.")])


# ------------------------------------------------------------------ 3. pizza sizes
def pizza_size(C):
    p = Scene("menu", "Two sizes on the menu", "A small 8 inch pizza for 8 dollars beside a large 16 inch pizza for 20 dollars.")
    p.ball("s", 84, 142, 30, "sand")
    p.ball("b", 232, 124, 60, "sand")
    p.text("sl", 84, 198, "8 inch · $8", 15)
    p.text("bl", 232, 212, "16 inch · $20", 15)
    p.text("r", 170, 36, "Which is the better deal?", 18)
    p.frame("A pizzeria sells an **8-inch** pizza for \\$8 and a **16-inch** pizza for \\$20.")
    p.frame("The big one is twice as wide but costs more than twice as much. A bad deal? That depends on how much **pizza** you get, and it isn't twice as much.")

    s = Scene("squares", "Count the squares", "A square 2 wide holding 4 small squares, and a square 4 wide holding 16.")
    s.path("a", "".join(cells(40, 100, 60, 60, 2, 2)), "mint")
    s.path("b", "".join(cells(170, 40, 124, 124, 4, 4)), "mint", o=0)
    s.text("al", 70, 184, "2 wide", 15)
    s.text("an", 70, 206, "2 × 2 = 4", 17, "mint")
    s.text("bl", 232, 188, "4 wide", 15, o=0)
    s.text("bn", 232, 210, "4 × 4 = 16", 17, "mint", o=0)
    s.text("r", 170, 242, "", 15, "amber")
    s.frame("Start with squares, because they're easy to count. A square 2 wide holds 2 × 2 = **4** small squares.")
    s.frame("Double the width to 4 and it holds 4 × 4 = **16**. Twice as wide, but **four times** the area, because it doubled in both directions.", show("b", "bl", "bn"))
    s.frame("Multiplying a number by itself is called **squaring**. 4 × 4 is written " + P(4, 2) + " and read “4 squared”. Now you know where the name comes from.", {"r": {"text": "4² = 16: “4 squared”"}})

    q1 = inp("sq", "What is " + P("{=n}", 2) + "?", "=n*n", "{=n} × {=n} = {=n*n}.", vars={"n": [5, 6, 7, 9]}, mistakes=[{"answer": "=2*n", "feedback": "That's {=n} × 2. Squaring is {=n} × {=n}."}])
    q2 = choice("triple", "You make a square **three times** as wide. Its area becomes…", ["9 times as big", "3 times as big", "6 times as big"],
                "Three times as wide and three times as tall: 3 × 3 = 9.", ["It grows in both directions, not just one.", "That's 3 + 3. The two directions multiply: 3 × 3."])

    c = Scene("circles", "It works for circles too", "One large pizza beside four small ones: the same amount of pizza.")
    c.ball("big", 84, 118, 58, "sand")
    for i, (x, y) in enumerate([(212, 89), (274, 89), (212, 151), (274, 151)]):
        c.ball("s%d" % i, x, y, 29, "sand", o=(None if i == 0 else 0))
    c.text("eq", 160, 128, "", 28)
    c.text("la", 84, 206, "one 16-inch", 15)
    c.text("lb", 243, 206, "one 8-inch", 15)
    c.frame("It works for any shape, circles included. A pizza twice as wide is twice as far across **and** twice as far from top to bottom.")
    c.frame("So the 16-inch has 2 × 2 = **4 times** the pizza of the 8-inch. Four small ones would cost \\$32. The big one is \\$20.",
            mg(show("s1", "s2", "s3"), {"eq": {"text": "="}, "lb": {"text": "four 8-inch"}}))

    q3 = inp("tv", "A **30-inch** TV and a **60-inch** TV have the same shape. How many times the screen area does the bigger one have?", 4,
             "Twice as wide and twice as tall: 2 × 2 = 4.", unit="times", mistakes=[{"answer": 2, "feedback": "It's twice as wide, but also twice as tall."}])
    q4 = choice("price", "A 10-inch pizza is \\$10 and a 20-inch pizza is \\$30. Which gives more pizza for each dollar?",
                ["The 20-inch: 4 times the pizza for 3 times the price", "The 10-inch: the big one costs three times as much", "They're the same value"],
                "Twice the width is four times the pizza, and it only costs three times as much.",
                ["Three times the price, but four times the food.", "Four times the pizza for three times the money is the better value."], review=False)

    r = Scene("roots", "Now run it backward", "A square patio of 49 small squares, 7 along each side.")
    r.path("g", "".join(cells(94, 30, 152, 152, 7, 7, gap=2, r=3)), "sky")
    r.text("sd", 258, 112, "? feet", 17, anchor="start")
    r.text("ar", 170, 208, "49 square feet", 16)
    r.text("r", 170, 240, "", 18, "mint")
    r.frame("A square patio has an area of **49 square feet**. How long is each side?")
    r.frame("You need the number that, squared, makes 49. That's 7, because 7 × 7 = 49. It's called the **square root**, written √49 = 7.", {"sd": {"text": "7 feet"}, "r": {"text": "√49 = 7"}})
    r.frame("Not every number has a neat root. √50 is a little more than 7, since " + P(7, 2) + " = 49. Guessing between two neat squares is usually close enough.", {"r": {"text": "√50 is a bit more than 7"}})

    q5 = inp("root", "What is **√{=n*n}**?", "=n", "{=n} × {=n} = {=n*n}, so the square root is {=n}.", vars={"n": [5, 8, 9, 10]},
             mistakes=[{"answer": "=n*n/2", "feedback": "Halving isn't taking a root. Which number times itself makes {=n*n}?"}])
    q6 = choice("between", "√30 is between which two whole numbers?", ["5 and 6", "14 and 16", "6 and 7"], P(5, 2) + " = 25 and " + P(6, 2) + " = 36, and 30 sits between them.",
                ["That's 30 ÷ 2. A square root asks which number, squared, gives 30.", P(6, 2) + " is 36 and " + P(7, 2) + " is 49, both already more than 30."])
    rule = cloze("rule", "Squaring a number means multiplying it by {{itself}}. Make a shape twice as wide and its area becomes {{four}} times as big. A square root {{undoes}} squaring.",
                 ["two", "doubles"], "Area grows with the square of the width.")
    back = choice("answer", "An 8-inch pizza for \\$8, or a 16-inch pizza for \\$20. Which is the better deal?",
                  ["The 16-inch: 4 times the pizza for 2.5 times the price", "The 8-inch: the big one costs more than double", "They're the same value"],
                  "Twice the width is four times the pizza. Four small ones would cost \\$32.",
                  ["More than double the price, but four times the pizza.", "\\$20 against \\$32 for the same amount of pizza."], label="Back to the menu", review=False)
    pool = [
        inp("p1", "What is " + P(12, 2) + "?", 144, "12 × 12 = 144. A dozen dozen.", pool=True, review=False),
        inp("p2", "What is **√81**?", 9, "9 × 9 = 81.", pool=True, review=False),
        choice("p3", "A square garden 10 feet on a side is enlarged to 20 feet on a side. The fence around it doubles. Its area…", ["becomes 4 times as big", "doubles too", "becomes 8 times as big"],
               "100 square feet becomes 400.", ["The fence is a length. Area grows with the square.", "Two directions, each doubled: 2 × 2."], pool=True, review=False),
        tf("p4", "√100 = 50", False, "A square root isn't a half. √100 = 10, because 10 × 10 = 100.", pool=True, review=False),
        inp("p5", "A square has an area of **36 square inches**. How long is each side?", 6, "6 × 6 = 36.", unit="inches", pool=True, review=False),
        choice("p6", "Which is the best estimate of √10?", ["A little more than 3", "Exactly 5", "A little less than 3"], P(3, 2) + " = 9, just under 10.",
               ["That's 10 ÷ 2.", P(3, 2) + " is 9, which is less than 10, so the root is a bit above 3."], pool=True, review=False),
        inp("p7", "A photo print **4 inches** wide uses \\$1 of ink. A print of the same shape **8 inches** wide uses about how many dollars of ink?", 4,
            "Twice as wide and twice as tall: 4 times the area, so 4 times the ink.", unit="dollars", pool=True, review=False),
    ]
    C.lesson("pizza-size", "Is a 16-inch pizza twice an 8-inch?", 9, "🍕",
             "After this you can square a number, find a square root, and say what happens to an area when you double a width.",
             [p, s, q1, q2, c, q3, q4, r, q5, q6, rule, back] + pool,
             cards=[("squared", "What happens to the area of a shape when you make it twice as wide, keeping its shape?", "It becomes **4 times** as big. It doubles in two directions: 2 × 2."),
                    ("square-root", "What is a square root?", "The number that, **multiplied by itself**, gives the original. √49 = 7 because 7 × 7 = 49.")])


# ------------------------------------------------------------------ 4. sunlight
def sunlight(C):
    p = Scene("sun", "Eight light-minutes away", "The Sun and the Earth, with light travelling between them.")
    p.ball("sun", 60, 124, 44, "amber")
    p.ball("earth", 300, 124, 11, "sky")
    p.add("ray", "flow", x=112, y=124, to=[170, 0], color="amber", dot=True, count=4, size=4)
    p.text("d", 198, 92, "93,000,000 miles", 16)
    p.text("v", 198, 168, "light: 186,000 miles a second", 14)
    p.frame("The Sun is about **93,000,000 miles** away. Light travels about **186,000 miles every second**.")
    p.frame("So how old is the sunlight on your face right now? Dividing those two means juggling a lot of zeros. There's a neater way.")

    t = Scene("tens", "Powers of ten", "A table of powers of ten from ten up to a billion.")
    rows = [("10^1", "10"), ("10^2", "100"), ("10^3", "1,000"), ("10^6", "1,000,000"), ("10^9", "1,000,000,000")]
    ids = t.eqlines("l", 84, 56, rows, size=19, gap=38, shown=3)
    for i, w_ in enumerate(["ten", "hundred", "thousand", "million", "billion"]):
        t.text("n%d" % i, 316, 56 + i * 38, w_, 14, "mint", anchor="end", o=(None if i < 3 else 0))
    t.frame("Powers of ten are the easy ones. The exponent counts the **zeros**: " + P(10, 3) + " is a 1 with three zeros, one thousand.")
    t.frame("A **million** is " + P(10, 6) + " and a **billion** is " + P(10, 9) + ". Each step from thousand to million to billion is three more zeros.", show(ids[3], ids[4], "n3", "n4"))

    q1 = inp("million", "A million is 10 to what power?", 6, "1,000,000 has six zeros.", mistakes=[{"answer": 7, "feedback": "Count only the zeros: there are six."}])
    q2 = choice("ten4", "Which is " + P(10, 4) + "?", ["10,000", "40", "1,000"], "A 1 with four zeros.", ["That's 10 × 4. A power is repeated multiplying.", "That has three zeros: it's " + P(10, 3) + "."], review=False)

    s = Scene("sci", "A small number times a power of ten", "93 million rewritten as 9.3 times 10 to the seventh.")
    s.text("a", 170, 72, "93,000,000", 30)
    s.text("b", 170, 130, "= 9.3 × 10,000,000", 21)
    sc_ = s.rich("c", 170, 188, "= 9.3 × 10^7", 28, "mint", o=0)
    s.frame("Scientists write a big number as a small number **times a power of ten**. 93,000,000 is 9.3 × 10,000,000.")
    s.frame("And 10,000,000 is " + P(10, 7) + ". So the Sun is **9.3 × " + P(10, 7) + "** miles away. The shortcut: count how many places the decimal point slides left. Here, 7.", show(sc_),
            ask="What is this way of writing called?", more="**Scientific notation**: one digit in front of the decimal point, times a power of ten. Calculators often show it as 9.3E7.")

    q3 = choice("sci-q", "Light travels 186,000 miles a second. Which is that in scientific notation?", ["1.86 × " + P(10, 5), "1.86 × " + P(10, 3), "186 × " + P(10, 5)],
                "The decimal point slides 5 places left to sit after the 1.", ["Count again: from the end of 186,000 to just after the 1 is five places.", "186 × 100,000 would be 18,600,000."])
    q4 = inp("expand", "Write **3 × " + P(10, 4) + "** as an ordinary number.", 30000, "3 × 10,000 = 30,000.", mistakes=[{"answer": 3000, "feedback": "That's 3 × " + P(10, 3) + ". Four zeros this time."}])

    m = Scene("mult", "Multiplying and dividing", "Two sums with powers of ten: adding exponents to multiply and subtracting them to divide.")
    m.rich("a0", 170, 62, "10^2 × 10^3 = 10^5", 26)
    m.text("a1", 170, 96, "100 × 1,000 = 100,000", 15)
    mb = m.rich("b0", 170, 170, "10^6 ÷ 10^3 = 10^3", 26, o=0)
    m.text("b1", 170, 204, "1,000,000 ÷ 1,000 = 1,000", 15, o=0)
    m.frame("To **multiply** powers of ten, **add** the exponents: " + P(10, 2) + " × " + P(10, 3) + " = " + P(10, 5) + ". A hundred thousands make a hundred thousand.")
    m.frame("To **divide**, **subtract** them: " + P(10, 6) + " ÷ " + P(10, 3) + " = " + P(10, 3) + ". Split a million into thousands and you get a thousand of them.", show(mb, "b1"))

    q5 = inp("mult-q", P(10, 4) + " × " + P(10, 2) + " = 10 to what power?", 6, "4 + 2 = 6. Ten thousand hundreds make a million.", mistakes=[{"answer": 8, "feedback": "Add the exponents. Don't multiply them."}])
    q6 = inp("div-q", P(10, 9) + " ÷ " + P(10, 6) + " = 10 to what power?", 3, "9 − 6 = 3. A billion divided by a million is a thousand.")
    q7 = order("light", "The Sun is 93 million miles away and light covers 186 thousand miles a second. Put the steps in order.",
               ["Write both with powers of ten: 93 × " + P(10, 6) + " and 186 × " + P(10, 3), "Divide the front numbers: 93 ÷ 186 = 0.5", "Subtract the exponents: " + P(10, 6) + " ÷ " + P(10, 3) + " = " + P(10, 3), "Multiply: 0.5 × 1,000 = 500 seconds"],
               "93 is half of 186, and a million divided by a thousand is a thousand. Half of a thousand seconds is 500.", review=False)
    rule = cloze("rule", "In a power of ten, the exponent counts the {{zeros}}. To multiply powers of ten, {{add}} the exponents. To divide, {{subtract}} them.",
                 ["digits", "multiply"], "Big numbers become small sums with exponents.")
    back = choice("answer", "Sunlight has to cross 93,000,000 miles at 186,000 miles a second. How old is it when it reaches you?",
                  ["About 8 minutes: 500 seconds", "About 8 seconds", "No time at all: light arrives instantly"],
                  "0.5 × " + P(10, 3) + " = 500 seconds, a little over 8 minutes. You see the Sun as it was 8 minutes ago.",
                  ["It's 500 seconds. At 60 seconds a minute, that's just over 8 minutes.", "Light is fast, but 93 million miles is a long way even for light."], label="Back to the sunlight", review=False)
    pool = [
        inp("p1", P(10, 3) + " × " + P(10, 3) + " = 10 to what power?", 6, "3 + 3 = 6. A thousand thousands is a million.", pool=True, review=False),
        choice("p2", "Which is 5,000,000 in scientific notation?", ["5 × " + P(10, 6), "5 × " + P(10, 5), "50 × " + P(10, 6)], "Five million: six zeros.",
               ["That's 500,000.", "That's 50 million."], pool=True, review=False),
        inp("p3", "Write **2 × " + P(10, 3) + "** as an ordinary number.", 2000, "2 × 1,000.", pool=True, review=False),
        choice("p4", "The Moon is about 240,000 miles away, and light covers 186,000 miles a second. Moonlight reaches you in…", ["a little over 1 second", "about 8 minutes", "a little over 1 minute"],
               "240,000 ÷ 186,000 is a bit more than 1.", ["That's sunlight. The Moon is far closer.", "Both numbers are hundreds of thousands, so the answer is near 1 second."], pool=True, review=False),
        tf("p5", P(10, 6) + " ÷ " + P(10, 2) + " = " + P(10, 3), False, "Subtract the exponents: 6 − 2 = 4. A million divided by a hundred is ten thousand.", pool=True, review=False),
        inp("p6", "A billion divided by a thousand is 10 to what power?", 6, P(10, 9) + " ÷ " + P(10, 3) + " = " + P(10, 6) + ": a million.", pool=True, review=False),
        choice("p7", "Which is bigger: 9 × " + P(10, 4) + " or 2 × " + P(10, 5) + "?", ["2 × " + P(10, 5), "9 × " + P(10, 4), "They're equal"],
               "200,000 against 90,000. The exponent matters more than the number in front.", ["9 is bigger than 2, but the power of ten is one lower.", "One is 90,000 and the other 200,000."], pool=True, review=False),
    ]
    C.lesson("sunlight", "How old is the sunlight on your face?", 9, "☀️",
             "After this you can write big numbers with powers of ten, and multiply or divide them by adding or subtracting exponents.",
             [p, t, q1, q2, s, q3, q4, m, q5, q6, q7, rule, back] + pool,
             cards=[("sci-notation", "How do you write 93,000,000 in scientific notation?", "**9.3 × 10⁷**: slide the decimal point 7 places, so one digit is in front."),
                    ("powers-of-ten", "How do you multiply two powers of ten?", "**Add** the exponents: 10² × 10³ = 10⁵. To divide, subtract them.")])


# ------------------------------------------------------------------ 5. very small numbers
def tiny(C):
    p = Scene("hair", "A hair and a virus", "A large circle for a hair seen end-on and a tiny dot for a virus. Not to scale.")
    p.ball("h", 118, 122, 78, "sand")
    p.ball("v", 262, 122, 4, "lav")
    p.text("hl", 118, 226, "a hair: 0.1 mm across", 14)
    p.text("vl", 262, 150, "a virus:", 14)
    p.text("vl2", 262, 170, "0.0001 mm", 14)
    p.text("nt", 262, 60, "not to scale", 12, "slate")
    p.frame("A human hair is about **0.1 millimeters** across. A flu virus is about **0.0001 millimeters** across.")
    p.frame("How many viruses could line up across one hair? You need a way to handle numbers this small without losing count of the zeros.")

    d = Scene("down", "Keep going down", "Powers of ten from 100 down to one thousandth. Each step divides by ten.")
    rows = [("10^2", "100"), ("10^1", "10"), ("10^0", "1"), ("10^-1", "0.1"), ("10^-2", "0.01"), ("10^-3", "0.001")]
    ids = d.eqlines("l", 132, 44, rows, size=20, gap=33, shown=2)
    d.text("s1", 270, 60, "÷ 10", 15, "mint")
    d.text("s2", 270, 80, "each step", 14, "mint")
    d.frame("Walk down the powers of ten. Each step **divides by 10**: 100, then 10.")
    d.frame("One more step: 10 ÷ 10 = 1. So " + P(10, 0) + " **= 1**. The exponent went from 1 to 0, and the pattern didn't break.", show(ids[2]))
    d.frame("Keep dividing. A tenth is " + P(10, -1) + ", a hundredth is " + P(10, -2) + ". A **negative exponent** doesn't make a negative number. It makes a small one.", show(ids[3], ids[4], ids[5]))

    q1 = choice("hundredth", "Which is " + P(10, -2) + "?", ["0.01", "−100", "−20"], "Two steps below 1: a hundredth.",
                ["A negative exponent means divide. The number stays positive, just small.", "That's 10 × (−2). A power isn't an ordinary times."])
    q2 = inp("zero", "What is " + P(10, 0) + "?", 1, "Follow the pattern down: 100, 10, then 1.", mistakes=[{"answer": 0, "feedback": "The exponent is 0, but the number isn't. One step below 10 is 10 ÷ 10 = 1."}, {"answer": 10, "feedback": "That's " + P(10, 1) + ". One more step down divides by 10 again."}])

    s = Scene("places", "Count the places", "Decimals from one tenth to one ten-thousandth, each beside its power of ten.")
    rows = [("0.1", "10^-1"), ("0.01", "10^-2"), ("0.001", "10^-3"), ("0.0001", "10^-4")]
    ids = s.eqlines("l", 140, 62, rows, size=21, gap=42, shown=4)
    s.text("h", 234, 62, "the hair", 14, "amber", anchor="start", o=0)
    s.text("v", 234, 188, "the virus", 14, "amber", anchor="start", o=0)
    s.frame("The exponent tells you which decimal place the 1 sits in. 0.0001 has its 1 in the **fourth** place, so it is " + P(10, -4) + ".")
    s.frame("The hair is " + P(10, -1) + " mm across. The virus is " + P(10, -4) + " mm. Two awkward decimals have turned into −1 and −4.", show("h", "v"))

    q3 = inp("write", "0.001 is 10 to what power? Include the minus sign.", -3, "The 1 is in the third decimal place: " + P(10, -3) + ".", mistakes=[{"answer": 3, "feedback": "It's a small number, so the exponent is negative: −3."}, {"answer": -2, "feedback": "Count the places after the point up to the 1: there are three."}])
    q4 = choice("sci-small", "Which is 0.0005 in scientific notation?", ["5 × " + P(10, -4), "5 × " + P(10, -3), "5 × " + P(10, 4)], "The 5 is in the fourth decimal place.",
                ["That's 0.005.", "That's 50,000. A small number needs a negative exponent."])

    v = Scene("divide", "How many fit?", "Ten to the minus 1 divided by ten to the minus 4, worked out as ten cubed.")
    v.rich("a0", 170, 66, "10^-1 ÷ 10^-4", 28)
    v.text("a1", 170, 124, "exponent: −1 − (−4) = 3", 20, o=0)
    va = v.rich("a2", 170, 184, "= 10^3 = 1,000", 28, "mint", o=0)
    v.frame("How many viruses fit across the hair? Divide the widths: " + P(10, -1) + " ÷ " + P(10, -4) + ". Dividing powers means **subtracting** the exponents.")
    v.frame("−1 − (−4). Subtracting a negative is adding, so that's −1 + 4 = **3**. The answer is " + P(10, 3) + ": a thousand viruses, side by side.", show("a1", va),
            ask="Does that match the decimals?", more="Yes. 0.0001 × 1,000 = 0.1: slide the decimal point three places to the right.")

    q5 = inp("mult-neg", P(10, -2) + " × " + P(10, 5) + " = 10 to what power?", 3, "−2 + 5 = 3. A hundredth of 100,000 is 1,000.", mistakes=[{"answer": 7, "feedback": "The first exponent is −2, so add −2 and 5."}])
    q6 = inp("div-neg", P(10, 2) + " ÷ " + P(10, -1) + " = 10 to what power?", 3, "2 − (−1) = 3. A thousand tenths fit into 100.", mistakes=[{"answer": 1, "feedback": "Subtracting −1 adds 1: 2 + 1 = 3."}], review=False)
    rule = cloze("rule", "A negative exponent means {{divide}} by ten that many times. " + P(10, -3) + " is a {{thousandth}}: small, but not {{negative}}.",
                 ["multiply", "thousand"], "Below " + P(10, 0) + " = 1, the powers of ten keep shrinking.")
    back = choice("answer", "A hair is " + P(10, -1) + " mm across and a virus is " + P(10, -4) + " mm across. How many viruses fit across the hair?", ["About 1,000", "About 4", "About 100,000"],
                  P(10, -1) + " ÷ " + P(10, -4) + " = " + P(10, 3) + ".", ["4 is one of the exponents. Subtract them: −1 − (−4) = 3, which means " + P(10, 3) + ".", "That would be " + P(10, 5) + ". The exponents subtract to 3."],
                  label="Back to the hair", review=False)
    pool = [
        inp("p1", "Write " + P(10, -1) + " as a decimal.", 0.1, "One step below 1: a tenth.", pool=True, review=False),
        choice("p2", "A red blood cell is about 0.008 mm across. Which is that in scientific notation?", ["8 × " + P(10, -3) + " mm", "8 × " + P(10, -2) + " mm", "8 × " + P(10, 3) + " mm"],
               "The 8 is in the third decimal place.", ["That's 0.08.", "That's 8,000."], pool=True, review=False),
        tf("p3", P(10, -5) + " is a negative number.", False, "It's 0.00001: tiny, but above zero.", pool=True, review=False),
        inp("p4", "What is " + P(10, -3) + " × " + P(10, 3) + ", as an ordinary number?", 1, "−3 + 3 = 0, and " + P(10, 0) + " = 1. A thousandth of a thousand is one.", pool=True, review=False),
        choice("p5", "Which is smaller: " + P(10, -6) + " or " + P(10, -9) + "?", [P(10, -9), P(10, -6), "They're equal"], "A billionth is smaller than a millionth.",
               ["−6 is the bigger exponent, so that's the bigger number.", "They differ by a factor of a thousand."], pool=True, review=False),
        inp("p6", "0.00001 is 10 to what power? Include the minus sign.", -5, "The 1 is in the fifth decimal place.", pool=True, review=False),
        choice("p7", "A bacterium is about " + P(10, -3) + " mm long and a virus about " + P(10, -4) + " mm. How many times longer is the bacterium?", ["10 times", "100 times", "They're the same length"],
               "−3 − (−4) = 1, and " + P(10, 1) + " = 10.", ["The exponents differ by 1, not 2.", "−3 is the bigger exponent, so the bacterium is bigger."], pool=True, review=False),
    ]
    C.lesson("tiny", "How many viruses fit across a hair?", 8, "🦠",
             "After this you can read a negative exponent, and compare very small sizes.",
             [p, d, q1, q2, s, q3, q4, v, q5, q6, rule, back] + pool,
             cards=[("neg-exponent", "What does a negative exponent like 10⁻³ mean?", "Divide by ten **three times**: 0.001, a thousandth. Small, not negative."),
                    ("ten-zero", "What is 10⁰, and why?", "**1.** Each step down the powers of ten divides by 10: 100, 10, then 1.")])


# ------------------------------------------------------------------ 6. mixed review
def powers_mix(C):
    p = Scene("stars", "One night under the stars", "A night sky with a moon over a horizon.")
    p.dots("st", [[f1(30 + (i * 73) % 280), f1(24 + (i * 47) % 130)] for i in range(26)], 26, 2.2, "white")
    p.ball("mo", 262, 64, 18, "white")
    p.path("gr", "M0 212C80 190 170 204 340 186V260H0Z", "slate")
    p.frame("A public night at the observatory: tickets, a telescope, and distances too big to write out.")
    p.frame("Every question uses this unit: the order of operations, powers, squares and powers of ten.")
    qs = [
        inp("tickets", "You buy 3 tickets at \\$12 each and one \\$5 parking pass. What is **3 × 12 + 5**?", 41, "Multiply first: 36. Then add 5.", unit="dollars",
            mistakes=[{"answer": 51, "feedback": "That adds 12 + 5 first. Multiply 3 × 12 first."}]),
        choice("mirror", "One telescope has a mirror 8 inches wide. Another has a mirror 16 inches wide. How much more light does the bigger mirror collect?",
               ["4 times as much", "Twice as much", "8 times as much"], "Light collected goes with the mirror's area. Twice the width is 2 × 2 = 4 times the area.",
               ["It's twice as wide, but area doubles in two directions.", "Two directions, each doubled: 2 × 2."]),
        inp("lawn", "The viewing lawn is a square of **64 square yards**. How long is each side?", 8, "√64 = 8, because 8 × 8 = 64.", unit="yards", review=False),
        choice("star", "The nearest star after the Sun is about 25,000,000,000,000 miles away. Which is that in scientific notation?",
               ["2.5 × " + P(10, 13), "25 × " + P(10, 13), "2.5 × " + P(10, 12)], "The decimal point slides 13 places to sit after the 2.",
               ["That would be ten times too big. Only one digit goes in front of the point.", "Count again: 12 zeros, plus one more place to get past the 5."], review=False),
        inp("clusters", "A star cluster holds about " + P(10, 3) + " stars. The galaxy holds about " + P(10, 11) + ". How many clusters' worth is that? It's 10 to what power?", 8, "11 − 3 = 8.",
            mistakes=[{"answer": 14, "feedback": "You're dividing, so subtract the exponents."}]),
        inp("power-first", "What is **2 × " + P(3, 2) + "**?", 18, "Powers come before multiplying: " + P(3, 2) + " = 9, then 2 × 9 = 18.", mistakes=[{"answer": 36, "feedback": "That does 2 × 3 first. The power goes first: " + P(3, 2) + " = 9."}]),
        choice("wave", "Green light has a wavelength of about 5 × " + P(10, -4) + " mm. Which decimal is that?", ["0.0005 mm", "0.005 mm", "−5,000 mm"],
               "The 5 sits in the fourth decimal place.", ["That's 5 × " + P(10, -3) + ".", "A negative exponent makes a small number, not a negative one."], review=False),
        inp("doublings", "A camera sensor's brightness setting doubles 6 times. By what factor does it go up? That's " + P(2, 6) + ".", 64, "2, 4, 8, 16, 32, 64.", review=False,
            mistakes=[{"answer": 12, "feedback": "That's 2 × 6. Doubling six times is 2 multiplied by itself six times."}]),
    ]
    pool = [
        inp("p1", "What is **4 + 6 × 2**?", 16, "6 × 2 = 12, then 4 + 12.", pool=True, review=False, mistakes=[{"answer": 20, "feedback": "Multiply before you add."}]),
        inp("p2", "What is " + P(2, 4) + "?", 16, "2 × 2 × 2 × 2.", pool=True, review=False, mistakes=[{"answer": 8, "feedback": "That's 2 × 4, or " + P(2, 3) + ". Multiply four 2s."}]),
        inp("p3", "What is **√25**?", 5, "5 × 5 = 25.", pool=True, review=False),
        choice("p4", "Which is 4,000 in scientific notation?", ["4 × " + P(10, 3), "4 × " + P(10, 4), "40 × " + P(10, 3)], "Three zeros.", ["That's 40,000.", "That's 40,000."], pool=True, review=False),
        tf("p5", "A poster twice as wide and twice as tall needs twice the paper.", False, "It needs 2 × 2 = 4 times the paper.", pool=True, review=False),
        inp("p6", P(10, 5) + " ÷ " + P(10, 2) + " = 10 to what power?", 3, "5 − 2 = 3.", pool=True, review=False),
        choice("p7", "Which is " + P(10, -1) + "?", ["0.1", "−10", "−1"], "One step below 1 on the ladder of tens.", ["Negative exponents give small numbers, not negative ones.", "The exponent is −1, but the number is a tenth."], pool=True, review=False),
    ]
    C.lesson("powers-mix", "One night under the stars", 7, "🔭",
             "A mixed review. After this you can use the order of operations, powers, roots and powers of ten together.", [p] + qs + pool)


def build(C):
    C.unit("powers", "Order and powers", "Which step comes first, and how repeated multiplying handles the very big and the very small.")
    for f in (calculators, folding, pizza_size, sunlight, tiny, powers_mix):
        f(C)
