# Matrix as exponents of a product of primes

**No password found.** This bounded interpretation was excluded with exact
bounds, and the independent verification completed successfully.

## Hypothesis

Assign the first prime to the first cell of a route, the second to the
second, up to the first 196 primes. Each cell provides an exponent:
black/white are worth 0 or 1, while blue/yellow are worth two unknown uniform
primes, each at least 2. Multiplying all the powers yields a single integer,
whose decimal representation would be DBBI or FAED.

This allows zero exponents, unlike the strictly-positive-lists variant
rejected previously by parity. It is a hypothesis motivated by the matrix and
by the primes, not a proven instruction of the creator.

The integer has the form `N = A·B^p·Y^q`: A is the product of the background
positions with exponent 1; B and Y are the products of the blue and yellow
positions; p and q are the unknown primes of the colors.

## Coverage and bounds

All distinct routes obtained by reflections, rotations and reversals of
reading by rows, alternating rows and clockwise inward spiral were considered.
There are **32 routes**, including the inverse spirals.
The four 0/1 assignments to the background and the two fields form **256 cases**.

The bound on the exponents is not arbitrary. For a field of L digits,
`A·B^p·Y² < 10^L` bounds p; for each p, `A·B^p·Y^q < 10^L` bounds q.
The inequalities are evaluated with exact integers. All primes within
the bounds are examined, including the possibility of p=q.

For each integer of the correct length, any bijection from `a,…,i` to `1,…,9`
was allowed, up to two letters also being worth zero per occurrence, and both
full directions of the field. The consistency of these relations can be
decided directly, without enumerating the 9! bijections.

## Result

DBBI does not have even one pair of prime exponents with the required length.
FAED has **11 combinations of route, background and prime pair with compatible length**. Their
**22 pattern comparisons**, counting both directions, failed.
The verification file points to the position and the contradiction of each one.
There is no AES candidate and no pending state.

The producer passed 36 small numerical models, checked by
enumeration, and four substitution controls. Another implementation,
in Python, generated the primes by division, the spiral by cell-by-cell
movement and the symmetries by transposition/reflection. It recomputed the coverage,
the products, all the bounds and the digit contradictions.

- [Specification](spec.json), [cases and bounds](cases.jsonl), [summary](summary.json).
- [Independent verification and certificates](verification.json).
- [Searcher](../../solver/prime_product_matrix.cjs).

Hash of the cases:
`9de2c1340e0d95ea4306e776c90858918660ed77e35f0d351410b07e3340d854`.

The negative does not cover other background exponents, shifted initial
primes, arbitrary orderings of cells, sum lists used as exponents
or transformations of the integer before writing it. The final password remains
unconfirmed.
