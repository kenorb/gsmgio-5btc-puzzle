# Prime factors of the colors as weights of the matrix — 16/09/2026

**No password or final key found.** An explicit formula was
tested to relate colors, primes, `matrixsumlist` and the last words.
The clues mention those elements; they do not determine the formula below.

## Numbers derived from the image

The PNG preserved at `_work/gsmg_live_2026-09/body_puzzle`, 1048×1556,
contains exactly the colors blue `#3F48CC` and yellow `#FFF200`. The check
used that valid PNG; `_work/archive/puzzle.png` was not recognized as a
PNG and did not enter the computation. The geometry and the 101 active bits come from the
previously checked inputs file.

| Color projection | Blue | Prime factors | Yellow | Prime factors |
|---|---:|---|---:|---|
| Sum of the hexadecimal digits | 54 | 2, 3 | 47 | 47 |
| Sum of the R+G+B channels | 339 | 3, 113 | 497 | 7, 71 |
| 24-bit RGB integer | 4,147,404 | 2, 3, 37, 9,341 | 16,773,632 | 2, 181 |

The table shows distinct factors; the multiplicities and the reconstruction
of the full numbers are in the specification. Each possible factor was
chosen for its own color, producing **14 pairs**. There was no arbitrary
swapping of the colors nor search for primes outside those factorizations.

## Composition of the passwords

Each colored cell receives the chosen factor. The others keep the original
bit or become zero. Rows and columns are summed, with five orders:
rows, columns, rows followed by columns, columns followed by rows and
interleaving. Each list is also tested in reverse order: **280 lists**.

The six exact serializations are concatenated decimal, commas, spaces,
line breaks, compact JSON array and array with spaces after commas.
There is no mod 10/26 reduction, byte truncation or list cutting.

For each text, the following are tested:

- the list alone;
- the list followed by one of the two clauses below;
- yellow prime, blue prime, list and clause, concatenated in that order.

The clauses had already been delimited in the [textual analysis](../recipe_audit_2026-09-11/FRONTEIRA_TEXTUAL.md):

```text
reinsertingtheprimebasicsafterwhichyouwillberequiredto
sheisgoingtodieandthereisnothingyoucandotostopit
```

The first comes from the authenticated text of phase 3.2, without using the
editorial line breaks of the README. The second comes from the Architect scene in the
script consulted previously. Its choice remains a hypothesis about
`lastwordsbeforearchichoice`; other boundaries were not tested here.

## Result and checks

The **8,370 distinct materials** generated 16,740 direct/hex-SHA256 passwords.
On the three blobs, with EVP-SHA256 and EVP-MD5: **100,440 AES decisions**, 411
padding acceptances and no authenticated result. The highest proportion
of textual bytes was 54.43%. Isolated padding does not validate a password.

**455,646 distinct scalars** were compared against the prize's public
key and its negative, with no match. They include the SHA256 of the passwords and
the SHA256/all the 32-byte windows of the bodies with padding, in both
byte orders. The count holds for this round, without claiming global
uniqueness relative to the previous tests.

A Python implementation redid the three projections, factorizations, each cell
of the sums, the 280 lists and all the materials. PyCryptodome redid all
the AES decisions, including the negative ones, and compared the full bodies;
coincurve redid all the scalars. The controls of phase 3.2,
of the secp256k1 generator and of the HASH160 of the reference public key passed.

The result rules out only the declared combinations. It does not prove that the
primes of the colors are factors, nor exhaust uses of `matrixsumlist`.

## Adjustment of the historical documentation

The README still presented `54+47=101` as the meaning of
`matrixsumlist` and as the explanation of markers of a binary
chain without authentication. The text was corrected: the equality is verifiable;
that interpretation is not confirmed. The BIP39
associations `blood`/`blind`/`movie` and the fragments `HASH`/`YIN` remain preserved
as hypotheses. The shuffling test conditioned on a chosen
recipe does not cover the previous selection of hypotheses and words.

## Evidence and reproduction

- [Specification](spec.json), [colors in the PNG](image_verification.json).
- [Lists](lists.json), [materials](materials.json),
  [independent reconstruction](material_verification.json).
- [Cryptographic decisions](oracles.json),
  [PyCryptodome/coincurve check](oracle_verification.json).
- [Program](../../solver/color_factor_sum_passwords.cjs).

```powershell
node solver/color_factor_sum_passwords.cjs
```

The producer refuses to overwrite complete results. SHA256 of the materials:
`af0faecaff7621936905c77d8c54a807563384b550e777a569e478e49d14b04b`.
SHA256 of the cryptographic decisions:
`b55d59ec6d4aa7a6823a6de5d98c46139126ff83ca3b0480fbdede53fad87baf`.
