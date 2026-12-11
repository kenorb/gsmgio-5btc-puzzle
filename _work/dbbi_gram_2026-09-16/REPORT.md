# DBBI as inner products of the rows or columns

16/09/2026. **No final password found.** Two
interpretations of the 91 symbols of DBBI as the `14 × 13 / 2` pairs of
rows or columns of the initial matrix were examined: integer inner products and their
residues modulo 10. The exclusions below have different scopes.

## Common model

Each of the five categories receives a fixed weight: blue, yellow, black,
white, and the almost-white square at `[7,4]`, using zero-based
indices. That last cell corresponds to spiral index 163. Treating the
almost-white separately also includes assigning it the weight of white.

For each pair of rows `a < b`, one computes
`G[a,b] = sum_k M[a,k] × M[b,k]`. The other orientation uses the columns.
The 14 diagonal entries, which would be the products of a vector by itself, are outside the 91 values.

The encoding admits any bijection `a..i → 1..9`. Any **one** of the
letters may be zero or its digit, independently per occurrence.
Neither `g=0` nor the original order of the letters in the alphabet is presumed.

The frequencies of DBBI, ordered, are:

```text
3, 4, 5, 8, 8, 10, 10, 18, 25
```

If `H[d]` counts the results equal to the digit `d`, there must exist a
positive digit that receives the sum of `H[0]` with its own count.
After that merge, the nine counts must match those of DBBI,
allowing permutation. This criterion allows an arbitrary order of the
91 pairs; it does not depend on choosing a triangular route.

## Inner products without modular reduction

Here the weights are any **non-negative** integers. For each of
the four common colors, in both orientations, there are two vectors with
that same color in one coordinate. The inner product of that
pair contains the square of the weight. Since the other terms are not negative and the result
must be at most 9, each common weight is bounded to `0..3`.

The almost-white appears exactly once. If it has any positive
weight in the same coordinate as another vector, one inner product is at least its
own weight; it suffices to consider `0..9`. If all those other weights are
zero, the almost-white does not influence any of the 91 results, and any
larger weight is equivalent to zero. **This inert case does not impose a bound on the
actual weight; it only allows a finite equivalent representative.**

Thus, `2 × 4⁴ × 10 = 5,120` cases cover all permitted weights,
including all primes, without an arbitrary search ceiling.

| Reason for exclusion | Cases |
|---|---:|
| Some inner product greater than 9 | 4,852 |
| Fewer than eight distinct positive values | 222 |
| Frequencies incompatible with DBBI | 46 |
| Survivors | **0** |

This exclusion holds even allowing **any permutation of the 91 pairs**.
The coordinates that prove the weight bounds are in the specification.

## Inner products modulo 10

Now all integer weights, positive or negative, reduce to
five residues `0..9`. **200,000 complete cases** were examined.
The products were computed from counts of category pairs, without
using the bounds of the previous family.

- 58,672 cases have fewer than eight distinct positive digits.
- 141,324 have incompatible frequencies.
- **Four** pass the frequency test, all using columns.

In the order blue, yellow, black, white, almost-white, the four residue
vectors are:

```text
[5, 1, 5, 4, 2]
[5, 3, 5, 2, 6]
[5, 7, 5, 8, 4]
[5, 9, 5, 6, 8]
```

In all of them, `b` would be the zeroable letter: 13 of its 25 occurrences
would represent zero. There are four digit bijections for each vector.
None of these vectors keeps both the black and white backgrounds at `0/1`.

To evaluate the structure, each candidate was compared with eight orders
of the pairs: rows, columns, diagonals with increasing or
decreasing offset, and the four reversed sequences. Any
permutation of the 14 rows/columns is also admitted.

For each vertex, we counted how many of its 13 edges have each letter.
A permutation of the vertices preserves the set of these signatures.
**All 128 cases possess a signature with incompatible
multiplicity.** There are 32 distinct cases after eliminating
digit-relabeling equivalences among the four weight vectors.

This rules out the four candidates on these eight routes, even with any
permutation of the vertices. **It does not rule them out for an arbitrary and
independent permutation of the 91 edges.** The frequency compatibility in this
broader model remains only a structural coincidence,
with no message or password produced.

## Independent verification and limits

Two verifiers reconstructed all the cases by sums of outer
products of the coordinates, without importing the searchers. They checked the
frequencies by subtracting the count of zeros on the chosen letter, instead of merging digit counts. The modular verifier regenerated
all the bijections and each incompatible-signature certificate.

The controls include 220 histograms compared with explicit permutations;
matrices with known results; 520 checks of the
bounds, including five inert cases; 100 positive histograms;
202 coefficient comparisons with direct products; planted
permutations of vertices and 16 sets of elevated or negative
weights equivalent modulo 10. All the checks passed.

There were no text candidates, AES tests, or private-key tests
in this round. The results do not cover other moduli, values of
letters other than the declared digits, several zeroable letters,
vectors derived from another matrix, or additional subsequent operations.
The exclusion without modulus likewise does not cover negative weights and cancellations.

```powershell
node solver/dbbi_gram.cjs
node solver/verify_dbbi_gram.cjs
node solver/dbbi_gram_mod10.cjs
node solver/verify_dbbi_gram_mod10.cjs
```

Without modulus: [specification](spec.json), [cases](cases.jsonl.gz),
[summary](summary.json), [verification](verification.json),
[searcher](../../solver/dbbi_gram.cjs),
[verifier](../../solver/verify_dbbi_gram.cjs).

Modulo 10: [specification](modular_spec.json),
[cases](modular_cases.jsonl.gz), [frequency survivors](modular_survivors.json),
[structure certificates](modular_graph_cases.json),
[summary](modular_summary.json), [verification](modular_verification.json),
[searcher](../../solver/dbbi_gram_mod10.cjs),
[verifier](../../solver/verify_dbbi_gram_mod10.cjs).
