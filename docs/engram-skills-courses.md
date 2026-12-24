# The hands-on courses: Home repair, and Bushcraft and survival

| Course | id | Folder | Sources |
|---|---|---|---|
| Home repair | `ev.home-repair` | `course-src/home-repair` | `tools/skillscourse/home1.py` … `home6.py` |
| Bushcraft and survival | `ev.outdoors` | `course-src/outdoors` | `tools/skillscourse/out1.py` … |

`tools/skillscourse/build.py` writes the course folders (don't edit them by hand); `--check` compares them with the sources.
`kit.py` holds the picture shapes and question helpers, `heads.py` the course texts and versions, and `wording_*.py` replaces
wrong answers that were much shorter than the right one, which gave the answer away. Unit, lesson, step and card ids are
permanent. A change reaches installed phones only when the version in `heads.py` goes up.

## Home repair

1. `walls`: nail holes, finding a stud, a doorknob hole, mudding, hanging a TV, a stain that comes back
2. `water`: the shutoff, a running toilet, a clog, a dry trap, a dripping faucet, frozen pipes, hot water
3. `power`: breakers, GFCI outlets, testing that a wire is dead, the three wires, a dead outlet
4. `air`: gas smell, carbon monoxide, a pan on fire, smoke alarms, the furnace filter, mold, drafts
5. `fix`: screws, a sticking door, glue, tub caulk, level and square, ladders
6. `jobs`: whole situations (a new house, a leaking ceiling, three days without power)

Units 1 to 5 each end with a mixed review.

### Facts that matter for safety, and where they were checked (December 2026)

- GFCI: trips at about 5 thousandths of an amp, test monthly (CPSC publication 099).
- Carbon monoxide: generators at least 20 feet from the house, alarms on each level and outside sleeping areas (CPSC).
- Smoke alarms: every level, every bedroom, outside sleeping areas, test monthly, replace after 10 years (CPSC, NFPA).
- Gas smell: leave, touch no switches, call from outside (Connecticut PURA).
- Hot water: 120 °F; 140 °F burns in about 6 seconds (CPSC publication 5098).
- Pan fires: lid, heat off, never water; extinguisher from about 6 feet (Illinois Extension).
- Frozen pipes: trickle, 55 °F, never a flame. Mold: dry within 24 to 48 hours, humidity 30 to 50% (EPA).
- Lead: homes from before 1978 (EPA). Aluminum wiring: about 1965 to 1973, call an electrician (CPSC publication 516).
- Ladders: 4 to 1, 3 feet past the edge, three points of contact (OSHA).
- Food in a power cut: about 4 hours in a closed fridge, 48 in a full freezer (USDA).

Anything inside the breaker panel, on a gas line or on aluminum wiring is taught as "stop and call someone".
