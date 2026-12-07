"""
tests/run.py -- THE GATE.

Runs workbook_verified.py's checks, writes the manifest, and requires
byte-identical parity with what is committed. This is the same
discipline the book itself is built on, applied to the book: a claim
that doesn't check is not a claim, and a manifest that isn't
regenerated fresh every run is not a receipt.
"""
from __future__ import annotations
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

import workbook_verified as wb  # noqa: E402

print("=" * 70)
print("  FORMAL SYSTEMS WORKBOOK -- GATE")
print("=" * 70)

failures = []
rows = []
for name, ok, tier in wb.CHECKS:
    rows.append({"check": name, "tier": tier, "passed": bool(ok)})
    if not ok:
        failures.append(name)

manifest = {
    "suite": "formal-systems-engineering-workbook",
    "source_sha256_16": __import__("hashlib").sha256(
        open(os.path.join(ROOT, "workbook_verified.py"), "rb").read()
    ).hexdigest()[:16],
    "checks": rows,
    "total": len(rows),
    "passed": len(rows) - len(failures),
    "verdict": "PASS" if not failures else "FAIL",
}

manifest_path = os.path.join(ROOT, "manifests", "checks_manifest.json")
fresh = json.dumps(manifest, indent=2, sort_keys=True)

print(f"  checks run          : {len(rows)}")
print(f"  checks passed       : {len(rows) - len(failures)}")
print(f"  checks failed       : {len(failures)}")

byte_identical = None
if os.path.exists(manifest_path):
    with open(manifest_path) as f:
        committed = f.read()
    byte_identical = committed.strip() == fresh.strip()
    print(f"  manifest byte-identical to committed: {byte_identical}")
else:
    print("  manifest not yet committed -- writing it for the first time")

with open(manifest_path, "w") as f:
    f.write(fresh)

print("-" * 70)

if failures:
    print("  FAILED CHECKS:")
    for name in failures:
        print(f"    - {name}")
    print()
    print("  GATE FAILED")
    sys.exit(1)

if byte_identical is False:
    print("  Manifest changed. Review the diff, then commit the new")
    print("  manifest alongside whatever changed the checks.")
    print()
    print("  GATE FAILED (manifest drift)")
    sys.exit(1)

print("  GATE PASSED")
sys.exit(0)
