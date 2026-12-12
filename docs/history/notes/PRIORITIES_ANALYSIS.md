# Investigation priority — 2026-09-11

> **The 2026-09-15 audit: the historical classifier is contaminated by the
> ciphers themselves.** The `solver/scorer.py` filter admits 65 messages with
> DBBI and 25 with FAED; rebuilding the training reproduced the cache in
> full. Notes from that model are not independent evidence of natural
> language. A profile of general English quadgrams, without the puzzle's
> corpus, is at `general_english/scorer.json` (local file:
> `_work/ambiguous_checkerboard_2026-09-15/general_english/scorer.json`).
> Keep the old cache for reproduction and use the independent profile for
> new classifications. [The audit and its limits](../../../_work/ambiguous_checkerboard_2026-09-15/REPORT.md).

**The choice: advance SalPhaseIon until the SMALL blob opens authentically.**
Within that step, prioritize the operational meaning of
`yellowblueprimes / matrixsumlist` and the role of `dbbi`. This is a
comparative preference based on the hints; there is no basis for assigning a
success percentage. The exact algorithm remains unknown.

The review covered the README, the ENDGAME history, the briefings, the
Claude/GPT collaboration, the solver's sources and verifiers, the Telegram
summaries and original messages, and an inventory of the **183 Python
scripts**, without running them. The validation mechanisms and
representative experiments of the main families were inspected. It was not a
line-by-line audit of every script, nor a repetition of every old campaign.

## The finding that changes how the hints read

**The attachment the creator praised is the COVER of Cosmic Duality, with a
yin-yang. It is not page 39 nor the French poem.**

- On 2022-12-10, message **#8310**, from semaj, posted
  `image_2022-12-11_07-09-14.png`: 146,396 bytes, 377×499 pixels.
- On 2022-12-11, **#8311**, the creator replied directly to that attachment:
  ".... That is very specific". In **#8315**, he reinforced the specificity.
- The image resurfaces forwarded by barrystyle in **#48646**, from
  2025-09-02. The file was located in the Downloads export and inspected
  visually. Name, size and dimensions match the original's metadata. There is
  no hash of the 2022 original in the export for a cryptographic comparison.
- The original message **#8328**, from 2023-01-09, says only that barrystyle
  had already provided a specific hint. The addendum
  "(Cosmic Duality Book Page - Life and Death)" appears in the compilation by
  **Diego Schmidt, #43344, from 2025-06-13**, not in that original creator
  statement.

Recovered copy: the cover (local file:
`_work/review_2026-09-11/creator_endorsed_cosmic_cover.png`).
SHA256: `3a9b0a6ecacef83e1ef9f688303105570b3dcae95fd82be75f1fcbd2f5fddd04`.

Consequence: **Cosmic Duality ↔ yin-yang has direct support in the
attachment**. The selection of page 39, of its last words, or of a mirror
operation remains a later interpretation. This does not demonstrate that the
whole book is irrelevant, nor that the word `yinyang` is the password.

## The hints, with what they actually allow concluding

The IDs below refer to `result.json`, except the July 2026 messages, verified
in the supplementary export. Excerpts and reply relations are in
primary_clues.json (local file: `_work/review_2026-09-11/primary_clues.json`).

| Evidence | Strength and operational consequence |
|---|---|
| **The SalPhaseIon page:** `matrixsumlist`, `lastwordsbeforearchichoice`, `thispassword`, `shabef …`, `ans too` | Primary decoded text. Indicates operations and references to resolve. Does not prove all these words are literal password ingredients. |
| **2020-01-14, #1710:** colors with numbers and the return to the first piece | A strong link to the initial matrix and the colors. Does not specify count, RGB, hex sum or factorization. |
| **2021-03-14, #6508–#6509:** a hint request about `matrixsumlist`; the creator answers that he already gave an unforeseen hint | Ties that excerpt directly to the hints history. Primes are a plausible reference from the March context; the answer names no operation. |
| **2021-12-26, #8000:** another door, primes required and characters to zero | Strong. The statement contains no "prime positions", does not identify the characters, and does not say that zeroing necessarily means swapping `g` for `0`. |
| **2023-01-09, #8330:** at least one prime matters | Reinforces primes' relevance. Does not pick 101, 163, an ISBN or an index. |
| **2023-02-23, #8446; endorsement #8483:** the binary message | Reversing the whole 1,288-bit flow yields
  `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyang…`. The textual order is objective;
  reading it as sequential steps is a strong hypothesis, not a formal definition of the algorithm. |
