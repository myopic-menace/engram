# Engram course authoring guide (format 1)

Engram is Ev's offline Android learning app: Duolingo-style drills combined with Brilliant-style interactive explanations. **One course is one `.zip` file.** A course can be a single short intro or a whole multi-unit suite. Ev imports the zip on his phone, and the app tracks progress, streaks, a daily productivity score and spaced-repetition reviews.

This guide is written for any AI or person building a course. Follow it exactly. Sections 1 and 2 matter most, and **section 2.7 (the first-time-learner standard) is the test every lesson must pass**: a course that is valid but hard to follow the first time wastes Ev's time. It was rewritten in December 2026, when Ev started his courses fresh: the older rules asked for 6–10 reading screens a lesson, and that made lessons dull. **Lessons now teach by showing and doing, with very little reading.** `course-src/biology` and `course-src/chemistry` are the models, and `course-src/mathematics` for anything with numbers (its lessons are written with `tools/mathcourse/kit.py`: number lines, fraction bars, working lined up on its equals signs, raised exponents).

---

## 1. Ev's preferences (read first)

- **Write for someone seeing every idea for the first time.** Lessons that feel "barebones" fail. Assume the learner has never met any term, symbol or idea in the lesson, doesn't remember school maths or science, and won't look anything up. A screen that makes sense to someone who already knows the topic is not good enough; it must make sense to someone who doesn't. Understanding on first read matters even more than retention. Section 2.7 is the standard.
- **One real problem per lesson.** The whole lesson works out one question a curious adult would actually ask ("Would seawater help if you were dying of thirst?"). It opens with that question and ends by answering it. Every screen in between is a step toward the answer. *(Ev's pick.)*
- **Show, don't lecture.** Depth comes from a chain of small, clear steps, not from long text. Each step of a picture has **one or two short sentences, under 45 words**. Anything extra goes behind a "Why?" he can open. *(Suggestion he has not confirmed: "a little reading".)*
- **Always doing something.** No more than one picture (of up to four or five steps) before a question. A lesson takes about **8 minutes**.
- **Done when he's got it.** The lesson ends with fresh everyday questions, until he gets three in a row right. *(Suggestion.)*
- **Simple explanations, adult tone.** Short sentences, plain words, one step at a time, a concrete everyday example before the general rule. Define every technical term when it first appears. But write for an adult: use the real names (function, inverse, vector, orbital), and **no childish framing** ("number machine" as a cartoon, "mystery box", "treasure map", cartoon characters). Adult analogies are wanted (hotel floors for electron shells, a hydroelectric dam for respiration, a cookbook for DNA, a find-and-replace for CRISPR); kids' metaphors are not. If a sentence needs re-reading, rewrite it.
- **Analogies, stories and real life.** The lesson's problem is the real-world hook, and the closing questions carry the idea to other places (the kitchen, medicine, the garden, money, weather). Add an analogy or a "how we know" story when it makes the idea clearer, never as a duty.
- **Pictures that explain themselves, step by step.** Teaching happens in `scene` steps (section 5): soft, rounded shapes on a dark card, where each tap on Next changes one thing in the picture and the words under it say what changed. *(Ev's picks: soft and rounded, step by step.)* **Name only what matters now**: one or two labels at a time. *(Suggestion.)* Section 2.6 has the details.
- **A wrong answer gets shown, not just corrected.** Where a question has a picture, a wrong choice plays out in it ("Your answer"), then the picture shows what really happens. *(Suggestion.)*
- **Teach before you ask.** Never ask a question about something the lesson (or an earlier lesson) hasn't already shown him how to do. Each new kind of question comes **after** a worked example of exactly that kind, with every step shown. Don't use "guess first" hooks (`"predict": true`).
- **American spelling and units he uses** (liters are fine; write "color", "fertilizer", "gray").
- **Numbers he can do in his head.** No calculator. Pick friendly numbers: small whole numbers, halves, 10%, perfect squares, 3-4-5 triangles, and angles like 0°, 30°, 90° and 180° whose values the lesson has given him in a table. If the realistic version needs a calculator, change the numbers rather than the idea. (Teaching screens may quote real-world numbers; questions must not need them.)
- **Currency:** never put a dollar amount inside math. Write `\$5` in plain text (`"\\$5"` in JSON), or the word "dollars", not `$\$5$`, which renders as red error text.
- **The goal is real learning.** He wants to understand the material, keep it for years and be able to use it. Optimize for that, never for looking impressive.
- **Very interactive and beautiful.** Something to do on nearly every screen.
- **No "in your own words" steps.** They aren't wanted: never write `explain` steps. Check understanding with questions instead.
- **No mid-lesson check-ins.** Pause screens break the flow. Never add `"checkpoint": true` (the app's own check-ins are off by default).
- **Concrete, sequenced and honest.** Real-world examples, plain language, the "why" behind things. Every fact and every answer key must be correct: work out each numeric answer yourself, and leave out anything you aren't sure of. Mark contested or simplified points as such ("researchers have linked…", "roughly").
- **Offline only.** Everything the course needs must be inside the zip: no web links, CDNs, fonts or online images.
- **Theme: Noctilucent Zen, glassy.** Dark navy glass surfaces and soft light borders, with a teal → periwinkle → violet → rose accent family. Custom pages get this automatically through `/sdk/engram.css`. Use the palette below for anything you draw.
- **Audio** is supported: course audio files, or the phone's text-to-speech (section 5). Use it for language courses and anywhere hearing helps. Always set the course `language` so the app can check for a voice; if his phone has none for that language, the app walks him through installing one (section 7), so courses never need to explain voice setup themselves.
- Use `$…$` for math (KaTeX). Write a literal dollar sign as `\$` (`"\\$40"` in JSON), outside math.

### Palette (use these hex values)

| Role | Hex |
|---|---|
| Base navy | `#172136` |
| Top slate-teal | `#24354A` |
| Card | `#262E45` |
| Raised | `#364564` |
| Bottom plum | `#302D4E` |
| Highlight | `#4B5984` |
| Text / secondary / muted | `#F0F4FA` / `#CAD4E5` / `#97A5BC` |
| Ink (text on light fills) | `#17263E` |
| Teal | `#86DCCB` |
| Aqua | `#A8E4F2` |
| Periwinkle | `#BFD2FF` |
| Lavender | `#C4BBE8` |
| Violet | `#B3A4E8` |
| Rose | `#EFA8C8` |
| Sky | `#9ABFDB` |
| Ice | `#D3EFF7` |
| Mist gray | `#A3AAB5` |

Good course `accent` choices: `#A8E4F2`, `#86DCCB`, `#BFD2FF`, `#C4BBE8`, `#B3A4E8`, `#9ABFDB`.

**Colour roles (Engram 2.9+).** Colours carry meaning, so keep them consistent:
- **Teal** means right and go: correct answers, and the Check / Continue / Start buttons in lessons and reviews (always teal, whatever the course accent).
- **Periwinkle** means calm, keep going: the Continue button after a wrong answer, so a mistake never ends on a red "stop" button.
- **Violet** means rewards and achievement: crowns, chests, mastery, titles.
- **Rose** means wrong, and only that: missed answers and corrections. **Never use rose or any red as a course `accent`**, and don't use rose for decoration in diagrams where it could read as "wrong". The validator warns about red or rose accents, and the app shows them as violet.
- The course `accent` is decoration only: the course icon, map trail, headers and progress.

---

## 2. How to design for learning

These rules come from the best-supported findings in learning research, adjusted to Ev's preferences in section 1. Each one says what to do in an Engram course.

### 2.1 The principles

1. **Retrieval beats re-reading.** Pulling an answer out of memory is what makes it stick. Teach, then make him recall and use the idea. Never put three teaching cards in a row.
2. **Producing beats recognizing.** `input`, `cloze`, `build` and `order` make him generate the answer. `choice` and `truefalse` only ask him to recognize it. Use both, and lean toward the first group once an idea has been introduced.
3. **Space it out.** Memory is strengthened by coming back after a gap. The app does this with reviews, and you do it inside the course: every lesson after the first opens with an easy warm-up question from an *earlier* lesson, and every unit ends with a mixed review lesson.
4. **Mix it up (interleaving).** Practising one type of problem in a block feels smooth and teaches less than mixed practice, where he first has to decide which idea applies. Mixed review lessons shuffle topics on purpose, but only use ideas already taught.
5. **Teach before you ask.** Every question must be answerable from what he has already been shown. Open with a concrete situation (a `text` step), not a question. Don't use `"predict": true`.
6. **Show a worked example, then fade the help.** For any procedure: first a fully worked example in a `text` step, then one where he puts the steps in order or fills gaps (`order`, `cloze`, `build`), then one he does alone (`input`) that looks just like the example, and only then a slightly different one.
7. **One new idea per screen.** Working memory is small. One concept per lesson, one new point per card. Define every term before using it.
8. **Words plus pictures.** Pair each explanation with a visual that carries meaning, moving in step with the words: a `scene`, a graph, a table. Put labels on the figure itself. Leave out decoration.
9. **Concrete first, then abstract.** Start from a specific, familiar case, then name the general rule. Give two or three examples that look different on the surface, so he learns the idea rather than the example.
10. **Connect it.** Tie new ideas to things he already knows and to his own world with an analogy, and ask "why" questions (a `choice` whose options are reasons) where you might otherwise ask him to explain. Don't use `explain` steps.
11. **Easy enough to build confidence, hard enough to matter.** Aim for questions he gets right about 85–95% of the time on the first try. Never require a calculator or long arithmetic. Don't write trick questions.
12. **Feedback that teaches.** Every question has an `explain` that says why the right answer is right in plain words. Wrong options should be the mistakes real learners make, and each one should say what went wrong: per-option `feedback` on `choice`, and `mistakes` on `input` for the wrong answers you can predict.
13. **Practise using it somewhere new.** End each lesson with a question that applies the idea to a fresh everyday situation (still friendly numbers), and give review questions `variants` or random numbers (`vars`) so each review tests the idea, not his memory of one question.
14. **Build on solid ground.** Order lessons so that each needs only what came before. If the course needs basics he may not have (negative numbers, fractions, percentages, rearranging formulas, units), **teach them in foundation lessons at the start** rather than assuming them. Say what the course assumes in its `description`.

### 2.2 The shape of a lesson

Give every lesson one objective, written in its `description` as "After this you can …", and one real problem as its `title` ("Why seawater makes you thirstier"). About **10–14 steps**, plus the closing questions:

| # | Part | What it does | Step types |
|---|---|---|---|
| 1 | **The problem** | A situation and a question, in one picture. No definitions yet | `scene`, 1–2 frames |
| 2 | **Show → ask**, three to five times | One idea per picture, 2–4 frames. Then a question that uses it straight away, on the same picture | `scene`, then a question with `pic` |
| 3 | **Say the rule** | The idea in one sentence, with its real name, which he completes himself | `cloze` |
| 4 | **Put it together** | The chain of cause and effect, or a small calculation with friendly numbers | `order`, `input` |
| 5 | **Back to the problem** | He answers the question the lesson opened with | `choice` with per-option `feedback` |
| 6 | **Until he's got it** | 5–7 questions in new everyday places, asked until three in a row are right | questions with `"pool": true` |

- **Procedures** (math, balancing, unit conversions) use a scene or `graph` as the worked example, one line of working per frame, then the same kind of question with different numbers.
- **Later lessons may open with one easy warm-up** from an earlier lesson (`"review": false`, `"label": "Warm-up"`).
- Use `text` steps rarely: a short table, a formula, a quote. Under 60 words.

The closing questions need this on the lesson itself, next to `steps`:

```json
{ "finish": { "inARow": 3, "max": 9 }, "steps": [ …, { "id": "cucumber", "type": "choice", "pool": true, … } ] }
```
They are asked in order, a miss starts the count again, and after `max` questions the lesson ends anyway. Write at least five so three in a row means something. Give most of them `"review": false`.

### 2.3 The shape of a course

- **Units of 3–8 lessons**, each unit on one theme.
- **Foundations first.** If later lessons will lean on basic skills, start the course with short foundation lessons that teach them from zero.
- **On-ramps for hard topics** (section 2.7, item 8): give known stumbling blocks their own lesson or a run of extra screens before the formal treatment.
- **Leave `"draft": true` in `course.json` while a course is unfinished**, so finishing the lessons that exist doesn't announce the whole course as done.
- **End every unit with a mixed review lesson**: questions only, drawn from across the unit and from earlier units, in shuffled order. Mark its questions `"review": false` if they repeat ones already in the review queue.
- **End the course with a capstone lesson** that combines ideas from several units in realistic problems with friendly numbers. Start it with a short `text` reminding him how to pick a tool.
- Put the most important ideas early and return to them often. An idea met once will be forgotten. When a topic returns at a higher level, bridge back to the earlier picture (2.7, item 9).

### 2.4 What goes into long-term review

When Ev finishes a lesson, its questions and flashcards join his spaced-repetition queue and come back for months. Each one costs him time for as long as the course lasts, so choose them with care.

- **Aim for 3–8 review items per lesson**, counting flashcards. Keep the durable, important knowledge. Set `"review": false` on warm-ups and anything trivial or one-off.
- **Every review item must stand alone.** It will appear days later with no lesson around it. If it depends on a graph, a table or a passage, attach that with `ref` or `figure` (section 5), or put the needed fact or image in the prompt. The app adds only the lesson's title. So not "Now the other order", "those boots" or "at that pace": name the thing.
- **Test understanding, not the wording.** Give each review question two or three `variants`, or random numbers with `vars` (section 5). The app shows a different one at every review.

Flashcards (`cards`, section 7):
- **One fact per card.** The front is a specific question, and the back is a short, plain answer he can check at a glance.
- **Never put a list on a card.** Split it into several cards, or teach the list with an `order` or `match` step.
- **Go beyond definitions.** Write "why" cards, "when would you use this?" cards and "what's the difference between X and Y?" cards.
- Avoid yes/no fronts, and avoid cards whose answer is given away by the question.

### 2.5 Writing questions

- The prompt says exactly what is being asked, with the units and the context it needs, in plain words. Read it as if you had never seen the lesson.
- **Mental math only.** Every answer should come out as a whole number or a simple fraction/decimal (½, 0.6, 0.25) reachable without a calculator. If a step needs a trig value, a square root or a power, use one the lesson has already shown him.
- `choice`: 3–4 options of similar length and form, with one clearly best answer. Don't use "all of the above".
- `input`: accept the reasonable forms of the answer (`accept`, `tolerance`). Say what form you want if it's ambiguous ("in metres", "to two decimal places"). For a fraction answer, either use `choice` or ask for one part ("it equals ?/6: give the top number"). A repeating decimal is accepted when correctly rounded to 2 or more places (1.44 for 13/9) without any `tolerance`.
- `hint`: the first step of the reasoning, in plain words. It must not contain the answer. In reviews, using the hint counts as "Hard", so the item comes back sooner.
- `explain`: two or three short sentences. Show the working, then name the common mistake.
- `feedback` / `mistakes`: one sentence aimed at the specific error ("That's 2 × 3. The exponent means multiply three 2s.").
- **Questions only ask what the screens taught**, in the same words and notation.
- Inside a lesson, a missed question comes back at the end, up to twice, as a different variant when it has one.

### 2.6 Pictures

- **Teach with `scene` steps.** One picture stays on screen while it changes, so he always knows where he is. Change one thing per frame, and let the sentence under it name that change.
- **Soft and rounded, and simple.** Few objects, large, with space around them. Flat text labels, at most two or three showing at once, each beside its object and never across another one.
- **Same thing, same look, everywhere in a course.** Water is `mint` drops, salt is `white` dots, a cell is a `lav` cell. Pick the colors for a course once and keep them.
- **Reuse the lesson's own picture in its questions** (`pic`). Hide whatever gives the answer away (`set` it to `"o": 0`), then let `after` show it.
- `graph` is for anything with a curve. `label` is for real pictures with parts he should know (anatomy, maps). Drawn SVG files are for what the scene shapes can't do.
- **Look at every frame** in the preview at phone size before delivering, both the right answer and each wrong one. Check nothing overlaps, numbers match the words, and the picture never shows something false on the way.
- **For `label` steps, check the tap areas visually:** draw each target's region over the picture and confirm every part is covered, including thin rings and edges.

### 2.7 The first-time-learner standard

Before calling a lesson finished, read every screen pretending you have never studied the subject, and check each item:

1. **Every term is defined before or where it's used**, in plain words, the first time it appears in the course. A term from an earlier unit is re-explained in a clause if it hasn't appeared for a while ("electronegativity, how strongly an atom pulls on shared electrons").
2. **Every symbol and piece of notation is read aloud once**: what each part means ("$2p^4$: shell 2, p subshell, 4 electrons"; "$f(3)$ is said 'f of 3' and is not f times 3"), how to say it, and a worked example of reading one.
3. **No hidden prerequisites.** If a screen uses negatives, fractions, percentages, order of operations, logs, negative exponents, scientific notation, rearranging a formula or a unit conversion, either an earlier lesson taught it or this screen re-teaches it in a few lines with a table.
4. **No idea arrives without its "why".** State the reason a rule is true, or where it comes from, before or right after the rule. Show a pattern table where a rule would otherwise seem arbitrary (why $2^0 = 1$; why a negative times a negative is positive; why subtracting a negative adds).
5. **Abstract ideas get a picture first.** Orbitals, entropy, equilibrium, logarithms, limits, natural selection, gene expression: show the thing happening before naming it, and add an everyday comparison if it helps.
6. **Procedures are taught as numbered steps with a worked example and a check at the end**, then practised: worked example → order the steps → do one alone → a slightly different one.
7. **Every number in an example is shown being calculated.** No "so the answer is 35.5" without the arithmetic. Keep running totals in tables where there are many steps.
8. **Hard topics get an on-ramp.** Anything known to trip learners up gets its own lesson or a run of extra screens, built from the simplest case upward, before the formal version. Known ones so far: orbitals and electron configurations, hybridization, moles, logs and pH, Lewis structures, molecular orbitals, d-orbital splitting, meiosis and chromosome counting, cellular respiration, osmosis, Hardy–Weinberg, transcription/translation, Punnett squares, limits and derivatives from first principles, ε–δ definitions, and proofs.
9. **Later units bridge back.** When a topic returns at a higher level (orbitals in C1 → quantum numbers in C9 → MO theory → crystal fields), the first new screen restates the earlier picture in a sentence or two and shows how the new idea extends it.
10. **Real-world anchors.** The lesson's problem and its closing questions come from things Ev has seen: cooking, medicine, the body, cars, phones, weather, shopping.
11. **Forward references are labelled.** If a screen must mention something taught later, say so ("you'll meet this in C4.3") and give a one-line meaning.
12. **Common mistakes are named and disarmed.** Where learners usually slip ($(x + 3)^2 \ne x^2 + 9$; $\tfrac12 + \tfrac13 \ne \tfrac25$; P(A|B) vs P(B|A)), show the mistake, why it's tempting, and a quick check that catches it.
13. **Questions only ask what the screens taught**, and every question makes sense if read on its own days later.

---

## 3. Zip layout

```
my-course.zip
├── course.json              ← required, at the top level (or inside one top folder)
├── lessons/
│   ├── 01-intro.json        ← one file per lesson (recommended)
│   └── 02-….json
├── pages/                   ← optional custom interactive HTML pages
│   └── simulator.html
├── strokes/                 ← stroke data for Chinese "write" steps (tools/add-strokes.py)
└── img/                     ← optional images (png, jpg, webp, svg)
    └── diagram.svg
```

- All paths are relative to the course root. Never use `..` or absolute URLs.
- Keep the whole zip under about 50 MB. Prefer SVG and WebP for images.
- **Updating a course:** keep the same `id` and bump `version`. Re-importing replaces the old files and keeps Ev's progress. Progress is tracked by unit, lesson, step and card ids, so **never rename ids** in a published course. Add new ones instead (new lessons and steps can be inserted anywhere).

---

## 4. `course.json`

```json
{
  "format": 1,
  "id": "ev.intro-biology",
  "version": "1.0.0",
  "title": "Intro to Biology",
  "subtitle": "Cells, energy and life · 12 lessons",
  "description": "Short **markdown** description shown on the course page. Say what it assumes.",
  "author": "Claude",
  "icon": "🧬",
  "accent": "#86DCCB",
  "suggestedFolder": "Fundamentals",
  "sequential": false,
  "tags": ["biology"],
  "subject": "Biology",
  "units": [
    {
      "id": "cells",
      "title": "Unit 1 · Cells",
      "description": "What everything alive is made of.",
      "lessons": [
        { "id": "what-is-a-cell", "title": "What is a cell?", "minutes": 14, "icon": "🔬",
          "description": "After this you can name the parts every cell has and what each does.",
          "src": "lessons/01-what-is-a-cell.json" }
      ]
    }
  ],
  "cards": [
    { "id": "mito", "lesson": "what-is-a-cell", "front": "What does the mitochondrion do?", "back": "Releases usable energy (ATP) from food." }
  ]
}
```

| Field | Required | Notes |
|---|---|---|
| `format` | ✓ | Always `1`. |
| `id` | ✓ | Lowercase letters, digits, `.`, `-` and `_`, 2–80 characters. Globally unique and **permanent**. Suggested form: `ev.<topic>`. |
| `title` | ✓ | |
| `version` | – | Semver string, such as `"1.2.0"`. |
| `subtitle`, `description`, `author`, `tags` | – | `description` supports inline markdown. |
| `icon` | – | An emoji or one or two characters (`"∫"`, `"🧬"`), or an image path such as `"img/icon.png"` (square). |
| `accent` | – | `#RRGGBB` from the palette, never red or rose (see colour roles in section 1). Tints the course page, map and progress; lesson buttons stay teal. |
| `suggestedFolder` | – | Offered as the folder on import. Ev's folders include `Fundamentals`, `Work` and `Interests`. |
| `sequential` | – | `true` locks each lesson until the previous one is finished. Use it when lessons build strictly on each other. The default `false` leaves everything open. |
| `units[]` | ✓ | Each unit needs an `id` and `title`, and can have a `description`. Each needs `lessons[]`. |
| `units[].lessons[]` | ✓ | Each needs an `id` (unique in the course) and `title`. Can have `minutes`, `icon` and `description` (the objective). Steps go inline (`"steps": [...]`) or in a file (`"src": "lessons/x.json"` containing `{ "steps": [...] }`). |
| `cards[]` | – | Flashcards for spaced repetition (section 7). |
| `subject` | – | The academic subject the course counts toward for milestones, such as `"Biology"` or `"Mathematics"`. Defaults to the first tag, then the title. Courses with the same subject add up. |
| `credits` | – | College credit hours the **whole** course is roughly worth, only if it truly matches a college course's scope (a semester intro course is `3`). Leave it out otherwise: the app then estimates from lesson minutes (1 credit ≈ 15 hours of instruction), which keeps short courses honest. Never inflate it. |
| `equivalents[]` | – | Milestones in the course's own words, shown as a toast when he reaches them: `[{ "at": 50, "text": "You've covered the first half of a typical Biology 101 syllabus" }]`. `at` is the percent of lessons finished. Only claim what is true of the content. |
| `vocabWrite` | – | `true` adds a "write it by hand" review for every Chinese vocabulary word (needs stroke files, see `write` in section 5). |

---

## 5. Step types

A lesson is a list of steps shown one at a time. **Give every step a stable `id`.** The step types are `text`, `choice`, `truefalse`, `input`, `match`, `order`, `build`, `cloze`, `explain`, `graph`, `page`, plus `words` (vocabulary), `label` (label a picture), `balance` (chemical equations), `element` (periodic table) and `write` (handwrite Chinese characters).

Fields every step can have: `id`, `explain` (markdown shown after answering), `hint` (markdown behind a Hint button), `label` (replaces the small caption above the step, such as "Warm-up · from an earlier lesson") and `checkpoint`.

**Checkpoints (short breaks).** The app can offer a pause screen every few screens, but it is off unless he turns it on (Settings → Checkpoints). `"checkpoint": true` on a step marks a natural break for people who use them. **Don't add it to Ev's courses.**

Questions (`choice`, `truefalse`, `input`, `match`, `order`, `build`, `cloze`) can also carry **context**, shown above the prompt:
- `"ref": "<step id>"` re-shows an earlier `graph` (fully interactive, without its goal) or `text` step from the same lesson. Use it whenever a question is about something he just explored.
- `"figure": { …graph spec… }` attaches a graph made just for this question, using the same fields as a `graph` step.

```json
{ "id": "secant-limit", "type": "input", "ref": "secant-explore",
  "prompt": "Using the secant graph for $y = x^2$: as $h$ shrinks toward $0$, what does the secant slope approach?", "answer": 2, "tolerance": 0.05 }
```

Questions can also have:

| Field | What it does |
|---|---|
| `"predict": true` | A guess before the teaching. Shown as "Take a guess", never counted against accuracy, never repeated, never reviewed. **Don't use it in Ev's courses** (section 1: teach before you ask). |
| `"variants": [ {…}, {…} ]` | Hand-written alternates. Each variant lists only the fields that differ from the base step (`prompt`, `options`, `answer`, `explain`, `figure`, `ref`…). The lesson shows the base; every review shows the next one in turn. A variant inherits the base's `mistakes` and `feedback` unless it gives its own, so give each variant its own. |
| `"vars": { … }` | Random numbers, drawn fresh each time the question is shown (see below). |
| `"review": false` | Keep the question out of long-term review. |
| `"audio"` | Sound for this step, with a play button and a slow-play button. It plays automatically on questions (`"autoplay": false` to stop that). A file path in the zip (`"audio/ni-hao.mp3"`) or spoken text (`{ "text": "你好", "lang": "zh-CN" }`). |
| `"gloss"` | Tap-to-translate for course vocabulary (section 7). On in `text`, `words` and `graph` steps, off in questions (it would give answers away). `true` or `false` to override. |

**Random numbers (`vars`).** Give each variable a list to pick from or a range, then use `{=expression}` in any text and `"answer": "=expression"`:

```json
{ "id": "pr-input", "type": "input",
  "vars": { "n": [2, 3, 4], "a": { "min": 2, "max": 5, "step": 1 } }, "require": "a != n",
  "prompt": "If $f(x) = x^{{=n}}$, what is $f'({=a})$?",
  "answer": "=n*a^(n-1)",
  "explain": "$f'(x) = {=n}x^{{=n-1}}$, so $f'({=a}) = {=n*a^(n-1)}$.",
  "mistakes": [ { "answer": "=a^n", "feedback": "That is $f({=a})$. Differentiate first, then plug in." } ] }
```
- `{=expr}` uses the same expression language as graphs. `{=expr|2}` fixes two decimals.
- Inside LaTeX, wrap a placeholder in braces when it could be more than one character: `x^{{=n}}`.
- `"require"` is an optional condition the draw must satisfy (`a != n`, `a > b`).
- `vars` work in every question type, including `choice` options, and inside a `figure`. Make sure wrong options can never equal the right one; the validator samples the draws and checks.
- Choose ranges that keep the arithmetic easy to do in his head.

During a lesson, Ev can also tap the 📖 **Look back** button to reread earlier explanations and replay earlier graphs. Don't rely on that for questions: it isn't available in reviews.

All text fields support **markdown**: `**bold**`, `*italic*`, `==highlight==`, `` `code` ``, lists, tables, `> quotes`, images `![alt](img/x.svg)` and math `$x^2$` / `$$…$$`. Obsidian-style callouts are supported too:

```
> [!key] Big idea
> Text…
```

The callout kinds are `note`, `tip`, `info`, `key`, `example`, `question`, `warning`, `danger`, `success` and `summary`.

### `text`: explanation card
```json
{ "id": "intro", "type": "text", "md": "## Heading\n\nParagraph with $E = mc^2$.\n\n> [!tip] Remember\n> Short and punchy." }
```
Use it rarely, for what a `scene` can't show: a short table, a formula, a quote. Under 60 words, never two in a row.

### `scene`: a picture that explains itself, step by step
```json
{ "id": "balance", "type": "scene", "title": "Which way does the water go?",
  "alt": "A cell with salt inside and outside. Drops show water moving through its skin.",
  "items": [
    { "id": "salt", "shape": "dots", "color": "white", "r": 5, "n": 6, "max": 30, "box": [16, 34, 308, 210], "avoid": [170, 132, 86] },
    { "id": "cell", "shape": "cell", "x": 170, "y": 132, "r": 62 },
    { "id": "out", "shape": "flow", "x": 212, "y": 104, "to": [62, -44], "o": 0 } ],
  "frames": [
    { "md": "Same saltiness inside and out. Nothing changes." },
    { "md": "Now the outside gets saltier. Water leaves.", "set": { "salt": { "n": 26 }, "out": { "o": 1 } },
      "ask": "Why?", "more": "Salt holds on to water, so fewer water molecules are free to come back." },
    { "md": "The cell shrivels. This is called **osmosis**.", "set": { "cell": { "r": 46, "wr": 1 } } } ] }
```
- The canvas is 340 × 260 (`w`, `h` to change it). **`items`** are drawn in order, the last on top. **`frames`** are the taps: each says a little (`md`, under 45 words) and lists only what changes (`set`). Changes stay until a later frame changes them again, and the app moves everything smoothly.
- What can change: `x`, `y` (position), `s` (scale), `o` (opacity, 0 hides), `r` (radius), `rot` (degrees), `n` (number of dots), `wr` (how shriveled a cell is, 0–1), `text`, and for `gas` also `v`, `bw`, `bh`.
- Shapes: `ball` (`r`), `drop` (`r`), `cell` (`r`, `wr`, `"nucleus": false`), `dots` (`n`, `max`, `box` [x, y, w, h], `avoid` [x, y, r], `seed`), `path` (`d`, or `"line": 3` for an outline), `text` (`text`, `size`, `anchor`), `arrow` (`to` [dx, dy]), `flow` (drops traveling along `to`; `count`, `size`, `"dot": true` for round beads instead of drops).
- For chemistry: `mol` is a molecule that moves and turns as one thing (`"atoms": [["O", 0, -5], ["H", -19, 12]]`, each optionally with a color and radius, and `"bonds": [[0, 1, 2]]` for a double bond, 0 for a weak dotted one); each kind of atom has its own color everywhere. `gas` is `n` particles bouncing in a box `bw` × `bh` (its corner is `x`, `y`) at speed `v`, 1 being room temperature. `ball` takes a `text`, such as an ion's name. `dots` take `at` (fixed places, [[x, y], …], for crystals and electron shells), `text` (a letter on every dot) and, like `gas`, `unit` (a molecule drawn at each place, scaled by `us`).
- Colors: `mint`, `lav`, `white`, `sky`, `deep`, `sand`, `amber`, `coral`, `leaf`, `slate`, `pink`, and `ink`, a flat dark color for words that sit on a light shape. Shading is automatic.
- `more` is optional reading behind a tappable line; `ask` is what that line says ("Why?" by default). `alt` describes the picture for someone who can't see it.

**A scene under a question** (`choice`, `truefalse` and the rest):
```json
{ "id": "plain-water", "type": "choice", "prompt": "A cell is dropped into plain water. What happens to it?",
  "options": ["It swells", "It shrinks", "It stays the same"], "answer": 0,
  "pic": { "scene": "balance", "frame": 0, "set": { "salt": { "n": 0 } } },
  "shows": { "1": { "set": { "cell": { "r": 46, "wr": 1 } }, "note": "This is shrinking. Water would have to move **away** from the salt." } },
  "after": { "cell": { "r": 78 } },
  "explain": "The inside is the saltier side, so water moves in." }
```
- `pic` shows a frame of an earlier scene in the same lesson, with changes in `set`. It also works in reviews. A one-off picture can carry its own `items` and `alt` instead.
- `shows` plays out a wrong answer, by option index (`"true"` / `"false"` for `truefalse`), with a `note` saying what he is looking at. `after` is what really happens, shown after any answer.

### `choice`: multiple choice
```json
{ "id": "q1", "type": "choice", "prompt": "Which organelle makes ATP?",
  "options": ["Nucleus", "Mitochondrion", "Ribosome", "Golgi body"],
  "answer": 1, "explain": "Mitochondria release energy from food. The nucleus stores DNA; it doesn't make energy." }
```
- `answer` is the 0-based option index. Use an array such as `[0, 2]` for **select all that apply**.
- Options are shuffled. Set `"shuffle": false` to keep the order.
- `"feedback"`: an array with one entry per option (`null` for the right one). When he picks a wrong option, its entry is shown first:
  `"feedback": [null, "That's the total, which is the integral idea.", "…", "…"]`

### `truefalse`
```json
{ "id": "tf1", "type": "truefalse", "prompt": "Plant cells have a cell wall.", "answer": true, "explain": "…" }
```
Use sparingly: a guess is right half the time. It's best for confronting a common misconception, after the idea has been taught.

### `input`: typed answer
```json
{ "id": "n1", "type": "input", "prompt": "What is $3 \\times 4$?", "answer": 12, "tolerance": 0, "unit": "cm" }
{ "id": "w1", "type": "input", "prompt": "Name the green pigment in leaves.", "answer": "chlorophyll", "accept": ["chlorophyl"] }
```
- A **number** answer is checked numerically. It accepts `1/2` style fractions and `1,200`, and the app shows a ± key. `tolerance` defaults to exact.
- A **text** answer is case-insensitive and ignores extra spaces and trailing punctuation. `accept` lists alternatives. `caseSensitive: true` makes the check strict. Keep text answers to one or two words, or use `build` or `cloze` instead.
- Optional: `placeholder`, `unit`, and `display` (the answer shown when wrong).
- **Formulas:** `"math": true` checks the answer by its mathematics, so `3x^2 + 2`, `2 + 3*x^2` and `3x² + 2` are all right. He gets a live preview and a key row with `^ ( ) √ /`. Write `answer` as plain text (`"3x^2 + 2"`, `"(x+1)(x-1)"`, `"y = 2x + 3"`). Equations count as the same when they are equivalent (`2y = 4x + 6` matches `y = 2x + 3`), and inequalities too. Letters are variables and are multiplied when written together (`2xy`), so use one-letter variable names. Add `"positive": true` if the formula only makes sense for positive values (logs, square roots). `mistakes` work with formulas as well.
- `"mistakes"`: wrong answers you can predict, each with its own feedback: `"mistakes": [ { "answer": 1, "feedback": "You plugged in before differentiating." } ]`. They are matched like the real answer (same `tolerance`).

### `match`: tap pairs
```json
{ "id": "m1", "type": "match", "prompt": "Match the organelle to its job.",
  "pairs": [["Nucleus", "Stores DNA"], ["Ribosome", "Builds proteins"], ["Vacuole", "Stores water"]] }
```
Use 3–5 pairs; 6 is the comfortable maximum on a phone. It counts as correct only if there were no mismatches.

### `order`: put items in sequence
```json
{ "id": "o1", "type": "order", "prompt": "Order the stages of mitosis.", "items": ["Prophase", "Metaphase", "Anaphase", "Telophase"] }
```
List `items` in the **correct** order. The app shuffles them. Good for the steps of a worked example he has just seen.

### `build`: tap tiles to build an answer
```json
{ "id": "b1", "type": "build", "prompt": "Build the derivative of $x^4$.", "answer": ["$4$", "$x^3$"], "distractors": ["$x^5$", "$3$"] }
```
Works well for sentences, formulas and translations. `answer` is the tiles in order.

### `cloze`: fill the blanks from a word bank
```json
{ "id": "c1", "type": "cloze", "text": "Plants make {{glucose}} using {{sunlight}}.", "distractors": ["protein", "oxygen"] }
```
Each `{{…}}` is a blank. The word bank is all the blanks plus the `distractors`. Blank the words that carry the meaning.

### `explain`: explain it back (not in Ev's courses)

Ev doesn't use these; the validator warns about them. Documented for other authors.

```json
{ "id": "e1", "type": "explain",
  "prompt": "In your own words: why is the area under a speed-versus-time graph the distance travelled?",
  "model": "Over a short slice of time the speed barely changes, so distance ≈ **speed × time**: a thin rectangle. Adding all the slices gives the total distance, which is the whole area.",
  "points": ["Distance in a short time is speed × time", "That product is the area of a thin rectangle", "Adding all the slices gives the total"] }
```
He types the answer, or says it out loud, then sees the `model` answer and ticks which `points` he covered. All of them counts as right, half as partly right. Without `points` he grades himself (missed it, partly, got it).
- Use it for the one or two big ideas of a unit, where being able to explain is the goal. Don't use it for facts.
- Keep the `model` to two to four simple sentences and the `points` to two to four short, checkable statements.
- It joins long-term review like other questions, and it counts toward the review items.

### `words`: teach vocabulary
```json
{ "id": "w1", "type": "words", "ids": ["ni", "hao", "nihao"], "md": "Optional intro line." }
```
Shows each word from the course `vocab` (section 7) as a card: the word, its reading, meaning, play and slow-play buttons, and an example sentence. Teach 3–5 words at a time, then practise them straight away with questions.

### `label`: label a picture
```json
{ "id": "l1", "type": "label", "image": "img/heart.svg", "mode": "tap",
  "prompt": "Tap each part as it's named.",
  "targets": [ { "label": "Left ventricle", "x": 62, "y": 70 }, { "label": "Aorta", "x": 55, "y": 12, "r": 8 } ] }
```
- A target is a **point** or a **region**. A point is `x` and `y`, percentages of the image's width and height, at the middle of the part; `r` is how far off a tap may land (default 18, in % of the width). When two points are about equally near a tap, the one asked about wins.
- **Always use regions for Ev's courses** (a bare point counts only a small circle around the middle, so correct taps near the edge of a part were marked wrong). Points are only for genuinely tiny marks, and even then give a generous `r`. Regions: `"circle": [cx, cy, r]` (r in % of the width), `"rect": [x, y, width, height]` or `"poly": [[x, y], [x, y], …]`, all in %. A tap anywhere inside the region counts, and so does one within a few % of its edge. Regions can nest: a tap inside several belongs to the smallest, so rings work, like the Earth's layers:
  `{ "label": "Mantle", "x": 50, "y": 14, "circle": [50, 50, 45.5] }`, `{ "label": "Outer core", "x": 50, "y": 32, "circle": [50, 50, 26] }` …
  With a region, `x`/`y` only say where the name pin goes (default: the middle of the region).
- Never mark rings, layers or bands with points down the middle: a tap on the far side of a ring lands nearer the next point in and is marked wrong. The validator warns when points are too close to tell apart.
- Grading: no misses is Good; one miss when there are 4 or more parts is Hard; more is a miss.
- `"mode": "tap"`: he is given a name and taps where it is, one target after another. `"ask": 3` asks a random 3 each time.
- `"mode": "name"`: numbered pins appear and he gives each its name from a word bank. Add plausible wrong names in `"distractors"`.
- Use it for anatomy, maps, fossils, sky charts, machines, diagrams of any kind. Draw the image as SVG where you can (sharp at any size, tiny file) and keep labels off the image itself. Up to 8 targets.

### `balance`: balance a chemical equation
```json
{ "id": "b1", "type": "balance", "prompt": "Balance the burning of propane.", "reactants": ["C3H8", "O2"], "products": ["CO2", "H2O"] }
```
He sets the coefficients with + and − buttons and sees a live count of each kind of atom on both sides. It's correct when every element balances with the smallest whole numbers. Formulas can use brackets (`Ca(OH)2`), hydrates (`CuSO4·5H2O`) and charges (`Fe^3+`, `SO4^2-`); charge is balanced too. The app works out the answer; give `"answer": [1, 5, 3, 4]` only if you want to fix it. Options: `"max"` (largest coefficient, default 12), `"hideTally": true` for a harder version once he's practised.

### `element`: the periodic table
```json
{ "id": "e1", "type": "element", "prompt": "Tap the element with atomic number **11**.", "answer": "Na", "hideDetails": true }
```
- With `answer` (a symbol, name, atomic number, or a list for "tap all…"), it's a question. Without one, it's a free explore: he taps elements to see name, number, mass, category, period and group.
- `"colors": true` colours elements by category. It's off by default for questions, because it would give away questions like "tap a halogen", and on for exploring.
- `"hideDetails": true` hides the details of the element he taps, for questions where they would reveal the answer.
- `"focus": "Fe"` scrolls the table to that area first. The table scrolls sideways on a phone.

**Chemistry notation** works in any text: `$\ce{2H2 + O2 -> 2H2O}$`, `$\ce{SO4^2-}$`, `$\ce{CuSO4.5H2O}$`.

### `write`: handwrite Chinese characters
```json
{ "id": "write-nihao", "type": "write", "chars": "你好", "mode": "trace",
  "prompt": "Write **你好** (*hello*). Tap **Watch** to see the stroke order, then trace each stroke." }
```
- He draws each stroke with a finger. A stroke in the wrong order or direction is rejected and the right one flashes. **Watch** animates the character.
- `mode`: `"trace"` shows a faint outline to trace (use when the character is new); `"recall"` is a blank square with a hint after two misses (use for practice and reviews).
- Grading: no wrong strokes is Good, up to one per character is Hard, more is a miss.
- 1–4 characters per step. Teach the character (a `words` step and a trace step) before asking him to recall it.
- Each character needs stroke data in the zip at `strokes/<character>.json`. Run `python3 add-strokes.py <course-folder>` from the kit: it finds every character used by write steps (and `vocabWrite` words) and copies the data in, with a credits file. The validator flags anything missing.

### `graph`: interactive plot
```json
{
  "id": "g1", "type": "graph",
  "md": "Drag the point. Watch the slope.",
  "x": [-3, 3], "y": [-4, 4],
  "params": [ { "name": "p", "label": "$x$", "min": -2.5, "max": 2.5, "value": 0.5 } ],
  "plots": [
    { "name": "f", "expr": "x^3 - 3x", "color": "aqua", "label": "f(x)" },
    { "expr": "slope(f,p)*(x-p) + f(p)", "color": "rose", "dashed": true }
  ],
  "points":   [ { "x": "p", "y": "f(p)", "color": "rose", "drag": "p", "guides": true, "label": "drag me" } ],
  "shade":    [ { "fn": "f", "from": "0", "to": "p", "color": "teal" } ],
  "riemann":  [ { "fn": "f", "from": "0", "to": "2", "n": "8", "rule": "left", "color": "violet" } ],
  "readouts": [ { "label": "slope", "expr": "slope(f,p)", "digits": 2, "unit": "m/s" } ],
  "goal": { "expr": "abs(slope(f,p))", "below": 0.05, "text": "Make the tangent flat" }
}
```
- **`params`** become sliders. Use `digits: 0` for whole numbers. Whole-number slider steps are easiest for Ev.
- **Precise control is built in:** each slider has − / + buttons for fine steps (hold to repeat), and he can tap the number to type a value. Without a `step`, dragging is magnetic: it clicks onto round numbers (`"snap"` sets the spacing, default about a tenth of the range) and onto the goal when it is within a hair, so an exact target is reachable with a finger. A `step` turns snapping off; use it only when values must be whole or fixed. Keep `goal.tolerance` around 1% of the range.
- **`plots`** draw `y = expr(x)`. A plot with a `name` can be called elsewhere, as in `f(2)`. Options: `color`, `dashed`, `width`, `label`, `hidden`, and `domain: ["0","5"]`.
- **`points`**: `x` and `y` are expressions. `drag: "<param>"` makes the point draggable along x, which sets that param (the point follows the finger from where it was, so it doesn't jump). Also: `hollow` (an open circle), `guides` and `label`.
- **`shade`** fills the area under a named plot. **`riemann`** draws rectangles, with `rule` set to `left`, `right` or `mid`.
- **`goal`** (optional) turns the step into a challenge. Check unlocks when `expr` is `below`, `above` or `equals` (± `tolerance`). Without a goal it's a free exploration with a Continue button. Prefer a goal, and say in `md` what to try first.
- Other options: `height` (px), `xLabel`, `yLabel`, `gridX`, `gridY`.
- Colors: `teal`, `aqua`, `peri`, `violet`, `lavender`, `rose`, `sky`, `ice`, `mist`, `text`, or any `#hex`.

**Expression language:** `+ - * / ^ %`, comparisons (`< > <= >= == !=`), parentheses, and implicit multiplication after a number or a bracket (`2x`, `3(x+1)`, `(x+1)(x-1)`; write `x*(x+1)` with the `*`). Functions: `sin cos tan asin acos atan atan2 sinh cosh tanh sec csc cot sqrt cbrt abs ln log log2 exp floor ceil round sign min max pow clamp`. Constants: `pi`, `e`, `tau`. Calculus helpers: `slope(f, x)` (numeric derivative of a named plot) and `area(f, a, b)` (numeric integral). Variables are `x` plus your params. Trig functions take radians, so convert degree sliders with `t*pi/180`. Graphs aren't only for math: use them for physics (position and time), economics (supply and demand), biology (population growth) and anything else with a curve.

### `page`: custom interactive HTML (sandboxed)
```json
{ "id": "sim", "type": "page", "src": "pages/simulator.html", "graded": true, "review": false, "height": 480, "params": { "level": 2 } }
```
- Use this for anything the built-in types can't do: simulations, drag-and-drop diagrams, mini-games, timelines, molecule builders.
- `graded: true`: the page decides correctness by calling `Engram.complete({ correct })`. The footer button stays disabled until it does.
- `graded: false` (default): Continue is always available. Add `"mustComplete": true` to require `Engram.complete()` first.
- `height`: pixels, `"full"` (the whole screen), or omitted (auto-sizes to the content).
- `params`: any JSON, handed to the page as `info.params`, so one page can serve several steps.
- `review: true` brings a graded page back in spaced-repetition reviews.

See section 6 for how to write pages.

---

## 6. Custom pages

Pages run in a **sandboxed, offline iframe**. That means no network, no `localStorage` or cookies, no popups and no access to the app. Everything must be in the zip. Use plain HTML, CSS and JS. Frameworks are fine if their files are bundled in the zip, but vanilla JS is preferred.

Every page should start from this template:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="/sdk/engram.css">
<style> /* page-specific styles */ </style>
</head>
<body>
  <h3>Title</h3>
  <p class="e-muted e-small">One-line instruction.</p>
  <div class="e-glass"> … your interactive … </div>
  <button class="e-btn primary" id="done" style="width:100%">Check</button>
<script src="/sdk/engram.js"></script>
<script>
  Engram.onReady(function (info) {
    // info.saved:  whatever you passed to Engram.save() last time (or null)
    // info.params: the step's "params" from the lesson JSON (or null)
    // info.review: true when shown in a review session
    Engram.renderMath(document.body);   // only if the page uses $…$
  });
  document.getElementById('done').onclick = function () {
    Engram.complete({ correct: true });    // or false, with { answer: "the right answer was…" }
  };
</script>
</body>
</html>
```

**SDK (`/sdk/engram.js`):**

| Call | What it does |
|---|---|
| `Engram.onReady(fn)` | Runs once the app has connected and applied the theme. Start drawing here. |
| `Engram.complete({correct, answer})` | Finishes the activity. On graded pages the app shows correct or incorrect feedback; `answer` is optional text. |
| `Engram.next()` | Moves on (ungraded pages only). |
| `Engram.save(obj)` | Keeps a small JSON state that comes back as `info.saved` next time. |
| `Engram.haptic(kind)` | `'tap'`, `'tick'`, `'success'` or `'error'`. |
| `Engram.renderMath(el)` | Renders `$…$` inside `el` with KaTeX. |
| `Engram.color(name)` | A palette hex value, such as `Engram.color('teal')`. |

**SDK CSS classes (`/sdk/engram.css`):** `e-glass` (glass card), `e-btn` / `e-btn primary`, `e-chip` / `e-chip on`, `e-stat`, `e-row`, `e-stack`, `e-muted`, `e-small`, `e-center`, `e-good` (teal) / `e-bad` (rose), `e-pop` (entrance animation). Range sliders and text inputs are pre-styled. CSS variables match the palette: `var(--teal)`, `var(--cacc)` (the course accent) and so on.

**Page design rules:**
- A page exists to teach one idea. He should have to decide or build something, and then see the consequence. A page he only watches teaches little.
- Design for a phone first, about 380–420 px wide. Use touch, and `pointer` events rather than `mouse`.
- Canvas: scale for `devicePixelRatio`, and size from `clientWidth` in `onReady` and on `resize`.
- Use the transparent background the page already has, so the app's gradient shows through. Use `e-glass` panels.
- Make it obviously interactive: a clear instruction line, immediate visual feedback and a satisfying finish.
- Sliders on a page are hard to land exactly with a finger: give fine − / + buttons or snap to round values, and grade with a fair tolerance.
- Graded pages should be fair: allow a reasonable tolerance, show the correct value afterwards, and call `complete` exactly once.

---

## 7. Flashcards, vocabulary and spaced repetition

- When Ev finishes a lesson, every graded built-in step in it (`choice`, `truefalse`, `input`, `match`, `order`, `build`, `cloze`, `label`, `balance`, `element`, `write`) enters his review queue, unless it has `"review": false` or `"predict": true`.
- `cards[]` in `course.json` add classic flip cards. A card with `"lesson": "<lesson id>"` unlocks when that lesson is finished. A card without one unlocks with the first finished lesson.
- Reviews are scheduled with **FSRS**, the memory model used by modern Anki. It tracks how stable and how difficult each item is for him, and brings it back when his chance of recalling it drops to his target (90% by default). Stable ids matter, because that memory state is stored per id.
- How a question went in the lesson sets its first review: right first time, about 3 days; needed the hint, 2 days; missed, the next day. After that the gaps grow with every successful recall, into months.
- In a review, an answered question is graded automatically (right, wrong, or "Hard" if he used the hint) and he can tap Unsure / Got it / Easy. Flashcards and `explain` steps are self-graded.
- The app limits how many new items enter review each day (20 by default), so a binge of lessons is spread over the following days.
- Section 2.4 says what deserves to be reviewed and how to write a good card.
- Cards can have sound: `"audio"` plays when the card is flipped, `"frontAudio"` when it appears.

### Vocabulary (language courses)
List the words in `course.json`, and set the course `language` so the phone can speak them:
```json
"language": "zh-CN",
"vocab": [
  { "id": "nihao", "word": "你好", "reading": "nǐ hǎo", "meaning": "hello", "lesson": "greetings",
    "example": "你好！我是老师。", "exampleMeaning": "Hello! I'm a teacher.", "audio": "audio/nihao.mp3" }
]
```
- `id`, `word` and `meaning` are required. `reading` is the pronunciation (pinyin, kana, IPA…). `accept` lists other answers that count when the word is typed. `audio` is optional: without it the phone's text-to-speech says the word in the course `language`.
- A word unlocks when he finishes its `lesson`, or the lesson whose `words` step lists it.
- **Every word is reviewed on its own, in three directions**: recognise it (see the word, pick the meaning), listen (hear it, pick the meaning) and produce it (see the meaning, give the word). Producing starts a day later. The wrong options come from the course's other words, so give a course at least 8 words.
- `"vocabWrite": true` adds a fourth direction for Chinese words: **write it** by hand from the meaning and reading. Run `add-strokes.py` after adding words.
- `"vocabTyped": true` in course.json makes "how do you say…" a typed answer. Use it for languages written with an alphabet. For Chinese and Japanese, leave it off and he chooses from four.
- `"vocabShowReading": true` shows the reading next to the word in recognition reviews. Leave it off once he should be reading the script itself.
- Words from the list are automatically **tappable** in explanations and examples: one tap shows the reading and meaning and plays the word. `"gloss": false` in course.json turns this off.
- Audio: course audio files (mp3, ogg or m4a) always work offline. Otherwise text-to-speech uses the voices installed on his phone. Engram (2.6+) uses whichever installed voice app speaks the course `language`, even if it isn't the phone's default. When none does, the course page shows a "No … voice on this phone" card, and tapping it (or the first play button) opens a setup screen with two options and store buttons: **SherpaTTS** (F-Droid, open source, offline after one download) or Google's **Speech Recognition & Synthesis** (Play Store). He can also reach this screen from Settings → Voices for language courses. So a course only has to set `language` correctly (`zh-CN`, `es-ES`, `ja-JP`…). Recorded audio for the vocabulary is still better when you can provide it. Name files after the word id (`audio/nihao.mp3`).
- Teach words in context: introduce 3–5 with a `words` step, use them at once in `build`, `match`, `cloze` and listening questions (a `choice` with `audio`), and reuse them in later lessons' sentences.

---

## 8. Validate and preview before delivering

The **Engram Course Kit** contains the validator, a desktop preview, the stroke-data tool and the sample courses.

```bash
node app/web/js/validate.js path/to/course-folder      # or a .zip
python3 preview.py path/to/course-folder               # opens http://localhost:8765 in your browser
python3 add-strokes.py path/to/course-folder           # Chinese write steps only
```

- The validator checks structure, ids, answers, expressions, missing files (including stroke data) and online links. **Fix every ✗ error.**
- It also checks learning design: lessons with no questions, too much reading, long cards, questions with no `explain` field (the explanation shown after answering), only multiple choice, questions that depend on something not attached, and too many review items. **Fix every ⚠ warning too**, or have a specific reason not to.
- It warns above 18 steps per lesson (closing questions don't count), above 8 review items, and above 45 words in one frame of a scene.
- Every variant is checked, and questions with `vars` are sampled many times: a draw that divides by zero, leaves a placeholder unfilled or makes two options identical is reported with the numbers that caused it.
- The validator can't judge sections 1 and 2.7 (first-time understandability, analogies, visuals, teach-first, mental math). Check those yourself, frame by frame: **re-read every screen as a first-time learner**.
- The preview runs the real Engram UI in a browser. Play every lesson once, and check custom pages and diagrams at a phone-sized window.
- **Every frame on one sheet:** `python3 tools/frames/shoot.py course-src/<course> <folder>` draws every frame of every scene, every question's picture and each wrong answer played out, and lists maths that fails to render and words that overlap or run off a picture. Look at every sheet: that is the check section 2.6 asks for.
- **Every lesson played through:** `python3 test/play_course.py course-src/<course>` plays each lesson in the real app and answers from the answer key, closing questions included. A `graph` step's goal is met by moving its sliders, so a goal that can't be reached is caught too. Anything marked wrong, any page error or a lesson that doesn't reach its end is reported. `SHOTS=<folder>` with one or two lesson ids saves a phone-sized picture of every screen: use it to look at `graph` steps, which the frame sheets don't draw. It can't tell you the key itself is right: work out every answer again by hand.
- It warns about Ev's house rules too: `explain` steps, `"checkpoint": true`, cards over ~210 words, label points too close together.
- If you can't run tools, check carefully against this guide. Ev can also tap **⋯ → Check course** in the app after importing.

### Fixing flagged questions

While studying, Ev taps the **flag** at the top of any question that looks wrong or confusing, picks a reason and may add a note. He shares the list from Settings → Flagged questions (or the course's ⋯ menu). Each entry gives the course id and version, the lesson id and title, the step id (and variant number), his reason and note, and the question text. To fix one:
1. Find the step by its lesson id and step id; read it with the lesson's teaching before it.
2. Fix the real cause (answer key, wording, picture, missing teaching, tap regions). Keep the step `id` so his review history stays.
3. Bump the course `version`, run the validator, and say which flags were fixed so he can remove them.

Ev can also remove a card from his reviews entirely (in a review, the flag button → Remove from reviews). "Remove and flag it" adds a flag with the note *Removed from reviews*: treat those like any other flag. After fixing one, tell him he can restore it from Settings → Removed cards.

**Zip it** with `course.json` at the top level:
```bash
cd my-course && zip -r ../my-course.zip . -x '.*'
```
File name suggestion: `<id>-<version>.zip`, for example `ev.intro-biology-1.0.0.zip`.

---

## 9. Quality checklist

Structure
- [ ] `format: 1`, a permanent `id`, `title` and `version`; an `accent` from the palette (not red or rose) and an `icon`
- [ ] Every step has a stable `id`
- [ ] No web links or online assets; every file referenced is in the zip
- [ ] Math uses `$…$`, and backslashes in JSON strings are doubled (`"$\\frac{a}{b}$"`); dollar amounts are written outside math as `\$5`
- [ ] The validator (Engram 2.6+ kit) passes with 0 errors and 0 warnings
- [ ] `subject` set; `credits` and `equivalents` only if the course really matches that college scope
- [ ] Chinese write steps (and `vocabWrite`) have stroke data from `add-strokes.py`

First-time learner (section 2.7)
- [ ] Every screen re-read as someone who has never seen the subject: every term defined, notation read aloud, no hidden prerequisites, a "why" for every rule
- [ ] Foundation lessons cover any basics the course leans on
- [ ] Hard topics have their own on-ramp lesson or screens; later units bridge back to earlier pictures
- [ ] Every lesson opens with one real problem and answers it at the end
- [ ] Every procedure has a numbered, fully worked example with all arithmetic shown and a check at the end
- [ ] Common mistakes are shown and disarmed

Ev's preferences
- [ ] Explanations are simple but adult: plain words, real terms defined on first use, everyday adult examples and analogies, no childish framing
- [ ] Teaching is in `scene` (or `graph`) steps, one or two short sentences a frame, extra reading behind "Why?"
- [ ] Every frame, every right answer and every wrong answer's picture has been looked at; American spelling throughout
- [ ] No question comes before the teaching it needs; no `"predict": true` steps
- [ ] Every new kind of question follows a worked example of that kind
- [ ] Every answer can be worked out in his head; any trig value, root or power needed has already been given

Learning
- [ ] Each lesson has one objective ("After this you can …"), about 10–14 steps and 8 minutes, a question after every picture, and at least five closing questions with `"finish": { "inARow": 3 }`
- [ ] New procedures go worked example → partly completed → on his own
- [ ] Each lesson has questions where he produces the answer, not only multiple choice
- [ ] Each lesson ends with a question in a new everyday context
- [ ] Every question makes sense on its own and has an `explain` that names the common mistake
- [ ] Wrong options are real misconceptions, with per-option `feedback`; predictable wrong `input` answers have `mistakes`
- [ ] Review questions have `variants` or `vars` wherever the idea can be asked more than one way
- [ ] No `explain` steps and no `"checkpoint": true`
- [ ] Every `label` target is a region covering the whole part (never a bare point for a part with a shape), checked by drawing the regions over the picture
- [ ] Language courses: every word in `vocab` with a reading and an example, a course `language` tag that a voice app can speak (`zh-CN`, not `chinese`), words taught in a `words` step and used straight away
- [ ] Pictures with parts use `label`; chemistry uses `\ce{}`, `balance` and `element` where they fit; algebra answers use `"math": true`
- [ ] Each unit ends with a mixed review lesson; the course ends with a capstone
- [ ] 3–8 review items per lesson, counting cards; warm-ups have `"review": false`
- [ ] Flashcards hold one fact each, with no lists
- [ ] Every fact and answer key has been checked

---

## 10. Prompt template for building a course

> Build an Engram course (format 1) on **[TOPIC]** for Ev. Follow the attached ENGRAM-COURSE-GUIDE.md exactly, especially sections 1, 2 and 2.7: assume he has never seen any of this before and must understand it on first read; each lesson works out one real problem; teach with `scene` steps, one or two short sentences a frame; a question after every picture; wrong answers shown in the picture; closing questions until three in a row are right; about 8 minutes a lesson; no "in your own words" steps and no check-ins; numbers he can do in his head. Start with foundation lessons for any basics the course needs, and give hard topics their own on-ramp lessons. Scope: **[e.g. 3 units × 5 lessons plus a mixed review lesson per unit and a capstone; beginner]**. First give me the outline: units, lessons, each lesson's one-line objective, and which topics get foundations or on-ramps. After I approve it, build the course. Run the validator, fix every error and warning, check every answer key, render and look at every diagram, re-read every screen as a first-time learner, and give me the finished `.zip`.
