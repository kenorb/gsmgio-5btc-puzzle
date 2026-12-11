# Unforeseen hint, colors and primes — 11/09/2026

**Result: no new decryption.** The round recovered the context of
answer #6509 and excluded specific models by constraints over the integer
fields. No justified new password was found to test in AES.
SMALL, TAIL32 and COSMIC remain without a validated opening.

## 1. What the unforeseen hint actually identifies

Primary source: local export `result.json`; the excerpts used are in
[hint_context.json](hint_context.json), with dates, authors and answers.
The creator appears as Jrk Bgrt, `user9815232`.

| Message and date | Content and context | Limit of the inference |
|---|---|---|
| #5963, Janusz, 01/03/2021 08:34:22 | Asks which primes to use and suggests 2, 3, 5, 7 | That list is the participant's |
| #5966 and #5969, Jrk Bgrt, 01/03/2021 08:34:42 and 08:35:15 | Reacts to reaching the primes part and notes that this may have been a hint | Supports the use of primes, without selecting values or operations |
| #6245, #6247, #6248, Janusz, 05/03/2021 10:15 | Asks about XOR of colors, then sum and red | These are the participant's proposals |
| #6250, Jrk Bgrt, 05/03/2021 10:15:26 | Says `Infrared` in the middle of that conversation; #6252 adds that there will be no hints | It is a real creator line, but does not expressly endorse XOR or sum |
| #6508 and #6509, 14/03/2021 | #6508 asks for a hint about `matrixsumlist`; #6509 answers directly that there has already been an unforeseen hint | The answer does not point to one specific earlier message |

**There are at least two plausible antecedents for #6509: the mention of primes
and the line about infrared. No reply link was found that chooses one of them.** The reading of infrared as "invisible" in #6518 is
Janusz's, not an explanation by the creator.

These lines already appeared in earlier project surveys, including in the
`BRIEFING.md` of 02/09. This round's contribution is to preserve the context
and bound the attribution, not to claim the discovery of an unprecedented hint.
The later confirmation of primes and zeroing still stands: #8000,
26/12/2021, and #8330, 09/01/2023. It does not resolve the missing operation.

## 2. Two fixed values on the colors: an exact contradiction

Model declared before execution:

1. All blue cells receive the same integer `p >= 2`; all
   yellow cells receive `q >= 2`.
2. Each uncolored cell keeps its bit, receives the inverted bit, or receives
   zero. These are three distinct cases, applied uniformly.
3. The 14 rows or the 14 columns are summed, in direct or reverse order.
4. Their minimal decimal representations are concatenated, with no separator or
   zero padding.
5. Digits 1 to 9 become `a..i`; both 0 and 7 become `g`. Each occurrence
   of `g` may represent either of the two options.
6. The output must coincide with **the whole DBBI or the whole original FAED**.

Each sum has the form `b_i*p + y_i*q + c_i`. Rows with the same triple of
coefficients produce exactly the same number and, therefore, the same
letter excerpt. The largest repeated excerpt of DBBI has four characters;
FAED's has five. This bounds the size of the repeated sums and the
values of the colors, without choosing an arbitrary ceiling for the primes.

For example, on the rows with the original bits, the repetitions imply,
for DBBI, `p <= 4996` and `q <= 9992`. Even using those bounds on all
rows, the concatenation can have at most **64 digits**, while DBBI
has **91**. The contradiction precedes the search for any pair of primes.

| Profile, in both orders | Maximum length for DBBI | Maximum length for FAED |
|---|---:|---:|
| Rows / original bits | 64 | 78 |
| Rows / inverted bits | 63 | 77 |
| Rows / zero | 63 | 77 |
| Columns / original bits | 65 | 79 |
| Columns / inverted bits | 65 | 79 |
| Columns / zero | 58 | 72 |
| Required length | **91** | **570** |

**All 24 cases are impossible in this model, for any integers
`p,q >= 2`, including all primes.** This does not exclude using the sums
as a key, applying another transformation after them, or assigning different
values to cells of the same color.

Code: [color_sum_constraints.cjs](../../solver/color_sum_constraints.cjs).
[Specification](color_sum_spec.json), [results](color_sum_results.json)
and [summary](color_sum_summary.json).

## 3. Other representations of the sums

57 more profiles were declared, using the same two-fixed-integers hypothesis
and requiring the coincidence of the whole decimal concatenation:

