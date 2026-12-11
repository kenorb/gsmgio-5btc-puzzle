# Plan execution: X's dependencies and three consequences

11/09/2026. **First round of the [plan](../../docs/historico/notes/NEXT_STAGE_PLAN.md) executed; no validated opening of SMALL, TAIL32 or COSMIC.** The symbol/color controls, the check against the original script, three bounded models, two textual extractions and their AES tests were completed. The FAED/base127 search remained at the saved point, as planned.

## 1. What the sources support

The [table of operations and sources](OPERATIONS_AND_SOURCES.md) relates X's recipe choices to the original messages. The clues support colors, primes, zeroing, the sum list and the reference to the Architect. They do not determine, in the sources consulted, the XOR, the moduli 38/15/9, the triangular arrangement of the weights and the final conversion modulo 26.

The dimensions `91=14×13/2` and `570=38×15` are exact. This makes the matrix forms possible, without proving their choice. The bits of the uncolored cells of the initial matrix are not queried by X's script.

## 2. Map of the dependencies and controls executed

The [complete map](dependencies.json) records, for each of the 114 letters of the three outputs, the DBBI positions, the FAED row, the sum, the key, the XOR and the remainder modulo 26. The input/output position indices are base 1; the `r/c` coordinates of the color objects are base 0.

**5.288 unit mutations** were made, one position at a time to each of the other eight symbols, keeping the remaining inputs and the recipe fixed. The **602.832 analytical output predictions** agreed with the full recomputation.

| Field | Mutations tested | Preserve the three original fragments | Preserve the three complete outputs |
|---|---:|---:|---:|
| DBBI | 728 | 48 | 0 |
| FAED | 4.560 | 3.361 | 3 |

The fragments are `SENDTHE`, `BLUE` and `TOSETHEX`, at their published offsets. The later extension `NET` was not added to the criterion. They occupy, in the union of the three outputs, only rows 10–19 of FAED. Therefore, **420 of the 570 positions of FAED do not influence these fragments**, under this recipe. This is not a statistical estimate: it follows from the per-row dependencies.

**135 swaps of a blue cell for a yellow one** were also examined, preserving the quantities 15/9. Eight swaps keep the three fragments; none keeps the three complete outputs. The output without the mask is invariant under all swaps, as the code predicts.

The modulo 26 also hides differences: there were 44 events of XOR change without letter change in the DBBI controls and 85 in the FAED ones. These numbers count output positions affected by a mutation, not distinct inputs nor solutions.

The [independent verifier](independent_verification.json) ran the functions of X's original script to check **all 5.288 mutations and all 135 swaps**. It found no divergence.

Artifacts: [specification](spec.json), [original state](baseline.json), [parameters and zeroed positions](parameters.json), [unit mutations](unit_mutations.jsonl), [color swaps](color_swaps.json), [counts](summary.json).

## 3. An explicit collision shows the information the sums discard

Another input was constructed, changing **four DBBI positions and 442 FAED ones**, that preserves **both keys, both sum lists, all the XORs and the three complete outputs**.

In FAED, reversing the order of the symbols within each row's groups that have the same spatial eligibility for the mask preserves both sums. In DBBI, a cycle of four non-yellow edges with alternating increments `+1,-1,+1,-1` preserves each vertex's sum. The values remain between 1 and 9. The example and the positions are in [aggregate_collision.json](aggregate_collision.json); the original functions confirmed the collision.

The linear matrix of DBBI's sums has rank 14. Adding the sums of the removed yellow edges, the rank is 22 for 91 variables: rational nullity 69. This does not directly count the discrete solutions in `1..9`; the previous example proves at least one discrete collision. [Rank computation](ranks.json).

**Bounded interpretation:** summing is an operation that loses information, and it may be intentional in a puzzle. The collision does not refute the recipe. It shows why recovering the same fragments or even the complete outputs does not verify the order of all the symbols. An external consequence, such as a correct AES opening, remains necessary.

## 4. Three models tested, without fitting alphabets to the result

The set was saved with `--prepare` before running `--test`. The third letter sequence had already been seen in the audit; no hypothesis was adjusted to improve it.

| Model | Fixed rule | Novelty relative to the recent tests |
|---|---|---|
| H1 | OR the values effectively zeroed in each row of FAED. The allowed values are the weights `1,2,4,8`; the result is a hexadecimal digit | Uses the set of removed values as bits; it is not an alphabet permutation of DBBI's tokens |
| H2 | The columns `2,6,13,14`, in spatial order, receive bits `8,4,2,1`; each effectively zeroed position turns on its bit | Uses the occupancy of the four columns, without searching for alternative orders |
| H3 | Apply simultaneously X's two zeroings: blue sum of FAED XOR yellow key of DBBI | Tests the fourth state, absent from the three published outputs |

