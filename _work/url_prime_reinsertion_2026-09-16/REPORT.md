# Prime ASCII values of the URL and reinsertion into the matrix

**Result: no final password recovered.** 3,250 passwords were tested,
against the three blobs and with the two declared EVP digests: 19,500 AES decisions.
The 80 accepted paddings contain no validated decryption; the largest proportion
of printable ASCII/TAB/LF/CR characters was 50.63%. The 3,250 derived scalars
also did not reach the prize's public key nor its negation.

## Hypothesis and link with the clues

The 24 colored cells mark the last bit of the 24 bytes of
`gsmg.io/theseedisplanted`. This is verifiable in the transcribed image. This
round's hypothesis interprets the **ASCII values** of those characters
as the numbers to be selected by primality, instead of testing the primality
of their positions. No statement by the creator confirms this operation.

There are nine characters with prime value, forming `gmg/eeeae`:
`103,109,103,47,101,101,101,97,101`. Their sum is 863. These arithmetic facts
do not authenticate a message or a rule of the puzzle.

Three selections were fixed: prime values, non-prime values and all the
values. The last two are comparison alternatives. For each selection,
three matrices were built:

1. Preserve the bits of the selected bytes and zero the remaining bytes.
2. Replace each colored cell with the selected ASCII value, or zero,
   keeping the bits of the uncolored cells.
3. Make the same replacement, also zeroing all uncolored cells.

The last four bits of the original spiral are zero and remain zero.
The nine matrices generate lists of rows, columns, rows+columns,
columns+rows and row/column interleaving, also in reverse order:
**90 lists**. Each list receives six fixed formats: concatenated decimal,
commas, spaces, newlines, compact JSON and brackets with comma/space.

The materials are the list alone or followed by one of the two clauses already
fixed in the investigation of the last words:

- `reinsertingtheprimebasicsafterwhichyouwillberequiredto`
- `sheisgoingtodieandthereisnothingyoucandotostopit`

Also entering are the selected characters of the URL and their form with NUL in the
unselected characters. There are **1,625 distinct materials**, used
directly or after hexadecimal SHA256, totaling 3,250 passwords.

## Checking

The main program is
[url_prime_reinsertion.cjs](../../solver/url_prime_reinsertion.cjs).
It runs the known phase 3.2 control before the candidates.
An independent Python implementation, run inline, rebuilt the
spiral by walking, generated the primes by sieve, redid cell by cell
the matrices, lists, materials and passwords. PyCryptodome reproduced all the
AES decisions, including the negative ones; coincurve checked all the scalars.

- [Specification and hashes of the sources](spec.json)
- [Full derivation and materials](derivation.json)
- [Cryptographic results](oracles.json)
- [Independent check](verification.json)

The SHA256 of `oracles.json` is
`15ed40d88250ab2ea94f84b6d82db1895c3cba527cdd683ece1eb867e7f77693`.

The script can be run with `node solver/url_prime_reinsertion.cjs` in
a copy without `oracles.json` in that directory; it refuses to overwrite an
existing result. `derive(input)` is also exported for regeneration
without write side effects.

## Limit

The test covers only the materials and compositions above. It does not use new URLs,
arbitrary primes, offsets fitted to the results, other ciphers
or arbitrary binary windows as private keys. It does not demonstrate that
other interpretations of `matrixsumlist` are impossible.

The gap remains a transformation rule supported by the clues
that produces SalPhaseIon's password. There is no process of this round running.
