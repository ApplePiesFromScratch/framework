"""
FORKS — the reading ladder.

At every cut the state may be read BEFORE the step, AFTER it, or in the
MIDDLE. The readings disagree, and the disagreement measures what a single
reading throws away.

    one reading     a value, with no indication of how wrong it is
    two readings    a bracket the true value lies inside
    three readings  a bracket exact through cubic, with a forced weight

SCOPE, which is the specification and not a caveat:

    the two-fork mean is exact for CONSTANT and LINEAR integrands only,
      and departs from quadratic onward
    the mid-fork error ratio is exactly -1/2 while the second-order term
      is the sole error; for fourth powers and above it only converges
      toward -1/2 as the step refines

The weight 2/3 is forced by that ratio rather than tuned. It coincides
with Simpson's rule; the route is what differs, not the destination, and
no priority is claimed.

Running this file IS its audit.
"""
from fractions import Fraction as F
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import Suite


def three_forks(d, n, f):
    """Accumulate f over n steps of width d, read three ways."""
    before = during = after = F(0)
    g = F(0)
    for _ in range(n):
        gn = g + d
        before += d * f(g)
        during += d * f((g + gn) / 2)
        after += d * f(gn)
        g = gn
    return before, during, after


CASES = [("g^2", lambda g: g * g, lambda T: T ** 3 / 3),
         ("g^3", lambda g: g * g * g, lambda T: T ** 4 / 4)]
HIGHER = [("g^4", lambda g: g ** 4, lambda T: T ** 5 / 5),
          ("g^5", lambda g: g ** 5, lambda T: T ** 6 / 6)]
GRID = ((F(1, 8), 8), (F(1, 16), 16), (F(1, 32), 32))


def audit():
    S = Suite("FORKS — the reading ladder", __file__)

    # ── two readings bracket ─────────────────────────────────────────
    n_br, ok_br = 0, True
    for _, f, ex in CASES:
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            T = d * n
            n_br += 1
            ok_br &= (min(b, a) <= ex(T) <= max(b, a))
    S.add("TWO READINGS BRACKET THE TRUTH: reading before and after the step "
          "straddle the exact value from opposite sides. A single reading "
          "gives a number with no indication of how wrong it is",
          ok_br, n_br, n_br, True,
          "exhibit a case in scope where the exact value falls outside the "
          "two-fork bracket", "quadratic and cubic, three step sizes")

    # ── the ratio is forced, not fitted ──────────────────────────────
    ratios = set()
    for _, f, ex in CASES:
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            T = d * n
            ratios.add((m - ex(T)) / (((b + a) / 2) - ex(T)))
    forced = (ratios == {F(-1, 2)})
    S.add("THE MID-FORK ERROR RATIO IS EXACTLY MINUS ONE HALF: measured in "
          "exact arithmetic across quadratic and cubic cases at three step "
          "sizes. It was not searched for or tuned — it is a fact about the "
          "three forks",
          forced, len(CASES) * len(GRID), len(CASES) * len(GRID), True,
          "exhibit a quadratic or cubic case in scope with a different "
          "ratio", "two integrands, three step sizes")

    w = F(2, 3)
    n_ex, ok_ex = 0, True
    for _, f, ex in CASES:
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            T = d * n
            n_ex += 1
            ok_ex &= (w * m + (1 - w) * ((b + a) / 2) - ex(T) == 0)
    S.add("THE WEIGHT 2/3 IS FORCED BY THAT RATIO and gives results exact "
          "through cubic. Readers who know numerical methods will recognise "
          "Simpson's rule; arriving at a known-correct method by an "
          "independent route is confirmation, and no priority is claimed",
          ok_ex, n_ex, n_ex, True,
          "exhibit a cubic-or-lower case in scope where the weight 2/3 is "
          "not exact", "two integrands, three step sizes", derived=True)

    # ── scope of the two-fork mean ───────────────────────────────────
    lin_exact = True
    for f, ex in ((lambda g: F(1), lambda T: T), (lambda g: g, lambda T: T * T / 2)):
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            if (b + a) / 2 - ex(d * n) != 0:
                lin_exact = False
    quad_fails = False
    for _, f, ex in CASES[:1]:
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            if (b + a) / 2 - ex(d * n) != 0:
                quad_fails = True
    S.add("THE TWO-FORK MEAN IS EXACT ONLY THROUGH LINEAR: exact for "
          "constant and linear integrands, and it departs from quadratic "
          "onward. This is the scope of the method",
          lin_exact and quad_fails, 2 + len(GRID), 2 + len(GRID), True,
          "exhibit a quadratic integrand where the two-fork mean is exact",
          "constant and linear versus quadratic")

    # ── scope of the -1/2 ratio ──────────────────────────────────────
    higher = set()
    for _, f, ex in HIGHER:
        for d, n in GRID:
            b, m, a = three_forks(d, n, f)
            T = d * n
            higher.add((m - ex(T)) / (((b + a) / 2) - ex(T)))
    not_universal = (F(-1, 2) not in higher)
    S.add("THE RATIO IS EXACT ONLY WHILE THE SECOND-ORDER TERM LEADS: for "
          "fourth and fifth powers it is not exactly minus one half, only "
          "converging toward it as the step refines. There is no universal "
          "correction term",
          not_universal, len(HIGHER) * len(GRID), len(HIGHER) * len(GRID),
          True, "exhibit a fourth or fifth power case in scope whose ratio "
          "is exactly minus one half", "two higher integrands, three sizes")
    S.seal({"stage": "forks", "ratio": str(sorted(ratios)[0]),
            "higher_ratios": len(higher)})

    S.nonclaim("NOT claimed: that there is a universal correction term. "
               "The ratio is regime-bounded, as stated above.")
    S.nonclaim("NOT claimed: that each extra fork is free. More readings "
               "cost more computation; where you stop is a budget decision.")
    S.nonclaim("NOT claimed: any priority for the weight 2/3. It coincides "
               "with Simpson's rule and the route, not the destination, is "
               "what is new here.")
    return S


if __name__ == "__main__":
    S = audit()
    S.report()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "manifests", "forks_manifest.json"), "w") as f:
        json.dump(S.manifest(), f, indent=2, sort_keys=True)
    sys.exit(1 if S.failed() else 0)
