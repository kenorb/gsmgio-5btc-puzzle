# Unknown decimal substitution and segmentation

15/09/2026, America/Sao_Paulo. **Final objective not yet reached: no
password or prize key recovered.** This round tests representation
assumptions of the fields, not just new words as passwords.

## Use of the requested skill

`.agents/skills/find-skills/SKILL.md` was read, the
[catalog](https://skills.sh/) was consulted and
`npx --yes skills find cryptanalysis` was run. The search returned
`yaklang/hack-skills@classical-cipher-analysis` with about 3 thousand
installs. The [source repository](https://github.com/yaklang/hack-skills)
had 2,215 stars in this round's GitHub API query. The skill was already
installed at `.agents/skills/classical-cipher-analysis/SKILL.md`; no new
installation was needed. Its step of identifying the representation
before choosing the cipher was applied.

## 1. Does the decimal reading fail even with the unknown alphabet?

Model:

1. Choose any bijection between `a..i` and the digits `1..9`.
2. Choose any one of the nine symbols to also represent zero.
   Each occurrence of that symbol independently decides between zero and
   the assigned digit. The other eight symbols keep their digits.
3. Interpret the whole DBBI or FAED as a decimal integer and convert it
   into minimal big-endian bytes. Require all bytes below 128,
   including ASCII controls.
4. Test the complete original field and the fully reversed one.

There are `9! × 9 × 2 × 2 = 13,063,680`
map/symbol/field/direction configurations. All finished, covering all
zero choices within each one. The search uses interval bounds, without
physically enumerating each mask. Leading zeros are included.

| Symbol that may also be zero | Complete configurations | Seven-bit candidates |
|---|---:|---:|
| a | 1,451,520 | 0 |
| b | 1,451,520 | 183 |
| c | 1,451,520 | 0 |
| d | 1,451,520 | 0 |
| e | 1,451,520 | 0 |
| f | 1,451,520 | 0 |
| g | 1,451,520 | 0 |
| h | 1,451,520 | 0 |
| i | 1,451,520 | 0 |

The 183 candidates are from DBBI: 113 in the original order and 70 in
the reversed one. **None is entirely printable**, even allowing
TAB/LF/CR. FAED has no seven-bit output in the whole declared space.

The DBBI outputs were tested as raw password and SHA256-hex: 366
passwords, 2,196 AES attempts against the three blobs and two EVP
digests, six paddings, no validated decryption. There were 7,509
comparisons of candidate keys with the x coordinate of the prize public
key, including the negated-key possibility: zero matches.

The key test covers SHA256 of the outputs and big-endian 32-byte windows
of the outputs and of the plaintexts with accepted padding, plus
64-character hexadecimal snippets. It does not cover all possible
derivations.

### Independent check

The searcher uses the numeric successor formed of admissible bytes and
permutations by the Heap algorithm. Another program uses counting of
admissible integers in intervals, permutations by lexicographic
recursion and visits the opposite branch of the tree first.

That second enumeration confirmed **13,063,680 configurations,
42,443,886 nodes and the exact 183 candidates**. The hashes, sizes and
totals of the 36 count files were also checked. Searcher controls:
81 cases compared with brute force, 27 planted recoveries and
verification of the 362,880 distinct permutations. Verifier arithmetic
controls: 65,536 small integers and 300 length changes.

The AES check uses manual PKCS#7 removal and reproduces all successes,
failures and plaintexts. The known phase 3.2 and the scalar private
key 1 are positive controls.

Files: [`spec.json`](spec.json), results `alias-a.json` through
`alias-i.json`, [`verification-all.json`](verification-all.json) and
[`aes_verification.json`](aes_verification.json).

## 2. What if the field contains several smaller numbers?

Here the known map `a=1..i=9` is kept, allowing any of the nine symbols
as zero or its original digit at each occurrence.

**All block widths from 1 up to the field length** were tested, both
fields and their reversals. Each block is converted separately from
decimal integer to minimal big-endian bytes; the short final block is
preserved. The output must be printable ASCII or TAB/LF/CR.

Result: **11,898 complete models, all excluded**. Each exclusion records
an impossible block, without discarding letters of the field. A distinct
arithmetic counter verified the 15,464 interval certificates and the
coverage of all masks of the witness block.

The concatenation of variable-length decimal ASCII codes was also
tested: for example, `65 32 66` without separators represents `A B`.
Dynamic programming from the start and recursion from the end confirmed
**zero segmentations in the 36 cases**. That grammar does not allow
extra leading zeros before each code.

Controls: 65,536 integer counts, 36 planted models recovered and 18
cases compared with brute enumeration.
Results: [`chunk_summary.json`](chunk_summary.json),
[`chunk_cases.json`](chunk_cases.json) and
[`codepoint_cases.json`](codepoint_cases.json).

**Essential limit:** the block test uses the known map. It does not
combine all the unknown substitutions of section 1 with all the
segmentations of section 2. There is no claim of excluding that
combination.

## 3. Primes as exponents: an immediate constraint

The usual Gödel encoding of a positive list contains the factor `2^n`,
with `n > 0`, and is therefore even. The definition as a product of
prime powers is described in the
[Gödel numbering exposition](https://plato.stanford.edu/archives/spr2024/entries/goedel-incompleteness/sup1.html).

With the map `a=1..i=9` and only `g` ambiguous, DBBI original ends in
`e=5` and FAED original in `c=3`: both are odd, regardless of the `g`
choices. This excludes the direct reading as the usual encoding of a
strictly positive list. It does not exclude lists starting with zero,
primes starting at 3, incremented/decremented numbers or the reversed
order. No relation of the creator to this technique was found; it was a
structural hypothesis, not a confirmed hint.

## Reproduction

```powershell
node solver/substituted_decimal_constraints.cjs all
node solver/verify_substituted_decimal.cjs all
node solver/verify_substituted_aes.cjs
node solver/decimal_chunk_constraints.cjs
```

The main search reuses finished results only when the hashes of the code
and of the input match. No program sends candidates to the network or
moves funds.

## Consequence for the objective

The unknown substitution does not fix the conversion of the whole field
into text in these models. Uniform segmentation also does not fix the
reading with the known map. Repeating only new permutations or choosing
another isolated symbol for zero in that same representation does not
open a new front.

The objective remains to recover the password and the final result,
validating the original blobs and, when pertinent, the prize public key.
It was not redefined as completing these searches. The next hypotheses
must explain an additional operation or a different representation
derived from the clues; the results of this round do not choose which
one is correct.
