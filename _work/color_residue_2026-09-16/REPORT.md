# Color sums as decimal key: all integer weights

16/09/2026. **No final password or prize key recovered.** This
round covers all the fixed integer weights of blue and yellow in one
specific operation: row/column sums, used as a periodic additive
key digit by digit, before the conversion of the whole decimal number into bytes.

FAED has no seven-bit output in this model. DBBI has 39 outputs,
all with controls beyond TAB/LF/CR. They were checked and submitted
to the original blobs and the target public key, with no authenticated result.

## Motivation and finite reduction

The local primary sources give three reasons to examine this composition:
`matrixsumlist` on the page, the association of numbers with blue/yellow in
the creator's message #1710, of 14/01/2020, and the confirmation of primes and
zeroing in #8000, of 26/12/2021. They **do not establish the decimal
addition operation**. The excerpts are in
[primary_clues.json](../review_2026-09-11/primary_clues.json).

The previous decimal key tests used finite sets of lists
and particular weights, including color codes and selected primes.
Here, there is no need to choose a ceiling for the numbers of the colors.

A row or column sum has the form

```text
S_i = B_i × p + Y_i × q + K_i × b + W_i × w
```

`B_i`, `Y_i`, `K_i` and `W_i` count blue, yellow, black and white cells.
The numbers `p` and `q` are fixed per color. The black and white values,
`b` and `w`, belong independently to `{0,1}`. This considers the
original bits, inverted, all zero or all one, in the cells without color.

If the sum is used mod 10, only `p mod 10` and `q mod 10` matter.
Therefore, the **100 remainder pairs from 0 to 9** cover all the pairs of
integers, including primes of any size and negative values.
It is not being claimed that composite numbers are primes: a
larger set is tested that includes all the possible prime weights.

That reduction holds for **that modular operation**, not for concatenating the
decimal representations of the full sums, computing their SHA256 or using
the sums as other kinds of key.

## Full model

The original 14×14 matrix is used, with 101 one-bits and the checked color
positions. For each combination of four backgrounds and one hundred remainder pairs:

1. Compute the 14 row sums or the 14 column sums.
2. Reduce each sum mod 10, consider both directions of the list and
   all the 14 cyclic alignments.
3. Repeat that list along the whole DBBI or FAED.
4. Apply `P = C + K`, `P = C - K` or `P = K - C`, digit by digit,
   always mod 10. There is no carry between decimal places.
5. Use `a=1..i=9` in `C`, allowing any **one** of the nine letters
   to also represent zero, independently per occurrence.
6. Examine the whole field original and reversed. Interpret `P` as
   a single decimal number and require all the minimal bytes to be
   below 128. No position is discarded.

Equal operations are gathered in the form `P_i = s × C_i + t_i (mod 10)`,
with `s` equal to 1 or −1 and `t` of length 14. That deduplication preserves
all the possible results of the declared family.

## Full results

| Measure | Total |
|---|---:|
| Key constructions | 22,400 |
| Distinct keys | 22,038 |
| Distinct operators after gathering equivalences | 60,695 |
| Operator × field × direction | 242,780 |
| Cases including the nine zeroable letters | 2,185,020 |
| Complete cases | 2,185,020 |
| Search nodes | 6,888,788 |
| Exclusion certificates | 4,536,865 |
| Seven-bit outputs of FAED | 0 |
| Seven-bit outputs of DBBI | 39 |
| Interrupted cases | 0 |

The 39 outputs are distinct bytes: 18 in the original order of DBBI and 21 in the
reverse, always allowing `b=0/2`. None consists only of printable
ASCII and TAB/LF/CR. The best printable fraction, 94.74%, still corresponds
to a sequence of disconnected symbols with controls; it is not a message.

The seven-bit condition does not change with the reversal of the byte order.
Therefore, the 39 outputs were considered in both orders for the
following tests, giving **78 distinct materials**.

## Verification and oracles

The independent verifier rebuilt explicit numeric matrices,
all the lists and all the operators. The searcher uses coefficients of
counts; the verifier sums the cells of the matrix. The two agree
on the complete family.

For each case, the verifier regenerated the digit domains, counted the
seven-bit integers in each excluded interval and checked that the mask
prefixes do not overlap and cover all the assignments. It also redid
each of the 39 candidates. **All the 2,185,020 cases and 4,536,865
certificates were checked, without divergence.**

Controls: 90 comparisons of the optimized searcher with the previous
algorithm, 54 recoveries of planted messages, independent enumeration of
65,536 small integers and counts at 300 larger widths.

Each material was used directly and as hexadecimal SHA256 on the
SMALL, TAIL32 and COSMIC blobs, with EVP-SHA256 and EVP-MD5:

- **156 distinct passwords, 936 AES decisions**.
- Two paddings accepted: COSMIC/MD5 and TAIL32/SHA256. Their full
  bodies have, respectively, 37.23% and 46.84% of printable or whitespace bytes.
  No structure was identified that authenticates those openings.
- **356 distinct valid scalars**, coming from the SHA256 of the
  materials and from all the contiguous 32-byte windows, were checked
  against the prize's public key and its negation: zero matches.

A second implementation with PyCryptodome 3.23.0 and coincurve 21.0.0
checked **all the AES decisions**, including rejections, the two
bodies with padding and all the curve points. The known phase 3.2 and the
secp256k1 generator served as positive controls. The target public key was
independently converted into `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`.

Isolated padding does not demonstrate a correct password. Likewise, the
absence of seven-bit text does not rule out a binary intermediate or
a different representation.

## Scope and reproduction

The result eliminates the reading of FAED as seven-bit text in this
family, regardless of the fixed integer weights chosen for blue
and yellow. It does not identify the intended role of `matrixsumlist`.

Still out of scope: different weights per cell, other black/white
weights, alphabets other than `a=1..i=9`, more than one
zeroable letter, concatenation of the full sums, decimal carry, non-additive
operations, other routes and different final representations.

```powershell
node solver/color_residue_decimal.cjs
node solver/verify_color_residue_decimal.cjs
```

Artifacts: [specification](spec.json), [operators](operators.json.gz),
[cases and certificates](cases.jsonl.gz), [summary](summary.json),
[39 candidates](candidates.json), [AES tests and scalars](oracles.json),
[structural verification](verification.json),
[verification with independent libraries](oracle_verification.json).

Programs: [searcher](../../solver/color_residue_decimal.cjs) and
[verifier](../../solver/verify_color_residue_decimal.cjs).
