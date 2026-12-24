"""Unit 13 · How we know for sure: logic, proof, remainders, primes, networks, infinity, limits made exact, symmetry."""
from kit import *


# ------------------------------------------------------------------ 1. logic
def wetgrass(C):
    p = Scene("lawn", "Wet grass", "A lawn with drops on it, under a clear sky.")
    p.path("g", "M20 170" + "".join("L{} {}L{} 170".format(26 + 12 * i, 132 + (i * 7) % 13, 32 + 12 * i) for i in range(24)) + "V196H20Z", "leaf"); p.dots("d", [[48, 128], [92, 122], [142, 130], [188, 120], [236, 126], [284, 122]], 6, 5, "sky"); p.ball("s", 278, 54, 20, "amber"); p.text("r", 160, 234, "", 16, "amber")
    p.frame("If it **rained**, the grass is wet. You look out, and the grass is wet.")
    p.frame("Did it rain? Most people say yes without thinking. Can you be **sure**?", {"r": {"text": "so it rained?"}})
    s = Scene("four", "One rule, four readings", "The rule: if rain, then wet. Wet, so rain: not certain. No rain, so dry: not certain. Dry, so no rain: certain.")
    s.text("h", 170, 40, "if rain, then wet", 20, "amber")
    for i, (a, b, c) in enumerate((("wet, so it rained", "not certain", "coral"), ("no rain, so it's dry", "not certain", "coral"), ("dry, so no rain", "certain!", "mint"))): s.text("a%d" % i, 26, 92 + 44 * i, a, 18, anchor="start", o=0); s.text("b%d" % i, 316, 92 + 44 * i, b, 16, c, anchor="end", o=0)
    s.frame("The rule promises one thing: rain **always** makes the grass wet. It says nothing about other ways to get wet.")
    s.frame("A sprinkler does it too. So “wet, so it rained” doesn't follow. That's the **converse**, the rule read backward.", show("a0", "b0"))
    s.frame("For the same reason, no rain doesn't mean dry.", show("a1", "b1"))
    s.frame("But if the grass is **dry**, it can't have rained: rain would have wet it. Flip the rule **and** negate both parts. This is the **contrapositive**, and it's always as true as the rule.", show("a2", "b2"))
    q1 = choice("dog", "“If a stranger comes, my dog barks.” Which one follows for certain?", ["The dog didn't bark, so no stranger came", "The dog barked, so a stranger came", "No stranger came, so the dog didn't bark"], "Flip it and negate both sides.", ["It might have been a squirrel.", "It could bark at anything."])
    c = Scene("cards", "Which cards do you turn?", "Four cards on a table: E, K, 4 and 7. Each has a letter on one side and a number on the other.")
    for i, t in enumerate(("E", "K", "4", "7")): c.rect("c%d" % i, 24 + 76 * i, 60, 62, 88, "sand", r=9); c.text("t%d" % i, 55 + 76 * i, 116, t, 34, "ink"); c.path("m%d" % i, rr(20 + 76 * i, 56, 70, 96, 12), "mint", line=4, o=0)
    c.text("r", 170, 40, "", 16, "amber"); c.text("b", 170, 200, "", 16)
    c.frame("Each card has a letter on one side and a number on the other. Someone claims: “If a card has a **vowel**, its number is **even**.”", {"r": {"text": "if vowel, then even"}})
    q2 = choice("wason", "Which cards must you turn over to check the claim “if vowel, then even”? You see E, K, 4 and 7.", ["E and 7", "E and 4", "All four"], "E might hide an odd number. 7 might hide a vowel. Nothing behind 4 or K could break the rule.", ["Turn 4: whatever letter is there, the rule survives. It doesn't say only vowels get even numbers.", "K is no vowel, so the claim says nothing about it."], pic=pic("cards", 0), after=show("m0", "m3"))
    q3 = choice("counter", "“Every prime number is odd.” How do you prove that wrong?", ["Name one: 2 is prime and even", "Check a thousand primes", "Show that most primes are odd"], "One **counterexample** kills an “every”. No number of examples can prove one.", ["If they all fit, you still know nothing for sure.", "“Most” doesn't settle “every”."])
    q4 = choice("negate", "What is the exact opposite of “all swans are white”?", ["At least one swan isn't white", "No swans are white", "All swans are black"], "It takes only one.", ["That goes too far: there could be some of each.", "The two claims could both be false."])
    q5 = tf("iff", "“If a shape is a square, it has four sides.” So a shape with four sides is a square.", False, "That's the converse. A long rectangle is the counterexample. When both directions hold, we say “if and only if”.")
    q6 = match("names", "Start from “if it's a dog, it's an animal”. Match each version.", [("If it's an animal, it's a dog", "converse (false)"), ("If it's not an animal, it's not a dog", "contrapositive (true)"), ("A cat: an animal that's no dog", "counterexample to the converse")], "Only the contrapositive comes free with the rule.", review=False)
    rule = cloze("rule", "From “if A, then B” you may conclude “if {{not B}}, then not A”. The backward version, “if B, then A”, does {{not}} follow. One {{counterexample}} is enough to break an “every”.", ["not A", "always", "example"], "Rain wets the grass. So do sprinklers.")
    back = choice("answer", "The grass is wet. Did it rain?", ["Maybe: the rule alone can't tell you", "Yes, that's what the rule says", "No, it was the sprinkler"], "Wet grass makes rain likelier. That's evidence, not proof.", ["The rule runs from rain to wet, not back.", "You can't know that either."], label="Back to the lawn", review=False)
    pool = last(
        choice("p1", "“If the battery is dead, the car won't start.” The car starts. So…", ["the battery isn't dead", "the battery is dead", "you can't tell anything"], "The contrapositive.", ["Then it wouldn't start.", "You can: a dead battery would have stopped it."]), choice("p2", "“If the battery is dead, the car won't start.” The car won't start. So…", ["the battery might be dead", "the battery must be dead", "the battery must be fine"], "It could also be out of gas.", ["That's the rule read backward.", "Nothing says that."]),
        choice("p3", "Which is a counterexample to “all birds can fly”?", ["A penguin", "An eagle", "A bat"], "A bird that can't fly.", ["It fits the claim.", "It isn't a bird."]), tf("p4", "A million examples that fit prove a claim about all numbers.", False, "The next one could fail."),
        choice("p5", "What is the opposite of “it's cold **and** wet”?", ["It's not cold, or it's not wet", "It's not cold and not wet", "It's warm"], "One failed part breaks an “and”.", ["Too strong: cold and dry would do.", "Cold and dry also counts."]), choice("p6", "“Only members may enter.” Ana entered. So…", ["Ana is a member", "Ana may not be a member", "all members entered"], "“If entered, then member.”", ["Then she'd have broken the rule.", "They may, but they needn't."]),
        choice("p7", "The contrapositive of “if it's Sunday, the shop is closed” is…", ["if the shop is open, it isn't Sunday", "if the shop is closed, it's Sunday", "if it isn't Sunday, the shop is open"], "Flip, and negate both.", ["That's the converse.", "It might also close on holidays."]))
    C.lesson("wetgrass", "The grass is wet. Did it rain?", 8, "🌧️", "After this you can tell what follows from an “if” and what only seems to.",
             [p, s, q1, c, q2, q3, q4, q5, q6, rule, back] + pool,
             cards=[("contrapositive", "From “if A, then B”, what else is certain?", "“If **not B**, then **not A**”, the contrapositive. The converse, “if B, then A”, is not."), ("counterexample", "How do you disprove a claim about every number?", "With **one counterexample**. No amount of examples can prove it, though.")])


