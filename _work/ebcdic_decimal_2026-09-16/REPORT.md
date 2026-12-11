# Decimal reading in EBCDIC 1141 — 16/09/2026

**No final password found.** The three bounded readings below were
completed and checked by independent algorithms, with no candidates. There were no
AES or private-key tests in this round, since no output passed the
declared character repertoire.

## Clue and hypothesis

Phase 3.2 associates "One for one, four for one" with IBM EBCDIC 1141. The clue already has
one application in the solved phase; reusing it in SalPhaseIon is a hypothesis,
not an additional confirmed instruction. It motivates checking a limitation of the
previous negatives: EBCDIC bytes of letters are normally not ASCII bytes.

According to the [Microsoft code page table](https://learn.microsoft.com/en-us/windows/win32/intl/code-page-identifiers),
1141 is the German variant with euro. The local table was obtained from
`System.Text.CodePagesEncodingProvider`, page 1141, on .NET 10.0.11.

The test accepts **98 text characters**: ASCII 32–126, TAB, LF, and CR,
represented by their respective EBCDIC bytes. For example, `ABCabc012` uses
`c1 c2 c3 81 82 83 f0 f1 f2` in hexadecimal. Plausible English is not required;
the constraint is only the repertoire, applied to the whole field.

The table was compared byte by byte with Python's `cp273`. For these 98
characters, the bytes and characters match entirely. Outside the repertoire,
there are two recorded differences: `0x9f` (currency/euro) and `0xbc`
(overline/macron). Therefore, this comparison does **not** claim equivalence
of the full Unicode tables.

- [1141 table and provenance](./encoding.json).
- [Independent check of the repertoire](./encoding_verification.json).

## Complete models

DBBI and FAED are used in full, in the original and reversed orders.
In each alphabet model, the occurrences of the chosen letters may
independently be zero or their positive digit.

1. Literal alphabet `a=1,…,i=9`, with zero, one, or two zeroable letters:
   `4 × (1+9+36) = 184` configurations per reading.
2. All the `9!` bijections of `a..i` with `1..9`, with any one of the nine
   letters zeroable: `4 × 9 × 362,880 = 13,063,680` configurations per reading.

The numbers below count configurations, not unique passwords. There is overlap
between models that allow zero but choose to keep all the digits.

| Reading of the digits | Configurations | Result |
|---|---:|---|
| Full decimal integer → minimal EBCDIC bytes | 13,063,864 | 0 candidates |
| Concatenation of the minimal decimal codes of each byte | 13,063,864 | 0 complete segmentations |
| Concatenation of the decimal codes of each byte, always with three digits | 13,063,864 | 0 complete segmentations |

The first reading covers both byte orders: belonging to the repertoire
is a condition invariant under reversal. The integer search visited
**19,018,074 nodes**, without interruption or limit reached. The code search
considered all the zero masks and all the code boundaries.
Its automaton decides feasibility exactly; it uses no linguistic classifier.

## Check and controls

For the integers, the searcher uses the smallest permitted integer above the lower
endpoint of each interval. The verifier uses another operation: it counts
permitted integers up to each endpoint and confirms whether the interval is empty. It reconstructs
coefficients and maps independently and walks the branches in reverse order.
The **13,063,864 cases and 19,018,074 nodes** matched, with zero results.

The successor was checked on all the 65,536 integers below 2¹⁶; the search
had 81 comparisons with enumerated masks and 30 recoveries of planted
texts. The independent counter had another 65,536 controls and 260
length boundaries. The verifier only accepts a finished run;
the first call, made early during the search, was refused by that guard.
The later call finished normally and produced the artifact below.

For the codes, the searcher tracks possible prefixes of decimal words.
The verifier tracks the positions where a new byte may start, using
one-, two-, and three-digit numeric tables. It uses another enumeration of the
bijections and confirms all the **26,127,728 cases**, without importing the searcher.
162 planted messages were recovered; the search also had 162 grammar
comparisons, and the verifier checked 34,992 entries of its tables.

- Integers: [specification](./spec.json), [result](./summary.json),
  [verification](./verification.json).
- Codes: [specification](./codepoints/spec.json),
  [result](./codepoints/summary.json), [verification](./codepoints/verification.json).

## Reproduction

With Node.js and the preserved local input files:

```powershell
node solver/ebcdic_decimal.cjs
node solver/verify_ebcdic_decimal.cjs
node solver/ebcdic_codepoints.cjs
node solver/verify_ebcdic_codepoints.cjs
```

The verifiers must run after the respective searchers finish.
The tables are already preserved; there is no network access in the four programs.

| Source | SHA256 |
|---|---|
| [Integer search](../../solver/ebcdic_decimal.cjs) | `b1a14c3caf511dc4c9b080df6c39c0342c12bc29568f567acaf5636a5c930f0d` |
| [Integer verifier](../../solver/verify_ebcdic_decimal.cjs) | `5a091a40f62cbf18e2dd15cdfc112519141bb927a3efca63f1e6eb457c7dbd43` |
| [Code search](../../solver/ebcdic_codepoints.cjs) | `874f1ecce50d0edbea7dc8b3846b03617df17dbc725c885bfd17adb3f864f742` |
| [Code verifier](../../solver/verify_ebcdic_codepoints.cjs) | `b4f235f668ae07eef24ddd0b5c9f7fc85659a63e942a73d0d1f142fffae273a6` |

Canonical input: SHA256
`2e58c16a953bc22c2361adb5124f43d8fe624d15e3c90858349dcb25ecefedc6`.
The artifacts also link the hashes of the helpers and of the table.

## Limits

This rules out the three direct readings in the specified repertoire. It does not rule out
EBCDIC with other characters, compression, an additional cipher, removal of
symbols, other transpositions, or other numeric code conventions.
With an unknown alphabet, two zeroable letters were not covered; with
a literal alphabet, three or more were not either. The operational meaning of
`yellowblueprimesmatrixsumlist` and the password of the final blobs remain open.
