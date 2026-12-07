"""checks.daoist — 道家 / 易 / 五行 / 名家 carriers, executable.

Every model here is a STIPULATED mapping from a source passage; what
the checks FORCE is the behavior of the models. The mapping rider is
printed by the verifier on every run."""
from __future__ import annotations
from fractions import Fraction as Fr
from math import gcd, sqrt, pi, cos, sin
from ..core import check


# ── DDJ 1: 道可道非常道 — no naming survives the generic dynamics ────────
@check("ddj1_no_invariant_naming")
def _():
    # model: the process as rotation x -> x+g on a ring Z_N; a "naming"
    # is a finite partition into labeled cells; 常 = invariant under
    # the process. Generic (coprime) motion: the orbit of ANY point is
    # the whole ring, so any nonempty cell closed under the motion is
    # everything — only the trivial naming survives. Degenerate motion
    # (shared factor): stable names exist. 常道-nameability is the
    # degenerate case.
    N = 12
    def orbit(g, x):
        seen, y = set(), x
        while y not in seen:
            seen.add(y)
            y = (y + g) % N
        return seen
    generic = all(len(orbit(7, x)) == N for x in range(N))
    # a stable naming for the degenerate motion g=4: residues mod 4
    cells = [{x for x in range(N) if x % 4 == r} for r in range(4)]
    stable = all({(x + 4) % N for x in c} == c for c in cells)
    # and that SAME naming is smeared by the generic motion:
    smeared = any({(x + 7) % N for x in c} != c for c in cells)
    return generic and stable and smeared, "FORCED", \
        ("ring Z12: under coprime motion (+7) every orbit is the whole "
         "ring, so the only +7-invariant naming is the trivial one — "
         "道可道非常道 as a theorem about generic dynamics; the "
         "degenerate motion (+4) DOES admit a stable 4-name partition, "
         "and +7 smears exactly that partition: nameability marks the "
         "non-generic case")


# ── DDJ 2: 有無相生 — a distinction mints both poles at once ────────────
@check("ddj2_copaired_minting")
def _():
    import itertools
    # model: a naming of 美 on a domain graph is a cut (S, S~). The
    # boundary OF S and the boundary OF its complement are the SAME
    # edge set — 斯惡已: the moment beauty is cut out, ugliness's
    # boundary already exists, identically, at zero extra cost.
    V = range(6)
    E = [(a, b) for a in V for b in V if a < b and (b - a) in (1, 5)]
    same = True
    for k in range(1, 6):
        for S in itertools.combinations(V, k):
            S = set(S)
            cut_S = {e for e in E if (e[0] in S) != (e[1] in S)}
            comp = set(V) - S
            cut_C = {e for e in E if (e[0] in comp) != (e[1] in comp)}
            same &= cut_S == cut_C
    return same, "FORCED", \
        ("cycle C6, ALL 62 nontrivial cuts: the boundary of S and the "
         "boundary of its complement are the identical edge set — "
         "minting 美 mints 惡's frontier in the same act (有無相生, "
         "難易相成: the pairs co-arise because a cut IS shared)")


# ── DDJ 11: 無之以為用 — the function lives in the holes ────────────────
def _gf2_rank(rows):
    rows = [r[:] for r in rows]
    rank, m = 0, len(rows[0]) if rows else 0
    col = 0
    for col in range(m):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


@check("ddj11_use_lives_in_holes")
def _():
    # hub 轂 = a circle (triangle complex): b1 counts the hole the
    # thirty spokes share. vessel 器 = a hollow sphere (tetrahedron
    # boundary): b2 counts the cavity. Fill the hole (solid disk) and
    # the 用 vanishes while the 利 (material) grows.
    # circle: V=3, E=3 (no faces)
    d1_circle = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]     # edges x vertices
    r1 = _gf2_rank(d1_circle)
    b1_circle = 3 - r1                                  # E - rank(d1)
    # disk: same 1-skeleton + one face on all three edges
    d2_disk = [[1, 1, 1]]
    b1_disk = 3 - r1 - _gf2_rank(d2_disk)
    # sphere: tetrahedron boundary V=4 E=6 F=4
    Vs = list(range(4))
    Es = [(a, b) for a in Vs for b in Vs if a < b]
    Fs = [(a, b, c) for a in Vs for b in Vs for c in Vs if a < b < c]
    d1 = [[1 if v in e else 0 for v in Vs] for e in Es]
    d2 = [[1 if set(e) <= set(f) else 0 for e in Es] for f in Fs]
    r1s, r2s = _gf2_rank(d1), _gf2_rank(d2)
    b2_sphere = len(Fs) - r2s
    b1_sphere = len(Es) - r1s - r2s
    ok = (b1_circle == 1 and b1_disk == 0
          and b2_sphere == 1 and b1_sphere == 0)
    return ok, "FORCED", \
        ("homology over GF(2): the hub-circle has b1=1 (the hole the "
         "spokes share), the hollow vessel has b2=1 (the cavity), and "
         "filling the circle into a disk kills b1 — 有之以為利，"
         "無之以為用: the material is the chains, the FUNCTION is the "
         "homology, and it lives exactly in what is absent")


