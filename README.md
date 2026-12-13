# framework

[![check](https://github.com/ApplePiesFromScratch/framework/actions/workflows/check.yml/badge.svg)](https://github.com/ApplePiesFromScratch/framework/actions/workflows/check.yml)

By James Pugmire. Formalised in Lean, Python and C with Claude (Anthropic) as a research peer; see [Authorship](AUTHORSHIP.md).

Propagation Logic, by James Pugmire. Every formal system is a choice of three parameters:
- a value space **V**;
- a gradient family **G**;
- a coherence threshold **θ**.

The single operator P/G→Q reads P under G, and is the same in every system. `kernel/modal/slash.py` runs it as
one function: not, and, or, implies, necessarily and possibly come out as fields for it, with one given pattern (false
everywhere), and match the modal engine's six separate cases on every frame of its census; PL-LEAN's `PLC.Slash`
proves the same readings for every pattern on three worlds. The toll: a two-valued V holding false. Logical laws, number systems and
calculus come out as consequences of the V you choose. When a move would leave V, the system refuses (θ) or grows V
on purpose; it never quietly lands on a wrong value.

This repository holds the kernel, a library of 125 formal systems written as carriers, logic and arithmetic built
from the one operator, and the teaching material. Every claim names a check that can fail it.

```
sh check.sh      # every folder's checks, each compared with its recorded verdict
```

Requirements: Python 3 (with sympy and numpy for some carrier checks), and Lean 4.36 for the one-file Lean check. CI runs
`check.sh` on every push.

## Contents

| Folder | What it shows |
|---|---|
| `kernel/` | `pl/PROCESS.py`: readings, isolate and rate, θ, certificates, the priced ledger with its θ budget, carriers and registered migrations. `mechanism/`: the useful pattern (the traveler, speed C/(C+L+drag), deposit, reconfigure-and-vent, cascades, the min-plus load rules). Plus `opengine/` (the operator atlas), `modal/`, `mathengine/`, and `METHOD.md`. |
| `carriers/` | **The carrier library**: 125 formal systems as P/G→Q carriers in 17 sections, from classical logic to the Boundary Law, with six sections of Eastern relational frameworks. Each carrier states its V, G and θ, what it forces and where it breaks; each claim names an executable check or wears an honest tag (PRESUMED with a citation, STIPULATED, OPEN). `CATALOG.md` is rendered from the data. `lean/PropagationLogic.lean` is the core operations in Lean with no axioms. |
| `logic/modus/` | modus ponens as a designation-closure property of one (V, G, θ), decided by enumeration across nine carriers; modus tollens independent |
| `logic/eastern/` | the Eastern carrier library: Daoist, Yijing and the five phases, the Names School and the Mohists, Madhyamaka, pramāṇa, and Jain anekānta. Each starts from the passage in its own language and refuses the reified Western reading, and its model is executable. The carrier library's Eastern sections are generated from here. |
| `arithmetic/closure/`, `arithmetic/origin/` | number theory from one primitive, co-propagation: group laws, iteration as multiplication, value relative to the closure, primality as "no annihilating pair", Lagrange and Fermat as corollaries. `origin/` adds two routes to number and the wall they share. |
| `arithmetic/peano/` | Peano arithmetic de-reified: derived, with its walls named |
| `studio/` | the formal systems studio: three workshops |
| `workbook/` | *Formal Systems Engineering: a V, G, θ workbook* (PDF and source), with `workbook_verified.py`: every number in the book, tested |
| `teaching/lessons/` | nine labs, each graded by the sealed kernel |
| `teaching/student/` | the student workbook, with every claim checked by code you can run |
| `history/dras-calculus/` | an early version of the rate calculus, kept for reference (`HISTORY_NOTE.md`) |

## The carrier library

`carriers/` is canonical. `kernel/carriersets/` is a byte-identical copy, because the kernel's own gate reads it; a
sync check keeps the two together.

| Command (in `carriers/`) | What it does |
|---|---|
| `python3 library_verify.py` | the live view: every carrier whose claims all name a check |
| `python3 library_verify.py --all` | the whole library, archive included, with its paid fraction |
| `python3 tests/gate.py` | computes the counts from the data, and fails if the README or CATALOG states different ones |
| `python3 tools/render_catalog.py` | renders `CATALOG.md` |

Tiers:
- **FORCED:** decided here, exactly.
- **EMPIRICAL:** measured. A check that computes in floats is capped here, because a float tolerance witnesses inside
  the float alphabet.
- **CONDITIONAL:** holds given a named assumption.
- **STIPULATED:** a chosen mapping.
- **PRESUMED:** a cited result not re-derived here.
- **OPEN:** an open problem.

## Checking

`check.sh` runs `tools/check.py`, which runs each folder's own check and compares what it prints with its recorded
verdict, so a change in any verdict fails the run. Several checks carry planted faults that must fail:
- the numbers gate, fed a wrong count;
- the sync check, fed a changed byte;
- the Eastern import, fed a changed passage;
- the workbook, with NOT redefined as the identity;
- the harness itself, fed a wrong recorded verdict.

Siblings:
- **PL-LEAN:** the calculus and its backward sweep proved in Lean with no axioms, and a C version checked against them.
- **chip:** the method on microcontrollers.
- **physics:** relational mechanics.
- **rigor:** the instruments.

## Authorship

The model is James Pugmire's: Propagation Logic (V, G, θ and the operator P/G→Q), the rate calculus with no
independent variable, de-reification, the error mechanics, relational mechanics and the useful pattern, and the
pedagogy. He built the logic and the calculus first, as an independent researcher. The formalisation in Lean, Python
and C was built with Claude (Anthropic) as a research peer: James set the rules, saw where a frame was wrong before
it was computed, and caught the reifications Claude's defaults kept reintroducing; Claude carried the frame into code
and ran the checks. The planted faults, sealed kill lines and audits here are his method for catching those errors. Full statement: [AUTHORSHIP.md](AUTHORSHIP.md).

MIT (see LICENSE). Each folder keeps the licence it came with.
