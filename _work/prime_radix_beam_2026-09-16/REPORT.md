# Language-based prioritization over the five partial models — 2026-09-16

**No final password.** The previous probing of concatenated words in
prime bases accepted many acronyms and abbreviations. This round removed the
dictionary filter and ordered the `g→0/7` choices by the score of the full
text. It did not resume nor exhaust the pending states of the previous search.

## Model and method

We kept the five already declared partial FAED models: the two base-29
alphabets and the two base-31 alphabets in the original direction; in the
inverse direction, only the base-31 alphabet with space at index zero. See the
[alphabets and the previous probing](../prime_alphabet_words_2026-09-16/REPORT.md).

For each of the 107 `g→0/7` choices, the partial mask determines an
interval of possible integers. The common prefix of the representations of the
two extremes in the chosen base stays fixed for all continuations.
We score that prefix and keep the 1.024 highest-scoring masks.
Ties are broken by the lexicographic order of the masks.

The score sums the log-scores of the four-letter groups, ignoring
separators, and subtracts the uniform mean of the table per evaluated group. This
correction allows comparing prefixes of slightly different lengths.
The general English table is the same one already preserved in `general_english`, SHA256
`d2a64e70154725a0c0d1901690df47c73086e0bfc112ad419aad2eb069f89a43`.

This is **heuristic search**: an eliminated mask may have a
better continuation. Neither the global optimum nor the non-existence of a message
was demonstrated. There is no score threshold declared as the correct password.

## Calibration and comparison

Two known texts were encoded in the four alphabets, producing
eight controls of 637–653 digits and 119–144 ambiguous choices. The method
recovered all of them fully: seven in first place and one in second.
That last case demonstrates that a higher score does not guarantee the exact text.
The quadgram means of the known texts ranged between −4,259 and −4,076.

We also made a shuffled comparison per model. It keeps the
first 16 decimal characters, all positions of `g` and the frequency
of the remaining symbols, shuffling only their positions after the prefix.
The same 1.024 beam positions of the search were used on the real and
shuffled inputs. One sample per model **does not provide a p-value**.

| Model | Best real mean | Best shuffled mean |
| --- | ---: | ---: |
| Base 29, space first, original | −6,397 | −6,358 |
| Base 29, letters first, original | −6,394 | −6,402 |
| Base 31, space first, original | −6,244 | −6,375 |
| Base 31, letters first, original | −6,320 | −6,227 |
| Base 31, space first, inverse | −6,359 | −6,368 |

The best full real texts were inspected; they still have no
identified coherent message. The scores overlap the shuffled comparisons
and are below the controls. This does not justify presenting
their occasional fragments as instructions of the puzzle.

The ten real/shuffled runs evaluated 2.007.020 mask extensions;
1.003.510 belong to the five real inputs. These are evaluated partial states,
not that many complete masks. The five real inputs retained
**5.120 distinct candidates**, none present in the previous lexical list.

## Verification and authentication

Another program rebuilt the integers, converted the bases by division,
recomputed the scores over substrings and checked the 18.432 final candidates
of the eight calibrations and ten runs. Twelve small controls compared
the algorithm against all 704 possible assignments. This verifies the
recorded results, without turning the heuristic search into an exhaustive one.

Only the 5.120 candidates of the real inputs were used as passwords;
controls and shuffled data stayed out of that test. Across the four
previously declared text forms, there were 20.480 materials, 40.960
direct/SHA256-hex password cases and **245.760 AES decisions** on the three blobs and
two KDFs. The 982 paddings provided no authenticated opening; the largest
printable ASCII fraction was 56,96%.

Hashlib/PyCryptodome regenerated all the materials and reproduced all
the decisions and plaintexts. Digest of the decision sequence:
`7fded398083aa77b5e74b1b42b69ce7ba76387840800cd2e2950c72559d08ca9`.
The **41.942 distinct SHA256 hashes** of passwords and bodies were checked
as scalars with coincurve, without reaching the prize public point or
its negation. Padding, language score and isolated words do not authenticate
a solution.

## Reproduction and state

At the repository root, with a new output directory:

```powershell
node solver/prime_radix_beam.cjs _work/prime_beam_reproduction
node solver/verify_prime_radix_beam.cjs _work/prime_beam_reproduction
node solver/prime_joined_word_oracles.cjs _work/prime_beam_reproduction
```

The runs are deterministic, with fixed width and no internal time
limit. `controls.json`, `summary.json`, the 18 run records,
`independent_verification.json`, `oracles.json` and `oracles_verification.json`
preserve the results. No process of this round remains running.

The five previous lexical models **remain partial**. This round
does not exclude masks eliminated by the search, other alphabets, other zero
maps or other transformations. SMALL, COSMIC and TAIL32 remain without
a validated opening.
