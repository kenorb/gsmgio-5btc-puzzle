# Telegram of 17/09: prime markers, annotated matrix and rabbit differences

**No final password or prize key was found.** This round used
the new export provided by the user and examined objects that were not
implemented in the local campaigns consulted. It did not resume the permutation
of the 16! keys, the AES block assembly or the historical dictionaries.

**207.444 AES decisions** were made, all reproduced in PyCryptodome.
The 820 outputs with padding were preserved and provided no coherent text,
recognized OpenSSL container or prize key in the declared checks.
Separately, 6.402 decimal key models over FAED were excluded
entirely in the seven-bit repertoire. No process remained running.

## New sources and attribution

The provided directory resolves to
`Telegram Desktop\ChatExport_2026-09-17`.
Its `result.json` contains **1.209 messages**, from 04/09/2026 00:07:20 to
17/09/2026 13:40:30, in the export's timestamps. There is no message from the
creator's identifier `user9815232` in that interval. These are community
discussions, not new instructions confirmed by the creator.

| Source | Use in this round |
| --- | --- |
| #71971, Doober, 15/09/2026 06:55:34, `GSMG IO ATLAS.pdf` | Segmentations of DBBI and selections of the colored events, especially pages 13 and 36–39. |
| #71413, 10/09/2026 11:02:31 | Observation `91 + 104 = 195`, one less than 14². |
| #72118, Boulayo, 17/09/2026 05:16:19 | Photo of the rabbit reference, with catalog identification. |
| #71525, Varholy Viktor, 11/09/2026 14:53:58 | "wife up" claim: segmentation by sums shown in a photograph, without AES opening; not adopted as authenticated text. |

SHA256 hashes of the local inputs:

```text
export: 5196406dafe46a6c37804bd40b894e040ede8f257e07d12497d183c864d40030
atlas:  b21dffa6be14661c0060e9a3d36fe6befd6e1ed9e48e1e971a5342dc9a8c9c14
foto:   5483649c1a9fd5a67f85d6ff963c38077aa7e2225c56f3dd16f6dd8ba0228b87
```

The PDF was extracted page by page and pages 37–38 were rendered and
inspected. Chats, PDF, photos and the full extraction remain local;
they were not copied into files destined for Git. X's `PROGRESS.md`
attachment repeats the 64 tokens/16 types model already examined on 08/09.

## 1. Segmentation by markers at the prime positions

Atlas rule, reproduced without using its private scripts:

1. Number the **logical** positions starting from 1.
2. At a prime position, consume `b` or `be` from the physical text.
3. At the remaining positions, consume a single symbol.
4. Require that the 91 symbols of DBBI be consumed entirely.

There are exactly two segmentations. A recursive search and a count by
dynamic programming agree; both recover nine synthetic controls.

| Logical positions | `b` at the primes | `be` at the primes | Symbols outside the primes |
| --- | --- | --- | --- |
| 83 | 15 | 8 | 60 |
| 84 | 16 | 7 | 61 |

The segmentations differ only in the interpretation of the last `e`: suffix of the
marker at position 83 or independent symbol at position 84. The residues are:

```text
83: difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea
84: difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeeae
```

In 20.000 shufflings with the same letter counts, none admitted
a complete segmentation under this **fixed rule**. This deserves investigation,
but it does not correct the historical selection of hypotheses nor authenticate a password.
The rule and the 16/7 fit were brought by the atlas; they are not discoveries
original to this round.

### Caveat on the supposed unique selection of the figure

Including FEFEFE as a blue event, there are five matches between
the 23 markers and ordered selections of 23 of the 25 events of the figure.
Without FEFEFE, no selection of 23 of the 24 markers matches.
The omitted numbers below are the **1-based** ordinals of the 25 events.

| Segmentation | Omitted events | Distinct bytes represented |
| --- | --- | --- |
| 83 | 22, 24 | **23: bytes 1–22 and 24** |
| 83 | 23, 24 | 22 |
| 83 | 24, 25 | 22 |
| 84 | 22, 25 | **23: bytes 1–23** |
| 84 | 23, 25 | 22 |

Therefore, **"one representative per byte" does not by itself choose the segmentation
84**. It is additionally necessary to require the first 23 bytes, discarding
the 24th. The atlas records the first set of omissions in the table, but does not
attribute the 23 distinct bytes to it when arguing for uniqueness. The extra
requirement remains hypothetical. Both alternatives entered the tests.

### Tested consequences

The six declared views were the residue, the logical symbols, zeroing of the
logical primes, zeroing of the logical non-primes, zeroing of the physical
markers and zeroing of the `e` suffixes. In both directions, the full decimal
conversion with all `g→0/7` choices gave **24 complete models with no seven-bit
output**. An independent enumeration checked 20.484 assignments.

