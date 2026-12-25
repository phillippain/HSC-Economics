#!/usr/bin/env python3
"""Build trade-then-now/index.html (and review.html) from template.html and data/trade.json.

    python3 trade-then-now/build.py           # write index.html and review.html
    python3 trade-then-now/build.py --check   # change nothing; fail if index.html is out of date

Past HSC questions come from the Question Finder, so rebuild after it changes.
"""
import json, sys, html as H
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent
data = json.loads((HERE / "data" / "trade.json").read_text(encoding="utf8"))
for s in data["snaps"]:
    for k in "xmp":
        v = [r[1] for r in s[k]]; assert len(v) == 5 and v == sorted(v, reverse=True), (s["y"], k)
        assert sum(v) < (s["mt"] if k == "m" else s["xt"]), (s["y"], k)
for c in data["causes"]: assert len(c["w"]) == 3
src = (REPO / "hsc-question-finder-site" / "index.html").read_text(encoding="utf8"); i = src.index("const DATA = ") + 13
qf, _ = json.JSONDecoder().raw_decode(src[i:])
keep = lambda it: it["y"] >= 2010 and any(c.startswith("2A") for c in it["c"])
data["hsc"] = [{"y": it["y"], "s": it["s"], "l": it["l"], "m": it["m"], "t": it["t"]} for it in sorted(qf["items"], key=lambda it: (-it["y"], it["q"], it["l"])) if it["s"] != "I" and keep(it)]
fonts = REPO / "evidence-finder" / "build" / "fonts.css"
page = (HERE / "template.html").read_text(encoding="utf8").replace("/*__FONTS__*/", fonts.read_text(encoding="utf8") if fonts.exists() else "")
page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
def show(o):
    e = H.escape
    if isinstance(o, dict): return "<ul>" + "".join(f"<li><b>{e(str(k))}:</b> {show(v)}</li>" for k, v in o.items()) + "</ul>"
    if isinstance(o, list): return "<ul>" + "".join(f"<li>{show(v)}</li>" for v in o) + "</ul>" if any(isinstance(v, (dict, list)) for v in o) else e(" | ".join(map(str, o)))
    return e(str(o))
review = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Trade Then and Now: content for review</title>'
  '<style>body{font:16px/1.5 system-ui,sans-serif;max-width:900px;margin:24px auto;padding:0 16px}ul{padding-left:1.2rem}li{margin:3px 0}</style></head><body><h1>Trade Then and Now: content for review</h1><p>Edit <code>trade-then-now/data/trade.json</code> and rebuild to change anything.</p>'
  + "".join(f"<h2>{H.escape(k)}</h2>{show(v)}" for k, v in data.items() if k != "hsc") + "</body></html>")
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == page
    print("trade-then-now/index.html is up to date" if ok else "trade-then-now/index.html is OUT OF DATE: run trade-then-now/build.py"); sys.exit(0 if ok else 1)
target.write_text(page, encoding="utf8"); (HERE / "review.html").write_text(review, encoding="utf8")
print(f"Wrote trade-then-now/index.html ({len(page)//1024} KB), {len(data['hsc'])} past HSC questions.")
