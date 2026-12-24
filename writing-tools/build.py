#!/usr/bin/env python3
"""Build writing-tools/index.html: the page behind the "Writing tools" row of the Other tools menu.

    python3 writing-tools/build.py           # write index.html
    python3 writing-tools/build.py --check   # change nothing; fail if index.html is out of date

The list of writing tools (name, one-line description, folder, icon) is HUB in
build/build_sitemenu.py, so the menu and this page cannot disagree. data/hub.json adds the text of
each card and where each tool keeps its saved work. The number of rounds in each tool is counted
from that tool's data/items.json, so rebuild this page after adding rounds to a tool.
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


def items(folder):
    return json.loads((REPO / folder / "data" / "items.json").read_text(encoding="utf8"))


def total(key, folder):
    d = items(folder)
    if key == "marker":
        return sum(len(s["stops"]) for s in d["sets"])
    if key == "verbs":
        return len(d["sets"]) * len(d["verbs"])
    return len(d.get("rounds", [])) + len(d.get("conclusions", []))


problems = [f'no card text for "{k}" in data/hub.json' for k, *_ in HUB if k not in hub["tools"]]
problems += [f'data/hub.json has "{k}", which is not in HUB in build/build_sitemenu.py' for k in hub["tools"] if k not in {h[0] for h in HUB}]
stage_ids = {s["id"] for s in hub["stages"]}
problems += [f'{k}: unknown stage' for k, t in list(hub["tools"].items()) + [(x["label"], x) for x in hub["extra"]] if t["stage"] not in stage_ids]
if problems:
    print("writing-tools: NOT built.\n  - " + "\n  - ".join(problems))
    sys.exit(1)

cards = []                                           # stage, key, label, desc, path, icon, practise, says
for key, label, desc, path, icon in HUB:
    t = hub["tools"][key]
    cards.append((t["stage"], key, label, desc, path, icon, t["practise"], t["says"]))
for x in hub["extra"]:
    cards.append((x["stage"], "", x["label"], x["desc"], x["path"], x["icon"], x["practise"], x["says"]))
svg = lambda paths: f'<svg viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'

says = "".join(f'<a class="say" href="../{c[4]}"><q>{esc(c[7])}</q><b>{esc(c[2])} →</b></a>' for c in cards)
stages = ""
for n, s in enumerate(hub["stages"], 1):
    mine = [c for c in cards if c[0] == s["id"]]
    stages += (f'<div class="stage"><h2><span class="n">{n}</span>{esc(s["name"])}</h2><p>{esc(s["sub"])}</p><div class="tcards">'
               + "".join(f'<a class="tcard" href="../{c[4]}">{svg(c[5])}<h3>{esc(c[2])}</h3><p>{esc(c[6])}</p>'
                         f'<span class="go"><span class="open">Open the tool →</span>{f"""<span class="prog" data-prog="{c[1]}"></span>""" if c[1] else ""}</span></a>' for c in mine)
               + "</div></div>")
data = {k: {"store": hub["tools"][k]["store"], "done": hub["tools"][k]["done"], "total": total(k, path.strip("/"))} for k, _, _, path, _ in HUB}

page = (HERE / "template.html").read_text(encoding="utf8")
page = page.replace("/*__FONTS__*/", FONTS.read_text(encoding="utf8") if FONTS.exists() else "")
page = page.replace("__SAYS__", says).replace("__STAGES__", stages)
page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
target = HERE / "index.html"
if "--check" in sys.argv:
    ok = target.exists() and target.read_text(encoding="utf8") == page
    print("writing-tools/index.html is up to date" if ok else "writing-tools/index.html is OUT OF DATE: run writing-tools/build.py")
    sys.exit(0 if ok else 1)
target.write_text(page, encoding="utf8")
print(f"Wrote {target} ({len(page)//1024} KB): {len(cards)} cards in {len(hub['stages'])} stages; rounds: " + ", ".join(f"{k} {v['total']}" for k, v in data.items()))
