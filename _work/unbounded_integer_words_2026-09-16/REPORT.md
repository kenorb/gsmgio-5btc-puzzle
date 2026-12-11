# Zeroable decimal integer with word constraints

**Result: the final password remains unknown.** Ten of the sixteen
models finished; six remain partial. The union of all found outputs has
100,404 candidates. None opened a blob in a validated way or produced
the prize public key in the password and scalar forms declared below.

## Hypothesis and limits

The starting point is the same as the previous investigation: each
occurrence of `a..i` may represent its value `1..9` or zero,
independently of the others. The whole decimal field is converted into
an integer and then into big-endian bytes without leading zeros. This
allows long zeroed decimal prefixes. DBBI and FAED are examined in their
original and reversed senses.

This round adds a filter: each maximal run of ASCII letters must appear
in the word corpus, with at most 32 letters and only `a` or `i` as
one-letter words. There are two vocabularies, both derived from the
Norvig file already preserved in the repository:

- Complete: 333,296 entries.
- Count of at least one million in the corpus: 26,264 entries.

The corpus includes abbreviations, acronyms and web page noise.
Therefore, compatibility with it does not demonstrate coherent English.

There are also two case models: free mixing within each word, or only
lowercase, initial capital or capitals in each word. Digits `0..9`,
TAB/LF/CR and the characters ` !"'(),-./:;?` separate words. Runs made
only of those separators and digits are also admitted. Names absent from
the corpus, concatenated words not present in it, Unicode, another digit
substitution or an additional cipher were not included.

The creator's hint about zeroed characters motivates examining zeros.
The choice of this numeric model and of the lexical filter is the
solver's; it is not a confirmed instruction from the creator.

## Exact and partial results

The table numbers are candidates per model, with overlap between
columns. The asterisk indicates a **partial** search, limited by
nodes/time.

| Field/sense | Frequent, free case | Complete, free case | Frequent, per-word case | Complete, per-word case |
|---|---:|---:|---:|---:|
| DBBI original | 547 | 25,962 | 41 | 243 |
| DBBI reversed | 147 | 3,208 | 30 | 106 |
| FAED original | 3,944* | 9,020* | 2,222 | 19,916* |
| FAED reversed | 3,579* | 8,430* | 5,766 | 18,901* |

The eight DBBI models finished. The two FAED models with the
higher-count vocabulary and per-word case also finished. Each complete
model covers `2^91` or `2^570` assignments, by intervals and not by
enumerating each assignment. The other six FAED models are not
exhausted.

Two initially limited cases were continued only on the pending masks:
DBBI original/complete/free case and FAED reversed/frequent/per-word
case. Both finished. Their old files remain as history; the
`_resumed.json.gz` files replace their current state.

The sixteen current states contain 2,754,072 terminal certificates,
including exclusions, candidates and pending masks. The largest found
output has 192 bytes, but contains short runs of acronyms and
punctuation. The longest continuous run of letters among the 100,404
candidates has only six letters. No recognizable instruction emerged in
the inspected candidates; that visual assessment does not replace
authentication.

## Method and check

The producer computes the smallest integer greater than or equal to a
bound whose text is accepted by a word automaton. If that integer
exceeds the upper bound of a decimal mask, the whole mask is excluded.
Distances to terminal words allow deciding whether a prefix can be
completed with the remaining number of bytes.

A separate Python implementation reconstructs the vocabularies and uses
an existence test with lower and upper bounds in bytes, without calling
the successor algorithm. It verifies each exclusion, each candidate,
disjoint coverage of the masks and counts, including in the partial
files. It also reconstructs the three preserved candidate lists. The 18
records include the two continued old states; they correspond to 16
distinct models.

The producer's controls include comparison with full enumeration on
short fields and twenty planted recoveries, such as `The 42`, `THE` and
`Hi!`. The independent check compares its interval test with literal
enumeration on 479 intervals per vocabulary and case combination.

## Authentication of the found candidates

The three candidate lists were merged without duplicates. Each of the
100,404 outputs was tested directly as a password and as a hexadecimal
SHA256: 200,808 distinct passwords.

- SMALL, TAIL32 and COSMIC, with EVP-SHA256 and EVP-MD5:
  **1,204,848 AES decisions**.
- 4,778 valid paddings, with no authenticated content. The largest
  proportion of printable/TAB/LF/CR ASCII was 59.49%.
- **200,808 scalars** with no match against the prize public key or its
  negation. The set includes SHA256 of the passwords; whole 32-byte
  bodies or 64 hexadecimal digits would have been included if found.

PyCryptodome reproduced all AES decisions and padded bodies; coincurve
reproduced the point comparisons. Phase 3.2, the curve generator and the
HASH160 of the target were positive controls. No funds were moved.

This negatively authenticates only the **found** candidates, in the
declared forms. It does not test all possible compositions with last
words, reversal of the decoded bytes or results of the pending branches.

## Artifacts

- [Free-case specification](spec.json) and [initial results](summary.json).
- [Per-word-case specification](wordcase_spec.json) and [results](wordcase_summary.json).
- [Concluded continuations](resume_summary.json) and [consolidated current state](latest_summary.json).
- [Check of the intervals and candidates](verification.json).
- [Authentication](oracles.json) and [independent check](oracle_verification.json).
- [Free-case candidates](candidates.json), [per-word case](wordcase_candidates.json)
  and [continuations](resume_candidates.json).

Programs: [lexical search](../../solver/unbounded_integer_words.cjs),
[per-word case](../../solver/unbounded_integer_wordcase.cjs),
[continuation](../../solver/unbounded_integer_words_resume.cjs) and
[authentication](../../solver/unbounded_integer_words_oracles.cjs).
The Python checks were run inline; trees and input parameters are
preserved for reproduction. The programs refuse to overwrite existing
results.

SHA256 of `oracles.json`:
`163333a4ab2e8d9bd9dddd885d297a6dba6dec404e2918f86ab520d28f24dd5d`.

The intended transformation for `matrixsumlist`, the password of the
still-closed blobs and the final key remain unidentified. No process of
this round is running; the six partial models have their masks
preserved.
