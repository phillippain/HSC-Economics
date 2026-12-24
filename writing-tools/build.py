#!/usr/bin/env python3
"""Build writing-tools/index.html: the page behind the "Writing tools" row of the Other tools menu.

    python3 writing-tools/build.py           # write index.html
    python3 writing-tools/build.py --check   # change nothing; fail if index.html is out of date

The page is one list: a row for each writing tool, with its name, its one-line description and
when to use it. The tools (name, description, folder, icon, order) are HUB in
build/build_sitemenu.py, so the menu and this page cannot disagree. data/hub.json adds the
"Use it when" line for each tool, and any extra rows.
"""
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
FONTS = REPO / "evidence-finder" / "build" / "fonts.css"
argv, sys.argv = sys.argv, sys.argv[:1]          # build_sitemenu reads --check from sys.argv when imported
sys.path.insert(0, str(REPO / "build"))
from build_sitemenu import HUB                      # noqa: E402
sys.argv = argv

hub = json.loads((HERE / "data" / "hub.json").read_text(encoding="utf8"))
esc = html.escape

problems = [f'no "when" line for "{k}" in data/hub.json' for k, *_ in HUB if k not in hub["tools"]]
problems += [f'data/hub.json has "{k}", which is not in HUB in build/build_sitemenu.py' for k in hub["tools"] if k not in {h[0] for h in HUB}]
if problems:
    print("writing-tools: NOT built.\n  - " + "\n  - ".join(problems))
    sys.exit(1)

rows = [(label, desc, path, icon, hub["tools"][key]["when"]) for key, label, desc, path, icon in HUB]
rows += [(x["label"], x["desc"], x["path"], x["icon"], x["when"]) for x in hub["extra"]]
tools = "".join(
    f'<a class="tool" href="../{path}"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg><h2>{esc(label)}</h2>'
    f'<p>{esc(desc)}.</p><p class="when"><b>Use it when:</b> {esc(when)}</p><span class="open">Open →</span></a>'
    for label, desc, path, icon, when in rows)

page = (HERE / "template.html").read_text(encoding="utf8")
page = page.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
page = page.replace("__TOOLS__", tools)
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == page
    print("writing-tools/index.html is up to date" if ok else "writing-tools/index.html is OUT OF DATE: run writing-tools/build.py")
    sys.exit(0 if ok else 1)
target.write_text(page, encoding="utf8")
print(f"Wrote {target} ({len(page)//1024} KB): {len(rows)} rows.")
