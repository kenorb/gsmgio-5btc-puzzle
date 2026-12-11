# The colors' primes and per-character RSA

**No password found.** The bounded reading below was excluded,
including all number separations and allowed zero choices.
Search and verifier exited with code 0 on 16/09/2026.

## Hypothesis and domain

The original colors give `#3F48CC = 4.147.404 = 2²·3·37·9341` and
`#FFF200 = 16.773.632 = 2⁹·181²`. The hypothesis uses one distinct prime
factor of each color as `p,q`, and writes `c = m^e mod (p·q)` in decimal, where
`m` is a character. The community considered RSA; this is not a confirmed
indication from the creator.

[RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) specifies
distinct odd primes for RSA. The test relaxes that requirement and includes
the factor 2, besides examining all classes of invertible exponents,
including the identity class. It does not implement OAEP or other padding.

| p | q | n | λ(n) | Invertible classes |
|---:|---:|---:|---:|---:|
| 2 | 181 | 362 | 180 | 48 |
| 3 | 2 | 6 | 2 | 1 |
| 3 | 181 | 543 | 180 | 48 |
| 37 | 2 | 74 | 36 | 12 |
| 37 | 181 | 6697 | 180 | 48 |
| 9341 | 2 | 18682 | 9340 | 3728 |
| 9341 | 181 | 1690721 | 84060 | 22368 |

There are 26.253 modulus/class pairs. For each one, the 368 models cover
complete DBBI and FAED, in both directions; minimal decimal or with leading
zeros up to the modulus width; `a=1,…,i=9`; and zero, one or two
letters being worth zero independently at each occurrence. There are 46
zeroable letter sets. The text repertoire is TAB, LF, CR and
ASCII 32–126, always with `m<n`.

## Result and proof

**9.661.104 models; no complete path in the declared repertoire.**
Consequently there is no candidate from this reading to test in AES.

The search builds the possible numbers by chunks and uses dynamic
programming. The verifier reconstructs the codes by BigInt exponentiation and
checks each decision using a trie of decimal words and walking
the text backwards. The producer passed 12 planted messages
and 24 enumerated small cases; the verifier has 12 more controls.

A third check, in Python, computed 2.572.060 character ciphers
and recovered them with the inverse exponents. The hash of the code stream coincides
with those of the other implementations:
`1561102f64bfe283e2f69f0f1b7cf8ae49e5568ad1bac2b12459ea52877ee4b3`.

- [Specification](spec.json) and [summary](summary.json).
- [Verification of all decisions](verification.json).
- [Independent arithmetic check](independent_arithmetic.json).
- [Searcher](../../solver/rsa_color_blocks.cjs) and
  [verifier](../../solver/verify_rsa_color_blocks.cjs).

To check the existing record: `node solver/verify_rsa_color_blocks.cjs`.
The producer refuses to overwrite results.

The negative does not cover blocks with several characters, other moduli,
other alphabets, permutation of the digits or prior transformations.
The [extension with multi-byte blocks](../rsa_color_multibyte_2026-09-16/REPORT.md)
addresses the first of these gaps explicitly.