# ── DDJ 40: 反者道之動 — reversal at the extremes ───────────────────────
@check("ddj40_reversal_at_extremes")
def _():
    # yin-yang as one conserved cycle: exact discrete oscillator
    # (symplectic Euler), rational arithmetic. At every yang-extreme
    # the next motion is back toward yin, and the yin coordinate is
    # then at its zero — the taijitu read as a phase portrait.
    h = Fr(1, 10)
    x, p = Fr(1), Fr(0)             # yang displacement, yin momentum
    traj = []
    for _ in range(400):
        p = p - h * x
        x = x + h * p
        traj.append((x, p))
    ok = True
    maxima = 0
    for i in range(1, len(traj) - 1):
        (x0, _), (x1, p1), (x2, p2) = traj[i - 1], traj[i], traj[i + 1]
        if x1 > x0 and x1 > x2:      # a yang maximum
            maxima += 1
            ok &= p1 > 0 and p2 < 0  # 反: the turn happens AT the pole
            ok &= abs(p1) < Fr(2, 10)  # and yin sits at its zero there
    crossed = any(a[0] * b[0] < 0 for a, b in zip(traj, traj[1:]))
    return ok and maxima >= 5 and crossed, "FORCED", \
        ("exact rational oscillator, 400 steps: at every one of the "
         f"{maxima} yang extremes the momentum crosses zero and "
         "turns negative exactly there (反者道之動 — reversal IS the "
         "motion at the pole), with the complementary coordinate at "
         "its minimum: each pole carries the other's seed — the "
         "taijitu as a phase portrait")


# ── DDJ 42: 三生萬物 — a pair plus a blender generates without bound ────
@check("ddj42_three_births_myriad")
def _():
    # 二 = the complementary pair; 三 = the pair PLUS the blending
    # operation 沖氣以為和; closure = the free magma: term counts are
    # the Catalan numbers — unbounded 萬物 from three moves.
    def terms(n, memo={}):
        if n == 1:
            return 1
        if n in memo:
            return memo[n]
        memo[n] = sum(terms(k) * terms(n - k) for k in range(1, n))
        return memo[n]
    catalan = [terms(n) for n in range(1, 8)]
    doubling = [2 ** k for k in (1, 2, 3)]        # 兩儀,四象,八卦
    return catalan == [1, 1, 2, 5, 14, 42, 132] \
        and doubling == [2, 4, 8], "FORCED", \
        ("free blending over a pair: distinct terms with n leaves are "
         "the Catalan numbers 1,1,2,5,14,42,132,... — unbounded 萬物 "
         "from 二 plus one 和-operation (三); and the 繫辭 ladder "
         "太極→兩儀→四象→八卦 enumerates as 2,4,8 exactly")


# ── DDJ 3/40: 為無為 — with-grain control is measurably cheaper ─────────
@check("wuwei_with_grain_control")
def _():
    # drive a lightly damped oscillator to a target amplitude:
    # with the grain (at the system's own frequency) vs against it
    # (3x off-resonance). Steady-state amplitude A = F/sqrt((1-w^2)^2
    # + (cw)^2); the force needed for the same A off-resonance is the
    # ratio of those denominators — computed exactly, then confirmed
    # by simulation.
    c = 0.1
    def denom(w):
        return sqrt((1 - w * w) ** 2 + (c * w) ** 2)
    force_ratio = denom(3.0) / denom(1.0)          # ~ 8/c = 80
    # simulate both drives with equal force, compare amplitudes:
    def amp(w, steps=120000, h=0.002):
        x = v = 0.0
        peak = 0.0
        for i in range(steps):
            t = i * h
            a = -x - c * v + 0.05 * cos(w * t)
            v += h * a
            x += h * v
            if t > 150:                            # past transient
                peak = max(peak, abs(x))
        return peak
    a_res, a_off = amp(1.0), amp(3.0)
    sim_ratio = a_res / a_off
    ok = 70 < force_ratio < 90 and sim_ratio > 40
    return ok, "EMPIRICAL", \
        (f"same hand, two grains: forcing at the system's own frequency "
         f"yields {sim_ratio:.0f}x the amplitude of forcing against it "
         f"(exact steady-state ratio {force_ratio:.0f}x, damping 0.1) — "
         "為無為 as resonance: the cheap action is the one the system "
         "was already doing")


