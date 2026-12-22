# Engram courses · house style for Ev's courses (learner-first + fully illustrated)

> **Out of date since December 2026.** This was the reading-heavy style. `ENGRAM-COURSE-GUIDE.md` replaces it and wins wherever the two differ. Kept for the history of what Ev asked for.

Addendum to `claude/engram-course-guide.md`. Since 2026-11-17 the guide itself carries the learner-first standard (section 2.7), the 14–18-step lesson shape and the analogy/story requirement; this note keeps the course-specific history. Where the two differ, **this note wins** for Ev's courses.

## Current versions (2026-11-17)
| Course | Version | Lessons | Steps | Notes |
|---|---|---|---|---|
| `ev.biology` | 2.0.1 | 112 | 1315 | B1–B10; +86 learner-first screens |
| `ev.chemistry` | 2.0.1 | 112 | 1295 | C1–C10; +2 orbital on-ramp lessons (C1.3a, C1.3b), ~95 screens |
| `ev.mathematics` | 3.0.0 | 128 | 1340 | M1–M11; +5 foundation lessons (m1-0a…e), +94 screens |

The per-course notes (`engram-biology-course`, `engram-chemistry-course`, `engram-math-course`) describe structure and conventions; their step counts predate these versions.

## What Ev asked for, in order
1. **More depth and repetition** (2026-11-15).
2. **No "in your own words" steps.** Never write `explain` steps.
3. **A visual on every screen.**
4. **No mid-lesson check-ins.** Never add `"checkpoint": true`.
5. **Teach the content well**: every question must make sense.
6. **Forgiving tap-the-picture questions** (2026-11-16): use regions for parts with a shape.
7. **Learner-first rewrite** (2026-11-17): lessons still felt "barebones"; everything must be understandable **the first time**, assuming no prior knowledge (chemistry orbitals got their own on-ramp lessons). He also asked for the course-creation docs to be updated so new courses come out right first time (done: guide §1, §2.2, §2.7, §8–10).
8. **Voice setup built into the app** (2026-11-17): on GrapheneOS no Chinese voice was installed and the old message didn't say what to do. Engram 2.6 shows a setup screen (SherpaTTS from F-Droid, or Google Speech Recognition & Synthesis from the Play Store) whenever a language course has no voice, and uses any installed engine that speaks the language. Courses just set `language` correctly.
9. **Colour roles** (2026-11-18): red/rose Check and Continue buttons felt wrong to him. Since Engram 2.9 lesson buttons are always teal (periwinkle after a miss) and red/rose course accents show as violet. Never give a course a red or rose `accent`; keep rose for "wrong" only (guide §1). He can also remove cards from his reviews ("Remove and flag it" leaves a flag with the note *Removed from reviews*).

## What the 2026-11-17 pass added
- **Every content lesson** in all three courses got at least one new teaching screen, each with its own diagram: an analogy ("picture it"), a "how we know" story, a real-world screen, or a step-by-step worked example. Examples: hotel floors for electron shells, a bus for Hund's rule, a hydroelectric dam for respiration, a cookbook for DNA, socks for meiosis, Semmelweis, Snow's pump, Lucy, the Grants' finches, Königsberg, Hilbert's hotel.
- **Orbitals** (chemistry): new lessons C1.3a "Orbitals: where electrons live" and C1.3b "Filling orbitals, step by step", bridging screens in C9.3–C9.5, C10.5 (d-orbital splitting) and C5.1 (hybridization on-ramp, σ/π overlap picture).
- **Math foundations**: new lessons before M1.1 on negative numbers, fractions, order of operations, decimals and percentages, and the language of algebra. Also slower screens for logs, SOH CAH TOA, limits and derivatives from first principles.
- **Run-breaking questions** so no lesson has three teaching screens in a row.

## Lesson shape
See guide §2.2: warm-up → why/puzzle → teach → check ×3–5 (with a picture-it and a how-we-know/real-world screen) → worked example → closer look (`deep`) → check (`deep-q`) → key points (`key`) → transfer. 14–18 steps. Step ids `deep`, `deep-q`, `key` are reserved; new screens added in later passes use ids prefixed `n-` (math) or descriptive ids, checked for clashes.

## Visual rules
- **Every teaching (`text`) screen has its own diagram**, right under the heading, saying something the text says.
- **A question gets a diagram of its givens** when one exists, never one that shows the answer; others get a topical banner (two per lesson, alternating).
- All pictures are generated SVG in the Noctilucent Zen palette, 360 px wide, no text under 10 px. Render contact sheets and look at them before delivering (labels overlap or truncate easily; `|` in a card string splits title from body).

## Tap-the-picture (label) steps
- All six label steps (bio B1.5, B2.2, B7.2, B7.5; chem C4.7, C8.3) use region targets since bio/chem 2.0.1, checked with overlays. Patched via the `set` op in `biotext8.py` / `chemtext8.py`. Needs Engram 2.5+.

## Answer rules
- Numeric `input` answers must be reachable by mental math; for fraction answers ask for one part ("?/6: give the top number") or use `choice`.
- Since Engram 2.5 the app accepts any correctly rounded answer with 2+ decimals.

## Flagged questions (Engram 2.5)
Fix the step in place (keep its `id`), bump the course version, run the validator, and tell him which flags are fixed.

## How the courses are built (sandbox, may not persist)
- Pristine bases `bio-base`, `chem-base`, `math-base` → `python3 figs/apply.py <bio|chem|math>` → `*-course`. Never edit the course folders directly.
- `figs/fig.py` diagram functions; `figs/orbfig.py` orbital diagrams (shapes, hotel, aufbau chart, s/p/d/f block table, MO diagrams, σ/π overlap, hybrids, d-orbital ligands).
- `figs/<course>N.py`: diagram specs, `S(lesson_id, step_id=figure)`, merged per lesson.
- `figs/<course>textN.py`: text patches `T = {lesson_id: [ops]}` with ops `add`, `sub`, `new` (insert a teaching screen after a step), `newq` (insert a question) and `set` (overwrite fields of a step, e.g. label targets). `<course>text9.py` holds run-breaking questions and loads last.
- `figs/<course>lessonsN.py`: whole new lessons, inserted with `after=` or `before=` a lesson id.
- `figs/<course>art.py`: banners per lesson id prefix. Versions live in `CFG` in `apply.py`.
- `tools/check_deep.py <course-dir>`: errors, un-illustrated text, "3 text cards in a row", word counts.
- If the sandbox is gone, the zips are the source: lesson JSON plus `img/`.

## Not yet done
- Not run in the app or through the Engram validator. The 2.6 validator's limits match the house style (warns above 18 steps and above 8 review items), so any warning now is real.
- Mixed review lessons and capstones don't yet include questions on the new screens or the new foundation lessons.
