#!/usr/bin/env python3
"""verify.py — the Eastern Carrier Library's fast gate.

Runs every check, prices every claim, and — the lesson the Atlas of
Rigor taught by catching its own lineage — REPLAYS the existing
manifest before regenerating it. A gate that regenerates its seals
first validates its writer, not its history; this one refuses to
overwrite a chain it cannot replay.

The standing rider, printed every run: every formalization here is a
STIPULATED mapping from a source passage — syāt, in a certain
respect. What the checks FORCE is the behavior of the models."""
import json, pathlib, sys, time

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from easternlib.core import CHECKS, TIERS, seal, replay  # noqa: E402
import easternlib.checks  # noqa: E402  (registers everything)
import carriers  # noqa: E402

MANIFEST = ROOT / "manifests" / "library_manifest.json"


def main():
    t0 = time.time()

    # ── 0. replay-before-regenerate (the Atlas lesson) ──────────────
    if MANIFEST.exists():
        old = json.loads(MANIFEST.read_text())
        if not replay(old):
            print("MANIFEST TAMPERED: the existing seal chain does not "
                  "replay — refusing to overwrite history. exit 1")
            return 1
        print(f"history: existing manifest replays "
              f"({len(old)} seals) — proceeding")

    # ── 1. run every check ──────────────────────────────────────────
    results = {}
    for name in sorted(CHECKS):
        ok, tier, evidence = CHECKS[name]()
        results[name] = (ok, tier, evidence)
    failed = [n for n, (ok, _, _) in results.items() if not ok]

    # ── 2. price every claim, per section ───────────────────────────
    chain = []
    tier_counts = {}
    paid = total = 0
    print()
    for sec, cars in carriers.SECTIONS:
        s_paid = s_tot = 0
        for c in cars:
            for kind in ("forces", "breaks"):
                for cl in c[kind]:
                    total += 1
                    s_tot += 1
                    if cl.get("check"):
                        ok, tier, ev = results[cl["check"]]
                        if not ok:
                            failed.append(f"{c['key']}:{cl['check']}")
                        tier_counts[tier] = tier_counts.get(tier, 0) + 1
                        paid += 1
                        s_paid += 1
                        seal({"carrier": c["key"], "claim":
                              cl["claim"][:80], "check": cl["check"],
                              "tier": tier}, chain)
                    else:
                        tier_counts["PRESUMED"] = \
                            tier_counts.get("PRESUMED", 0) + 1
                        seal({"carrier": c["key"], "claim":
                              cl["claim"][:80], "cite":
                              cl.get("cite", "")[:60],
                              "tier": "PRESUMED"}, chain)
        print(f"  {sec:<28} {s_paid}/{s_tot} claims check-backed")

    frac = 100 * paid / total
    print(f"\n  ledger: {total} claims | {paid} check-backed "
          f"({frac:.1f}%) | tiers: "
          + ", ".join(f"{t}:{n}" for t, n in sorted(
              tier_counts.items(), key=lambda kv: TIERS.index(kv[0]))))

    # ── 3. seal and write (history already replayed above) ──────────
    seal({"verdict": "PASS/STIPULATED (syāt)" if not failed else "FAIL",
          "checks": len(CHECKS), "claims": total, "paid": paid}, chain)
    MANIFEST.parent.mkdir(exist_ok=True)
    MANIFEST.write_text(json.dumps(chain, indent=1))
    assert replay(json.loads(MANIFEST.read_text()))

    # ── 4. the standing rider and the non-claims ────────────────────
    print("\n  standing rider (syāt): every formalization above is a "
          "STIPULATED mapping\n  from a source passage — kathañcit, in "
          "a certain respect. The checks FORCE\n  the models, not the "
          "texts.")
    print("\n  NOT claimed: that the source texts contain modern "
          "mathematics — the\n    mappings are ours, and priced as "
          "stipulations.")
    print("  NOT claimed: that the formal residue exhausts the texts — "
          "these are\n    practice traditions; soteriology and craft "
          "do not compile.")
    print("  NOT claimed: that translations and glosses are neutral — "
          "each carrier\n    names the reified reading it refuses and "
          "the reading it takes.")
    print("  NOT claimed: FORCED binds anything beyond the models "
          "as stipulated.")

    if failed:
        print(f"\nVERDICT: FAIL — {sorted(set(failed))}")
        return 1
    print(f"\nVERDICT: PASS/STIPULATED (syāt) — {len(CHECKS)} checks, "
          f"{len(chain)} seals, {time.time()-t0:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
