"""Topics and syllabus sections shared by the writing tools (2009 syllabus).

Each writing tool keeps its Topic 2 content in data/items.json and the other topics in
data/topic1.json, data/topic3.json and data/topic4.json, which hold the same lists (rounds,
conclusions, fixes, sets) and are added to the lists in items.json when the tool is built.
A round's topic comes from the first character of its section code ("3C" is Topic 3) unless it
gives "top" itself. The page shows one topic at a time; DEFAULT is the topic a new visitor sees.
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
