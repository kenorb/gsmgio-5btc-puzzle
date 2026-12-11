# The residue *as* the list of the 28 sums, and the intermediates of PR #6

**Status: both negative.** No final password, recognized opening or key of either target.

The continuation's complete package (code, raw data, manifest and controls) was delivered and
**verified by the coordinator with their own code**. Almost everything that was previously "accepted
from the report" is now reproduced; what is not is listed at the end. Numbers in
[`verificacao_coordenador.json`](verificacao_coordenador.json).

| Coordinator verification | Report | Reproduced |
|---|---|---|
| `MANIFEST.sha256` | — | **91/91**, 0 diverge |
| `dbbi`, `faed`, the 3 blobs, the color grid | — | **identical to the kit**, 0 divergences |
| AES decryptions (sample of 500, with the repo kit) | — | **0 divergences** in raw and despadded |
| Distinct numeric targets of `sum28` | 2.046 | **2.046** |
| Weight/profile combinations | 1.564.864 | **1.564.864** |
| Constructions with compatible length | 240.928 | **240.928** |
| Exact reconstructions of the residue | 0 | **0** |
| Valid raw32 windows BE/LE | 8.347.680 | **8.347.680** |
| Hits in the raw32 sweep | 0 | **0** |

There was no remote write, balance query, signing or transaction transmission.

## Provenance (commit checked here)

PR #6's code was read through the GitHub connector at commit `1dba50a1` — I checked that it is exactly the
commit of `pipeline_roadmap.py`, **before** the fix `ef55ccf`. That is, the reimplementation started from the
version **with** the pair-criterion defect and reached the same conclusion by an independent route.

Two method caveats, declared by the continuation itself:

- **the original file was not executed**: the operations were reimplemented from the reading. A
  second formulation, without calling the first one's functions, gave the same 144 path/value pairs. This
  checks the two reimplementations against each other — it is **not** a re-execution of the repository's
  history;
- **it is not a pre-registration**: the main specification was consolidated after the first AES run and
  before the full binary sweep.

## 1. Inverting the role of the `matrixsumlist` label

The hypothesis changes the *function* of the label instead of varying the operation:

> instead of `matrixsumlist` being the operation that deciphers the residue, **the residue would be the
> object the label names** — the list of the 14 row sums and 14 column sums, concatenated in minimal
> decimal.

It is not assumed that the sums are a shift stream. This separates it from `color_residue_2026-09-16`,
which treated the sums as an additive key modulo 10.

**The opening was declared.** `symbolic_color_sums_2026-09-16` closed the 14-value model and
recorded in its bounds, verbatim: *"Still outside the model: … combining rows and columns into a
list of 28 values, other bases…"*.

### The model

For each row or column, `S_i = B_i·p + Y_i·q + K_i·k + W_i·w + F_i·f`, with `p` (blue) and `q` (yellow)
uniform integers `≥ 2` — which includes all prime pairs **and also the composites**; black and
white receiving 0 or 1 independently; and the `#FEFEFE` cell separated from white, with four
declared interpretations: 0, 1, `p` or `q`.

Coverage: L83 and L84, published and reversed direction, the 512 global subsets of letters that could
mean zero (the 16/09 model covered up to two), and 16 natural orders of the 28 sums — rows/columns
before or after, each axis in both directions, concatenation or interleaving. Outside the zeroed
subset, `a=1…i=9` holds.

### Why there is no arbitrary weight cap (reproduced by the coordinator)

Each of the 28 sums contains at least one colored cell, so it occupies at least one digit. If a weight has
`d` digits and its color appears in `k` sums, then `L ≥ k·d + (28−k)`. I checked the count in `G.COLORED`
(15 blue, 9 yellow, 1 `#FEFEFE`):

| | sums of the 28 that contain the color | rows | columns |
|---|---|---|---|
| blue | **22** | 12 | 10 |
| yellow | **15** | 8 | 7 |

Hence: blue with 3 digits would require `22×3 + 6 = 72`; yellow with 4 would require `15×4 + 13 = 73`. The residue has
60 (L83) or 61 (L84). Therefore blue has at most 2 digits and yellow at most 3 — **`p ≤ 99` and `q ≤ 999`
are bounds derived from the hypothesis and the data**, not budget choices. The special cell, under the four
interpretations, does not reduce these minima.

### Result (reproduced by the coordinator)

| Measure | Value |
|---|---|
| Interpretation combinations (inverse method, by linear systems) | 524.288 |
| Distinct numeric strings these interpretations provide | 2.046 |
| Weight/profile combinations (direct verifier, sums the cells) | 1.564.864 |
| Ordered constructions with compatible length | 240.928 |
| **Exact reconstructions of the residue** | **0** |
| Positive controls | 64 (inverse) + 32 (direct) |

