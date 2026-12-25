#!/usr/bin/env python3
"""Build be-the-marker/index.html from template.html and data/items.json.

    python3 be-the-marker/build.py           # write index.html
    python3 be-the-marker/build.py --check   # change nothing; fail if index.html is out of date

The marking stops and suggested judgements are in data/items.json (edit there, then run this).
The sample responses themselves are not stored in the tool or the repository: students open them
from the class Drive. This script reads each question's wording, marks and NESA marking criteria
from the Question Finder and inlines the shared fonts.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
QF = REPO / "hsc-question-finder-site" / "index.html"
FONTS = REPO / "evidence-finder" / "build" / "fonts.css"

REPO_BUILD = REPO / "build"
sys.path.insert(0, str(REPO_BUILD))
import writing_topics as WT   # noqa: E402

items = WT.load_items(HERE)
s = QF.read_text(encoding="utf8")
i = s.index("const DATA =")
qf = json.JSONDecoder().raw_decode(s[s.index("{", i):])[0]
bank = {(q["s"], q["y"], q["l"]): q for q in qf["items"]}
problems, sets = [], []
for st in items["sets"]:
    w = f'set {st["id"]}'
    if "q" in st:      # a past HSC question: wording, marks and NESA criteria come from the Question Finder
        ref = st["q"]
        q = bank.get((ref["s"], ref["y"], ref["l"]))
        crit = qf["crit"].get(f'{ref["y"]}|{ref["l"]}')
        if not q:
            problems.append(f'{w}: no {ref["y"]} Section {ref["s"]} {ref["l"]} in the Question Finder')
            continue
        if not crit:
            problems.append(f'{w}: no marking criteria for {ref["y"]} {ref["l"]} in the Question Finder')
            continue
        question = {"ref": f'{q["y"]} HSC, Section {q["s"]}, {q["l"].replace("Q", "Question ")} ({q["m"]} marks)', "t": q["t"], "crit": crit["c"]}
    else:              # a class task: the set gives its own wording, and no NESA criteria are shown
        question = {"ref": st["task"]["ref"], "t": st["task"]["text"], "crit": []}
    if not st["source"]["link"].startswith("https://drive.google.com/"):
        problems.append(f"{w}: the source link should be a Google Drive link (samples stay on the class Drive)")
    for t in st["stops"]:
        v = f'{w}, stop {t["id"]}'
        if len(t["grid"]) != 5 or any(g not in (0, 1, 2) for g in t["grid"]):
            problems.append(f"{v}: grid needs five numbers, each 0, 1 or 2")
        if len(t["why"]) != 5:
            problems.append(f"{v}: why needs five reasons")
        if t["level"] not in (1, 2, 3):
            problems.append(f"{v}: level must be 1, 2 or 3")
        if "To strengthen your response, you could" not in t["comment"]:
            problems.append(f'{v}: the comment should turn with "To strengthen your response, you could"')
        if len(t["opens"].split()) > 10:
            problems.append(f"{v}: opens should be ten words or fewer (it is a pointer, not a quotation)")
    sets.append({"id": st["id"], "sec": st["sec"], "top": WT.top_of(st), "q": question, "source": st["source"], "stops": st["stops"]})
ids = [t["id"] for x in sets for t in x["stops"]]
if len(ids) != len(set(ids)):
    problems.append("two stops share an id: ids must be unique across all sets")
if problems:
    print("be-the-marker: NOT built. Fix these in data/items.json:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

topics = WT.topics_for(sets)
data = {"asAt": items["asAt"], "topics": topics, "defaultTopic": WT.default_for(topics), "sets": sets}
WT.fw25(data, [sets])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__ASAT__", items["asAt"])
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("be-the-marker/index.html is up to date" if ok else "be-the-marker/index.html is OUT OF DATE: run be-the-marker/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(sets)} set, {sum(len(x['stops']) for x in sets)} paragraphs to mark.")
