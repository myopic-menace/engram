#!/usr/bin/env python3
"""Builds the hands-on courses from the lesson sources in this folder.

   python3 tools/skillscourse/build.py [home|outdoors]     write course-src/home-repair and course-src/outdoors
   python3 tools/skillscourse/build.py --check             compare with what is committed; exits 1 if they differ

home1.py … are the units of Home repair, out1.py … the units of Outdoors, wording_*.py answer wordings, replies/*.txt what a wrong choice gets to hear, kit.py the helpers, heads.py the course texts.
Afterwards: node assets/web/js/validate.js course-src/<course>, tools/frames/shoot.py, test/play_course.py
(ENGRAM-COURSE-GUIDE.md, section 8). Unit, lesson, step and card ids are permanent. A change reaches installed
phones only when the version in heads.py goes up."""
import filecmp, glob, importlib, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
from kit import Course  # noqa: E402
from heads import HEADS  # noqa: E402


def replies(folder):
    """replies/<course>.txt: what each wrong choice gets to hear. "# lesson", then "question | first wrong choice | second"."""
    r, lesson = {}, None
    for x in open(os.path.join(HERE, "replies", folder + ".txt"), encoding="utf-8"):
        if x.startswith("#"): lesson = r.setdefault(x[1:].strip(), {})
        elif x.strip(): k, *both = [y.strip() for y in x.split("|")]; assert k not in lesson, x; lesson[k] = both
    return r


def build(name, out):
    folder, prefix, head = HEADS[name]
    if os.path.isdir(out): shutil.rmtree(out)
    words = importlib.import_module("wording_" + prefix).W if os.path.exists(os.path.join(HERE, "wording_" + prefix + ".py")) else {}
    said = replies(folder); c = Course(out, words, said)
    for n in range(1, len(glob.glob(os.path.join(HERE, prefix + "[0-9].py"))) + 1): importlib.import_module(prefix + str(n)).build(c)
    unused = [l + "/" + q for l in words for q in words[l] if (l, q) not in c.used]
    assert not unused, "wording for unknown questions: " + ", ".join(unused)
    unused = [l + "/" + q for l in said for q in said[l] if (l, q, "reply") not in c.used]
    assert not unused, "replies for unknown questions: " + ", ".join(unused)
    c.write(head)
    return c


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if a in HEADS] or [n for n in HEADS if glob.glob(os.path.join(HERE, HEADS[n][1] + "1.py"))]
    bad = 0
    for name in names:
        dest = os.path.join(ROOT, "course-src", HEADS[name][0])
        if "--check" in sys.argv:
            tmp = tempfile.mkdtemp(); build(name, tmp + "/c")
            d = filecmp.dircmp(tmp + "/c", dest); e = filecmp.dircmp(tmp + "/c/lessons", dest + "/lessons")
            diff = [x for y in (d, e) for x in y.left_only + y.right_only + y.diff_files]; shutil.rmtree(tmp)
            print(name, "matches its sources" if not diff else "differs: " + ", ".join(diff)); bad += bool(diff)
        else:
            c = build(name, dest); print("%s: %d units, %d lessons, %d cards" % (name, len(c.units), len(c.info), len(c.cards)))
    sys.exit(1 if bad else 0)
