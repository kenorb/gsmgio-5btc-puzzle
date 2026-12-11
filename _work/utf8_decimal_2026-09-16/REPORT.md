# Decimal reading with zeros and UTF‑8 — 16/09/2026

**No final password found.** The direct reading of FAED as UTF‑8 is
incompatible with all models of this round. DBBI admits UTF‑8 sequences
when two letters can become zero, but all contain controls and none
produced a validated decryption or the prize key.

## Clue, hypothesis and difference from the previous tests

The page itself teaches the conversion of a decimal integer into bytes in the excerpts
`lastwordsbeforearchichoice` and `thispassword`. The creator's message #8000,
dated 26/12/2021, says that some characters need to be zeroed. It does not choose
`g`, does not limit the operation to one letter nor determine the encoding of the result.

The recent exclusions of this path required seven-bit bytes. That restriction
does not admit text with accents or typographic quotes. Here the complete
grammar of UTF‑8 was used, with sequences of one to four bytes, without overlong
encodings, surrogates or values above U+10FFFF, as per
[RFC 3629, section 4](https://www.rfc-editor.org/rfc/rfc3629.html#section-4).
Controls and unassigned characters are also accepted by the structural filter.

Fixed model:

1. `a..i` keeps the decimal values `1..9`.
2. One letter or a pair of different letters is chosen. **Each occurrence**
   of those letters may keep its value or become zero, independently.
3. The whole field is read as a decimal number, in the original order or with all
   the symbols reversed. No prefixes, symbols or controls are removed.
4. The number becomes its minimal byte representation, big-endian or little-endian.
   The little-endian order refers to the integer; UTF‑8 has no
   endianness variant of code units.
5. All bytes must form a valid UTF‑8 sequence, without error substitution
   by U+FFFD and without discarding the BOM.

The use of two letters widens the zeroing model. It is a hypothesis, not an
instruction by the author to zero exactly two letters. An additional
cryptographic or transposition transformation remains outside the test.

## Complete results

| Zeroable letters | Cases | Nodes | Excluded intervals | UTF‑8 sequences |
|---|---:|---:|---:|---:|
| One, all 9 choices | 72 | 482 | 277 | 0 |
| Two, all 36 pairs | 288 | 318,460 | 125,966 | 33,408, all in DBBI |
| Total | **360** | **318,942** | **126,243** | **33,408** |

The cases include two fields, two symbol orders and two byte orders.
All searches ended with full coverage of the masks, with no pending nodes. The families overlap; the mask counts must not
be added as distinct password attempts.

For FAED, **no sequence is UTF‑8**, even allowing controls or
any Unicode writing. For DBBI, **all 33,408 sequences contain
some C0/C1 control other than TAB, LF or CR**. None constitutes common
text without those controls. We do not remove those bytes to fabricate a phrase.

## How the coverage was checked

The searcher builds automata for normal UTF‑8 and for the whole byte sequence reversed. From each minimum decimal bound, it finds the smallest
integer that respects the grammar. If that value exceeds the maximum possible
of the branch, all masks of that branch are excluded.

The verifier does not import those automata nor the successor function. It counts
sequences formed by the nine byte models that encode Unicode
values, computing how many fit in each interval. It checked the **126,243
certificates**, their bounds derived from the original fields, the absence of
overlap of the masks and the full coverage. It also rebuilt all
the candidates and verified the digests that feed the AES tests.

Searcher controls: 131,072 short integers compared with a strict `TextDecoder`, 270 recoveries of known texts — including accents, quotes,
Chinese characters and emoji —, 270 comparisons with mask enumeration,
18 invalid boundaries and interrupted-search accounting.

Verifier controls: 131,072 exact accumulated counts, 6,006 membership
tests with a strict decoder and 474 counts of full widths.
These controls are repeated by both runs; they are not additional
independent sets nor password tests.

[One-letter results](summary.json),
[two-letter results](two_symbols/summary.json),
[one-letter verification](verification.json) and
[two-letter verification](two_symbols/verification.json).

## Passwords and cryptographic target

Each of the 33,408 byte sequences was tested in full as a direct password
and as a pre-image of SHA256, whose hexadecimal is the password. The case was
not altered, punctuation removed or Unicode normalization applied.

- **66,816 distinct passwords; 400,896 AES-256-CBC tests**, against the three
  original blobs, with EVP-SHA256 and EVP-MD5.
- **1,487 accepted paddings**, with no validated decryption. The largest fraction of
  printable ASCII or whitespace bytes was 56.97%.
- **33,408 hashes treated as secp256k1 scalars**: no match
  with the prize's public key nor its negation.

An independent inline implementation in Python, with PyCryptodome 3.23.0 and
coincurve 21.0.0, checked **all the AES decisions, including rejections**, the
1,487 full bodies and all the point comparisons. It also decoded
all the candidates with strict UTF‑8 and confirmed its controls. The known phase 3.2
and the secp256k1 generator were the positive controls.

[Oracles](oracles.json), [independent check](oracle_verification.json).

## Consequence and reproduction

This round eliminates the hypothesis that the direct reading of FAED failed
only because of an undue restriction to ASCII, **under the mapping and the zeroing
of one or two letters defined above**. It does not exclude UTF‑8 after another
transformation, another alphabet, three or more zeroable letters, UTF‑16 or binary
data. It does not justify automatically widening the number of zeroable letters:
the multiplication of valid DBBI sequences brought no evidence of a message.

The next investigation must fix an operation prior to
`yellowblueprimes / matrixsumlist` or another primary clue. The operational
meaning remains unknown; SMALL, TAIL32 and COSMIC remain without
validated opening.

```powershell
node solver/utf8_decimal_constraints.cjs
node solver/utf8_decimal_constraints.cjs pairs
node solver/verify_utf8_decimal.cjs
node solver/verify_utf8_decimal.cjs pairs
node solver/utf8_decimal_oracles.cjs
```

Code: [searcher](../../solver/utf8_decimal_constraints.cjs),
[independent verifier](../../solver/verify_utf8_decimal.cjs) and
[AES and secp256k1 tests](../../solver/utf8_decimal_oracles.cjs).
