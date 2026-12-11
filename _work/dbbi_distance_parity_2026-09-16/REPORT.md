# DBBI as a distance table: parity contradiction

16/09/2026. **No final password was found.** This round uses the fact
that DBBI has 91 symbols, exactly the number of pairs among 14 elements.
The hypothesis is that these symbols encode distances between rows,
columns, or other vectors associated with the initial matrix. The equality of
lengths motivates the test; it does not authenticate that interpretation.

The new result applies to vectors, extending the previous restriction on
distances between scalar values. It does not depend on choosing specific
prime numbers for the colors nor on imposing a bound on those numbers.

## Result

In the eight triangular readings specified below:

- If `a..i` represents any permutation of the digits `1..9`, DBBI cannot
  be a complete table of the Hamming, Manhattan, or squared Euclidean
  distances among 14 integer vectors.
- The impossibility persists even allowing **all occurrences
  of one chosen letter to have arbitrary and independent values**.
  This includes, as a particular case, zeroing any subset of the
  occurrences of that letter.
- Without such an indeterminate letter, if the nine symbols have **any
  nine distinct integer values**, an interpretation as binary Hamming
  would require at least 18 dimensions. Therefore it also does not describe the
  Hamming distances among the 14 rows or columns of a 14×14 binary matrix
  through a fixed injective substitution.

The last item is a necessary bound, not a construction in 18 dimensions.
The first two do not require a dimension bound. They also hold with integer
weights per coordinate, since the parity identity is preserved.

## The identity that makes the test possible

For integer coordinates:

```text
|x-y| ≡ x+y (mod 2)
(x-y)² ≡ x+y (mod 2)
```

Summing coordinates, the parity of a distance depends only on a
parity assigned to each vertex:

```text
paridade(distância(i,j)) = paridade(vetor_i) XOR paridade(vetor_j)
```

Thus, in any cycle the sum of the distances must be even. DBBI
imposes so many equalities between edges that **all fixed-value symbols are
forced to represent even numbers**.

This requires nine distinct even values in the reading without exceptions, or eight
in the reading that frees one letter. There are only four even digits in
`1..9`: `2,4,6,8`. No bijection satisfies this requirement.

A small example, in the row-wise reading and ignoring all the edges
`g`, is the triangle of vertices 1, 3, and 6. Its edges occupy the positions
2, 5, and 28 of DBBI and have labels `b,b,e`. Since two occurrences of `b`
cancel modulo 2, `e` must be even. The literal map `e=5` already violates
that condition. The full certificates force, in the same way, the
parity of all eight remaining letters, without assuming the literal map.

## Readings and coverage

The pairs are `(i,j)`, with `0 <= i < j < 14`, traversed:

1. By rows: `i` first, then `j`.
2. By columns: `j` first, then `i`.
3. By increasing difference `j-i`, then `i`.
4. By decreasing difference `j-i`, then `i`.
5. In the complete reversals of those four traversals.

In each reading, the test includes the case without exceptions and nine cases that
entirely ignore one of the letters. There are **80 models and 648 certificates**.
Any renaming or permutation of the 14 vertices is covered, since it does
not alter the existence of a parity assignment. An arbitrary permutation
of the 91 edges is not covered.

The searcher solves the equations modulo 2 and stores, for each letter forced
to be even, a set of edges that proves it. Each vertex of that
set appears an even number of times; all letters appear an
even number of times, except the target letter. No edge of the
indeterminate letter is used in its certificate.

The verifier does not import the searcher nor use linear elimination. It
enumerates all `2^13` parity assignments of the vertices per model,
fixing the first at zero; inverting all vertices does not alter any
edge. It checked **655,360 assignments** and the 648 certificates directly.
Only the constant assignment survives in each model, with all remaining letters
even.

Three triangle controls and 120 controls with known integer
vectors also passed. The certificates found in those controls never
forced an odd distance to be even.

## Bound for Hamming with arbitrary labels

Without an indeterminate letter, the nine values must be even. Moreover,
in none of the eight readings are there two vertices with the same
distance labels to all the others. Therefore, under an injective
encoding, no pair can be formed by identical binary vectors:
all nine distance values are positive.

Up to dimension 17 there are only eight possible positive even distances:
`2,4,6,8,10,12,14,16`. Nine distinct values require a dimension of at
least 18. In particular, the original 14×14 binary matrix does not fit the
model, even if the order of its rows or columns is unknown.

## What remains open

This proof does not eliminate DBBI as weights of a matrix whose result will be
summed — that is the reverse sense used in the community X recipe.
It also does not eliminate inner products, real coordinates, reductions by
odd modulus, arbitrary labels of large distances, homophony,
alteration of several letters, removal of positions, or other orders of pairs.

There were no password candidates nor AES tests in this round. The consequence
is to remove the direct interpretation of DBBI as these distances from the
next searches, keeping the need to explain its function and that of
FAED before opening SMALL.

## Reproduction

```powershell
node solver/dbbi_distance_parity.cjs
node solver/verify_dbbi_distance_parity.cjs
```

Files: [specification](spec.json), [certificates](cases.json),
[summary](summary.json), [independent verification](verification.json),
[searcher](../../solver/dbbi_distance_parity.cjs) and
[verifier](../../solver/verify_dbbi_distance_parity.cjs).

SHA256 of the cases:
`6e35501594042203f22c576153c90ce1241dd29f47ab278c889ccbb069876966`.
