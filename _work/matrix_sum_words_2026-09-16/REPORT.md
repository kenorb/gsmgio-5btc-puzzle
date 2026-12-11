# Sum lists of the DBBI and FAED fields

**16/09/2026 — no final password found.** A literal reading of `matrixsumlist`
was examined: placing the fields themselves into a table and reading their
sums, with one letter set to zero. The models of sums as prime codes were
excluded in full. Other readings admit many outputs; the selections described
below and their normalizations did not open the blocks.

## Bounded hypothesis

The sources support `matrixsumlist`, primes and the need to zero some
characters. They do not specify this formula. It is distinct from the searches
that converted the entire decimal field directly into an integer and from the
sums of the initial image used as a key.

1. Use the complete field with `a=1,...,i=9`.
2. Write it into each rectangle with integer dimensions greater than one, in
   row order or alternating the direction of the rows.
3. Sum rows or columns; read the list in both directions.
4. Choose one of the nine letters. Each occurrence of that letter may count
   as zero or its original value, independently. The others remain positive.
5. Interpret each sum as a printable ASCII/TAB/LF/CR code, as A1Z26 with
   zero=space, or as `A=2,B=3,...,Z=101` with zero=space.

There is no modulus, adjusted offset, additional key, removal of positions
or arbitrary permutation. Each table uses every symbol once. Order swaps
within a group that do not change the sum are deduplicated.

This produces 12 distinct partitions of DBBI and 84 of FAED: **2,592 models**
of field, partition, zeroable letter and format. The choices within each group
are reduced to the distinct sums they produce. The output count must not be
confused with the number of zero masks that represent them.

## Structural limits, before looking for words

| Field | Sum format | Models | All groups have at least one possible code |
|---|---|---:|---:|
| DBBI | ASCII | 108 | 54 |
| DBBI | A1Z26 | 108 | 0 |
| DBBI | Prime codes | 108 | 0 |
| FAED | ASCII | 756 | 156 |
| FAED | A1Z26 | 756 | 92 |
| FAED | Prime codes | 756 | 0 |

Thus, **all 864 prime-code models fail before any linguistic criterion**.
A1Z26 also fails for DBBI. 302 models with non-empty character domains remain;
this does not mean they contain messages.

## Words and concatenated words

The two vocabularies already preserved were used: 26,264 entries with a
minimum count of one million and 333,296 entries in the full vocabulary.
Alphabetical entries have up to 32 letters; one-letter words are only A/I.

Each vocabulary was applied in two modes: letter sequences must be complete
words, or they may be concatenated words, as in `matrixsumlist`. Digits and
punctuation separate these sequences; at least one word is required. Case is
ignored in the corpus query but preserved in the output. The corpus contains
many acronyms and abbreviations.

The **10,368 cases** finished, with no pending limits: 9,160 fail already at
the code domain and 490 admit a lexical derivation. The others fail at the
word grammar. In each compatible case the text was chosen that maximizes
letters, then minimizes other characters, then maximizes the sum of the
unigram probabilities. The union of these choices has **355 texts**.

In the concatenated-word models, the count represents segmentations.
The same text may have more than one segmentation; it is not a count of
distinct texts. The large numbers recorded in `results.json` are not
enumerated or authenticated passwords. A combination of acronyms may pass the
filter without forming a comprehensible sentence.

Two algorithms check the count and the optimal score: one tracks the states
of a word tree, the other walks over complete words. A third Python
implementation rebuilt the partitions by coordinates, the sum sets by subset
addition and the results by word ranges. It checked all cases, optimal scores
and selected candidates.

## Selection without a dictionary

To keep corpus abbreviations from determining the entire selection, the same
2,592 models were also evaluated by four-letter frequencies. The profile is
the general corpus already preserved, kept separate from the Telegram material.

The program computes exactly the best output by letter count and then by the
quadgram score of the letters. It ignores case and non-alphabetic characters
in the quadgram count. It selects one output in each of the 302 non-empty
domains; it does not authenticate all outputs of those domains.

The algorithm agreed with the literal enumeration of 1,344 strings in twelve
controls. It recovered four planted messages exactly. In the fifth,
`Read the numbers.`, it recovered `Read'the'numbers5`: the letters are the
same, but the criterion does not distinguish these punctuation alternatives.
That limitation motivated also checking the concatenated forms described
below.

An independent implementation walked the positions from right to left and
reproduced all the optimal scores. The inspected outputs of the puzzle remain
fragmented; that score does not constitute authentication.

## Composition and authentication

For the best texts of the two criteria, the original text, lowercase and
uppercase were used, along with the numeric list actually chosen in six
formats: concatenated digits, commas, spaces, line breaks, compact JSON and
JSON with spaces. Each material was tested alone or followed by one of the two
clauses previously bounded:

```text
reinsertingtheprimebasicsafterwhichyouwillberequiredto
sheisgoingtodieandthereisnothingyoucandotostopit
```

Each material is used directly as a password or as a SHA256 hexadecimal
string. A supplementary round removes ASCII whitespace, keeps only
alphanumerics or only letters, in the three declared cases and with the same
clauses. Passwords already tested in the two selections were excluded from
that supplementary round.

| Selection | Materials | Passwords tested | AES decisions | Paddings | Scalars |
|---|---:|---:|---:|---:|---:|
| Best lexical derivation | 9,027 | 18,054 | 108,324 | 450 | 18,054 |
| Best quadgram score | 5,715 | 11,430 | 68,580 | 272 | 11,430 |
| Concatenated forms, new passwords only | 7,206 | 5,940 | 35,640 | 126 | 5,940 |

The first two selections have 96 passwords in common. The union of the three
has **35,328 distinct passwords**, with no validated result. The material
count of the third row includes forms whose test was skipped because it
already existed.

The tests use SMALL, TAIL32 and COSMIC with EVP-SHA256 and EVP-MD5. The
scalars are the SHA256 of the passwords; full 32-byte bodies or 64-hex-digit
bodies would also have been included. There was no match with the prize's
public key nor with its negation. The largest textual fraction of the padded
bodies was 54.43%; padding and textual fraction do not validate a decryption.

PyCryptodome reproduced all the AES decisions, including the negative ones;
coincurve reproduced the points. The phase 3.2 controls, the curve generator
and the target's HASH160 passed. All the lists, normalizations, compositions
and deduplications were rebuilt independently.

## Evidence and remaining scope

- [Specification and partitions](spec.json), [lexical results](results.json),
  [summary](summary.json) and [355 distinct choices](selected.json).
- [Materials](materials.json), [authentication](oracles.json) and
  [full verification](verification.json).
- [Quadgram optima and controls](quadgrams.json),
  [materials](quadgram_materials.json), [authentication](quadgram_oracles.json)
  and [independent verification](quadgram_verification.json).
- [Normalizations](normalized_materials.json),
  [authentication of new passwords](normalized_oracles.json) and
  [verification](normalized_verification.json).

Programs: [sums and words](../../solver/matrix_sum_words.cjs),
[quadgrams](../../solver/matrix_sum_quadgrams.cjs) and
[materials and main authentication](../../solver/matrix_sum_words_oracles.cjs).
The Python verifications and supplementary authentications were run inline;
their inputs, parameters, pre-images and results are preserved.

The structural exclusion holds only for the declared formula. The searches
and optimizations finished, but the compatible texts were not all tested as
passwords. Multiple simultaneously zeroable symbols, other numeric maps,
irregular tables or a cipher after the sums were not examined. There is no
process of this round running. `matrixsumlist`, the closed blocks and the
final key remain without an authenticated solution.
