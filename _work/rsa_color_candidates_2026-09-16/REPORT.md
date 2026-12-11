# Modular blocks: key formats and sample authentication

**No final password or key found.** All processes of this round finished
with exit code 0. The exact format filter and the sample selection have
different scopes, described below.

## Key formats — exact test

Starting from the 9,924 compatible ASCII models of the
[modular blocks campaign](../rsa_color_multibyte_2026-09-16/REPORT.md),
the test looks for four formats, in BE and LE **within each block**:

- 64 hexadecimal digits, accepting letters in both cases;
- `0x` or `0X`, followed by 64 hexadecimal digits;
- 51-character WIF, starting with `5`, using the Base58 alphabet;
- 52-character WIF, starting with `K` or `L`, using Base58.

There are **79,392 decisions, all negative**, covering every path allowed
in each model. It was not necessary to check WIF checksums, because no
sequence even has the required format. Spaces, line breaks and other
prefixes/suffixes are not part of that grammar. A 32-byte binary key also
does not fit into those ASCII paths: the smallest DBBI text is 41 bytes
and the smallest FAED is 363. This does not rule out modular decryption
over arbitrary bytes outside the tested ASCII repertoire.

The producer uses sets of lengths as bitsets. The verifier computes a
byte-by-byte suffix table, without importing the producer. It checked
every decision. The controls include sixteen planted formats and six
small graphs entirely enumerated; WIF controls measure the grammar,
not checksum validity or a real key.

## Fixed sizes — exact test

All paths with uniform blocks of 1, 2 or 3 bytes and one possible shorter
final block were also counted. Only size 2 is compatible:

| Field / modulus | Compatible models | Paths, summed across models |
|---|---:|---:|
| DBBI / 18682 | 8058 | 573784123439575537 |
| FAED / 18682 | 6 | 92324258941903573264691581910131766122509124476827160536521113600000 |

The counts include overlap between models and do not count distinct
texts. Every individual count was checked by reverse dynamic programming.
Compatibility does not establish readability or intent.

## Password samples — limited selection

For each compatible model, the previous BE witness and two optima
determined by explicit criteria were kept:

1. Minimize, in order, control characters, characters outside
   letters/spaces, and size.
2. Minimize, in order, characters outside letters/spaces, size, and
   control characters.

Each criterion was applied with free sizes and, when possible, with
two-byte blocks. Both byte orders were included. The criteria find exact
optima for these counts, but **they are not a language model and do not
enumerate every possible password**.

This produced 35,976 selected paths and **51,335 distinct texts**,
including the previous witnesses. The independent verifier confirmed the
optimal costs, re-encrypted the 1,128,892 selected blocks and
reconstructed all BE/LE outputs. Control characters were not removed,
case was not altered, and words were not extracted to fabricate
candidates.

## Completed cryptographic tests

Each text was tested directly and as its lowercase hexadecimal SHA256:
102,670 distinct passwords, three archived blobs and two EVP_BytesToKey
digests, SHA256 and MD5. The known phase 3.2 password first recovered the
control authenticated text, whose SHA256 is
`b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34`.

- **616,020 AES decisions**, all reproduced with Python/PyCryptodome.
- **2,421 accepted PKCS#7 paddings**, all with bytes checked;
  the largest fraction in the printable/TAB/LF/CR repertoire was 58.23%.
- **2,389,116 scalar records**, all valid and distinct:
  SHA256 of each candidate, SHA256 of each body with padding accepted and
  every 32-byte window of those bodies, always in both byte orders.
- **No matching point** to the prize public key or its
  negative, by secp256k1 multiplication with coincurve/libsecp256k1.

The reference public key had its HASH160 and Base58Check address
recomputed as `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`. There was also
a control with scalar 1. The stream of all scalar records,
independently reconstructed, has SHA256
`750750262f34b8fd5357b476f8e7fe8865d58e0735daa0a37121c56cedbad8b7`.

The padding acceptance rate is compatible with chance. Padding does not
authenticate a password; there was no verifiable final result. The test of
the 51,335 samples does not rule out all the other paths of the modular
family.

## Records and reproduction

- [Specification and controls](spec.json), [summary](summary.json).
- [Decisions per model](models.jsonl), [selected paths](selected.jsonl),
  [distinct candidates](candidates.jsonl).
- [Independent verification of formats, counts and paths](verification.json).
- [AES summary](oracle_summary.json), [independent AES check](oracle_independent.json).
- [secp256k1 comparisons](scalar_verification.json).
- [Selector](../../solver/rsa_color_candidates.cjs),
  [verifier](../../solver/verify_rsa_color_candidates.cjs) and
  [AES tests](../../solver/rsa_color_oracles.cjs).

To check the already recorded models and paths:
`node solver/verify_rsa_color_candidates.cjs`.
The producers refuse to overwrite their outputs. No run of this
round is still active.
