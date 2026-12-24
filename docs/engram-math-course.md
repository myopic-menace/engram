# Engram course · Mathematics (`ev.mathematics2`)

The math track of Ev's Traveler Path, rebuilt in December 2026 in the same style as `ev.biology2` and `ev.chemistry2`: each lesson works out one real question with moving pictures, a question after every picture, closing questions until three in a row are right, and numbers he can do in his head. `ENGRAM-COURSE-GUIDE.md` is the standard.

**Status: 2.0.0, complete.** 14 units, 103 lessons, 180 cards, about 15 hours. Folder Fundamentals, accent `#BFD2FF`, icon 📐, `subject: "Mathematics"`, `sequential: false`. 1.0.0 (Engram 2.26.0) had units 1 to 6. A change reaches installed courses only when the version goes up.

## Units

Ids are permanent:

| Unit | Lessons |
|---|---|
| `numbers` · Below zero and in between | `below-zero`, `debts`, `two-negatives`, `third-pound`, `leftovers`, `recipe`, `numbers-mix` |
| `percents` · Percents and ratios | `tip`, `sale`, `back-to-even`, `better-buy`, `dressing`, `percents-mix` |
| `powers` · Order and powers | `calculators`, `folding`, `pizza-size`, `sunlight`, `tiny`, `powers-mix` |
| `letters` · Letters for numbers | `plumber`, `number-trick`, `solve-bill`, `two-plans`, `fahrenheit`, `budget`, `letters-mix` |
| `lines` · Straight lines | `formula-picture`, `ramp`, `line-equation`, `tank`, `crossing`, `lines-mix` |
| `curves` · Curves | `braking`, `ball`, `fence`, `doubling`, `caffeine`, `louder`, `penny`, `curves-mix` |
| `angles` · Triangles and waves | `tv`, `tree`, `kite`, `roof`, `ferris`, `track`, `notes`, `angles-mix` |
| `change` · How fast? | `speedometer`, `skate`, `landing`, `box`, `raise-price`, `gears`, `natural`, `change-mix` |
| `totals` · How much altogether? | `trip`, `rain`, `odometer`, `glass`, `zeno`, `calculator`, `totals-mix` |
| `chance` · Chance and data | `passcode`, `toppings`, `dice`, `birthday`, `positive`, `lottery`, `typical`, `poll`, `rigged`, `icecream`, `chance-mix` |
| `dimensions` · Many numbers at once | `crosswind`, `taste`, `picture`, `twomoves`, `tickets`, `ranking`, `hill`, `dimensions-mix` |
| `motion` · Things that feed back | `coffee`, `rumor`, `skydiver`, `forecast`, `spring`, `outbreak`, `rabbits`, `motion-mix` |
| `proof` · How we know for sure | `wetgrass`, `root2`, `dominoes`, `clock`, `primes`, `bridges`, `hotel`, `nines`, `symmetry`, `proof-mix` |
| `cases` · Whole cases | `fever`, `lifeboat`, `fortune` |

## How it's built

- **Source:** `tools/mathcourse/` (`u1.py` to `u14.py`, one per unit, and the helpers in `kit.py`). `python3 tools/mathcourse/build.py` writes `course-src/mathematics`; `--check` confirms the JSON still matches the sources. Edit the Python and rebuild. A fix made straight in the JSON has to be made in the Python too.
- **A change:** edit the unit's file, bump `HEAD["version"]`, and rebuild. A new unit gets its own `uN.py` with a `build(C)`, imported in `build.py`. Never rename a unit, lesson, step or card id.
- **Checks, in this order:** the kit's own asserts (frame length, review items, closing questions, a question he has to produce); `node assets/web/js/validate.js course-src/mathematics` (0 errors, 0 warnings); `python3 tools/frames/shoot.py course-src/mathematics <folder>` and look at every sheet; `python3 test/play_course.py course-src/mathematics` (plays every lesson in the real app and answers from the key, and meets each graph's goal by moving its sliders); `SHOTS=<folder> python3 test/play_course.py course-src/mathematics <lesson>` and look at the `graph` steps, which the frame sheets don't draw; then `python3 tools/mathcourse/dump.py <unit>` and work out every answer on that sheet again by hand.

## Look and conventions

