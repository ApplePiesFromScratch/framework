"""
CUTS — the calculus in which a rate is a ratio and nothing varies alone.
==========================================================================
Standard calculus has an independent variable, imagined to vary on its
own. This calculus does not, because there is no background to vary
against: there is one situation, cut into a pattern P and a gradient G,
and G is whatever was isolated in order to speak about P.

So a rate is always a COMPARISON of two reconfigurations, never a property
one thing has. Three consequences follow and all three are checked here:

  the chain rule is CANCELLATION, not a theorem about composition
  the product rule falls out of LOAD COMBINATION
  absolute reconfiguration is GAUGE — unobservable, carrying no information

That third one is the load-bearing result. If nothing varies on its own,
there can be no fact about how fast something reconfigures in itself. The
formalism forces exactly that, which is the best evidence available that
the no-background claim was doing real work rather than decorating.

Running this file IS its audit.
"""
from fractions import Fraction as F
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import Suite


class Pattern:
    """A patterning with a reconfiguration channel. The channel value alone
    is NOT observable — only ratios between channels are."""
    __slots__ = ("v", "r")

    def __init__(self, v, r):
        self.v, self.r = F(v), F(r)

    def __mul__(s, o):
        return Pattern(s.v * o.v, s.r * o.v + s.v * o.r)

    def __add__(s, o):
        return Pattern(s.v + o.v, s.r + o.r)

    def __repr__(s):
        return f"<v={s.v} r={s.r}>"


def rate(P, G):
    """P / G. Not an operator applied to P — a ratio of reconfigurations
    under a shared cut."""
    return P.r / G.r


def rescale(P, k):
    """Change the gauge: multiply every channel by k. Rates must not move."""
    return Pattern(P.v, P.r * k)


def audit():
    S = Suite("CUTS — rates as ratios", __file__)

    H = Pattern(2, 3)
    G = H * H
    Q = G * G

    # chain rule
    n_chain = ok_chain = 0
    ok_chain = True
    for a, b in ((2, 3), (5, 7), (1, 4), (9, 2), (3, 3)):
        h = Pattern(a, b)
        g = h * h
        q = g * g
        n_chain += 1
        ok_chain &= (rate(q, g) * rate(g, h) == rate(q, h))
    S.add("THE CHAIN RULE IS CANCELLATION: the shared channel appears on the "
          "top of one ratio and the bottom of the other and cancels. It is "
          "not a theorem about composing functions — it is arithmetic on "
          "ratios that share a cut",
          ok_chain, n_chain, n_chain, True,
          "exhibit two cuts sharing a channel whose ratios do not cancel",
          "five nested triples")

    # product rule
    n_prod, ok_prod = 0, True
    for (a, b), (c, d) in (((3, 5), (7, 2)), ((1, 1), (2, 3)),
                           ((4, 9), (6, 5)), ((2, 7), (3, 1))):
        A, B = Pattern(a, b), Pattern(c, d)
        n_prod += 1
        ok_prod &= (rate(A * B, G) == A.v * rate(B, G) + B.v * rate(A, G))
    S.add("THE PRODUCT RULE FALLS OUT OF LOAD COMBINATION: combining two "
          "patterns combines their channels, and the Leibniz form is what "
          "that arithmetic gives. It is not a separate theorem",
          ok_prod, n_prod, n_prod, True,
          "exhibit two patterns whose combined channel differs from the "
          "Leibniz form", "four pattern pairs")

    # gauge
    n_gauge, ok_gauge = 0, True
    for k in (F(17, 5), F(1, 3), F(7), F(-2)):
        n_gauge += 1
        ok_gauge &= (rate(rescale(Q, k), rescale(G, k)) == rate(Q, G))
    S.add("ABSOLUTE RECONFIGURATION IS GAUGE: rescaling every channel by any "
          "factor leaves every rate unchanged, so the channel value alone "
          "carries no information. There is no fact about how fast "
          "something reconfigures in itself — only how it compares to what "
          "it was cut against",
          ok_gauge, n_gauge, n_gauge, True,
          "exhibit a uniform rescaling of channels that changes a rate",
          "four rescaling factors")

    S.nonclaim("NOT claimed: that the cut is priced. Choosing what to "
               "measure against is the floor and is not derived.")
    S.nonclaim("NOT claimed: that standard calculus is wrong. It picks a "
               "variable and treats it as privileged, which is a good "
               "working choice. The claim is narrower: that it is a choice.")
    S.nonclaim("NOT claimed: that these results hold past the enumerated "
               "cases. Each was checked over a stated finite set.")
    return S


if __name__ == "__main__":
    S = audit()
    S.report()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "manifests", "cuts_manifest.json"), "w") as f:
        json.dump(S.manifest(), f, indent=2, sort_keys=True)
    sys.exit(1 if S.failed() else 0)
