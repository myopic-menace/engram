# The Big Picture (`ev.big-picture`)

New in 2.28.0, still a draft: 47 lessons in 5 units so far, 84 course cards. History and whole cases come next. Lesson style: `ENGRAM-COURSE-GUIDE.md`. Unit, lesson, step and card ids are permanent. A change reaches installed phones only when `version` in `course.json` goes up.

- **How your mind fools you** (`blind`): The planes that didn't come back; Why the contractor is always late; Why the “was $200” tag works; The rule almost nobody finds; The movie you should have walked out of; Why losing $100 hurts more than winning it feels good; Shark or ladder?; How sure is 90% sure?; A good choice that went wrong; Should you buy this house today?
- **Is it really true?** (`evidence`): The test says you're sick. Are you?; Does ice cream cause drowning?; How we found out what works; Why the coach who shouts thinks it works; The biggest poll ever, and it was wrong; The green pill that cured headaches; “Bacon raises your risk by 18%”; The powder that melts fat
- **How your mind works** (`mind`): Why cramming feels good and fails; You remember it clearly. Did it happen?; The gorilla nobody saw; Why your hand keeps finding your phone; Why one dog bite lasts ten years; One text message, two weekends; Why paying kids to draw backfired; Why horoscopes fit everyone; Why January fails
- **How people affect each other** (`people`): Would you say the wrong line?; How far would you turn the dial?; Fifty people walked past; The driver who cut you off; How to make friends hate each other; The mint on the bill; Two sisters and one orange; The argument you can't win with facts; First day at a new job
- **How systems behave** (`systems`): Turned down, and still rising; The hotel shower; The rumor that made itself true; The great toilet paper mystery; The sea that ran out of fish; Paid by the rat tail; The highway that got wider; Two crowds, one difference; The second cook who changed nothing; The plane that ran out of gas; Why the emergency room is full

## Small games

Six lessons hold a small game of their own (`pages/`): find my rule, how sure are you, feel a switch, the hotel shower, four boats and one sea, build a crowd. `python3 test/play_big_picture_pages.py [folder]` plays each one by touch and saves pictures of it. Hidden buttons need the `[hidden]` line at the top of each page, because `engram.css` gives buttons a display of their own.

## Maps

Coastlines and borders come from Natural Earth (public domain, no credit required).

## Facts that are easy to get wrong

- Asch: about 1 wrong answer in 3, three people in four at least once, nearly gone with one ally.
- Milgram: 26 of 40 in the best-known version, but many versions were lower, and some people suspected a trick.
- Kitty Genovese: the "38 witnesses" of 1964 were a newspaper's exaggeration. In 219 filmed street fights, someone helped in about 9 of 10.
- Gimli Glider, 1983: liters were turned into pounds instead of kilograms, so the plane had less than half its fuel.
- Hanoi, 1902: one cent per rat tail.
