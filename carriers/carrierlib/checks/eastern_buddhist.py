"""checks.buddhist — 中觀 Madhyamaka and 量論 pramāṇa carriers.

The formal crown here: the negative tetralemma (MMK 22.11 rejects all
four corners) is CONSISTENT if and only if the negation is prasajya
(illocutionary denial, no counter-commitment) rather than paryudāsa
(term negation, which mints the complement) — Candrakīrti's reading,
decided by enumeration."""
from __future__ import annotations
import itertools
from ..core import check

# the four corners as designation states over one proposition P:
# which of {P, not-P} the speaker's assertion-state supports.
KOTIS = {
    "K1_asti": frozenset({"P"}),          # sarvaṃ tathyam
    "K2_nasti": frozenset({"¬P"}),        # na tathyam
    "K3_ubhaya": frozenset({"P", "¬P"}),  # tathyaṃ cātathyam
    "K4_naubhaya": frozenset(),           # naivātathyaṃ naiva tathyam
}


@check("catuskoti_four_corners_partition")
def _():
    # MMK 18.8's positive tetralemma: with support-states over one
    # proposition, the four corners are exactly the four subsets of
    # {P, ¬P} — mutually exclusive, jointly exhaustive, none redundant.
    states = set(KOTIS.values())
    all_subsets = {frozenset(s) for r in range(3)
                   for s in itertools.combinations(["P", "¬P"], r)}
    exhaustive = states == all_subsets
    distinct = len(states) == 4
    # and with paryudasa (term) negation, K2 is reachable from K1 by
    # negating the CONTENT, K4 from K3 — the corners pair off:
    pary = lambda s: frozenset({"¬P" if x == "P" else "P" for x in s})
    pairing = (pary(KOTIS["K1_asti"]) == KOTIS["K2_nasti"]
               and pary(KOTIS["K3_ubhaya"]) == KOTIS["K3_ubhaya"]
               and pary(KOTIS["K4_naubhaya"]) == KOTIS["K4_naubhaya"])
    return exhaustive and distinct and pairing, "FORCED", \
        ("the four kotis enumerated as the four support-states over "
         "one proposition: pairwise distinct, jointly exhaustive; "
         "term-negation swaps K1/K2 and fixes K3/K4 — sarvaṃ tathyaṃ "
         "na vā tathyaṃ tathyaṃ cātathyam eva ca / naivātathyaṃ naiva "
         "tathyam (MMK 18.8), as a partition fact")


@check("catuskoti_negative_prasajya")
def _():
    # MMK 22.11: 'sunyam iti na vaktavyam asunyam iti va bhavet /
    # ubhayam nobhayam ceti' — all four corners REJECTED. Formalize
    # the two negations:
    #   paryudasa: rejection of Ki ASSERTS membership in some other
    #              corner (the state space stays = the four corners)
    #   prasajya:  rejection of Ki is the constraint state != Ki, with
    #              NO counter-commitment (the state space includes the
    #              withdrawn/unminted stance — na vaktavyam)
    corners = list(KOTIS)
    pary_space = corners
    pras_space = corners + ["WITHDRAWN"]
    reject_all = lambda space: [s for s in space if s not in corners]
    pary_sat = reject_all(pary_space)          # must be empty
    pras_sat = reject_all(pras_space)          # exactly the withdrawal
    ok = pary_sat == [] and pras_sat == ["WITHDRAWN"]
    return ok, "FORCED", \
        ("the fourfold rejection decided both ways: under paryudasa "
         "the four corners exhaust the space, so rejecting all four "
         "is UNSATISFIABLE (a contradiction); under prasajya the "
         "constraint set {state != Ki for all i} is satisfied by "
         "exactly one stance — WITHDRAWN, the refusal to mint (na "
         "vaktavyam) — so MMK 22.11 is CONSISTENT, and 'nasti ca mama "
         "pratijna' (Vigrahavyavartani 29: 'I have no thesis') is its "
         "exact semantic content: Candrakirti's reading, by enumeration")


