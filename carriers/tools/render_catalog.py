#!/usr/bin/env python3
"""Render CATALOG.md from the carrier records — the whole library as
markdown, with each claim's live verification status inlined. Run after
library_verify.py; regenerating is the only way to edit CATALOG.md."""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import carrierlib.checks                                    # noqa: F401
from carrierlib.core import run_claim, PAID
from carriers import SECTIONS, ALL_SECTIONS


def claim_line(claim):
    r = run_claim(claim)
    if r["check"]:
        badge = f"**{r['tier']}**" if r["ok"] else "**FAILED**"
        return (f"- {badge} `{r['check']}` — {r['claim']}\n"
                f"  - *{r['evidence']}*")
    return f"- *{r['tier']}* — {r['claim']}  ({r['evidence']})"


def main():
    out = ["# Carrier Library — Catalog",
           "",
           "*Rendered from `carriers/` by `tools/render_catalog.py`. "
           "Every **FORCED/EMPIRICAL/CONDITIONAL** badge below was "
           "earned by an executable check at render time; every "
           "*PRESUMED/OPEN/STIPULATED* line says so and cites. "
           "`P/G→Q` is constant; only V, G, θ vary.*", ""]
    total = paid = 0
    live_keys = {c["key"] for _, cs_ in SECTIONS for c in cs_}
    live_total = live_paid = 0
    for section, carriers in ALL_SECTIONS:   # every section, archive included: the headline below names both views
        out.append(f"\n## {section} — {len(carriers)} carriers\n")
        for c in carriers:
            out.append(f"### {c['id']:02d} · {c['name']} (`{c['key']}`)")
            out.append(f"*{c.get('origin') or c.get('source', {}).get('work', '')}*\n")
            out.append(f"| | |\n|---|---|")
            out.append(f"| **V** | {c['V']} |")
            out.append(f"| **G** | {c['G']} |")
            out.append(f"| **θ** | {c['theta']} |")
            if c.get("source"):   # eastern carriers: the passage, the reading refused, the reading formalized
                s_ = c["source"]
                out.append(f"\n> {s_['text']}  \n> *{s_['work']}*\n")
                out.append(f"**Reified reading refused:** {s_['reified']}  ")
                out.append(f"**Reading formalized:** {s_['reading']}")
            out.append(f"\n{c['insight']}\n")
            out.append("**Forces**")
            for cl in c["forces"]:
                out.append(claim_line(cl))
                r = run_claim(cl)
                total += 1
                paid += r["tier"] in PAID and bool(r["ok"])
                if c["key"] in live_keys and cl.get("check"):
                    live_total += 1; live_paid += r["tier"] in PAID and bool(r["ok"])
            out.append("\n**Breaks on**")
            for cl in c["breaks"]:
                out.append(claim_line(cl))
                r = run_claim(cl)
                total += 1
                paid += r["tier"] in PAID and bool(r["ok"])
                if c["key"] in live_keys and cl.get("check"):
                    live_total += 1; live_paid += r["tier"] in PAID and bool(r["ok"])
            out.append("\n**Useful for:** " + " · ".join(c["useful_for"]))
            out.append("")
    n_all = len({c["key"] for _, cs_ in ALL_SECTIONS for c in cs_})
    out.insert(4, f"**Whole library: {n_all} carriers · {total} claims · {paid} machine-decided "
                  f"({100 * paid / total:.1f}% paid fraction)**  \n"
                  f"Live view: {len(live_keys)} carriers whose claims all name a check · {live_total} checked claims · "
                  f"{live_paid} paid. The live view leaves unchecked claims out of the denominator, so its fraction "
                  f"is not the library's.")
    (ROOT / "CATALOG.md").write_text("\n".join(out))
    print(f"CATALOG.md written: {total} claims, {paid} paid "
          f"({100 * paid / total:.1f}%)")


if __name__ == "__main__":
    main()