| **2023-08-06, #9599; 2025-04-28, #39224 and #39237:** upon reaching yin-yang the solution would be quick; it is the next phase | The best indication of the advance point. #39237 answers a question about finding yin-yang after the AES, but does not identify which of the three blobs. |
| **2024-01-26, #20223:** a normal Bitcoin private key | Defines the final objective. Does not exclude BIP39 as an intermediate, and does not require the plaintext to be a raw binary key. |
| **2026-03-03, #60304, #60309–#60312:** Looking Forward / "in front of your eyes" / Bingo | The book is a plausible contextual interpretation. The creator does not answer the question naming it directly. No page, passage or book cipher is indicated. |
| **2026-07-12, #66573–#66574:** close friends would have a better chance; "that is a hint" | Suggests references familiar to the author may matter. Does not demonstrate a need for private information or laptop access. |
| **2026-05-28, #63957:** the puzzle remains valid despite the sites being down | Disfavors declaring the problem blocked by a vanished service. Does not prove all inputs are already in this repository. |
| **2023-08-29, #12653:** confirms the messages cited on the blockchain are not his | Downgrades that thread. There is no need to investigate other solvers' wallets to decipher the local material. |

## Why SMALL first

1. It sits in the same stretch as the partially understood SalPhaseIon
   instructions. It is the target with the most direct local association to
   those hints.
2. The `ans too` phrase after SMALL makes it plausible that its answer feeds
   COSMIC. That link still needs demonstrating by decipherment.
3. A correct opening would give a foothold far stronger than an isolated
   fragment of a classical decoder.
4. The creator describes yin-yang as a stage to reach, even though the
   symbol's image and the Cosmic Duality title are already public. Hence
   merely recognizing the symbol does not equal reaching the promised stage.

`dbbi` deserves attention within this front because its distribution is more
uneven and it sits immediately before `matrixsumlist`. That allows
investigating its structure and function without assuming it is a Bifid key.
Its 91 symbols give little text for statistical analysis: being shorter does
not make it automatically easier. `faed` must stay in the model, since both
may depend on the same rule.

Under AES-CBC/PKCS#7, the confirmed ciphertext lengths impose:

| Target | Ciphertext | Possible plaintext | Priority |
|---|---:|---:|---|
| SMALL | 80 B | 64–79 B | The first validation point |
| TAIL32, at the end of phase 3.2 | 80 B | 64–79 B | The second target; test the same candidates, without presuming a SMALL dependency |
| COSMIC | 1,328 B | 1,312–1,327 B | Test as well; the set reading favors a later stage, without proving it |

These sizes reveal no content. For example, 64 hex characters fit the short
blobs; a single 51/52-character WIF would not have 80-byte ciphertext in this
format. Labels and other contents can change that count.

## What loses priority

**The 35 blocks and the community chain.** They start from results without
independent authentication. In particular, the inner `Salted__` is produced
by the XOR-mask choice itself (`cc[158:166] XOR Salted__`), not discovered as
an unexpected header. Reproducing that header or the later hashes does not
confirm the chain.

**BTCSEED as a confirmed header.** I ran a fresh control: keeping only eight
symbols of `faed` and changing the other **562**, the canonical Bifid kept
producing `BTCSEED` in **1,000/1,000 cases**. This demonstrates the fragment
does not validate the body. It does not, by itself, demonstrate the original
fragment was accidental. Without an independent consequence, it is not the
best anchor for choosing new ciphers.

**"dbbi is a disguised SHA256".** The tokenization with `b/g` prefixes really
gives 64 tokens and 16 symbols. But that is a hash-compatible form, not an
identification. A further frequency audit, with 200,000 simulations of 64
uniform nibbles, gave a 7.62% tail for the observed statistic (4.26%
conditioning on all 16 symbols appearing). It neither confirms nor eliminates
the model. The earlier searches eliminate the tested preimages; not all
possible preimages. Keep as a secondary hypothesis, without expanding
dictionaries until a hint for the input or the symbol map appears.

