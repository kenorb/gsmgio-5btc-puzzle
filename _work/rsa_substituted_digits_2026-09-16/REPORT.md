# Per-character RSA with unknown digits

**Later update on 16/09/2026:** the sixty limited cases below were
concluded by exact enumeration and independent checking: 58 incompatible
and two compatible. The current state is in the
[conclusion report](../rsa_pending_dfa_2026-09-16/REPORT.md).
This document and `final_status.json` preserve the numbers of the
previous round.

**No final password found.** The test of texts with only letters and
spaces was completed and checked. For the broader ASCII repertoire,
sixty models remain inconclusive. All processes of this round finished;
there is no search running.

## Premise removed

The [previous round](../rsa_color_blocks_2026-09-16/REPORT.md) kept
`a=1,…,i=9`. This one allows **any bijection** of those nine symbols to
the positive digits and, additionally, up to two letters allowed to be
zero independently at each occurrence. The search builds the map while
walking through the numbers; it does not assume the values
b=2/e=5/f=6 in this extension.

They are the same RGB prime-factor moduli, plus `47·23`, and all
invertible classes of exponents: 26,473 modulus/exponent pairs.
DBBI/FAED, two senses and minimal/padded decimal give eight
configurations per pair. Each was examined in two repertoires:

- letters A–Z/a–z and space;
- ASCII 32–126, TAB, LF and CR.

This gives **423,568 existence decisions**, each covering the space of
bijections and zero choices. They are not 423,568 password attempts.
One character per modular block is kept; larger blocks and other moduli
are outside this test.

## Search and verifications

The first program unifies symbol/digit relations per decimal words,
memoizes impossible states and uses a limit of 50,000 states per search.
States that reach that limit are recorded as **inconclusive**.
There were twelve controls with planted messages and sixteen small cases
checked by enumeration of bijections, masks and segmentations.

The independent verifier computes the codes with BigInt and searches
words from the end of the field, using string assignments instead of the
producer's numeric map. It re-encrypted the witnesses and confirmed all
423,120 initial negatives. It also resolved part of the previously
inconclusive cases; its limit of 500,000 states remains explicit.

The twelve letters/spaces pending cases were concluded by an extension
of the first method and confirmed by the second. The largest cases of
that extension used 125,815 states; no alphabetic witness appeared.
An additional round examined 271 ASCII pending cases. Eleven negatives
that still needed checking were reproduced by the independent verifier
with the word direction reversed.

## Contradiction of the two-digit blocks

For `n=74`, all ciphertext numbers are below 74. If they are zero-padded
to two digits, each consecutive pair of FAED is a block. In both senses,
all nine letters appear in the first position and each one has at least
seven different letters after it.

The letters assigned to 8 and 9 must be zeroable when they appear in the
first position: a number `8x` or `9x` does not fit. This consumes the two
zeroable letters. The letter assigned to 7 remains 7 and only allows the
numbers 70–73; its neighbors can be the letters of 1, 2, 3 and the two
zeroable ones. There are at most five neighbors, contradicting the
observed minimum of seven.

This proof is independent of the exponent, of the plaintext repertoire
and of the search. It covers 48 decisions, including 24 previously
inconclusive ones. Another implementation recomputed the pairs and the
limit of five.
[Certificate](pair_capacity_certificate.json),
[independent check](pair_capacity_verification.json).

## Consolidated state

| Repertoire | Excluded and checked | Compatible | Inconclusive |
|---|---:|---:|---:|
| Letters and spaces | 211784 | 0 | 0 |
| ASCII/TAB/LF/CR | 211666 | 58 | 60 |

There are no negatives awaiting independent checking. The sixty open
cases and their parameters are in [final_status.json](final_status.json).
The compatible outputs are not recognizable text and do not rule out
other segmentation possibilities within the same model.

## Authentication of the witnesses

The 71 saved witnesses were re-encrypted, producing 57 distinct texts.
Only those witnesses were used as candidates; not all texts of the
compatible models were enumerated.

- 114 direct/hexadecimal-SHA256 passwords, tested against the three blobs
  with EVP_BytesToKey SHA256 and MD5: **684 AES decisions**.
- One accepted padding, with 36.71% of the bytes in the extended
  printable repertoire; it is not an authenticated password.
- **212 distinct scalars**, derived by SHA256 and by windows of
  32 bytes of the body with accepted padding, in both byte orders:
  none matches the prize public key or its negative.

Python/PyCryptodome reproduced all AES decisions and the scalar set;
coincurve/libsecp256k1 repeated the comparisons. The known phase 3.2
password recovered the control plaintext, and the HASH160 of the
reference public key was recomputed.
[Tests](candidate_auth.json), [check](candidate_auth_verification.json).

## Artifacts

- [Specification](spec.json), [first search](summary.json),
  [main verification](verification.json).
- [Concluded letters pending cases](letters_followup.jsonl),
  [additional ASCII round](ascii_followup.jsonl),
  [eleven additional negatives checked](negative_followup_verification.jsonl).
- [State before the last check](consolidation.json) and
  [final state of this round](final_status.json).
- [Searcher](../../solver/rsa_substituted_digits.cjs),
  [independent verifier](../../solver/verify_rsa_substituted_digits.cjs),
  [consolidation and authentication](../../solver/rsa_substituted_oracles.cjs).

The producers refuse to overwrite records. The sixty inconclusive cases
must not be described as rejected. Even the closing of a model would not
rule out other encodings or by itself provide the final password.