I reimplemented the **direct method** from scratch — sweeping `p ∈ [2,99]`, `q ∈ [2,999]`, `k,w ∈ {0,1}` and the
four choices of the special cell, building the 28 sums from the grid validated against the kit and
filtering by length before generating the 16 orders. The four numbers came out identical in 8,6 s.
This covers the same space as the inverse method by another route. The deliverable's second method also does not
use the first one's prefix solver. **The counts measure different
sets and must not be summed as if they were AES attempts**; the 240.928 ordered constructions were not
declared distinct.

**Scope:** the residue is not the direct decimal concatenation of the 28 sums in this model, nor with other
primes chosen for blue/yellow. It does not eliminate lists in other bases, arbitrary bijection of the digits,
a zero alias varying per occurrence, arbitrary order among the 28 sums, a fifth color with weight
independence, nor the sums as operands of another transformation.

## 2. Isolated hits and intermediates of PR #6

### The core, reproduced by the coordinator

```
caminhos = 144   escalares distintos = 136
escalares que batem isoladamente com algum alvo: []
```

It matches the report and confirms, by an independent route, the re-execution of `ef55ccf`.

### What the continuation adds (verified by the coordinator)

It closes the limit I had **declared and not covered** — "does not test AES opening of the outputs". Before the
reduction, each list became ASCII digits, the digits' bytes, the decimal integer as bytes and symbols `a..i`
with `o=0`; plus the two 32 B reductions and their hexadecimal forms. Each material entered as password
literal, SHA256 hex and SHA256 as bytes, with deduplication by bytes.

| Measure | Value |
|---|---|
| Distinct intermediate materials | 544 |
| Distinct passwords | 1.496 |
| Real AES decryptions (SMALL, TAIL32, COSMIC) | 8.976 |
| Valid PKCS7 padding | 35 (expected 35,2) |
| **Flagged by the triage** | **0** |

| Binary sweep, without padding or text filter | BE/LE checks | Hits |
|---|---|---|
| All AES outputs, including invalid padding (4.452.096 B preserved) | 8.347.680 | **0** |
| Intermediates and passwords in direct representations | 61.086 | **0** |

I redid **the whole sweep** with my own parser and scanner (format `[uint32 length][bytes]`, 8.976
records, 4.452.096 B, lengths checked against the index): **8.347.680 valid BE/LE windows, 0
hits**, in 32 s. My control planted two real keys at non-zero offsets and recovered both — BE
at offset 17 and LE at offset 9, the same as the deliverable's control — with no hit before the planting.

These are counts of **checks**, not of unique keys; the two addresses and the two public serializations
were not used to inflate the totals. Execution in 18 synchronous batches, all completed and
reconciled (hashes, record counts, window counts and concatenation match the raw data). One batched attempt
hit the execution limit: the incomplete batch was redone entirely and the interrupted attempt was not counted.

**Important caveat about binary passwords:** they were passed with explicit length and **not**
truncated at the first NUL. These cases represent the **key derivation API**, not necessarily
a password writable as a literal shell argument.

The cryptographic model was AES-256-CBC with EVP_BytesToKey, one iteration, digest SHA256 or MD5 — this
specifies the tests, it does **not** demonstrate which mode or KDF the still sealed envelopes use. The textual
triage (direct bytes, cp273 in both directions, UTF-16 in two orders and alignments, nested blob
marker, textual key formats) serves only to identify candidates; the absence of a marker does not prove
the absence of another encoding — that is why the raw32 sweep did not depend on it.

## 3. The deliverable's controls (not reproduced here)

- Phase 2 opens with `sha256hex("causality")`: 648 bytes equal to OpenSSL's.
- **All** 8.976 decryptions rechecked with libcrypto's native `EVP_BytesToKey` and EVP decryptor —
  keys, IVs and all bytes coinciding, including with binary password containing NUL or
  bytes above 127.
- Scanner with a fixed-base multiplication table: 128 control scalars per run compared
  with `EC_POINT_mul`, 5 points against an independent Python implementation, and two keys planted at
  non-zero offsets (one BE, one LE; compressed and uncompressed) located correctly.
- **Bug fixed in the control itself, declared:** the first offset expectation used an incorrect
  fixed number, replaced by the real prefix length (17 bytes) before accepting the control.
- Padding calibration: 100 replicas of byte-frequency-preserving permutations, 32 materials per
  replica, 57.600 control decryptions → 227 paddings against 225,88 expected. It is not a solution
  test nor proof of the data's randomness.

## 4. What stands and what does not

**Stands:** the literal reading of the 28 sums is closed in the detailed model, with algebraic bounds coming from
the data. And the suspicion of an unrecorded isolated hit in PR #6 was tested for the values
reproduced — there was no hit; the intermediates were also examined as password and as binary material.

**Does not stand:** nothing decides between L83 and L84; it does not prove that `matrixsumlist` is irrelevant, that there is no
message in the fields, nor that external personal information is necessary.

