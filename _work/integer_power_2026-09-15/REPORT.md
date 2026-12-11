# Integer powers before the conversion into bytes

**No final password or key recovered.** The reference to primes motivated
the hypothesis `N = P^e`. There is no primary instruction confirming that
use. To avoid picking only a few primes, all possible integer exponents
were covered in the model.

## Model and result

DBBI or FAED as a whole, in original order or with all symbols inverted,
is a decimal with `a=1..i=9`. Any one of the nine symbols, individually,
may represent zero or its digit at each occurrence. We search for an exact
power `N=P^e`, with `e>=2` and all minimal big-endian bytes of
`P` below 128. This includes ASCII controls and is more permissive than
requiring a printable phrase.

Since all possible numbers are greater than 1, `P>=2`. Hence it suffices
to examine `e<=floor(log2(max N))`: 301 in DBBI and 1,892 in FAED. There were
**39,438 full cases, 42,960 nodes and 41,199 exclusion certificates**,
with no candidates, partial cases or AES attempts.

The searcher computes integer roots by Newton and discards intervals that
do not contain a power with a seven-bit root. A separate verifier,
which does not import those functions, uses binary search for the roots and arithmetic
counting of the admissible integers. It confirmed each certificate, the full
coverage of the masks and the complete set of exponents.

The searcher passed 22,450 root controls, 12 planted messages and 36
comparisons with direct enumeration. The verifier passed another 22,240
root controls, 65,536 small counts and 300 width checks.

## Limits and reproduction

Modular exponentiation/RSA, block splitting,
transposition, other bases, other alphabets or binary plaintext were not excluded. The
result does not authorize concluding that the prime numbers are irrelevant.

```powershell
node solver/integer_power_constraints.cjs run
node solver/verify_integer_power.cjs
```

Inputs and hashes: [spec.json](spec.json). Counts: [summary.json](summary.json).
Independent check: [verification.json](verification.json).
Programs: [searcher](../../solver/integer_power_constraints.cjs) and
[verifier](../../solver/verify_integer_power.cjs).
