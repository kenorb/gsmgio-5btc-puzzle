# Diagonal sums: arithmetic inversion with unknown alphabet

17/09/2026. **The final password remains unknown.** The 128
diagonal-sum models defined below were ruled out. A second
implementation reproduced the enumeration and demonstrated the incompatibility
using only the last two digits of the sums.

## Question examined

The binary field of the original page decodes literally to `matrixsumlist`.
This suggests an operation with sums, but does not determine which lines to sum
nor prove that DBBI is a list. This round tests a specific
interpretation that complements the previous tests of rows, columns, and rings:
DBBI or FAED would be the decimal concatenation of the sums of the diagonals of
the initial matrix, after substituting digits with letters and hiding some zeros.

The construction starts from the matrix and the original fields preserved in the
[canonical inputs](../prime_geometry_2026-09-11/inputs.json).
No word extracted by a community recipe is used as target,
key, or success criterion.

## Model

- Common diagonals: `r-c+13` and `r+c`, with 27 sums each.
- Diagonals that continue at the opposite edge: `(r-c+14)%14` and `(r+c)%14`,
  with 14 sums each. Coordinates start at zero.
- Each blue cell has integer weight `p>=2`; each yellow one, `q>=2`.
  The uncolored cells of each binary class have weight 0 or 1,
  chosen independently.
- Each sum uses its minimal decimal representation, including `0` when
  necessary. The representations are concatenated without separator.
- The map of the nine non-zero digits to `a..i` is an unknown bijection.
  Occurrences of up to two letters may also represent zero;
  that choice is independent per occurrence.
- Full DBBI and FAED are examined, both directions of the fields
  and both directions of the diagonal list.

There are `4 × 4 × 2 × 2 × 2 = 128` configurations. The bijection and the zeroable
letters are solved jointly, without choosing an alphabet for
legibility. There is no arbitrary ceiling on the weights. Allowing all the
integers includes, as a subset, any choice of two primes.

## How the inversion avoids a blind search

Each sum has the form `a*p+b*q+c`. Writing `p=x+2` and `q=y+2`,
with `x,y>=0`, comparisons among the three coefficients bound the decimal
length differences. For example, if one form is always smaller than or equal
to ten times another, its length cannot exceed that of the other by more
than one digit. The total length must be exactly 91 or 570.

Diagonals without colored cells provide constant values. Their digits
fix parts of the same bijection and limit which letters can hide zeros.
After those conditions, **542 partitions** of the fields remain.

The producer solves the decimal columns simultaneously, including the
carries between columns. No partition accepts integer values of
`p` and `q`. All 128 cases finished without hitting the node limit.

The verifier reconstructs the geometry and enumerates lengths by classes
of equal expressions, with interval propagation and that of the total length.
It does not import the producer nor use its carry algorithm.
It recovers the same 542 partitions. Among them, there are **42 pairs of residues
compatible modulo 10** and **none modulo 100**. An integer solution would have
to satisfy those congruences; therefore, none exists in this model.

## Controls and artifacts

The two programs recovered the 48 planted cases, using the 16 profiles
and three pairs of weights: `(2,3)`, `(47,113)`, and `(1000003,1000033)`.
There are controls for interruption by node limit and for consistency of the
bijection and of the zero aliases. An independent review found no
correctness error in the declared model nor security issue in the
local scripts.

- [Final specification](final/spec.json), [controls](final/controls.json)
  and [summary](final/summary.json).
- [128 complete cases](final/cases.jsonl).
- [Independent check](final/independent_verification.json).
- [Producer](../../solver/diagonal_sum_inverse.cjs),
  [geometry and triage](../../solver/diagonal_sum_constraints.cjs) and
  [verifier](../../solver/verify_diagonal_sum_inverse.cjs).

SHA256 of `final/cases.jsonl`:
`8b7bd42019fe28db4f09ff34d098eb2735d3dfe7fd2a56f045e9209cd5bbf49d`.

An earlier triage, based only on lengths and equality of
substrings, had compatible cases and interrupted cases. It remains
local as history and **is not the basis of this negative**. The run in
`final/` uses the arithmetic inverter and was fully checked.

## Reproduction and limits

In the repository root, with Node.js and a not-yet-existing output folder:

```powershell
node solver/diagonal_sum_inverse.cjs _work/diagonal_reproduction
node solver/verify_diagonal_sum_inverse.cjs _work/diagonal_reproduction
```

Since no numeric list is compatible, this round generates no candidates
for AES. It does not rule out arbitrary permutations of the diagonals, other cyclic
origins, different weights per cell, a weight of its own for the almost-
white pixel, separators, leading zeros, or a subsequent transformation of the
sums. It also does not prove that `matrixsumlist` describes DBBI or FAED.
The operational meaning of that clue and the final password remain open.
