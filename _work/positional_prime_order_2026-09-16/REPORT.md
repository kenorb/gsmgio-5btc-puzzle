# Positional list in prime bases: any order of the rows

**No final password.** The search and the independent check ended with exit
code 0, with no match against FAED, allowing any permutation of the 14
numbers of rows or columns. There is no process of this round active.

## Hypothesis and coverage

All premises of the
[prefix test](../positional_prime_prefix_2026-09-16/REPORT.md) are kept:
uniform prime base, prime values of the colors below it, black/white
independently 0 or 1, rows or columns, uniform internal orientation,
minimal decimal representations, both directions of FAED, bijection of the
positive digits and up to two letters that may also represent zero.

The difference is the external order: the 14 numbers may appear in any
permutation. The base bounds remain valid because reordering the numbers
does not change the sum of the decimal lengths. All rows and columns of
the matrix have at least one colored cell; hence their values are
positive.

Every permutation has a first row. First rows 0 and 13 were already
rejected by the previous test, with an independent check. This extension
covers the other twelve, using the same prime intervals.

## Completed run

| Measure | Result |
|---|---:|
| Additional profile/base/first-row cases | 83,700 |
| Dominant prime values | 163,860,480 |
| Intervals rejected by the prefix | 327,720,907 |
| Intervals that required examining the second color | 53 |
| Second-color assignments examined in those intervals | 108,710 |
| Rejections by the first exact number | 3,861 |
| Rejections by the total length differing from 570 | 103,693 |
| Cases that required checking the continuation of the order | 1,156 |
| Nodes of those order trees | 16,184 |
| Pending trees | 0 |
| Complete matches | 0 |

In the last 1,156 cases, each tree has 14 nodes: the compatible first row
and each of the 13 options for the second. All second rows cause
contradiction. Therefore no permutation of the rest can repair the list.
The program allows continuing up to 14 rows when needed, but the real data
were rejected before that.

Sixteen controls with base 1,601, blue 37, yellow 101, direct/inverse
digit maps and two known orders recovered the planted order. They include
rows and columns and both internal orientations. All finished; the largest
control used 92 nodes. [Controls](controls.json).

## Independent check

The verifier does not import the searcher. It reuses only the routines of
the previous independent verifier for coefficients, primes and numeric
contradictions. It checks each interval certificate and all 108,710
secondary assignments. For the remaining trees, it reconstitutes all row
options and uses digit sets per symbol and symbols per digit to verify
each contradiction. It also checks the coverage and the hashes of the
previous proof that supplied the first rows 0 and 13.

All 83,700 additional cases, the 327,720,907 interval certificates, the
108,710 secondary assignments and the 1,156 trees were checked. There are
no pending states and no matches. Together with the previous proof, this
excludes the model for all primes allowed by the length bounds and any
order of the 14 numbers. [Full verification](verification.json).

## Artifacts and reproduction

```powershell
node solver/positional_prime_order.cjs
node solver/verify_positional_prime_order.cjs
```

The producer refuses to overwrite the existing journal. No new run of the
search is needed; the search process already ended with exit code 0.

- [Specification](spec.json).
- [Search summary](summary.json).
- [Searcher and order trees](../../solver/positional_prime_order.cjs).
- [Independent verifier](../../solver/verify_positional_prime_order.cjs).

The binary certificates store the position of each interval's
contradiction. The rare entries not rejected that way have complete tables
of the primes of the other color and, when needed, order trees.

No output provided a password for AES. This investigation tests a bounded
interpretation of the matrix; it does not exclude other meanings of
`matrixsumlist` or methods that transform the numbers before writing them.