- **Colors mean the same thing everywhere:** mint is the amount being followed (filled parts, a marker, the answer); an outline is an empty part; sand is an everyday object (pizza, paper, a jar, a receipt); sky is a second amount being compared; amber is something to notice; coral is a debt or what was taken off (never “wrong”).
- **Pictures from the kit:** `numline` (number line, zero in amber, hops with `hop`), `bar` and `pie` (parts as outlines, filled parts solid), `cells` (area grids), `dots` on a 10 × 10 grid for percents, `chip` (a card with a word), `frac` (a stacked fraction), `eqlines` (working lined up on its equals signs) and `rich` (words with real raised exponents: write `"10^-1 ÷ 10^-4"`). `rich` places each piece from measured character widths (`jost500.json`, made by `measure.py`), because the raised digits that the font and its fallback supply don't match.
- **Algebra pictures:** a box is the unknown and dots are ones (`number-trick`); `Scale` is a balance whose pans carry boxes and dots and can tip (`solve-bill`, `two-plans`); working is written with `eqlines`, with the step taken noted in amber beside it.
- **Graphs:** `axes` draws a plane that looks like the app's own `graph` step: faint grid, axis names in mint, numbers every grid line or every other. Teaching happens in scenes, one thing added a frame (points, then the line, then a reading). One `graph` step a lesson lets him steer: drag a point, tilt a line, match a dashed line with m and b, change a rate. Give it a goal, round snap points (the slider's range decides them) and an `explain`. The line being followed is mint and a second line is sky in both: the kit's `MINT`, `SKY` and `AMBER` are the matching colours for graph steps, and `ln`, `curve` and `guide` draw a line, a curve and a reading on a scene's axes.
- **A question about a graph carries its picture:** `pic=pic("plot", 2)` for a frame of an earlier scene, or `pic=own(scene)` for one made for the question (`small()` in `u5.py` draws a plain 0-to-10 grid). Put the points to be read on grid crossings.
- **Fractions and powers in prose** are KaTeX: `F(3, 4)`, `P(10, -3)`. In answer options, fractions are set at full size. A fraction answer is asked for as one part (“it's ?/8: give the top number”).
- **Equations are plain text**, not KaTeX: `2x + 3 = 11`, `y = −2x + 12`, `h = 64t − 16t²` (a square is the `²` character; in a picture's working write `t^2` and `eqlines` raises it). Other powers in prose are KaTeX: `P(2, 10)`. Base-10 logs are plain `log 1,000`; only base 2 is KaTeX. A number answer is asked for as one number (“the answer is ?n: give the number”). One typed formula at most a lesson (`math=True`, as in `line-equation`).
- **Words:** “a letter that stands for a number” first, then “variable”; “multiply out” a bracket; “like terms”; “slope = rise ÷ run”, then “the rate”; “y-intercept” and “x-intercept”; “where two lines cross”, then “system”; “function” with d(v) before f(x); “parabola”, “vertex”, “roots”, “factoring”; “half-life”; “exponential growth” and “decay”; “logarithm” as “how many tens”; “arithmetic” and “geometric” sequences. “top number” and “bottom number” for fractions (numerator and denominator are not used yet); “brackets, also called parentheses”; a minus sign is `−`, never a hyphen; dollar amounts are `\\$40` in prose and plain `$40` inside a picture.
- **Each lesson:** the problem (one scene, two frames), three or four show-then-ask rounds, the rule as a cloze, one question that puts it together, back to the problem, then 6 or 7 closing questions from other everyday places. Each unit ends with a mixed review told as one story. Two cards a lesson. Most closing questions are `"review": false`.
- **Later lessons lean on earlier ones on purpose:** `tiny` uses “subtracting a negative adds” from `debts`; `powers-mix` uses the order of operations with a power; the plumber's cost = 50 + 40h runs from `plumber` through `solve-bill` to `formula-picture`, `ramp` and `line-equation`; `crossing` is `two-plans` again, this time as two lines; `budget` flips an inequality using the number line from `below-zero`; `braking` scales a square the way `pizza-size` did; `doubling` uses the multiplier from `sale`; `penny` uses 2¹⁰ ≈ 1,000 from `folding`; `fence` and `ball` share “the top is halfway between the roots”.
- **Units 7 to 14:** more kit pieces: `plane`, `arc`, `circle`, `arrowline`, `table`, and `matrix(...)` in a picture with `MX(a, b, c, d)` for the same 2 × 2 matrix in prose. Angles are in degrees until `track` brings in radians. Sines, square roots and powers of e are always given in the question or read from a picture. The derivative is “the slope” or “the rate” first, then f′; the integral is “the area under the graph” first, then ∫. Slider names in a `graph` step have room for about seven letters.
- **Answers that give themselves away:** the right option is the only longest one in 44% of the choice questions in units 7 to 14 (chance is about 33%). Even them out when you edit.
- **Later units lean on earlier ones too:** `landing` uses the ball from `ball`; `odometer` undoes `speedometer`; `coffee` is `caffeine` with a room to cool toward; `outbreak` uses the levelling off from `rumor`; `cases` uses all of it and teaches nothing new.
- **Facts checked:** the A&W third-pound story (`third-pound`); sunlight's 93,000,000 miles at 186,000 miles a second (`sunlight`); the ADA's limit of 1 inch of rise for every 12 inches of ramp, with up to 30 inches of rise in one run (`ramp`, 2010 ADA Standards 405.2 and 405.6). The espresso machine's prices in `crossing` are round numbers for the sum, not a quote. In `curves`: braking distances of 20, 45, 80 and 180 feet from 20, 30, 40 and 60 mph (the UK Highway Code's 6, 14, 24 and 55 metres, which follow speed² ÷ 20 in feet); 64 feet per second is about 44 mph; caffeine's half-life averages about 5 hours and runs from about 1.5 to 9.5; +10 dB is 10 times the intensity and, as a rule of thumb, about twice as loud; talking about 60 dB, a rock concert about 110, a vacuum about 70, a quiet library about 40; one earthquake magnitude is 10 times the recorded ground motion; carbon-14's half-life about 5,700 years; 1.07 to the 10th, 20th and 30th power is 1.97, 3.87 and 7.61.

## The earlier course (`ev.mathematics`, lost in December 2026)

Kept as a record of what was covered and what went wrong. Its lesson style, step counts and ids are out of date.

One Engram course for Ev's whole Traveler Path math track (Protocols.html § 9.1). Ev chose **one giant zip**.

### Status
- **1.0.0:** M1 + M2. Ev found it too hard: questions came before teaching, the numbers needed a calculator, and the explanations were too advanced.
- **1.1.0:** rewritten. Simple explanations, a worked example before each kind of question, no guess-first steps, mental-math numbers.
- **1.2.0:** dollar amounts moved out of math formatting (they had rendered as red errors); SVG diagrams added; adult tone, with no "number machine"-style metaphors.
- **1.3.0–2.0.0:** M3–M11 added. 2.0.0 was the first complete version (121 lessons).
- **2.1.0 (2026-11-15): full clarity sweep.** 22 units, 123 lessons, 90 cards.
  - Two new Calculus I lessons, placed before `m3-review-a`: `m3-9-more-rules` (negative and half powers, derivatives of 1/x and √x, product rule) and `m3-10-exp-trig` (e, eˣ, ln x, derivatives of sin and cos). M4 and M7 had been using these without teaching them.
  - Review questions that referred to "the table", "that graph" or "the same …" now carry the needed fact in the prompt.
  - Terms defined on first use: y-intercept, roots/zeros, period, second derivative, identity matrix, f_x, λ, ω, ρ, the ℤ/ℚ/ℝ/ℂ symbols.
  - Fixed: a dollar amount inside math (m1-1), stray `\n` and `\"` characters, an ambiguous matching question in `m9-5-relations` (replaced, plus a new `taller` step), "squish" renamed "speed", "normal number" renamed "real number".
- **2.2.0 (2026-11-15): thoroughness pass.** Ev asked for more depth and repetition ("a little thorough rather than me not understanding"). 22 units, 123 lessons, 1202 steps, 90 cards, about 17 hours.
  - Each of the 90 content lessons gained three steps, inserted just before its final "Apply it somewhere new" question: `deep` (a text step titled "A closer look: …" with a second worked example, a harder case or the common mistake), `deep-q` (one question on it) and `key` (a "Key points" recap of the lesson).
  - Content lessons now run 9–13 steps (longer than the guide's original 5–10, on purpose). No ids changed; reviews and capstones are unchanged. Step ids `deep`, `deep-q` and `key` are reserved. At most 5 questions per content lesson feed the review queue.
  - Material first introduced in the closer looks: sharing a total in a ratio, dividing powers, unknowns on both sides, negative slope, difference of squares, exponential decay, arc length, the conjugate, geometric sequences, max-versus-min test, the p-test for improper integrals, Lagrange step by step, trace/determinant shortcuts for eigenvalues, stability of equilibria, permutations versus combinations, the OR rule with overlap, z-scores, residuals, De Morgan's laws, Euclid's algorithm, the handshake rule, sup versus max, finding δ, order of an element in ℤₙ, inverses in ℤ₅. Later lessons may rely on these.

### Structure
Each M course has two units, `mN-a` and `mN-b`. Each unit has 4 lessons and then a mixed review (`mN-review-a` / `mN-review-b`); `m3-a` has 6 lessons. The second unit ends with `mN-capstone`. Lesson ids are `mN-k-<slug>`. Card ids are `k-…` (M1–M2) and `kN-…` (M3 onward), one per content lesson.

### Editing notes
- The zip's `course.json` and `lessons/*.json` are the complete source. Re-importing replaces all files, so every new version must contain every lesson. Never rename an id.
- Follow `claude/engram-course-guide.md`, especially section 1, plus the thorough style above (see also `claude/engram-thorough-style.md`).
- Before using any rule or symbol in a lesson, confirm an earlier lesson teaches it. This was the main defect the 2.1.0 sweep found.
- Not run through the real in-app validator (⋯ → Check course); only the sandbox checker (0 errors).
- Possible future additions: M12+ electives (complex analysis, topology, numerical methods), or harder "challenge" variants.