Sums of the factorable rectangles of the new sequences,
lists of the marker positions, coordinates of the five selections and sums
of the reinsertion of the primes into the figure were also generated. The exact forms are in
[spec.json](run1/spec.json) and in the code.

## 2. Keeping the binary label inside the matrix

Instead of removing the 104 symbols that say `matrixsumlist`, this hypothesis
uses the **195 complete symbols**: DBBI followed by the binary label.
It appends a zero at the beginning or the end and fills the 14×14 matrix by
rows, columns or by the known spiral. That makes six fillings.

Selections by the 0/1/blue/yellow/colored cells of the
original figure and sum lists were examined. This inclusion of the label as data is an
exploratory hypothesis motivated by #71413, not a proven instruction.
There was no swap or reordering of the AES ciphertext blocks.

Families 1–2 produced 17.003 materials, 34.006 password cases and
204.036 AES decisions: three original blobs, EVP-SHA256 and EVP-MD5, direct
password or SHA256 hexadecimal. The 808 paddings have at most 56,96% of
printable bytes; none received a solution interpretation.

PyCryptodome reproduced **all** the decisions and the complete bodies.
With coincurve, 786.312 distinct scalars were compared against the prize
public point and its negation, with no match. The scope includes
hashes of the passwords and outputs, 32-byte/hex64 materials and all the windows
of 32 bytes of the outputs with padding, in both orders.
[Summary](run1/summary.json) · [Verification](run1/independent_verification.json).

### The new lists as keys for FAED

539 lists gave 1.067 distinct keys: decimal concatenation or remainders
modulo 10. None coincided with the keys of the historical generator
`baseLists()/keysFromLists()`; this is not an audit of all the corpora.

The two orders of FAED and the three operations `C−K`, `C+K`, `K−C` modulo 10
gave **6.402 complete models**, with all `g→0/7` choices.
None allows exclusively seven-bit bytes after conversion of the
decimal integer. An independent arithmetic implementation checked the
10.088 certificates and the full coverage of each mask space.
No AES candidates emerged.
[Summary](faed_keys/summary.json) · [Verification](faed_keys/independent_verification.json).

## 3. Differences between the rabbit and the reference

The catalog identifies image 541878964 as a work by **paramouse**,
published on 23/12/2016. This confirms the identification of the attachment, but does not
prove that this exact file was used by the puzzle's author.
[Catalog page](https://www.shutterstock.com/image-vector/pixelated-bunny-8-bit-pixel-art-541878964).

A grid of 13×14 subcells was aligned, with origin `(30,32)` and step
15 pixels on the archived copy of the puzzle. In the photo, the measured box is
`x=64, y=69, largura=132, altura=122`. The black/white reading of the reference
remained the same across 27 combinations of threshold and sampling offset.

Of the 182 subcells, **144 have a known white background** in the original
matrix; 38 are covered by black cells and were considered unknown.
There are **seven visible differences**, with zero-based local coordinates:

```text
linha,coluna: referência → puzzle
6,12: 0 → 1    6,13: 0 → 1    7,12: 1 → 0
8,12: 0 → 1    9, 8: 0 → 1    9, 9: 0 → 1    9,12: 1 → 0
```

Therefore, the difference mentioned in the tail exists in the declared comparison,
and there are differences in the visible lower part. This does not demonstrate an
intentional encoding. The JPEG does not allow verifying whether the exact RGB
values of FEFEFE came from the source; that question remains open.

The XOR and the signed difference, their sums, coordinates and binary readings
produced 284 materials, 568 password cases and **3.408 AES decisions**,
with 12 paddings and no identified text/container. PyCryptodome
reproduced all the decisions; 9.226 distinct scalars also did not
match the public point or its negation.
[Summary](rabbit_delta/summary.json) · [Verification](rabbit_delta/independent_verification.json).

## Reproduction and limit of the conclusion

The three scripts use only Node native modules and the public inputs
already versioned. The measured rabbit coordinates are explicit in the
third script; repeating the **visual measurement** requires the local files
identified by the hashes. Choose new destinations:

```powershell
node solver/prime_host_delta.cjs _work/prime_host_repro/run1
node solver/prime_host_faed_keys.cjs _work/prime_host_repro/run1 _work/prime_host_repro/faed_keys
node solver/rabbit_reference_delta.cjs _work/prime_host_repro/rabbit_delta
```

Controls recovered the known phase 3.2, nine synthetic segmentations and
six planted texts in the decimal key models. The independent
verifications of this session used Python/PyCryptodome/coincurve via inline
commands; their results and hashes are preserved, but there is no new
versioned Python verification program in this round.

**The operation that transforms the prime markers into a password remains
unknown.** The negatives cover the explicit representations and transformations,
not all the functions of the residues, the rabbit or
`matrixsumlist`. They do not demonstrate impossibility, lack of external
information or the resolution of SMALL, TAIL32 or COSMIC.
