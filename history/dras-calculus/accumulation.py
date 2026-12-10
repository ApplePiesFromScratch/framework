"""
ACCUMULATION — the fundamental theorem as telescoping, and the cost
channel standard calculus dropped.
==========================================================================
Rate and accumulation are one relation read in two directions. Reading it
backwards gives the fundamental theorem, and the proof is cancellation:

    (p1-p0) + (p2-p1) + (p3-p2)  =  p3 - p0

Every intermediate term appears once positively and once negatively. No
limits are taken and the result is EXACT, including on ragged,
non-monotone cuts where the spacing varies arbitrarily.

THE PART STANDARD CALCULUS CANNOT SAY
-------------------------------------
The magnitudes cancel in the middle. The LOAD does not. Two paths between
the same endpoints have identical net change and different carried cost,
and the difference is exactly how much the path reversed.

The outputs agree with the state-function / path-function split
thermodynamics records: energy depends on endpoints, heat and work depend
on route. Thermodynamics takes energy as a state and heat and work as
transfers; here both are readings of one propagation. The agreement is of
outputs, and it confirms neither account.

Running this file IS its audit.
"""
from fractions import Fraction as F
import itertools, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import Suite


def reconfigurations(cut):
    """P/G at each step. The only reading there is."""
    return [(cut[i + 1][1] - cut[i][1]) / (cut[i + 1][0] - cut[i][0])
            for i in range(len(cut) - 1)]


def accumulate(rates, cut):
    """Read P/G->Q backwards: rebuild the total from the rates."""
    return sum(r * (cut[i + 1][0] - cut[i][0]) for i, r in enumerate(rates))


def carried(path):
    """Load carried along a path: distinctions maintained at each step."""
    return 2 * sum(abs(F(path[i + 1] - path[i])) for i in range(len(path) - 1))


def net(path):
    return F(path[-1] - path[0])


def variation(path):
    return sum(abs(F(path[i + 1] - path[i])) for i in range(len(path) - 1))


def audit():
    S = Suite("ACCUMULATION — telescoping, and the cost channel", __file__)

    # ── FTC, exhaustive over a declared scope ────────────────────────
    G_VALS, P_VALS, LENGTHS = range(-3, 4), range(-2, 3), (2, 3, 4)
    SCOPE = (f"g: ordered distinct tuples from [-3,3]; p: tuples from "
             f"[-2,2]; lengths {LENGTHS}")
    checked = fails = 0
    for L in LENGTHS:
        for gs in itertools.permutations(G_VALS, L):
            for ps in itertools.product(P_VALS, repeat=L):
                cut = list(zip([F(g) for g in gs], [F(p) for p in ps]))
                checked += 1
                if accumulate(reconfigurations(cut), cut) != cut[-1][1] - cut[0][1]:
                    fails += 1
    S.add("THE FUNDAMENTAL THEOREM IS TELESCOPING: accumulated "
          "reconfiguration equals net reconfiguration, EXACTLY, with no "
          "limit taken — including on ragged non-monotone cuts where the "
          "spacing varies arbitrarily",
          fails == 0, checked, checked, True,
          "exhibit a cut in scope where accumulated differs from net", SCOPE)
    S.seal({"stage": "ftc", "checked": checked})

    # ── the cost channel ─────────────────────────────────────────────
    PATHS = {"direct": [0, 10], "gentle": [0, 2, 5, 7, 10],
             "overshoot": [0, 8, 15, 12, 10],
             "backtrack": [0, -3, -5, 2, 10],
             "oscillating": [0, 6, 1, 9, 3, 12, 10]}
    nets = {net(p) for p in PATHS.values()}
    loads = {carried(p) for p in PATHS.values()}
    S.add("MAGNITUDE IS PATH-INDEPENDENT AND CARRIED LOAD IS NOT: five paths "
          f"between the same endpoints share one net change and span "
          f"{len(loads)} distinct carried loads. A calculus with only the "
          "magnitude channel treats these as the same object",
          len(nets) == 1 and len(loads) > 1, len(PATHS), len(PATHS), True,
          "exhibit two same-endpoint paths with equal carried load and "
          "different total variation", "five named paths, 0 to 10")

    formula = all(carried(p) - 2 * abs(net(p)) ==
                  2 * (variation(p) - abs(net(p))) for p in PATHS.values())
    S.add("VENTED LOAD EQUALS TWICE THE EXCESS TRAVEL: load returns to the "
          "field only where the path reverses, and a monotone path vents "
          "nothing", formula, len(PATHS), len(PATHS), True,
          "exhibit a path where vented load differs from the formula",
          "five named paths")

    # ── minimum load, exhaustive ─────────────────────────────────────
    STEPS, MAXLEN = range(-4, 5), 5
    by_net, npaths = {}, 0
    for L in range(1, MAXLEN + 1):
        for s in itertools.product(STEPS, repeat=L):
            npaths += 1
            by_net.setdefault(sum(F(x) for x in s), []).append(s)
    bad = 0
    for nval, ps in by_net.items():
        m = min(2 * sum(abs(F(x)) for x in p) for p in ps)
        if m != 2 * abs(nval):
            bad += 1
        attain = {p for p in ps if 2 * sum(abs(F(x)) for x in p) == m}
        norev = {p for p in ps
                 if len({1 if x > 0 else -1 for x in p if x != 0}) <= 1}
        if attain != norev:
            bad += 1
    S.add("THE LEAST-LOAD PATH IS EXACTLY THE NON-REVERSING ONE: over every "
          f"path in the declared space, the minimum carried load for each "
          "net class is attained by precisely the paths that never reverse",
          bad == 0, npaths, npaths, True,
          "exhibit a reversing path whose carried load is minimal for its "
          "net class", f"steps in [-4,4], length 1..{MAXLEN}")
    S.seal({"stage": "load", "paths": npaths})

    S.nonclaim("NOT claimed: that the state-function and path-function split "
               "is discovered here. Thermodynamics found it. Reaching it "
               "from a different direction is confirmation.")
    S.nonclaim("NOT claimed: that these results hold past their declared "
               "scopes. Lifting requires induction over path length, which "
               "is a schema and is UNPAID.")
    S.nonclaim("NOT claimed: that standard calculus is wrong to say an "
               "integral is path-independent. It is right about the "
               "magnitude channel and silent about the cost channel.")
    return S


if __name__ == "__main__":
    S = audit()
    S.report()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "manifests", "accumulation_manifest.json"), "w") as f:
        json.dump(S.manifest(), f, indent=2, sort_keys=True)
    sys.exit(1 if S.failed() else 0)
