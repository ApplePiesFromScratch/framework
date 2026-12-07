"""
CONSTANTS — there aren't any. Values carry the cut that produced them.
==========================================================================
A constant is a ratio whose context-dependence has fallen below the
resolution you are working at. It is not a fact that holds everywhere; it
is a variation you cannot currently see.

So this module produces no numbers. It produces INTERVALS, each carrying
the cut it came from. `e` is not 2.718...; it is a bracket at a stated
resolution, and refining the resolution narrows the bracket and costs more.

Running this file IS its audit.
"""
from fractions import Fraction as F
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import Suite


def forward(n):
    """Reconfiguration read from where you were: undershoots."""
    return (1 + F(1, n)) ** n


def backward(n):
    """Reconfiguration read from where you arrive: overshoots."""
    return 1 / ((1 - F(1, n)) ** n)


def e_bracket(n):
    return forward(n), backward(n)


def root_bracket(v, iters):
    """The two readings of 'p times what gives v': p and v/p straddle."""
    v = F(v)
    p = F(v)
    out = []
    for _ in range(iters):
        other = v / p
        out.append((min(p, other), max(p, other)))
        p = (p + other) / 2          # the two-fork mean refines
    return out


def audit():
    S = Suite("CONSTANTS — intervals carrying their cut", __file__)
    NS = (2, 8, 64, 512, 4096)

    mono_f = all(forward(a) < forward(b) for a, b in zip(NS, NS[1:]))
    mono_b = all(backward(a) > backward(b) for a, b in zip(NS, NS[1:]))
    straddle = all(forward(n) < backward(n) for n in NS)
    S.add("e IS AN INTERVAL, NOT A NUMBER: the forward reading increases, "
          "the backward reading decreases, and they straddle at every "
          "resolution. What the mechanism produces is a bracket carrying "
          "its cut — collapsing it to a decimal drops exactly the thing "
          "that made it derivable",
          mono_f and mono_b and straddle, len(NS), len(NS), True,
          "exhibit a resolution where the forward reading exceeds the "
          "backward one, or where either loses monotonicity",
          f"n in {NS}")

    widths = [float(backward(n) - forward(n)) for n in NS]
    shrinks = all(a > b for a, b in zip(widths, widths[1:]))
    S.add("REFINING THE CUT NARROWS THE BRACKET, AND COSTS MORE: the width "
          "strictly decreases as resolution increases. 'Converging' here is "
          "a statement about a budget against a resolution, not a limit "
          "being taken", shrinks, len(NS) - 1, len(NS) - 1, True,
          "exhibit consecutive resolutions where the bracket widens",
          f"n in {NS}")

    n_r, ok_r = 0, True
    for v in (2, 3, 10):
        rows = root_bracket(v, 5)
        for lo, hi in rows:
            n_r += 1
            ok_r &= (lo * lo <= v <= hi * hi)
        for i in range(len(rows) - 1):
            ok_r &= ((rows[i][1] - rows[i][0]) > (rows[i + 1][1] - rows[i + 1][0]))
    S.add("ROOTS STRADDLE TOO: the two readings of 'p times what gives v' "
          "are p and v/p, they bracket the root at every iterate, and the "
          "two-fork mean refines. This is the same fork structure as the "
          "integration ladder, not a separate technique",
          ok_r, n_r, n_r, True,
          "exhibit an iterate where the bracket fails to straddle or fails "
          "to narrow", "three values, five iterates each")
    # The exact rational bracket at n=4096 runs to thousands of digits --
    # representational load, and a real budget limit. The seal records
    # float bounds and the resolution that produced them, which is the
    # honest object: an interval with its cut, not a bare number.
    lo, hi = e_bracket(512)
    S.seal({"stage": "constants", "resolution": 512,
            "bracket": [f"{float(lo):.12f}", f"{float(hi):.12f}"]})

    S.nonclaim("NOT claimed: that e does not exist. It is claimed that what "
               "this mechanism produces is an interval with a stated cut, "
               "and that quoting a bare decimal drops the cut.")
    S.nonclaim("NOT claimed: that these brackets are the tightest "
               "available. They are what the two readings give.")
    S.nonclaim("NOT claimed: that 'as the cut refines' is a limit. It is a "
               "load statement against a resolution.")
    return S


if __name__ == "__main__":
    S = audit()
    S.report()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "manifests", "constants_manifest.json"), "w") as f:
        json.dump(S.manifest(), f, indent=2, sort_keys=True)
    sys.exit(1 if S.failed() else 0)