**The `g→0/7` masks and generic sweeps.** The previous session's test already
excludes the decimal→ASCII conversion in the specified readings. It does not
exclude the zeroing hint in other senses. New attempts must explain a hint
not yet explained, not just add combinations to a search.

## The chosen next investigation

**Resolve the link between colors/primes and `matrixsumlist`, using `dbbi`
as the first analysis object and SMALL as the first final test.**

The available fixed data are the 101-one matrix, its two sum lists, the
original colors and the page's verbatim chains. The recount confirmed:

- Rows: `[6,10,8,7,6,6,5,4,9,9,7,8,7,9]`.
- Columns: `[8,10,8,10,8,7,3,6,7,5,9,6,6,8]`.
- The 24 colored cells mark exactly the last bit of each URL byte.
- The colors' hex sums are 47 and 54, whose sum is 101. The equality is real;
  its intent and usefulness as an operation are not yet demonstrated.

The word `list` recommends preserving the lists, not immediately reducing
everything to the total 101. But direct readings of those lists were already
tested. To resume this front, a rule must be formulated that **explicitly**
connects colors, primes and the list, stating each parameter's origin and the
difference from the existing experiments. Another arbitrary mask does not
resolve that.

`lastwordsbeforearchichoice` must work as an additional textual constraint,
checked against the Architect scene and the already-decrypted texts. The
phrase does not say "the last words of page 39's poem". The SHA256→AES grammar
of the earlier phases serves as the first test of the obtained answer, on the
three blobs. Prioritize EVP-SHA256; keep MD5 as a secondary control, since the
unknown blobs have no proven KDF.

The advance criterion is recovering a coherent instruction or a verifiable
structure that allows proceeding. Padding, loose words and isolated BIP39
checksums do not suffice. A candidate key only solves the prize if it
produces the expected address. The absence of ASCII also does not
automatically eliminate a binary output with another verifiable structure.

This review's artifacts in `_work/review_2026-09-11/` (local directory:
`_work/review_2026-09-11/`): the script inventory, the primary messages, the
cover's provenance, the structural controls and the hash-hypothesis audit.
**No final password was found.**

## Investigation executed on 2026-09-11

The chosen line was executed in
[`prime_geometry_constraints.cjs`](../../../solver/prime_geometry_constraints.cjs).
The 24 primes up to 91 and the `dbbi` digits they index were placed back into
the 24 colored coordinates and summed by row/column. The 80 matrices produced
320 lists and 45,064 distinct passwords, tested on the three blobs with
EVP-SHA256 and MD5: **no validated opening**. The independent check examined
the 1,078 padded outputs and 525,982 binary key windows, without hitting the
prize.

A structure constraint also excluded `dbbi` as a sum or distance between 14
scalar values in the eight triangular readings examined, even allowing any
ordering of the values and a bijective renaming of the symbols.

**A further correction:** the 14 last line-words before `SELECT` depend on
the README's layout. The original recovered block is 1,539 bytes without
internal spaces or breaks; Beaufort reproduces the speech's 1,539 letters,
not its 14 editorial divisions. That alignment must not be treated as an
authenticated hint. Details, controls and limits in the
[execution report](../../../_work/prime_geometry_2026-09-11/REPORT.md).

## The ENDGAME read in full

The later review covered ENDGAME's 2,923 lines and reconciled its historical
conclusions. X's original script, previously given as missing, was recovered
and compared with the reconstruction: same data and same three outputs. That
closes the source gap, without producing a new password. The test of `dbbi`
as pair sums does not refute X's inverse recipe, which uses `dbbi` as weights.
The SalPhaseIon/SMALL priority stands, with the limits and corrections in the
[full-read record](../../../_work/endgame_review_2026-09-11/LEITURA_ENDGAME.md).

## The continuation of X's original recipe

Four further families were executed: an alphabet from the blue digits; an
alphabet from the `8,2,1,4` binary weights obtained from the blue primes;
the numeric values before X's modulo 26; and the concatenation of the new
candidates with matrix, `faed` and last words. **5,346 passwords, 32,076 AES
attempts on the three blobs, no validated opening.**

The link `17,47,163,193 → 8,2,1,4 → 16 hex values` is arithmetically exact,
but its application to the `b/g` tokens was not authenticated. The
SalPhaseIon/SMALL priority stands. The [continuation's
report](../../../_work/blue_hex_2026-09-11/REPORT.md) preserves the formulas,
the preimages and the limits, avoiding repeating those searches.

