# Color keys with decimal carry

16/09/2026. **No final password recovered.** The family of all the
fixed integer weights of blue/yellow was examined with integer sum and
subtraction, including carry between digits. FAED produces no seven-bit
bytes; the DBBI candidates yielded neither an authenticated decryption
nor the prize's public key.

## Difference from the previous round

The [previous test](../color_residue_2026-09-16/REPORT.md) operated on
each digit separately. For example, `18 + 05` produces `13` without
carry, but `23` in the integer sum. That result cannot be used
to automatically rule out the second operation.

The same family of lists of the original 14×14 matrix is kept:

- Blue and yellow receive any fixed integers per color.
- Black and white receive, independently, 0 or 1.
- The 14 row or column sums are reduced mod 10.
- The list is used in both directions and in all cyclic alignments.

Since the sums are reduced **before** the next operation, the one hundred
remainder pairs for blue/yellow still cover all the integer weights,
including all the primes with no numeric ceiling. That statement does not cover
concatenating the full values of the sums before reducing them.

The 22,400 constructions produce **22,038 distinct lists**, identical to those
of the previous round. Each 14-digit list is repeated and cut to
have the same decimal width `L` as the field. That is the integer `K`.

## Two interpretations of the carry

The three operations `C + K`, `C - K` and `K - C` are examined:

1. **Mod `10^L`:** it keeps the decimal width, discarding the final carry
   and converting negative results to their non-negative remainder.
2. **Ordinary non-negative integer:** it keeps the final carry. A
   negative result has no unsigned byte representation in this
   model and is rejected.

`C` is the whole DBBI or FAED, in original and reverse order, with `a=1..i=9`.
Any **one** of the nine letters may also be worth zero per occurrence,
independently. Leading zeros do not change `L`, which remains
defined by the original field. The result must have all its minimal
bytes below 128.

## Result and check

| Family and field | Complete cases | Paths that produce seven-bit bytes |
|---|---:|---:|
| Mod `10^L`, DBBI | 1,190,052 | 29 |
| Non-negative integer, DBBI | 1,190,052 | 26 |
| Mod `10^L`, FAED | 1,190,052 | 0 |
| Non-negative integer, FAED | 1,190,052 | 0 |
| **Total** | **4,760,208** | **55** |

There were no interrupted cases. 13,677,754 nodes were traversed and
**9,218,926 exclusion certificates** were produced. The counts are of
declared configurations; some operations may coincide, such as adding
or subtracting a zero key.

The 55 DBBI paths correspond to **38 distinct byte sequences**,
all with the letter `b` representing 0 or 2. None is formed only of
printable ASCII and TAB/LF/CR; the highest printable fraction is 89.19%.
None of those 38 sequences coincides with the 39 of the round without carry.

An independent verifier rebuilt the matrices and all the keys.
To check each interval, it computes the integer quotients and splits
the interval at the boundaries of `10^L`, instead of reusing the searcher's
transformation. On the common results, it checks the non-negative part.
It counts the seven-bit integers in each interval and verifies the complete
coverage, without overlap, of all the masks. All the cases,
certificates and candidates were reproduced without divergence.

Controls: 1,350 comparisons with direct mask enumeration, 204
recoveries of planted messages, 2,640 independent checks of
interval images, 65,536 small integers and 300 larger widths.

## Validation of the candidates

The two byte orders generated 76 distinct materials. Each was used
directly and as hexadecimal SHA256, on the SMALL, TAIL32 and COSMIC blobs,
with EVP-SHA256 and EVP-MD5:

- **152 distinct passwords and 912 AES decisions**.
- Three paddings accepted, all with EVP-MD5: one TAIL32 and two SMALL. The
  79-byte bodies have printable fractions of 35.44%, 39.24% and 44.30%.
  None showed a structure that authenticates the opening.
- **342 distinct valid scalars**, coming from the SHA256 of the
  materials and from all the 32-byte windows, with no coincidence with the
  prize's public key or its negation.

PyCryptodome 3.23.0 and coincurve 21.0.0 reproduced all the AES decisions,
including rejections, the three full bodies and all the curve points.
The known phase 3.2, the secp256k1 generator and the conversion of the pubkey into
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` served as controls.

## Limits and reproduction

This round closes the carry gap **for those reduced keys and
that conversion into seven-bit bytes**. It does not identify the correct
values of the colors. It does not cover concatenation of the full sums,
different weights per cell, other black/white values, another digit
substitution, several zeroable letters simultaneously or a different binary
representation. Isolated padding still has no authentication value.

```powershell
node solver/color_residue_carry.cjs
node solver/verify_color_residue_carry.cjs
```

Artifacts: [specification](spec.json), [keys](keys.json.gz),
[cases and certificates](cases.jsonl.gz), [summary](summary.json),
[candidates](candidates.json), [oracles](oracles.json),
[structural verification](verification.json),
[independent cryptographic verification](oracle_verification.json).

Programs: [searcher](../../solver/color_residue_carry.cjs) and
[verifier](../../solver/verify_color_residue_carry.cjs).