| Family | Profiles | Targets | Result |
|---|---:|---|---|
| Binary positional value of each row/column, with powers-of-2 weights | 24 | DBBI | No match |
| The 28 row and column sums, in the specified orders | 24 | DBBI and FAED | No match |
| The 24 eight-bit groups of the original spiral, with or without the final four-bit group; inversion of the list without the tail | 9 | DBBI and FAED | No match |

Total: **90 complete searches**. In 37 cases, the length already contradicts
the bounds. In the other 53, the possible first sums determine the
integers by a linear system; 78 pairs were found that passed
the partial checks, but none reproduced the whole field.

The binary positional values case was searched only for DBBI.
No claim is made that this model was excluded for FAED. The orders and
exact coefficients are in the
[additional specification](color_sum_extended_spec.json).
Code: [color_sum_extended.cjs](../../solver/color_sum_extended.cjs);
[results](color_sum_extended_results.json) and
[summary](color_sum_extended_summary.json).

## 4. Primes as factors of the whole numbers

The page already converts whole decimal numbers into text in other excerpts.
A different hypothesis is to use primes as factors: represent the whole DBBI
or FAED as an integer `N`, allowing each `g` to be 0 or 7, and obtain
`N*p` or `N/p`, requiring exact division.

The **44 primes up to 196** were used, the total number of cells of the original
matrix. That range is an explicit investigative choice; no
creator line establishes that ceiling. The output must have all bytes
of the minimal representation in big-endian order between 0 and 127. That filter
includes control characters, being broader than printable text.

**176 complete cases, no seven-bit output.** The interval proof traversed 382 nodes; 138 cases were eliminated in the initial interval. It
covers all 1,024 choices of DBBI and all `2^107` choices of FAED
for each declared operation and prime. It is not equivalent to physically enumerating
all those combinations.

Five joint operations were also bounded, allowing simultaneously
all masks of both fields: `FAED/DBBI`, product, sum, difference
and XOR. In all of them, the intervals already force a byte greater than 127. In division,
the first byte is `D6`; in the product, the second is `9C`; in the sum, difference
and XOR, the second stays between `D4` and `D5`.

These results exclude only the direct reading of the results as
seven-bit bytes. Binary data, other encodings, other factors
and additional operations remain outside the test.

Code: [prime_scale_constraints.cjs](../../solver/prime_scale_constraints.cjs).
[Specification](prime_scale_spec.json),
[results and joint bounds](prime_scale_results.json) and
[summary](prime_scale_summary.json).

## 5. Controls and reproduction

```powershell
node solver/color_sum_constraints.cjs
node solver/color_sum_extended.cjs
node solver/prime_scale_constraints.cjs
```

The three programs use only native Node modules, run their
controls before the tests and save the hashes of the inputs and of the code.
In this run **217 controls with planted solutions** and
**103 comparisons of solution sets with bounded enumeration** passed.
Those numbers describe controls, not password attempts.

An independent implementation in Python 3.12 also checked:

- The 69 profiles, rebuilt directly from the matrix, colors and spiral.
- The 114 sum searches, including the repetition/length bounds.
  For the 53 cases that required inversion, it allowed all possible
  shifts of the second sum, a set broader than the main program's
  alignment. It checked 10,518 integer pairs of that broader
  search without obtaining a full match.
- The 176 factor searches. On DBBI, it explicitly enumerated 90,112 cases;
  on FAED, it used independent contradictions over byte intervals, with
  288 nodes. It also verified the five bounds of the joint operations.

Records: [sum verification](independent_verification.json) and
[factor verification](prime_scale_independent_verification.json).
They include hashes of the checked results. The Python check was
run as inline analysis; the Node commands above are the persisted, reproducible
programs of this round.

## 6. Consequence for the investigation

The operation linking colors/primes to `matrixsumlist` **remains unknown**.
This round closes the declared literal readings; extending the ceiling of the
primes cannot save the sum models already excluded for all
integers. There is also no new reason to resume the partial FAED/base127 search.

The next useful model must specify another role for the sums — for
example, parameters of a transformation — and explain that role with a
hint or independent prediction. There is still not enough evidence to
choose a specific formula. The `Infrared` reference remains
ambiguous and does not, by itself, authenticate an RGB, XOR or sum operation.

SalPhaseIon → SMALL remains the comparative priority. The exclusions
of this round do not demonstrate that information is missing, that it is impossible
to solve the puzzle, or that any historical chain is valid.
