#!/usr/bin/env python3
"""Build directive-verb-trainer/index.html from template.html and data/items.json.

    python3 directive-verb-trainer/build.py           # write index.html
    python3 directive-verb-trainer/build.py --check   # change nothing; fail if index.html is out of date

The verbs, the practice questions and the model answers are in data/items.json (edit there, then run this).
This script:
  - lists real past Section II questions on the same dot points for each verb, and counts how
    often each verb opens a Section II part, both read from the Question Finder;
  - checks every figure against its Evidence Finder record (the "has" text must still be in the
    record), and stops with a message if a figure has been edited or removed;
  - inlines the shared fonts.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
QF = REPO / "hsc-question-finder-site" / "index.html"
EV = REPO / "evidence-finder" / "data" / "evidence.json"
FONTS = REPO / "evidence-finder" / "build" / "fonts.css"

sys.path.insert(0, str(REPO / "build"))
import writing_topics as WT   # noqa: E402

items = WT.load_items(HERE)

s = QF.read_text(encoding="utf8")
i = s.index("const DATA =")
bank = {(q["s"], q["y"], q["l"]): q for q in json.JSONDecoder().raw_decode(s[s.index("{", i):])[0]["items"]}
evidence = {e["id"]: e for e in json.loads(EV.read_text(encoding="utf8"))}
problems = []


def question(ref, where):
    q = bank.get((ref["s"], ref["y"], ref["l"]))
    if not q:
        problems.append(f'{where}: no {ref["y"]} Section {ref["s"]} {ref["l"]} in the Question Finder')
        return dict(ref, t="", m=0)
    return {"s": q["s"], "y": q["y"], "l": q["l"], "m": q["m"], "t": q["t"]}


def figures(lst, where):
    out = []
    for f in lst:
        rec = evidence.get(f["ev"])
        if not rec:
            problems.append(f'{where}: no Evidence Finder record "{f["ev"]}"')
        else:
            text = " ".join([rec.get("title", ""), rec.get("lede", "")] + [f'{g["label"]} {g["value"]}' for g in rec.get("figures", [])])
            for h in f.get("has", []):
                if h not in text:
                    problems.append(f'{where}: "{h}" is no longer in Evidence Finder record {f["ev"]}; check the figure "{f["t"]}"')
        out.append({"t": f["t"], "ev": f["ev"]})
    return out


import re
from collections import Counter

topic = {"secs": WT.all_secs()}
ORDER = ["outline", "explain", "analyse", "assess"]
SAME = {"assess": ("assess", "evaluate")}
sec2 = [q for q in bank.values() if q["s"] == "II"]


def first_word(t):
    m = re.match(r"\W*([A-Za-z]+)", t)
    return m.group(1).lower() if m else ""


sets = []
for st in items["sets"]:
    w = f'set {st["id"]}'
    if st["sec"] not in topic["secs"]:
        problems.append(f'{w}: unknown section {st["sec"]}')
    figures([dict(e, t=st["title"]) for e in st["evidence"]], w)
    v = {}
    for k in ORDER:
        it = st[k]
        if first_word(it["q"]) != k:
            problems.append(f'{w}: the {k} question should begin with "{k.capitalize()}"')
        words = SAME.get(k, (k,))
        past = sorted((q for q in sec2 if first_word(q["t"]) in words and set(q["c"]) & set(st["codes"])), key=lambda q: (-q["y"], q["l"]))[:3]
        v[k] = {"marks": it["marks"], "q": it["q"], "model": it["model"], "past": [{"y": q["y"], "l": q["l"], "m": q["m"], "t": q["t"]} for q in past]}
    sets.append({"id": st["id"], "sec": st["sec"], "top": WT.top_of(st), "title": st["title"], "v": v})
for k in ORDER:
    if len(items["verbs"][k]["checks"]) != 4:
        problems.append(f"verb {k}: checks needs four items")
if problems:
    print("directive-verb-trainer: NOT built. Fix these in data/items.json:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

stats = []
for name, words in [("Outline", ("outline",)), ("Explain", ("explain",)), ("Analyse", ("analyse",)), ("Assess or evaluate", ("assess", "evaluate")),
                    ("Discuss", ("discuss",)), ("Describe", ("describe",)), ("Distinguish", ("distinguish",)), ("Define", ("define",)), ("Calculate", ("calculate",))]:
    marks = [q["m"] for q in sec2 if first_word(q["t"]) in words]
    if marks:
        stats.append({"name": name, "n": len(marks), "lo": min(marks), "hi": max(marks), "mode": Counter(marks).most_common(1)[0][0]})
years = sorted({q["y"] for q in sec2})

topics = WT.topics_for(sets)
data = {"asAt": items["asAt"], "secs": topic["secs"], "topics": topics, "defaultTopic": WT.default_for(topics), "wpm": items["wordsPerMark"], "order": ORDER, "verbs": {k: items["verbs"][k] for k in ORDER},
        "sets": sets, "stats": stats, "total": len(sec2), "years": f"{years[0]} to {years[-1]}"}
WT.fw25(data, [sets])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__ASAT__", items["asAt"])
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("directive-verb-trainer/index.html is up to date" if ok else "directive-verb-trainer/index.html is OUT OF DATE: run directive-verb-trainer/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(sets)} content sets, {len(sets) * 4} questions, {sum(len(x['past']) for s in sets for x in s['v'].values())} past questions listed; stats: " + ", ".join(f"{s['name']} {s['n']}" for s in stats))