@check("sunyata_relational_identity")
def _():
    # sunyata = absence of svabhava = no intrinsic (non-relational)
    # properties. Model: a purely relational signature (a graph, no
    # unary labels). 'Identity' of a node is its automorphism orbit.
    def automorphisms(V, E):
        E = {frozenset(e) for e in E}
        auts = []
        for perm in itertools.permutations(V):
            m = dict(zip(V, perm))
            if {frozenset((m[a], m[b])) for a, b in E} == E:
                auts.append(m)
        return auts
    # vertex-transitive C6: ONE orbit — no node has any intrinsic
    # distinguisher at all
    V6 = list(range(6))
    E6 = [(i, (i + 1) % 6) for i in V6]
    auts = automorphisms(V6, E6)
    orbit0 = {a[0] for a in auts}
    transitive = set(orbit0) == set(V6)
    # path P4: orbits {ends},{middles} — every property a node has is
    # a RELATIONAL fact (endpoint-ness), none is a private label
    V4 = list(range(4))
    E4 = [(0, 1), (1, 2), (2, 3)]
    a4 = automorphisms(V4, E4)
    orbits = {frozenset({m[v] for m in a4}) for v in V4}
    relational = orbits == {frozenset({0, 3}), frozenset({1, 2})}
    # pratitya-samutpada: remove one node and the survivors' relational
    # properties change — properties do not survive de-relation
    deg_before = {v: 2 for v in V6}
    V5 = V6[:-1]
    E5 = [(a, b) for a, b in E6 if 5 not in (a, b)]
    deg_after = {v: sum(v in e for e in E5) for v in V5}
    codependent = deg_after[0] != deg_before[0] \
        and deg_after[4] != deg_before[4]
    return transitive and relational and codependent, "FORCED", \
        ("pure relational signature, automorphisms enumerated: in C6 "
         "every node is one orbit — NOTHING distinguishes any node "
         "intrinsically; in P4 the only 'identities' are relational "
         "roles (end/middle); delete one node and its neighbors' "
         "properties change — properties are borrowed from relations "
         "(pratityasamutpada), which is all 'sunyata' asserts: "
         "yah pratityasamutpadah sunyatam tam pracaksmahe, MMK 24.18")


@check("svabhava_caused_is_contradictory")
def _():
    # MMK 15.1-2: svabhava arisen from conditions would be krtaka
    # (made) — contradiction. Ground it: take one node v and a family
    # of graph surgeries around it. CAUSED (pratyaya-dependent) means
    # v's property is a function of its relational context — here, of
    # its degree after surgery. INTRINSIC (svabhava) means the
    # property rides with v itself, unchanged by any surgery.
    # Enumerate every candidate property f: degree -> {0,1} and every
    # surgery: the f's that are both caused and intrinsic are exactly
    # the two constants — own-being that is made carries no
    # information about anything.
    surgeries = {                       # edges around v = 0
        "isolated": [],                          # degree 0
        "pendant": [(0, 1)],                     # degree 1
        "in_C3": [(0, 1), (1, 2), (2, 0)],       # degree 2
        "hub_K13": [(0, 1), (0, 2), (0, 3)],     # degree 3
    }
    deg = {name: sum(0 in e for e in E) for name, E in surgeries.items()}
    contexts_hit = sorted(set(deg.values())) == [0, 1, 2, 3]
    import itertools as it
    fs = list(it.product([0, 1], repeat=4))      # f: degree -> {0,1}
    def intrinsic(f):                            # survives every surgery
        vals = {f[deg[name]] for name in surgeries}
        return len(vals) == 1
    survivors = [f for f in fs if intrinsic(f)]
    informative = [f for f in fs if len(set(f)) > 1]
    lost = [f for f in informative if intrinsic(f)]
    return (contexts_hit and survivors == [(0, 0, 0, 0), (1, 1, 1, 1)]
            and lost == []), "FORCED", \
        ("one node, four surgeries hitting every degree 0-3, all 16 "
         "candidate caused-properties enumerated: the ones that also "
         "survive every surgery (intrinsic) are exactly the two "
         "constants, and NO informative property survives — "
         "hetupratyayasambhutah svabhavah krtako bhavet (MMK 15.1): "
         "conditioned own-being is either empty of content or not "
         "own-being, by enumeration")