**Declared scope limitation:** the overlap with all historical campaigns **was not measured** —
the complete corpora were not available in that deliverable. No claim is made that each tested password
is unprecedented in the history.

**What the coordinator did not reproduce:** the recheck with libcrypto's native EVP (I used pycryptodome,
which is also an implementation distinct from theirs); the 100-replica calibration (227 paddings against 225,88);
the deliverable scanner's internal controls (128 scalars against `EC_POINT_mul`, 5 points against Python);
and the `sum28` inverse method by linear systems — I covered the same space with the direct method.

The package (9,9 MB, 92 files) stays local, outside git; what remains here are the report, the specification, the
summaries and the verification.

## 3. The principle applied to the other labels (negative, with a stronger algebraic cap)

The 28-sums hypothesis works as a *method*, not only as a test: invert the function of the label. Applied
to the page's other labels, the algebraic cap gets even sharper — and it comes from a property of the
residue itself, not from a budget choice:

> The residue uses only `a..i` and **never `o`**. Under the page's convention (`a=1…i=9`, `o=0`), the digit string of
> the residue **contains no zero**.

In concatenated a1z26, the only letters that produce digit 0 are **`j` (10)** and **`t` (20)**. Therefore, if the
residue is the a1z26 encoding of a text, that text **cannot contain `j` or `t`** — and `t` is the
second most frequent letter of English. The filter decides before running anything.

**The literal labels die immediately** ([`rotulo_nomeia_objeto.json`](rotulo_nomeia_objeto.json)):

| label | a1z26 digits | generates zero? | forbidden |
|---|---|---|---|
| `lastwordsbeforearchichoice` | 37 | **yes** | `t` |
| `thispassword` | 20 | **yes** | `t` |
| `matrixsumlist` | 23 | **yes** | `t` |
| `causality` | 14 | **yes** | `t` |
| `thematrixhasyou` | 24 | **yes** | `t` |
| `enter` | 8 | **yes** | `t` |
| `yellowblueprimes` | 27 | no | — |
| `yinyang` | 11 | no | — |

The two that survive the filter die by length (27 and 11 digits, against 60/61).

**And the object the label names?** `lastwordsbeforearchichoice` points to the last words before
"choice". I took all windows of 1 to 40 words ending immediately before each of the 5
occurrences of "choice" in `MISC.txt` (sha256 `223d7f76…`, the same source as the front list `lista_mais_fala`):

| | |
|---|---|
| Windows | 200 |
| Survive the `j`/`t` filter | **13** (6,5 %) |
| Of those, with length 60 or 61 | **0** |
| Residue reconstructions | **0** |

The 13 survivors are short fragments without `t` such as `neo`, `youneo`, `killyouneo` — none comes
close to the required length. **93,5 % of the space dies from a structural property of the residue**,
and the rest dies by digit count.

**Control:** a text without `j`/`t` encodes without zero (`acegik` → `1357911`); one with `t` generates zero
(`cat`); and the residue indeed has no `o` and no zero in any of the four targets.

