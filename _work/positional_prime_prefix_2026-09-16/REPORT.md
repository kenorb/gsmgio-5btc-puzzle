# FAED as a list of numbers in prime bases: prefixes

**No final password.** A hypothesis that previously had only necessary
bounds was completed and checked: FAED as the decimal concatenation of the
14 numbers obtained by reading rows or columns of the matrix in a prime
base.

This report covers the original or inverted order of the rows/columns. The
[extension to any permutation](../positional_prime_order_2026-09-16/REPORT.md)
is documented separately.

## Model

- A single prime base `r` for the whole matrix.
- Uniform prime digits `B` and `Y` for blue and yellow, `2 ≤ B,Y < r`.
  The two may be equal.
- Fixed values 0 or 1 for black and white, chosen independently.
- Reading by rows or columns, with the same internal direct or inverted
  orientation in all of them; concatenation of the 14 minimal decimal
  representations.
- FAED in the original or inverted direction; any bijection `a..i → 1..9`.
  Occurrences of up to two selected letters may represent zero instead of
  their positive digit. There are no separators and no removed digits.

The primes clue and the name `matrixsumlist` motivate the investigation.
The positional reading and the condition of colors below the base remain
hypotheses, not instructions attributed to the creator.

The [length study](../positional_prime_bases_2026-09-16/REPORT.md)
bounded all possible primes, without choosing an arbitrary ceiling. Two of
the 16 profiles admit no base. In the others, there are 6,975
profile/base pairs, with bases between 1,181 and 29,501. Those intervals
were also rechecked here.

## Constraint that avoids enumerating all pairs

For a fixed row, the value is `A(r)·B + C(r)·Y + D(r)`, with non-negative
integer coefficients. Fixing the prime of the color with the larger
coefficient and letting the other color vary over all its primes produces
a numeric interval. If the extremes have the same length, their common
initial decimal digits appear in **all** the values inside the interval.

That beginning must be compatible with the beginning of FAED. One letter
cannot receive two different positive digits, two symbols cannot receive
the same positive digit, and zeros cannot require more than two zeroable
letters. Any contradiction rejects all the primes of the other color
simultaneously.

Reproducible example: first row, base 8,377, blue 2 and black/white 0.
For every yellow prime from 2 to 8,369, the number begins with `484`. FAED
begins with `fae`. That would require `f=4` and `e=4`, contradicting the
bijection. The possibility of zeros does not change those three positive
digits. [Exact values](example.json).

## Completed result

The first numbers of the lists in the original and inverted order
correspond to rows/columns 0 and 13. All 13,950 cases of
profile/base/first row were examined, with 27,310,080 dominant prime
values. The two directions of the field generated **54,620,160 interval
certificates**. No interval remained compatible.

They cover 118,276,063,712 scenarios of base, colors, profile,
original/inverted order and field direction parameters. **That number
counts the coverage of the intervals, not individual attempts executed**,
nor distinct texts. All digit maps and choices of up to two zeroable
letters are implicitly covered by the contradictions, without enumeration
of alphabets.

The independent verifier does not import the searcher. It recomputes the
coefficients with explicit powers, the primes by division, the necessary
extremes of the base and each numeric prefix by integer division. It
checks the contradiction as a relation between positions of the text,
instead of repeating the searcher's map assigner. All certificates and the
coverage passed.

The implementation also passed 3,072 small substitution models enumerated
directly and 96 controls with planted numbers from the matrix.

## Reproduction and limits

```powershell
node solver/positional_prime_prefix.cjs
node solver/verify_positional_prime_prefix.cjs
```

The producer refuses to overwrite existing results. The verifier can be
repeated over the preserved files.

- [Specification and controls](spec.json).
- [Summary](summary.json).
- [Independent verification](verification.json).
- [Searcher](../../solver/positional_prime_prefix.cjs).
- [Verifier](../../solver/verify_positional_prime_prefix.cjs).

The result does not cover colors greater than or equal to the base,
non-prime bases, weights varying per cell, different orientations per row,
separators, prior transformations or another use of the list. There was no
material to test as an AES password. The intended method for
`matrixsumlist` remains unknown.
