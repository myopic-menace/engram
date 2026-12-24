"""Unit 2 · Percents and ratios."""
from kit import *


def hundred(order=None, x0=84.5, y0=24, d=19):
    """Places for a 10 × 10 grid of dots, row by row unless an order of (col, row) is given."""
    cells_ = order or [(c, r) for r in range(10) for c in range(10)]
    return [[f1(x0 + c * d), f1(y0 + r * d)] for c, r in cells_]


# ------------------------------------------------------------------ 1. the tip
def tip(C):
    p = Scene("bill", "The check arrives", "A restaurant check: dinner 40 dollars, tip 20 percent, amount unknown.")
    p.rect("rc", 82, 36, 176, 188, "sand", r=12)
    p.text("a", 104, 88, "Dinner", 18, "ink", anchor="start")
    p.text("b", 236, 88, "$40.00", 18, "ink", anchor="end")
    p.path("ln", "M102 112H238", "ink", line=1.5)
    p.text("c", 104, 152, "Tip 20%", 18, "ink", anchor="start")
    p.text("d", 236, 152, "?", 22, "ink", anchor="end")
    p.frame("Dinner came to **\\$40** and you want to leave **20%**. No phone, no calculator.")
    p.frame("What does 20% actually mean? And how do you find it in two seconds?")

    h = Scene("hundred", "Out of every hundred", "A hundred dots in a square. Twenty of them are filled.")
    at = hundred()
    h.dots("all", at, 100, 7, "slate", o=.5)
    h.dots("m", at, 20, 7, "mint")
    h.text("r", 170, 238, "20 out of 100", 17)
    h.frame("**Percent** means “out of every hundred”. 20% is 20 out of 100.")
    h.frame("It works on any amount, not just a hundred. 20% of the bill is 20 cents out of **every dollar** on it.", {"r": {"text": "20 cents from every dollar"}})

    q1 = inp("dogs", "A survey says **30%** of people own a dog. Out of **{=100*n}** people, how many is that?", "=30*n",
             "30 for every hundred, and there are {=n} hundreds: {=30*n}.", vars={"n": [2, 3, 5]}, unit="people",
             mistakes=[{"answer": 30, "feedback": "That's out of 100. There are {=n} hundreds here."}])

    t = Scene("ten", "The 10% trick", "A bar cut into ten parts. One part is 4 dollars, two parts are 8 dollars.")
    cw = t.bar("B", 30, 84, 280, 58, 10, 1)
    t.path("f2", rr(30 + cw + 3, 84, cw, 58, 5), "mint", o=0)
    t.text("top", 170, 66, "the bill: $40", 16)
    t.text("v", 30 + cw / 2, 170, "$4", 17, "mint")
    t.text("pc", 30 + cw / 2, 190, "10%", 13)
    t.text("r", 170, 234, "", 16)
    t.frame("10% is 10 out of 100, which is the same as **1 out of 10**. So cut the bill into ten equal parts.")
    t.frame("A tenth of \\$40 is **\\$4**. The shortcut: slide the decimal point one place to the left. \\$40.00 becomes \\$4.00.", {"r": {"text": "$40.00  →  $4.00"}})
    t.frame("Everything else is built from that \\$4. **20%** is two of them: **\\$8**.",
            {"f2": {"o": 1}, "v": {"text": "$8", "x": 30 + cw + 1.5}, "pc": {"text": "20%", "x": 30 + cw + 1.5}, "r": {"text": "20% is double 10%"}})

    q2 = inp("ten-of", "What is 10% of **\\${=n}**?", "=n/10", "Slide the decimal point one place left: {=n}.00 becomes {=n/10}.", vars={"n": [30, 60, 250]}, unit="dollars")
    q3 = inp("twenty-of", "What is 20% of **\\${=n}**?", "=n/5", "10% is {=n/10}. Double it: {=n/5}.", vars={"n": [30, 50, 80]}, unit="dollars",
             mistakes=[{"answer": "=n/10", "feedback": "That's 10%. 20% is twice as much."}])

    f = Scene("pieces", "Build the rest from pieces", "A list of percents of 40 dollars, each built from an easy piece.")
    rows = [("10%", "$4"), ("5%", "$2"), ("15%", "$6"), ("50%", "$20"), ("25%", "$10"), ("1%", "40¢")]
    notes = ["a tenth", "half of 10%", "10% + 5%", "half", "a quarter", "a hundredth"]
    f.text("h", 170, 30, "all for a $40 bill", 14)
    ids = f.eqlines("l", 112, 66, rows, size=20, gap=31, shown=1)
    for i, n in enumerate(notes):
        f.text("n%d" % i, 206, 66 + i * 31, n, 14, "mint", anchor="start", o=(None if i < 1 else 0))
    f.frame("**5%** is half of 10%: \\$2. So **15%** is \\$4 + \\$2 = **\\$6**. Break a percent into pieces you can do in your head.", show(ids[1], ids[2], "n1", "n2"))
    f.frame("Some percents are friendly fractions. **50%** is a half. **25%** is a quarter, so 25% of \\$40 is \\$10.", show(ids[3], ids[4], "n3", "n4"))
    f.frame("**1%** is a hundredth: slide the decimal point **two** places. 1% of \\$40 is 40 cents.", show(ids[5], "n5"))

    q4 = inp("fifteen-of", "What is 15% of **\\${=n}**?", "=n*15/100", "10% is {=n/10}. Half of that is {=n/20}. Together: {=n*15/100}.", vars={"n": [20, 60, 80]}, unit="dollars",
             mistakes=[{"answer": "=n/10", "feedback": "That's 10%. Add half as much again for the other 5%."}])
    q5 = match("fractions", "Match each percent to the fraction it stands for.", [("50%", "one half"), ("25%", "one quarter"), ("10%", "one tenth"), ("1%", "one hundredth")],
               "Each one is that many out of 100: 50 out of 100 is a half, 25 out of 100 is a quarter.")
    rule = cloze("rule", "Percent means out of every {{hundred}}. To find 10%, slide the decimal point {{one}} place to the left. 20% is {{double}} that.",
                 ["two", "half"], "Find 10% first. Most other percents are a short step from there.")
    back = choice("answer", "Dinner was \\$40. What is a 20% tip?", ["\\$8", "\\$4", "\\$20"], "10% of \\$40 is \\$4. Double it: \\$8.",
                  ["That's 10%. A 20% tip is twice that.", "That's half the bill: 50%."], label="Back to the check", review=False)
    pool = [
        inp("haircut", "A haircut costs **\\$30** and you tip 20%. How many dollars is the tip?", 6, "10% is \\$3. Double it: \\$6.", unit="dollars", pool=True, review=False),
        inp("jacket", "A jacket is **\\$80** and it's 25% off. How many dollars do you save?", 20, "25% is a quarter. A quarter of 80 is 20.", unit="dollars", pool=True, review=False),
        inp("tax", "Sales tax is 5%. How much tax is there on a **\\$60** purchase?", 3, "10% is \\$6. Half of that is \\$3.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 6, "feedback": "That's 10%. 5% is half of it."}]),
        choice("battery", "Your phone battery is at 50%. What fraction of the charge is left?", ["One half", "One fifth", "One fiftieth"],
               "50 out of 100 is a half.", ["A fifth is 20%.", "A fiftieth is 2%."], pool=True, review=False),
        inp("lunch", "You leave a 15% tip on a **\\$20** lunch. How many dollars?", 3, "10% is \\$2. Half of that is \\$1. Together: \\$3.", unit="dollars", pool=True, review=False),
        tf("ten-250", "10% of 250 is 25.", True, "Slide the decimal point one place: 250 becomes 25.", pool=True, review=False),
        inp("town", "In a town of **2,000** people, 1% work at the hospital. How many people is that?", 20, "1% is a hundredth. Slide the decimal point two places: 2,000 becomes 20.", unit="people", pool=True, review=False,
            mistakes=[{"answer": 200, "feedback": "That's 10%. For 1%, slide the point one more place."}]),
    ]
    C.lesson("tip", "How to work out a tip in your head", 8, "🧾",
             "After this you can find 10%, 20%, 15% and 25% of an amount without a calculator.",
             [p, h, q1, t, q2, q3, f, q4, q5, rule, back] + pool,
             cards=[("percent-means", "What does “percent” mean?", "**Out of every hundred.** 20% is 20 out of 100, or 20 cents from every dollar."),
                    ("ten-percent", "What's the quick way to find 10% of an amount?", "Slide the decimal point **one place left**: 10% of \\$40 is \\$4.")])


# ------------------------------------------------------------------ 2. the sale
def sale(C):
    p = Scene("tag", "Two discounts", "A 100 dollar price tag with two stickers: 30 percent off and an extra 20 percent off.")
    p.rect("tg", 36, 78, 136, 112, "sand", r=14)
    p.ball("hole", 58, 100, 6, "slate")
    p.text("pr", 108, 152, "$100", 32, "ink")
    p.chip("s1", 196, 84, 112, 42, "30% off", "amber", 17)
    p.chip("s2", 196, 142, 112, 42, "extra 20%", "amber", 17)
    p.text("r", 170, 46, "One jacket, two discounts", 18)
    p.frame("A **\\$100** jacket is marked **30% off**. At the register you get an **extra 20% off**.")
    p.frame("30 + 20 = 50. So is it half price? The store is happy for you to think so.", {"r": {"text": "30 + 20 = 50. Half price?"}})

    k = Scene("keep", "What you still pay", "A bar of ten parts. Three are taken off and seven are left.")
    cw = k.bar("B", 30, 96, 280, 58, 10, 7)
    k.path("off", "".join(rr(30 + i * (cw + 3), 96, cw, 58, 5) for i in (7, 8, 9)), "coral")
    k.text("a", 30 + 3.5 * (cw + 3) - 1.5, 82, "70% left", 16, "mint", o=0)
    k.text("b", 30 + 8.5 * (cw + 3) - 1.5, 82, "30% off", 16, "coral")
    k.text("r", 170, 206, "the full price: 100%", 17)
    k.frame("Start with the full price as ten equal parts. The sticker takes away **30%**: three of them.")
    k.frame("That leaves **70%**. You pay 70 cents of every dollar, so the \\$100 jacket costs \\$70.", {"off": {"o": .12}, "a": {"o": 1}, "r": {"text": "you pay 70%"}})
    k.frame("Paying 70% is **multiplying by 0.70**. A percent is a number of hundredths: 70% = " + F(70, 100) + " = 0.70.", {"r": {"text": "$100 × 0.70 = $70"}})

    q1 = inp("left", "A price is cut by **{=p}%**. What percent of the price do you still pay?", "=100-p", "100% − {=p}% = {=100-p}%.", vars={"p": [10, 25, 40]}, unit="%")
    q2 = choice("decimal", "Which multiplier takes 25% off a price?", ["0.75", "0.25", "1.25"], "25% off leaves 75%, and 75% is 0.75.",
                ["That leaves only 25% of the price. It takes 75% off.", "That adds 25% on top."])

    g = Scene("second", "The second cut is smaller", "A hundred dots. Thirty go, then two from every remaining ten: 56 are left.")
    order_ = [(c, r) for c in range(7) for r in range(8)] + [(c, r) for c in range(7) for r in (8, 9)] + [(c, r) for c in (7, 8, 9) for r in range(10)]
    at = hundred(order_)
    g.dots("all", at, 100, 7, "slate", o=.35)
    g.dots("m", at, 100, 7, "mint")
    g.text("r", 170, 238, "$100: one dot per dollar", 17)
    g.frame("Here's the \\$100 jacket as 100 dots, one for each dollar.")
    g.frame("30% off removes 30 of them. **\\$70** is left.", {"m": {"n": 70}, "r": {"text": "$70 after 30% off"}})
    g.frame("The extra 20% comes off **what's left**, not off the original \\$100. That's 2 from every 10 still there: 14 dots, not 20.", {"m": {"n": 56}, "r": {"text": "20% of $70 is $14"}})
    g.frame("You pay **\\$56**. Altogether that's 44% off, not 50%. As multipliers: 100 × 0.70 × 0.80 = 56.", {"r": {"text": "$100 × 0.70 × 0.80 = $56"}})

    q3 = inp("shirt", "A **\\$50** shirt is 20% off, so it's \\$40. Then you get another **10% off the new price**. What do you pay?", 36,
             "10% of \\$40 is \\$4. 40 − 4 = 36.", unit="dollars", mistakes=[{"answer": 35, "feedback": "The 10% comes off \\$40, not off the original \\$50."}])
    q4 = choice("multipliers", "Which calculation gives the price after 30% off and then 20% off?", ["price × 0.70 × 0.80", "price × 0.50", "price × 0.30 × 0.20"],
                "Multiply by what's left each time: 70%, then 80%.",
                ["That's a single 50% cut. The second discount is taken from a smaller price.", "Those are the parts taken off. Multiply by the parts you still pay."], review=False)

    u = Scene("up", "Going up works the same way", "A list of percent changes and the multiplier for each.")
    ids = u.eqlines("l", 168, 62, [("10% more", "× 1.10"), ("25% more", "× 1.25"), ("8% tax", "× 1.08"), ("30% off", "× 0.70")], size=20, gap=38, shown=1, sign="→")
    u.text("r", 170, 232, "", 16, "mint")
    u.frame("A 10% raise means you get 100% + 10% = **110%** of your old pay. That's multiplying by **1.10**.")
    u.frame("One multiplier for each change: above 1 for an increase, below 1 for a cut. For several changes in a row, multiply them together.", show(ids[1], ids[2], ids[3]))

    q5 = inp("raise", "You earn **\\${=n}** an hour and get a **10% raise**. What is the new rate?", "=n*11/10",
             "10% of {=n} is {=n/10}. Add it on: {=n*11/10}. That's {=n} × 1.10.", vars={"n": [20, 30, 40]}, unit="dollars",
             mistakes=[{"answer": "=n/10", "feedback": "That's the raise itself. Add it to the old rate."}])
    q6 = tf("either-order", "Taking 20% off and then 10% off gives the same final price as 10% off and then 20% off.", True,
            "Multiplying works in either order: 0.80 × 0.90 and 0.90 × 0.80 are both 0.72.", review=False)
    rule = cloze("rule", "Taking 30% off means you pay {{70%}}, which is multiplying by {{0.70}}. A second discount is taken from the {{new}} price.",
                 ["30%", "original"], "Turn each change into a multiplier, then multiply.")
    back = choice("answer", "A \\$100 jacket is 30% off, then an extra 20% off. Is that half price?",
                  ["No. You pay \\$56, which is 44% off", "Yes. 30% + 20% = 50%, so \\$50", "No. You pay \\$44"],
                  "100 × 0.70 = 70, then 70 × 0.80 = 56.",
                  ["The 20% is taken from \\$70, not from \\$100, so it's only \\$14.", "44% is what comes off. You pay the 56% that's left."],
                  label="Back to the jacket", review=False)
    pool = [
        inp("tv", "A **\\$200** TV is 10% off, then another 10% off the new price. What is the final price?", 162, "200 → 180 → 162. The second 10% is \\$18, not \\$20.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 160, "feedback": "The second 10% comes off \\$180, so it's \\$18."}]),
        choice("up-down", "A store marks a price **up 50%**, then puts it on sale at **50% off**. Compared with the original, the sale price is…",
               ["25% lower", "the same", "25% higher"], "× 1.5 then × 0.5 is × 0.75.",
               ["The 50% off is taken from the higher price, so it removes more than was added.", "Half of one and a half is three quarters."], pool=True, review=False),
        inp("boots", "A pair of boots is **\\$80** and 25% off. What do you pay?", 60, "A quarter of 80 is 20. 80 − 20 = 60.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 20, "feedback": "That's what you save. Subtract it from \\$80."}]),
        choice("tax-mult", "What single multiplier adds 5% sales tax?", ["1.05", "0.05", "1.5"], "100% + 5% = 105% = 1.05.",
               ["That gives just the tax, not the total.", "That adds 50%."], pool=True, review=False),
        tf("two-coupons", "Two 50%-off coupons, used one after the other, make an item free.", False,
           "The second takes half of what's left. You still pay 25%.", pool=True, review=False),
        inp("meal", "A **\\$60** meal plus a 20% tip. What is the total?", 72, "20% of 60 is 12. 60 + 12 = 72, the same as 60 × 1.20.", unit="dollars", pool=True, review=False),
        inp("forty-off", "A price is cut by 40%. What decimal do you multiply the price by?", 0.6, "You pay 60%, and 60% is 0.60.", pool=True, review=False,
            mistakes=[{"answer": 0.4, "feedback": "That's the part taken off. Multiply by the part you pay."}]),
    ]
    C.lesson("sale", "Is 30% off, then 20% off, half price?", 9, "🏷️",
             "After this you can turn a percent change into one multiplier, and stack two changes.",
             [p, k, q1, q2, g, q3, q4, u, q5, q6, rule, back] + pool,
             cards=[("percent-off", "What multiplier takes 30% off a price?", "**0.70.** You pay the 70% that's left."),
                    ("stacked", "Why isn't 30% off then 20% off the same as 50% off?", "The second cut is taken from the **new, lower** price: 0.70 × 0.80 = 0.56.")])


# ------------------------------------------------------------------ 3. back to even
def cols(sc, vals, labels, scale=1.4, base=206, x0=44, w=68, gap=24, color="mint", hidden=()):
    """Columns standing on a base line, with their value above and a name below. Ids c0, v0, n0, …"""
    sc.path("gr", "M26 {}H314".format(base), "white", line=2)
    for i, (v, lab) in enumerate(zip(vals, labels)):
        x, h = x0 + i * (w + gap), v[0] * scale
        o = 0 if i in hidden else None
        sc.rect("c%d" % i, x, base - h, w, h, color, r=7, o=o)
        sc.text("v%d" % i, x + w / 2, base - h - 9, v[1], 17, o=o)
        sc.text("n%d" % i, x + w / 2, base + 22, lab, 13, o=o)


def back_to_even(C):
    p = Scene("fall", "Down 50%, up 50%", "Two columns: 100 dollars, then 50 dollars after a 50 percent fall.")
    cols(p, [(100, "$100"), (50, "$50"), (75, "?")], ["start", "after −50%", "after +50%"], hidden=(2,))
    p.path("lv", "M26 66H314", "amber", line=1.5, o=.7)
    p.frame("Your \\$100 investment falls **50%**. Then it rises **50%**.")
    p.frame("Down 50, up 50: it feels like those should cancel. Are you back where you started?", show("v2", "n2"))

    b = Scene("base", "50% of what?", "Three columns: 100 dollars, 50 dollars, then 75 dollars after a 50 percent rise.")
    cols(b, [(100, "$100"), (50, "$50"), (75, "$75")], ["start", "after −50%", "after +50%"], hidden=(2,))
    b.path("lv", "M26 66H314", "amber", line=1.5, o=.7)
    b.text("r", 136, 30, "50% of $100 is $50", 17, anchor="start")
    b.frame("The fall is 50% of \\$100: you lose \\$50 and have \\$50 left.")
    b.frame("The rise is 50% of **what you have now**. Half of \\$50 is only \\$25, so you're at **\\$75**.", mg(show("c2", "v2", "n2"), {"r": {"text": "50% of $50 is only $25"}}))
    b.frame("To climb from \\$50 back to \\$100 you'd need to gain \\$50. That's **100%** of \\$50. A 50% loss needs a 100% gain.", {"r": {"text": "$50 → $100 is +100%"}})

    q1 = inp("bike", "A **\\$200** bike loses 50% of its value, then gains 50%. What is it worth?", 150, "200 → 100 → 150. The gain is half of 100, not half of 200.", unit="dollars",
             mistakes=[{"answer": 200, "feedback": "The gain is 50% of the lower value, \\$100, so it's only \\$50."}])
    q2 = choice("recover", "A stock falls from \\$100 to \\$80, a 20% drop. What percent rise gets it back to \\$100?", ["25%", "20%", "80%"],
                "It needs \\$20, and 20 out of 80 is a quarter: 25%.", ["20% of \\$80 is only \\$16.", "It needs \\$20 on top of \\$80, which is a quarter of 80."])

    c = Scene("change", "How to measure a change", "Two columns: rent of 800 dollars and rent of 1,000 dollars, with the extra 200 marked.")
    c.path("gr", "M26 206H314", "white", line=2)
    c.rect("a", 70, 206 - 112, 76, 112, "mint", r=7)
    c.rect("b", 194, 206 - 112, 76, 112, "mint", r=7)
    c.rect("cap", 194, 206 - 140, 76, 28, "amber", r=7)
    c.text("va", 108, 84, "$800", 17)
    c.text("vb", 232, 56, "$1,000", 17)
    c.text("na", 108, 228, "last year", 13)
    c.text("nb", 232, 228, "this year", 13)
    c.text("r", 170, 28, "", 16, "amber")
    c.frame("Rent rises from \\$800 to \\$1,000. To find the percent change, ask: how big is the **change**, compared with where you **started**?")
    c.frame("The change is \\$200. The start was \\$800. 200 out of 800 is a quarter: a **25%** rise.", {"r": {"text": "200 ÷ 800 = 25%"}})
    c.frame("Now go back down, from \\$1,000 to \\$800. Same \\$200, but this time out of 1,000. That's only a **20%** drop.", {"r": {"text": "200 ÷ 1,000 = 20%"}})

    q3 = inp("coffee", "A coffee goes from **\\$4** to **\\$5**. What is the percent increase?", 25, "The change is \\$1. 1 out of 4 is a quarter: 25%.", unit="%",
             mistakes=[{"answer": 20, "feedback": "Divide by the starting price, \\$4, not the new one."}])
    q4 = inp("phone", "A phone drops from **\\$500** to **\\$400**. What is the percent decrease?", 20, "The change is \\$100. 100 out of 500 is a fifth: 20%.", unit="%",
             mistakes=[{"answer": 25, "feedback": "Divide by the starting price, \\$500."}])
    q5 = order("steps", "Put the steps for finding a percent change in order.", ["Find the change: new minus old", "Divide the change by the old amount", "Write the result as a percent"],
               "Change, divided by the start.", review=False)

    r = Scene("reverse", "Working backward", "A bar of four parts. Three parts are 60 dollars, so each part is 20 and the whole is 80.")
    cw = r.bar("B", 40, 100, 260, 58, 4, 3)
    r.path("f4", rr(40 + 3 * (cw + 3), 100, cw, 58, 5), "amber", o=0)
    r.text("top", 40 + 1.5 * (cw + 3) - 1.5, 84, "$60 is the 75% you pay", 15, "mint")
    for i in range(4):
        r.text("p%d" % i, 40 + i * (cw + 3) + cw / 2, 136, "$20", 17, "ink", o=0)
    r.text("r", 170, 206, "", 17)
    r.frame("A jacket is **\\$60 after 25% off**. What was the price before? Not \\$75: adding 25% of \\$60 uses the wrong base.")
    r.frame("\\$60 is the 75% you pay: three quarters of the old price. So one quarter is **\\$20**.", mg(show("p0", "p1", "p2"), {"r": {"text": "$60 ÷ 3 = $20 a quarter"}}))
    r.frame("All four quarters make **\\$80**. Check it: 25% of \\$80 is \\$20, and 80 − 20 = 60.", mg(show("f4", "p3"), {"r": {"text": "4 × $20 = $80"}}))

    q6 = inp("lamp", "A lamp costs **\\$40 after 20% off**. What was the original price?", 50, "\\$40 is 80%, or four fifths. One fifth is \\$10, so five fifths is \\$50.", unit="dollars",
             mistakes=[{"answer": 48, "feedback": "That adds 20% of the sale price. The 20% was taken from the original price."}])
    rule = cloze("rule", "A percent change is the change divided by the {{starting}} amount. A percent is always a percent of a {{base}}, and when the base changes, the same dollars are a {{different}} percent.",
                 ["ending", "same"], "Always ask: percent of what?")
    back = choice("answer", "\\$100 falls 50%, then rises 50%. Where are you?", ["At \\$75. The rise was 50% of only \\$50", "Back at \\$100", "At \\$50"],
                  "100 × 0.50 × 1.50 = 75.", ["The two 50s are percents of different amounts, so they don't cancel.", "That's after the fall. The rise adds \\$25."],
                  label="Back to the investment", review=False)
    pool = [
        inp("grow", "A town grows from **2,000** to **3,000** people. What is the percent increase?", 50, "The change is 1,000. 1,000 out of 2,000 is a half: 50%.", unit="%", pool=True, review=False),
        inp("gas", "Gas falls from **\\$4** to **\\$3** a gallon. What is the percent decrease?", 25, "The change is \\$1. 1 out of 4 is 25%.", unit="%", pool=True, review=False),
        choice("up-down-10", "A store raises a price 10%, then cuts it 10%. The final price is…", ["1% below the original", "the same as the original", "1% above the original"],
               "× 1.10 then × 0.90 is × 0.99.", ["The cut is 10% of the higher price, so it takes off slightly more than was added.", "The cut is taken from the bigger number, so it's the bigger of the two."], pool=True, review=False),
        inp("recover-40", "A stock falls from \\$50 to **\\$40**. What percent must it rise to get back to **\\$50**?", 25, "It needs \\$10. 10 out of 40 is a quarter: 25%.", unit="%", pool=True, review=False,
            mistakes=[{"answer": 20, "feedback": "The fall was 20% of \\$50. The climb back is measured from \\$40."}]),
        tf("doubles", "A price that doubles has gone up 100%.", True, "The change is as big as the start: 100% of it.", pool=True, review=False),
        inp("shoes", "Shoes cost **\\$90 after 10% off**. What was the original price?", 100, "\\$90 is 90%, nine tenths. One tenth is \\$10, so the whole is \\$100.", unit="dollars", pool=True, review=False,
            mistakes=[{"answer": 99, "feedback": "That adds 10% of the sale price. The 10% was taken from the original."}]),
        choice("salary", "Your salary goes from \\$50,000 to \\$55,000. That raise is…", ["10%", "5%", "9%"], "5,000 out of 50,000 is a tenth.",
               ["5 is the number of thousands, not the percent.", "That's 5,000 out of 55,000. Divide by the starting salary."], pool=True, review=False),
    ]
    C.lesson("back-to-even", "Why a 50% loss needs a 100% gain", 9, "📉",
             "After this you can work out a percent change, and say why going down and then up by the same percent doesn't get you back.",
             [p, b, q1, q2, c, q3, q4, q5, r, q6, rule, back] + pool,
             cards=[("percent-change", "How do you work out a percent change?", "Divide the **change** by the **starting** amount. \\$4 to \\$5 is 1 out of 4: 25%."),
                    ("loss-gain", "Why does a 50% loss need a 100% gain to recover?", "The gain is measured from the **smaller** amount. From \\$50, getting \\$50 back is 100%.")])


# ------------------------------------------------------------------ 4. the better buy
def better_buy(C):
    p = Scene("shelf", "Two jars on a shelf", "A small jar, 12 ounces for 3 dollars, and a big jar, 20 ounces for 4 dollars.")
    p.rect("j1", 72, 112, 68, 86, "sand", r=10)
    p.rect("l1", 80, 100, 52, 14, "slate", r=4)
    p.rect("j2", 190, 80, 90, 118, "sand", r=12)
    p.rect("l2", 200, 68, 70, 14, "slate", r=4)
    p.text("a", 106, 224, "12 oz for $3", 15)
    p.text("b", 235, 224, "20 oz for $4", 15)
    p.text("r", 170, 40, "Which is the better buy?", 18)
    p.frame("Two jars of peanut butter. The small one is **12 ounces for \\$3**. The big one is **20 ounces for \\$4**.")
    p.frame("The big jar costs more, but you get more. To compare them fairly, find the price of **one ounce** of each.")

    u = Scene("per-one", "The price of one ounce", "Each jar as a strip of ounces: 25 cents each in the small jar, 20 cents each in the big one.")
    u.bar("S", 30, 58, 168, 38, 12, 12, color="sand", gap=2, r=3)
    u.text("st", 30, 46, "small jar: 12 ounces", 14, anchor="start")
    u.text("sr", 30, 122, "$3.00 ÷ 12 = 25¢ an ounce", 17, anchor="start")
    u.bar("L", 30, 164, 280, 38, 20, 20, color="sand", gap=2, r=3, o=0)
    u.text("lt", 30, 152, "big jar: 20 ounces", 14, anchor="start", o=0)
    u.text("lr", 30, 228, "$4.00 ÷ 20 = 20¢ an ounce", 17, "mint", anchor="start", o=0)
    u.frame("A **rate** compares two different things, like dollars and ounces. Share the small jar's \\$3 across its 12 ounces: 300 cents ÷ 12 = **25 cents an ounce**.")
    u.frame("The big jar: 400 cents ÷ 20 = **20 cents an ounce**. A lower price for one means a better buy.", mg({"Lb": {"o": .8}, "Lf": {"o": 1}}, show("lt", "lr")))

    q1 = inp("potatoes", "A 10-pound bag of potatoes costs **\\${=p}**. What is the price of one pound, in cents?", "=p*10", "{=p*100} cents ÷ 10 pounds = {=p*10} cents a pound.", vars={"p": [3, 4, 6]}, unit="cents")
    q2 = choice("cans", "Which costs less per can: **6 cans for \\$3** or **10 cans for \\$4**?", ["10 for \\$4, at 40 cents a can", "6 for \\$3, at 50 cents a can", "They cost the same per can"],
                "300 ÷ 6 = 50 cents. 400 ÷ 10 = 40 cents.", ["50 cents a can is the higher price.", "One works out to 50 cents and the other to 40."])

    s = Scene("speed", "Speed is a rate too", "A table: 1 hour is 50 miles, 2 hours 100, 3 hours 150, 4 hours 200.")
    s.text("h", 170, 38, "150 miles in 3 hours", 17)
    ids = s.eqlines("l", 156, 86, [("1 hour", "50 miles"), ("2 hours", "100 miles"), ("3 hours", "150 miles"), ("4 hours", "200 miles")], size=20, gap=38, shown=3, sign="→")
    s.frame("You drive 150 miles in 3 hours. Share the miles across the hours: 150 ÷ 3 = **50 miles per hour**. “Per” means “for each one”.")
    s.frame("Once you know the amount for **one**, you can scale to anything. Four hours at that speed: 4 × 50 = **200 miles**.", show(ids[3]))

    q3 = inp("mpg", "A car goes **{=m*g} miles** on **{=g} gallons** of gas. How many miles per gallon is that?", "=m", "{=m*g} ÷ {=g} = {=m} miles for each gallon.", vars={"m": [25, 30, 40], "g": [2, 5, 10]}, unit="miles per gallon")
    q4 = inp("loaves", "A recipe uses **3 cups of flour for 2 loaves**. How many cups do you need for **{=2*k} loaves**?", "=3*k",
             "{=2*k} loaves is {=k} times as many, so use {=k} times the flour: {=3*k} cups.", vars={"k": [2, 3, 5]}, unit="cups",
             mistakes=[{"answer": "=2*k+1", "feedback": "Don't add the extra loaves on. Multiply: each loaf takes a cup and a half."}])
    q5 = inp("apples", "**4 pounds** of apples cost **\\$6**. What do **6 pounds** cost?", 9, "One pound is \\$1.50. Six pounds: 6 × 1.50 = \\$9.", unit="dollars",
             mistakes=[{"answer": 8, "feedback": "Two more pounds isn't two more dollars. Each pound costs \\$1.50."}], review=False)
    rule = cloze("rule", "A rate tells you how much for each {{one}}: dollars per ounce, miles per hour. To compare two deals, find the price of one {{unit}}. To scale up, {{multiply}} the rate.",
                 ["divide", "whole"], "Find the amount for one, then go anywhere from there.")
    back = choice("answer", "12 ounces for \\$3, or 20 ounces for \\$4. Which is the better buy?",
                  ["The 20-ounce jar, at 20 cents an ounce", "The 12-ounce jar, at 25 cents an ounce", "Neither: they cost the same per ounce"],
                  "300 ÷ 12 = 25 cents. 400 ÷ 20 = 20 cents.", ["25 cents an ounce is the higher price.", "They differ by 5 cents an ounce."], label="Back to the shelf", review=False)
    pool = [
        inp("drive", "You drive **240 miles** in **4 hours**. What is your average speed, in miles per hour?", 60, "240 ÷ 4 = 60.", unit="miles per hour", pool=True, review=False),
        inp("far", "At **60 miles per hour**, how far do you go in **2.5 hours**?", 150, "2 hours is 120 miles. The half hour adds 30.", unit="miles", pool=True, review=False),
        choice("coffee", "Coffee A is **10 oz for \\$5**. Coffee B is **12 oz for \\$6**. Which costs less per ounce?", ["They cost the same per ounce", "Coffee A", "Coffee B"],
               "Both come to 50 cents an ounce.", ["500 ÷ 10 = 50 cents, and so is 600 ÷ 12.", "600 ÷ 12 = 50 cents, and so is 500 ÷ 10."], pool=True, review=False),
        inp("pay", "You earn **\\$90** for **6 hours** of work. What is your pay per hour?", 15, "90 ÷ 6 = 15.", unit="dollars", pool=True, review=False),
        inp("faucet", "A faucet drips **3 gallons every 2 days**. How many gallons is that in **10 days**?", 15, "10 days is 5 times as long, so 5 × 3 = 15.", unit="gallons", pool=True, review=False),
        tf("bigger", "A bigger package always costs less per ounce.", False, "Often, but not always. Work out the price of one ounce to be sure.", pool=True, review=False),
        inp("rice", "**5 pounds** of rice cost **\\$10**. What is the price per pound?", 2, "10 ÷ 5 = 2.", unit="dollars", pool=True, review=False),
    ]
    C.lesson("better-buy", "Which jar is the better buy?", 8, "🥜",
             "After this you can compare prices by the cost of one unit, and scale any amount up or down with a rate.",
             [p, u, q1, q2, s, q3, q4, q5, rule, back] + pool,
             cards=[("unit-rate", "How do you tell which of two packages is the better buy?", "Find the price of **one unit** (one ounce, one can) for each. The lower one wins."),
                    ("per", "What does “per” mean in “miles per hour”?", "**For each one.** 50 miles per hour is 50 miles for each one hour.")])


# ------------------------------------------------------------------ 5. the dressing
def dressing(C):
    def jar(sc, extra=True):
        sc.rect("jar", 50, 26, 124, 200, "white", r=14, line=3)
        for i in range(3):
            sc.rect("o%d" % i, 58, 178 - i * 46, 108, 40, "amber", r=7)
        sc.rect("v", 58, 40, 108, 40, "sky", r=7)
        sc.text("lo", 192, 138, "3 parts oil", 16, "amber", anchor="start")
        sc.text("lv", 192, 66, "1 part vinegar", 16, "sky", anchor="start")

    p = Scene("jar", "Three parts to one", "A jar holding three blocks of oil and one block of vinegar.")
    jar(p)
    p.frame("A classic vinaigrette is **3 parts oil to 1 part vinegar**. You want one cup of it: 8 ounces.")
    p.frame("How much oil is that? A “part” isn't a spoon or a cup. So what is it?")

    s = Scene("parts", "What a part is", "The jar again. Each of the four parts is 2 ounces: 6 of oil and 2 of vinegar.")
    jar(s)
    for i in range(3):
        s.text("t%d" % i, 112, 204 - i * 46, "2 oz", 16, "ink", o=0)
    s.text("tv", 112, 66, "2 oz", 16, "ink", o=0)
    s.text("r1", 192, 166, "", 15, anchor="start")
    s.text("r2", 192, 92, "", 15, anchor="start")
    s.frame("A **part** is any amount you like, as long as every part is the **same size**. 3 to 1 means 4 equal parts in all.")
    s.frame("It's written **3 : 1** and read “3 to 1”. The order matters: oil first, then vinegar.", {"r1": {"text": "ratio 3 : 1"}})
    s.frame("One cup is 8 ounces. Shared across 4 parts, each part is 2 ounces. Oil: 3 × 2 = **6 oz**. Vinegar: **2 oz**.",
            mg(show("t0", "t1", "t2", "tv"), {"r1": {"text": "3 × 2 = 6 oz"}, "r2": {"text": "1 × 2 = 2 oz"}}))

    q1 = inp("concrete", "Concrete is mixed **1 : 2 : 3**: cement, sand and gravel. How many parts is that in all?", 6, "1 + 2 + 3 = 6 equal parts.", unit="parts")
    q2 = inp("punch", "Punch is **2 parts juice to 3 parts soda**. You make **{=5*k} cups** of it. How many cups of juice do you need?", "=2*k",
             "2 + 3 = 5 parts. {=5*k} ÷ 5 = {=k} cups in each part. Juice is 2 parts: {=2*k} cups.", vars={"k": [2, 4, 6]}, unit="cups",
             mistakes=[{"answer": "=3*k", "feedback": "That's the soda. Juice is the 2 in 2 : 3."}])

    f = Scene("fraction", "A ratio is not a fraction", "A bar of four parts: three of oil and one of vinegar. Oil is three quarters of the whole.")
    cw = f.bar("B", 40, 96, 260, 58, 4, 3, color="amber")
    f.path("vv", rr(40 + 3 * (cw + 3), 96, cw, 58, 5), "sky")
    f.text("a", 40 + 1.5 * (cw + 3) - 1.5, 82, "oil", 16, "amber")
    f.text("b", 40 + 3 * (cw + 3) + cw / 2, 82, "vinegar", 16, "sky")
    f.frac("fo", 40 + 1.5 * (cw + 3) - 1.5, 196, 3, 4, 19, "amber", o=0)
    f.frac("fv", 40 + 3 * (cw + 3) + cw / 2, 196, 1, 4, 19, "sky", o=0)
    f.frame("A ratio compares the parts **with each other**: 3 of oil for every 1 of vinegar.")
    f.frame("A fraction compares one part **with the whole**. There are 4 parts in all, so the vinegar is " + F(1, 4) + " of the dressing, not " + F(1, 3) + ".", mg(fo("fo", 1), fo("fv", 1)))

    q3 = choice("blue", "Paint is mixed **1 part blue to 4 parts white**. What fraction of the mix is blue?", [F(1, 5), F(1, 4), F(4, 5)],
                "1 + 4 = 5 parts in all, and blue is 1 of them.", ["That compares blue with white. A fraction compares it with the whole mix: 5 parts.", "That's the white."])

    e = Scene("scale", "Bigger batch, same mix", "A list of ratios that are all the same mix, then a coffee ratio scaled up.")
    e.text("h1", 92, 44, "oil : vinegar", 14, "amber")
    for i, t_ in enumerate(["3 : 1", "6 : 2", "9 : 3", "30 : 10"]):
        e.text("a%d" % i, 92, 88 + i * 40, t_, 22, o=(None if i == 0 else 0))
    e.text("h2", 250, 44, "coffee : water", 14, "sky", o=0)
    e.text("b0", 250, 88, "1 : 16", 22, o=0)
    e.text("b1", 250, 128, "20 : 320", 22, "mint", o=0)
    e.frame("Double both sides and the dressing tastes exactly the same. 3 : 1, 6 : 2 and 9 : 3 are the **same ratio**, just as " + F(1, 2) + " and " + F(2, 4) + " are the same fraction.", show("a1", "a2", "a3"))
    e.frame("Coffee is often brewed at **1 : 16**: one gram of coffee for every 16 of water. For a 320-gram mug, 320 ÷ 16 = **20 grams** of coffee.", show("h2", "b0", "b1"))

    q4 = inp("coffee", "At **1 : 16**, coffee to water, how many grams of coffee go with **{=16*k} grams** of water?", "=k", "{=16*k} ÷ 16 = {=k}.", vars={"k": [10, 30, 50]}, unit="grams")
    q5 = choice("same-ratio", "Which is the same ratio as **2 : 5**?", ["6 : 15", "5 : 2", "4 : 7"], "Multiply both sides by 3.",
                ["The order matters. That's the mix turned around.", "Adding 2 to each side changes the mix. Multiply both sides instead."])
    rule = cloze("rule", "In the ratio 3 : 1 there are {{4}} equal parts in all. To share a total, divide it by the number of {{parts}}. Multiply both sides by the same number and the ratio stays the {{same}}.",
                 ["3", "bigger"], "Add up the parts, find the size of one, then multiply.")
    back = choice("answer", "You want one cup of dressing, 8 ounces, at 3 parts oil to 1 part vinegar. How much oil?", ["6 ounces", "3 ounces", "2 ounces"],
                  "4 parts in all, so each part is 2 ounces. Oil is 3 parts.", ["3 is the number of parts. Each part is 2 ounces.", "That's the vinegar: 1 part."], label="Back to the dressing", review=False)
    pool = [
        inp("bill", "Two friends split a **\\$90** bill **2 : 1**, because one of them ate twice as much. How much does the bigger eater pay?", 60,
            "3 parts in all, so a part is \\$30. Two parts: \\$60.", unit="dollars", pool=True, review=False, mistakes=[{"answer": 45, "feedback": "That's an even split. In 2 : 1 there are 3 parts."}]),
        inp("lemonade", "Lemonade is **1 part lemon juice to 4 parts water**. For **10 cups** of lemonade, how many cups of lemon juice?", 2,
            "5 parts in all. 10 ÷ 5 = 2 cups a part.", unit="cups", pool=True, review=False, mistakes=[{"answer": 2.5, "feedback": "There are 5 parts in all, not 4."}]),
        choice("rice", "Rice is cooked **1 : 2**, rice to water. For 3 cups of rice you need…", ["6 cups of water", "1.5 cups of water", "5 cups of water"],
               "Twice as much water as rice.", ["That's half as much. The water is the bigger part.", "Multiply, don't add: 3 × 2."], pool=True, review=False),
        tf("four-six", "The ratios 4 : 6 and 2 : 3 describe the same mix.", True, "Divide both sides of 4 : 6 by 2.", pool=True, review=False),
        inp("class", "A class has boys and girls in the ratio **2 : 3**. There are **25** students. How many girls are there?", 15, "5 parts in all, so a part is 5 students. Girls are 3 parts.", unit="girls", pool=True, review=False),
        choice("screen", "A TV screen is **16 : 9**, width to height. If it's 32 inches wide, how tall is it?", ["18 inches", "25 inches", "9 inches"],
               "32 is 16 doubled, so double the 9.", ["Don't subtract. Scale both sides by the same number.", "The width doubled, so the height doubles too."], pool=True, review=False),
        inp("trail", "Trail mix is **3 parts nuts to 2 parts raisins**. With **6 cups of nuts**, how many cups of raisins?", 4, "6 is 3 doubled, so double the 2.", unit="cups", pool=True, review=False),
    ]
    C.lesson("dressing", "What “3 parts to 1” really means", 8, "🥗",
             "After this you can read a ratio, find each share of a total, and scale a mix up or down.",
             [p, s, q1, q2, f, q3, e, q4, q5, rule, back] + pool,
             cards=[("ratio-parts", "A mix is 3 : 1. What fraction of it is the first ingredient?", "**3/4.** There are 3 + 1 = 4 equal parts in all."),
                    ("ratio-share", "How do you split a total in a given ratio?", "Add up the parts, divide the total by that to get **one part**, then multiply.")])


# ------------------------------------------------------------------ 6. mixed review
def percents_mix(C):
    p = Scene("trip", "One Saturday of shopping", "Four cards: boots, rice, lemonade and lunch.")
    for i, (t_, col) in enumerate([("boots", "sand"), ("rice", "mint"), ("lemonade", "amber"), ("lunch", "sky")]):
        p.chip("c%d" % i, 40 + (i % 2) * 140, 60 + (i // 2) * 84, 120, 62, t_, col, 18)
    p.frame("A Saturday shopping trip: a sale rack, a grocery aisle, a party to mix for, and lunch.")
    p.frame("Every question uses percents, rates or ratios. Take them one at a time.")
    qs = [
        inp("boots", "Boots are **\\$120**, marked **25% off**. What do you pay?", 90, "A quarter of 120 is 30. 120 − 30 = 90.", unit="dollars",
            mistakes=[{"answer": 30, "feedback": "That's the saving. Take it off the price."}]),
        inp("coupon", "At the register a coupon takes **10% off that \\$90**. What is the final price?", 81, "10% of 90 is 9. 90 − 9 = 81.", unit="dollars", review=False),
        choice("total-off", "25% off, then 10% off the new price. Altogether that is…", ["less than 35% off", "exactly 35% off", "more than 35% off"],
               "0.75 × 0.90 = 0.675, so you pay 67.5%: that's 32.5% off. The second cut comes off a smaller price.",
               ["The 10% is taken from \\$90, not \\$120, so it's worth less than 10% of the original.", "The second cut is taken from a smaller price, so the total is less."]),
        choice("rice", "Rice: **2 pounds for \\$3**, or **5 pounds for \\$6**. Which is cheaper per pound?", ["5 pounds for \\$6, at \\$1.20 a pound", "2 pounds for \\$3, at \\$1.50 a pound", "They cost the same per pound"],
               "3 ÷ 2 = 1.50. 6 ÷ 5 = 1.20.", ["\\$1.50 a pound is the higher price.", "One is \\$1.50 a pound and the other \\$1.20."], review=False),
        inp("lemonade", "For a party you mix lemonade **1 part concentrate to 4 parts water**. You want **20 cups**. How many cups of concentrate?", 4,
            "5 parts in all. 20 ÷ 5 = 4 cups a part.", unit="cups", mistakes=[{"answer": 5, "feedback": "There are 5 parts in all: 1 + 4. Divide 20 by 5."}]),
        inp("tip", "Lunch is **\\$30** and you leave **20%**. How much is the tip?", 6, "10% is \\$3. Double it.", unit="dollars", review=False),
        inp("rise", "A pair of boots was **\\$100** last year and is **\\$120** now. By what percent did the price rise?", 20, "The change is \\$20. 20 out of 100 is 20%.", unit="%"),
        inp("gas", "Your car gets **30 miles per gallon** and the store is **15 miles** away. How many gallons does the round trip use?", 1,
            "There and back is 30 miles. 30 ÷ 30 = 1 gallon.", unit="gallons", mistakes=[{"answer": 0.5, "feedback": "That's one way. A round trip is 30 miles."}], review=False),
    ]
    pool = [
        inp("fifteen", "What is 15% of **\\$40**?", 6, "10% is \\$4. Half of that is \\$2. Together: \\$6.", unit="dollars", pool=True, review=False),
        choice("tip-mult", "Which multiplier adds a 20% tip to a bill?", ["1.20", "0.20", "0.80"], "100% + 20% = 120%.", ["That gives just the tip.", "That takes 20% off."], pool=True, review=False),
        inp("fall", "A price falls from **\\$50** to **\\$40**. What is the percent decrease?", 20, "10 out of 50 is a fifth: 20%.", unit="%", pool=True, review=False),
        inp("sand", "A mix is **2 : 3**, sand to gravel. In **50 pounds** of mix, how many pounds are sand?", 20, "5 parts in all, so 10 pounds a part. Sand is 2 parts.", unit="pounds", pool=True, review=False),
        tf("ten-ten", "10% off, then another 10% off, is the same as 20% off.", False, "0.90 × 0.90 = 0.81. That's 19% off.", pool=True, review=False),
        inp("apples", "**3 pounds** of apples cost **\\$6**. What do **5 pounds** cost?", 10, "\\$2 a pound, so 5 × 2 = 10.", unit="dollars", pool=True, review=False),
        choice("shirt", "A shirt is \\$30 after 25% off. What was the original price?", ["\\$40", "\\$37.50", "\\$45"],
               "\\$30 is three quarters. One quarter is \\$10, so the whole is \\$40.", ["That adds 25% of the sale price. The cut was 25% of the original.", "That adds half of \\$30. Work out one quarter first: \\$10."], pool=True, review=False),
    ]
    C.lesson("percents-mix", "One Saturday of shopping", 7, "🛒",
             "A mixed review. After this you can use percents, rates and ratios together on a real shopping trip.", [p] + qs + pool)


def build(C):
    C.unit("percents", "Percents and ratios", "Tips, sales, price changes, unit prices and mixes: comparing amounts fairly.")
    for f in (tip, sale, back_to_even, better_buy, dressing, percents_mix):
        f(C)
