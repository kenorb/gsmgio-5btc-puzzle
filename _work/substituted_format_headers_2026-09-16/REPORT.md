# Compression signatures with unknown digits

**No final password was found.** This test excludes five families of
headers in the decimal reading described below. Zlib still passes that
constraint; its compatible examples do not constitute decompressions.

## Hypothesis and coverage

Each complete field, DBBI or FAED, is read in the original or reversed
order as a decimal integer. The letters `a..i` may represent any
bijection of the digits `1..9`. Zero, one or two letters are chosen
whose occurrences may, independently, be zero or the digit assigned to
the letter.

The integer is converted into minimal bytes, from the most significant
to the least significant. Those bytes are required to start with a file
signature. The 46 possible sets of zeroable letters, four field/senses
and six formats produce **1,104 cases**. All were concluded and checked.

| Format | Initial constraint | Compatible cases / 184 |
|---|---|---:|
| GZIP with DEFLATE | `1f8b08` | 0 |
| Zlib with DEFLATE | Valid CMF/FLG, window up to 32 KiB | 110 |
| ZIP | any `504b` prefix | 0 |
| bzip2 | `BZh1` to `BZh9` | 0 |
| XZ | `fd377a585a00` | 0 |
| 7z | `377abcaf271c` | 0 |

GZIP and zlib follow respectively the headers of
[RFC 1952](https://www.rfc-editor.org/rfc/rfc1952.html) and
[RFC 1950](https://www.rfc-editor.org/rfc/rfc1950.html). For ZIP, the
constraint was deliberately more permissive than a complete record: only
`PK`, per the signatures in the
[PKWARE specification](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT).
The other references are in the
[bzip2 manual](https://sourceware.org/bzip2/manual/manual.html), the
[XZ specification](https://tukaani.org/xz/xz-file-format.txt) and the
[7z recovery description](https://www.7-zip.org/recover.html).

## How it was proven

A signature and a byte length delimit an interval of integers. The lower
decimal bound allows zeroing the whole initial stretch made of the
selected letters; the first letter outside that set must be positive.
The upper bound uses only the complete field length. The bounds are
conservative, and all possible lengths are covered.

Within each interval, the search tracks decimal position, equality with
the extremes and partial assignments of the digits. A zero is allowed
only in the selected letters. A positive digit must respect the
bijection. When the prefix is already strictly between the extremes, any
legal filling of the suffix provides a witness. The rejections preserve
all legal branches in a certificate, sharing already-rejected states.

There were **7,460 intervals and 28,281 nodes**: 6,642 rejected
intervals and 818 with complete witnesses. Those 818 intervals belong to
the 110 compatible zlib cases. The other five formats were excluded in
all cases.

The verifier does not import the search implementation. It reconstitutes
the formats, intervals and coverage; checks each branch of the
rejections and validates all witnesses as integers, including the
bijection, the zeros, the bytes and the header. The search also passed
96 small cases enumerated directly and 36 planted integers. The internal
controls do not replace the independent check of the campaign's
certificates.

## What remains open

In the zlib cases there are 546 compatible intervals without an
indicated dictionary and 272 with the FDICT bit active. Those numbers
count intervals, not distinct messages or keys. The header does not
validate the DEFLATE stream nor the checksum. No decompression was
produced or sent to the AES oracles at this stage.

A [later stage on the zlib stream](../substituted_zlib_2026-09-16/REPORT.md)
excluded the no-zeros, no-dictionary reading by independent enumeration
of 1,451,520 configurations. The extension with zeros remains
inconclusive.

The result does not cover reversed byte order, removed symbols, omitted
headers, additional prefixes, other bases, three or more zeroable
letters or other formats. In particular, it does not rule out raw
DEFLATE. It also does not demonstrate that compression is the operation
intended by the creator.

## Reproduction and artifacts

```powershell
node solver/substituted_format_headers.cjs
node solver/verify_substituted_format_headers.cjs
```

- [Specification and internal controls](spec.json).
- [Cases, witnesses and certificates](cases.json).
- [Summary](summary.json).
- [Independent verification](verification.json).
- [Search implementation](../../solver/substituted_format_headers.cjs).
- [Verifier](../../solver/verify_substituted_format_headers.cjs).

SHA256 of the cases:
`06e030ae52019395159f4bd7b2604b425528fc59c5ee984fdfbd44b06c6f884a`.
