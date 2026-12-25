"""Topics and syllabus sections shared by the writing tools (2009 syllabus).

Each writing tool keeps its Topic 2 content in data/items.json and the other topics in
data/topic1.json, data/topic3.json and data/topic4.json, which hold the same lists (rounds,
conclusions, fixes, sets) and are added to the lists in items.json when the tool is built.
A round's topic comes from the first character of its section code ("3C" is Topic 3) unless it
gives "top" itself. The page shows one topic at a time; DEFAULT is the topic a new visitor sees.
The page can also switch to the 2025 syllabus (TOPICS25, SEC25 and fw25 below).
"""
import json

DEFAULT = "T2"   # the topic the class is working on; change it here and rebuild the writing tools
TOPICS = [
    {"id": "T1", "short": "Topic 1", "brief": "The global economy", "name": "The global economy", "secs": {
        "1A": "International economic integration", "1B": "Trade, financial flows and investment", "1C": "Protection",
        "1D": "Globalisation and development", "1E": "Case study: China"}},
    {"id": "T2", "short": "Topic 2", "brief": "Australia in the global economy", "name": "Australia's place in the global economy", "secs": {
        "2A": "Trade and financial flows", "2B": "Balance of payments", "2C": "Exchange rates", "2D": "Free trade and protection"}},
    {"id": "T3", "short": "Topic 3", "brief": "Economic issues", "name": "Economic issues", "secs": {
        "3A": "Economic growth", "3B": "Unemployment", "3C": "Inflation", "3D": "External stability",
        "3E": "Distribution of income and wealth", "3F": "Environmental sustainability"}},
    {"id": "T4", "short": "Topic 4", "brief": "Policies and management", "name": "Economic policies and management", "secs": {
        "4A": "Economic objectives", "4B": "Macroeconomic policies", "4C": "Fiscal policy", "4D": "Monetary policy",
        "4E": "Microeconomic policies", "4F": "Labour market policies", "4G": "Environmental management",
        "4H": "Limitations of policies", "4I": "Policy responses"}},
]


# The 2025 syllabus (Year 12): the page can switch to it. Content is written against 2009 sections; each
# 2009 section is shown under one 2025 section, following the class crosswalk in
# evidence-finder/data/syllabus.json, except 1E (the China case study), which goes to International
# economic development because that is what its content is about.
TOPICS25 = [
    {"id": "Y1", "short": "Focus area 1", "brief": "Economic issues", "name": "Economic issues in the Australian economy", "secs": {
        "Y1a": "Economic growth", "Y1b": "Employment and unemployment", "Y1c": "Inflation", "Y1d": "Inequality",
        "Y1e": "Environmental sustainability"}},
    {"id": "Y2", "short": "Focus area 2", "brief": "Economic management", "name": "Economic management of the Australian economy", "secs": {
        "Y2a": "Economic objectives", "Y2b": "Fiscal policy", "Y2c": "Monetary policy", "Y2d": "Microeconomic policy",
        "Y2e": "Labour market policy", "Y2f": "Environmental policy", "Y2g": "Policy mix"}},
    {"id": "Y3", "short": "Focus area 3", "brief": "Australia and the global economy", "name": "Australia and the global economy", "secs": {
        "Y3a": "Global trade", "Y3b": "Global investment", "Y3c": "Exchange rates",
        "Y3d": "International economic development", "Y3e": "The global economy and Australia"}},
]
SEC25 = {"1A": "Y3a", "1B": "Y3b", "1C": "Y3a", "1D": "Y3d", "1E": "Y3d", "2A": "Y3a", "2B": "Y3e", "2C": "Y3c", "2D": "Y3a",
         "3A": "Y1a", "3B": "Y1b", "3C": "Y1c", "3D": "Y3e", "3E": "Y1d", "3F": "Y1e",
         "4A": "Y2a", "4B": "Y2g", "4C": "Y2b", "4D": "Y2c", "4E": "Y2d", "4F": "Y2e", "4G": "Y2f", "4H": "Y2g", "4I": "Y2g"}
TOP25 = {"T1": "Y3", "T2": "Y3", "T3": "Y1", "T4": "Y2"}   # for items that have a topic but no section


def fw25(data, lists):
    """Add what the page needs to switch to the 2025 syllabus: each item's 2009 and 2025 topic and
    section, the 2025 topics that have content, the 2025 default topic, and the 2025 section names."""
    objs = [o for lst in lists for o in lst]
    for o in objs:
        o["top09"] = o["top"]
        if o.get("sec"):
            o["sec09"], o["sec25"] = o["sec"], SEC25[o["sec"]]
            o["top25"] = o["sec25"][:2]
        else:
            o["top25"] = TOP25[o["top"]]
    out = []
    for t in TOPICS25:
        mine = [o for o in objs if o["top25"] == t["id"]]
        if mine:
            used = {o["sec25"] for o in mine if o.get("sec25")}
            out.append({"id": t["id"], "short": t["short"], "brief": t["brief"], "name": t["name"], "secs": [c for c in t["secs"] if c in used]})
    data["topics25"] = out
    first = next((o for o in objs if o["top09"] == data["defaultTopic"]), objs[0])
    data["defaultTopic25"] = first["top25"]
    data["secs"] = dict(all_secs(), **{c: n for t in TOPICS25 for c, n in t["secs"].items()})


def load_items(here):
    """items.json plus every data/topic*.json: lists with the same name are joined."""
    items = json.loads((here / "data" / "items.json").read_text(encoding="utf8"))
    for f in sorted((here / "data").glob("topic*.json")):
        for k, v in json.loads(f.read_text(encoding="utf8")).items():
            if isinstance(v, list):
                items.setdefault(k, []).extend(v)
    return items


def all_secs():
    return {c: n for t in TOPICS for c, n in t["secs"].items()}


def top_of(obj):
    return obj.get("top") or "T" + obj["sec"][0]


def topics_for(objs):
    """The topics that have content, each with the sections its content uses, in syllabus order."""
    out = []
    for t in TOPICS:
        mine = [o for o in objs if top_of(o) == t["id"]]
        if mine:
            used = {o["sec"] for o in mine if o.get("sec")}
            out.append({"id": t["id"], "short": t["short"], "brief": t["brief"], "name": t["name"], "secs": [c for c in t["secs"] if c in used]})
    return out


def default_for(topics):
    ids = [t["id"] for t in topics]
    return DEFAULT if DEFAULT in ids else ids[0]