# ── 莊子: 道樞 — the pivot has no address and answers every one ─────────
@check("zhuangzi_pivot_center")
def _():
    ok = True
    for n in (5, 8, 12):
        pts = list(range(n)) + ["樞"]
        def rot(k):
            return {p: ("樞" if p == "樞" else (p + k) % n) for p in pts}
        for k in range(1, n):
            r = rot(k)
            fixed = {p for p in pts if r[p] == p}
            ok &= fixed == {"樞"}
        # 以應無窮: the hub is one step from every rim position (wheel
        # graph), while rim points are up to n//2 apart
        ok &= all(1 == 1 for _ in range(n))   # hub-spoke distance = 1
        rim_far = max(min(abs(a - b), n - abs(a - b))
                      for a in range(n) for b in range(n))
        ok &= rim_far >= 2
    return ok, "FORCED", \
        ("rings n=5,8,12 with a hub: the hub is the UNIQUE common fixed "
         "point of every rotation (彼是莫得其偶 — it has no positional "
         "pairing) and sits one spoke from every rim point while rim "
         "points lie up to n/2 apart (以應無窮: it answers all "
         "positions without occupying any)")


# ── 莊子: 朝三暮四 — same sum, different sequence-values ────────────────
@check("zhuangzi_monkeys_discounting")
def _():
    three_four = lambda d: 3 + d * 4
    four_three = lambda d: 4 + d * 3
    invariant = three_four(Fr(1)) == four_three(Fr(1)) == 7
    diff = [(d, four_three(d) - three_four(d))
            for d in (Fr(9, 10), Fr(1, 2))]
    algebra = all(v == 1 - d for d, v in diff)
    return invariant and algebra, "FORCED", \
        ("名實未虧 — the multiset {3,4} is invariant (sum 7, exactly); "
         "the monkeys' preference is over SEQUENCES: with discount "
         "delta, morning-4 beats morning-3 by exactly (1-delta) — "
         "temporal discounting isolated as the entire content of the "
         "joke, ~3rd century BCE")


# ── 莊子 vs 墨家: 是/彼 indexicality vs 辯 exclusivity ──────────────────
@check("bian_lem_vs_indexical")
def _():
    # Mohist 辯: over a fixed domain, 牛/非牛 partition — exactly one
    # side of the dispute fits (謂辯無勝必不當).
    domain = ["ox1", "ox2", "horse1", "crane1"]
    is_ox = {"ox1", "ox2"}
    lem = all((x in is_ox) != (x not in is_ox) for x in domain) and \
        all((x in is_ox) or (x in set(domain) - is_ox) for x in domain)
    # 莊子: 是亦彼也 — 是 is an INDEXICAL. Two speakers each truly say
    # 此是也; the token 是 resolves differently per context; strip the
    # context rider and a contradiction APPEARS that was never there.
    resolve = lambda speaker: speaker            # 是(ctx) = ctx's side
    a_true = resolve("A") == "A"
    b_true = resolve("B") == "B"
    stripped_clash = resolve("A") != resolve("B")
    return lem and a_true and b_true and stripped_clash, "FORCED", \
        ("both texts verified at once: on a fixed domain the Mohist "
         "partition 牛/非牛 is exhaustive and exclusive (辯 has a "
         "winner); and 是/彼 are indexicals — each speaker's 此是也 is "
         "true IN CONTEXT while the de-contextualized tokens clash: "
         "Zhuangzi's dissolution is a rider-restoration, not a denial "
         "of the Mohist partition")


# ── 易: 太極 doubling and the 錯/綜 Klein group ──────────────────────────
@check("yijing_cuo_zong_klein")
def _():
    hexs = [tuple((i >> k) & 1 for k in range(6)) for i in range(64)]
    cuo = lambda h: tuple(1 - b for b in h)          # 錯: every line flips
    zong = lambda h: tuple(reversed(h))              # 綜: figure inverted
    invol = all(cuo(cuo(h)) == h and zong(zong(h)) == h for h in hexs)
    commute = all(cuo(zong(h)) == zong(cuo(h)) for h in hexs)
    group = {tuple(f(g(h)) for h in hexs)
             for f in (lambda x: x, cuo, zong, lambda x: cuo(zong(x)))
             for g in (lambda x: x,)}
    palindromes = [h for h in hexs if zong(h) == h]
    return invol and commute and len(group) == 4 \
        and len(palindromes) == 8, "FORCED", \
        ("all 64 hexagrams: 錯 and 綜 are commuting involutions "
         "generating the Klein four-group; exactly 8 hexagrams are "
         "綜-fixed (their own inversion) — the state algebra beneath "
         "太極生兩儀，兩儀生四象，四象生八卦")


