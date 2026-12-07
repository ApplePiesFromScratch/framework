# SPEC

## 0. The floor

Stated first, not buried.

1. **The closure is unpriced.** Every result requires an isolation. This repo
   prices everything downstream of it, never the establishing of it.
2. **Nothing reaches FORCED.** Every enumeration is over a stated finite range.
   The lift to unbounded quantification is induction, a schema, and is UNPAID.
3. **Self-claims cannot exceed CONDITIONAL.** Claims this repo makes about
   itself range over an unbounded scope that cannot be enumerated from inside.
4. **Classical results are references, not authorities.** Classical primality
   appears only to check agreement with the derived criterion.

## 1. Primitive

A closure `C(n)` is a pattern that returns to itself after `n` distinguishable
phase positions. Not a number. A pattern that closes.

## 2. Operations

```
co_propagate(C, a, b) = (a + b) mod n      two patterns together
iterate(C, a, k)      = a, k times          the same pattern repeatedly
inverse(C, a)         = (-a) mod n          what undoes a
```

`iterate` is verified equal to multiplication across 3,600 cases. Multiplication
is not a second operation; it is repeated co-propagation.

## 3. What the closure gives

| object | derivation | tier |
|---|---|---|
| associativity, commutativity, identity, inverses | enumerated over closures 1..24 | FORCED-on-cut |
| multiplication | iteration equals product, 3,600 cases | FORCED-on-cut |
| modular structure | *is* the closure; not constructed | — |
| integers | limit of refusing to close; not constructed here | not claimed |

## 4. Number theory

| result | criterion | discharged |
|---|---|---|
| value is closure-relative | one winding, four closures, four readings | 4 |
| closure structure is invariant | divisor structure independent of reading position | 4 |
| primality | no annihilating pair == all reversible == classical | 58 |
| Lagrange | return-time divides unit count | 473 |
| Fermat | corollary of primality + Lagrange | 423 |

## 5. Grammar

A sentence is `P / G -> Q`. A language is a carrier `(V, G, theta)`.

| element | carrier role |
|---|---|
| lexicon | V — what may occupy an argument slot |
| verb inventory | G — what operations exist |
| parse budget | theta — where a grammatical string stops being processable |

Centre-embedding separates rule from budget: one recursive rule, flat
grammaticality, monotonically growing open dependencies.

## 6. Boolean

`Predication(subject, predicate, degree, scope).strip()` thresholds the degree
and discards the scope. The result is a boolean.

Stripped loaded conjunction agrees with boolean AND on all pairs tested. At zero
load and empty scope the two are indistinguishable — the precise sense in which
boolean is the `L = 0` idealisation of predication rather than a rival to it.

## 7. Tier rule

```
tier(discharged, scope, declared, derived):
    scope unbounded          -> CONDITIONAL if derived else UNPAID
    discharged/scope == 1    -> FORCED-on-cut if declared else FORCED
    0 < discharged/scope < 1 -> EMPIRICAL
    otherwise                -> CONDITIONAL if derived else UNPAID
```

The gate recomputes every tier. A suite that asserts one fails.
