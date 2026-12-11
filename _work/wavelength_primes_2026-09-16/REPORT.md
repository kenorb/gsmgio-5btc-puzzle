# Primes in the conventional blue and yellow ranges

16/09/2026. **No final password or key validated.** We tested a physical,
still unconfirmed, reading of the color numbers: prime integer wavelengths,
used as weights in the sums of the initial matrix.

## Origin and limit of the hypothesis

In the conversation of 05/03/2021, the creator wrote "Infrared" (#6250) after
questions about summing or XORing the colors. Right after he wrote
"No hints" (#6252). This does not determine an operation nor confirm that
we should use wavelengths. The context is preserved in
[hint_context.json](../matrix_hint_2026-09-11/hint_context.json).

To make the test finite and reproducible, we used the convention of blue
between 450–495 nm and yellow between 570–590 nm, present on page 2 of the
[Project SPECTRA! material, LASP/University of Colorado](https://lasp.colorado.edu/wp-content/uploads/2011/06/Wood_monday_SPECTRA.pdf).
This is a choice of intervals for the hypothesis, **not a conversion
of the image's RGB values into single wavelengths**.

The primes in those ranges are:

```text
Azul:    457, 461, 463, 467, 479, 487, 491
Amarelo: 571, 577, 587
```

## Construction and result

The 21 pairs were applied to the colored cells of the original matrix.
The other cells kept the original bits or received zero.
For each of the 42 matrices, we used the sums of the rows and of the columns,
in both directions: **168 lists**.

Each list was serialized as concatenated digits, values separated
by comma, space or line break, JSON vector and 16-bit integers
in both byte orders. It was also concatenated, before or after, with
each of the two explicit readings of `lastwordsbeforearchichoice`:

```text
reinsertingtheprimebasicsafterwhichyouwillberequiredto
sheisgoingtodieandthereisnothingyoucandotostopit
```

This produced **5,880 distinct materials** and 11,760 passwords, using each
material directly or as hexadecimal SHA256. The passwords were tested
against SMALL, TAIL32 and COSMIC with EVP-SHA256 and EVP-MD5:

- **70,560 AES decisions**, 281 accepted paddings, no authenticated plaintext.
  The largest printable fraction, including TAB/LF/CR, was 55.70%.
- **5,880 hashes as scalars**, with no match against the prize's
  pubkey or its negation.
- On the 281 bodies with accepted padding, another **264,375 distinct scalars**:
  SHA256 of the body and all 32-byte windows, in both orders.
  None matches the target pubkey or its negation.

An independent implementation with PyCryptodome 3.23.0 and coincurve
21.0.0 rebuilt all the matrices, lists, materials and passwords. It reproduced
all the AES decisions, including rejections, all the plaintext
bodies and the 5,880 points derived from the pre-images. The known phase 3.2 and the
conversion of the pubkey into the prize address served as controls.

The result limits only these ranges, weights and password constructions.
It does not exclude frequencies, other units, other operations on the lists
or another interpretation of the creator's comment.

```powershell
node solver/wavelength_prime_passwords.cjs
```

[Specification and lists](spec.json), [materials](materials.json),
[full oracles](oracles.json), [summary](summary.json),
[independent verification](verification.json),
[verification of the plaintext windows](padding_scalar_verification.json),
[program](../../solver/wavelength_prime_passwords.cjs).
