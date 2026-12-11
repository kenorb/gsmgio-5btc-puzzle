# FAED: unknown alphabet and zeros on the checkerboard

16/09/2026, America/Sao_Paulo. **No final password or prize key
recovered.** The joint search did not separate FAED from shufflings with the
same frequencies. The alphabet was not exhausted, and hard controls
show the method's limitations; it is not an exclusion of the VIC cipher.

## Difference from the previous tests

`checkerboard.py`, `gpu_checkerboard.py`, `straddle_bg_attack.py` and
`straddle_sweep.py` already searched unknown alphabets. However, they fixed
the digits/tokenization and used the Telegram model, whose contamination was
confirmed in the previous round. There was no joint search of those
alphabets with the independent choice of `g=0/7` using the new general model.

This round's model considers:

- FAED whole, original and with all symbols inverted;
- `a=1..i=9`, with each `g` independently representing 0 or 7;
- two checkerboard prefixes between 0 and 9;
- unknown alphabet with A–Z and two reserved positions, which cannot
  appear in the continuous plaintext;
- no shift, transposition or decimal key before the checkerboard.

There are 45 prefix pairs, unordered: swapping the order of the prefixes can
be absorbed by the permutation of the two rows of the unknown alphabet.
The high number of `g` in FAED motivates investigating it as zero/7, but that
is not a confirmation of the mapping by the creator. Other aliases were not
examined in this round.

## Calibration before the real data

The first prototype allowed points ignored by the language score. In the
controls, it favored erasing rare letters, like parts of `MATRIX`.
That prototype and its outputs were preserved for audit, but did not
serve as the basis for claiming a solution. The main search uses continuous
A–Z text and rejects the reserved positions.

The search alternates letter/column swaps of the alphabet with changes in the
zero choices. Every 500 iterations, dynamic programming finds the
best zero assignment for that alphabet. The mask algorithm was confronted with direct enumeration: **288 small models, 816 masks,
all optima coincident**.

Three controls use the same 417-letter text, unknown random alphabets
for the search and different prefixes. The final effort equals that of the
real data: eight restarts, 20,000 iterations per restart.

| Prefixes | Control digits | Edit distance to the true text | Result |
|---|---:|---:|---|
| 1,4 | 714 | 3/417 = 0.72% | Recognizable message, three wrong letters |
| 0,7 | 757 | 123/417 = 29.50% | Insufficient recovery |
| 1,7 | 684 | 390/528 = 73.86% | Insufficient recovery, wrong length |

**These controls prevent interpreting the absence of a solution as proof
of impossibility.** Even the first one does not recover an exact password: rare
terms can receive a lower score than a wrong substitution. The controls
are also longer than FAED; they do not measure a universal success rate.

[Full controls](controls.json), [mask enumeration](mask_controls.json),
[prototype with ignored dots](controls_with_dots.json).

## Search and comparison with shufflings

Three deterministic shufflings preserving all the
frequencies of FAED were created. Each received the same prefix pairs, both
directions, the same parameters and seeds as the real search. They are negative
controls; their texts were not treated as password candidates.

| Input | Highest score found, considering both directions |
|---|---:|
| Real FAED | -5.082816 |
| Shuffling 1 | -5.061486 |
| Shuffling 2 | -5.051942 |
| Shuffling 3 | -5.114248 |

The less negative, the higher the score. FAED fell among the controls: two
shufflings received a higher score. None of the best texts constitutes
a coherent message. Three controls do not support a precise
estimate of statistical significance, but they show that such fragments can arise
without preserving the puzzle's order.

There were **360 configurations**: 90 real and 270 shuffled. There were
47,831,645 proposal evaluations and 1,312,343 calls to the mask
optimizer. Fifty configurations do not admit a complete reading with
two reserved positions, including 16 of the real ones. On the others, the alphabet
search was heuristic, with a finite budget. Do not confuse the termination
of those runs with enumeration of all alphabet permutations.

The independent verifier rebuilt the tables and the digit choices,
checked **18,449 saved paths** and their scores, enumerated again the
possible pairs of reserved positions by reverse dynamic programming and
checked the parameter and effort sets. It does not import the searcher.

[Specification](spec.json), [summary](summary.json),
[independent verification](verification.json).

## Validation of the real candidates

All global improvements and the best output of each
restart were preserved, not only the best final score. The **4,269 distinct texts** of
the real search were used in uppercase/lowercase, directly and as SHA256
hexadecimal, against SMALL, TAIL32 and COSMIC with EVP-SHA256 and EVP-MD5.

- 17,076 distinct passwords and **102,456 AES decisions**;
- 412 accepted paddings, no body with more than 56.97% of printable
  or whitespace bytes and no authenticated final decryption;
- **8,538 hashes as secp256k1 scalars**, zero matches with the prize
  public key or its negation.

A second implementation, with **PyCryptodome 3.23.0 and coincurve 21.0.0**,
reproduced every AES decision, including rejections, the 412 full bodies
and all curve point comparisons. The target pubkey was also converted
locally to `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`. The known phase 3.2 and the
secp256k1 generator served as positive controls.

[Candidates and oracles](oracles.json),
[check with independent libraries](oracle_verification.json).

## Consequence and reproduction

This round reveals neither a password nor a promising direction within this
model. Do not extend the annealing time merely because untested
permutations still exist. The open points remain: the operation required
by `matrixsumlist`, the role of the primes, another zero mapping, a
transformation before the checkerboard or another representation of the fields.

```powershell
node solver/run_joint_checkerboard.cjs controls
node solver/run_joint_checkerboard.cjs run
node solver/joint_checkerboard_oracles.cjs
node solver/verify_joint_checkerboard.cjs
```

Programs: [searcher](../../solver/joint_checkerboard_search.cjs),
[campaign and controls](../../solver/run_joint_checkerboard.cjs),
[oracles](../../solver/joint_checkerboard_oracles.cjs),
[verifier](../../solver/verify_joint_checkerboard.cjs).
