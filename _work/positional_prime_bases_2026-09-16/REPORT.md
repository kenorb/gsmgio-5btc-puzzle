# Matrix rows interpreted in prime bases

16/09/2026. **No final password validated.** The decimal concatenation of
the 14 rows or columns, read as numbers in a prime base, was excluded for
DBBI in the model below. For FAED we obtained only necessary bounds; a
complete search of the digit pairs was not done.

**Update of 16/09/2026:** those FAED bounds were later completed by a
[prefix proof](../positional_prime_prefix_2026-09-16/REPORT.md)
and an [extension to any order of the 14 numbers](../positional_prime_order_2026-09-16/REPORT.md).
Both received an independent check. The declared model was also excluded
for FAED; the section below preserves the result of the initial step.

## Model and bounds

The base `r` is prime. All blue cells receive a prime digit `p` and all
yellow ones a prime digit `q`, with `2≤p,q<r`. The strict inequality is
part of this positional-representation hypothesis, not a confirmed
instruction of the puzzle. Cells without color use independent weights 0
or 1 for the original black/white bits. The nearly white cell follows its
bit.

Each row or column is evaluated with the positional weights `r^13,…,r^0`,
also inverted. Their 14 values are written in minimal decimal and
concatenated. There are 16 profiles of the matrix, for each of the two
fields.

For any base, the minimum length occurs by relaxing both color digits to
2. An upper bound occurs by relaxing both to `r−1`, even when that number
is not prime. Those lengths are monotone in the base. Binary search finds
the necessary interval of bases, and integer division identifies all the
primes within it. The bounds cover arbitrarily large bases; there is no
arbitrary prime ceiling chosen for the test.

## DBBI: complete exclusion in this model

In 14 of the 16 profiles, no prime lies in the interval compatible with
DBBI's 91 characters. In the two remaining profiles, the base is
necessarily 3 and the two prime digits are necessarily 2.

| Remaining profile | Decimal zeros | Highest count of one positive digit | Maximum sum |
|---|---:|---:|---:|
| Rows, inverted positions, black 1/white 0 | 10 | 14 | 24 |
| Columns, direct positions, black 0/white 1 | 7 | 13 | 20 |

DBBI has **25 occurrences of `b`**. Under any fixed bijection of the
positive digits with `a..i`, one letter may represent its digit and
receive all the zeros; even that concession yields at most 24 or 20
occurrences. Hence both profiles are impossible.

That frequency contradiction is independent of the order of the 14
rows/columns, of the field direction and of how many letters may also
represent zero. It does not cover color weights greater than or equal to
the base, merging two positive digits into one letter, separators or
additional transformations.

## FAED: bound, without a general exclusion

Two profiles admit no prime base by length. In the others, the necessary
intervals include primes between 1,181 and 29,501, varying with the
profile. The complete lists are in the data; the global interval does not
mean that all primes in it are possible in all profiles.

The `p,q` pairs of those cases **were not exhausted**. A compatible length
does not imply a match with FAED's 570 symbols. This step produced no
plaintext, password candidate, AES test or private key.

## Verification and reproduction

The 32 sets of bounds were checked by another implementation in Python,
using Horner evaluation with arbitrary integers, inequalities at both
extremes and primality by division. The two value lists of DBBI and their
histograms were also independently reconstructed. The generator checked 64
controls of known prime base.

```powershell
node solver/positional_prime_bounds.cjs
```

[All intervals](cases.json), [the two DBBI cases](residual_dbbi.json),
[summary](summary.json), [independent verification](verification.json),
[program](../../solver/positional_prime_bounds.cjs).

SHA256 of the program:
`51ce1ea2ee5e37c49d05fcca397ef0ebf93def4270c5900c514466e4126afbb6`.
SHA256 of the intervals:
`a8536dc55a67dbde4666a4f6364e2d0be433284daab58ecd9f7ddcb47b3c89fc`.
