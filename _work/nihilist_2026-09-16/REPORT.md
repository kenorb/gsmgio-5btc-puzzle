# Nihilist: coordinate sums and the repeated-key limit

16/09/2026. **No final password was recovered.** The hypothesis of this round
is that `matrixsumlist` describes the sum of text and key coordinates on a
grid. The Nihilist variant of the ACA performs that operation with a 5×5
grid and a repeated key. That association with the clue is our hypothesis,
not an identification confirmed by the creator.

Two representations of the sums were examined, fully preserving the fields
and their two directions. Both allow any bijection of the nine symbols to
the digits 1..9 and one letter that, by occurrence, may also represent
zero. No choice of alphabet, word or language note was used to reject the
models.

## 1. Sums reduced to two digits

The model published by the [American Cryptogram Association](https://www.cryptogram.org/downloads/aca.info/ciphers/NihilistSubstitution.pdf)
associates letters with coordinates `11..15, 21..25, 31..35, 41..45, 51..55`.
Each ciphertext number is the sum of a text coordinate and a key coordinate,
reduced modulo 100 and written with two digits. For example, 108 becomes
`08`. The grid and the key may be unknown; their numeric structure suffices
for this round's test.

FAED provides 285 pairs. All periods from 1 to 285 were considered, all 9!
digit bijections and all nine zeroable letter choices. DBBI's odd length,
91, prevents it from being by itself a complete stream of pairs in this
model; that does not prevent it from having another function.

| FAED order | Smallest possible period with an unknown map | Possible maps at that period |
|---|---:|---:|
| Original | **277** | 19 |
| Inverted symbols | **275** | 3 |

Therefore, **no repeated key of up to 274 letters works**, even allowing any
grid alphabet and any map of the digits within the declared limits. This
includes, for example, keys of 14 or 38 elements derived directly from the
lists discussed in the puzzle. It does not exclude a short list that
generates a long key through some additional mechanism.

With the literal map `a=1..i=9`, the original order admits no period; the
inverted order admits only 282, 283 and 285 within the examined range. In
those cases, the zeroable letter is necessarily `a`.

### Why the coverage is exact

A sum of two columns from 1 to 5 has a units digit in `0,2,3,4,5,6,7,8,9`,
never 1. All nine letters appear at the units positions of FAED. Hence the
letter mapped to 1 must be the zeroable letter and must equal zero at each
of those positions. This eliminates the other eight zeroable letter choices
for each bijection, without guessing masks.

Moreover, the sum 20 is impossible. The ordered pair of the letters
associated with the values 2 and 1/0 must be absent among the observed
pairs. FAED has 75 of the 81 possible pairs, with four absent pairs of
distinct letters in each direction. This constraint leaves **20,160
bijections per direction**, which still pass the repeated-key test.

For each period position, the program intersects all sets of key coordinates
that allow decrypting the respective pairs. An empty intersection rejects
the model; all non-empty intersections provide a numeric witness. Since the
key may contain any letter of the grid, no further alphabetic constraint is
missing for this feasibility decision.

The searcher also uses a graph constraint over the units to avoid redundant
work. **The verifier does not depend on that reduction:** it walks the
362,880 bijections in each direction, computes the possible values by
subtraction and compares all 285 lists of viable maps with the saved ones.
It reproduced 5,745,600 period decisions per direction after the local
rejection of unviable maps.

22 witnesses of the minimum periods were saved and independently
re-encrypted. They prove that the limit is arithmetically attainable. **They
are constructions to prove feasibility, not decrypted messages.** Choosing
arbitrarily one of the allowed coordinates of a key almost as long as the
text does not recover the intended key.

Controls: the example published by the ACA reproduced and three planted
messages with different digit maps, including the zero choices.

## 2. Decimal sums without reduction: two or three digits

The hypothetical variant that keeps the sums 100..110 with three digits was
tested separately, concatenating all numbers without separators and without
padding zeros. The 81 possible values satisfy:

```text
22 <= soma <= 110
soma % 10 != 1
```

**13,063,680 models** were decided: DBBI and FAED, each in both directions,
all 9! bijections and all nine zeroable letters. The test covers all masks
and segmentations, without even requiring a repeated key. **None of the four
fields/orientations admits a segmentation.**

A prefix automaton solved the grammar. Another program, with a boundary
parser based directly on the inequalities above and enumeration of the
permutations in a different order, confirmed all 13,063,680 decisions. 81
positive controls passed, four negatives in the searcher and 18 positives
in the verifier.

This negative holds even if each character has a different key coordinate.
The impossibility appears before choosing the key or the grid letters.

## Scope and consequence

No new passwords were generated and no AES tests were done in this round:
the numeric witnesses of the first family are not decryptions, and the
second family produces no candidate at all. SMALL, TAIL32 and COSMIC remain
without an authenticated opening.

The results discard the direct hypothesis of a 5×5 Nihilist with a short
key in the representations examined. They do not eliminate 6×6 grids,
multiple zeroable symbols, homophony, a prior transposition, separators
removed by another rule, or a long key generated by an additional process.
A resumption of this cipher needs to justify one of those operations in the
clues.

## Reproduction

At the repository root:

```powershell
node solver/nihilist_constraints.cjs
node solver/verify_nihilist_constraints.cjs
node solver/nihilist_untruncated.cjs
node solver/verify_nihilist_untruncated.cjs
```

Artifacts: [specification](spec.json), [maps per period and witnesses](results.json),
[summary](summary.json), [verification of the periods](verification.json),
[grammar without reduction](untruncated/results.json) and
[verification of that grammar](untruncated/verification.json).

SHA256 of the two-digit results:
`bd977447d76c16dd131f99187f760f009b28f7ab2b2f44c7246553d5e7251e8b`.
SHA256 of the unreduced results:
`cc735e1e82b5831f703c60ee7445fdbe5b712d8fe82862d81ebf85ccde034123`.