H1/H2 were represented with the 38 complete rows or all 14 rows selected by the mask, as hex text or their decoded bytes. The unselected positions are omitted by this extraction hypothesis, not declared irrelevant to the puzzle. H3 was represented as bytes, hex text and lowercase letters by the original modulo 26. There are **11 materials**.

The identity of the fourth state was checked at all 38 positions:

```text
quarto_XOR = XOR_base XOR XOR_azul XOR XOR_amarelo
```

This is an algebraic consequence of the model itself, not an external confirmation. Its complete letter sequence was:

```text
olupuerolqlzosdtdixqyoasaicjfgudfcvzwq
```

It did not provide a readable instruction. The three models remain conditioned to the unauthenticated choices of the original recipe.

## 5. Last words and password assembly

The [textual analysis](FRONTEIRA_TEXTUAL.md) fixes two alternatives, without sweeping suffix sizes: the puzzle's sentence started by `REINSERTING`, immediately before `SELECT`, and the last sentence before Neo heads to the left door in the 27/10/2001 script. The identification of the correct boundary remains open. The script predates the film's final cut. [Primary source consulted](https://www.horrorlair.com/movies/scripts/matrixreloaded.pdf).

Each material was tested alone via SHA256 or in the provisional composition:

```text
SHA256(material + lista_das_14_somas_de_DBBI + últimas_palavras)
```

The list was serialized as concatenated decimal or comma-separated; the order of the components follows the hypothesis suggested by the clues' text. There was no permutation search. The lowercase hexadecimal digest was used as the password.

The **55 distinct passwords** do not coincide with any of the **31.214 indexed passwords** in the six files of the recent campaigns consulted. This does not prove absence of repetition across the whole project history. [Comparison scope](prior_overlap.json).

## 6. Cryptographic result and verification

| Model | Passwords | AES attempts | Valid padding |
|---|---:|---:|---:|
| H1 | 20 | 120 | 1 |
| H2 | 20 | 120 | 0 |
| H3 | 15 | 90 | 0 |
| Total | **55** | **330** | **1** |

The attempts cover the three original blobs, EVP-SHA256 and EVP-MD5. The only plaintext with padding has 37,68% ASCII; it provided no validated text, examined common format or complete zlib/gzip stream. It is not inferred that every correct plaintext must be ASCII.

**7.769 distinct scalars** were checked, including hashes, 32-byte windows in both orders and hex64, without matching the target or its negation. The additional check found no valid WIF.

The independent run regenerated the 11 materials and the 55 passwords using X's original functions, repeated **all 330 AES tests, including the failures**, and compared the complete plaintext and the scalars. PyCryptodome and coincurve agreed with Node. The phase 3.2 positive control passed.

Artifacts: [consequences specification](consequence_spec.json), [rows and nibbles](nibble_rows.json), [fourth state](fourth_rail.json), [pre-images and passwords](consequence_passwords.jsonl), [all AES decisions](consequence_aes.jsonl), [summary](consequence_summary.json), [independent verification](consequence_verification.json).

## 7. Decision after the round

**SalPhaseIon → SMALL remains the main target.** None of the three models provided a new verifiable instruction or opened the blobs. The result eliminates only the declared formulas and serializations; it does not eliminate every interpretation of colors, primes or sums.

New alphabet variations derived only from X's fragments lose priority. The next work should look for a source that determines the projection between colors and sums, especially the context of the unforeseen clue mentioned in reply #6509, or a rule that explains the rest of the outputs and has an independent consequence. The textual boundary is documented as ambiguous, without promoting Hope or the README's line breaks to a solution.

FAED/base127 remains partial at the previous state of 177 candidates. No new evidence in this round selected a mask, therefore its enumeration was not resumed. No process was left running in the background.

## Reproduction

At the repository root, with Node:

```powershell
node solver/recipe_dependency_audit.cjs
node solver/recipe_consequences.cjs --prepare
node solver/recipe_consequences.cjs --test
```

The commands use only local files and recreate the artifacts of these experiments. Code: [audit](../../solver/recipe_dependency_audit.cjs), [consequences and AES](../../solver/recipe_consequences.cjs). The independent results of this execution are preserved separately; the commands above do not repeat the Python verification nor download the script.
