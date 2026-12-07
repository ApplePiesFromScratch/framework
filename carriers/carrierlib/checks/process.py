"""Checks for the generated atlas section. Fast, listed V only."""
from fractions import Fraction as F
from itertools import product

from ..core import check


@check("proc_gauge_six")
def _():
    def rate_xx(seed):
        v, r = F(3), F(seed)
        yv, yr = v * v, r * v + v * r
        return yr / r
    seeds = (1, 2, F(1, 2), 10, F(1, 3))
    ok = all(rate_xx(s) == 6 for s in seeds)
    return ok, "FORCED", f"seeds {list(map(str, seeds))} all give 6"


@check("proc_ops_tape")
def _():
    # pair: isolate x = (3; 1), mix it with itself, read the rate against x. Operations counted as they run.
    ops = [0]
    def mul(a, b): ops[0] += 1; return a * b
    def add(a, b): ops[0] += 1; return a + b
    x = (F(3), F(1))
    y = (mul(x[0], x[0]), add(mul(x[1], x[0]), mul(x[0], x[1])))
    pair_val = y[1] / x[1]; ops[0] += 1
    pair_ops = ops[0]
    # school: (3+h)^2-9 / h at h=1/2 -> 13/2
    h = F(1, 2)
    school_val = ((F(3) + h) ** 2 - F(9)) / h
    ok = pair_val == 6 and pair_ops == 5 and school_val == F(13, 2)
    return ok, "FORCED", f"pair ops={pair_ops} val={pair_val}; school val={school_val}"


@check("proc_dead_isolator")
def _():
    # the framework's rate: the top's rate slot over the bottom's; a still bottom answers theta, a named refusal.
    # (Not Python's ZeroDivisionError: an exception is the host language refusing, not the reading.)
    THETA = "theta"
    def rate(top, bottom):
        return THETA if bottom[1] == 0 else top[1] / bottom[1]
    still = rate((F(6), F(2)), (F(3), F(0)))
    moving = rate((F(6), F(2)), (F(3), F(4)))
    return still == THETA and moving == F(1, 2), "FORCED", f"still bottom -> {still}; moving bottom -> {moving}"


@check("proc_collision")
def _():
    xs = (F(3) * F(3), F(1) * F(3) + F(3) * F(1))
    tx = (F(3) * F(3), F(3) * F(2))
    return xs == tx, "FORCED", f"both {xs}"


@check("origin_routes_add81")
def _():
    def padd(a, b):
        if b == 0:
            return a
        return padd(a, b - 1) + 1

    def madd(a, b):
        n = max(a + b, 1) + 1
        return (a + b) % n

    ok = all(madd(a, b) == padd(a, b) for a in range(9) for b in range(9))
    return ok, "FORCED", "81 pairs {0..8}"


@check("origin_numeral_split")
def _():
    readings = {n: 5 % n for n in (3, 7, 12)}
    return len(set(readings.values())) > 1, "FORCED", str(readings)


@check("origin_intruder")
def _():
    class ZL:
        def __init__(self, tag, k):
            self.tag, self.k = tag, k

        def succ(self):
            return ZL(self.tag, self.k + 1)

        def __eq__(self, o):
            return (self.tag, self.k) == (o.tag, o.k)

        def __hash__(self):
            return hash((self.tag, self.k))

    z = ZL("N", 0)
    reach = {z}
    cur = z
    for _ in range(30):
        cur = cur.succ()
        reach.add(cur)
    return ZL("Z", 0) not in reach, "FORCED", "Z-chain not reached from N-0"


@check("modus_k3_mp")
def _():
    V = (0, F(1, 2), 1)
    D = {1}

    def imp(a, b):
        return min(1, 1 - a + b)

    ok = all((b in D) for a in V for b in V if a in D and imp(a, b) in D)
    return ok, "FORCED", "K3 designated {1}, material-ish Luk imp"


@check("modus_lp_mp_dies")
def _():
    # LP designates {1/2,1}, AND=min, NOT=1-v, IMP = OR(NOT a, b)=max(1-a,b)
    D = {F(1, 2), 1}
    a, b = F(1, 2), 0
    imp = max(1 - a, b)
    dies = (a in D) and (imp in D) and (b not in D)
    return dies, "FORCED", f"witness (a,b)=({a},{b}) imp={imp}"


@check("modus_tortoise")
def _():
    # five rounds of adding "A and A->B therefore B" as a premise never yields B
    premises = ["A", "A->B"]
    for _ in range(5):
        premises.append("if " + " and ".join(premises) + " then B")
    return "B" not in premises, "FORCED", f"{len(premises)} tokens, B not among them"


