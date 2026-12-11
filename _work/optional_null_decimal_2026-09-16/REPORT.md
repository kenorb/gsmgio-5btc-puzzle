# Optional removal of symbols and zeros in the decimal conversion

16/09/2026. **No final password or validated prize key.** Three
removal/zero models were completed, covering 360 configurations and all
per-occurrence choices within each model.

The creator mentioned that some characters would need to be "zeroed out"
in message #8000, from 26/12/2021, preserved in the
[primary clues](../review_2026-09-11/primary_clues.json). This does not
specify which characters nor confirm removal. The interpretation as null
symbols is an additional hypothesis, distinct from replacing with zero.

## Models and results

All use DBBI and FAED in full, in both directions, with `a=1,…,i=9` except
for the changes explicitly described. The result is interpreted as a single
decimal integer and converted to minimal bytes. The filter accepts any byte
between 0 and 127, including controls; it is therefore more permissive than
requiring a readable ASCII message. The two byte orders obey the same
seven-bit condition.

| Model | Configurations | Nodes checked | Exclusion certificates | Distinct outputs |
|---|---:|---:|---:|---:|
| One letter: keep or remove each occurrence | 36 | 4,013 | 2,614 | 0 |
| One letter: keep, zero or remove each occurrence | 36 | 25,971 | 17,033 | 22 |
| One letter always zero; another may be kept or removed | 288 | 32,703 | 21,155 | 0 |

In the third row, the two letters are different; all 72 ordered choices
were examined for each field/direction. The zero is fixed in that family,
not an independent choice between zero and a positive value.

The 22 outputs of the second row come only from original DBBI with `b` as
the ambiguous letter. All contain unusual controls and none is fully
printable, even allowing TAB/LF/CR. FAED has no seven-bit output in any of
the three models.

## How the search covers all choices

If there are `m` optional occurrences, the search is grouped by the number
of removals `k`, from 0 to `m`. For each suffix and each `k`, dynamic
programming computes the smallest and the largest possible decimal integer.
The already-decided prefix and those extremes bound an interval that
contains all continuations.

An interval is discarded only when it contains no integer whose bytes are
all below 128. If it cannot be discarded, the search splits over the
keep/remove choices and, when allowed, zeroing. Identical states are
shared; all children and roots were preserved in the compressed files. No
case hit the node limit.

The independent verifier uses another dynamic programming, character by
character with decimal strings, to reconstruct the extremes. Instead of the
successor used by the searcher, it counts directly the seven-bit integers
up to each extreme, using the digits in base 256 and counts in base 128.
It checks each certificate, each transition, each terminal result and the
full coverage of the masks. For each root, the expected count is `C(m,k)`
or `C(m,k)×2^(m−k)`, depending on whether the zero alternative exists.
Summing the roots covers respectively `2^m` or `3^m` choices.

**62,687 nodes and 40,802 certificates** were checked, with 13,580 roots.
The counter passed through enumeration of the first 65,536 integers; 40
exhaustive comparisons checked the suffix extremes. The searcher's controls
included 130 binary masks, 818 ternary ones and planted messages. The
fixed-zero family also recovered `enter`, `hello` and `matrix` with zero
symbols and nulls explicitly encoded.

## Validation of the 22 outputs

The two byte orders produced 44 materials and 88 passwords, using the bytes
directly and their hexadecimal SHA256. SMALL, TAIL32 and COSMIC were tested
with EVP-SHA256 and EVP-MD5:

- **528 AES decisions**, two paddings, no authenticated plaintext;
  the highest printable proportion was 40.51%.
- **352 distinct scalars**, including hashes of the materials/bodies and
  contiguous 32-byte windows, with no match against the prize pubkey or its
  negation.

PyCryptodome and coincurve reconstructed the materials, all AES decisions
and bodies, the set of scalars and all point comparisons. The main program
validated the known decryption of phase 3.2 as a control.

## Limits and reproduction

Other letter/digit bijections are not excluded, nor optional removals of
several letters, one null letter and another independently zero/positive,
UTF-8 with bytes above 127, prior transformations or other interpretations
of the fields. Control characters and isolated padding are not a solution.

```powershell
node solver/optional_null_decimal.cjs
node solver/optional_null_decimal.cjs --with-zero
node solver/fixed_zero_optional_null.cjs
node solver/verify_optional_null_decimal.cjs
node solver/verify_optional_null_decimal.cjs --with-zero
node solver/verify_optional_null_decimal.cjs --fixed-zero
node solver/optional_null_decimal_oracles.cjs
```

Removal: [specification](spec.json), [controls](controls.json),
[summary](summary.json), [verification](verification.json).
Removal/zero: [specification](with_zero/spec.json),
[summary](with_zero/summary.json), [verification](with_zero/verification.json),
[candidates](with_zero/candidates.json), [oracles](with_zero/oracles.json),
[cryptographic check](with_zero/oracle_verification.json).
Fixed zero: [specification](fixed_zero/spec.json),
[controls](fixed_zero/controls.json), [summary](fixed_zero/summary.json),
[verification](fixed_zero/verification.json).

Programs: [searcher](../../solver/optional_null_decimal.cjs),
[fixed-zero family](../../solver/fixed_zero_optional_null.cjs),
[verifier](../../solver/verify_optional_null_decimal.cjs),
[oracles](../../solver/optional_null_decimal_oracles.cjs).

SHA256 of the searcher:
`95a0026cf0052ef950fd95cf7486a4b0928ea89a77691773757eb85eedb84044`.
SHA256 of the verifier:
`3c2eb641bf52955f2a839fcda99c295e10d17f242f6805348066a1bb7768ea3c`.
The summaries identify and record the hashes of each compressed graph.
