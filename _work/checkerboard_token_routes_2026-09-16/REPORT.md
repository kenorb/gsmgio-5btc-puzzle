# FAED b/g tokens on 11×41 and 41×11 grids

16/09/2026. **No final password or prize key validated.** The reading
with prefixes `b,g`, followed by the declared geometric routes and unknown
substitution, produced no coherent text nor authenticated candidate. The
alphabet search is heuristic; it is not an exclusion of the whole family.

## Hypothesis and calibration

In both directions of FAED, `b` and `g` consume the following symbol, while
the other letters are individual tokens. Each complete reading produces
**451 tokens of 25 types**. The length `451=11×41` allows trying
those two grids without padding or discarding symbols.

The routes include rows, columns, alternating rows/columns and spiral,
with reflections, reversal of the sequence and inverse permutations, using
row-major filling. There are 160 geometric descriptions that
reduce to **70 distinct permutations**. They are not all the possible
permutations of the tokens, nor all the pairs of input and output routes.

For each sequence, injective substitutions of the 25
symbols by 25 of the 26 letters A–Z were searched. The quadgram model is the
[previously checked general model](../ambiguous_checkerboard_2026-09-15/general_english/scorer.json),
independent of the Telegram export. Each search used eight restarts and
30,000 proposals per restart, with rejections of swaps of an index with
itself. The program uses incremental evaluations and periodically compares
them with the full score computation.

Before using FAED, the same searcher fully recovered **three
controls with exactly 451 letters**, shuffled alphabets and `J→I`:
an excerpt of the Declaration of Independence, one of phase 3.2 and one of Alice.
The true scores were −3.985142, −4.219672 and −4.183140.
The texts, alphabets, parameters and results are preserved.

## Comparison with shufflings

Besides the two real readings, two token shufflings were created
for each direction. They preserve all the frequencies of the 25 symbols.
They received exactly the same 70 routes, seeds and search parameters.

| Data | Best score, original direction | Best score, reversed direction |
|---|---:|---:|
| Real FAED | −5.444949 | −5.411045 |
| Shuffling 1 | −5.435783 | −5.409615 |
| Shuffling 2 | −5.461160 | −5.439686 |

A less negative score is better. In both directions, the real result
fell between the two controls. The fragments favored by the model do
not form coherent messages. Two controls do not allow a precise
estimate of significance; the comparison prevents treating those fragments
as sufficient evidence of decryption.

There were **420 configurations**, 140 real and 280 controls, with **96,921,451
proposal evaluations**. An independent implementation rebuilt
all the tokens, the 160 geometric labels, the 70 permutations and the
shufflings. It checked **25,502 stored paths**, their scores,
alphabets and positions in the sequence, besides the three exact controls.

## Cryptographic tests

All the global improvements and the best results of each restart
of the real configurations produced **8,120 distinct texts**. The
uppercase/lowercase versions, directly and as hexadecimal SHA256, generated
32,480 passwords. They were tested on SMALL, TAIL32 and COSMIC with EVP-SHA256 and
EVP-MD5:

- **194,880 AES decisions**, 816 paddings, no authenticated plaintext.
  The highest printable proportion, including TAB/LF/CR, was 59.49%.
- **16,240 hashes as scalars**, with no match against the prize's
  pubkey or its negation.
- On the bodies with padding, SHA256 and all the 32-byte windows, in both
  orders, produced **723,118 distinct scalars**, also with no hit.

PyCryptodome 3.23.0 reproduced all the AES decisions, including rejections
and full bodies. Coincurve 21.0.0 checked the points. The known phase 3.2
and the conversion of the pubkey into the prize address were controls.
The texts of the shufflings were not used as password candidates.

## Historical correction and limits

The old description of `straddle_bg_attack.py` said that the control had
the same length as FAED. The literal contains **387 letters**; `[:451]`
does not enlarge it. That number was checked via the AST without running the program.
The three controls of this round have 451 letters, verified by assertion.
The old program was preserved and the statement in ENDGAME was corrected.

This experiment does not cover other prefixes, independent choices of
zero, numeric keys before the checkerboard, general transpositions,
other alphabets or the whole substitution space. No result
justifies declaring VIC or checkerboards impossible.

```powershell
node solver/checkerboard_token_routes.cjs controls
node solver/checkerboard_token_routes.cjs run
node solver/verify_checkerboard_token_routes.cjs
node solver/checkerboard_token_route_oracles.cjs
```

[Controls](controls.json), [specification and routes](spec.json),
[all the cases](cases.jsonl), [summary](summary.json),
[verification of the paths](verification.json),
[candidates with provenance](oracle_candidates.json),
[oracles](oracles.json), [bodies with padding](padding.json),
[cryptographic check](oracle_verification.json),
[scalars of the bodies](padding_scalar_verification.json).

Programs: [searcher](../../solver/checkerboard_token_routes.cjs),
[verifier](../../solver/verify_checkerboard_token_routes.cjs),
[oracles](../../solver/checkerboard_token_route_oracles.cjs).

SHA256 of the searcher:
`17c7330747f228426be8d89e15804b47aa4ff64a5af27d3c0d681309de61a444`.
SHA256 of the cases:
`fe9fd3d91357d3549c9209e04ff9af2c06a0955bce3c5c7d7e71cefb84a0d21f`.
SHA256 of the cryptographic candidates:
`cbaad6a19bd4d5b895a786983c705c267c7a960566ef3c58f5384e66c4308d92`.
