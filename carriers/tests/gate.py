"""tests/gate.py: the library's numbers, computed from the data, and the docs held to them.

The README and CATALOG must state the same counts as the data (whole library and live view). A count typed by hand
drifts as carriers are added; this gate fails when it does. --print emits the numbers block for the README.
--plant feeds the gate a README with one wrong count; the gate must fail."""
import os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import carriers
import carrierlib.checks  # registers the checks
from carrierlib.core import CHECKS, run_claim

def numbers():
    allc = [c for _, cs in carriers.ALL_SECTIONS for c in cs]
    live = {c["key"] for _, cs in carriers.SECTIONS for c in cs}
    tiers, decided = Counter(), 0
    for c in allc:
        for cl in c.get("forces", []) + c.get("breaks", []):
            r = run_claim(cl)
            tiers[r["tier"]] += 1
            decided += r["tier"] in ("FORCED", "EMPIRICAL", "CONDITIONAL") and bool(r["ok"])
    return {"carriers": len({c["key"] for c in allc}), "live": len(live), "sections": len(carriers.ALL_SECTIONS),
            "claims": sum(tiers.values()), "decided": decided, "checks": len(CHECKS), "tiers": dict(tiers)}

def block(n):
    t = n["tiers"]
    return ("| | |\n|---|---|\n"
            f"| Carriers | **{n['carriers']}** across {n['sections']} sections ({n['live']} live: every claim names a check) |\n"
            f"| Claims in the Forces/Breaks tables | **{n['claims']}** |\n"
            f"| Decided by executable check | **{n['decided']} ({100 * n['decided'] / n['claims']:.1f}%)**: "
            f"{t.get('FORCED', 0)} FORCED, {t.get('EMPIRICAL', 0)} EMPIRICAL, {t.get('CONDITIONAL', 0)} CONDITIONAL |\n"
            f"| Not decided here | {t.get('PRESUMED', 0)} PRESUMED, {t.get('STIPULATED', 0)} STIPULATED, {t.get('OPEN', 0)} OPEN |\n"
            f"| Registered checks | **{n['checks']}** |\n")

def gate(n, readme, catalog):
    want_r = [f"| Carriers | **{n['carriers']}** across {n['sections']} sections ({n['live']} live",
              f"| Claims in the Forces/Breaks tables | **{n['claims']}** |",
              f"| Decided by executable check | **{n['decided']} (", f"| Registered checks | **{n['checks']}** |"]
    want_c = [f"Whole library: {n['carriers']} carriers · {n['claims']} claims · {n['decided']} machine-decided",
              f"Live view: {n['live']} carriers"]
    miss = [w for w in want_r if w not in readme] + [w for w in want_c if w not in catalog]
    return not miss, miss

if __name__ == "__main__":
    n = numbers()
    if "--print" in sys.argv:
        print(block(n)); sys.exit(0)
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    catalog = open(os.path.join(ROOT, "CATALOG.md"), encoding="utf-8").read()
    if "--plant" in sys.argv:
        readme = readme.replace(f"**{n['claims']}**", f"**{n['claims'] + 1}**")
    ok, miss = gate(n, readme, catalog)
    print("numbers:", {k: v for k, v in n.items() if k != "tiers"}, n["tiers"])
    print("gate:", "PASS: README and CATALOG state the data's counts" if ok else "FAIL: missing " + repr(miss))
    sys.exit(0 if ok else 1)
