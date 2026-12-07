#!/usr/bin/env python3
"""tools/render_catalog.py — render CATALOG.md from the carrier data,
source passages included: original text, the reified reading refused,
the reading taken, the model, the priced claims."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import carriers
from easternlib.core import CHECKS
import easternlib.checks  # noqa

out = ["# The Eastern Carrier Catalog",
       "",
       "*Every carrier: the source in its own tongue, the reified "
       "Western reading it refuses, the in-context reading it takes, "
       "the stipulated formal mapping, and the priced claims. The "
       "standing rider on everything below: syāt — the mapping is a "
       "choice; the checks force the models, not the texts.*", ""]

for sec, cars in carriers.SECTIONS:
    out.append(f"## {sec}")
    out.append("")
    for c in cars:
        out.append(f"### {c['id']}. {c['name']}")
        s = c["source"]
        out.append("")
        out.append(f"> {s['text']}")
        out.append(f">")
        out.append(f"> — *{s['work']}*")
        out.append("")
        out.append(f"**Reified reading (refused):** {s['reified']}")
        out.append("")
        out.append(f"**Source reading (taken):** {s['reading']}")
        out.append("")
        out.append(f"**The mapping (stipulated):** V = {c['V']}; "
                   f"G = {c['G']}; θ = {c['theta']}")
        out.append("")
        out.append(f"{c['insight']}")
        out.append("")
        for kind, label in (("forces", "Forces"), ("breaks", "Breaks")):
            for cl in c[kind]:
                if cl.get("check"):
                    ok, tier, ev = CHECKS[cl["check"]]()
                    mark = "✓" if ok else "✗"
                    out.append(f"- **{label}** [{tier}] {mark} "
                               f"{cl['claim']} — `{cl['check']}`")
                else:
                    out.append(f"- **{label}** [PRESUMED] {cl['claim']} "
                               f"({cl.get('cite','')})")
        out.append("")
        out.append(f"*Useful for:* {'; '.join(c['useful_for'])}")
        out.append("")

pathlib.Path(ROOT / "CATALOG.md").write_text("\n".join(out))
print(f"CATALOG.md rendered: {len(carriers.ALL)} carriers, "
      f"{sum(len(c['forces'])+len(c['breaks']) for c in carriers.ALL)} "
      f"claims")
