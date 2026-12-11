# Zero-free encodings, without a community word choice

**17/09/2026 — there was no authenticated opening nor the prize key.** The round
started from the a–i alphabet and the full lengths of DBBI/FAED, without fixing
L84, Bifid, prime markers or a phrase extracted from Telegram.

## Hypotheses and coverage

| Model | Full coverage within the model | Result |
| --- | ---: | --- |
| Bijective base 9: digits 1–9, full integer, minimal bytes | 9! maps × two fields × two directions = 1,451,520 | No fully seven-bit output; no 32-byte frame + four-byte checksum in DBBI, in either byte order |
| Decimal ASCII/CP1141 codes with **all zeros erased** | 9! maps × four fields/directions × six repertoires = 8,709,120 | FAED incompatible in all; DBBI admits 192,969 models of the wide repertoire |
| Two trits per symbol, five trits per byte | 9! maps × two directions of FAED × adjacent pairs/separated coordinates = 1,451,520 | No fully seven-bit output |

Bijective base is not the usual base-9 conversion with digits 0–8 already tested in the
history. The second hypothesis removes the zero digit from each decimal code;
it does not replace it with a letter nor choose positions to insert it. The third
uses FAED's 1,140 trits to form exactly 228 bytes. DBBI's 182 trits
do not fit entirely in that grouping and stayed outside this model.

The six repertoires are ASCII and CP1141, each with lowercase/space,
uppercase/space or visible ASCII plus TAB/LF/CR. All segmentations of
codes are considered in the compatibility decision.

DBBI had 78,480 ASCII models in the original direction, 114,480 in the reversed one and nine
CP1141 in the reversed one. No single-case-plus-space repertoire worked.
These numbers represent compatible grammars; they do not represent readable
messages or correct passwords.

## Continuation of the positive models

All **10,356 texts** of the nine CP1141 models were enumerated. In the
ASCII models, the pre-existing Norvig dictionary admitted 113,108 models and
309,717,866,762,148,758,807 paths. The filter is permissive: acronyms, names and
punctuation can produce meaningless sequences. Only the best path of each model was tested, prioritizing letters, fewer separators and word
frequency. **Those ambiguous paths were not exhausted.**

The exact grammars of a 64-character hexadecimal
key and a 51/52-character WIF were also checked. No model passed. The additional
check of hexadecimal with arbitrarily mixed case also gave
zero, even before the length restriction.

The 123,464 distinct materials were used directly and as hexadecimal SHA256
against the three **original** AES blobs, with EVP_BytesToKey SHA256 and
MD5: **1,481,568 AES decisions**. The 5,772 paddings valid by chance had at
most 58.23% visible ASCII/controls bytes. None reached the
85% filter or contained the `Salted__`/`U2FsdGVk` markers.

The comparison on the curve tested 5,485,056 distinct scalars: hashes of the
materials, the full material when it had 32 bytes, all 32-byte
windows of the padded results in both orders and hashes of those
results. **None generated the prize's original public key.** It is not
claimed that every possible binary content or every ASCII segmentation was
tested.

An additional structural test treated the nine symbols as the eight Brainfuck
commands plus one ignored symbol. No possible pair of brackets has
equal counts and all balanced prefixes, in the full fields and
in both directions. This excludes only that literal reading as a complete
program, without rotations, cuts or other transformations.

## Check and reproduction

The [independent checkpoints](independent_verification.json) record:

- DP of boundaries, different from the producer's prefix machine, reproduces
  the 8,709,120 zero-free code decisions;
- arithmetic in blocks of 16 digits reproduces the 1,451,520 base-9 decisions;
- grouping of five symbols reproduces the 1,451,520 ternary decisions;
- PyCryptodome reproduces all the AES decisions, including the padding bytes;
- coincurve/libsecp256k1 compares the candidates with the prize's public point;
- the known AES control of phase 3.2 opens 2,422 bytes, SHA256
  `b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34`.

The producers passed nine bijective-base controls, 18 zero-removal
controls, four trits controls and known text/hex-digit controls. The
permutation enumeration was checked by independent lexicographic
coverage and uniqueness of the 362,880 maps.

At the repository root, with Node 24, use **new folders**:

```powershell
node solver/zero_free_numerals.cjs _work/zero_free_repro/run1
node solver/zero_free_plaintexts.cjs _work/zero_free_repro/run1 _work/zero_free_repro/plaintexts
node solver/ternary_byte_packing.cjs _work/zero_free_repro/ternary
node solver/verify_zero_free_numerals.cjs _work/zero_free_repro
```

Inputs: `_work/prime_geometry_2026-09-11/inputs.json`; local table
`_work/ebcdic_decimal_2026-09-16/encoding.json`; local corpus
`_work/checkerboard_exact_mask_2026-09-16/count_1w.txt`. The codes used
are fully in the [spec](run1/spec.json), with hashes of the dependencies.
The corpus does not come from Telegram. The historical field
`dictionaryBestPathsAuthenticated` in the JSON counts **tested** paths, not
authenticated ones: `authenticatedSolution` remains false.

AES decisions SHA256:
`250ce858019d381edd0e9b76ac4f4b33163d2aafa0cb171be953943a048faab2`.
Large outputs remain local; summaries, specifications and controls are
compact. There is no process of this campaign still running.

The result restricts these direct representations. It does not exclude an additional
cipher, another encoding, binary data or the ASCII paths not
selected by the language filter.
