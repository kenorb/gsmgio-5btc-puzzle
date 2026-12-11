# Checkerboard: exact masks and words — round concluded

**There is still no final password.** The calibration, the 180 cases and the
cryptographic tests were concluded and checked. The campaign started on
16/09/2026, around 06:57 UTC, and ended with exit code 0 near 07:30 UTC.
The real candidates were also verified by a separate implementation.
No process of this round remains active.

## Why resume this family

The previous test of unknown alphabet and `g=0/7` did not recover well the
controls with prefixes `0,7` and `1,7`. Moreover, even providing the true
alphabet to the four-letter optimizer, the highest-scoring output could contain
wrong words. The failure was partly the selection criterion's, not only
the number of attempts.

This round keeps the family explicitly bounded: table with 28 positions,
A–Z and two reserved positions; two decimal prefixes; `a=1,…,i=9`, with each
`g` independently 0 or 7; no prior shift or transposition.
The kinship with the known cipher of phase 3.2 motivates the test, but does not prove
that it is the correct operation for FAED.

## Method change

1. The choice of zeros is optimized exactly at each alphabet proposal,
   using the already checked mask algorithm. There are four restarts and
   4,000 proposals per restart, temperature from 0.04 to 0.0001.
2. A word decoder searches simultaneously for the zero choices
   and the word boundaries. For a fixed alphabet, it maximizes the sum of the
   logarithms of the frequencies by dynamic programming, without previously selecting
   a mask or a word separation.
3. The alphabet is refined for up to twenty rounds, each one examining all the
   377 distinct swaps between its positions. The strictly better best
   neighbor is accepted. A round without improvement ends that refinement.
4. Two starting points are used when their codes differ: the new
   best quadgram alphabet and the best one of the previous campaign.

The word optimization for a fixed alphabet is exact on the declared
vocabulary. **The alphabet search remains heuristic.** A round without improvement
does not prove that the alphabet is the correct one or the global best.

Each refinement maximizes the sum of the word scores. The comparison between
configurations uses the per-letter average of the best results thus obtained;
it does not amount to globally maximizing that average.

