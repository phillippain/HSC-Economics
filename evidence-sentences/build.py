#!/usr/bin/env python3
"""Build evidence-sentences/index.html from template.html and data/items.json.

    python3 evidence-sentences/build.py           # write index.html
    python3 evidence-sentences/build.py --check   # change nothing; fail if index.html is out of date

The rounds, the fix-it sentences and the models are in data/items.json (edit there, then run this).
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
rounds, fixes = [], []
for r in items["rounds"]:
    w = f'round {r["id"]}'
    if r["sec"] not in topic["secs"]:
        problems.append(f'{w}: unknown section {r["sec"]}')
    if [m[0] for m in r["model"]] != ["C", "F", "W", "S"]:
        problems.append(f"{w}: the model needs four parts in the order C, F, W, S")
    if sum(1 for f in r["figures"] if f.get("ok")) != 1:
        problems.append(f"{w}: exactly one figure must have ok true")
    figs = figures(r["figures"], w)
    for out, f in zip(figs, r["figures"]):
        out["ok"] = bool(f.get("ok"))
        out["why"] = f["why"]
    rounds.append({"id": r["id"], "sec": r["sec"], "top": WT.top_of(r), "q": question(r["q"], w), "point": r["point"], "figures": figs, "weak": r["weak"], "model": r["model"]})
for f in items["fixes"]:
    w = f'fix-it {f["id"]}'
    if f["answer"] not in "ABCDE" or len(f["answer"]) != 1:
        problems.append(f"{w}: answer must be one of A, B, C, D, E")
    figures([dict(e, t=f["fix"]) for e in f["evidence"]], w)
    fixes.append(dict({k: f[k] for k in ("id", "point", "sentence", "answer", "why", "fix")}, top=f.get("top", "T2")))
if problems:
    print("evidence-sentences: NOT built. Fix these in data/items.json:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

topics = WT.topics_for(rounds)
data = {"asAt": items["asAt"], "secs": topic["secs"], "topics": topics, "defaultTopic": WT.default_for(topics), "rounds": rounds, "fixes": fixes}
WT.fw25(data, [rounds, fixes])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__ASAT__", items["asAt"])
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("evidence-sentences/index.html is up to date" if ok else "evidence-sentences/index.html is OUT OF DATE: run evidence-sentences/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(rounds)} rounds, {len(fixes)} fix-it sentences, {sum(len(r['figures']) for r in rounds) + sum(len(f['evidence']) for f in items['fixes'])} figures checked against the Evidence Finder.")
