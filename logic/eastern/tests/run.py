#!/usr/bin/env python3
"""tests/run.py — the gate for the Eastern Carrier Library.

Green means: all 22 checks pass; the ledger is referentially intact
(unique ids/keys, every claim check-or-cite, every referenced check
exists, no orphan checks); the King Wen finding is present; verify.py
runs green, replays its history before rewriting it, and prints its
non-claims and the syāt rider; the catalog renders complete."""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from easternlib.core import CHECKS, replay  # noqa: E402
import easternlib.checks  # noqa: E402
import carriers  # noqa: E402

failures = []


def gate(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}"
          + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


print("\n== 1. every check, re-run here ==")
bad = []
for n in sorted(CHECKS):
    ok, tier, ev = CHECKS[n]()
    if not ok:
        bad.append(n)
gate(f"all {len(CHECKS)} checks pass", not bad, str(bad) if bad else "")
gate("check count is 22", len(CHECKS) == 22)

print("\n== 2. ledger integrity ==")
ids = [c["id"] for c in carriers.ALL]
keys = [c["key"] for c in carriers.ALL]
gate("21 carriers, unique ids in order",
     ids == sorted(ids) and len(set(ids)) == 21)
gate("unique keys", len(set(keys)) == 21)
naked = [f"{c['key']}:{cl['claim'][:30]}"
         for c in carriers.ALL for cl in c["forces"] + c["breaks"]
         if not cl.get("check") and not cl.get("cite")]
gate("every claim has a check or a citation", not naked,
     str(naked[:2]) if naked else "")
refs = [cl["check"] for c in carriers.ALL
        for cl in c["forces"] + c["breaks"] if cl.get("check")]
gate("every referenced check exists",
     all(r in CHECKS for r in refs))
gate("no orphan checks (every check serves a carrier)",
     set(CHECKS) == set(refs))
srcs = [c for c in carriers.ALL
        if not all(k in c["source"]
                   for k in ("text", "work", "reified", "reading"))]
gate("every carrier carries its source block", not srcs)

print("\n== 3. the philological findings hold ==")
ok, _, ev = CHECKS["yijing_kingwen_pairing"]()
gate("King Wen 非覆即變 law verified against the text as data",
     ok and "四" not in ev and "exactly the four pairs" in ev)
ok2, _, ev2 = CHECKS["catuskoti_negative_prasajya"]()
gate("negative tetralemma: UNSAT paryudāsa / SAT prasajya",
     ok2 and "WITHDRAWN" in ev2)
ok3, _, ev3 = CHECKS["saptabhangi_seven_exact"]()
gate("saptabhaṅgī: seven exactly, realizable, degenerate collapse",
     ok3)

print("\n== 4. the verifier: green, historied, honest ==")
r = subprocess.run([sys.executable, str(ROOT / "verify.py")],
                   capture_output=True, text=True)
gate("verify.py exits 0", r.returncode == 0)
gate("verdict is PASS/STIPULATED (syāt)",
     "PASS/STIPULATED (syāt)" in r.stdout)
gate("replays existing history before regenerating",
     "existing manifest replays" in r.stdout)
gate("prints the syāt standing rider",
     "STIPULATED mapping" in r.stdout)
gate("prints its non-claims",
     r.stdout.count("NOT claimed") >= 4)
man = json.loads((ROOT / "manifests" /
                  "library_manifest.json").read_text())
gate("manifest replays", replay(man), f"{len(man)} seals")

print("\n== 5. tamper-evidence across runs (the Atlas lesson) ==")
mp = ROOT / "manifests" / "library_manifest.json"
good = mp.read_text()
d = json.loads(good)
d[0]["sha"] = ("0" if d[0]["sha"][0] != "0" else "1") + d[0]["sha"][1:]
mp.write_text(json.dumps(d, indent=1))
r2 = subprocess.run([sys.executable, str(ROOT / "verify.py")],
                    capture_output=True, text=True)
mp.write_text(good)
gate("tampered manifest -> verify.py exits 1 and refuses to overwrite",
     r2.returncode == 1 and "TAMPERED" in r2.stdout)

print("\n== 6. the catalog renders complete ==")
r3 = subprocess.run([sys.executable,
                     str(ROOT / "tools" / "render_catalog.py")],
                    capture_output=True, text=True)
cat = (ROOT / "CATALOG.md").read_text()
gate("renderer exits 0", r3.returncode == 0)
gate("all 21 carriers present",
     all(c["name"] in cat for c in carriers.ALL))
gate("source passages included",
     "道可道" in cat and "pratītyasamutpādaḥ" in cat
     and "syād asty eva" in cat)

print()
if failures:
    print(f"GATE: RED — {failures}")
    sys.exit(1)
print("GATE: GREEN — 22 checks, 21 carriers, sources quoted, history "
      "replayed before\nrewritten, non-claims printed. "
      "PASS/STIPULATED (syāt).")
