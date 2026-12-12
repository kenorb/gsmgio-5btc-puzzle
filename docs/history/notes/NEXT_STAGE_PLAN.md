# Next-stage plan — SalPhaseIon → SMALL

**Objective:** deduce a password from the clues and obtain a verifiable opening of SMALL. TAIL32 and COSMIC will be checked with the same candidates. The priority is comparative; there are no data to estimate a success percentage.

**Current state:** the audit of X's dependencies and the follow-up
investigation of the #6509 context have both been executed. The first produced
no AES opening; the second ruled out explicit sum and factor models. The
intended operation of `matrixsumlist` remains unidentified. There is no new
justification for expanding password dictionaries or resuming FAED/base127.

The follow-up investigation of compressed data has also been implemented and
executed. The full models were negative; larger compression dictionaries
received only partial probing. See the
[compression report](../../../_work/compressed_payload_2026-09-11/REPORT.md).

**State after execution:** the first round below has been completed. The controls,
the three hypotheses and the AES tests are in the [execution report](../../../_work/recipe_audit_2026-09-11/REPORT.md).
No blob was opened in a validated way; password identification remains pending.

## Base already available

- [Priorities analysis](PRIORITIES_ANALYSIS.md) and the [full ENDGAME review](../../../_work/endgame_review_2026-09-11/LEITURA_ENDGAME.md).
- X's original script (local file: `_work/endgame_review_2026-09-11/original_dbbi_sum_faed.py`): three results reproduced; the reading `SEND THE BLUE TO SET HEX` remains community interpretation.
- [Tests of the blue alphabets and compositions](../../../_work/blue_hex_2026-09-11/REPORT.md): 5,346 passwords, no validated opening.
- [Common map, ASCII 127 and prime bases](../../../_work/shared_numeric_2026-09-11/REPORT.md): authorship of the phrase recovered. The FAED/base127 search was [completed on 09/16](../../../_work/radix127_completion_2026-09-16/REPORT.md): exactly 188 candidates and 1,504 passwords in the declared forms, with no validated opening. The earlier state of 177 candidates was partial and was preserved as history.
- The two shuffling controls of X's recipe already exist in blue_net_attack.json (local file: `_work/blue_net_attack.json`), with 20,000 samples each. They condition the recipe and the fragments already chosen; they do not measure the probability that the interpretation is the solution.

## Work sequence

| Order | Work | Deliverable | Condition to advance |
|---|---|---|---|
| 1 | Relate each operation of X's recipe to its sources | Table of operation, parameter, source and degree of support | Distinguish mathematical identity, creator instruction and solver choice |
| 2 | Map dependencies and lost information | Map position → sum → XOR → letter, with local controls | Identify a verifiable consequence outside the selected fragments |
| 3 | Formulate up to three models for the missing link | Complete formulas, prediction and difference from the old tests | No parameter chosen merely because it improves a word or padding |
| 4 | Fix the extraction of `lastwordsbeforearchichoice` | Original text, extraction boundary and explicit normalization | Each alternative must come from an identified reference |
| 5 | Test the derived passwords and validate fully | Pre-images, hashes, complete plaintexts and independent comparison | Verifiable content, downstream consequence or match with the target |
| 6 | Update the priority according to the result | Report with eliminated hypotheses, survivors and the next test | Do not prolong a search merely because it is incomplete |

### 1. Determine what supports the recipe

Reuse the original data already checked, preserving their hashes. Examine specifically:

- `91 = 14×13/2`: justifies the possibility of distributing DBBI over the 14-element pairs, but does not prove that interpretation.
- `570 = 38×15`: justifies the possible dimension of FAED; the orientation and the choice of 15 still need explaining.
- The sums of the weights, the XOR, the repetition of the 14-value key and the modulo 26: identify which steps are X's inferences and which have an independent clue.
- The reduction of the colored positions by the moduli 38, 15 and 9: record the reason for each modulus and for the count starting at 1.
- X's script uses the positions of the colors; the bits of uncolored cells do not enter those formulas. Determine whether the role of `matrixsumlist` in that interpretation is sufficiently explained.

