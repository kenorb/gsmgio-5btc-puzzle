# Prime bases as alphabets — 2026-09-16

**No final password.** This round distinguished two operations: converting
an integer into digits that are ASCII codes, as in the previous tests, and
converting into digits that index an alphabet of letters. The second was
tested in the bases 29, 31 and 37. It is not a recipe confirmed by the
creator.

## Declared model

We use DBBI and FAED in full, in both directions, with `a=1,…,i=9` and
each occurrence of `g` able to equal 0 or 7. That gives `2^10` choices per
DBBI and `2^107` per FAED. The resulting decimal number is represented in
the chosen base, without leading zero digits, and each digit indexes a
symbol:

| Base | Order of the symbols, from index zero |
| --- | --- |
| 29 | space, `a..z`, period, comma |
| 29 | `a..z`, space, period, comma |
| 31 | space, `a..z`, period, comma, hyphen, apostrophe |
| 31 | `a..z`, space, period, comma, hyphen, apostrophe |
| 37 | space, `a..z`, `0..9` |
| 37 | `0..9`, `a..z`, space |

The bases are prime and accommodate the Latin alphabet with separators.
The orders and the punctuation are explicit hypotheses, not choices
determined by the clues. The input is
`../prime_geometry_2026-09-11/inputs.json`, SHA256
`2e58c16a953bc22c2361adb5124f43d8fe624d15e3c90858349dcb25ecefedc6`.

## Separated words: 24 complete models

Each maximal sequence of letters must be a word of the local corpus, with
length up to 32; one-letter words are only `a` or `i`. Punctuation and
digits separate words. Outputs containing only separators are also
admitted. The corpus has 333,296 entries after those filters, including
names, acronyms and abbreviations; it does not represent the whole English
language.

All 24 combinations of field, direction and alphabet finished, **without
candidates**: 54 nodes and 39 excluded intervals. Each prefix of
`g→0/7` choices provides numeric bounds; the next integer that could
satisfy the grammar lies above the upper bound of those intervals.

The producer went through 12,336 exhaustive successor comparisons, 18
planted texts and 24 small cases with all masks enumerated. Another
program rebuilt the vocabulary using string prefixes and checked the 39
intervals directly between their two bounds, without using the successor
algorithm. It also enumerated the 12,288 DBBI choices of this family and
passed 258 controls.

Code: `solver/prime_alphabet_words.cjs` and
`solver/verify_prime_alphabet_words.cjs`. Complete results in this
directory.

## Concatenated words: partial result explicitly preserved

Since the puzzle uses expressions like `matrixsumlist`, the extension
allows concatenating words without separators. To limit rare acronyms, it
uses the 26,264 entries with a count of at least one million in the same
corpus. Even that vocabulary admits many abbreviations and meaningless
sequences. All names absent from the vocabulary remain outside the model.

**19 of the 24 models finished.** The twelve DBBI ones were fully
enumerated and provided 33 compatible outputs; seven FAED models finished
without outputs. Five FAED models hit the declared limit of 15 seconds and
remain partial: original direction in the four alphabets of bases 29/31
and inverted direction in the base-31 alphabet that starts with space.

The records contain 541,938 nodes, 271,163 leaves and **35,965 distinct
texts**. The leaves distinguish exclusions, candidates and pending states.
Another program reproduced DBBI by brute force, checked the 13 exclusions
of the complete FAED models, re-encoded each candidate and verified its
segmentation into words by a different dynamic programming. It also
checked the coverage and absence of overlap of the masks in all partial
models.

**Limit of the check:** the 234,842 internal exclusions of the five
partial models were not certified by the second algorithm. No global
conclusion is attributed to those five models; they were not resumed after
the probing. The 18 planted controls of the producer and 150 of the
verifier passed.

Artifacts and code of the extension:
`../prime_joined_words_2026-09-16/`, `solver/prime_joined_words.cjs` and
`solver/verify_prime_joined_words.cjs`.

## Candidates and authentication

All 35,965 candidates obtained were used in the original, uppercase,
space-free and uppercase space-free forms. After eliminating identical
materials, 143,856 texts and 287,712 direct-password/SHA256-hex cases
remained.

- **1,726,272 AES decisions:** SMALL, COSMIC and TAIL32, EVP-SHA256 and
  EVP-MD5.
- **6,644 paddings**, no authenticated plaintext. The highest fraction of
  printable ASCII, allowing TAB/LF/CR, was 62.03%; padding is not a
  solution.
- An implementation with hashlib/PyCryptodome regenerated all the materials
  and reproduced all the decisions, comparing the complete plaintexts.
  Digest of the decision sequence:
  `9b959203d623a2e67b3c363a7f2430bf361e716c3d6b84d57af8c486404d5a54`.
- **294,356 distinct SHA256 hashes** of the passwords and padded bodies
  were checked as scalars with coincurve, with no match against the prize
  public key or its negation.

The AES control of the known phase 3.2 passed. Details in
`../prime_joined_words_2026-09-16/oracles.json` and
`oracles_verification.json`.

## Reproduction and limits

At the repository root, the output directories must be new:

```powershell
node solver/prime_alphabet_words.cjs _work/prime_alphabet_reproduction
node solver/verify_prime_alphabet_words.cjs _work/prime_alphabet_reproduction
node solver/prime_joined_words.cjs _work/prime_joined_reproduction
node solver/verify_prime_joined_words.cjs _work/prime_joined_reproduction
node solver/prime_joined_word_oracles.cjs _work/prime_joined_reproduction
```

The extension has a time limit: the number of partial candidates may vary
between runs. No process of this round keeps running. The negative does
not cover other alphabets, other zeroable characters, lost leading
symbols, other languages or additional transformations. The AES tests
cover all candidates obtained, not the masks still pending.
