# Engram course · Mathematics (ev.mathematics)

> **December 2026: the course described here no longer exists.** Ev's copy was lost and he chose to start fresh. Use this file only as an **outline of topics and their order**. The lesson style, step counts, step ids and picture rules below are out of date: follow `ENGRAM-COURSE-GUIDE.md`, and use `course-src/biology` as the model. Give the new course a new id, `ev.mathematics2`.

One Engram course for Ev's whole Traveler Path math track (Protocols.html § 9.1). Ev chose **one giant zip**.

## Status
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

## Structure (ids are permanent)
Each M course has two units, `mN-a` and `mN-b`. Each unit has 4 lessons and then a mixed review (`mN-review-a` / `mN-review-b`); `m3-a` has 6 lessons. The second unit ends with `mN-capstone`. Lesson ids are `mN-k-<slug>`. Card ids are `k-…` (M1–M2) and `kN-…` (M3 onward), one per content lesson.

## Editing later
- The zip's `course.json` and `lessons/*.json` are the complete source. Re-importing replaces all files, so every new version must contain every lesson. Never rename an id.
- Follow `claude/engram-course-guide.md`, especially section 1, plus the thorough style above (see also `claude/engram-thorough-style.md`).
- Before using any rule or symbol in a lesson, confirm an earlier lesson teaches it. This was the main defect the 2.1.0 sweep found.
- Not run through the real in-app validator (⋯ → Check course); only the sandbox checker (0 errors).
- Possible future additions: M12+ electives (complex analysis, topology, numerical methods), or harder "challenge" variants.