def _frame_stats(nmax=3):
    c = dict(all=0, refl=0, pre=0, eq=0, ser=0, gl=0)
    for n in range(1, nmax + 1):
        pairs = [(i, j) for i in range(n) for j in range(n)]
        for bits in product((0, 1), repeat=n * n):
            R = frozenset(p for p, b in zip(pairs, bits) if b)
            c["all"] += 1
            refl = all((w, w) in R for w in range(n))
            trans = all((a, d) in R for (a, mid) in R for (b, d) in R if b == mid)
            sym = all((b, a) in R for (a, b) in R)
            ser = all(any((w, v) in R for v in range(n)) for w in range(n))
            ir = all((w, w) not in R for w in range(n))
            if refl:
                c["refl"] += 1
            if refl and trans:
                c["pre"] += 1
            if refl and trans and sym:
                c["eq"] += 1
            if ser:
                c["ser"] += 1
            if trans and ir:
                c["gl"] += 1
    return c


@check("modal_frame_counts")
def _():
    c = _frame_stats(3)
    expect = dict(all=530, refl=69, pre=34, eq=8, ser=353, gl=23)
    return c == expect, "FORCED", str(c)


@check("modal_gl_lob_t")
def _():
    # T fails on the 1-world frame with no arrows (GL-shaped: transitive, irreflexive): the box is computed
    def box(R, w, val):
        return all(val[u] for (v, u) in R if v == w)
    R, val = [], {0: False}
    t_fails = box(R, 0, val) and not val[0]
    return t_fails, "FORCED", "n=1 R=[] p=False; box computed true over no arrows; T fails"


@check("modal_s5_split")
def _():
    def dia(R, w, p):
        return any(p[v] for (u, v) in R if u == w)

    loops = frozenset({(0, 0), (1, 1)})
    blob = frozenset({(0, 0), (1, 1), (0, 1), (1, 0)})
    p = {0: False, 1: True}

    def conting(R, w):
        return dia(R, w, p) and dia(R, w, {0: not p[0], 1: not p[1]})

    # simpler: dia p and dia not p
    def conting2(R, w):
        sees_p = any(p[v] for (u, v) in R if u == w)
        sees_np = any(not p[v] for (u, v) in R if u == w)
        return sees_p and sees_np

    loops_c = any(conting2(loops, w) for w in (0, 1))
    blob_c = any(conting2(blob, w) for w in (0, 1))
    return (not loops_c) and blob_c, "FORCED", f"loops={loops_c} blob={blob_c}"


@check("mech_arrivals")
def _():
    # L held fixed (no deposit, no drag): speed C/(C+L) is constant, so arrival over 50 cells is 50(1+L). Exact.
    def time_to(L0, C=F(1), goal=50):
        x, L, t = F(0), F(L0), 0
        while x < goal and t < 10 ** 6:
            x += C / (C + L)
            t += 1
        return t
    got = (time_to(0), time_to(2), time_to(8))
    return got == (50, 150, 450), "FORCED", str(got)


@check("mech_deposit_slows")
def _():
    # the traveler as the mechanism runs it: each step deposits eta*v into L, so it slows itself. Exact.
    def arrive(eta, goal=6, C=F(1)):
        x, L, t = F(0), F(0), 0
        while x < goal and t < 1000:
            v = C / (C + L)
            x += v
            L += eta * v
            t += 1
        return t
    ts = [arrive(e) for e in (F(0), F(1, 10), F(1, 2), F(1))]
    return ts[0] == 6 and all(a < b for a, b in zip(ts, ts[1:])), "FORCED", f"eta 0, 1/10, 1/2, 1 arrive at {ts}"


@check("mech_two_etas")
def _():
    def run(eta, steps=20, C=F(1)):
        x = L = F(0)
        for _ in range(steps):
            v = C / (C + L)
            x += v
            L += eta * v
        return x, L
    a, b = run(F(1, 10)), run(F(1, 2))
    return a != b, "FORCED", f"x after 20 ticks: about {a[0].limit_denominator(1000)} vs {b[0].limit_denominator(1000)} (exact fractions compared)"


@check("eq_collision_priced")
def _():
    # depth-2 readings (value; rate; slot), mixed: a = a1 v2 + 2 r1 r2 + v1 a2
    def mix3(p, q):
        return (p[0] * q[0], p[1] * q[0] + p[0] * q[1], p[2] * q[0] + 2 * p[1] * q[1] + p[0] * q[2])
    x_seed1, x_seed2, three = (F(3), F(1), F(0)), (F(3), F(2), F(0)), (F(3), F(0), F(0))
    sq, lin = mix3(x_seed1, x_seed1), mix3(three, x_seed2)
    xx = {"val": sq[:2], "g": "x2", "slot": sq[2]}
    tx = {"val": lin[:2], "g": "3x", "slot": lin[2]}
    free = xx["val"] == tx["val"]
    mint = xx["g"] == tx["g"]
    slot = xx["slot"] == tx["slot"]
    return free and (not mint) and (not slot), "FORCED", "free merges; mint and slot refuse"


