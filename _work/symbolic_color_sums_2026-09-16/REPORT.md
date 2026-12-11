# Exclusion of the 14 decimal sums, without choosing the primes or the order

16/09/2026. **No final password or key validated.** A direct
interpretation of `matrixsumlist` was excluded, with a broader scope than
the old search based on `a=1,…,i=9` and `g=0/7`.

## Covered model

- One uniform integer `p≥2` for all blue cells and another `q≥2` for all
  yellow ones. This includes all pairs of primes, with no arbitrary
  ceiling chosen for the search.
- Each colorless cell receives the value associated with its original
  bit; the black and white weights are independently 0 or 1. The
  near-white cell follows the original bit, with no separate weight.
- The 14 rows or the 14 columns are summed. Each sum is written in
  minimal decimal, without leading zeros, and the 14 representations are
  concatenated.
- The positive digits may correspond to **any fixed bijection** of the
  letters `a..i`. Up to two of those letters may also represent zero,
  independently at each occurrence.
- Complete DBBI or FAED is used, in any sense. The final extension
  covers **any permutation of the 14 sums**.

The values of the primes, the digit bijection or which letter would be
zeroed were not assumed. The proof uses necessary conditions and may
admit numerically impossible combinations; excluding even that relaxed
version excludes the declared model.

## Why the test is finite

For each row or column, the sum is `a·p + b·q + c`, with the
coefficients determined by the matrix. There are coefficient triples
that repeat; they necessarily produce equal numbers and blocks of the
same size.

We replaced the zeroable letters with a common symbol. That
normalization loses information, but preserves the mandatory equality
between equal blocks, even if two zeros were represented by different
letters. The largest pair of equal, non-overlapping substrings bounds
the number of digits of any repeated sum.

If that maximum length is `R`, a repeated triple imposes
`a·p+b·q+c ≤ 10^R−1`. Using `p,q≥2`, we obtain explicit bounds for each
weight. The total length provides another bound: if a weight appears in
`k` sums and has `D` digits, the concatenation has at least
`k·D + (14−k)` characters. Both are bounds derived from the complete
field.

With the weights bounded, each of the 14 sums has a maximum length.
In most cases, even the sum of those maxima does not reach the observed
91 or 570 characters.

## Results and extension to any order

There are 46 sets of up to two zeroable letters, eight profiles of the
matrix and two fields. With the two senses of the field and of the
sums, there are **2,944 configurations**:

- **2,896** fail by the maximum length alone.
- The remaining **48** fail in the segmentation with equality of the
  repeated blocks. The complete search walked 620 nodes, with no
  survivors.

A second implementation reconstructed the coefficients and the bounds,
computed the repetitions by substring dictionaries and redid the
breadth segmentation. It agreed in all cases. 2,046 short binary strings
were checked by enumeration for each of the two routines, plus 24
controls with planted sums, inverted bijection and two zero aliases.

The order can also be removed from the hypothesis. Of the **736
combinations** of field, aliases and profile, 724 already fail by
length. In the remaining 12, all possible placements of the groups of
repeated blocks that could reach the required length were enumerated.
Their intervals must be disjoint, regardless of the permutation of the
sums.

**None of the 12 combinations admits such a placement.** The remaining
blocks were even relaxed to use their full maximum capacity, without
requiring them to fill gaps correctly. Two independent implementations —
bitmasks with depth-first search and intervals with breadth-first search
— enumerated the same placements and reached the same negative. Eight
position controls, 24 packing controls and one planted positive case
passed. Reversing the field preserves the same lengths, equalities and
overlap relations.

Thus, no bijection of the nine digits, no pair of integer weights `≥2`,
no set of up to two zeroable letters and no order of the 14 sums solves
DBBI or FAED **by that direct decimal concatenation**. No candidate was
produced for AES or for a private key.

## Limits and reproduction

Still outside the model: sums used as the key of another transformation,
combining rows and columns into a list of 28 values, other bases,
positional operations, independent weights for the near-white cell,
three or more zeroable letters, separators, padding and variable
substitution by position. The result does not rule out other readings of
`matrixsumlist`.

```powershell
node solver/color_sum_symbolic.cjs
node solver/verify_color_sum_symbolic.cjs
node solver/color_sum_any_order.cjs
```

[Specification](spec.json), [controls](controls.json), [cases](cases.json),
[summary](summary.json), [independent verification](verification.json),
[placements for any order](any_order_cases.json),
[verification for any order](any_order_verification.json).

Programs:
[generator](../../solver/color_sum_symbolic.cjs),
[independent verifier](../../solver/verify_color_sum_symbolic.cjs),
[order extension](../../solver/color_sum_any_order.cjs).

SHA256 of the original cases:
`8af07e3d7e630e9470a11604a465658fd6f35ac8172b7f239aeda7370c6a27a9`.
SHA256 of the cases for any order:
`e830fa9c6111bc79d998ec17261205bd89edcaf5b9572688cc21a22e9a918453`.
The verification manifests record the hashes of the three programs.
