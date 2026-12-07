# eastern

**The Eastern Carrier Library: Daoist, Yijing, Names-School, Buddhist
Madhyamaka/pramāṇa, and Jain sources mapped into executable carriers —
from the original texts, refusing the reified Western readings, with
every mapping priced as the stipulation it is (syāt). 21 carriers,
22 checks, and the first gate in the MathofLogic lineage to catch
both Atlas canaries.**

```
$ python verify.py

  history: existing manifest replays (46 seals) — proceeding

  道家 Daoist                    8/17 claims check-backed
  易·五行 Change & Phase          3/6
  名家·墨家 Names & Mohists        2/4
  中觀 Madhyamaka                5/10
  量論 Pramāṇa                   1/2
  अनेकान्त Jain Anekānta         3/6

  ledger: 45 claims | 22 check-backed (48.9%)
  tiers: FORCED:21, EMPIRICAL:1, PRESUMED:23

  standing rider (syāt): every formalization is a STIPULATED mapping…
  NOT claimed: that the source texts contain modern mathematics…

VERDICT: PASS/STIPULATED (syāt) — 22 checks, 46 seals, 0.1s
```

## Method: source first, formalism second

Each carrier begins with the passage in its own language (classical
Chinese, Sanskrit IAST), names the **reified Western reading it
refuses** — "The Tao" as substance, 無 as the Void, śūnyatā as
nihilism, *syāt* as "maybe" — and states the in-context reading it
takes ([PHILOLOGY.md](PHILOLOGY.md)). Only then does it stipulate a
formal mapping (V, G, θ) and attach executable checks. **The checks
FORCE the models, never the texts** — the verifier prints that rider,
and the four non-claims, on every run.

## What the play found ([PLAY.md](PLAY.md) has the full ten)

- **道德經 11 is a homology chapter**: hub b₁=1, vessel b₂=1, and
  有之以為利，無之以為用 is the chain/cycle distinction — the function
  lives in what is absent, computed over GF(2).
- **syāt is the rider operator**: Jain syādvāda = mandatory rider
  conservation; explosion blocked by parameterization, not gluts; the
  saptabhaṅgī = the complete algebra 2³−1 of rider-indexed assertion;
  *avaktavya* = a refused fusion, provably not Belnap's B.
- **Candrakīrti vindicated by enumeration**: the negative tetralemma
  (MMK 22.11) is UNSAT under paryudāsa negation and SAT under prasajya
  with exactly one model — WITHDRAWN ("nāsti ca mama pratijñā"). The
  two Sanskrit negations are value-level (G) vs designation-level (θ).
- **Dignāga wrote the inverter battery in the 5th c.**: *vipakṣe
  asattvam* is trigger precision; the hetucakra sweeps all nine
  configurations — valid exactly {2, 8}.
- **The Atlas's PASS/STIPULATED-forever cap is madhyamā pratipat**:
  MMK 15.10's two graspings (eternalism/annihilation) are the badge
  and the refusal-of-all-verdicts; tokens-with-riders is
  *prajñaptir upādāya*. We built the middle way into a CI gate
  before noticing whose road it was.
- **The received Yijing passed an audit it never sat for**: the King
  Wen 非覆即變 pairing law verified over all 64 hexagrams encoded from
  the received text — one wrong line among 384 turns the gate red.
  And 剋 = 生² in Z₅.
- **無為 is measurable**: with-grain (resonant) forcing yields >40×
  the amplitude of against-grain at equal force.

## Measured (not estimated)

| | |
|---|---|
| Carriers | 21, in 6 sections, each with its source passage quoted |
| Checks | 22 (21 FORCED, 1 EMPIRICAL), 0.1 s, stdlib only |
| Ledger | 45 claims, 22 check-backed (48.9%), 23 PRESUMED-with-citation |
| Gate | 22 meta-checks green, incl. tamper-evidence across runs |
| Atlas verdict | PASS/STIPULATED — **CANARY 2/2** (first in the lineage), no blind-spot riders |

The CANARY 2/2 is the lineage lesson closed: the Atlas of Rigor's
first-day finding was that /modus and /carriersets regenerate their
manifests before replaying them (validating the writer, not the
history). This library's `verify.py` **replays before it rewrites**
and refuses to overwrite a chain it cannot replay — so the
manifest-tamper canary that both ancestors missed is caught here.

## Layout

```
PHILOLOGY.md        the terms in their own tongue, reifications named
CATALOG.md          all 21 carriers: source, refused reading, taken
                    reading, mapping, priced claims
PLAY.md             the ten insights that fell out of genuine play
easternlib/         core (tiers, seals, checks registry) + 22 checks
carriers/           the records (chinese.py, indic.py)
verify.py           fast gate: replay-before-regenerate, syāt rider,
                    non-claims, sealed manifest
tests/run.py        the full gate (22 meta-checks)
tools/render_catalog.py
atlas.json          profile for the Atlas of Rigor Harness
```

## Non-claims

NOT claimed: that the source texts contain modern mathematics — the
mappings are ours, priced STIPULATED, and the standing rider says so
on every run (syāt). NOT claimed: that the formal residue exhausts
the texts — these are practice traditions; soteriology and craft do
not compile. NOT claimed: that translations and glosses are neutral —
each carrier names the reified reading it refuses. NOT claimed:
FORCED binds anything beyond the models as stipulated.

MIT license. Trust infrastructure should not be paywalled.
