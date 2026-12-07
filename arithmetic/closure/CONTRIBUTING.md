# Contributing

## The rules that are not negotiable

1. **Every claim needs a falsifier.** `Claim.__init__` raises without one. Not
   a lint — a constructor failure. If you cannot say what would overturn it,
   it is not a claim.

2. **Never assert a tier.** Tiers are computed from `discharged / scope`. The
   gate recomputes all of them and fails the build if any was written by hand.

3. **Declare your scope.** Sampling against an undeclared scope has coverage
   zero and earns nothing, no matter how many samples. The scope declaration is
   not bookkeeping — it is what converts effort into evidence.

4. **Never write a summary that is not a function of its checks.** A verdict
   line that does not read its own results is a reification with a print
   statement.

5. **Carry refutations.** A conjecture that died stays in the record with the
   evidence that killed it. Silent deletion is load erasure.

## Adding a suite

```python
from claims import Suite

def audit():
    S = Suite("NAME", __file__)
    S.add(text, held, discharged, scope, scope_declared, falsifier, cut)
    S.nonclaim("NOT claimed: ...")
    return S
```

Then add it to `SUITES` in `tests/run.py`, run the module once to write its
manifest, and commit the manifest. The gate enforces byte-parity from then on.

## What will be rejected

- A claim whose tier was chosen rather than computed.
- A result quoted without its cut.
- A bare numeral in a result. Values carry their closure or they are reified.
- A moral framing of a mechanism. Systems have load distributions, not virtues.