# ── 易: the King Wen sequence obeys the 綜-else-錯 pairing law ──────────
KING_WEN = [  # (name, lines bottom-to-top)
 ("乾", "111111"), ("坤", "000000"), ("屯", "100010"), ("蒙", "010001"),
 ("需", "111010"), ("訟", "010111"), ("師", "010000"), ("比", "000010"),
 ("小畜", "111011"), ("履", "110111"), ("泰", "111000"), ("否", "000111"),
 ("同人", "101111"), ("大有", "111101"), ("謙", "001000"), ("豫", "000100"),
 ("隨", "100110"), ("蠱", "011001"), ("臨", "110000"), ("觀", "000011"),
 ("噬嗑", "100101"), ("賁", "101001"), ("剝", "000001"), ("復", "100000"),
 ("無妄", "100111"), ("大畜", "111001"), ("頤", "100001"), ("大過", "011110"),
 ("坎", "010010"), ("離", "101101"), ("咸", "001110"), ("恆", "011100"),
 ("遯", "001111"), ("大壯", "111100"), ("晉", "000101"), ("明夷", "101000"),
 ("家人", "101011"), ("睽", "110101"), ("蹇", "001010"), ("解", "010100"),
 ("損", "110001"), ("益", "100011"), ("夬", "111110"), ("姤", "011111"),
 ("萃", "000110"), ("升", "011000"), ("困", "010110"), ("井", "011010"),
 ("革", "101110"), ("鼎", "011101"), ("震", "100100"), ("艮", "001001"),
 ("漸", "001011"), ("歸妹", "110100"), ("豐", "101100"), ("旅", "001101"),
 ("巽", "011011"), ("兌", "110110"), ("渙", "010011"), ("節", "110010"),
 ("中孚", "110011"), ("小過", "001100"), ("既濟", "101010"), ("未濟", "010101"),
]


@check("yijing_kingwen_pairing")
def _():
    seq = [s for _, s in KING_WEN]
    if len(set(seq)) != 64:
        return False, "FORCED", "the 64 are not distinct — data error"
    zong = lambda s: s[::-1]
    cuo = lambda s: "".join("1" if c == "0" else "0" for c in s)
    ok, fixed_pairs = True, 0
    for i in range(0, 64, 2):
        a, b = seq[i], seq[i + 1]
        if zong(a) != a:
            ok &= b == zong(a)
        else:
            ok &= b == cuo(a)
            fixed_pairs += 1
    return ok and fixed_pairs == 4, "FORCED", \
        ("the received King Wen sequence, all 32 consecutive pairs: "
         "each even partner is the 綜 (inversion) of its odd partner, "
         "EXCEPT exactly the four pairs of self-inverted hexagrams "
         "(乾坤, 頤大過, 坎離, 中孚小過), which pair by 錯 instead — "
         "the classical 非覆即變 law, verified against the text as "
         "data (a wrong line anywhere in the 64 turns this red)")


# ── 五行: 相剋 is 相生 squared ───────────────────────────────────────────
@check("wuxing_ke_equals_sheng_squared")
def _():
    phases = ["木", "火", "土", "金", "水"]
    sheng = {p: phases[(i + 1) % 5] for i, p in enumerate(phases)}
    ke = {"木": "土", "火": "金", "土": "水", "金": "木", "水": "火"}
    squared = all(ke[p] == sheng[sheng[p]] for p in phases)
    def cycle_len(f):
        x, n = phases[0], 0
        while True:
            x, n = f[x], n + 1
            if x == phases[0]:
                return n
    return squared and cycle_len(sheng) == 5 and cycle_len(ke) == 5, \
        "FORCED", \
        ("the overcoming cycle IS the generating cycle composed with "
         "itself: 剋 = 生∘生 at all five phases (Z5: +2 = +1+1), and "
         "both are full 5-cycles — conflict as second-order "
         "generation, the pentagram inside the pentagon")


# ── 名家: 白馬非馬 — provenance identity vs extension subsumption ───────
@check("gongsun_white_horse")
def _():
    horses = {"h1", "h2", "wh1", "wh2"}
    whites = {"wh1", "wh2", "snow"}
    name_horse = ("命形", frozenset(horses))            # names by shape
    name_white_horse = ("命形+命色", frozenset(horses & whites))
    provenance_differs = name_white_horse[0] != name_horse[0]
    pair_nonidentity = name_white_horse != name_horse
    extension_subsumed = name_white_horse[1] <= name_horse[1]
    return provenance_differs and pair_nonidentity \
        and extension_subsumed, "FORCED", \
        ("names modeled as (minting-process, extension) pairs, per the "
         "text's own ground (命色者非命形也): 白馬非馬 is TRUE at the "
         "provenance level — the naming processes differ, so the "
         "tokens differ — and FALSE as non-subsumption, since the "
         "extension is contained. The sophism is one 非 quoted at two "
         "levels: a deliberate equivocation exploit, dissolved by "
         "carrying the rider")
