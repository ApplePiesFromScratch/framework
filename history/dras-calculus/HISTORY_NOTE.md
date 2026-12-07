# dras-calculus (historical)

An early version of the rate calculus, kept for reference. Its `Pattern.__mul__` defines the product as
(v·v, r·v + v·r): the dual-number product, with the r·r term dropped, so ε² = 0 is built into the definition. Its
claim that "the product rule falls out of load combination" checks that definition against itself.

The current frame states mix as a rule (isolate, mix, rate, chain) and posits no element whose square vanishes. For
the current calculus, use `kernel/` and the PL-LEAN repository.

Results here worth re-deriving on the current readings: telescoping accumulation on ragged cuts; magnitude
path-independent while carried load is not; vented load equals twice the excess travel; the least-load path is the
non-reversing one; rates unchanged when every channel is rescaled.
