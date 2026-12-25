#!/usr/bin/env python3
"""Build paragraph-upgrader/index.html from template.html and data/items.json.

    python3 paragraph-upgrader/build.py           # write index.html
    python3 paragraph-upgrader/build.py --check   # change nothing; fail if index.html is out of date

The rounds and the paragraphs at each level are in data/items.json (edit there, then run this).
This script:
  - reads each question's wording and marks from the Question Finder, so they are never retyped;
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


topic = {"secs": WT.all_secs()}
MOVES = set("PXDEL")
rounds = []
for r in items["rounds"]:
    w = f'round {r["id"]}'
    if r["sec"] not in topic["secs"]:
        problems.append(f'{w}: unknown section {r["sec"]}')
    for lv in ("l2", "l3"):
        for part in r[lv]:
            if len(part) != 2 or part[0].rstrip("+") not in MOVES:
                problems.append(f'{w}: {lv} has a part that is not [move, text] with a move of P, X, D, E or L: {part[:1]}')
        if r[lv][0][0][0] != "P" or r[lv][-1][0][0] not in "EL":
            problems.append(f"{w}: {lv} should start with the point (P)")
    if r["l3"][-1][0][0] != "L":
        problems.append(f"{w}: l3 should end with link and judge (L)")
    if bool(r.get("dia")) != any(p[0][0] == "D" for p in r["l3"]):
        problems.append(f"{w}: give dia when l3 has a diagram part (D), and only then")
    rounds.append({"id": r["id"], "sec": r["sec"], "top": WT.top_of(r), "q": question(r["q"], w), "terms": r["terms"], "chain": r["chain"], "dia": r.get("dia", ""),
                   "evidence": figures(r["evidence"], w), "l1": r["l1"], "l2": r["l2"], "l3": r["l3"]})
if problems:
    print("paragraph-upgrader: NOT built. Fix these in data/items.json:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

topics = WT.topics_for(rounds)
data = {"asAt": items["asAt"], "secs": topic["secs"], "topics": topics, "defaultTopic": WT.default_for(topics), "rounds": rounds}
WT.fw25(data, [rounds])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__ASAT__", items["asAt"])
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("paragraph-upgrader/index.html is up to date" if ok else "paragraph-upgrader/index.html is OUT OF DATE: run paragraph-upgrader/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(rounds)} rounds, {sum(len(r['evidence']) for r in rounds)} figures checked against the Evidence Finder.")