@check("zn_fieldish")
def _():
    def units(n):
        return [a for a in range(1, n) if any((a * b) % n == 1 for b in range(1, n))]
    field = {n for n in range(2, 13) if len(units(n)) == n - 1}
    return field == {2, 3, 5, 7, 11}, "FORCED", f"fieldish Z/n n=2..12: {sorted(field)}"


@check("s3_not_abelian")
def _():
    from itertools import permutations, product
    S3 = list(permutations(range(3)))

    def comp(a, b):
        return tuple(a[b[i]] for i in range(3))

    ab = all(comp(a, b) == comp(b, a) for a, b in product(S3, S3))
    return (not ab) and len(S3) == 6, "FORCED", "S3 order 6 not abelian"


@check("op_min_closed_prod_leaks")
def _():
    from fractions import Fraction as F
    from itertools import product
    V3 = (0, F(1, 2), 1)
    min_ok = all(min(a, b) in V3 for a, b in product(V3, V3))
    prod_ok = all((a * b) in V3 for a, b in product(V3, V3))
    return min_ok and (not prod_ok), "FORCED", "min closed; 1/2*1/2=1/4 leaves"


@check("dna_double_copy")
def _():
    comp = dict(A="T", T="A", C="G", G="C")
    s = "ATGCATGC"
    c = "".join(comp[b] for b in s)
    back = "".join(comp[b] for b in c)
    return back == s, "STIPULATED", f"{s} -> {c} -> {back}"


@check("dna_theta_base")
def _():
    V = set("ACGT")
    return "X" not in V, "STIPULATED", "X not in {A,C,G,T}"


@check("py_plus_refuses_str")
def _():
    try:
        1 + "a"  # type: ignore
        return False, "STIPULATED", "added"
    except TypeError:
        return True, "STIPULATED", "TypeError"


@check("rust_move_refuse")
def _():
    owned = {"x"}
    def take(name):
        if name not in owned:
            return False
        owned.remove(name)
        return True
    ok1 = take("x")
    ok2 = take("x")
    return ok1 and (not ok2), "STIPULATED", "second take refused"


@check("java_null_unbox")
def _():
    boxed = None
    try:
        if boxed is None:
            raise ValueError("unbox null")
        int(boxed)
        return False, "STIPULATED", "unboxed"
    except ValueError:
        return True, "STIPULATED", "null unbox refused"


@check("econ_budget")
def _():
    cash, price, qty = 10, 3, 4
    ok_refuse = cash < price * qty
    ok_buy = 10 >= 3 * 3
    return ok_refuse and ok_buy, "STIPULATED", "4 units at 3 miss cash 10; 3 units land"


@check("econ_ledger")
def _():
    # double entry: debit + credit = 0
    books = [("cash", -3), ("inventory", 3)]
    return sum(v for _, v in books) == 0, "STIPULATED", "debit/credit closes"


@check("goodhart_target")
def _():
    # measure M predicts S until M is the target; then agents set M and S decouples
    s = [1, 2, 3, 4]
    m = [1, 2, 3, 4]  # correlated
    coupled = m == s
    targeted = [10, 10, 10, 10]  # optimize the metric
    decoupled = targeted != s
    return coupled and decoupled, "STIPULATED", "correlation dies once M is the target"


@check("hayek_price_cost")
def _():
    # price as signal is not free: scaffolding load
    signal = 5
    scaffold = 2
    oracle_free = signal  # ghost
    paid = signal + scaffold
    return paid != oracle_free, "STIPULATED", f"oracle {oracle_free} vs paid {paid}"


@check("lucas_slope_breaks")
def _():
    # fitted slope on old policy; agents change rule after policy shift
    old = [(0, 0), (1, 2), (2, 4)]  # slope 2
    def slope(pts):
        return (pts[-1][1] - pts[0][1]) / (pts[-1][0] - pts[0][0])
    new = [(0, 0), (1, 1), (2, 2)]  # agents anticipated
    return slope(old) != slope(new), "STIPULATED", f"old {slope(old)} new {slope(new)}"


@check("ghost_zero_cost_close")
def _():
    # system won't close without an unpaid assumption
    known = 3
    need = 4
    closed_honest = known >= need
    closed_with_ghost = (known + 1) >= need  # insert zero-cost unit
    return (not closed_honest) and closed_with_ghost, "STIPULATED", "closure only after unpaid +1"