The vocabulary comes from [Peter Norvig, Natural Language Corpus Data](https://norvig.com/ngrams/),
independently of Telegram and of the ciphers. The file `count_1w.txt` provides
words and counts. After the letter filter, maximum length of 32 and one-letter words
limited to A/I, there are 333,296 entries. The normalization uses the original
sum of 588,124,220,187 occurrences, prior to the filter.

The vocabulary also contains acronyms, names and rare terms. Splitting an output
into entries of that file **does not** demonstrate that it is coherent English.
The language score also does not authenticate a password.

[Model and hash of the data](word_model.json).

## Calibration concluded

The three previous controls use the same 417-letter quote, but random
alphabets and different prefixes. Three more controls use excerpts chosen
by a deterministic rule to produce exactly 570 symbols, the size
of FAED. The true alphabet is not given to the search.

| Control | Prefixes | Encrypted symbols | Expected/obtained letters | Edit distance |
|---|---|---:|---:|---:|
| Old 0 | 1,4 | 714 | 417/417 | 0 |
| Excerpt 0 | 1,4 | 570 | 330/330 | 0 |
| Old 1 | 0,7 | 757 | 417/417 | 9 |
| Excerpt 1 | 0,7 | 570 | 316/316 | 7 |
| Old 2 | 1,7 | 684 | 417/417 | 0 |
| Excerpt 2 | 1,7 | 570 | 343/369 | 274 |

There are three exact recoveries in six cases. There was a large improvement in the
old controls, but excerpt 2 still failed. Therefore, the method does not allow
ruling out the cipher from a search without a solution.

The independent verifier does not import the searchers. It uses a graph of
complete words and reverse dynamic programming, instead of tracking
word prefixes in the forward direction. It checked 12 small models by
enumeration of 303 masks, 184 outputs with words, 376 quadgram paths
and 18 optima for fixed alphabets. It reconstructed the messages, scores and distances.

- [Plan of the controls](controls_spec.json).
- [Full controls](controls.json).
- [Verification of the controls](control_verification.json).

An additional control with the known table of phase 3.2, after hiding zeros
as `g`, recovered exactly its 91 letters:
`INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE`.
That control provides the known alphabet and does not measure the alphabet search.
[Result](phase32_word_control.json).

## Auxiliary probes

- The quadgram-only optimization was repeated with the best mask at each
  proposal. Its results were preserved in [probe_controls.json](probe_controls.json).
- The comparison of word criteria, with true, old and
  new alphabet, is in [word_controls.json](word_controls.json).
- The 200 best distinct letter sequences were enumerated under the
  word model, providing the true alphabet. The text of controls
  0 and 2 appears in first place; control 1 does not appear among the two hundred.
  [Enumeration](word_path_controls.json). This evidences residual ambiguity.
- A word-pair model was tested only on the controls and did
  not consistently improve the exact recovery. It was not used in the real
  campaign. [Model](bigram_model.json), [results](bigram_controls.json).

These probes are not decryptions of the puzzle and do not enter as AES candidates.

## Campaign concluded

The [specification](spec.json) was written before the campaign. It includes hashes
of the sources, data, controls and cases of the previous campaign.

All 45 pairs of prefixes are examined, the two directions of FAED and
two inputs: the real field and the first deterministic shuffling of the
previous campaign. There are **180 declared configurations**, with the same
parameters on both sets. A single shuffling does not provide a
precise estimate of statistical significance.

The log `cases.jsonl` contains the 180 finished cases. `progress.json` is
only a historical tracking record. The conclusion was observed
in the process and checked in `summary.json`; no process remains active.
The run was done with the command below. It refuses to overwrite the existing
log; restarting the campaign is not necessary:

```powershell
node solver/checkerboard_word_search.cjs run
```

The 90 real cases were already checked by the verifier's `real` command.
4,745 outputs with words, 4,986 quadgram paths
and 314 optima for fixed alphabets were reconstructed, including the calibration controls.
The real part made 1,130,875 quadgram evaluations and 518,523 word evaluations.
[Verification of the real cases](real_verification.json).

The complete check of the 180 cases also ended with exit code 0:

```powershell
node solver/verify_checkerboard_words.cjs
```

There were **2,261,344 quadgram evaluations and 1,041,193 word evaluations**.
The independent verifier checked 9,468 outputs with words, 9,459 quadgram
paths and 610 optima for fixed alphabets, including the calibration.
[Full summary](summary.json), [full verification](verification.json).

| Input | Direction | Prefixes of the best result | Letters | Average score per letter |
|---|---|---|---:|---:|
| Real FAED | Original | 1,4 | 482 | −1.427639374 |
| Real FAED | Reversed | 8,9 | 469 | −1.422007866 |
| Shuffling | Original | 1,3 | 482 | −1.416343622 |
| Shuffling | Reversed | 2,3 | 485 | −1.415975384 |

A less negative score is higher. The shuffling outperformed the real field in
both directions. None of these outputs forms a coherent message; loose
words and plausible separations also appear with random data.
The control is a comparison limited to one shuffling, not a statistical
proof that the chosen cipher is impossible.

## Cryptographic validation concluded

The oracle program preserved the 90 complete real cases in
`real_cases.jsonl`. Its SHA256 matches the verifier's. The conclusion of the
shufflings does not alter that set. All the stored quadgram improvements
were included, the best of each restart and all the improvements
of the word refinements. Repeated entries were removed.

The **10,330 distinct texts**, joined or with inferred spaces, generated
**41,320 passwords**, considering uppercase/lowercase and direct use or hexadecimal
SHA256. On the three blobs, with EVP-SHA256 and EVP-MD5, there were **247,920 AES
decisions**. The 954 bodies accepted by padding did not form an authenticated
message; none exceeded 54.44% of printable ASCII bytes and TAB/LF/CR.
Isolated padding does not prove the password.

The SHA256 hashes of the candidates, the hashes of the accepted bodies and all the
32-byte windows of those bodies, in both orders, produced **919,404
distinct valid scalars**. None matched the public key of the
puzzle's address or its negation.

A separate implementation in Python, with PyCryptodome and coincurve, rebuilt
all the candidates, passwords, AES decisions — including the rejections —,
accepted plaintexts, scalars and public points. It also checked the known
AES control of phase 3.2, the curve generator and the derivation of the target address.

- [Cryptographic results](oracles.json).
- [Independent check](independent_oracles.json).
- [Texts considered](candidates.json).
- [Derived passwords](passwords.json).
- [Bodies with valid padding](padding.json).

These results rule out the password variants actually tested. The heuristic
alphabet search and the recovery failures of the controls prevent
ruling out the whole cipher family.

## Local sources

- [Search and refinement](../../solver/checkerboard_word_search.cjs).
- [Word decoder](../../solver/checkerboard_word_decoder.cjs).
- [Path enumeration](../../solver/checkerboard_word_paths.cjs).
- [Word-pair probe](../../solver/checkerboard_word_bigrams.cjs).
- [Independent verifier](../../solver/verify_checkerboard_words.cjs).
- [Cryptographic oracles](../../solver/checkerboard_word_oracles.cjs).

The limit remains the original goal: obtaining the correct password and a
verifiable final result. Planted messages, scores, loose words and padding do
not meet that goal.
