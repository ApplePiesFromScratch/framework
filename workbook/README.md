# Formal Systems Engineering — A V, G, θ Workbook

Starting from zero. Build the math as you learn the method.

```
P / G → Q
```

A pattern, isolated under a gradient, produces a result. Five modules,
one operator, no math background assumed going in — just the ability
to read a table, run a small piece of code, and check that a number
matches what the page says.

**[Read the book](formal-systems-engineering-workbook.pdf)** (15 pages, PDF)

## What's inside

| Module | What it does |
|---|---|
| 0 | The method itself, on a vending machine — zero math content |
| 1 | Two-valued logic. Two designs for AND agree on `{0,1}` |
| 2 | Three-valued logic. The same two designs split. K3, Łukasiewicz, closure audits, the Liar as a fixed-point search |
| 3 | Number systems as patches: `i` demoted from discovery to one choice of carrier; `Z/5` splits `x²+1` with different roots and no `i` required |
| 4 | Calculus as a ratio of two channels: gauge invariance, chain rule as cancellation, and a real op-count tape comparing this approach against finite differences |

## The contract

Every claim in the book is labeled with a tier (FORCED, EMPIRICAL,
ANALOGY, STIPULATED) and every FORCED chalkboard names the test that
backs it. `workbook_verified.py` is that test file. Run it, or run
the gate:

```bash
python3 workbook_verified.py   # every check, printed
python3 tests/run.py           # the gate: same checks, plus a manifest
```

24 checks, all FORCED, all by direct enumeration or direct
construction. `manifests/checks_manifest.json` is regenerated fresh
on every gate run and compared byte-for-byte against what's committed
-- if a change to the checks isn't accompanied by a matching manifest
commit, the gate fails on purpose.

FORCED means "checked completely on the carrier as stated." It does
not mean "true of every possible carrier," and the book says so
explicitly at the point where that distinction matters.

## Rebuilding the PDF

`source.html` is the book's actual source -- a single HTML file with
an embedded print stylesheet, converted with `wkhtmltopdf`.

```bash
./build.sh
```

## Layout

```
source.html                              the book's source (HTML + CSS)
formal-systems-engineering-workbook.pdf  the built book
workbook_verified.py                     every number in the book, tested
tests/run.py                             the gate
manifests/checks_manifest.json           sealed, regenerated-and-diffed each run
```

## License

CC BY-NC 4.0. Free for educational use with attribution.
