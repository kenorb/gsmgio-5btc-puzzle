# Operations of X's recipe and their sources

Audit of 11/09/2026. The [original script](../endgame_review_2026-09-11/original_dbbi_sum_faed.py), X message #63518, 22/05/2026, was reproduced previously. Its authorship is community. The messages cited below are in [primary_clues.json](../review_2026-09-11/primary_clues.json).

| Operation / parameter | Available evidence | What remains inferred |
|---|---|---|
| Return to the initial matrix and use colors | Creator #1710, 14/01/2020: relates numbers to yellow/blue and says to go back to the first piece | Does not specify RGB, coordinates, linear indices or the numerical operation |
| Use primes and zero out characters | Creator #8000, 26/12/2021; #8330, 09/01/2023 | Does not identify positions, symbols or the step of the zeroing |
| Relate colors, primes, `matrixsumlist` and last words | Binary stream #8446, 23/02/2023, decoding #8448 and endorsement #8483 | The text orders the terms but does not define a concatenation formula |
| Investigate `matrixsumlist` in the earlier clues | #6509 answers question #6508 about that term directly | The reply says there was an unforeseen clue; it does not name a sum or matrix |
| `a=1..i=9` | The encoding of other segments of the same page was reproduced this way | Reusing the map on DBBI/FAED is still a hypothesis, albeit motivated |
| Symmetric 14×14 matrix, zero diagonal, DBBI in the upper triangle | `len(DBBI)=91=14×13/2`; the initial image measures 14×14 cells | The choice of triangle, symmetry and order of the weights come from X's recipe |
| Key of 14 sums of the incident weights | A possible literal meaning of `matrixsumlist` | No primary source consulted says to sum DBBI's weights this way |
| FAED in 38 rows of 15 symbols | `570=38×15`; there are 15 blue cells | Compatible dimension, but the orientation and the use of 15 are not defined by the creator |
| Linear count by rows starting at 1 | Allows reproducing the positions used in the script | Other countings exist; the choice here is fixed by the script, not by a proven general rule |
| Blue positions reduced modulo 38 | They produce 14 distinct rows of FAED | The modulus and the use of these rows as a mask are X's choices |
| Yellow positions reduced modulo 15 | They produce four columns: `2,6,13,14` | The modulus and the projection between the two matrices are X's choices |
| Primes among the blue indices and reduction modulo 9 | `17,47,163,193 → 8,2,1,4` by X's reduction | Exact arithmetic, without proof that these are the intended primes and reduction |
| Zero FAED when row, column and value pass the three conditions | Zeroes 26 positions in the original | The crossing of the conditions does not appear as an explicit instruction in the sources consulted |
| Zero DBBI's edges at the yellow coordinates | Removes nine weights from the symmetric matrix | Interpreting colored coordinates as vertex pairs is another choice of the recipe |
| XOR between the FAED sum and the key repeated every 14 rows | Reproduces the three published outputs | No specific primary instruction for the XOR or the key repetition was found |
| Remainder modulo 26, then `A=0` | Produces the fragments `SENDTHE`, `BLUE`, `TOSETHEX` | The alphabet and the modulus are part of the community procedure; the fragments do not validate the rest |
| Ignore the bits of the uncolored cells | The script only queries the `b/y` positions of the initial matrix | This describes the code; it does not prove that these bits are irrelevant to the full puzzle |
| ASCII 127 | Creator #32613, 29/11/2024, retrieved with reply and context | Does not specify removal, the `g→0/7` mask or a numeric base; see the [previous investigation](../shared_numeric_2026-09-11/REPORT.md) |

The dimensional identities and the three fragments justify investigating the recipe, but they do not eliminate its free choices. The audit does not provide a probability of intent. The old shuffling controls condition the algorithm and the already selected words; they do not correct the whole hypothesis selection made before publication.

After this round's controls and tests, none of these choices gained an independent cryptographic validation. The decision is to keep the recipe as a hypothesis, lower the priority of new variations of its alphabets and look for a source that determines the still missing operation.