**Scope:** it closes "the residue is the **a1z26** encoding of an English text" — practically the whole
family, because almost every English text contains `t`. It does not close other encodings (decimal ASCII,
the page's `To_Base(16)` method, non-decimal bases), nor texts in other languages, nor objects that
are not text.

## 4. Decimal ASCII: closed by structural impossibility

In section 3 I declared the **decimal ASCII** encoding (each character becomes its code of 2 or 3 digits)
as not closed. I closed it ([`residuo_ascii_decimal.json`](residuo_ascii_decimal.json)), and the result is
stronger than expected: **no valid segmentation exists**.

**First, the zero argument redone for this encoding.** The residue has no `o`, so no
code can contain the digit 0. In lowercase this forbids `defghijklmnx` — 12 letters, among them **`e`**,
the most frequent of English. 77 of the 95 printable codes remain.

**Then, the structural impossibility**, which makes any sweep unnecessary:

| initial digit | 2-digit codes | 3-digit codes | can start? |
|---|---|---|---|
| `1` | 0 | 15 (111–119, 121–126) | yes |
| **`2`** | **0** (21–29 < 32; 20 has a zero) | **0** (2xx > 126) | **never** |
| `3`–`9` | 8 or 9 | 0 | yes |

The digit **`2`** cannot start any code. And the residue **contains `2`** — the letter `b` — at positions
19 and 36. Every `2` would have to be consumed as a non-initial digit, and the arithmetic of the lengths (only
blocks of 2 or 3) does not allow accommodating them.

Exhaustive enumeration of the segmentation DAG on the four targets:

| target | digits | paths |
|---|---|---|
| L84 | 61 | **0** |
| L84 reversed | 61 | **0** |
| L83 | 60 | **0** |
| L83 reversed | 60 | **0** |

It is not "no path is readable" — it is **no path exists**. **Control:** a text whose codes do not
contain zero (`rasp copa`) is recovered by the same graph, with fraction 1.

**Scope.** It closes the decimal-ASCII reading of the residue completely, in both fields and both directions.
Together with section 3 (a1z26) and the page's `To_Base(16)` method — already closed in PR #7, and exhaustive
because it is bijective and there are only four targets —, the three natural decimal encodings of the residue are
finished. Still outside: non-decimal bases, arbitrary digit↔symbol bijection and objects that are not
text.

## 5. Arbitrary symbol→digit bijection — and a method correction

The closures of sections 3 and 4 used the cap "the residue has no `o`, so it has no zero". That cap
depends on the **page's** convention `a=1…i=9` — if the author had used another assignment, the zeros
would come back and both families would reopen. The bijections still needed to be swept.

Space: the 9 symbols receive 9 distinct digits out of the 10, i.e. `C(10,9) × 9! = 3.628.800`
assignments, applied to the four targets.

### Decimal ASCII: closed for good

**0 viable readings** across the 3.628.800 bijections × 4 targets = 14.515.200 pairs. It is not a matter of convention:
there is no digit assignment that makes the residue segmentable into printable ASCII codes. The section
4 held for `a=1…i=9`; this holds for **any** assignment.

### a1z26: correction of a tautological filter

The first version of the test ([`residuo_bijecao.json`](residuo_bijecao.json)) measured "fraction of
letters+space" and returned 1.501.920 readings with fraction ≥ 0,95 — a meaningless number, because **a1z26 only
produces letters by construction**. It is the same mistake `familia4_codecs.duro_traduzido` documents
avoiding ("the detector only fires when the output is already ASCII by construction"). The correct
measure is linguistic.

Redone with the `clean_scorer` ([`residuo_bijecao_escore.json`](residuo_bijecao_escore.json)):

| | score |
|---|---|
| **Real English** (reference) | **−3,766** |
| Best of **1.451.520** monoalphabetic substitutions (exhaustive) | **−5,739** |
| Best of 2.924.546 paths with pairs (sampled) | −5,981 |
| Identity reading of the residue | −6,904 |

When no symbol becomes 0, each symbol is a digit and the text is the residue under **monoalphabetic
substitution** — the canonical path, covered exhaustively (the 362.880 bijections without the zero × 4
targets). The best of 1,45 million lands at −5,739, more than two points away from English; the gain over the
identity (−6,904) is what is expected from maximizing over 1,45 million candidates, not a signal.

**Honest scope:** the canonical path is closed by exhaustion. The paths that use pairs (10–26),
which only exist when some symbol becomes 1 or 2, were **sampled**, not exhausted — their space is
large because each symbol mapped to 1 or 2 multiplies the choices. The sample's best is worse than the
canonical best, which suggests nothing hidden there, but it is not proof.

## 6. Section 5's debt, closed by exhaustion

Section 5 made explicit that the `a1z26` paths **with pairs** (10–26) had been sampled, not
exhausted. Now closed ([`residuo_bijecao_exato.json`](residuo_bijecao_exato.json)).

**What made it cheap.** Maximizing the quadgram *mean* would require Dinkelbach per bijection, because the
length of the text varies with the number of pairs. But maximizing is unnecessary: an **exact threshold
test** suffices. Since the `clean_scorer` returns `soma / (len − 3)`,

> a path with mean ≥ L exists  ⇔  `max( soma − L · n_quadgramas ) ≥ 0`

and this is **a single pass** of dynamic programming with state `(posição, últimos 3 caracteres)` —
0,14 ms per bijection-target pair.

Threshold chosen with margin: **L = −4,5**, below real English (−3,906 in the control) and well above the
best canonical path (−5,739).

| | |
|---|---|
| Bijections | 3.628.800 |
| Bijection-target pairs with viable a1z26 | 1.501.920 |
| **Paths reaching the threshold** | **0** |
| Best margin over the threshold | **−59,21** |

The negative margin of 59 sum units says the best existing path does not come close: it is not
"fell slightly below", it is another order of magnitude. **Control:** a real English text reaches the threshold
(−3,906) and the identity reading does not (−6,904).

### Where the residue line stands now

| family | status |
|---|---|
| `a1z26`, all bijections, **all** paths | **closed by exhaustion** |
| decimal ASCII, all bijections | **closed** (0 viable readings) |
| the page's `To_Base(16)` method | closed (PR #7, bijective) |
| residue = list of the 28 sums | closed (section 1) |
| "zeroed out": 512 subsets | closed (PR #8) |
| non-decimal bases | **open** |
| objects that are not text | **open** |

The residue's textual readings are essentially exhausted. The hypothesis that remains alive is the one never
attacked because it has no grammar: **the residue may not encode language**.
