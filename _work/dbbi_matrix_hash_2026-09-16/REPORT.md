# DBBI as the SHA256 of the matrix sums

16/09/2026. **No final password found.** This round tests a
distinct function for DBBI: an encoded hash, whose pre-image would be a
list computed from the initial matrix. The hypothesis combines the use of SHA256 in
previous phases, the excerpt `matrixsumlist`, and the color and prime clues.
None of these sources confirms this assembly by itself.

## Hash constraint without knowing the substitution

The greedy reading of DBBI with `b/g` as prefixes of two-
character tokens produces 64 tokens of 16 types. The remaining characters are tokens
of one character. This format is compatible with a SHA256 hexadecimal under
bijective symbol substitution.

All 36 possible pairs of prefixes were checked, in the two directions of the
sequence: **72 analyses**. Only `b/g` in the original direction has 64 tokens
and 16 types. The token sequence was examined in its two orders.

If a pre-image is correct in this model, all the equalities and
inequalities among the 64 nibbles of its hash must coincide with those
of the tokens. This allows testing the hash without enumerating the 16! substitutions.
A partial match is not accepted. Even a complete match
would require reconstruction and a verifiable consequence on the blobs or the key
before being presented as a solution.

This test does not require FAED to use the same alphabet or have the same function.
The use of `b/g` as prefixes remains hypothetical.

## Pre-images examined

The blue and yellow cells receive constant values per color; the other
cells keep their original bits or are zeroed. The per-color values come
from two declared sets:

1. All combinations of `0`, `1`, and the 44 primes up to 196, the number of
   cells of the matrix. That gives 46² = 2,116 pairs. Zero and one are controls and
   zeroing choices, not prime numbers.
2. Prime divisors of the RGB integers of the respective colors:

```text
azul:    0x3F48CC = 4.147.404  = 2² × 3 × 37 × 9341
amarelo: 0xFFF200 = 16.773.632 = 2⁹ × 181²
```

The combinations of divisors add only two new pairs:
`azul=9341, amarelo=2` and `azul=9341, amarelo=181`. Total: **2,118 pairs of
values and 4,236 matrix configurations** on the two backgrounds.

The range up to 196 is a limit of this experiment, not a range indicated
by the author. The RGB divisors are an arithmetic reading of the colors; their
cryptographic relevance remains hypothetical.

From each matrix, the following were computed:

- Sums of the 14 rows and of the 14 columns.
- Rows followed by columns, and columns followed by rows.
- Rows and columns interleaved.
- Total sum.

Each list was used in the direct and reverse sense, in the representations:

- Concatenated decimal, with commas, with spaces, or with LF line breaks.
- Bracketed list, compact or with a space after each comma.
- Eight-bit bytes, only when all the values fit.
- Unsigned 16- and 32-bit integers, in both byte orders, only
  when all the values fit. No value was truncated.

The SHA256 was computed over the exact bytes of each representation. No
phrases, passwords, or chosen words were appended after the
results.

## Result and verification

**525,468 SHA256 evaluations and 1,050,936 full-pattern comparisons:
zero matches.** The numbers count constructions and representations,
not necessarily distinct pre-images. For example, inverting a
list that contains only the total does not change its bytes.

The searcher generates the sums from coefficients of cell counts. The
verifier reconstructs each matrix numerically, sums its rows and
columns, and regenerates all the bytes of the pre-images. The former compares
via a bijection between symbols and nibbles; the latter compares patterns
normalized by first occurrence. The 4,236 cryptographic digests
of the evaluation sequences matched in full, including bytes,
hashes, and decisions.

Controls: known SHA256 of `abc`, positive and negative examples of the
pattern comparison, and conversion of integers to bytes and back.

No candidate passed the necessary hash condition. Therefore, there
were no AES or private-key tests in this round. This does not claim that
these lists cannot have another function in the password; it claims that **none
of them is the pre-image of DBBI in the substituted-hash model described here**.

Still out of scope are other weights, representations, additional components,
different hashes, homophony, and other tokenizations. The mere
64/16 compatibility does not establish that DBBI is a hash. A resumption
of this hypothesis needs to justify another pre-image or a rule that fixes
the substitution, instead of expanding dictionaries without an additional clue.

## Reproduction

```powershell
node solver/dbbi_matrix_hash.cjs
node solver/verify_dbbi_matrix_hash.cjs
```

Artifacts: [specification](spec.json), [digests per configuration](groups.json),
[matches](hits.json), [result](summary.json),
[independent check](verification.json),
[searcher](../../solver/dbbi_matrix_hash.cjs) and
[verifier](../../solver/verify_dbbi_matrix_hash.cjs).

SHA256 of the digests per configuration:
`9d10d8cf36c8cc5afc26c326a8ca8ebd58306422a4b1fbca890837a0f51c82fb`.
