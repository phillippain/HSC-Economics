#!/usr/bin/env python3
"""Build debt-or-equity/index.html (and review.html) from template.html and data/debt.json.

    python3 debt-or-equity/build.py           # write index.html and review.html
    python3 debt-or-equity/build.py --check   # change nothing; fail if index.html is out of date

Past HSC questions come from the Question Finder, so rebuild after it changes. The chart reads google-site-embeds/topic2/data/series.json.
"""
import json, sys, html as H
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent
data = json.loads((HERE / "data" / "debt.json").read_text(encoding="utf8"))
for x in data["tx"]: assert x["k"] in "de" and x["s"] in (1, -1) and x["v"] > 0
q = json.loads((REPO / "google-site-embeds" / "topic2" / "data" / "series.json").read_text(encoding="utf8"))["q"]
LAST = "2026-09"  # the last quarter shown: raise it, and the wording in template.html, when new data arrive
MON = {"06": "June", "09": "September"}; rows = []
for n, t in enumerate(q["t"]):
    s = q["s"]
    if s["nfl"][n] is None or n < 3 or not (t.endswith("-06") or t == LAST): continue
    gdp = sum(s["gdp_nom"][n - 3:n + 1]); rows.append([MON[t[5:]] + " " + t[:4]] + [round(100 * s[k][n] / gdp, 1) for k in ("nfd", "nfe", "nfl")])
data["series"] = rows; data["src"] = "Reserve Bank of Australia tables H1 and I1 (ABS data), to the September quarter 2026. Each year is June; the last point is September 2026. GDP is the sum of the latest four quarters."
src = (REPO / "hsc-question-finder-site" / "index.html").read_text(encoding="utf8"); i = src.index("const DATA = ") + 13
qf, _ = json.JSONDecoder().raw_decode(src[i:])
keep = lambda it: it["y"] >= 2010 and any(c in ("2A.2", "3D.1") for c in it["c"][:3])
data["hsc"] = [{"y": it["y"], "s": it["s"], "l": it["l"], "m": it["m"], "t": it["t"]} for it in sorted(qf["items"], key=lambda it: (-it["y"], it["q"], it["l"])) if it["s"] != "I" and keep(it)]
fonts = REPO / "evidence-finder" / "build" / "fonts.css"
page = (HERE / "template.html").read_text(encoding="utf8").replace("/*__FONTS__*/", fonts.read_text(encoding="utf8") if fonts.exists() else "")
page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
def show(o):
    e = H.escape
    if isinstance(o, dict): return "<ul>" + "".join(f"<li><b>{e(str(k))}:</b> {show(v)}</li>" for k, v in o.items()) + "</ul>"
    if isinstance(o, list): return "<ul>" + "".join(f"<li>{show(v)}</li>" for v in o) + "</ul>" if any(isinstance(v, (dict, list)) for v in o) else e(" | ".join(map(str, o)))
    return e(str(o))
review = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Debt or Equity?: content for review</title>'
  '<style>body{font:16px/1.5 system-ui,sans-serif;max-width:900px;margin:24px auto;padding:0 16px}ul{padding-left:1.2rem}li{margin:3px 0}</style></head><body><h1>Debt or Equity?: content for review</h1><p>Edit <code>debt-or-equity/data/debt.json</code> and rebuild to change anything.</p>'
  + "".join(f"<h2>{H.escape(k)}</h2>{show(v)}" for k, v in data.items() if k != "hsc") + "</body></html>")
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == page
    print("debt-or-equity/index.html is up to date" if ok else "debt-or-equity/index.html is OUT OF DATE: run debt-or-equity/build.py"); sys.exit(0 if ok else 1)
target.write_text(page, encoding="utf8"); (HERE / "review.html").write_text(review, encoding="utf8")
print(f"Wrote debt-or-equity/index.html ({len(page)//1024} KB), {len(data['hsc'])} past HSC questions.")
