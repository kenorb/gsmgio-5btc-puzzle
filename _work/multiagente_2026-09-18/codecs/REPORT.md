# Correction of the cp273 direction of the key oracle

## Hypothesis recorded before the change

The authenticated plaintext of phase 3.2 contains the 1,539 bytes of the Beaufort
published under the transformation `ASCII.decode('cp273').encode('latin-1')`.
The oracle of 17/09 covered the conventional EBCDIC transformation, in the opposite
direction. Finite hypothesis: adding the exact inversion of that transformation
recovers hex64/WIF keys planted in that format, preserving offsets and
without joining fragments separated by non-encodable bytes.

This corrects the oracle's coverage; it does not reopen a cryptographic
family nor claim that the historical plaintexts contain a real key.

## Planned coverage and controls

- Full reproduction of the 1,539 bytes of phase 3.2, with the authenticated
  password, AES-256-CBC and EVP-SHA256; the expected position in the plaintext is 447.
- Phase 2 and checkerboard 3.2.2 through the kit's self-test, run without bytecode.
- Two synthetic keys, compressed/uncompressed pubkeys, hex64 and
  WIF in both cp273 directions; initial position and after unmappable bytes.
- Latin-1 byte `0xaf`, not encodable in cp273, becomes a one-byte
  delimiter. Fragments on either side are not concatenated.
- Null with 100 shufflings preserving the counts of the encoded buffer.
- No real key will be published; records contain only counts,
  offsets, synthetic addresses and hashes of the public artifacts.

## Result

Before the change, the kit's self-test passed. An in-memory reproduction
found the inverse transformation of the 1,539 bytes at offset 447, while
the conventional one did not appear. A hex64 planted in that representation was not
found by the previous oracle and was found after restoring the bytes.
The persisted controls of the correction passed on 18/09/2026:

- 24 positive cases: two synthetic targets, two cp273 directions,
  hex64/compressed WIF/uncompressed WIF and offsets 0/2.
- All 256 byte values were checked against strict codec calls.
  Only `0xaf` is not mappable and becomes ASCII `?`. Using `errors='replace'`
  directly would be inadequate: the codec would produce `0x6f`, the ASCII letter `o`,
  which belongs to the WIF alphabet.
- 12 candidates split by `0xaf` were rejected: there was no concatenation
  of fragments nor shift of the offsets.
- 100 shufflings of the encoded hex64 preserved the counts and
  produced 100 real scalar attempts, with zero hits.
- The synthetic control that previously failed had zero hits in the old views
  and one hit through the new `cp273-inverse` view, at offset 0.
- Phase 2, checkerboard 3.2.2 and the full restoration of the 1,539 bytes of phase
  3.2 were reproduced. The excerpt starts at offset 447 of the 2,422-byte plaintext and
  does not appear in conventional EBCDIC.

The module kept the conventional cp273 path and added only the new
textual view. It does not add raw32 windows over transformed bytes.
SHA256 of `oracle.py` frozen for the new scan:

`1b927716a5339a5a8cabe8527f1d7197e9bf539fdb508f25562dabafd45eec8d`.

Evidence in [`controls.json`](controls.json) and [`summary.json`](summary.json).
The summary contains no private keys. This execution did not scan the historical
corpus; measuring the effect on real data is left to the complementary campaign.

The independent review of `oracle_review`, read-only, also checked
all 63 possible interior cuts of a planted hex64, offsets
0/1/2, the full table and the real excerpt. It found no coverage
failure or shift; those additional tests do not replace the
reproducible artifacts above.

## Reproduction

Run `solver/multiagente_2026_09_18/audit_codecs.py --out <new-folder>`
with the Python 3.12 indicated in AGENTS.md and the `-B` option. The script uses only
local files, refuses to overwrite existing controls/summary and records
hashes of the oracle, controls, auditor and public sources. The phase 3.2
antecedent is reproduced by SHA256 derivation and AES independent of the kit.
