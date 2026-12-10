# dras-calculus

**A calculus in which a rate is a ratio, nothing varies alone, and values carry
what they cost.**

```
BUILD PASSED
suites 4   claims 15   composite verdict: FORCED-on-cut
no overclaim : yes    refutations carried : True
```

Stdlib only. Python 3.8+. Exact rational arithmetic throughout. Running any file
**is** its audit.

---

## The removal

Standard calculus has an independent variable, imagined to vary on its own. This
one does not, because there is no background to vary against — there is one
situation, cut into a pattern `P` and a gradient `G`, and **G is whatever was
isolated in order to speak about P**.

Three consequences, all checked:

| result | how |
|---|---|
| **the chain rule is cancellation** | the shared channel is on the top of one ratio and the bottom of the other |
| **the product rule falls out of load combination** | not a separate theorem |
| **absolute reconfiguration is gauge** | rescale every channel by any factor and every rate is unchanged |

That third one is load-bearing. If nothing varies on its own there can be **no
fact about how fast something reconfigures in itself**, and the formalism forces
exactly that. A formalism forcing the thing it asserts is the best evidence
available that the assertion was doing work.

---

## The FTC is telescoping

```
(p1-p0) + (p2-p1) + (p3-p2)  =  p3 - p0
```

Every intermediate term appears once positively and once negatively. **Exact, no
limit taken** — verified over 552,300 cuts including ragged non-monotone spacing.

The deepest theorem in the subject should be the most obvious statement in it
once the framing is right.

---

## The channel standard calculus dropped

Five paths, same endpoints, same net change:

```
path          net   carried load
direct         10             20
gentle         10             20
overshoot      10             40
backtrack      10             40
oscillating    10             72
```

Magnitude is path-independent. **Carried load is not.** Vented load equals twice
the excess travel, so load returns only where the path reverses — and the
least-load path is exactly the non-reversing one, verified over 66,429 paths.

The outputs agree with the state-function / path-function split thermodynamics
records: net change set by the endpoints, carried cost set by the route. The
primitives differ. Thermodynamics takes energy as a state of a system and heat
and work as transfers along a process; here magnitude and load are both readings
of one propagation, counted path by path. Agreeing outputs leave two accounts.

---

## The reading ladder, and where it stops

The mid-fork error ratio is exactly **−1/2** for quadratic and cubic, which
*forces* the weight **2/3**, exact through cubic. The weight agrees with the
midpoint weight of Simpson's rule on every polynomial through cubic. Simpson's
rule starts from an integral over the reals, approximated by a fitted parabola;
here the weight is forced by the error ratio between forks, with no integral or
real line posited. The weights agree; the methods stay two.

**Scope, which is the specification and not a caveat:**

- the two-fork mean is exact for **constant and linear** integrands only
- the −1/2 ratio holds exactly **while the second-order term is the sole
  error**; for fourth powers and above it only converges toward −1/2

There is no universal correction term. The gate fails the build if either bound
goes unstated.

---

## There are no constants

A constant is a ratio whose context-dependence has fallen below your resolution.
So `constants.py` produces **intervals carrying their cut**, never numbers.

`e` is not 2.718… — it is a bracket at a stated resolution, and refining the
resolution narrows it and costs more. "As the cut refines" is a load statement
against a budget, not a limit being taken.

---

## Run it

```bash
python cuts.py          # rates as ratios; chain rule, product rule, gauge
python accumulation.py  # FTC by telescoping; the cost channel
python forks.py         # the reading ladder, and both refutations
python constants.py     # intervals carrying their cut
python tests/run.py     # the gate
```
