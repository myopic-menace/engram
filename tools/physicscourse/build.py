#!/usr/bin/env python3
"""Builds course-src/physics (ev.physics) from the lesson sources in this folder.

   python3 tools/physicscourse/build.py            write course-src/physics
   python3 tools/physicscourse/build.py --check    build to a temporary folder and compare; exits 1 if they differ

The lessons are in p01.py, p02.py, … written with phys.py (cars, crates, force arrows, circuits, springs), which adds to
the Mathematics kit in tools/mathcourse/kit.py. Edit those and rebuild; never edit the JSON by hand.
Then: node assets/web/js/validate.js course-src/physics, tools/frames/shoot.py and test/play_course.py (guide, section 8).
Unit, lesson, step and card ids are permanent. A change reaches phones only when "version" goes up."""
import glob, importlib, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(1, os.path.join(ROOT, "tools", "mathcourse"))
from phys import Course  # noqa: E402
from meta import HEAD  # noqa: E402
UNITS = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(HERE, "p[0-9][0-9].py")))


def build(out):
    if os.path.isdir(out): shutil.rmtree(out)
    c = Course(out)
    for u in UNITS: importlib.import_module(u).build(c)
    c.write(HEAD)
    return c


def files(d): return {os.path.relpath(os.path.join(r, f), d): open(os.path.join(r, f), "rb").read() for r, _, fs in os.walk(d) for f in fs}


if __name__ == "__main__":
    target = os.path.join(ROOT, "course-src", "physics")
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as t:
            build(t + "/physics"); a, b = files(t + "/physics"), files(target)
        bad = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        print("course-src/physics matches its sources" if not bad else "differs from its sources: " + ", ".join(bad)); sys.exit(1 if bad else 0)
    c = build(target)
    print("%d units, %d lessons, %d cards" % (len(c.units), len(c.lessons), len(c.cards)))
