# Sums of the matrix's seven rings — 2026-09-16

**No final password.** A specific interpretation of
`matrixsumlist` was excluded: DBBI or FAED as the decimal concatenation of the sums of the seven
concentric rings of the initial matrix. All integer color
weights `p,q ≥ 2` are covered, therefore also all prime pairs.

## Hypothesis and source

The first phase uses a spiral on the 14×14 matrix. Summing its seven rings is
a geometric alternative to the row/column sums already examined. The
motivation combines that spiral, `matrixsumlist`, the colors with numbers and the
indication that some characters must be zeroed. The creator did not
confirm that these elements combine through this algorithm.

Input: `../prime_geometry_2026-09-11/inputs.json`, SHA256
`2e58c16a953bc22c2361adb5124f43d8fe624d15e3c90858349dcb25ecefedc6`.
The corrected matrix of 101 ones was used. The rings have index
`min(r,c,13-r,13-c)`, from 0 to 6, and partition the 196 cells.

With the uncolored bits preserved, blue=`p` and yellow=`q`:

| Ring, from outside in | Sum |
| --- | --- |
| 0 | `5p + q + 25` |
| 1 | `4p + 2q + 21` |
| 2 | `3p + q + 15` |
| 3 | `2p + 2q + 10` |
| 4 | `2q + 11` |
| 5 | `p + q + 4` |
| 6 | `0` |

The test also allows assigning independently 0 or 1 to the uncolored cells
originally 0 and 1. There are four profiles; the coefficients of `p,q`
stay the same and the constants change. The center is worth 0 or 4. The near-white
receives the same treatment as the other uncolored zeros.

Each sum is written in decimal without leading zeros and without separators.
The map is `a=1,…,i=9`; up to two letters chosen among the nine may
also represent zero, independently at each occurrence. Both
directions of the list and both directions of the full field were included.

## Coverage without an arbitrary bound on the primes

The five rings with both colors are 0, 1, 2, 3 and 5. Writing
`p=p'+2`, `q=q'+2`, their coefficients and constants demonstrate, for all
`p',q' ≥ 0`, that each sum is less than ten times any other of these
five. Therefore their lengths are `L` or `L+1`, with at least one `L`.

The sum of ring 4 is also less than ten times each mixed sum; its
length does not exceed `L+1`. The center occupies one digit. The total length
fixes the length of ring 4 once the other five are chosen.
Thus, all admissible separations form a finite list, even without
choosing a largest prime or an arbitrary operand size.

For each separation, the producer solves the six numbers by decimal
columns. The states are the carries of the six expressions. At each column it
considers all possible digits of `p,q`, respecting the domains of the
characters and the prohibition of a leading zero. A result would have to reproduce
entirely the six sums and the center, with `p,q ≥ 2`.

## Result and independent verification

- **1.472 models:** two fields × four profiles × two field directions
  × two list directions × 46 zeroable letter sets.
- **1.144** immediately contradict the center's digit.
- The others generate **64.756 length separations**, counting
  their occurrences across the different models.
- **64.770 nodes**, 14 transitions, no integer solution.
- **20 planted controls**, including operands with 96 digits and colors
  of very different sizes, plus **12 small exhaustive comparisons**.

The verifier rebuilds the rings using Chebyshev distance to the center
and enumerates the lengths by fixing the first, instead of the smallest. It does not import
the producer's code and does not use its carry algorithm.

For each separation, it tests the 100 pairs of remainders `p,q mod 10`.
**64.749 separations are impossible already at the last digit.** For the seven
remaining, it tests the 10.000 pairs modulo 100: none works. This proves
the negative without depending on the search over the remaining digits. Twenty controls
preserve the correct remainders of known weights. The seven exceptions of the
first column are in `independent_verification.json`.

## Reproduction and limits

At the repository root, choosing a still nonexistent directory:

```powershell
node solver/ring_sum_decimal.cjs _work/ring_sum_reproduction
node solver/verify_ring_sum_decimal.cjs _work/ring_sum_reproduction
```

The result excludes only the declared sums and encoding. It does not cover
another digit map, three or more zeroable letters, negative signs,
arbitrary permutation of the rings, separators, zero padding or
use of the sums as the key of another transformation. No AES candidate was
produced; SMALL, COSMIC and TAIL32 remain without a validated opening.

Artifacts: `spec.json`, `cases.jsonl`, `summary.json`, `hits.json` and
`independent_verification.json`. No process of this round is running.