# ------------------------------------------------------------------ 2. contradiction
def root2(C):
    p = Scene("tile", "The diagonal of a tile", "A square tile with sides of 1. Its diagonal is √2.")
    p.rect("t", 100, 34, 140, 140, "sand", r=3); p.path("d", "M100 174L240 34", "deep", line=5); p.text("a", 170, 196, "1", 18); p.text("b", 254, 110, "1", 18); p.text("c", 148, 98, "√2", 20, "ink"); p.text("r", 170, 236, "", 16, "amber")
    p.frame("A tile 1 foot on each side. By Pythagoras, its diagonal is √2 feet, about 1.414.")
    p.frame("Surely some fraction hits it exactly? 7/5 is close. 577/408 is closer. The Greeks looked hard, and then somebody proved that **no** fraction ever will.", {"r": {"text": "never? how can you know?"}})
    s = working("close", "So close", "Working: seven fifths squared is 49 over 25, just under 2. Seventeen twelfths squared is 289 over 144, just over 2.", "aim: exactly 2",
                [("(7/5)^2", "49/25 = 1.96"), ("(17/12)^2", "289/144 ≈ 2.007"), ("(577/408)^2", "≈ 2.000006")],
                [("Square 7/5 and you get 49/25. You needed 50/25.", 1), ("17/12 gives 289/144. You needed 288. Off by one again.", 2), ("You could try fractions for a lifetime. Failing a million times proves nothing. You need an **argument**.", 3)], x=136, sign="→", size=19)
    e = Scene("even", "Odd stays odd", "Even numbers make squares that divide by 4. Odd numbers have odd squares: 1, 9, 25, 49.")
    ids = table(e, "t", (92, 248), (("even", "odd"), ("2² = 4", "3² = 9"), ("4² = 16", "5² = 25"), ("6² = 36", "7² = 49")), y=52, gap=40, size=20); e.text("r", 170, 232, "", 15, "amber")
    e.frame("First, one small tool. Square an odd number, and the result is always **odd**.")
    e.frame("So if a square is **even**, the number itself must be even. (Contrapositive!)", {"r": {"text": "n² even → n even"}})
    e.frame("And an even number is 2 × something, so its square is **4 × something**.", {"r": {"text": "(2k)² = 4k²"}})
    q1 = choice("evenq", "n² is even. What do you know about n?", ["n is even", "n is odd", "Nothing"], "If n were odd, n² would be odd.", ["3² is 9: odd.", "Odd numbers have odd squares, so n can't be one."])
    w = Scene("proof", "Suppose there were one", "The proof: suppose √2 = a over b, fully simplified. Then a² = 2b², so a is even. Write a = 2k. Then b² = 2k², so b is even too. But then a over b could be simplified. Contradiction.")
    ls = [("√2 = a/b, simplified", "amber"), ("a² = 2b²", None), ("so a is even: a = 2k", "mint"), ("4k² = 2b²,  so b² = 2k²", None), ("so b is even too", "mint"), ("both even? not simplified!", "coral")]
    for i, (t, c) in enumerate(ls): w.text("l%d" % i, 170, 42 + 38 * i, t, 19, c, o=None if i == 0 else 0)
    w.frame("Now the trick. **Pretend** a fraction does it: √2 = a/b, simplified as far as it goes. Then follow where that leads.")
    w.frame("Square both sides and multiply by b²: a² = 2b². That's even, so **a is even**. Call it 2k.", show("l1", "l2"))
    w.frame("Put 2k in: 4k² = 2b². Halve it: b² = 2k². Also even, so **b is even** too.", show("l3", "l4"))
    w.frame("But if both are even, the fraction could have been simplified, and we said it couldn't. The pretending led to nonsense, so it was **false**. No such fraction exists.", show("l5"))
    q2 = order("steps", "Put the proof in order.", ["Suppose √2 = a/b, fully simplified", "Then a² = 2b², so a is even", "Then b² is even, so b is even", "Both even: a/b wasn't simplified. Contradiction"], "Assume it, follow it, hit a wall.")
    q3 = choice("name", "What makes this a **proof by contradiction**?", ["It assumes the opposite and reaches something impossible", "It checks so many cases that none is left out", "It shows that two mathematicians disagree"], "If the opposite can't be true, the claim must be.", ["It checks none.", "The clash is between two statements, not two people."])
    q4 = choice("ladder", "“There is a largest whole number.” Assume it, and call it N. What breaks it?", ["N + 1 is larger", "N − 1 is smaller", "N might be odd"], "Contradiction in one step.", ["That's fine: smaller ones are allowed.", "Odd or even, it's still a number."])
    n = Scene("line", "Two kinds of numbers", "A number line from 0 to 4 with fractions such as one half and 15/4, and the irrational numbers √2, e and π.")
    X = n.numline("n", 0, 4, y=130, zero=False)
    for i, (v, t, c, up) in enumerate(((.5, "½", "mint", 1), (2.25, "9/4", "mint", 1), (3.75, "15/4", "mint", 1), (math.sqrt(2), "√2", "amber", 0), (math.e, "e", "amber", 0), (math.pi, "π", "amber", 0))): n.ball("b%d" % i, X(v), 130, 7, c, o=None if up else 0); n.text("t%d" % i, X(v), 108, t, 17, c, o=None if up else 0)
    n.text("r", 170, 214, "fractions: rational", 16, "mint"); n.text("q", 170, 240, "", 16, "amber")
    n.frame("Numbers that are fractions are **rational**. Their decimals end or repeat: 1/4 = 0.25, 1/3 = 0.333…")
    n.frame("√2 is **irrational**, and so are π and e. Their decimals go on forever and never fall into a repeating pattern.", mg(show("b3", "b4", "b5", "t3", "t4", "t5"), {"q": {"text": "never a fraction: irrational"}}))
    q5 = choice("which", "Which of these is **rational**?", ["√16", "√2", "π"], "√16 is just 4, or 4/1.", ["We just proved it isn't.", "Its decimals never repeat."])
    rule = cloze("rule", "Proof by {{contradiction}}: assume the {{opposite}}, follow it until something impossible turns up, and conclude the assumption was {{false}}.", ["induction", "answer", "true"], "The wall is the proof.")
    back = choice("answer", "Why can't √2 be a fraction?", ["Its top and bottom would always both be even", "Its decimals go on forever, so it can't be one", "Nobody has found the right fraction yet"], "However far you simplify, both would be even again.", ["1/3 has endless decimals too, and it's a fraction.", "It's settled: there's none to find."], label="Back to the tile", review=False)
    pool = last(
        tf("p1", "0.333… goes on forever, so it can't be a fraction.", False, "It repeats: it's 1/3."), choice("p2", "Which is irrational?", ["√5", "√25", "0.25"], "25 and 0.25 come out even: 5 and 1/4. 5 isn't a perfect square.", ["That's 5.", "That's 1/4."]), choice("p3", "Is 1,234,567² odd or even?", ["Odd", "Even", "You have to work it out"], "An odd number's square is odd.", ["Only even numbers have even squares.", "The last digit is enough: 7 × 7 ends in 9."]),
        choice("p4", "To prove “no one has been to Mars” by contradiction, you start with…", ["“Suppose someone has”", "“Suppose no one has”", "a list of astronauts"], "Assume the opposite.", ["That assumes what you want to prove.", "Checking a list is a different method."]), inp("p5", "(3/2)² = 9/4 misses 2 = 8/4. By how many quarters?", 1, "Off by one again."),
        choice("p6", "Sudoku solvers say: “If this were a 5, the row would have two 5s. So it isn't.” That is…", ["proof by contradiction", "a counterexample", "a guess"], "Assume, hit a wall, rule it out.", ["A counterexample breaks an “every”.", "It's certain."]), choice("p7", "4k² is always a multiple of…", ["4", "8", "k³"], "Whatever k is.", ["Not for k = 1.", "4 isn't always divisible by k."]))
    C.lesson("root2", "Why can no fraction be √2?", 9, "🟧", "After this you can prove something impossible by pretending it's true.",
             [p, s, e, q1, w, q2, q3, q4, n, q5, rule, back] + pool,
             cards=[("contradiction", "How does a proof by contradiction work?", "**Assume the opposite** and follow it until something impossible appears. So the opposite was false."), ("irrational", "What does it mean that √2 is irrational?", "It's **not a fraction** of whole numbers. Its decimals never end and never repeat.")])


# ------------------------------------------------------------------ 3. induction
def dominoes(C):
    p = Scene("row", "An endless row", "A row of dominoes running off to the right. The first one tips and the rest follow.")
    for i in range(9): p.rect("d%d" % i, 26 + 34 * i, 90, 12, 72, "sky" if i else "amber", r=3)
    p.path("f", "M10 164H334", "slate", line=3); p.text("e", 326, 130, "…", 24); p.text("r", 170, 216, "", 16, "amber")
    p.frame("An endless row of dominoes. You want to be sure that **every single one** falls. You can't watch forever.")
    p.frame("What do you need to check? Just two things.", {"r": {"text": "two checks, endless dominoes"}})
    c = Scene("trap", "Patterns can lie", "Dots on a circle joined by lines cut it into regions: 2 dots 2, 3 dots 4, 4 dots 8, 5 dots 16, and 6 dots 31, not 32.")
    ang = (90, 23, -37, -98, 172, 141)
    c.path("ci", circle(96, 116, 78), "slate", line=2.5)
    pt = [(96 + 78 * math.cos(math.radians(a)), 116 - 78 * math.sin(math.radians(a))) for a in ang]
    c.path("ln", "".join(seg(pt[i], pt[j]) for i in range(6) for j in range(i + 1, 6)), "mint", line=1.6); c.dots("dt", [[f1(a), f1(b)] for a, b in pt], 6, 6, "amber")
    for i, t in enumerate(("2 dots → 2 pieces", "3 dots → 4", "4 dots → 8", "5 dots → 16", "6 dots → ?")): c.text("l%d" % i, 200, 58 + 30 * i, t, 16, "amber" if i == 4 else None, anchor="start")
    c.frame("Why bother with proof? Put dots on a circle, join them all, and count the pieces: 2, 4, 8, 16. So 6 dots give 32, surely.")
    c.frame("Count them: **31**. The pattern looked perfect and was wrong. A few cases are never enough.", {"l4": {"text": "6 dots → 31!"}})
    o = Scene("odd", "Odd numbers build squares", "A 4 by 4 square of dots, built from corners of 1, 3, 5 and 7 dots.")
    cols = ("amber", "sky", "sand", "mint", "coral")
    for k in range(5): o.dots("k%d" % k, [[60 + 34 * k, 40 + 34 * j] for j in range(k + 1)] + [[60 + 34 * j, 40 + 34 * k] for j in range(k)], 2 * k + 1, 11, cols[k], o=None if k < 3 else 0)
    o.text("a", 292, 74, "1 + 3 + 5", 16); o.text("b", 292, 102, "= 9 = 3²", 17, "amber"); o.text("r", 170, 246, "", 15, "mint")
    o.ids["a"]["x"], o.ids["b"]["x"] = 284, 284
    o.frame("Try this one: 1 + 3 + 5 = 9, which is 3². Do the first n odd numbers **always** add up to n²?")
    o.frame("Add the next odd number, 7. It fits around the corner: 3 on one side, 3 on the other, 1 in the corner. Now it's 4².", mg(show("k3"), {"a": {"text": "1 + 3 + 5 + 7"}, "b": {"text": "= 16 = 4²"}}))
    o.frame("That works at **any** size: around an n × n square go n + n + 1 = 2n + 1 dots, exactly the next odd number.", mg(show("k4"), {"a": {"text": "+ 9"}, "b": {"text": "= 25 = 5²"}, "r": {"text": "n² + (2n + 1) = (n + 1)²"}}))
    i_ = Scene("two", "The two checks", "Two cards. First: the first domino falls. Second: each falling domino knocks over the next.")
    i_.chip("a", 30, 40, 280, 54, "1. The first one falls", "amber", 18); i_.chip("b", 30, 112, 280, 54, "2. Each one knocks over the next", "sky", 18, o=0); i_.text("r", 170, 214, "", 17, "mint")
    i_.frame("That's a proof, in two checks. The **first** case holds: 1 = 1².")
    i_.frame("And **if** it holds for some n, it holds for n + 1. We didn't check any n in particular. We showed the push gets passed on.", show("b", "bt"))
    i_.frame("Together they cover every number: 1 gives 2, 2 gives 3, and so on without end. It's called **induction**.", {"r": {"text": "so all of them fall"}})
    q1 = inp("odds", "What do the first 10 odd numbers add up to: 1 + 3 + … + 19?", 100, "10².", mistakes=[{"answer": 361, "feedback": "Count how many numbers there are, not the last one: ten of them."}])
    q2 = choice("missing", "A proof shows that if it works for n, it works for n + 1. It forgets something. What?", ["Checking that it works for the first number", "Checking that it works for the last number", "Checking a million cases"], "A row of dominoes that nobody pushes just stands there.", ["There is no last number.", "The passing-on step already covers them."])
    q3 = choice("stamps", "With 3-cent and 5-cent stamps you can make 8, 9 and 10 cents. Why can you make every amount from there on?", ["Add a 3-cent stamp to reach the next three, and so on", "Every number is a multiple of 3 or 5", "Bigger numbers are always easier"], "8, 9, 10 → 11, 12, 13 → … Three first dominoes, each knocking over the one three places on.", ["11 is neither, but 8 + 3 works.", "That's a feeling. The 3-cent step is the reason."])
    w = working("sum", "The sum to n", "Working: 1 to n adds to n times n + 1 over 2. Adding n + 1 gives n + 1 times n + 2 over 2: the same rule one step on.", "1 + 2 + … + n = n(n + 1) ÷ 2",
                [("n = 1", "1 × 2 ÷ 2 = 1, true"), ("add (n + 1)", "n(n + 1)/2 + (n + 1)"), ("", "(n + 1)(n + 2)/2")],
                [("Another famous one: 1 + 2 + … + n. For n = 1 the rule gives 1. The first domino falls.", 1), ("Suppose it works for n. Add the next number, n + 1.", 2), ("Both parts have n + 1 in them. Take it out, and you get the same rule with n + 1 in place of n. The push is passed on.", 3)], x=126, sign="→", size=18)
    q4 = inp("gauss", "What is 1 + 2 + 3 + … + 20?", 210, "20 × 21 ÷ 2 = 210.", mistakes=[{"answer": 200, "feedback": "Times n + 1, not n: 20 × 21 ÷ 2."}, {"answer": 420, "feedback": "Halve it."}])
    q5 = inp("tower", "The Tower of Hanoi puzzle takes 1 move for 1 disk. Each extra disk takes twice as many moves, plus 1. How many moves for 5 disks?", 31, "1, 3, 7, 15, 31: always one less than a power of 2.", mistakes=[{"answer": 32, "feedback": "One less: 2⁵ − 1."}])
    rule = cloze("rule", "Induction: show that the {{first}} case holds, and that {{if}} it holds for n, it holds for {{n + 1}}. Then it holds for every whole number.", ["last", "because", "n − 1"], "Push the first. Pass it on.")
    back = choice("answer", "How can you be sure that all of the endless dominoes fall?", ["The first falls, and each knocks over the next", "The first hundred fell, so the rest will too", "They're all the same size and weight"], "Two checks cover infinitely many.", ["6 dots on a circle: a pattern can break.", "That doesn't tell you that they reach each other."], label="Back to the dominoes", review=False)
    pool = last(
        inp("p1", "What do the first 6 odd numbers add up to?", 36, "6²."), inp("p2", "What is 1 + 2 + … + 9?", 45, "9 × 10 ÷ 2."), choice("p3", "“All horses have the same color: it's true for 1 horse, and I assume it for the rest.” What's missing?", ["The step from n to n + 1", "The first case, one horse", "Testing many more horses"], "Assuming it for all is just the claim again.", ["One horse does match itself.", "Counting horses won't give a reason."]),
        inp("p4", "You climb a ladder. You can reach the third rung, and from any rung the next. What's the lowest rung you're **sure** to reach?", 3, "The first domino is rung 3."), tf("p5", "If a rule holds for n = 1, 2, 3 and 4, it holds for every n.", False, "Think of the 31 pieces."), inp("p6", "8 people each shake hands once with every other: 7 + 6 + … + 1. How many handshakes?", 28, "7 × 8 ÷ 2."),
        choice("p7", "In induction, you assume the claim for n in order to…", ["show that n + 1 follows", "avoid proving anything", "show that n is large"], "It's an “if”: the push from one to the next.", ["You still have to show the step.", "n can be anything."]))
    C.lesson("dominoes", "How do you prove something for every number?", 10, "🁢", "After this you can prove a rule for infinitely many numbers with two checks.",
             [p, c, o, i_, q1, q2, q3, w, q4, q5, rule, back] + pool,
             cards=[("induction", "What are the two parts of a proof by induction?", "**The first case holds**, and **if n holds, n + 1 holds**. Push the first domino, and each one knocks over the next."), ("odd-sum", "What do the first n odd numbers add up to?", "**n².** Each odd number wraps around the corner of the last square: 1 + 3 + 5 + 7 = 16.")])