Use the context already recovered from messages #1710, #6508–#6509, #8000, #8330 and #8446/#8483. ASCII 127 (#32613) is a confirmed source, but it will not be converted automatically into a removal command or a numeric base.

**Deliverable:** a short table of justified decisions and decisions still open. Do not repeat the full Telegram collection or the complete ENDGAME reading.

### 2. Test the recipe's consequences, beyond the words already found

Build the exact map of the 38 characters of each result, preserving the numbers before the modulo 26. Locate the original fragments at their published offsets, without realigning them to look like a continuous phrase.

Run bounded local controls:

1. Change one position at a time of DBBI and FAED to each of the other eight symbols of `a..i`: **5,288 single changes**, keeping the recipe fixed.
2. Record which outputs change, which do not change and which differences are erased by the modulo 26.
3. As a color control, examine the **135 swaps of a blue cell for a yellow one**, keeping the 15 blues and 9 yellows. Do not select a swap as the solution merely because it produces better words.
4. Compare the analytical dependency map with the observed changes.

These controls measure dependency and information loss, not authenticity. The sought consequence is a rule that explains data not yet used to choose the fragments, such as the remainder of the outputs or a password composition determined by the sources.

**Decision criterion:** if the result merely reproduces the words already known without an independent consequence, downgrade the exploration of alphabets derived from that reading. Do not repeat the global shuffling controls already completed.

### 3. Turn the gap into a falsifiable hypothesis

Choose at most three models for the first round, after steps 1 and 2. Each model must declare:

- The role of DBBI and of FAED: key, list, message or parameters; do not require both to be the same kind of object.
- How colors, primes, zeroing and `matrixsumlist` enter, when used.
- Which positions influence the result and why any positions are ignored.
- The complete algorithm and a testable prediction before examining the output.
- The concrete difference from the families already negative in the ENDGAME and in the recent reports.

Do not resume the same bijective hexadecimal map for both fields: in the `b/g` reading, DBBI has 16 types and FAED has 25. Other maps remain possible, but they need their own motivation. Also do not repeat the 24 orders of the weights `8,2,1,4` nor the blue alphabets already tested.

**Decision criterion:** a contradiction eliminates only the model formulated. If no new model has justifiable parameters, return to the context of the still-ambiguous clues; do not replace the gap with a larger password dictionary.

### 4. Resolve the textual reference that enters the password

Compare `lastwordsbeforearchichoice` with the original sequence of phase 3.2 and the identifiable passage of the Architect scene. First check the local materials; if the text of the cultural reference is missing, look for a primary source.

Record exactly where the choice occurs and which passage ends immediately before it. The extent of the passage and its normalization need justification; avoid sweeping suffixes of arbitrary sizes.

The 14 line breaks of the README are editorial and do not serve as authenticated boundaries. Page 39 of Cosmic Duality is likewise not a creator-endorsed selection. The yin-yang cover, in turn, has support in the recovered attachment.

**Deliverable:** one preferred textual extraction and, only if the source is ambiguous, explicitly documented alternatives. Compare the chosen forms against the history to avoid repeating candidates.

### 5. Submit only complete derivations to the verifiers

Use first the pattern proven in the earlier phases: parts derived from the clues → specified concatenation → SHA256 in hexadecimal → AES-256-CBC password. Direct forms or raw bytes enter only when the hypothesis justifies them.

- SMALL is the main target; also test TAIL32 and COSMIC with the same candidates.
- Prioritize EVP-SHA256 and check EVP-MD5; the digest of the still-closed blobs is not demonstrated.
- Reuse phase 3.2 as the positive control and preserve the complete plaintext.
- Record the provenance of each candidate, not just the hash.
- A coherent instruction requires independent reproduction and a verifiable consequence. Padding, ASCII, isolated words or a BIP39 checksum alone are not enough.
- Should a candidate private key appear, verify locally the expected public key/address. Do not perform transactions.

## Place of the FAED/base127 search

