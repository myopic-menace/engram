#!/usr/bin/env python3
"""Builds course-src/mathematics (ev.mathematics2) from the lesson sources in this folder.

   python3 tools/mathcourse/build.py            write course-src/mathematics
   python3 tools/mathcourse/build.py --check    build to a temporary folder and compare; exits 1 if they differ

The lessons are written in u1.py, u2.py, … with the helpers in kit.py (number lines, fraction bars, pie slices,
grids, working lined up on its equals signs, raised exponents, a balance, graph axes). Edit those and rebuild.
If you fix something straight in the JSON, make the same fix here, or --check will show the two have drifted apart.
After building: node assets/web/js/validate.js course-src/mathematics, then tools/frames/shoot.py and
test/play_course.py (see ENGRAM-COURSE-GUIDE.md, section 8), and read tools/mathcourse/dump.py's answer key line
by line. Step, lesson, unit and card ids are permanent."""
import filecmp, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from kit import Course  # noqa: E402
import u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14  # noqa: E402

HEAD = {
    "format": 1,
    "id": "ev.mathematics2",
    "version": "1.0.0",
    "title": "Mathematics",
    "subtitle": "From everyday numbers to calculus, chance and proof",
    "description": "Each lesson works out one real question with moving pictures. No earlier math needed, and every sum can be done in your head.\n\n"
                   "**Where it ends up:** from a tip and a sale tag to how fast something is changing and how sure you can be. The whole path runs from everyday numbers through algebra, graphs, calculus, chance and proof.\n\n"
                   "**So far:** six units, on negative numbers and fractions, percents and ratios, powers, algebra, straight lines, and curves. Triangles and waves come next.",
    "author": "Claude",
    "icon": "📐",
    "accent": "#BFD2FF",
    "suggestedFolder": "Fundamentals",
    "tags": ["mathematics"],
    "subject": "Mathematics",
    "sequential": False,
    "draft": True,
}


def build(out):
    if os.path.isdir(out): shutil.rmtree(out)
    c = Course(out)
    for u in (u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14): u.build(c)
    c.write(HEAD)
    return c


def same(a, b):
    d = filecmp.dircmp(a, b)
    bad = d.left_only + d.right_only + d.diff_files + d.funny_files
    for sub in d.common_dirs: bad += [sub + "/" + x for x in same(os.path.join(a, sub), os.path.join(b, sub))]
    return bad


if __name__ == "__main__":
    target = os.path.join(ROOT, "course-src", "mathematics")
    if "--check" in sys.argv:
        tmp = tempfile.mkdtemp(prefix="mathcourse-")
        try:
            build(os.path.join(tmp, "mathematics"))
            bad = same(os.path.join(tmp, "mathematics"), target)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        print("course-src/mathematics matches its sources" if not bad else "differs from its sources: " + ", ".join(sorted(bad)))
        sys.exit(1 if bad else 0)
    c = build(target)
    print("%d units, %d lessons, %d cards" % (len(c.units), len(c.lessons), len(c.cards)))
    for k, v in c.lessons.items(): print("  %-16s %2d steps, %d closing questions, %d review items" % (k, v["steps"], v["pool"], v["review"]))