# ------------------------------------------------------------------ 4. modular arithmetic
def clock(C):
    DAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
    def ring(sc, n, labs, cx=118, cy=122, r=78, size=15, p="n"):
        P_ = [(cx + r * math.sin(2 * math.pi * i / n), cy - r * math.cos(2 * math.pi * i / n)) for i in range(n)]
        sc.path(p + "c", circle(cx, cy, r), "slate", line=2.5)
        for i, (x, y) in enumerate(P_): sc.ball("%s%d" % (p, i), x, y, 19, "deep", text=labs[i], size=size)
        return P_
    p = Scene("week", "100 days from now", "Seven days around a circle, with a marker on Tuesday.")
    P_ = ring(p, 7, DAYS, size=13); p.path("h", circle(P_[2][0], P_[2][1], 23), "amber", line=4); p.text("r", 284, 110, "", 16, "amber"); p.text("q", 284, 134, "", 16, "amber")
    p.frame("Today is **Tuesday**. Your visa runs out in 100 days. What day of the week is that?")
    p.frame("Counting around the week takes a hundred steps. You need only **two**.", {"r": {"text": "+ 100 days"}, "q": {"text": "= ?"}})
    s = Scene("wrap", "Whole weeks don't matter", "Working: 100 is 14 weeks and 2 days, so the day moves on by 2: Tuesday to Thursday.")
    P_ = ring(s, 7, DAYS, size=13); s.path("h", circle(0, 0, 23), "amber", line=4, x=f1(P_[2][0]), y=f1(P_[2][1])); s.text("a", 216, 76, "100 = 14 × 7 + 2", 15, anchor="start"); s.text("b", 216, 106, "100 ≡ 2 (mod 7)", 15, "mint", anchor="start", o=0); s.text("c", 216, 136, "Tue + 2 = Thu", 15, "amber", anchor="start", o=0)
    for k in "abc": s.ids[k]["x"] = 218
    s.frame("Every 7 days you're back where you started. So throw away whole weeks: 100 is 14 weeks and **2** days.")
    s.frame("Only the **remainder** counts. We write 100 ≡ 2 (mod 7): “100 and 2 land on the same spot of a 7-clock”.", show("b"))
    s.frame("Two steps from Tuesday: **Thursday**.", mg(show("c"), {"h": {"x": f1(P_[4][0]), "y": f1(P_[4][1])}}))
    q1 = inp("mod", "What is the remainder of 45 divided by 7?", 3, "45 = 6 × 7 + 3.", mistakes=[{"answer": 6, "feedback": "That's how many whole sevens. What's left over?"}])
    q2 = choice("train", "It's 9 o'clock. What will a 12-hour clock show 40 hours from now?", ["1", "9", "4"], "40 = 3 × 12 + 4, and 9 + 4 = 13, which is 1.", ["That needs a multiple of 12.", "4 is how far you move on, starting from 9."])
    q3 = inp("year", "A normal year has 365 days = 52 weeks and some extra. By how many weekdays does your birthday move each normal year?", 1, "52 × 7 = 364, leaving 1. (In a leap year, 2.)")
    m = working("mult", "Shrink first, then multiply", "Working on a 7-clock: 100 × 100 shrinks to 2 × 2 = 4.", "100 × 100 on a 7-clock",
                [("100", "2"), ("100 × 100", "2 × 2 = 4"), ("check", "7 × 1,428 + 4")],
                [("The best part: you can shrink numbers **before** you add or multiply.", 1), ("100 is 2 on this clock, so 100 × 100 is just 4.", 2), ("It checks out. Computers use this to keep giant numbers small.", 3)], x=140, sign="→")
    l = Scene("last", "The last digit of 7¹⁰⁰", "The last digits of powers of 7 go around in a ring: 7, 9, 3, 1, then 7 again.")
    Q_ = ring(l, 4, ("1", "7", "9", "3"), cx=104, cy=122, r=66, size=20, p="k"); l.text("a", 200, 74, "7, 49, 343, 2,401…", 14, anchor="start"); l.text("b", 204, 110, "7 → 9 → 3 → 1", 17, "mint", anchor="start", o=0); l.text("c", 204, 146, "100 = 25 × 4", 16, anchor="start", o=0); l.text("d", 204, 178, "last digit: 1", 17, "amber", anchor="start", o=0)
    l.frame("The last digit is the remainder when you divide by 10. What's the last digit of 7 × 7 × … × 7, a hundred sevens?")
    l.frame("Follow just the last digits: 7, 9, 3, 1, and then 7 again. They go around in **fours**.", show("b"))
    l.frame("100 is a whole number of fours, so it ends on the fourth stop: **1**. That number has 85 digits, and you know the last one.", show("c", "d"))
    q4 = inp("last2", "Last digits of powers of 2 go 2, 4, 8, 6, 2, 4… What is the last digit of " + P(2, 10) + "?", 4, "10 = 2 × 4 + 2, so the second stop: 4. (It's 1,024.)", mistakes=[{"answer": 8, "feedback": "The third stop. Ten leaves a remainder of 2."}])
    q5 = choice("nine", "A number divides by 9 exactly when its digits add up to a multiple of 9. Why?", ["10, 100 and 1,000 all leave a remainder of 1", "9 is the biggest digit", "It's a coincidence nobody can explain"], "So 4,527 ≡ 4 + 5 + 2 + 7 = 18 ≡ 0 (mod 9).", ["True, but it doesn't explain it.", "Shrink first: 10 ≡ 1 (mod 9), so 100 ≡ 1 × 1."])
    q6 = choice("isbn", "Barcodes and card numbers end in a check digit, chosen so that a certain sum has remainder 0 when divided by 10. What is it for?", ["It catches typing mistakes", "It hides the number", "It makes the number longer to guess"], "Mistype one digit, and the remainder comes out wrong.", ["Anyone can work it out.", "It's fixed by the others, so it adds nothing to guess."], review=False)
    rule = cloze("rule", "Two numbers are the same “mod 7” if they leave the same {{remainder}} when divided by 7. You may {{shrink}} numbers to it before adding or {{multiplying}}.", ["quotient", "double", "dividing"], "Arithmetic on a circle.")
    back = choice("answer", "Today is Tuesday. What day is it in 100 days?", ["Thursday", "Tuesday", "Wednesday"], "100 leaves 2.", ["That needs a multiple of 7, like 98.", "One step short: 100 = 98 + 2."], label="Back to the visa", review=False)
    pool = last(
        inp("p1", "What is 50 mod 8, the remainder of 50 ÷ 8?", 2, "48 + 2."), choice("p2", "It's Friday. What day is it in 30 days?", ["Sunday", "Saturday", "Friday"], "30 = 28 + 2.", ["29 days would do that.", "28 days would."]), inp("p3", "A baby sleeps at 10 p.m. for 8 hours. At what hour does it wake (a.m.)?", 6, "10 + 8 = 18, minus 12."),
        choice("p4", "Which of these divides by 9?", ["2,718", "2,719", "3,333"], "2 + 7 + 1 + 8 = 18.", ["19 isn't a multiple of 9.", "12 isn't a multiple of 9."]), inp("p5", "What is the last digit of 13 × 27?", 1, "3 × 7 = 21."),
        choice("p6", "The seats of a Ferris wheel are numbered 0 to 11. From seat 5, move on by 100 seats. Where are you?", ["Seat 9", "Seat 4", "Seat 1"], "100 = 96 + 4, and 5 + 4 = 9.", ["That's the remainder. Add it to 5.", "Check: 100 ÷ 12 leaves 4."]), tf("p7", "On a 10-clock, 7 + 5 = 2.", True, "12 leaves 2."))
    C.lesson("clock", "What day is it in 100 days?", 9, "🗓️", "After this you can do arithmetic with remainders, and find the last digit of a giant number.",
             [p, s, q1, q2, q3, m, l, q4, q5, q6, rule, back] + pool,
             cards=[("modular", "What does 100 ≡ 2 (mod 7) mean?", "100 and 2 leave the **same remainder** when divided by 7. In 100 days it's the weekday 2 days on."), ("mod-shrink", "How do you find the last digit of a huge power?", "Follow only the **last digits**. They repeat in a cycle: for 7 it's 7, 9, 3, 1.")])


