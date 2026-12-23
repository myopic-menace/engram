# Engram biology course (`ev.biology`)

> **December 2026: the course described here no longer exists.** Ev's copy was lost and he chose to start fresh. Use this file only as an **outline of topics and their order**. The lesson style, step counts, step ids and picture rules below are out of date: follow `ENGRAM-COURSE-GUIDE.md`, and use `course-src/biology` as the model. The new course is `ev.biology2`, complete since 2.22.0: 49 lessons in 7 units.

Status: **1.0.0 delivered 2026-11-15** as `ev.biology-1.0.0.zip`. Covers the whole Traveler Path biology track (Protocols.html § 9.1), B1–B10. First course written in the **thorough style** Ev asked for on 2026-11-15 (see `claude/engram-course-guide.md` § 1).

## Shape
- 20 units, 112 lessons, about 1,300 steps, 82 flashcards, roughly 17.5 hours. Folder: Fundamentals. Accent `#EFA8C8`, icon 🧬, `subject: "Biology"`, `sequential: false`.
- Each B course = two units (`bN-a`, `bN-b`), each ending in a mixed review (`bN-review-a/b`); the second unit ends with `bN-capstone`.
- Mostly 4 content lessons per unit. Exceptions: **B7** has 10 content lessons (5 + 5); **B8** is split 5 + 3.
- Lesson ids: `bN-k-<slug>` (e.g. `b3-7-population`). Card ids: `gN-<slug>`. Ids are permanent. One flashcard per content lesson.

| Course | Topic |
|---|---|
| B1 | Foundations of life |
| B2 | Cell biology |
| B3 | Genetics |
| B4 | Molecular biology |
| B5 | Evolution |
| B6 | Ecology |
| B7 | Anatomy & physiology |
| B8 | Microbiology |
| B9 | Biochemistry |
| B10 | Neuroscience |

## Thorough style, as used here
- Content lessons run 10–14 steps: warm-up → several teach/check pairs (each idea gets its own text step of up to about 190 words, then a question on it) → a **Key points** recap text → an "Apply it somewhere new" question → usually an `explain` step.
- Important ideas are deliberately repeated: in the recap, in the next lesson's warm-up, in the unit review and in the capstone.
- All the earlier rules still hold: teach before asking, no `predict`, adult plain tone, every term defined on first use, mental-math numbers, standalone review items.
- Review load is still capped: the build keeps at most 5 questions per content lesson (plus the card) in long-term review, preferring ones with variants, inputs, orders, explains and the transfer question; the rest are `"review": false`.

## Interactives and images
- 4 `label` steps (bacterium, animal cell, neuron, heart), 4 `graph` explorations (Hardy–Weinberg, logistic growth, Michaelis–Menten, action potential), 61 `order`, 58 `match`, 76 `explain`, 92 numeric `input` (Punnett ratios, Hardy–Weinberg, energy pyramids, doubling, ATP counts…).
- Images in `img/` (generated SVG, Noctilucent Zen palette): cell, bacterium, membrane, dna, punnett, mitosis, tree, pyramid, neuron, heart, dogma, synapse, cycle, protein, plus `-blank` versions of cell, bacterium, neuron and heart for the label steps.

## Editing notes
- Source was generated from Python modules (`b1.py`–`b10.py`, each exporting `UNITS` and `CARDS`) with a build script and the same checker and lint as math and chemistry. The sandbox copy may not persist; if it's gone, edit the lesson JSON in the zip.
- Re-import replaces all files, so every version must contain the full course. Bump `version`.
- Checked only with the sandbox checker (0 errors), not the in-app validator (⋯ → Check course). Lessons longer than 10 steps exceed the guide's older 5–10 guidance on purpose.
- Content notes: figures are rounded and stated as approximate (ATP per glucose ≈ 30–32; human genes ≈ 20,000; CO₂ 280 → 420+ ppm). Open scientific questions (origin of life, consciousness, how much human epigenetic inheritance matters) are presented as open.
