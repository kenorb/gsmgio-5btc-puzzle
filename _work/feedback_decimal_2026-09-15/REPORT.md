# Lists as seeds and as column order

15/09/2026, America/Sao_Paulo. **The final password remains unknown.**
None of the three original blobs was opened in this round. 168,456 conditional
DBBI/FAED transformation models were completed, with no candidates
having all bytes below 128. There were no new AES attempts,
because the models produced no candidate materials.

## Hypothesis and difference from the historical record

`matrixsumlist` is decoded, but its operational role is not.
The lists could be seeds of a growing key or order columns.
These are investigation hypotheses, not instructions confirmed by the creator.

The historical record includes chained addition with few seeds and statistical
tests of transposition/checkerboard. This round combines the declared transformations
with **all independent choices of zero**, requiring the full decimal result
to be read as bytes. It does not re-present old tests as new.

The inputs are those of `../prime_geometry_2026-09-11/inputs.json`. The hashes
of the input file and of the programs are in the specifications. The matrix used
has 101 ones. `a=1..i=9` is kept for the non-zeroed values; there is no alphabet
swap, header removal, byte discarding or compressed data.

## 1. Chained addition and feedback

43 explicit lists from the previous round were reused: sums, positions,
binary values and color/prime weight hypotheses. Each list provides
two representations, residues modulo 10 or concatenation of the decimal digits,
in both directions. After deduplication, that is **156 seeds**.

**2,048 seeds** from DBBI were added: all 1,024 `g=0/7` masks,
each direct and inverted. Those seeds apply only to FAED, avoiding
treating DBBI simultaneously as text and key with inconsistent masks.
There are no arbitrary rotations of the seeds.

For a seed of length `L`, four mechanisms were declared:

1. Chained addition, `K[i]=(K[i-L]+K[i-L+1]) mod 10`, including the seed at the start.
2. The same sequence, starting after the `L` seed digits.
3. Plaintext feedback: after the seed, `K[i]=P[i-L]`.
4. Ciphertext feedback: after the seed, `K[i]=C[i-L]`.

Each mechanism uses the three operations `P=C-K`, `P=C+K` or `P=K-C`, digit by
digit modulo 10. DBBI and FAED are examined in full, direct and inverted.
Each `g` of the encrypted field can, independently, be 0 or 7.
The result is interpreted as a single decimal integer, including leading zeros,
and converted to minimal big-endian bytes, all below 128.

| Mechanism | Full cases | Nodes | Candidates |
|---|---:|---:|---:|
| Chain with seed | 14,160 | 23,806 | 0 |
| Chain after seed | 14,160 | 29,260 | 0 |
| Plaintext feedback | 14,160 | 26,104 | 0 |
| Ciphertext feedback | 14,160 | 26,008 | 0 |
| Total | **56,640** | **105,178** | **0** |

The numerical example from the [ACA for Gromark](https://www.cryptogram.org/downloads/aca.info/ciphers/Gromark.pdf)
is reproduced as an addition control. **No claim is made that this experiment
implements full Gromark or full VIC**: the application to seeds of other
lengths and to the decimal integer is this round's hypothesis.

108 planted-message recoveries passed, 144 comparisons with exhaustive
enumeration of small examples, and the known decryption of phase 3.2. The plaintext
of the latter control retains SHA256
`b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34`.

In the feedback, earlier decisions alter the future key. The searcher
preserves that dependency; it does not treat the output digits as independent
choices. It computes conservative intervals from the possible decimal prefixes. The **80,909 certificates**
cover all masks of the declared cases, with no interrupted cases.

The [separate verifier](../../solver/verify_feedback_decimal.cjs) recomputed
the sequences with a queue, reconstructed each prefix and counted arithmetically
the admissible integers in the intervals. It also checked the completeness of the
seeds and of the cases. It does not import the searcher nor its successor function.

Files: [specification](spec.json), [summary](summary.json),
[certificates](cases.jsonl), [independent check](verification.json).

## 2. Lists as column order

This family reuses the 43 lists and adds the three decoded labels
from the page itself: `matrixsumlist`, `lastwordsbeforearchichoice` and
`thispassword`. There are **46 lists and 168 distinct keys**, using the original
integers or their concatenated digits, in both directions.

Models:

- Incomplete columnar transposition, with left-to-right tie-breaking.
- The same, with right-to-left tie-breaking.
- Myszkowski: columns of equal value are read together, row by row.
- Ascending/descending values; permutation and inverse; reversal of the input
  and of the output independently. No padding is inserted in the last row.

The algorithms reproduce the ACA examples for
[incomplete columnar transposition](https://www.cryptogram.org/downloads/aca.info/ciphers/IncompleteColTransposition.pdf)
and [Myszkowski](https://www.cryptogram.org/downloads/aca.info/ciphers/Myszkowski.pdf).
72 inversion checks and 54 planted-message recoveries also passed.

For each permutation, **any one of the nine symbols**, individually, may
represent zero or its original digit at each occurrence. The final conversion
is the same: full decimal integer to minimal bytes below 128.

| Field | Proposed permutations | Distinct permutations | Cases with the nine symbols | Candidates |
|---|---:|---:|---:|---:|
| DBBI | 8,064 | 6,240 | 56,160 | 0 |
| FAED | 8,064 | 6,184 | 55,656 | 0 |
| Total | 16,128 | 12,424 | **111,816** | **0** |

All cases finished: **357,956 nodes and 234,886 certificates**.
The [independent verifier](../../solver/verify_columnar_decimal.cjs) builds
the permutations by sorting all grid positions by tuples, instead of reading
columns as the searcher does. It regenerated the whole permutation collection, checked
each mapping and confirmed all intervals by arithmetic counting.

Files: [specification](columnar/spec.json), [models](columnar/models.jsonl),
[summary](columnar/summary.json), [certificates](columnar/cases.jsonl),
[independent check](columnar/verification.json).

## Reproduction and limits

```powershell
node solver/feedback_decimal_constraints.cjs run
node solver/verify_feedback_decimal.cjs
node solver/columnar_decimal_constraints.cjs
node solver/verify_columnar_decimal.cjs
```

There are **168,456 full cases, 463,134 nodes and 315,795 checked certificates**.
Each verifier also passed 65,536 counting controls of small
integers and 300 controls of larger lengths. The values of the 43 lists
were compared with the preserved specification of the previous round; that
comparison does not prove that any list is the key intended by the author.

The conclusion excludes only the declared models. It does not cover all
column permutations, double transposition, arbitrary substitution combined
with transposition, several symbols simultaneously zeroable, other bases or
binary data. It is not evidence that the puzzle is impossible or that
private information is missing. **No password or private key was recovered.**

Do not revisit these same seeds, keys and rules merely by swapping zero
selectors: every choice within the model has already been covered. The frontier
remains a transformation derived from the clues that produces an authentic
opening of SMALL, TAIL32 or COSMIC.
