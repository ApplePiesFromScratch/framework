# Source notes

## What is derived here and what is referenced

**Derived** — from the closure primitive, with nothing imported:
co-propagation as addition, iteration as multiplication, the modular structure,
primality as non-annihilation, Lagrange as return-time division, Fermat as
their corollary.

**Referenced, never used as authority** — classical primality appears in
`arithmetic.py` solely to check that the derived criterion agrees with it. If
they disagreed, that would be reported as a refutation, not resolved in favour
of the classical definition.

## Known-result agreement

Several statements here agree with statements of standard mathematics: the
cyclic group structure of Z/nZ, the field condition on Z/pZ, Lagrange's
theorem, Fermat's little theorem. **The primitives differ:** those results
start from the integers and reduce them; these start from closure, with no
integers posited. Agreeing statements are not one derivation, and the
agreement is not a discovery claim. No priority is asserted for any
of them. What is claimed is the derivation order: that they follow from closure
without the integers being posited first.

## Open

- **Ergative-absolutive alignment.** `grammar.py` suggests SVO and SOV differ in
  surface order while sharing the subject/predicate cut. Ergative-absolutive
  languages carve agent and patient differently and are the live test. Not run.
- **The empirical embedding threshold.** The suite demonstrates a rule/budget
  separation. The measured depth at which processing fails is external to it and
  is not established here.
- **The lift past the cut.** Every FORCED-on-cut result would become FORCED
  under induction over closure size. That stipulation is available, costed, and
  not taken.
