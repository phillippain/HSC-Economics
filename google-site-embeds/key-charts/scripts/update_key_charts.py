#!/usr/bin/env python3
"""
Daily updater for the Key Charts page (google-site-embeds/key-charts/index.html).

Reads RBA statistical tables H1, H2, H5, G1 and I1 (which republish ABS data) and rewrites data/series.json.
The same safety rules as the Topic 2 charts: a table that cannot be read leaves its block alone, and a block
is never replaced by one that ends earlier or is much shorter.

Contributions to growth are calculated here: the change in each component over four quarters, divided by real
GDP four quarters earlier (chain volumes). They can differ from the ABS's published contributions by about 0.1.

Usage:  python3 google-site-embeds/key-charts/scripts/update_key_charts.py [--fixtures DIR] [--out FILE]
"""
import argparse
import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "data" / "series.json"
_spec = importlib.util.spec_from_file_location("update_series", HERE.parents[1] / "topic2" / "scripts" / "update_series.py")
t2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(t2)
rba, r1 = t2.rba, t2.r1

FIRST = "2000-03"
PLAIN_Q = [("h1", "GGDPCVGDPY", "gdp", r1), ("h2", "GGDPECCVCIY", "inv", r1),
           ("g1", "GCPIAGYP", "cpi", r1), ("g1", "GCPIOCPMTMYP", "tmean", r1)]
CONTRIB = [("h2", "GGDPECCVPSH", "cons", 1), ("h2", "GGDPECCVPSD", "dwell", 1), ("h2", "GGDPECCVPSB", "bus", 1),
           ("h2", "GGDPECCVPD", "pub", 1), ("i1", "HXEGSCVTOT", "exp", 1), ("i1", "HMIGSCVTOT", "imp", -1)]
MONTHLY = [("h5", "GLFSURSA", "unemp", r1), ("h5", "GLFSPRSA", "part", r1), ("h5", "GLFSEPTSYP", "empg", r1)]


def quarterly(tables):
    block = t2.build(tables, PLAIN_Q, t2.ym, FIRST)
    if block is None or any(not tables.get(t, {}).get(s) for t, s, _, _ in CONTRIB) or not tables["h1"].get("GGDPCVGDP"):
        return None
    gdp = {t2.ym(d): v for d, v in tables["h1"]["GGDPCVGDP"]}
    for t, sid, name, sign in CONTRIB:
        x = {t2.ym(d): v for d, v in tables[t][sid]}
        out = []
        for k in block["t"]:
            p = f"{int(k[:4]) - 1}{k[4:]}"
            ok = k in x and p in x and p in gdp
            out.append(r1(sign * 100 * (x[k] - x[p]) / gdp[p]) if ok else None)
        block["s"][name] = out
    return block


def run(fixtures=None, out=OUT):
    tables = {t: rba.load_table(t, fixtures) for t in ("h1", "h2", "h5", "g1", "i1")}
    old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    new = dict(old)
    for name, block in (("q", quarterly(tables)), ("m", t2.build(tables, MONTHLY, t2.ym, "2000-01"))):
        if block is None:
            rba.warn(f"Key charts: block '{name}' left as it was (a table could not be read)")
        elif not t2.acceptable(block, old.get(name)):
            rba.warn(f"Key charts: block '{name}' left as it was (the new data ends earlier or is shorter)")
        else:
            new[name] = block
    if old and all(new.get(k) == old.get(k) for k in ("q", "m")):
        print("Key charts: no new figures.")
        return False
    new["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out.write_text(json.dumps(new, separators=(",", ":")) + "\n", encoding="utf-8")
    print("Key charts: series.json updated;", {k: new[k]["t"][-1] for k in ("q", "m")})
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures")
    ap.add_argument("--out")
    a = ap.parse_args()
    run(a.fixtures, Path(a.out) if a.out else OUT)
