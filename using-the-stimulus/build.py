#!/usr/bin/env python3
"""Build using-the-stimulus/index.html from template.html and the files in data/.

    python3 using-the-stimulus/build.py           # write index.html
    python3 using-the-stimulus/build.py --check   # change nothing; fail if index.html is out of date

The stimulus sets, the rounds, the "spot the problem" sentences and the models are in data/
(items.json for Topic 2, topic1.json, topic3.json and topic4.json for the others). This script:
  - reads each question's wording and marks from the Question Finder, so they are never retyped;
  - checks every table row and chart bar against its Evidence Finder record (the "has" text must
    still be in the record);
  - checks that every extract is still word for word in its source: an Evidence Finder record's
    lede or summary, or a story lead or edition summary in The Economy This Week;
  - inlines the shared fonts.
It stops with a message if anything no longer matches.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
QF = REPO / "hsc-question-finder-site" / "index.html"
EV = REPO / "evidence-finder" / "data" / "evidence.json"
ETW = REPO / "economy-this-week" / "editions.json"
FONTS = REPO / "evidence-finder" / "build" / "fonts.css"

sys.path.insert(0, str(REPO / "build"))
import writing_topics as WT   # noqa: E402

items = WT.load_items(HERE)
s = QF.read_text(encoding="utf8")
i = s.index("const DATA =")
bank = {(q["s"], q["y"], q["l"]): q for q in json.JSONDecoder().raw_decode(s[s.index("{", i):])[0]["items"]}
evidence = {e["id"]: e for e in json.loads(EV.read_text(encoding="utf8"))}
editions = {e["date"]: e for e in json.loads(ETW.read_text(encoding="utf8"))["editions"]}
secs = WT.all_secs()
problems = []
norm = lambda t: re.sub(r"\s+", " ", t).strip()
LABEL = {"table": "Table", "chart": "Figure", "extract": "Extract"}
checked = 0


def has(ev, texts, where):
    global checked
    rec = evidence.get(ev)
    if not rec:
        problems.append(f'{where}: no Evidence Finder record "{ev}"')
        return
    text = " ".join([rec.get("title", ""), rec.get("lede", "")] + [f'{g["label"]} {g["value"]}' for g in rec.get("figures", [])])
    for h in texts:
        checked += 1
        if h not in text:
            problems.append(f'{where}: "{h}" is no longer in Evidence Finder record {ev}')


sets = {}
for st in items["sets"]:
    w = f'set {st["id"]}'
    if st["sec"] not in secs:
        problems.append(f'{w}: unknown section {st["sec"]}')
    out, n = [], {}
    for it in st["items"]:
        k = it["kind"]
        n[k] = n.get(k, 0) + 1
        o = {"kind": k, "label": f"{LABEL[k]} {n[k]}" if k != "extract" else ("Extract" if n[k] == 1 else f"Extract {n[k]}"), "title": it["title"], "src": it["src"]}
        if k == "table":
            for r in it["rows"]:
                if len(r["c"]) != len(it["cols"]):
                    problems.append(f'{w}, {it["title"]}: a row has {len(r["c"])} cells for {len(it["cols"])} columns')
                has(r["ev"], r["has"], f'{w}, table row "{r["c"][0]}"')
            o.update(cols=it["cols"], rows=[r["c"] for r in it["rows"]])
        elif k == "chart":
            for b in it["bars"]:
                has(b["ev"], b["has"], f'{w}, chart bar "{b["l"]}"')
            o.update(bars=[{"l": b["l"], "v": b["v"], "t": b["t"]} for b in it["bars"]])
        elif k == "extract":
            f = it["from"]
            if "ev" in f:
                rec = evidence.get(f["ev"])
                src = norm(rec.get("lede", "") + " " + rec.get("summary", "")) if rec else ""
                name = f'Evidence Finder record {f["ev"]}'
            else:
                ed = editions.get(f["etw"])
                story = next((x for x in ed["stories"] if x["n"] == f.get("n")), None) if ed else None
                src = norm(story["lead"] if story else (ed["summary"] + " " + ed.get("big", "") if ed and "n" not in f else ""))
                name = f'The Economy This Week, {f["etw"]}' + (f', story {f["n"]}' if "n" in f else "")
            checked += 1
            if norm(it["text"]) not in src:
                problems.append(f'{w}: the extract is no longer word for word in {name}')
            o.update(text=it["text"])
        else:
            problems.append(f'{w}: unknown kind {k}')
        out.append(o)
    sets[st["id"]] = {"sec": st["sec"], "top": WT.top_of(st), "items": out}

rounds = []
for r in items["rounds"]:
    w = f'round {r["id"]}'
    st = sets.get(r["set"])
    q = bank.get((r["q"]["s"], r["q"]["y"], r["q"]["l"]))
    if not st:
        problems.append(f'{w}: no set "{r["set"]}"')
        continue
    if not q:
        problems.append(f'{w}: no {r["q"]["y"]} Section {r["q"]["s"]} {r["q"]["l"]} in the Question Finder')
        continue
    if len(r["pick"]) != len(st["items"]) or sum(1 for p in r["pick"] if p["ok"]) != 1:
        problems.append(f'{w}: pick needs one entry for each stimulus item, and exactly one with ok true')
    if [m[0] for m in r["model"]][:1] != ["C"] or {m[0] for m in r["model"]} != set("CRFSB"):
        problems.append(f"{w}: the model must start with the claim (C) and use all of C, R, F, S and B")
    rounds.append({"id": r["id"], "set": r["set"], "sec": st["sec"], "top": st["top"], "q": {"s": q["s"], "y": q["y"], "l": q["l"], "m": q["m"], "t": q["t"]},
                   "point": r["point"], "figures": [{"t": f'{it["label"]}: {it["title"]}', "ok": p["ok"], "why": p["why"]} for it, p in zip(st["items"], r["pick"])],
                   "weak": r["weak"], "model": r["model"]})
fixes = []
for f in items["fixes"]:
    w = f'sentence {f["id"]}'
    st = sets.get(f["set"])
    if not st:
        problems.append(f'{w}: no set "{f["set"]}"')
        continue
    if f["answer"] not in "ABCD":
        problems.append(f"{w}: answer must be one of A, B, C, D")
    fixes.append({"id": f["id"], "set": f["set"], "top": st["top"], "point": f["point"], "sentence": f["sentence"], "answer": f["answer"], "why": f["why"], "fix": f["fix"]})
ids = [x["id"] for x in rounds + fixes]
if len(ids) != len(set(ids)):
    problems.append("two rounds or sentences share an id")
if problems:
    print("using-the-stimulus: NOT built. Fix these in data/:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

order = {t["id"]: n for n, t in enumerate(WT.TOPICS)}
rounds.sort(key=lambda r: order[r["top"]])
fixes.sort(key=lambda f: order[f["top"]])
topics = WT.topics_for(rounds)
data = {"asAt": items["asAt"], "secs": secs, "topics": topics, "defaultTopic": WT.default_for(topics), "sets": sets, "rounds": rounds, "fixes": fixes}
WT.fw25(data, [rounds, fixes])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__ASAT__", items["asAt"])
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("using-the-stimulus/index.html is up to date" if ok else "using-the-stimulus/index.html is OUT OF DATE: run using-the-stimulus/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(sets)} stimulus sets, {len(rounds)} rounds, {len(fixes)} sentences to check, {checked} figures and extracts checked against the class resources.")
