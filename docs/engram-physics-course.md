# Engram course · Physics (`ev.physics`)

Physics from the ground up, leaning toward engineering. Same style as Biology, Chemistry and Mathematics: each lesson works out one real puzzle with moving pictures, a question after each picture, the rule as a cloze, then closing questions until three in a row are right. `ENGRAM-COURSE-GUIDE.md` is the standard.

**Status: 1.0.0, complete (Engram 2.31.0).** 12 units, 90 lessons, 162 cards. Folder Fundamentals, `subject: "Physics"`, `sequential: false`. No physics is needed to start, and every sum can be done in your head.

**Where it ends up:** the last unit is seven whole jobs that need everything before them, such as sizing a footbridge, reconstructing a crash and bringing an island's power back.

## Units (ids are permanent)

| Unit | Lessons |
|---|---|
| `motion` · How things move | `commute`, `merge`, `black-box`, `well`, `thrown`, `flight`, `motion-mix` |
| `forces` · Forces | `seatbelt`, `cart`, `moon`, `elevator`, `tires`, `rocket`, `skydiver`, `bend`, `forces-mix` |
| `energy` · Energy | `stairs`, `coaster`, `crash`, `power`, `gas`, `egg`, `energy-mix` |
| `machines` · Machines | `wrench`, `crane`, `pulley`, `bike`, `skater`, `orbit`, `machines-mix` |
| `structures` · Structures | `arch`, `beam`, `truss`, `heel`, `cable`, `window`, `ant`, `structures-mix` |
| `fluids` · Water and air | `depth`, `hydraulic`, `floating`, `hose`, `wing`, `drag`, `air-mix` |
| `heat` · Heat | `pie`, `insulation`, `expansion`, `thermos`, `heatpump`, `engine`, `heat-mix` |
| `electricity` · Electricity | `bird`, `ohm`, `lights`, `breaker`, `grid`, `battery`, `elec-mix` |
| `electronics` · Magnets and electronics | `motor`, `generator`, `transformer`, `diode`, `transistor`, `capacitor`, `control`, `magnet-mix` |
| `waves` · Waves and light | `resonance`, `thunder`, `strings`, `doppler`, `fiber`, `lens`, `spectrum`, `cancel`, `waves-mix` |
| `modern` · Atoms, light and time | `photon`, `fission`, `halflife`, `fusion`, `scans`, `gps`, `modern-mix` |
| `cases` · Whole cases | `footbridge`, `crash-case`, `loop-case`, `elevator-case`, `cabin-case`, `rocket-case`, `island-case` |

Units 1 to 11 each end with a mixed review told as one story.

## How it's built

- **Source:** `tools/physicscourse/` (`p01.py` to `p12.py`, one per unit; `phys.py`, the kit; `meta.py`, title, description and version). `python3 tools/physicscourse/build.py` writes `course-src/physics`; `--check` confirms the two still match. Edit the Python, never the JSON.
- `phys.py` builds on `tools/mathcourse/kit.py`, and both folders are on the import path. So unit files here start with `p`: `mathcourse` has its own `u1.py` to `u14.py`. After a change to that kit, run `--check` for both courses.
- **Checks:** `node assets/web/js/validate.js course-src/physics`; `tools/frames/shoot.py` and look at every sheet; `test/play_course.py`; then `python3 tools/physicscourse/dump.py <unit>` and work every answer out again by hand. The last two are quicker with the lessons split over a few runs, each with its own `PORT`.
- A change reaches installed phones only when the version in `meta.py` goes up.

## Conventions

- **Units:** metric for sums (meters, seconds, kilograms, newtons), with everyday American units where the reader knows them (mph, °F, miles). Gravity is 10 m/s² and 10 N per kilogram. Pressure is N/cm², so 1 meter of water is 1.
- **Handy numbers:** 10 m/s ≈ 22 mph; a fall covers 5 × t × t meters; speed² = 20 × drop; sound takes 5 seconds a mile; outlets are 120 volts on a 15-amp circuit; full sun is 1,000 watts a square meter; warming 1 kg of water by 1 °C takes about 4 kJ; steel grows 1 mm per 100 m per °C.
- **Colors:** mint is a push that helps or the answer, coral is a push against or something lost, amber is speed or something to notice, sky and sand are things.
- **Shapes in `phys.py`:** cars, trucks, crates, people, rockets, force arrows, gears, springs, circuits, batteries, bulbs, coils and waves.
- **Words:** plain first, then the name (“how stubborn it is about turning”, then “moment of inertia”).

## Simplifications made on purpose

- Lift is explained as air pushed down and as a pressure difference, and the lesson says these are the same event. The “equal time” story is named as a myth.
- The hose lesson gives friction in the hose as the reason a thumb speeds the water up, since narrowing alone doesn't explain it.
- The two halves of the relativity correction for GPS (−7 and +45 millionths of a second a day) are given without a derivation.
- Friction and drag are left out of sums unless the lesson is about them, and the question says so.
