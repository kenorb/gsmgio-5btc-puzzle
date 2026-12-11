# Title capitalization — 2026-09-16

**No final password or key was found.** This round tests a limited
typographic observation; it does not establish a new instruction from
the creator.

The six examined HTML copies keep `SalPhaseIon` and `Cosmic Duality`.
In the former, the capitals sit at positions 1, 4 and 9, counting from
1: perfect squares. In the latter, they sit at 1 and 8, counting the
space: perfect cubes. The exact lengths are 11 and 14; without the
space, `CosmicDuality` has 13 characters, with capitals at 1 and 7.

The natural separation `Sal / Phase / Ion` and the capitalization of the
two words of the other title also explain those patterns. No
confirmation that they represent squares or cubes was found in the
consulted sources. The paths and hashes of the six HTML files are in
`spec.json`.

## Defined test

Seven masks were applied: square or cubic positions, with origin 0 or 1,
and the repetition of the capitalization of the three texts above. Each
mask and its complement were used in the two directions of DBBI and
FAED. The operations were to zero, keep or remove the selected positions
in the whole field, or to zero only the `g` selected by their order of
occurrence.

Each result was represented as decimal digits, letters `a=1,…,i=9` with
`o=0`, those letters in uppercase, and bytes of the complete decimal
integer. The materials were tested isolated and with each of the two
fixed clauses of the Architect's last words, before or after. The test
uses the direct password or its hexadecimal SHA256, the three AES blobs
and EVP with SHA256 or MD5. `spec.json` preserves the clauses and all
choices.

- 224 transformations, 3,200 distinct materials and 6,400 password cases.
- 38,400 AES attempts; 152 paddings, with no coherent text.
- Largest fraction of printable ASCII bytes: 54.43%.
- Seven controls compare each mask with an explicit construction.
- The known phase 3.2 control is decrypted and its SHA256 is checked.

A separate Python implementation reconstructed all transformations and
all materials. Hashlib/PyCryptodome fully reproduced the AES decisions
and the bodies: digest of the sequence
`baa2ef57b6e06e37212be45421ad79f14e3cb44701c199423bdc76e1b320b095`.
It also compared 6,554 scalars derived from hashes or 32-byte materials
against the prize public point and its negation, with no match.

## Reproduction and limit

At the repository root, with a fresh output folder:

```powershell
node solver/title_position_masks.cjs _work/title_mask_reproduction
```

`transforms.json`, `materials.json`, `padding.json`, `summary.json` and
`independent_verification.json` record the results. The independent
verification was run by inline script, without adding a Python file.

The negative covers only that finite family. It does not rule out other
uses of the titles, other transformations or arbitrary offsets. Padding
alone does not authenticate a password. SMALL, COSMIC and TAIL32 remain
without a validated opening.