# ------------------------------------------------------------------ 5. primes
def primes(C):
    isp = lambda n: n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
    p = Scene("grid", "Fewer and fewer", "The numbers 1 to 50 in rows of ten with the primes lit up. They thin out.")
    for n in range(1, 51): p.ball("n%d" % n, 35 + 30 * ((n - 1) % 10), 44 + 34 * ((n - 1) // 10), 13, "mint" if isp(n) else "slate", text=str(n), size=12)
    p.text("r", 170, 236, "", 16, "amber")
    p.frame("A **prime** divides only by 1 and itself: 2, 3, 5, 7, 11… There are 25 below 100, but only 14 between 900 and 1,000, and they keep thinning out.")
    p.frame("Do they ever **stop**? Is there a last one? You can't check them all.", {"r": {"text": "is there a last prime?"}})
    f = Scene("tree", "Every number is built from primes", "60 splits into 6 and 10, then into 2, 3, 2 and 5.")
    for a, b in (((170, 48), (110, 108)), ((170, 48), (230, 108)), ((110, 108), (76, 168)), ((110, 108), (142, 168)), ((230, 108), (198, 168)), ((230, 108), (264, 168))): f.path("l%d_%d" % (a[0], b[0]), seg(a, b), "slate", line=2.5)
    f.ball("a", 170, 48, 20, "sand", text="60", size=17); f.ball("b", 110, 108, 18, "sand", text="6", size=17); f.ball("c", 230, 108, 18, "sand", text="10", size=17)
    for i, (x, t) in enumerate(((76, 2), (142, 3), (198, 2), (264, 5))): f.ball("p%d" % i, x, 168, 18, "mint", text=str(t), size=17)
    f.text("r", 170, 230, "60 = 2 × 2 × 3 × 5", 17, "amber")
    f.frame("Break up any number, and keep breaking. You always end at primes: 60 = 2 × 2 × 3 × 5.")
    f.frame("Start with 4 × 15 instead, and you get the **same** primes. Primes are the atoms of numbers.")
    q1 = inp("factor", "84 = 2 × 2 × 3 × ? Which prime is missing?", 7, "2 × 2 × 3 = 12, and 84 ÷ 12 = 7.")
    e = Scene("euclid", "Euclid's trick", "Working: multiply all the primes on the list and add 1. The result leaves remainder 1 for each of them, so its prime factors aren't on the list.")
    ls = [("the whole list: 2, 3, 5, 7", "mint"), ("2 × 3 × 5 × 7 + 1 = 211", None), ("211 ÷ 2, 3, 5 or 7: remainder 1", None), ("so 211 needs a prime that's not listed", "amber")]
    for i, (t, c) in enumerate(ls): e.text("l%d" % i, 170, 56 + 46 * i, t, 18, c, o=None if i == 0 else 0)
    e.frame("Suppose someone hands you a list and says: “These are **all** the primes.” Say it's 2, 3, 5 and 7.")
    e.frame("Multiply them all and add **1**: 211.", show("l1"))
    e.frame("Divide 211 by any prime on the list, and 1 is left over. None of them fits.", show("l2"))
    e.frame("But every number is built from primes. So 211 is made from one that's **missing** from the list. That works for any list, however long. The primes never end.", show("l3"))
    q2 = inp("next", "Someone claims 2, 3 and 5 are all the primes. Use Euclid's trick. What number breaks the claim?", 31, "2 × 3 × 5 + 1 = 31. It's prime itself.", mistakes=[{"answer": 30, "feedback": "Add 1. That's what spoils every division."}])
    q3 = choice("notalways", "2 × 3 × 5 × 7 × 11 × 13 + 1 = 30,031 = 59 × 509. It isn't prime! Does that ruin the proof?", ["No: 59 and 509 aren't on the list either", "Yes: the number must be prime", "Yes: the sum was wrong"], "The proof promises a new prime **somewhere in it**, not that the number is prime.", ["The proof never says that.", "It's right. Check: 59 × 509 = 30,031."])
    c = Scene("lock", "Easy forward, hard backward", "Two primes multiply into a big number with one click. Splitting the big number back takes ages.")
    c.chip("a", 20, 52, 84, 42, "prime", "mint", 16); c.chip("b", 20, 120, 84, 42, "prime", "mint", 16); c.chip("n", 216, 82, 106, 48, "big number", "sand", 16); c.arrow("f", 116, 90, 88, 0, "leaf"); c.text("ft", 160, 78, "instant", 14, "leaf"); c.arrow("g", 204, 124, -88, 0, "coral", o=0); c.text("gt", 160, 150, "ages", 14, "coral", o=0); c.text("r", 170, 214, "", 15, "amber")
    c.frame("What are primes good for? Multiply two of them, 300 digits each. A phone does it in an instant.")
    c.frame("Now go backward: here's the product, find the two primes. With every computer on Earth, it would take longer than the age of the universe.", show("g", "gt"))
    c.frame("So you can publish the big number to **lock** messages, and keep the primes to **open** them. This idea, RSA, has protected websites and cards for decades.", {"r": {"text": "anyone can lock, only you can open"}})
    k = working("toy", "A toy lock", "Working on a 33-hour clock: the message 2 is cubed to 8 to lock it. To open, 8 to the seventh power comes back to 2.", "cube to lock, 7th power to open",
                [("message", "2"), ("lock", "2^3 = 8"), ("open", "8^7 → 2")],
                [("A toy version: 33 = 3 × 11. Everyone knows 33 and the lock, “cube it”.", 1), ("Your friend sends 2 as 2 × 2 × 2 = 8.", 2), ("You raise 8 to the 7th power, and on a 33-clock it's 2 again. To find that 7, you need to know the 3 and the 11.", 3)], x=140, sign="→", size=19)
    q4 = choice("break", "What would break this kind of lock?", ["A fast way to factor huge numbers", "A faster way to multiply primes", "Running out of large primes"], "A large quantum computer could do it one day, so new locks are already being rolled out.", ["Multiplying is already easy. That's the forward direction.", "They never run out. You just proved it."])
    q5 = inp("toyq", "On the 33-clock, lock the message 4 by cubing it. 4 × 4 × 4 = 64. What is sent?", 31, "64 − 33 = 31.", mistakes=[{"answer": 64, "feedback": "It's a 33-clock: take off 33."}], review=False)
    rule = cloze("rule", "Every whole number from 2 up is a product of {{primes}}, in one way only. Multiply any list of primes and add {{1}}, and you find a new one. So they {{never}} run out.", ["squares", "2", "slowly"], "A proof over 2,000 years old.")
    back = choice("answer", "Is there a last prime?", ["No: any list of primes leaves one out", "Yes, but it's too big to find", "Nobody knows"], "Euclid settled it around 300 BC.", ["The trick beats every list, however long.", "This one is known. Whether pairs like 11 and 13 run out is still open."], label="Back to the list", review=False)
    pool = last(
        choice("p1", "Which of these is prime?", ["37", "39", "51"], "39 = 3 × 13 and 51 = 3 × 17.", ["3 × 13.", "3 × 17."]), inp("p2", "What is the only even prime?", 2, "Every other even number divides by 2."), inp("p3", "What is the largest prime factor of 90?", 5, "2 × 3 × 3 × 5."),
        choice("p4", "Why isn't 1 counted as a prime?", ["Then 6 = 2 × 3 = 1 × 2 × 3 = …, with no single way to build it", "It's too small to matter", "It divides by 2"], "It would spoil “in one way only”.", ["Size isn't the reason: 2 is prime.", "It doesn't."]), tf("p5", "2 × 3 × 5 × 7 + 1 divides by 5.", False, "It leaves a remainder of 1."),
        choice("p6", "To check whether 101 is prime, which numbers do you need to try?", ["2, 3, 5 and 7", "Every number up to 100", "Only 2 and 3"], "Any bigger factor would pair with one below √101, about 10.", ["If 101 = a × b, one of them is under 11.", "5 and 7 could divide it too."]), inp("p7", "Two bells ring together now, one every 4 minutes and one every 6. After how many minutes do they next ring together?", 12, "4 = 2 × 2 and 6 = 2 × 3, so 2 × 2 × 3."))
    C.lesson("primes", "Do prime numbers ever run out?", 10, "🔑", "After this you can prove that primes never end, and say how they lock a message.",
             [p, f, q1, e, q2, q3, c, k, q4, q5, rule, back] + pool,
             cards=[("primes-endless", "How did Euclid show that primes never run out?", "Take any list, **multiply it and add 1**. No prime on the list divides that, so some prime is missing from the list."), ("factoring-lock", "Why can a product of two huge primes lock a message?", "Multiplying is **easy**, but splitting the product back is **hopelessly slow**. Only the owner knows the two primes.")])


# ------------------------------------------------------------------ 6. graph theory
def bridges(C):
    def town(sc):
        sc.path("rv", "M8 74C60 60 90 92 120 78Q170 52 214 78C250 96 290 84 332 92V118C290 108 262 118 226 124Q214 140 226 156C262 150 292 158 332 150V176C290 184 254 174 214 176Q170 206 120 176C90 164 60 188 8 174V148C56 160 84 140 108 146Q94 126 108 108C84 102 56 88 8 100Z", "deep")
        return ((170, 38), (170, 214), (170, 126), (290, 134))
    p = Scene("map", "Seven bridges", "A river with an island in the middle: two banks and two more pieces of land, joined by seven bridges.")
    town(p); p.path("il", "M118 126A52 29 0 1 1 222 126A52 29 0 1 1 118 126Z", "leaf"); br = [(140, 56, 140, 100), (196, 56, 196, 100), (140, 152, 140, 196), (196, 152, 196, 196), (208, 126, 250, 130), (290, 66, 290, 122), (290, 146, 290, 196)]
    for i, (a, b, c, d) in enumerate(br): p.path("b%d" % i, seg((a, b), (c, d)), "sand", line=9)
    for i, (t, x, y) in enumerate((("north", 60, 44), ("south", 60, 212), ("island", 168, 131), ("east", 318, 139))): p.text("t%d" % i, x, y, t, 14, "ink" if t == "island" else None)
    p.text("r", 170, 248, "", 15, "amber")
    p.frame("The old city of Königsberg had 7 bridges. On Sundays people tried to find a walk that crossed **each bridge exactly once**.")
    p.frame("Nobody ever managed it. In 1736 Leonhard Euler showed why, without setting foot in the city.", {"r": {"text": "each bridge once?"}})
    N = {"N": (110, 44), "S": (110, 204), "I": (110, 124), "E": (240, 124)}
    def net(sc, nums=False):
        for i, d in enumerate(("M110 44Q70 84 110 124", "M110 44Q150 84 110 124", "M110 204Q70 164 110 124", "M110 204Q150 164 110 124", "M110 124H240", "M110 44Q210 50 240 124", "M110 204Q210 198 240 124")): sc.path("e%d" % i, d, "sand", line=4)
        for k, (x, y) in N.items(): sc.ball(k, x, y, 17, "mint", text=k, size=16)
    s = Scene("net", "Throw away everything else", "The city as four dots and seven lines. North, south and east have 3 lines each and the island has 5.")
    net(s); s.text("r", 180, 246, "", 15, "amber")
    s.frame("Streets, distances and shapes don't matter. Only what connects to what. Shrink each piece of land to a **dot** and each bridge to a **line**.")
    s.frame("This is a **graph**, in the network sense. (Same word as for curves, different thing.) Now think about passing **through** a dot.")
    s.frame("Each visit uses two lines: one in, one out. So every dot you just pass through needs an **even** number of lines.")
    s.frame("Count them: 3, 3, 3 and 5. **All four** are odd.", {"N": {"text": "3"}, "S": {"text": "3"}, "E": {"text": "3"}, "I": {"text": "5"}, "r": {"text": "four odd dots"}})
    s.frame("Only the start and the end may be odd: you leave once more, or arrive once more. That's at most **two** odd dots. Four is too many, so the walk is impossible.")
    q1 = choice("one", "You start and finish at **different** dots and use every line once. Which dots may have an odd number of lines?", ["Only the first and the last", "Any of them", "None"], "In the middle, every way in needs a way out.", ["A middle dot with 3 lines would trap you.", "None is right only if you end where you began."])
    q2 = choice("fix", "Königsberg adds one bridge, from north to south. Now north and south have 4 lines, the island 5, the east 3. Is the walk possible?", ["Yes, but only starting at an odd dot", "No, because some dots are still odd", "Yes, starting anywhere you like"], "Two odd dots left: the island and the east.", ["Two are allowed: the start and the end.", "Start somewhere even, and you'll get stuck."])
    h = Scene("house", "The little house", "A house drawn as five dots: a square with both diagonals and a roof. The two bottom corners have 3 lines, the others 4 or 2.")
    V = {"a": (110, 200), "b": (230, 200), "c": (230, 104), "d": (110, 104), "t": (170, 44)}
    for i, (u, v) in enumerate(("ab", "bc", "cd", "da", "ac", "bd", "dt", "ct")): h.path("l%d" % i, seg(V[u], V[v]), "sky", line=4)
    for k, (x, y) in V.items(): h.ball(k, x, y, 15, "mint", text="", size=15)
    h.text("r", 170, 246, "", 16, "amber")
    h.frame("The classic puzzle: draw this house without lifting your pen or going over a line twice.")
    h.frame("Count the lines at each dot. Only the two bottom corners are **odd**. So it works, if you **start** at one of them.", {"a": {"text": "3"}, "b": {"text": "3"}, "c": {"text": "4"}, "d": {"text": "4"}, "t": {"text": "2"}, "r": {"text": "start at a bottom corner"}})
    q3 = choice("envelope", "A square with both diagonals, no roof: four corners with 3 lines each. Can you draw it in one stroke?", ["No: four odd corners", "Yes, from any corner", "Yes, from the middle"], "At most two may be odd. (The lines' crossing in the middle has 4, so it's even.)", ["Try it: one line is always left over.", "The middle is even, but the corners aren't."])
    q4 = inp("shake", "In a graph with 5 dots, the dots have 2, 3, 3, 4 and 4 lines. How many lines are there in all?", 8, "The total is 16, and each line has two ends: 16 ÷ 2 = 8.", mistakes=[{"answer": 16, "feedback": "Each line gets counted at both of its ends."}])
    q5 = tf("party", "At any party, the number of people who shook an odd number of hands is even.", True, "All the counts add up to twice the number of handshakes, which is even. An odd number of odd counts couldn't do that.")
    q6 = choice("use", "Which question is about a graph of dots and lines?", ["How few friendships link you to a stranger", "How long a building's shadow is at noon", "How fast a cup of coffee cools down"], "People are dots, friendships are lines. Maps, the web and power grids work the same way.", ["That's similar triangles.", "That's a differential equation."], review=False)
    rule = cloze("rule", "A walk that uses every line once must enter and leave each dot in {{pairs}}. So at most {{two}} dots may have an {{odd}} number of lines: the start and the end.", ["circles", "four", "even"], "Count the ends, not the routes.")
    back = choice("answer", "Why can't anyone walk Königsberg's seven bridges once each?", ["All four pieces of land have an odd number of bridges", "Seven is an odd number of bridges", "The right route hasn't been found yet"], "Only two may be odd.", ["The house has 8 lines, but a triangle has 3, and that works.", "Euler proved that there isn't one."], label="Back to the bridges", review=False)
    pool = last(
        choice("p1", "Can you draw a triangle in one stroke, ending where you began?", ["Yes: every corner has 2 lines", "No: it has 3 lines", "Only from the top"], "All even, so any start works.", ["The number of lines doesn't matter. The corners do.", "All corners are alike."]), inp("p2", "6 cities, with a direct flight between every two. How many routes?", 15, "6 × 5 ÷ 2."),
        choice("p3", "A mail carrier wants to walk every street exactly once and end back at the start. Each crossing must have…", ["an even number of streets", "an odd number of streets", "exactly 4 streets"], "In and out, in pairs.", ["That would trap the carrier.", "2 or 6 would do too."]), inp("p4", "A graph has 10 lines. What do the line counts of all its dots add up to?", 20, "Each line counts twice."),
        tf("p5", "A subway map is a good graph even though its distances are wrong.", True, "Only the connections matter."), choice("p6", "Three dots have 3 lines each, and the rest are even. This graph…", ["can't exist", "can be drawn in one stroke", "needs a bridge"], "The number of odd dots is always even.", ["You'd need at most two odd dots.", "It can't exist in the first place."]),
        choice("p7", "A network of friends: Ana–Ben, Ben–Cy, Cy–Di. How many steps from Ana to Di?", ["3", "4", "2"], "Ana → Ben → Cy → Di.", ["Four people, but three steps.", "That gets you to Cy."]))
    C.lesson("bridges", "Can you cross every bridge once?", 9, "🌉", "After this you can tell at a glance whether a drawing can be done in one stroke.",
             [p, s, q1, q2, h, q3, q4, q5, q6, rule, back] + pool,
             cards=[("euler-path", "When can you draw a figure in one stroke?", "When at most **two** dots have an **odd** number of lines. Start at one of them and end at the other."), ("graph-ends", "What do the line counts of all the dots in a graph add up to?", "**Twice the number of lines**: each line has two ends.")])


# ------------------------------------------------------------------ 7. infinity
def hotel(C):
    def rooms(sc, y=70, n=7, p="r"):
        for i in range(n): sc.rect("%s%d" % (p, i), 16 + 44 * i, y, 38, 58, "slate", r=6, o=.8); sc.text("%st%d" % (p, i), 35 + 44 * i, y + 16, str(i + 1), 13)
        sc.text(p + "e", 328, y + 36, "…", 20)
    p = Scene("full", "No vacancy", "A row of numbered rooms going on forever, each with a guest. One new guest waits outside.")
    rooms(p); [p.ball("g%d" % i, 35 + 44 * i, 108, 10, "sky") for i in range(7)]; p.ball("n", 35, 176, 11, "amber"); p.text("nt", 54, 181, "one more guest", 15, "amber", anchor="start"); p.text("r", 170, 230, "", 16, "amber")
    p.frame("A hotel with **endless** rooms: 1, 2, 3, and so on. Every room is taken. A tired traveler walks in.")
    p.frame("“We're full,” says the clerk, “so of course we have a room for you.” How?", {"r": {"text": "full, but not finished"}})
    s = Scene("shift", "Everybody move", "Each guest moves one room up, leaving room 1 free. Then each guest moves to double their room number, leaving all odd rooms free.")
    rooms(s, y=50)
    for i in range(7): s.ball("g%d" % i, 35 + 44 * i, 88, 10, "sky")
    s.ball("n", 35, 150, 11, "amber", o=0); s.text("r", 170, 186, "", 17, "amber"); s.text("q", 170, 216, "", 15)
    s.frame("The clerk asks each guest to move **one room up**: 1 to 2, 2 to 3, n to n + 1. Everyone has a next room, because there's no last one.", mg({"g%d" % i: {"x": 79 + 44 * i} for i in range(6)}, {"g6": {"o": 0}, "r": {"text": "n → n + 1"}}))
    s.frame("Room 1 is free. The traveler moves in. Endless plus one is still endless.", {"n": {"o": 1, "y": 88}})
    st = {"g0": {"x": 79}, "g1": {"x": 167}, "g2": {"x": 255}, "n": {"o": 0}, "r": {"text": "n → 2n"}, "q": {"text": "every odd room is free"}}
    for i in range(3, 7): st["g%d" % i] = {"o": 0}
    s.frame("Then a bus arrives with **endless** new guests. Easy: everyone moves to **double** their room number. All the odd rooms are free, and there are endlessly many.", st)
    q1 = inp("hundred", "The hotel is full, and 100 new guests arrive. To free rooms 1 to 100, the guest in room 7 moves to which room?", 107, "n → n + 100.")
    q2 = inp("bus", "For the endless bus, everyone moves from room n to room 2n. Where does the guest in room 50 go?", 100, "Even rooms fill up, and odd ones are free.", review=False)
    m = Scene("pair", "What does “as many” mean?", "The whole numbers on one row and the even numbers beneath, joined one to one: 1 with 2, 2 with 4, 3 with 6.")
    for i in range(6): m.ball("a%d" % i, 40 + 48 * i, 66, 16, "sky", text=str(i + 1), size=16); m.path("l%d" % i, "M{} 86V130".format(40 + 48 * i), "slate", line=2, o=0); m.ball("b%d" % i, 40 + 48 * i, 150, 16, "mint", text=str(2 * i + 2), size=16)
    m.text("e", 326, 112, "…", 22); m.text("r", 170, 218, "", 16, "amber")
    m.frame("Are there more whole numbers than **even** numbers? It feels like twice as many.")
    m.frame("But how do you compare without counting? You **pair them up**. If everyone at a dance has a partner, there are as many on each side.", show(*["l%d" % i for i in range(6)]))
    m.frame("1 with 2, 2 with 4, 3 with 6. Nobody is left out on either side. So there are **as many** even numbers as whole numbers.", {"r": {"text": "a perfect pairing: the same size"}})
    m.frame("Anything you can put in one endless list is **countable**. Even all the fractions can be listed. The hotel could house them.")
    q3 = choice("squares", "Compare the squares 1, 4, 9, 16… with the numbers 1, 2, 3, 4… There are…", ["as many squares as numbers", "fewer squares", "more squares"], "Pair n with n². Nobody is left over.", ["They're spread out more and more, but every number has its own square.", "Each square comes from exactly one number."])
    d = Scene("diag", "A bigger infinity", "A list of endless decimals. Take the first digit of the first, the second of the second, and so on, and change each. The new decimal isn't on the list.")
    rows = ("0.5281…", "0.3333…", "0.1415…", "0.9090…")
    for i, t in enumerate(rows):
        d.text("n%d" % i, 40, 54 + 34 * i, "%d." % (i + 1), 16, anchor="end"); d.text("z%d" % i, 62, 54 + 34 * i, "0.", 19, anchor="start")
        for j in range(4): d.text("c%d%d" % (i, j), 96 + 28 * j, 54 + 34 * i, t[2 + j], 19, "amber" if i == j else None)
        d.text("x%d" % i, 206, 54 + 34 * i, "…", 18)
    d.text("w", 62, 212, "0.", 19, "mint", anchor="start", o=0)
    for j, t in enumerate("6421"): d.text("v%d" % j, 96 + 28 * j, 212, t, 19, "mint", o=0)
    d.text("vv", 206, 212, "…", 18, "mint", o=0); d.text("wt", 230, 212, "not on the list", 14, "mint", anchor="start", o=0)
    d.frame("Are **all** infinities the same size, then? Try to list every decimal between 0 and 1. Suppose this is the complete list.")
    d.frame("Go down the diagonal: 5, 3, 1, 0. Now build a new number that **differs** from each: add 1 to every digit.", show("w", "v0", "v1", "v2", "v3", "vv"))
    d.frame("0.6421… can't be number 1: the first digit differs. It can't be number 2: the second differs. It's **not on the list**, and the list was supposed to be complete.", show("wt"))
    d.frame("So no list can hold all the decimals. There are **more** of them than whole numbers. Some infinities are bigger than others. Georg Cantor found this in the late 1800s.")
    q4 = choice("diagq", "Why can't the new number be, say, the 500th on the list?", ["Its 500th digit was made to differ from that one's", "The list has fewer than 500 numbers", "It's too small"], "It differs from every entry in at least one place.", ["The list is endless.", "Size doesn't come into it."])
    q5 = choice("fits", "The endless hotel is empty. Which group does **not** fit in, one per room?", ["All the decimals between 0 and 1", "All the fractions", "All the whole numbers, positive and negative"], "They can't be put in a list, and rooms are a list.", ["They can be listed: 1/1, 1/2, 2/1, 1/3, 3/1…", "0, 1, −1, 2, −2… is a list."])
    q6 = tf("half", "Take away every other member of an endless list, and half as many are left.", False, "As many are left as before. Pair 1 with 1, 2 with 3, 3 with 5…")
    rule = cloze("rule", "Two endless collections are the same size if you can {{pair}} them up with nobody left over. What fits in one endless {{list}} is countable. The decimals between 0 and 1 are {{not}}.", ["add", "room", "also"], "Endless comes in sizes.")
    back = choice("answer", "The endless hotel is full. How does one more guest fit?", ["Everyone moves up one, and room 1 is free", "The last guest moves out", "The guest takes the last room"], "It only works because there's no last room.", ["There is no last guest.", "There is no last room."], label="Back to the front desk", review=False)
    pool = last(
        inp("p1", "Everyone moves from room n to 2n. Which is the first free room after room 10?", 11, "All the odd rooms are free."), choice("p2", "How can you tell that a theater has as many people as seats, without counting?", ["No empty seats and nobody standing", "It looks full", "By weighing the crowd"], "A perfect pairing.", ["There could be people standing.", "People aren't all the same weight."]),
        inp("p3", "Pair each whole number n with the multiple of ten, 10n. Which number is paired with 700?", 70, "10 × 70."), tf("p4", "There are more fractions than whole numbers.", False, "They can all be put in one list, so there are as many."), choice("p5", "In an ordinary hotel with 200 rooms, all full, the moving-up trick fails because…", ["room 200 has no next room", "the guests won't agree to it", "its rooms have numbers"], "A finite list has an end.", ["Even willing guests can't do it.", "So are the endless hotel's."]),
        choice("p6", "Cantor's argument is a proof by…", ["contradiction", "example", "measurement"], "Assume a complete list, then find what's missing.", ["One example can't show that every list fails.", "Nothing is measured."]), inp("p7", "Three endless buses arrive. Everyone in the hotel moves from room n to 4n. Which room does guest 25 get?", 100, "That leaves three endless sets of rooms free."))
    C.lesson("hotel", "Is there room in a full hotel?", 10, "🏨", "After this you can compare endless collections, and show that some are bigger than others.",
             [p, s, q1, q2, m, q3, d, q4, q5, q6, rule, back] + pool,
             cards=[("same-size", "When are two endless collections the same size?", "When you can **pair them up** with nobody left over: 1–2, 2–4, 3–6… So there are as many even numbers as whole numbers."), ("diagonal", "How did Cantor show that decimals can't be listed?", "Go down the **diagonal** of any list and change each digit. The new decimal differs from every entry, so it isn't there.")])


# ------------------------------------------------------------------ 8. limits made exact
def nines(C):
    p = Scene("q", "Is there a gap?", "0.999… on the left, 1 on the right, and a question mark between them.")
    p.chip("a", 24, 74, 130, 64, "0.999…", "sky", 26); p.chip("b", 216, 74, 100, 64, "1", "mint", 28); p.text("m", 185, 116, "?", 30, "amber"); p.text("r", 170, 200, "", 16, "amber")
    p.frame("0.999…, with nines that never stop. Is it **equal** to 1, or a tiny bit less?")
    p.frame("Nearly everyone's first answer is “a tiny bit less”. Then try to say how much less.", {"r": {"text": "how big is the gap?"}})
    s = Scene("near", "Closing in", "Working: 1 minus 0.9 is 0.1, 1 minus 0.99 is 0.01, 1 minus 0.999 is 0.001.")
    ids = table(s, "t", (110, 236), (("so far", "gap to 1"), ("0.9", "0.1"), ("0.99", "0.01"), ("0.999", "0.001"), ("0.9999", "0.0001")), y=48, gap=36, size=19, shown=2); s.text("r", 170, 240, "", 15, "amber")
    s.frame("One nine: the gap to 1 is a tenth.")
    s.frame("Each new nine makes the gap 10 times smaller.", show(ids[2], ids[3], ids[4]))
    s.frame("Name any gap you like, however tiny, and enough nines get closer than that. With **all** of them, no gap is left. No room between two numbers means they're the **same** number.", {"r": {"text": "0.999… = 1"}})
    w = working("third", "Two more ways to see it", "Working: one third is 0.333…, and three times that is 0.999…, which is also 1. Or x = 0.999…, 10x = 9.999…, 9x = 9, x = 1.", None,
                [("1/3", "0.333…"), ("3 × 1/3", "0.999… = 1"), ("10x", "9.999…"), ("10x − x", "9"), ("x", "1")],
                [("1/3 is 0.333…, and nobody objects. Three of them make 1. They also make 0.999….", 2), ("Or call it x. Then 10x = 9.999…. Take away x, and the endless tails cancel: 9x = 9. So x = 1.", 5), ("One number, two ways to write it, like ½ and 2/4.", 5)], x=138, y=52, gap=40)
    q1 = choice("between", "If 0.999… were less than 1, there'd be a number halfway between them. What would it be?", ["There isn't one", "0.9995", "0.999…5"], "Anything less than 1 is passed after enough nines.", ["0.9999 is already bigger.", "There's no spot “after” endless nines."])
    q2 = choice("seven", "Which number equals 0.4999…?", ["½", "0.49", "0.4"], "The same story, one place over.", ["It has many more nines than that.", "That drops all of them."])
    d = Scene("game", "The limit, as a game", "A band around the height 7. A narrower band on the line below keeps the graph of 2x + 1 inside it near x = 3.")
    X, Y = d.axes("a", (0, 6), (0, 12), range(7), range(0, 13, 2), x0=46, x1=300, y0=212, y1=20)
    d.path("bh", rr(X(0), Y(8), X(6) - X(0), Y(6) - Y(8), 2), "amber", o=0); d.path("bv", rr(X(2.5), Y(12), X(3.5) - X(2.5), Y(0) - Y(12), 2), "sky", o=0); d.path("l", ln(X, Y, 0, 5.5, lambda v: 2 * v + 1), "mint", line=4); d.ball("h", X(3), Y(7), 7, "ink"); d.path("hr", circle(X(3), Y(7), 7), "mint", line=2.5)
    d.text("t1", 306, Y(7) + 5, "±1", 14, "amber", anchor="start", o=0); d.text("t2", X(3.7), Y(1), "±½", 14, "sky", anchor="start", o=0)
    d.frame("Back in calculus, a limit was “what it closes in on”. Here's the exact version, as a **game**. Claim: as x nears 3, 2x + 1 nears 7.")
    d.frame("A doubter names how close you must get: “within 1 of 7”.", mg({"bh": {"o": .3}}, show("t1")))
    d.frame("You answer with how near x must stay: “within ½ of 3”. Everything in the blue strip lands in the amber one.", mg({"bv": {"o": .3}}, show("t2")))
    d.frame("“Within 0.01!” “Then stay within 0.005.” If you can answer **every** challenge, the limit is 7. That's all a limit means. The doubter's number is called **epsilon**, yours **delta**.")
    q3 = inp("delta", "f(x) = 5x, near x = 2. The doubter says “within 0.1 of 10”. How close to 2 must x stay?", 0.02, "5 × 0.02 = 0.1.", mistakes=[{"answer": 0.5, "feedback": "Then 5x could be off by 2.5. Divide the 0.1 by 5."}, {"answer": 0.1, "feedback": "f stretches it 5 times: 0.1 off becomes 0.5 off."}])
    g = graph("eps", "The dots are 1/n: 1, ½, ⅓… They close in on 0. The doubter says “within 0.05”. **Go far enough along to win.**", x=[-2, 42], y=[-0.12, 1.1], gridX=5, gridY=0.2, xLabel="n", params=[{"name": "n", "label": "n", "min": 1, "max": 40, "value": 2, "step": 1, "digits": 0}],
              plots=[{"expr": "1/x", "color": MINT, "domain": ["1", "42"]}, {"expr": "0.05", "color": AMBER, "dashed": True, "domain": ["0", "42"]}], points=[{"x": "n", "y": "1/n", "color": AMBER, "drag": "n"}], readouts=[{"label": "1/n", "expr": "1/n", "digits": 3}], goal={"expr": "1/n", "below": 0.05, "text": "Below 0.05"}, explain="From n = 21 on, every term stays inside. For 0.001 you'd go past 1,000. There's always an answer, so the limit is 0.")
    q4 = inp("eps-n", "The terms are 1/n. The doubter says “within 0.01 of 0”. After which n is every term that close?", 100, "1/100 = 0.01, and after that they're smaller.")
    q5 = choice("nolimit", "The sequence 1, −1, 1, −1, … Why doesn't it have a limit?", ["It keeps jumping away from any number you claim", "It never ends, so it can't settle anywhere", "Lists with negative numbers have no limits"], "Challenge: “within ½!” Nobody can answer that one.", ["0.9, 0.99, 0.999… never ends either, and it has one.", "−1, −½, −⅓… has the limit 0."])
    rule = cloze("rule", "“The limit is L” means: name {{any}} tolerance, and from some point on everything stays {{within}} it. If two numbers have no {{gap}} between them, they're equal.", ["one", "outside", "sum"], "Not “almost”. Exactly.")
    back = choice("answer", "Is 0.999… equal to 1?", ["Yes: two ways of writing the same number", "No, it's a tiny bit less", "Only after you round it"], "It names the number the nines close in on, and that's 1.", ["Then you could say how much less.", "No rounding needed."], label="Back to the nines", review=False)
    pool = last(
        choice("p1", "What number is 0.6999…?", ["0.7", "0.69", "0.6"], "The nines close in on it.", ["It has endlessly more nines.", "It's far above that."]), inp("p2", "½ + ¼ + ⅛ + … closes in on what number?", 1, "Each step covers half of what's left."), inp("p3", "3 × 0.333… = ?", 1, "3 × 1/3."),
        choice("p4", "In the limit game, who goes first?", ["The doubter, with a tolerance", "You, with how near x stays", "It doesn't matter"], "Your answer depends on the challenge.", ["Then the doubter would just pick something tighter.", "It does: your answer has to work for that challenge."]), tf("p5", "A sequence has to reach its limit at some point.", False, "1/n never reaches 0, but it comes as close as you like."),
        inp("p6", "f(x) = 10x near 1. To stay within 1 of 10, how close must x stay to 1?", 0.1, "1 ÷ 10."), choice("p7", "What is the limit of (n + 1)/n, that is 2, 3/2, 4/3, 5/4…?", ["1", "0", "2"], "It's 1 + 1/n, and 1/n goes to 0.", ["The 1/n part does. The 1 stays.", "That's only the first term."]))
    C.lesson("nines", "Is 0.999… equal to 1?", 9, "9️⃣", "After this you can say exactly what a limit is, with no “almost”.",
             [p, s, w, q1, q2, d, q3, g, q4, q5, rule, back] + pool,
             cards=[("nines", "Why does 0.999… equal 1?", "There's **no gap**: name any distance, and enough nines are closer. Or: 3 × 0.333… = 3 × 1/3 = 1."), ("limit-exact", "What exactly does “the limit is L” mean?", "For **every** tolerance you name, from some point on everything stays **within** it of L.")])


# ------------------------------------------------------------------ 9. symmetry
def symmetry(C):
    def bed(sc, x, y, labs, p, o=None, w=96, h=130):
        sc.rect(p + "b", x, y, w, h, "white", r=12, o=o)
        for i, t in enumerate(labs): sc.text("%s%d" % (p, i), x + (20 if i % 2 == 0 else w - 20), y + (28 if i < 2 else h - 16), t, 17, "ink", o=o)
    p = Scene("bed", "Four ways to lie", "A mattress seen from above with its corners marked.")
    bed(p, 122, 40, ("A", "B", "C", "D"), "m"); p.path("hd", rr(114, 26, 112, 10, 4), "sand"); p.text("r", 170, 214, "", 16, "amber")
    p.frame("To wear a mattress evenly, you should lie on it in all **four** positions: either end up, either side up.")
    p.frame("Is there **one** move you could do every season, always the same, that goes through all four?", {"r": {"text": "one move, four positions?"}})
    s = Scene("moves", "The four moves", "Four mattresses: left alone, turned half around, flipped sideways, flipped end over end.")
    for k, (labs, t, c) in enumerate(((("A", "B", "C", "D"), "stay", None), (("D", "C", "B", "A"), "turn", None), (("b", "a", "d", "c"), "roll", None), (("c", "d", "a", "b"), "flip", None))): bed(s, 14 + 80 * k, 44, labs, "k%d" % k, w=70, h=94, o=None if k == 0 else 0); s.text("t%d" % k, 49 + 80 * k, 164, t, 16, "mint", o=None if k == 0 else 0)
    s.text("r", 170, 212, "", 15, "amber")
    s.frame("List every move that puts the mattress back on the bed frame. The first is easy to forget: **stay**.")
    s.frame("**Turn** it half around, still face up.", show("k1b", "k10", "k11", "k12", "k13", "t1"))
    s.frame("**Roll** it over sideways, or **flip** it end over end. Now the other side is up (small letters).", show("k2b", "k20", "k21", "k22", "k23", "t2", "k3b", "k30", "k31", "k32", "k33", "t3"))
    s.frame("A move that leaves a thing looking the same is a **symmetry**. The mattress has exactly four.", {"r": {"text": "four symmetries"}})
    t = Scene("table", "Do one, then another", "A table of moves done one after another. Any move twice is stay. Any two different moves make the third.")
    names = ("stay", "turn", "roll", "flip"); res = (("stay", "turn", "roll", "flip"), ("turn", "stay", "flip", "roll"), ("roll", "flip", "stay", "turn"), ("flip", "roll", "turn", "stay"))
    for j, n in enumerate(names): t.text("h%d" % j, 110 + 60 * j, 40, n, 16, "mint"); t.text("v%d" % j, 40, 78 + 36 * j, n, 16, "mint")
    t.path("ln", "M74 50H324M74 26V200", "slate", line=2)
    for i in range(4):
        for j in range(4): t.text("c%d%d" % (i, j), 110 + 60 * j, 78 + 36 * i, res[i][j], 16, "amber" if i == j else None, o=0 if i == j or (i and j) else None)
    t.text("r", 170, 236, "", 15, "amber")
    for i in range(4):
        for j in range(4):
            if (i == 0 or j == 0) and i != j or i == j == 0: t.ids["c%d%d" % (i, j)].pop("o", None)
    t.frame("Now do one move and then another. “Stay” changes nothing, like adding 0.")
    t.frame("Turn and then roll: that's the same as a flip. Two different moves always make the third.", show("c12", "c13", "c21", "c23", "c31", "c32"))
    t.frame("And any move done **twice** puts you back where you began. The diagonal is all “stay”.", mg(show("c11", "c22", "c33"), {"r": {"text": "twice = back to the start"}}))
    t.frame("That settles it. Repeat any single move, and you only go back and forth between **two** positions. You must alternate, say turn, then flip.", {"r": {"text": "no single move does it"}})
    q1 = choice("compose", "You roll the mattress sideways, then flip it end over end. Which single move does the same?", ["Turn it half around", "Stay", "Roll it"], "Upside down twice is face up again, but the ends have swapped.", ["That's for the same move twice.", "Two different moves make the **third** one."])
    q2 = tf("alt", "Doing turn, flip, turn, flip takes the mattress through all four positions.", True, "After the first turn it's turned. Add a flip, and it's as if rolled. Add a turn, and it's as if flipped. One more flip, and it's back.")
    g = Scene("group", "The rules of the game", "Four short rules on cards: moves combine, stay does nothing, every move can be undone, grouping doesn't matter.")
    for i, (a, c) in enumerate((("two moves make another move", "sky"), ("one move does nothing", "sand"), ("every move can be undone", "mint"))): g.chip("c%d" % i, 40, 34 + 58 * i, 260, 44, a, c, 17, o=None if i == 0 else 0)
    g.text("r", 170, 232, "", 16, "amber")
    g.frame("Look at what made that work. Any two moves combine into another move on the list.")
    g.frame("There's a “do nothing”, and every move has an **undo**.", show("c1", "c1t", "c2", "c2t"))
    g.frame("Anything that works like this is a **group**. Whole numbers, negatives included, with + are one: 0 does nothing, and −5 undoes 5. So is a clock, and so are the moves of a Rubik's Cube.", {"r": {"text": "a group"}})
    q3 = inp("square", "A square looks the same after 4 turns (0°, 90°, 180°, 270°) and 4 mirror flips. How many symmetries does a regular **hexagon** have?", 12, "6 turns and 6 flips.", mistakes=[{"answer": 6, "feedback": "Those are the turns. The flips count too."}])
    q4 = choice("undo", "For a square, which move undoes a quarter turn left?", ["Three more quarter turns left", "A left-right mirror flip", "A half turn to the right"], "1 + 3 = 4 quarter turns, a full circle.", ["A flip turns the square over. It can't cancel a turn.", "That leaves you a quarter short."])
    q5 = choice("notgroup", "Why are the positive whole numbers with + **not** a group?", ["You can't undo adding 5 without −5", "The sum of two of them isn't one", "They're endless"], "There's no “do nothing” (0) either.", ["3 + 4 = 7: that part works.", "A group can be endless."])
    q6 = choice("why", "Why do physicists and chemists care about symmetry?", ["It limits which crystals, molecules and laws are possible", "Symmetrical things are prettier, so nature prefers them", "It makes the numbers in their sums much smaller"], "Group theory predicted the omega-minus particle before anyone had seen it, in 1964.", ["Perhaps, but that predicts nothing.", "It's about moves, not sizes."], review=False)
    rule = cloze("rule", "A {{symmetry}} is a move that leaves a thing looking the same. Moves that {{combine}}, include “do nothing”, and can all be {{undone}} form a group.", ["pattern", "compete", "counted"], "The algebra of moves.")
    back = choice("answer", "Is there one mattress move that, repeated, goes through all four positions?", ["No: every move done twice brings you back", "Yes, the half turn", "Yes, the end-over-end flip"], "Alternate two different ones instead.", ["Twice, and it's as it was.", "Twice, and it's as it was."], label="Back to the bed", review=False)
    pool = last(
        inp("p1", "How many symmetries does an equilateral triangle have, counting “stay”?", 6, "3 turns and 3 flips."), choice("p2", "Two quarter turns left, then three more. Where is the square?", ["A quarter turn left", "Back at the start", "A half turn"], "5 quarter turns = 4 + 1.", ["That takes 4 or 8.", "That takes 2 or 6."]), choice("p3", "In the group of whole numbers with +, what undoes −8?", ["8", "0", "−8"], "−8 + 8 = 0.", ["Adding 0 does nothing.", "That makes −16."]),
        choice("p4", "Which letter looks the same after a **half turn**?", ["S", "A", "T"], "So do N, Z, H, I, O and X.", ["A has a mirror, but upside down it changes.", "T has a mirror, but upside down it changes."]), tf("p5", "Doing a mirror flip twice brings you back to the start.", True, "A flip is its own undo."),
        inp("p6", "A light switch has two moves: leave it, or flip it. Flip it 15 times. How many flips is that the same as?", 1, "15 is odd. This is a 2-clock."), choice("p7", "Mirror something left-right, then up-down. Which single move is that?", ["A half turn", "A quarter turn", "No move at all"], "Both directions are reversed.", ["A quarter turn swaps up with sideways.", "Everything has moved to the opposite side."]))
    C.lesson("symmetry", "How should you flip a mattress?", 10, "🛏️", "After this you can work with moves as if they were numbers, and say what a group is.",
             [p, s, t, q1, q2, g, q3, q4, q5, q6, rule, back] + pool,
             cards=[("symmetry", "What is a symmetry?", "A **move that leaves a thing looking the same**. A square has 8: four turns (one is “stay”) and four flips."), ("group", "What makes a set of moves a group?", "Two moves **combine** into another one, there's a **“do nothing”**, and every move can be **undone**. (The order in which you group three moves doesn't matter.)")])


# ------------------------------------------------------------------ 10. review
def proof_mix(C):
    p = Scene("museum", "The puzzle museum", "A museum front with four columns and a sign: enter if you can prove it.")
    p.path("rf", poly((40, 82), (170, 26), (300, 82)), "sand"); p.rect("bs", 40, 180, 260, 14, "sand", r=3)
    for i in range(4): p.rect("c%d" % i, 60 + 66 * i, 86, 22, 92, "white", r=4)
    p.text("t", 170, 74, "PROVE IT", 14, "ink"); p.text("r", 170, 232, "the puzzle museum", 15)
    p.frame("The puzzle museum. A guard at every door asks a question, and “it looks that way” won't get you in.")
    p.frame("Every question uses this unit: ifs, contradictions, dominoes, remainders, primes, networks, infinity and symmetry.")
    qs = [
        choice("door", "A sign says: “If the light is red, the door is locked.” The door is **not** locked. What follows?", ["The light isn't red", "The light is red", "Nothing at all"], "The contrapositive.", ["Red would mean locked.", "Something does: red always means locked."]),
        choice("claim", "The guide says: “n² + n + 11 is prime for every n. I checked 1 to 9.” What about n = 11?", ["It divides by 11, so it's not prime", "It must be prime like the others", "Nobody can know without a computer"], "11 × 13 = 143. One counterexample is enough.", ["Nine cases prove nothing about the tenth or eleventh.", "You can: every part has an 11 in it."]),
        inp("tiles", "A wall is built in corners of 1, 3, 5, 7… tiles. How many tiles are there after 12 corners?", 144, "12²."),
        choice("clockroom", "A clock in the museum shows 3 o'clock. Its 12-hour hand is moved on by 1,000 hours. What does it show?", ["7", "3", "4"], "1,000 = 83 × 12 + 4, and 3 + 4 = 7.", ["That needs a multiple of 12.", "4 is the remainder. Start from 3."]),
        inp("euclid", "The guard says: “2, 3, 7 are the only primes.” Which number do you say back, by Euclid's trick?", 43, "2 × 3 × 7 + 1. It's prime."),
        choice("rooms", "Five rooms have 2, 4, 3, 3 and 2 doors to other rooms. Can you walk through each door exactly once?", ["Yes, starting in a room with 3 doors", "No, two rooms are odd", "Yes, starting anywhere"], "Two odd rooms: the start and the end.", ["Two is allowed.", "Start in an even room, and you'll get stuck in an odd one."]),
        choice("endless", "The museum's endless corridor is full of paintings, one per hook. Endlessly many more arrive. What do you do?", ["Move painting n to hook 2n", "Move every painting up one hook", "Turn them away"], "That frees all the odd hooks.", ["That frees just one hook.", "No need. Endless has room."], review=False),
        inp("star", "The floor has a regular five-pointed star. How many symmetries does it have, turns and flips together?", 10, "5 turns, counting “stay”, and 5 flips.", review=False),
    ]
    pool = last(
        choice("p1", "Which kind of proof starts with “suppose it were false”?", ["Contradiction", "Induction", "Counterexample"], "Then it runs into a wall.", ["That starts with the first case.", "That disproves a claim."]), inp("p2", "What is 1 + 2 + … + 30?", 465, "30 × 31 ÷ 2."), inp("p3", "What is the remainder of 1,000 ÷ 7? (994 is a multiple of 7.)", 6, "1,000 − 994."),
        tf("p4", "√3 is a fraction with very large top and bottom numbers.", False, "It's irrational, by the same kind of proof as √2."), choice("p5", "0.24999… equals…", ["¼", "0.24", "0.2499"], "No gap to 0.25.", ["It has endless nines after that.", "It has endlessly more nines."]), choice("p6", "Which is the bigger infinity?", ["The decimals between 0 and 1", "The whole numbers", "The even numbers"], "They can't be put in a list.", ["Those can be listed.", "There are as many as whole numbers."]),
        inp("p7", "In a group of 7 friends, each has shaken hands with 4 others. How many handshakes?", 14, "7 × 4 ÷ 2."))
    C.lesson("proof-mix", "The puzzle museum", 7, "🏛️", "A mixed review. After this you can choose the right kind of argument for a claim.", [p] + qs + pool)


def build(C):
    C.unit("proof", "How we know for sure", "Arguments that can't be wrong: logic, proof, primes, networks and infinity.")
    for f in (wetgrass, root2, dominoes, clock, primes, bridges, hotel, nines, symmetry, proof_mix): f(C)
