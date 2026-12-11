# Zeroing of any symbol — 15/09/2026

**Result: the puzzle remains without a validated solution.** 36
tests of one numeric model were completed, with no candidate text or new password. SMALL,
TAIL32 and COSMIC were not opened in this round.

## Clue → hypothesis

Message #8000 from Jrk Bgrt, dated 26/12/2021 in the local export, says that some
characters need to be zeroed, but does not identify which. The
[transcribed source](../review_2026-09-11/primary_clues.json) and the
[audited context](../matrix_hint_2026-09-11/REPORT.md) do not establish
that they are necessarily the `g`s.

The round of 11/09 had examined all the `g→0/7` choices. This round
generalizes **only the identity of the ambiguous symbol**:

1. Choose a symbol `s` among `a..i`.
2. Each occurrence of `s` may, independently, be worth zero or its value
   `a=1..i=9`. The other eight symbols keep their values.
3. Interpret the whole field as decimal, including leading zeros;
   convert it to the minimal byte representation.
4. Require that **all** bytes be between 0 and 127. This admits control
   characters and is more permissive than requiring printable text.

Applications: DBBI and FAED complete, in the original order and with the sequence of
symbols reversed. There are `9 × 2 × 2 = 36` cases; the four cases with `g`
also serve as comparison with the previous result. There is no selection of
positions by colors, primes or apparent quality of the output. The model remains
a conditional interpretation of the clue, not an authenticated instruction.

## Algorithm → result

For each prefix of zero/digit decisions, the program computes an integer interval
containing all the remaining choices. If the interval contains no
integer representable only with seven-bit bytes, the whole branch
is impossible. The interval may contain numbers that do not correspond to the
masks; this makes the discard conservative.

| Field | Occurrences per symbol a, b, c, d, e, f, g, h, i | Complete cases | Candidates |
|---|---|---:|---:|
| DBBI | 3, 25, 8, 4, 18, 10, 10, 8, 5 | 18 | 0 |
| FAED | 54, 49, 52, 49, 69, 57, 107, 58, 75 | 18 | 0 |

All finished: **144 nodes, 90 exclusion intervals, zero pending branches**.
The program accounts exactly how many masks each interval covers.
The FAED/g case covers its `2^107` choices without physically enumerating them;
the largest DBBI case has `2^25` choices, for `b`.

**Restricted conclusion:** none of the nine symbols, when it is the only one with an optional
zero value, allows obtaining ASCII directly through the decimal conversion of the
complete field. The conclusion also holds when only the order of the
bytes is reversed: that does not change the property of all being smaller than 128.

No AES search was fired: the model generated no candidate from which
to derive a password. The discarded cases are not tested passwords.

## Independent check

The searcher passed 54 comparisons with full enumeration on small
examples and recovered 27 planted messages: `matrixsumlist`,
`lastwordsbeforearchichoice` and `thispassword`, each under the nine
ambiguous symbols. Another control checks the interrupted-search accounting.

The separate verifier **does not import the searcher nor the successor function**.
It directly counts how many integers with seven-bit bytes exist up to
a bound and demonstrates that `count(max) − count(min−1) = 0` in
each certificate. It rebuilds the bounds from the README, checks that
the masks do not overlap and that they cover all the choices of each case.

The 90 certificates of the 36 cases passed, 65,536 counting
controls and 600 length-change controls, up to 300 bytes.

## Reproduction and files

```powershell
node solver/zero_symbol_constraints.cjs
node solver/verify_zero_symbol.cjs
```

- [Searcher](../../solver/zero_symbol_constraints.cjs).
- [Independent verifier](../../solver/verify_zero_symbol.cjs).
- [Inputs, hashes and complete certificates](results.json).
- [Summary](summary.json) and [check](independent_verification.json).

The scripts read local files, use native Node modules and write only
into this folder. There was no change to the blobs, publication or transaction.

## Limits and consequence

The result does not exclude zeroing **several different symbols**, erasing/inserting
characters, using another base or another alphabet, interpreting lists of numbers,
obtaining binary data or applying a later transformation. It also does not
resolve the previous partial search of FAED/base127.

The gap remains the operation that connects colors/primes to `matrixsumlist`
and to the DBBI/FAED fields. Changing only which letter means zero does not fix
the model of whole decimal → ASCII. The next hypothesis must explain another
transformation supported by the clues; widening position selectors within
this already excluded model does not circumvent the contradiction.

In the public query of this round, the most recently updated issues
of the original repository were still #99, #93 and #106, all with updates
up to 11/09. [#99](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/99)
contained requests for proof of the solution claims; no new verifiable
decryption was found in that query. This does not prove that nobody
has solved the challenge.
