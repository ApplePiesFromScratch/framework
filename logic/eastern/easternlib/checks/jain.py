"""checks.jain — अनेकान्तवाद carriers.

The formal crown here: syat is a rider operator — the standpoint
index every Jain assertion must carry — and the saptabhangi is the
COMPLETE algebra of rider-indexed assertion over three primitive
answer-modes, including the fusion-failure mode avaktavya. Dropping
the syat rider is what manufactures the contradiction; keeping it is
what blocks explosion. The seven are 2^3 - 1, exactly."""
from __future__ import annotations
import itertools
from ..core import check

# canonical naya polarity: the pot IS via its own substance/place/
# time/state; IS NOT via another's (svadravya... asti; paradravya...
# nasti). Standpoints and the pot's valuation:
NAYAS = ("sva-dravya", "sva-ksetra", "sva-kala", "sva-bhava",
         "para-dravya", "para-ksetra", "para-kala", "para-bhava")
POT = {n: n.startswith("sva") for n in NAYAS}     # asti at own-aspects


def profile(valuation, modes):
    """A predication employs a subset of the three primitive modes:
      A — assert-at-some-standpoint      (needs an asti standpoint)
      N — deny-at-some-standpoint        (needs a nasti standpoint)
      V — demand ONE unparameterized token for the whole family
          (sahaarpita fusion; on a non-constant family the answer is
          avaktavya — the fusion fails, and the failure is the value)
    Returns the predication's realizability and rendered form."""
    has_T = any(valuation.values())
    has_F = not all(valuation.values())
    nonconstant = has_T and has_F
    ok = (("A" not in modes or has_T)
          and ("N" not in modes or has_F)
          and ("V" not in modes or nonconstant))
    return ok


@check("saptabhangi_seven_exact")
def _():
    # the seven bhangas = the nonempty subsets of the three modes —
    # and on the canonical own/other naya structure, every one of the
    # seven is realizable and they are pairwise distinct.
    modes = ["A", "N", "V"]
    subsets = [frozenset(s) for r in (1, 2, 3)
               for s in itertools.combinations(modes, r)]
    seven = len(subsets) == 7 and len(set(subsets)) == 7
    realizable = all(profile(POT, s) for s in subsets)
    # order them as the tradition does and name them:
    canon = [frozenset("A"), frozenset("N"), frozenset("AN"),
             frozenset("V"), frozenset("AV"), frozenset("NV"),
             frozenset("ANV")]
    matches = set(canon) == set(subsets)
    # a constant family (a standpointless tautology) realizes fewer:
    const = {n: True for n in NAYAS}
    degenerate = [s for s in subsets if profile(const, s)]
    return seven and realizable and matches \
        and degenerate == [frozenset("A")], "FORCED", \
        ("syad asti / syan nasti / syad asti nasti / syad avaktavyam / "
         "and the three avaktavya-combinations: exactly the 2^3 - 1 = "
         "7 nonempty subsets of {assert, deny, fuse}, all seven "
         "realizable on the canonical sva/para naya structure "
         "(svadravyena asti, paradravyena nasti), pairwise distinct — "
         "and on a degenerate constant family only ONE bhanga "
         "survives: the sevenfold structure is exactly the signature "
         "of genuine standpoint-dependence")


@check("saptabhangi_successive_vs_simultaneous")
def _():
    # bhanga 3 (kramaarpita: both, SUCCESSIVELY) and bhanga 4
    # (sahaarpita: both, SIMULTANEOUSLY -> avaktavya) are different
    # predications. Any single-valuation semantics (e.g. mapping to
    # Belnap's FOUR) must collapse them: 7 profiles into 4 values has
    # no injection (pigeonhole), and specifically 3 and 4 agree on
    # every standpoint-extensional fact while differing only in mode.
    b3, b4 = frozenset("AN"), frozenset("V")
    same_extensional = (any(POT.values()), not all(POT.values()))
    injective_into_four = 7 <= 4
    return (b3 != b4 and same_extensional == (True, True)
            and not injective_into_four), "FORCED", \
        ("bhanga 3 and bhanga 4 have identical standpoint-extensional "
         "content (some asti, some nasti) and differ ONLY in mode "
         "(successive vs simultaneous) — a distinction no single-"
         "valuation semantics can carry, and 7 profiles admit no "
         "injection into 4 values: avaktavya is not Belnap's B; the "
         "Jains separated the gap-style fusion-failure from the glut "
         "and refused to mint the glut")


@check("syat_rider_blocks_explosion")
def _():
    # drop the syat rider and asti+nasti explode classically; keep it
    # and the pair is consistent because the tokens are DIFFERENT
    # claims: (P, at-s1) and (not-P, at-s2). Mechanized with the modus
    # engine semantics in miniature:
    unparameterized = [("pot-exists", True), ("pot-exists", False)]
    exploded = any(a[0] == b[0] and a[1] != b[1]
                   for a in unparameterized for b in unparameterized)
    parameterized = [("pot-exists", "sva-dravya", True),
                     ("pot-exists", "para-dravya", False)]
    clash = any(a[0] == b[0] and a[1] == b[1] and a[2] != b[2]
                for a in parameterized for b in parameterized)
    # and the rider is CONSERVED: fusing the two parameterized claims
    # into one unparameterized token is exactly the move the doctrine
    # names avaktavya — refused, not performed:
    fusable = len({v for _, _, v in parameterized}) == 1
    return exploded and not clash and not fusable, "FORCED", \
        ("without the standpoint rider, asti+nasti is a direct "
         "contradiction (explosion available); with syat carried, the "
         "two assertions are distinct rider-indexed tokens and no "
         "clash exists at any standpoint; the fusion into a single "
         "unparameterized token is impossible (non-constant family) — "
         "avaktavya IS the refusal of that detachment. syat = "
         "mandatory rider conservation, kathancit not 'maybe'")
