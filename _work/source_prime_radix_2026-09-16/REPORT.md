# Prime bases on the input and limits of the base-127 output

16/09/2026. **The final password remains unknown.** This round
distinguishes two operations that are not equivalent: reading the input
in a prime base and converting a decimal integer to a prime base.
Neither was explicitly indicated by the creator; they are hypotheses to
combine the page's numeric conversion with the reference to primes.

## 1. Source prime base: family entirely excluded

Examined model:

1. Preserve each complete field, DBBI or FAED, in the original or
   reversed order.
2. Use `a..i = 1..9` and choose one letter that, per occurrence, may
   also mean zero. All nine letter choices were considered.
3. Read those digits in a prime base between 11 and 257, inclusive:
   51 bases.
4. Convert the integer into its minimal bytes and require that **all of
   them be in 0..127**, including any ASCII control.

The base range is the scope chosen for this experiment, not a range
confirmed by the author. Bases smaller than 11 cannot accommodate the
nine positive digits of that map. Reversing the byte order preserves
the condition that all bytes have seven bits and is therefore covered
by the same exclusion.

**Result: 1,836 complete cases, 3,200 nodes, 2,518 rejected intervals,
zero candidates.** DBBI and FAED have 918 cases each. Base 127, on its
own, has 36 cases, all incompatible. No AES attempt or private-key
comparison was triggered, because this hypothesis produced no
candidates.

Each prefix of zero choices determines an integer interval that contains
all its continuations. The searcher rejects the interval when the next
integer with seven-bit bytes exceeds its maximum. The rejected leaves
fully partition the possible masks, with no time limit or search cutoff
hit in this run.

The verifier does not import the searcher: it reconstructs the intervals
by Horner, counts the seven-bit integers in each interval and checks the
absence of overlap and the full coverage of the masks. It also
reconstructs the prime list with a sieve, using another algorithm.
150 small controls against enumeration passed, three planted-message
recoveries using the control decimal base, and 65,536 comparisons of
the independent counter.

This excludes only the described model. It does not cover digit
permutations, more than one zeroable letter, larger bases, code shifts,
byte truncation or binary output that depends on another
transformation.

## 2. Destination base 127: limits independent of the masks

Here the operation is the one from the previous research: read the field
as decimal with `a..i = 1..9`, allow each `g` as 0 or 7 and write the
integer in base 127. The previously accepted textual set was 32..126
plus TAB/LF/CR.

The minimum/maximum integer extremes give prefixes common to **all**
masks:

| Field and symbol order | Output digits | Fixed constraint |
|---|---:|---|
| DBBI original | 44 | Starts with code 1; also has 17 at position 4 |
| DBBI reversed | 44 | Starts with code 1 |
| FAED original | 271 | Starts with `9i` or `9j` |
| FAED reversed | 271 | Has codes 23 and 27 at positions 9 and 11 |

The table positions are counted from 1. The controls 1, 17, 23 and 27
fall outside that textual set. Thus, both senses of DBBI and FAED
reversed are excluded in this direct reading. FAED original cannot start
with a word made only of letters; **this does not rule out passwords
with numbers or texts with a numeric header**.

The previous FAED original/base127 search was still partial in this
round, with 177 candidates. It was later
[concluded and checked](../radix127_completion_2026-09-16/REPORT.md),
with exactly 188 outputs and no pending case; the old records were
preserved. The new prefix limit does not select any of the remaining
masks and does not justify claiming that the whole base 127 was
eliminated.

## Reproduction and files

At the repository root:

```powershell
node solver/source_prime_radix.cjs
node solver/verify_source_prime_radix.cjs
```

- [Specification and source hashes](spec.json).
- [All cases and certificates](cases.json).
- [Search summary](summary.json).
- [Decimal limits and destination prefixes](destination127_prefixes.json).
- [Independent check](verification.json).
- [Searcher](../../solver/source_prime_radix.cjs) and
  [verifier](../../solver/verify_source_prime_radix.cjs).

The SHA256 of the cases is
`b2e1291b4c1d0ddb8cf0be2f4eb92d8294cf9132db12ce6193d1cd909059ca9f`.
The result favors looking for the missing operation before the
conversion; it does not support automatically widening the prime range
or enumerating more constructed ASCII outputs. SMALL, TAIL32 and COSMIC
remain without an authenticated opening in this investigation.
