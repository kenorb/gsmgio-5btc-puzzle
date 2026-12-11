# Brotli and Zstandard headers in the decimal conversion

**No password or message recovered.** Brotli was ruled out for DBBI in
both directions and for FAED in the original order, under the model below. Reversed
FAED was searched partially: there is no candidate found nor active process,
but there are unexamined configurations. No exclusion is claimed for that fourth case.

## Model

Use the full original fields, `a..i=1..9`, allowing each occurrence
of `g` to independently represent 0 or 7. Convert the whole decimal
number into its minimal big-endian bytes and require a single complete Brotli
stream, with no leftover bytes. The decompressed content may be binary;
there is no English or ASCII filter.

This is a representation hypothesis, not an operation indicated by the creator.
It extends the [previous compression round](../compressed_payload_2026-09-11/REPORT.md),
which explicitly did not cover Brotli. It does not alter ciphers, bases, positions of the
symbols or endianness to favor an output.

The format used is the Brotli of [RFC 7932](https://www.rfc-editor.org/rfc/rfc7932.html),
with its standard static dictionary, without an external dictionary or the Large
Window extension. A prefix that still needs input is not treated as invalid.
Format errors are separated from lack of input and from resource problems,
following the categories of the
[decoder API](https://github.com/google/brotli/blob/v1.1.0/c/include/brotli/decode.h).

## Results and coverage

| Field | Symbol direction | Tree decisions | Result |
|---|---|---:|---|
| DBBI | Original | 1 | All 1,024 masks ruled out |
| DBBI | Reversed | 7 | All 1,024 masks ruled out |
| FAED | Original | 275 | All the `2^107` masks ruled out |
| FAED | Reversed | 200,000 | Partial, no candidate |

Each branch fixes some choices of `g`; the remaining ones define exact
integer bounds. The initial bytes common to the extremes are equal over the whole
interval. If those bytes already violate the format, all the masks of the branch
are rejected. This allows covering `2^107` without enumerating each mask.

In original FAED, 138 certificates close the tree: 127 rejections of the
Huffman structure and eleven of the code lengths. No exhausted
resource or incomplete prefix was turned into an exclusion in that tree.

In reversed FAED:

- Total: `162259276829213363391578010288128` masks.
- Ruled out: `83664939615063140498782411655066`.
- Pending: `78594337214150222892795598633062`, in 97 saved branches.
- The limit of 200,000 nodes ended the run, with no complete stream found.

The fixed initial header of reversed FAED declares a last meta-block of
**4,366,425 bytes**. The count comes from the header bits; it does not prove that
the rest is a valid stream. The complete inputs checked in that
probe produced at most 1,755 bytes before error or lack of input.

The searcher's output ceiling is 1 MiB. If it were hit, the branch would be
marked pending, never ruled out. No error of that kind occurred in the
saved certificates.

## Checks and controls

- Python rebuilt the decimal bounds without reusing the weights of the program
  Node, redid the prefixes and verified that the mask intervals are
  disjoint and cover exactly each domain, including the pending branches.
- All the certificates were re-examined by the Brotli decoder in
  stream mode of Python. The complete inputs classified as
  truncated still do not finish; the prefixes classified as invalid
  raise a format error.
- Node and Python use separate bindings of the same Google Brotli
  1.1.0 library. That comparison does not constitute two independent
  decompression algorithms.
- A direct read of the bits, without the Brotli library, checked the five
  DBBI certificates: the alignment bits of an uncompressed meta-block are
  non-zero, contradicting section 9.2 of the RFC.
- 1,028 prefixes of valid controls were verified in Node and 812 in
  Python. The first battery of planted searches recovered seven of twelve;
  the remaining five hit the limit and stayed partial, with no false
  exclusion. An additional battery of **42 short constructions**, all completed,
  recovered the controls and compared the full set of results with
  **1,536 mask enumerations**.

## Zstandard

The same four domains also do not contain the header of a Zstandard
frame nor the sixteen skippable frame headers specified
in [RFC 8878](https://www.rfc-editor.org/rfc/rfc8878.html#section-3.1).
The fixed prefixes that provide the contradiction are, respectively:

```text
DBBI original:  21 38 0d 66 46
DBBI invertido: 28 f7 3f
FAED original:  1b
FAED invertido: 12 0b 54 a8 2e c2 74 b3 b6 00 37 4b 4f
```

That header exclusion holds for the whole domain in both directions;
it does not amount to ruling out frameless blocks, data at different offsets or
other transformations before decompression.

## Artifacts and reproduction

- [Specification](spec.json)
- [Trees, certificates and pending items](cases.json)
- [Python verification](verification.json)
- [Header reading and additional controls](header_and_controls.json)
- [Independent check of the headers](header_verification.json)
- [Searcher](../../solver/brotli_decimal_constraints.cjs)

SHA256 of `cases.json`:
`d6b9f78b57b02c0ff2759b4167987a25ed1fef838056248590bf12f101223688`.

`node solver/brotli_decimal_constraints.cjs` reproduces the round on a copy
without `cases.json` in the output directory. The program refuses to overwrite the
existing result and exports `search`, `domain` and `classify` for read-only
queries. The Python verification was run inline. Its Brotli
module is isolated in `_runtime/`, outside version control; the puzzle
environment was not altered.

There was no candidate password to test in AES in this round. The negative of the
original order weakens that specific representation of FAED; enlarging
indiscriminately the bounds of the reversed order does not determine the intended
operation of `matrixsumlist`.
