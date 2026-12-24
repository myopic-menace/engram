# The hands-on courses: Home repair, and Bushcraft and survival

| Course | id | Folder | Sources |
|---|---|---|---|
| Home repair | `ev.home-repair` | `course-src/home-repair` | `tools/skillscourse/home1.py` … `home6.py` |
| Bushcraft and survival | `ev.outdoors` | `course-src/outdoors` | `tools/skillscourse/out1.py` … `out7.py` |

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

## Bushcraft and survival

1. `first`: what kills first, cold, hypothermia, heat, lost
2. `shelter`: bed and size, campsite, tarp, bowline, taut-line hitch, lightning
3. `fire`: heat, fuel and air, wet wood, one match, putting it out, safe cuts, sharpening
4. `water`: a clear stream, treating water, a hot day, wild food, bears
5. `way`: sun, shadow and Polaris, contour lines, bearing and declination, timing
6. `aid`: bleeding, ankle, burns and blisters, snakes and ticks, CPR
7. `cases`: whole situations (lost at dusk, a car in a blizzard, a stream crossing)

Units 1 to 6 each end with a mixed review.

### Facts that matter for safety, and where they were checked (December 2026)

- Water: boil 1 minute, 3 above 6,500 feet; filters miss viruses; chemicals and algae toxins stay in (CDC).
- Hypothermia: stages, gentle handling, warm the chest, nothing by mouth when confused (Wilderness Medical Society, US Forest Service).
- Heat stroke: 911, cool with water, nothing to drink when confused (CDC).
- Bleeding: hard pressure, pack, tourniquet 2 to 3 inches from the wound and never on a joint, note the time (Stop the Bleed).
- Snakebite: 911, stay calm, mark the swelling; no cutting, sucking, ice or tourniquet (CDC, American Heart Association).
- Ticks: fine tweezers, straight out, watch for rash or fever for several weeks (CDC).
- Burns: cool running water for 10 minutes or more, no ice or butter, when to get help (Mayo Clinic).
- CPR: at least 2 inches, 100 to 120 a minute (American Heart Association 2025). Ankles: Ottawa ankle rules.
- Lightning: 30 minutes after the last thunder (National Weather Service).
- Campfire: 15 feet from tents, drown, stir, drown, feel (Smokey Bear).
- Bears, river crossings: National Park Service. Lost: stay put (US Forest Service).
- Car in a blizzard: stay, clear the exhaust, about 10 minutes an hour (National Weather Service).
- Declination: subtract east, add west, from map to compass (USGS).
- Wild food: the course teaches no edible plants on purpose, only why guessing kills. Poison Control 1-800-222-1222.
