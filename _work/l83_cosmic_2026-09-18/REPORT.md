# The coincidence 83 = L83 = blocks of the COSMIC, tested

**State: no signal.** The numeric correspondence has no detectable backing in the ciphertext, and therefore
**does not serve as a discriminant** between L83 and L84. Alongside, an independent verification of the only structural
fact of the puzzle.

## Why it was worth testing

The `ENDGAME.md` records two numbers side by side without ever linking one to the other:

- the COSMIC has **83 AES blocks** (1328 B);
- one of the two segmentations of `dbbi` has **83 tokens**.

This matters because the declared bottleneck of §6 is exactly **which segmentation is intended**. If the
correspondence were real, L83 would have a field of 83 units to map to and L84 would have no field of 84 — it would be the missing discriminant.

## By-product: the segmentation rebuilt from scratch and validated

I reimplemented the §6 rule (a prime logical position consumes `b` or `be`, the others one symbol, full
consumption of the 91 symbols) without looking at the published result. Exactly **two** segmentations come out:

| | tokens | markers | `b` | `be` | residue | type bits |
|---|---|---|---|---|---|---|
| **L83** | 83 | 23 | 15 | 8 | 60 | `00001000110000100110011` |
| **L84** | 84 | 23 | 16 | 7 | 61 | `00001000110000100110010` |

The L84 residue checks **byte for byte** with the one published in §6, and the bits differ only in the last one —
as the ENDGAME describes ("in L83 the final `e` becomes the 23rd `be` and the last bit becomes 1"). The structural
fact of the puzzle is verified by independent implementation.

**Trap found along the way:** the first version counted 25 markers instead of 23, because it treated
every `b` token as a marker. A marker is defined by the **prime position**, not by the content — and the residue
contains legitimate `b` symbols at non-prime positions. Fixed before any conclusion.

## The test

Only L83 admits the correspondence (83 tokens ↔ 83 blocks). If the author built the COSMIC with that
structure, the 23 blocks at **prime** positions should differ from the other 60.

| statistic | observed difference | two-tailed p |
|---|---|---|
| mean of the bytes | −2.079 | 0.631 |
| variance | +211.94 | 0.485 |
| bits per byte | +0.024 | 0.829 |
| entropy | −0.393 | 0.433 |

**Matched null:** 20,000 random partitions of 23 of the 83 blocks. Smallest p = **0.433**; with Bonferroni
over the four statistics, **1.0**.

## Conclusion

No signal. That was expected — an AES ciphertext is indistinguishable from random by construction —, but the
result is informative in two ways:

1. the coincidence 83 = 83 **falls from "clue" to "number"**: there is no evidence the author built the COSMIC with the L83 structure;
2. therefore it **does not discriminate** L83 from L84, and the §6 bottleneck remains exactly where it was.

Worth recording the test's limit: it would only detect structure in the **ciphertext**. If the markers
say something about the blocks that only makes sense **after** decrypting, no statistical test over the
CT could see it. This is a refutation of observable backing, not of the correspondence itself.
