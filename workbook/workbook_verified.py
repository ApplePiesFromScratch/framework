"""workbook_verified.py: every number in the Formal Systems Engineering workbook, tested.

Each check is the workbook's own demonstration, run: enumeration over a listed V, or a direct construction, in exact
fractions. CHECKS holds (name, passed, tier) in the order tests/run.py seals into manifests/checks_manifest.json.

    python3 workbook_verified.py              every check, printed
    WB_PLANT=not_identity python3 workbook_verified.py
                                              a planted fault (NOT defined as the identity): the Liar checks fail
"""
from __future__ import annotations
import os
from fractions import Fraction as F
from itertools import product

PLANT = os.environ.get("WB_PLANT", "")
HALF = F(1, 2)
V2 = (F(0), F(1))
V3 = (F(0), HALF, F(1))


def NOT(a):
    return a if PLANT == "not_identity" else 1 - a


def AND_min(a, b): return min(a, b)
def AND_prod(a, b): return a * b
def OR_max(a, b): return max(a, b)
def IMPLIES(a, b): return OR_max(NOT(a), b)
def AND_luk(a, b): return max(F(0), a + b - 1)
def OR_luk(a, b): return min(F(1), a + b)


def closed(op, V):
    return all(op(a, b) in V for a, b in product(V, V))


def liar(V):
    return [v for v in V if v == NOT(v)]


# ── Module 1: two values ─────────────────────────────────────────────────────────────────────────────────────────────
def m1_agree_on_v2():
    return all(AND_min(a, b) == AND_prod(a, b) for a, b in product(V2, V2))

def m1_closure_min(): return closed(AND_min, V2)
def m1_closure_prod(): return closed(AND_prod, V2)
def m1_lnc(): return all(AND_min(a, NOT(a)) == 0 for a in V2)
def m1_lem(): return all(OR_max(a, NOT(a)) == 1 for a in V2)
def m1_dn(): return all(NOT(NOT(a)) == a for a in V2)

def m1_implies():
    table = {(a, b): IMPLIES(a, b) for a, b in product(V2, V2)}
    return table == {(0, 0): 1, (0, 1): 1, (1, 0): 0, (1, 1): 1}


# ── Module 2: a third value ──────────────────────────────────────────────────────────────────────────────────────────
def m2_closure_prod_leaks(): return not closed(AND_prod, V3) and AND_prod(HALF, HALF) == F(1, 4)
def m2_closure_min_holds(): return closed(AND_min, V3)
def m2_lnc_fails(): return [a for a in V3 if AND_min(a, NOT(a)) != 0] == [HALF]
def m2_lem_fails(): return [a for a in V3 if OR_max(a, NOT(a)) != 1] == [HALF]
def m2_dn_survives(): return all(NOT(NOT(a)) == a for a in V3)
def m2_liar_v2_empty(): return liar(V2) == []
def m2_liar_v3_half(): return liar(V3) == [HALF]

def m2_lukasiewicz_closes_and_lem_holds():
    return closed(AND_luk, V3) and closed(OR_luk, V3) and all(OR_luk(a, NOT(a)) == 1 for a in V3)


# ── Module 3: numbers ────────────────────────────────────────────────────────────────────────────────────────────────
def is_field(n):
    return all(any((a * b) % n == 1 for b in range(1, n)) for a in range(1, n))

def m3_fields_primes_only():
    return {n for n in range(2, 11) if is_field(n)} == {2, 3, 5, 7}

def m3_naturals_dont_close_sub():
    leaves = [(a, b) for a in range(21) for b in range(21) if a - b < 0]
    return (0, 1) in leaves and (3, 5) in leaves

def roots(n): return {x for x in range(n) if (x * x + 1) % n == 0}
def m3_roots_mod5(): return roots(5) == {2, 3}
def m3_roots_mod3_empty(): return roots(3) == set()


# ── Module 4: readings ───────────────────────────────────────────────────────────────────────────────────────────────
class Theta(Exception):
    """A named refusal: a rate against a bottom whose rate slot is 0 has nothing to divide by."""


class Pattern:
    def __init__(s, v, r): s.v, s.r = F(v), F(r)
    def __mul__(s, o): return Pattern(s.v * o.v, s.r * o.v + s.v * o.r)
    def __add__(s, o): return Pattern(s.v + o.v, s.r + o.r)


def rate(top, bottom):
    if bottom.r == 0:
        raise Theta("dead isolator: bottom.r == 0")
    return top.r / bottom.r


def m4_gauge_invariant():
    out = []
    for k in (F(1), F(2), HALF, F(10), F(1, 3)):
        x = Pattern(3, k)
        out.append(rate(x * x, x))
    return out == [6] * 5

def m4_collision_exact():
    a = Pattern(3, 1) * Pattern(3, 1)            # x^2 at x = 3, seed 1
    b = Pattern(3, 0) * Pattern(3, 2)            # 3x at x = 3, seed 2
    return (a.v, a.r) == (b.v, b.r) == (9, 6)

def m4_chain_cancels():
    x = Pattern(2, 1)
    u = x + Pattern(1, 0)
    y = u * u
    return rate(y, x) == rate(y, u) * rate(u, x) == 6

def m4_dead_isolator_refuses():
    try:
        rate(Pattern(3, 1), Pattern(3, 0))
    except Theta:
        return True
    return False

def m4_ops_to_six():
    ops = [0]
    def mul(a, b): ops[0] += 1; return a * b
    def add(a, b): ops[0] += 1; return a + b
    def div(a, b): ops[0] += 1; return a / b
    v, r = F(3), F(1)
    mul(v, v); t1, t2 = mul(r, v), mul(v, r)
    value = div(add(t1, t2), r)
    return ops[0] == 5 and value == 6


ORDER = [m1_agree_on_v2, m1_closure_min, m1_lnc, m1_lem, m1_dn, m2_closure_prod_leaks, m2_closure_min_holds,
         m2_lnc_fails, m2_lem_fails, m2_dn_survives, m2_liar_v2_empty, m2_liar_v3_half,
         m2_lukasiewicz_closes_and_lem_holds, m3_fields_primes_only, m3_naturals_dont_close_sub, m3_roots_mod5,
         m3_roots_mod3_empty, m1_closure_prod, m1_implies, m4_gauge_invariant, m4_collision_exact, m4_chain_cancels,
         m4_dead_isolator_refuses, m4_ops_to_six]

CHECKS = [(fn.__name__, bool(fn()), "FORCED") for fn in ORDER]

if __name__ == "__main__":
    for name, ok, tier in CHECKS:
        print("  [%-7s] %-40s %s" % (tier, name, "PASS" if ok else "FAIL"))
    n = sum(ok for _, ok, _ in CHECKS)
    print("\n  %d/%d checks passed  %s" % (n, len(CHECKS), "ALL PASS" if n == len(CHECKS) else "FAIL"))
