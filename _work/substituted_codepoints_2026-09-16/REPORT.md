# Unknown alphabet and decimal ASCII codes — 16/09/2026

**No final password found. FAED is incompatible with the family defined
below.** DBBI admits readings, but none of the 3,600 entirely printable
sequences produced a validated opening or the prize key.

## Hypothesis and previous gap

The previous decimal ASCII codes test used only `a=1..i=9`. The previous
unknown-alphabets search treated the field as **one complete decimal
integer**. The two investigations did not cover the combination of an
unknown alphabet with the segmentation into character codes.

This round's model combines exactly those two choices:

1. Any bijection from `a..i` to the digits `1..9`: all **9!**
   permutations.
2. One letter chosen among the nine may represent its digit or zero,
   independently at each occurrence.
3. The complete field, direct or reversed, is a concatenation of the
   minimal decimal representations of TAB, LF, CR or ASCII 32 to 126.
   For example, `A0` would be `6548`; `a` would be `97`; `d` would be
   `100`.
4. There are no separators or extra leading zeros before each code, no
   removed symbols, no additional transposition or other cipher in this
   model.

The distinction between character codes and conversion of the integer is
important: `6548` as two codes means `A0`; as an integer and then bytes
it has another result. The use of concatenated codes is an analytical
hypothesis, not an instruction confirmed by the creator.

Before choosing this front, the already existing exclusion of the usual
Gödel form for positive lists was re-read. Parity contradicts that
direct reading with the known map and `g=0/7`. No factorization campaign
was repeated, nor was a general exclusion of encodings by primes
claimed.

## Coverage and result

**13,063,680 models** were decided:
`2 fields × 2 directions × 9 zeroable letters × 362,880 alphabets`.
Each decision covers all zero choices and all segmentations of the
model, by exact recognition of a finite grammar.

| Field | Models examined | Models admitting some reading |
|---|---:|---:|
| DBBI | 6,531,840 | 50,808 |
| FAED | 6,531,840 | **0** |

For DBBI, the exact count of **model/reading-path** pairs is
1,208,192,544. This does not mean that number of distinct messages nor
of AES attempts. Most of these readings include TAB, LF or CR.

- **3,600 readings** use only ASCII 32 to 126; all were enumerated and
  are distinct from one another.
- **Zero readings**, even allowing all models and paths, contain only
  ASCII letters and spaces.
- Every DBBI reading requires at least **seven characters outside ASCII
  letters and space**. Punctuation, numbers and controls count in that
  category; this is not a proof that any punctuated message would be
  impossible.
- The paths with TAB/LF/CR were counted, but **were not fully
  materialized nor tested as passwords**. The entire DBBI family was not
  eliminated by the AES tests.

A prototype kept up to 39 arbitrary readings per model. That sampling
did not indicate which texts to test. The final artifact was replaced by
the complete enumeration of the printable subset; the initial samples
were not used as evidence of a password or of language.

## Independent verification

The searcher recognizes the language with an automaton of prefixes of
the decimal codes, accumulating the two options of the zeroable letter.
It walks the alphabets in Heap order. It passed 81 recoveries of known
short messages, 81 comparisons with an explicit code decoder and a check
of the 362,880 distinct permutations.

The second program **imports neither the searcher nor its automaton**.
It generates the alphabets in lexicographic order and computes the code
boundaries by decimal arithmetic. It compared each of the
**13,063,680 decisions**, redid the path counts of all 50,808 accepted
models and fully re-encrypted the 3,600 saved readings. It also computed
the letters/spaces constraint and the minimum of other characters. Its
81 known-message controls passed.

[Specification](spec.json), [summary](summary.json),
[accepted models and printable readings](accepted.json),
[verification](verification.json).

## Tests of the 3,600 printable readings

Each complete sequence was tested directly as a password and as a
hexadecimal SHA256. No case change, punctuation removal or normalization
was applied.

- **7,200 passwords; 43,200 AES-256-CBC decisions**, against the three
  original blobs, with EVP-SHA256 and EVP-MD5.
- **165 accepted paddings**, with no validated decryption. The largest
  fraction of printable-ASCII/whitespace bytes was 53.16%.
- **3,600 hashes compared as secp256k1 scalars**: no match with the
  prize public key or its negation.
- No reading has 32 raw bytes or constitutes canonical Base64 text or
  Base58 under the declared recognition. No key was found through those
  direct formats.

PyCryptodome and coincurve, in a separate inline check, reproduced
**all AES decisions, including rejections**, the 165 complete bodies and
all point comparisons. The inputs were regenerated from the candidates.
The known phase 3.2 and the secp256k1 generator served as positive
controls.

[Candidates](candidates.json), [oracles](oracles.json),
[independent check](oracle_verification.json).

## Consequence and limits

A common encoding of DBBI and FAED by this mechanism is impossible,
because FAED admits no reading in the examined alphabets. That
conclusion does not depend on choosing a text more similar to English.
An isolated use of the mechanism on DBBI remains possible, especially if
the result contains controls; the tests establish neither that use nor a
password.

Do not automatically widen the masks, the punctuation or the grammar
just to admit FAED. The remaining gaps are other transformations, other
alphabets, more than one zeroable letter or another representation. This
round does not identify the intended operation of `matrixsumlist`.

```powershell
node solver/substituted_codepoints.cjs
node solver/verify_substituted_codepoints.cjs
node solver/substituted_codepoint_oracles.cjs
```

[Searcher](../../solver/substituted_codepoints.cjs),
[verifier](../../solver/verify_substituted_codepoints.cjs),
[oracles](../../solver/substituted_codepoint_oracles.cjs).
