# DBBI in the zero cells, primes of the colors and lists of sums

**16/09/2026 — no final password found.** The audit corrected a
count wrongly rejected in the history. The combination of clues tested
below did not open SMALL, TAIL32 or COSMIC nor provide the prize key.

## Correction of the geometry and reach of the old test

The current matrix has 196 cells: **101 ones and 95 zeros**. Its spiral segment
`0..191` decodes exactly the 24 bytes of `gsmg.io/theseedisplanted`:
**101 ones and 91 zeros**. The four remaining bits are `0000`.

The only difference between `MATRIX_IMG` of the historical helper
`gsmg_common.py` and the current matrix is the cell `[7,6]`, spiral index 193.
It lies outside the 192 bits of the URL. Therefore, the old statement of
"102 ones" is incorrect, but **it does not invalidate the distribution of DBBI over the
91 zero cells of that region**. The coordinates used in that distribution
are identical. It was not necessary to repeat the old search for that reason.

The historical note that ordered discarding "91 zeros in the indices 0..191"
was also wrong and was corrected in ENDGAME. This corrects the documentation;
it is not the discovery of a new hidden message.

## New and bounded hypothesis

The old script `dbbi_in_zeros.py` tested the sums of the matrix filled
with uniform values 0, 1 or 9 in the remaining ones. In this round, the two
colors receive prime values derived from their respective RGBs:

1. Fill the 91 zeros of the URL segment, in spiral order, with the complete DBBI
   under `a=1,...,i=9`; consider DBBI direct or reversed.
2. Replace the blue and yellow cells with the prime factors of their
   hexadecimal digit sums, channel sums or full RGB integers.
   These are the same **14 pairs** declared in the
   [round of the color factors](../color_factor_sums_2026-09-16/REPORT.md).
3. Preserve the black bits and the four central zeros. The nine digits of
   DBBI placed in yellow cells are overwritten in this hypothesis.
4. Preserve the digit placed in the near-white `[7,4]`, spiral index 163,
   or zero it. That cell corresponds to position 76 of DBBI, zero-based
   and before the eventual reversal of the field.
5. Sum the rows and columns.

There are **56 matrices**, combining two directions, 14 pairs and two choices
for the near-white cell. This formula is not a confirmed instruction of the creator.
The equality of lengths allows the distribution, but does not prove its intent.

## Lists as direct password ingredients

Rows, columns, their two concatenations and interleaving, each in both
directions, produced **560 lists**. Six exact representations were used:
concatenated digits, comma, space, LF, compact JSON and brackets
with a space after the comma.

For each representation, the list alone, the list followed by one
of the two clauses below and yellow + blue + list + clause were used:

```text
reinsertingtheprimebasicsafterwhichyouwillberequiredto
sheisgoingtodieandthereisnothingyoucandotostopit
```

The **16,800 distinct pre-images** produced **33,600 passwords**, directly
and as hexadecimal SHA256. Against the three blobs, with EVP-SHA256 and EVP-MD5, there were
**201,600 AES decisions**. There were 751 valid paddings; the largest proportion of
printable ASCII/TAB/LF/CR was 53.16%, with no authenticated content.

SHA256 of the passwords and of the bodies with padding, plus the complete bodies
that had the format of a 32-byte scalar or 64 hexadecimal characters,
produced **34,351 distinct valid scalars**. None matched the
prize's public key or its negation.

A separate Python implementation rebuilt the spiral by rings and the bits
from the URL, compared the old/current matrices, redid the factors, matrices,
lists, pre-images and passwords. PyCryptodome reproduced all the AES decisions,
including rejections; coincurve checked all the scalars. The known phase 3.2
and the secp256k1 generator passed as controls.

## Lists as numeric keys for FAED

The 112 basic lists of 14 sums, of rows or columns of the 56 matrices,
generated **10,392 distinct decimal keys**: values modulo 10 or their
concatenated digits, both directions and all cyclic rotations.

Two modes of operation were tested: addition/subtraction/Beaufort digit by
digit modulo 10, or the same operations over the integer modulo `10^L`.
Each occurrence of `g` in FAED may be worth zero or seven; the other letters
keep their value. The complete field in both directions and the minimal bytes
in big-endian or little-endian are used, requiring strict UTF-8. Control
characters are allowed and no language classifier is used.

**249,408 complete cases, 855,896 nodes, 552,652 exclusion certificates,
zero candidates and no pending state.** Each prefix of choices
defines an integer interval; the absence of any UTF-8 in that interval
eliminates all continuations. This covers all the `2^107` masks per
model, without physically enumerating each one.

The verifier rebuilt the keys and the interval bounds. Instead
of the producer's successor algorithm, it counted the UTF-8 integers by byte patterns
of the Unicode scalars. It checked all the certificates and the
coverage without overlap. 36 controls by enumeration passed, 12
planted messages and 16 small intervals of the independent counter.

## Artifacts and limits

- [Specification and historical audit](./spec.json),
  [matrices](./matrices.json), [lists](./lists.json),
  [pre-images](./materials.json), [oracles](./oracles.json),
  [cryptographic check](./verification.json).
- [Model of the numeric keys](./stream_spec.json),
  [results](./stream_summary.json),
  [full check](./stream_verification.json);
  certificates in `stream_cases.jsonl`.
- [Generator and password tests](../../solver/zero_cells_prime_sums.cjs),
  [numeric-key search](../../solver/zero_cells_prime_stream.cjs),
  [interval verifier](../../solver/verify_zero_cells_prime_stream.cjs).
- [Final manifest](./final_qa.json).

The negative holds for the declared rules and formats. It does not eliminate other
operations with the lists, maps other than digits, more zeroable letters,
other values of the colors or other ways of relating DBBI and FAED.
The direct authentication did not examine every possible password composition.
There is no process of this round running.