**Update of 09/16/2026: completed.** The enumeration and its independent proof
found exactly 188 ASCII outputs in the declared model. The earlier 177 were
recovered and the eleven additional ones were verified. There are no pending
masks and no process to resume in that hypothesis.

The 1,504 passwords in the declared forms, over the 188 candidates,
produced no validated opening. The ASCII property does not distinguish those
outputs as intentional messages. A new front would need to change one
premise explicitly and justify that change with evidence; extending the
duration of the same test generates no additional work.

The mentions below of the partial search describe the historical state of the
09/11 rounds and do not supersede this update.

## Expected outcome of the first round

One of three concrete deliverables:

1. A reproducible opening of SMALL, with verifiable content and a next step extracted from it.
2. A new transformation, fully specified by the sources and with an independent consequence, ready for further validation.
3. The elimination of defined models and a grounded update of the priority, with the remaining gap clearly identified.

The plan does not promise to solve the puzzle in one round. It requires that each round produce evidence that changes the next decision.

## Outcome of the first round

- Steps 1–2: operations tied to the sources; 5,288 single changes and 135
  color swaps checked with the original script. The fragments do not depend
  on 420 positions of FAED. An explicit collision changes four positions of
  DBBI and 442 of FAED without changing any sum or output.
- Step 3: three bounded models were tested: OR of the zeroed values,
  bits of the four columns, and applying both zeroings simultaneously.
- Step 4: two textual boundaries documented; the 10/27/2001 script confirms
  that Hope comes after Neo's movement toward the door.
  The boundary intended by the puzzle remains ambiguous.
- Step 5: 55 passwords, 330 AES attempts, one valid padding, no validated
  opening. Independent regeneration of the candidates and of the results completed.
- Step 6: SMALL remains the target; new variations of X's alphabets lose
  priority without an independent consequence. The partial search in base 127
  was not resumed, per the plan's criterion.

The next point of investigation is the source that determines the operation of
`matrixsumlist`, including the context of answer #6509 about an unanticipated
clue. The limits demonstrated in this round must prevent repeating the same
models with arbitrarily chosen orders.

## Executed continuation: the unanticipated clue and sums

The context of #6509 admits at least two earlier references: the mention
of primes on 03/01/2021 and `Infrared` on 03/05/2021. The answer does not select
one of them. The values 2, 3, 5, 7 and the XOR/sum suggestions came from
participants, not from a corresponding instruction of the creator.

114 sum-model searches and 176 multiplication-or-division-by-primes-up-to-196
searches were completed, plus five bounds on joint operations between DBBI and
FAED. No complete match. The models of 14 direct sums were excluded for all
integers by repetition and length bounds. The remaining exclusions have their
scopes stated explicitly in the
[report](../../../_work/matrix_hint_2026-09-11/REPORT.md).

The continuation must justify a transformation of the sums or another role
for the complete fields. Repeating the same concatenations with larger primes
does not circumvent the proven contradictions. The selection of that
transformation is the current gap, with no new authenticated formula in this round.

## Executed continuation: compressed data

The plan of interpreting the fields as binary data was implemented in
`solver/compressed_payload_constraints.cjs`, with an independent verifier in
`solver/verify_compressed_payload.cjs`.

- Six families of headers in DBBI/FAED were excluded in the minimal decimal
  representation, covering all `g→0/7` masks.
- DEFLATE without a dictionary was excluded in both fields. FAED was excluded
  also with any dictionary of up to 38 bytes, the size of the binary DBBI.
- Recovery, truncation, excess-byte, checksum and bound controls passed. The
  independent check confirmed the coverage.
- Dictionaries of 91 and 32,768 bytes received 256-node probes each;
  they remain partial and do not constitute eliminated models.

No valid compressed output was recovered, so the conditional step of deriving
and testing new passwords was not triggered. The
[report](../../../_work/compressed_payload_2026-09-11/REPORT.md) records the
formats not covered and the pending boundary. Do not resume the partial
searches merely because they exist; the dictionary or the additional
transformation must be justified with an independent clue.