## ASCII 127: source recovered and models bounded

The phrase "I think I'll be going for ASCII 127 myself. But not overly
dramatic." is Jrk Bgrt's, #32613, on 2024-11-29, in the local export. It
answers ArchOptic's question about which character to imagine. X tied the
statement to DEL in #32615; that interpretation already appeared in his
#25419, from 2024-05-06. **The statement's authorship is confirmed; the
removal, zeroing or base-conversion algorithm remains hypothetical.**

The 55 prime bases up to 257 were tested for the original decimal integer,
with each `g` independently 0/7 and the resulting digits read as direct ASCII
(32–126, TAB, LF, CR). DBBI admits no output in that set in any of them; FAED
was excluded in 54 bases. **FAED/base127 remains incomplete**, with 177
candidates found. The 1,416 passwords derived from those candidates went
through 8,496 AES tests on the three blobs: no validated opening.

The `b/g` reading also admits **no single bijective hex map** for both
fields: DBBI has 16 types, FAED has 25. That constrains the shared-map
hypothesis, without refuting different functions or maps. The priority
remains SalPhaseIon → SMALL. The next link must explain how the hints select
the transformation and use the full fields; expanding password lists by
itself does not close that gap.
[Sources, full results and the resume point](../../../_work/shared_numeric_2026-09-11/REPORT.md).

## The executed plan: X's dependencies and bounded consequences

The [plan's](NEXT_STAGE_PLAN.md) first round was completed. The 5,288 symbol
controls and the 135 color swaps checked out against the original program.
The published fragments do not depend on 420 FAED positions; a constructed
collision changes four DBBI positions and 442 FAED positions without changing
the sums or the three outputs. That demonstrates the recipe's information
loss, without refuting the sums' intentional use in the puzzle.

Three specific consequences — the OR of the zeroed values, the four columns'
bits, and the combination of the two zeroings — produced 55 passwords and 330
AES tests. No validated opening. Two textual extractions were documented; the
consulted script places Hope after Neo's choice move. The identification of
the puzzle's intended last words remains open.

**Decision:** keep SalPhaseIon → SMALL, demoting new alphabet variations based
only on X's fragments. Prioritize the source that determines the operation
between colors/primes and `matrixsumlist`, including the context of answer
#6509 about an unforeseen hint. FAED/base127 stays secondary and partial.
[Evidence, code and verification](../../../_work/recipe_audit_2026-09-11/REPORT.md).

## The continuation: #6509's context and the exact exclusions

The unforeseen hint was not uniquely identified: the preceding context
contains both primes and `Infrared`. The specific value, XOR and sum
suggestions came from participants. There is no creator answer selecting one
of those operations.

Models with two fixed integers, one per color, were inverted using the full
fields. The 14 direct row/column sums cannot produce DBBI or FAED by minimal
decimal concatenation, for any integers greater than or equal to 2. Another
90 stated cases were also negative. Multiplication/division by primes up to
196 does not produce all-seven-bit bytes in any of the 176 cases; five joint
operations between the fields were also excluded in that output form.

The two families had independent verification. Those results do not exclude
the sums' use as a key, factors outside the searched range, binary data, or
other transformations. SMALL remains the target, but the pre-hash operation
remains unknown. Do not expand searches already contradicted by the bounds.
[Sources, proofs and code](../../../_work/matrix_hint_2026-09-11/REPORT.md).

## The continuation: the compressed representation

The next test accepted raw binary bytes, without the ASCII filter. In the
original decimal conversion with `g→0/7`, the zlib/gzip/ZIP/bzip2/XZ/7z
headers are incompatible with DBBI and FAED. DEFLATE without a dictionary was
also excluded in both; FAED fails with any dictionary up to 38 bytes. The
exclusions cover all masks and were checked by an independent reader of the
format's bits.

Dictionaries of 91 and 32,768 bytes received partial probes; they are not
excluded. No payload or password was recovered. Other formats, maps, bases
and offsets remain out of scope. SMALL remains the target, without a new
transformation supported by the hints in this round.
[Implementation, controls and limits](../../../_work/compressed_payload_2026-09-11/REPORT.md).
