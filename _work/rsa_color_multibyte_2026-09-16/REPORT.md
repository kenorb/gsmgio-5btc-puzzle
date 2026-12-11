# Color primes: modular blocks with multiple bytes

**The text filter has compatible paths; this is not a decryption.**
Search and full verification finished with exit code 0. No password is
established by passing that filter.

## What was tested

The previous RGB prime-factor domain was extended with `p=47,q=23`, the
primes at positions 15 and 9, corresponding to the counts of the two
colors. This additional pair provides `n=1081`, `λ=506` and 220
invertible classes.

Each ciphertext number `c` becomes `m=c^d mod n`, converted into its
minimal bytes. Every byte must belong to TAB/LF/CR/ASCII 32–126. The
splitting into blocks and the size of each block are free. This includes
uniform blocks of one, two or three bytes, with one possible shorter
final block. No selected modulus accommodates four bytes whose first
byte belongs to the repertoire.

Reversing the byte order within each block does not change the
possibility of belonging to that repertoire; the original witnesses were
saved in big-endian. The domain of zeroable letters, senses and decimal
formats is the [same as the previous search](../rsa_color_blocks_2026-09-16/REPORT.md).
All invertible exponents were examined, not only 3, 17 or 65537.

## Full filter results

There are **26,473 modulus/exponent pairs and 9,742,064 models**.

| Modulus | Models with an ASCII path | With printable-only path | Letters/spaces only |
|---:|---:|---:|---:|
| 362, 6, 543, 74, 6697 and 1081 | 0 | 0 | 0 |
| 18682 = 9341·2 | 9914 | 4068 | 0 |
| 1690721 = 9341·181 | 10 | 0 | 0 |
| Total | 9924 | 4068 | 0 |

The ten compatibilities of `n=1690721` belong to **DBBI with `d=1`**,
the identity transformation. No non-identity class of the selected
modules with two odd primes has a complete ASCII path.
FAED has no path at all in the selected odd moduli.

The remaining models use the factor 2, outside the RSA modulus definition
of the [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html). They remain
mathematically valid modular transformations and were not discarded
for that reason.

| Field | Compatible models | Printable models | Smallest/largest possible text |
|---|---:|---:|---:|
| DBBI | 9913 | 4068 | 41–156 bytes |
| FAED | 11 | 0 | 363–875 bytes |

All eleven FAED models use `n=18682`. There are shared parameters
compatible with both fields. Therefore the whole family with the factor 2
cannot be rejected. Some models have enormous numbers of paths;
the count includes segmentations and zero choices, and not necessarily
distinct texts.

## Independent verification

The producer passed twelve planted controls with blocks of 1/2/3 bytes,
two decimal formats and two sets of zeroable letters.

Another program reconstructed the decimal segments in the reverse sense,
computed the powers with BigInt and checked all 9,742,064 decisions. In
the positive cases, it also checked the three path counts and the extreme
lengths. All 9,924 witnesses were re-encrypted, finding a segmentation
that reproduces exactly the symbols and zero choices.

- [Specification](spec.json) and [summary](summary.json).
- [Full verification](verification.json).
- [Searcher](../../solver/rsa_color_multibyte.cjs) and
  [verifier](../../solver/verify_rsa_color_multibyte.cjs).
- [Key formats, fixed sizes and selected candidates](../rsa_color_candidates_2026-09-16/REPORT.md).

The hash of the compatible-models record is
`9ba1e7f8bd3b01b81ee01923447e28f0530ea99c3d943798ff6e5a353aae6f2d`.
To check: `node solver/verify_rsa_color_multibyte.cjs`.

The conclusions depend on the selected moduli, the fixed numeric alphabet
and the conversion into minimal bytes. They do not cover other moduli,
binary text, padding NULs, another digit mapping, letter indices instead
of ASCII, or transformations before the observed field.
