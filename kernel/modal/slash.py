"""The diary's single operator, P / G -> Q, run against this engine's own evaluator.

slash(P, G) reads, at each world w, whether P holds at every world G reaches from w. The engine's `ev` evaluates
NOT, AND, OR, IMP, BOX and DIA as six separate cases. Here each is a field for slash, with one given pattern, bot:
  IMP P Q = slash(Q, the field reaching only w itself, and only where P holds)
  NOT P   = IMP P bot;  OR = IMP (NOT P) Q;  AND = NOT (IMP P (NOT Q))
  BOX P   = slash(P, R);  DIA P = NOT (BOX (NOT P))
Every frame of the census (n = 1..3, 530 frames), every valuation of p and q, every world, the six connectives at
depth 1 and a list of depth-2 formulas: slash's reading must equal ev's. The toll: V is two-valued and holds bot
(OR and AND come from IMP and bot by double negation, which an intuitionistic V does not give).
Plant: IMP through the field that ignores P must disagree with ev somewhere.  PLC.Slash in PL-LEAN proves the same
readings for every pattern on three worlds, axiom-free.

usage: python3 -m modal.slash      (from kernel/)
"""
from modal.engine import all_frames, valuations, ev


def slash(P, G, n):
    return [all(P[v] for v in range(n) if G(w, v)) for w in range(n)]


def read(form, n, R, val, plant=False):
    if isinstance(form, str):
        return [val[form][w] for w in range(n)]
    bot = [False] * n
    op = form[0]
    def imp(P, Q):
        field = (lambda w, v: w == v) if plant else (lambda w, v: w == v and P[v])
        return slash(Q, field, n)
    neg = lambda P: imp(P, bot)
    if op == "NOT":
        return neg(read(form[1], n, R, val, plant))
    if op == "BOX":
        return slash(read(form[1], n, R, val, plant), lambda w, v: (w, v) in R, n)
    if op == "DIA":
        return neg(slash(neg(read(form[1], n, R, val, plant)), lambda w, v: (w, v) in R, n))
    P, Q = read(form[1], n, R, val, plant), read(form[2], n, R, val, plant)
    if op == "IMP":
        return imp(P, Q)
    if op == "OR":
        return imp(neg(P), Q)
    if op == "AND":
        return neg(imp(P, neg(Q)))
    raise ValueError(form)


FORMS = [("NOT", "p"), ("AND", "p", "q"), ("OR", "p", "q"), ("IMP", "p", "q"), ("BOX", "p"), ("DIA", "p"),
         ("IMP", ("BOX", ("IMP", "p", "q")), ("IMP", ("BOX", "p"), ("BOX", "q"))),      # K
         ("IMP", ("BOX", "p"), "p"), ("IMP", ("BOX", "p"), ("BOX", ("BOX", "p"))),     # T, 4
         ("IMP", "p", ("BOX", ("DIA", "p"))), ("OR", ("BOX", "p"), ("DIA", ("NOT", "p"))),
         ("AND", ("DIA", "p"), ("BOX", ("NOT", "q")))]


def run(plant=False):
    checked = differ = 0
    for n, R in all_frames(3):
        for val in valuations(n, ("p", "q")):
            for f in FORMS:
                mine = read(f, n, R, val, plant)
                for w in range(n):
                    checked += 1
                    differ += mine[w] != ev(f, w, n, R, val)
    return checked, differ


if __name__ == "__main__":
    c, d = run()
    pc, pd = run(plant=True)
    print(f"slash against ev: {c} readings, {d} differ")
    print(f"plant (IMP through a field that ignores P): {pd} of {pc} differ")
    print("ALL PASS" if d == 0 and pd > 0 else "FAIL")
