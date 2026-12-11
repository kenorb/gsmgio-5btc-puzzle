# Prime integer frequencies as the weights of the colors

16/09/2026. **No validated final password or key.** This round tests
frequencies in THz, complementing the wavelength test in nm.

We use the same conventional ranges, blue 450–495 nm and yellow 570–590 nm,
from page 2 of [Project SPECTRA!, LASP](https://lasp.colorado.edu/wp-content/uploads/2011/06/Wood_monday_SPECTRA.pdf).
The relation in vacuum is `f[THz] = 299792458 / (1000 × λ[nm])`, using the
[exact speed of light defined in the SI](https://www.bipm.org/en/si-base-units/metre).
Integer bounds were computed with exact arithmetic, including the inversion
of the range endpoints. This is not a conversion of the RGB pixels
to unique physical frequencies. The creator's "Infrared" comment
also does not confirm this operation; see the
[preserved context](../matrix_hint_2026-09-11/hint_context.json).

```text
Blue, integers 606..666 THz:    607 613 617 619 631 641 643 647 653 659 661
Yellow, integers 509..525 THz: 509 521 523
```

The 33 prime pairs generated 66 matrices, keeping the original bits in the
uncolored cells or zeroing those cells. Row and column sums, in
both directions, produced **264 lists**. Each list had seven formats:
concatenated digits, comma, space or LF separation, JSON array and
16-bit big-endian/little-endian integers. They were used in isolation and
before/after each of these two readings of the Architect's speech:

```text
reinsertingtheprimebasicsafterwhichyouwillberequiredto
sheisgoingtodieandthereisnothingyoucandotostopit
```

The **9,240 distinct materials** generated 18,480 passwords, directly and as
SHA256 hexadecimal. SMALL, TAIL32 and COSMIC were tested with EVP-SHA256
and EVP-MD5: **110,880 AES decisions**, 439 accepted paddings, no authenticated
plaintext. The highest printable fraction, including TAB/LF/CR, was 54.43%.

The 9,240 hashes as scalars did not reach the prize pubkey nor its negation. On the 439 bodies with accepted padding, SHA256 and all 32-byte windows in both orders produced another **399,509 distinct scalars**,
also with no match.

An independent implementation in Python regenerated the bounds using
exact fractions, all lists, materials and passwords. PyCryptodome 3.23.0
reproduced every AES decision, including rejections and full bodies;
coincurve 21.0.0 reproduced the points. The known phase 3.2 and the derivation
of the prize address from the pubkey served as controls.

The conditional hypothesis of DBBI representing a hexadecimal
hash by substitution was also verified: among the 72 readings with two prefixes and
two directions, only the original reading with prefixes `b,g` yields 64
tokens of 16 types. Its direct and reversed patterns were compared
to the SHA256 of the **15,120 materials** of this round and of the wavelength
round, with no overlap between sets. There were **30,240 comparisons and
zero matches**. This does not prove that DBBI is a hash.

The negative bounds these ranges, units, serializations and combinations;
other operations on the matrix and the fields remain open.

```powershell
node solver/frequency_prime_passwords.cjs
```

[Specification and lists](spec.json), [materials](materials.json),
[oracles](oracles.json), [summary](summary.json),
[independent verification](verification.json),
[scalars of the bodies](padding_scalar_verification.json),
[pattern comparison](digest_pattern_verification.json),
[program](../../solver/frequency_prime_passwords.cjs).

SHA256 of the program: `2c20682e2767cc06ab0583a8b1cf941f1b880eedc9f941acfcb5c194500003a1`.
SHA256 of the materials: `0b3f02eff87c45d2fb6c9d93952d6bca56e3ff6303c7adc5dfa29fdffd9eea5d`.
SHA256 of the oracles: `fb7e84b4c78cc6b6b3d4775885ecd95729e4702883cdebc5a0b1d64a144c705f`.
