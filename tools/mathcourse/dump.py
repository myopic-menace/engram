#!/usr/bin/env python3
"""Prints every question of the Mathematics course with its answer key, one line each, for proofreading.

   python3 tools/mathcourse/dump.py [unit-id ...]

P marks a closing ("pool") question, ~ one that stays out of review. Reads course-src/mathematics."""
import json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "course-src", "mathematics")
m = json.load(open(os.path.join(ROOT, "course.json"), encoding="utf-8"))
want = sys.argv[1:]


def clean(s):
    return re.sub(r"\$\\d?frac\{([^}]*)\}\{([^}]*)\}\$", r"\1/\2", str(s)).replace("**", "").replace("\\$", "$")


for u in m["units"]:
    if want and u["id"] not in want: continue
    for l in u["lessons"]:
        print("\n##", l["id"], "|", l["title"])
        for s in json.load(open(os.path.join(ROOT, l["src"]), encoding="utf-8"))["steps"]:
            t = s["type"]
            if t == "scene": continue
            tag = ("P " if s.get("pool") else "  ") + ("" if s.get("review") is not False else "~")
            pic = " [pic]" if s.get("pic") else " [ref]" if s.get("ref") else ""
            if t == "choice": print(tag, s["id"], "[C]" + pic, clean(s["prompt"]), "=>", " | ".join(("✓" if i == s["answer"] else "") + clean(o) for i, o in enumerate(s["options"])), "//", clean(s["explain"]))
            elif t == "truefalse": print(tag, s["id"], "[TF]", clean(s["prompt"]), "=>", s["answer"], "//", clean(s["explain"]))
            elif t == "input": print(tag, s["id"], "[IN]" + pic, clean(s["prompt"]), "=>", s["answer"], s.get("vars", ""), "//", clean(s["explain"]), "| mistakes:", [x["answer"] for x in s.get("mistakes", [])])
            elif t == "cloze": print(tag, s["id"], "[CZ]", clean(s["text"]), "+", s["distractors"])
            elif t == "order": print(tag, s["id"], "[OR]", clean(s["prompt"]), "=>", " > ".join(clean(i) for i in s["items"]))
            elif t == "match": print(tag, s["id"], "[MA]", clean(s["prompt"]), "=>", s["pairs"])
            elif t == "graph": print(tag, s["id"], "[GR]", clean(s["md"]), "=> goal:", json.dumps(s.get("goal"), ensure_ascii=False), "| sliders:", [(p["name"], p["min"], p["max"], p.get("value")) for p in s.get("params", [])], "//", clean(s.get("explain", "")))
