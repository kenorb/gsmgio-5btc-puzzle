# Checkerboard with ambiguous zeros and audit of the English model

Round started on 15/09 and concluded on 16/09/2026, America/Sao_Paulo.

**The final password remains unknown.** The investigation uses the mechanism
straddling checkerboard already authenticated in phase 3.2, without assuming that it
is also the cipher of the final fields.

## 1. Bias found in the old classifier

`solver/scorer.py` trains quadgrams on Telegram messages selected
by length and vowel proportion. That filter admits 65 messages that
contain a long DBBI fragment and 25 that contain the beginning of FAED. Those
counts may overlap. Rebuilding the current model produced exactly
the same **456,976 values** and the same floor of `solver/quadgram.pkl`, with
2,970,853 quadgram occurrences in the corpus. Therefore this is not just
a hypothetical risk: the ciphers themselves are part of the scoring model.

This can favor copies of the cipher and fragments of old attempts.
The previous scores are not proof of natural language. The cache and the
historical scripts were preserved; no AES result was converted
into a solution because of the classifier's score.

The whole search was repeated with the general English counts published
by [Practical Cryptography](https://practicalcryptography.com/cryptanalysis/letter-frequencies-various-languages/english-letter-frequencies/),
obtained from the [copy maintained at Florida State University](https://people.sc.fsu.edu/~jburkardt/datasets/ngrams/english_quadgrams.txt).
The file has 389,373 present quadgrams and 4,224,127,912 occurrences.
SHA256 hash: `b461953d6ad3b5e1f0f07c133102b7656a205529cb8697a8ecda8d45311f7a55`.
A float32 table of `log10(count/total)` was generated, with floor
`log10(0,01/total)` for absent quadgrams. There is no puzzle
material added to this second model.

Sources and audit: [contamination_audit.json](contamination_audit.json),
[general model](general_english/scorer.json), [old model](scorer.json).

## 2. Models examined

In all models, `a=1..i=9`, any of the nine symbols may also
be zero, and each occurrence decides independently. Included are the
DBBI/FAED fields in original order and with all symbols inverted.
The parser requires consuming all digits, without discarding a final prefix.

| Family | Parameters | Cases per English model |
|---|---|---:|
| Direct checkerboard | 12 explicit alphabets, 90 ordered pairs of prefixes, nine aliases, two fields and two directions | 38,880 |
| Decimal key of the matrix, then checkerboard | 43 lists generate 156 distinct keys; fixed initial alignment; sum, subtraction and Beaufort mod 10; alphabet and prefixes `1,4` of phase 3.2 | 16,848 |

The alphabets include the one of phase 3.2, alphabetical order, eight frequent letters
at the top and nine alphabets keyed by literal expressions of the clues. The
43 lists include sums of the correct matrix of 101 active bits, variants
with primes and hypotheses of the color values. Their operational meanings
remain hypotheses, not rules confirmed by the creator. The `spec.json` files
preserve all alphabets, values and labels.

Per profile, there are **55,728 cases**, of which 47,080 have a complete reading
and 8,648 do not admit finishing the reading. Repeating with two English
models does not create two distinct cryptographic families.

For each case, dynamic programming keeps the context of the last three
letters. Fractional optimization finds the highest quadgram average,
allowing all the zero choices without enumerating `2^107` masks. Alphabet
points remain in the text but are ignored by the language function.
Only one maximum-score path is stored per case.

## 3. Verification and limits

A separate implementation rebuilt the tables, reverted each
path, checked the score and computed a bound for the best possible score.
It does not import the searcher and uses textual contexts instead of numeric
states. It also checked all the cases without a complete reading. The numeric
residuals stayed below `1,8e-12`, with a declared tolerance of `1e-7`.

The original control of phase 3.2 was reproduced exactly, from 149 digits
to the message starting with `INCASEYOUMANAGETOCRACKTHIS`. 36
small comparisons with full enumeration passed and 72 messages planted per
profile, verifying that the true message was included in the paths.

**A maximum-score path does not necessarily recover the exact message.**
In the general model, only 25 of the 72 planted messages were recovered
without differences. In the other cases, local substitutions receive a higher score.
For example, the model may prefer a wrong letter in a still
recognizable sentence. Therefore, testing only the linguistic maximum does not exhaust the
possible passwords of this cipher. [Full controls](general_english/controls_detailed.json).

On the real fields, no maximum forms a coherent message. In the general
profile, the best DBBI scores `-4,92775` and the best FAED `-5,31184`; the known
control of phase 3.2 scores `-4,18034`. These comparisons are diagnostic,
without turning a language score into cryptographic authentication.

Not all possible alphabets were examined, nor full VIC with its
transpositions, all shifts of the decimal keys, checkerboard padding
truncation, maps of unknown digits or every lower-score output. This
round does not exclude the whole VIC family.

## 4. AES and public key

Each stored path was used in uppercase/lowercase, keeping dots,
removing them or replacing them with spaces. The distinct forms were tested
directly as password and as hexadecimal SHA256, on the three original blobs,
with EVP-SHA256 and EVP-MD5. The binary hashes of the texts were compared as
secp256k1 scalars against the prize's public key, including its negation.

| Classification that generated the candidates | Distinct new passwords | AES attempts | Accepted padding | New scalars |
|---|---:|---:|---:|---:|
| Historical Telegram model | 493,744 | 2,962,464 | 11,443 | 246,872 |
| Independent general model, discounting the previous ones | 452,656 | 2,715,936 | 10,710 | 226,328 |
| Union | **946,400** | **5,678,400** | **22,153** | **473,200** |

**Zero matches with the public key and no final decryption
validated.** No AES body exceeded 59.50% of printable ASCII bytes
or whitespace. This does not prove that every binary body is invalid, but the
isolated paddings do not authenticate any of them. The known phase 3.2 served
as the positive control of the KDF/AES; the secp256k1 generator was also checked.

PyCryptodome, in a second implementation of the KDF and of the decryption, reproduced
the **22,153 full bodies with accepted padding**. That check did not
re-run the rejected passwords nor the curve point comparisons.

Results: [first round](oracles.json),
[additional candidates of the general model](general_english/oracles.json),
[check of the original paddings](padding_verification.json) and
[check of the additional paddings](general_english/padding_verification.json).
The original version of the validator, before adding profile selection and
candidate reuse, is preserved in
[oracle-original-source.txt](oracle-original-source.txt).

## Reproduction

The independent profile is selected explicitly:

```powershell
$env:GSMG_CHECKERBOARD_PROFILE = 'general'
node solver/ambiguous_checkerboard.cjs run
node solver/checkerboard_matrix_keys.cjs
node solver/verify_ambiguous_checkerboard.cjs
node solver/checkerboard_oracles.cjs
```

To reproduce the historical round with the Telegram model, use
`$env:GSMG_CHECKERBOARD_PROFILE = 'telegram'` and the same commands. The general validation
reuses the list of candidates already examined in the historical round and
checks the hashes of those files before avoiding duplicate tests.

Programs: [searcher](../../solver/ambiguous_checkerboard.cjs),
[matrix keys](../../solver/checkerboard_matrix_keys.cjs),
[independent verifier](../../solver/verify_ambiguous_checkerboard.cjs),
[oracles](../../solver/checkerboard_oracles.cjs).
