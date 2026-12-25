#!/usr/bin/env python3
"""Build chain-to-prose/index.html from template.html, data/items.json and the Chain Builder's chains.

    python3 chain-to-prose/build.py           # write index.html
    python3 chain-to-prose/build.py --check   # change nothing; fail if index.html is out of date

A round in data/items.json names a chain and one strand of it. This script reads the links
(what changes, which way, and why) from chain-builder/data/chains.json, so the chains are held in
one place, and reads each question's wording and marks from the Question Finder. It stops if a
round's model no longer has one sentence for each link, which is what happens when a chain is
edited in the Chain Builder. Rebuild this tool after editing chains.json.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
QF = REPO / "hsc-question-finder-site" / "index.html"
CHAINS = REPO / "chain-builder" / "data" / "chains.json"
FONTS = REPO / "evidence-finder" / "build" / "fonts.css"

sys.path.insert(0, str(REPO / "build"))
import writing_topics as WT   # noqa: E402

items = WT.load_items(HERE)
s = QF.read_text(encoding="utf8")
i = s.index("const DATA =")
bank = {(q["s"], q["y"], q["l"]): q for q in json.JSONDecoder().raw_decode(s[s.index("{", i):])[0]["items"]}
chains = {c["id"]: c for c in json.loads(CHAINS.read_text(encoding="utf8"))["chains"]}
topic = {"secs": WT.all_secs()}
problems, rounds = [], []
for r in items["rounds"]:
    w = f'round {r["id"]}'
    if "own" in r:     # a chain written for this tool, where the Chain Builder has none: {"title", "trigger", "links": [{"v", "d", "why"}]}
        c = {"id": "", "title": r["own"]["title"], "trigger": r["own"]["trigger"]}
        links, title = r["own"]["links"], r["own"]["title"]
        if any(set(l) != {"v", "d", "why"} or l["d"] not in (1, -1) for l in links):
            problems.append(f'{w}: each link of its own chain needs v, d (1 or -1) and why')
    else:
        c = chains.get(r["chain"])
        if not c:
            problems.append(f'{w}: no chain "{r["chain"]}" in the Chain Builder')
            continue
        strand = next((x for x in c["strands"] if x["name"] == r["strand"]), None)
        if not strand:
            problems.append(f'{w}: chain {r["chain"]} has no strand called "{r["strand"]}" (it has: {", ".join(x["name"] for x in c["strands"])})')
            continue
        links = [{"v": l["v"], "d": l["d"], "why": l["why"]} for l in c.get("stem", []) + strand["links"]]
        title = f'{c["title"]}: {strand["name"][0].lower() + strand["name"][1:]}'
    if len(r["model"]) != len(links) + 1:
        problems.append(f'{w}: the chain now has {len(links)} links, so the model needs {len(links) + 1} sentences (the trigger, then one for each link); it has {len(r["model"])}')
    if len(r["keys"]) != len(links) or any(not k for k in r["keys"]):
        problems.append(f"{w}: keys needs one list of words for each of the {len(links)} links")
    if not 0 <= r["gap"] < len(links):
        problems.append(f"{w}: gap must be between 0 and {len(links) - 1}")
    if r["sec"] not in topic["secs"]:
        problems.append(f'{w}: unknown section {r["sec"]}')
    q = bank.get((r["q"]["s"], r["q"]["y"], r["q"]["l"]))
    if not q:
        problems.append(f'{w}: no {r["q"]["y"]} Section {r["q"]["s"]} {r["q"]["l"]} in the Question Finder')
        continue
    rounds.append({"id": r["id"], "sec": r["sec"], "top": WT.top_of(r), "chain": c["id"], "title": title,
                   "trigger": c["trigger"], "q": {"s": q["s"], "y": q["y"], "l": q["l"], "m": q["m"], "t": q["t"]}, "end": r["end"],
                   "links": links, "model": r["model"], "keys": [[k.lower() for k in ks] for ks in r["keys"]], "gap": r["gap"]})
if problems:
    print("chain-to-prose: NOT built. Fix these in data/items.json:\n  - " + "\n  - ".join(problems))
    sys.exit(1)

topics = WT.topics_for(rounds)
data = {"secs": topic["secs"], "topics": topics, "defaultTopic": WT.default_for(topics), "rounds": rounds}
WT.fw25(data, [rounds])
html = (HERE / "template.html").read_text(encoding="utf8")
html = html.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == html
    print("chain-to-prose/index.html is up to date" if ok else "chain-to-prose/index.html is OUT OF DATE: run chain-to-prose/build.py")
    sys.exit(0 if ok else 1)
target.write_text(html, encoding="utf8")
print(f"Wrote {target} ({len(html)//1024} KB): {len(rounds)} chains ({sum(1 for r in rounds if not r['chain'])} written for this tool, the rest read from the Chain Builder), {sum(len(r['links']) for r in rounds)} links.")