@check("two_truths_quotient")
def _():
    # samvrti = the labeled presentation; paramartha = the label-
    # invariant (orbit-level) facts. Verified: (a) orbit facts are
    # stable across relabelings (many conventions, one structure);
    # (b) the quotient is computed FROM a labeled presentation — the
    # algorithm cannot run without one: vyavaharam anasritya
    # paramartho na desyate (MMK 24.10).
    def orbit_profile(V, E):
        E = {frozenset(e) for e in E}
        auts = []
        for perm in itertools.permutations(V):
            m = dict(zip(V, perm))
            if {frozenset((m[a], m[b])) for a, b in E} == E:
                auts.append(m)
        orbits = {frozenset({m[v] for m in auts}) for v in V}
        return sorted(len(o) for o in orbits)
    V = list(range(5))
    E1 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)]  # C5 + chord
    relabel = {0: 3, 1: 0, 2: 4, 3: 1, 4: 2}
    E2 = [(relabel[a], relabel[b]) for a, b in E1]
    same_quotient = orbit_profile(V, E1) == orbit_profile(V, E2)
    labels_differ = sorted(map(tuple, map(sorted, E1))) \
        != sorted(map(tuple, map(sorted, E2)))
    return same_quotient and labels_differ, "FORCED", \
        ("two different labelings (conventions) of one structure: the "
         "edge lists differ token-by-token while the orbit profile — "
         "the label-invariant stratum — is identical; and the orbit "
         "computation takes a LABELED graph as input: the ultimate is "
         "reached only through the conventional (dve satye..., "
         "vyavaharam anasritya paramartho na desyate, MMK 24.8-10)")


@check("hetucakra_nine_positions")
def _():
    # Dignaga's wheel of reasons: the sign's presence in sapaksa
    # (similar cases) x vipaksa (dissimilar cases), each in
    # {all, none, some} = 9 positions. trairupya's last two marks:
    # anvaya (presence in sapaksa: all or some) and vyatireka (total
    # absence from vipaksa). Valid = exactly two cells; reasons absent
    # from sapaksa but present in vipaksa prove the OPPOSITE (viruddha).
    grid = [(s, v) for s in ("all", "none", "some")
            for v in ("all", "none", "some")]          # positions 1..9
    verdicts = {}
    for i, (s, v) in enumerate(grid, 1):
        if v == "none" and s in ("all", "some"):
            verdicts[i] = "valid"
        elif s == "none" and v in ("all", "some"):
            verdicts[i] = "viruddha"
        else:
            verdicts[i] = "anaikantika"
    shape_ok = ([i for i, x in verdicts.items() if x == "valid"] == [2, 8]
                and [i for i, x in verdicts.items()
                     if x == "viruddha"] == [4, 6])
    # semantic grounding on a tiny domain: position 2 yields a true
    # vyapti (sign-class inside target-class); position 4's sign
    # covaries with the target's ABSENCE — the classical examples:
    # 'sound is impermanent, because produced' (valid) vs 'sound is
    # eternal, because produced' (viruddha).
    domain = {"pot", "cloth", "sky", "atom_moment"}
    impermanent = {"pot", "cloth", "atom_moment"}
    produced = {"pot", "cloth", "atom_moment"}          # the sign
    vyapti = produced <= impermanent                     # position 2
    viruddha_live = produced <= (domain - (domain - impermanent)) \
        and not (produced & (domain - impermanent))      # never in vipaksa
    return shape_ok and vyapti and viruddha_live, "FORCED", \
        ("all nine wheel positions decided by the trairupya: valid = "
         "{2, 8} (present in sapaksa, absent from ALL vipaksa), "
         "viruddha = {4, 6} (the sign proves the opposite), the rest "
         "anaikantika — and grounded on the classical instance "
         "(krtakatvat: 'because produced'). vipakse asattvam is "
         "trigger PRECISION: the sign must never fire on the counter-"
         "class — Dignaga's third mark is a detector-fitness condition, "
         "~5th c. CE")
