# Round "operador ensinado" (the taught operator) — 2026-09-17: six families, six negatives with a matched null, adversarial critique and synthesis

**No final password. No privkey. The prize remains intact** at
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` (1.256 BTC) and `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa` (3.751 BTC;
the two addresses sum the "5 BTC" and have distinct keys — see §3.4).

The round attacked six readings of the sentences the creator himself "taught" (the `R=18/A=1/B=2`
demonstration, the labels decoded by the page, the Architect's lines, `half / better half`, "close
friends") as **operators** over the puzzle's named objects, and not as passwords. Each family had an
agent (hypothesis in prose, positive control, matched null, hard oracle) and one or two adversarial
critics who reproduced the coverage, re-scanned the plaintexts and completed the cheapest gaps. The
synthesizer (this report) reproduced from scratch the points the logs left open (§3). Three critics
died from network loss and were redone by the orchestrator; the final verdicts and the corrections
they brought are in the addendum (§9), which **prevails** over the earlier sections where they
diverge. No agent edited `ENDGAME.md`, `README.md` or `docs/RESEARCH-INDEX.md`.

## 0. Integrity and rules applied

- Kit: `python gsmg_common.py` → `gsmg_common OK; KDF=EVP-SHA256 confirmado` (run by the synthesizer).
- Every script opens with the mandatory positive control (phase 2 opens with `sha256hex("causality")`
  under EVP-SHA256 and does **not** open under EVP-MD5) and aborts by `assert` if it fails; three
  critics (F2, F5, and the synthesizer) redid the control with EVP_BytesToKey and PKCS7
  **reimplemented** (pure hashlib) and F5's critic also with the `openssl` 3.5.7 binary
  (`-md sha256` opens, `-md md5` gives rc=1).
- Single hard oracle: 32 B privkey → pubkey `04f4d1bb…bf33559` (or h160 of the two addresses, §3.4),
  or semantic plaintext (≥ 85 % ASCII, WIF/hex64, nested `Salted__`/`U2FsdGVk` blob, EBCDIC cp273
  ≥ 0.75). **No agent and no critic claimed a hard hit.** Valid PKCS7 padding was counted only for
  the null.
- Every plaintext with valid padding is recorded in hex in the JSONLs (rule 5 of `AGENTS.md`); the
  total of this round is 1,083,580 distinct AES plaintexts (§3.5).
- Two agents worked in parallel in the directory; the plaintext corpus of one critic (F4) grew during
  the run because another critic (F6) was writing at the same time. The numbers below are those of
  the **final files on disk**, which in two cases (F4-A1, F6-triples) differ from the numbers the
  agents reported to the orchestrator; the difference is noted where it occurs.

## 1. Summary

| # | Family | Hypothesis (one line) | Real coverage (agent + critics) | Null (padding z) | Verdict |
|---|---|---|---|---|---|
| 1 | `matrixsumlist` as the **RAB** operator (a1z26 → sum \| list) | the creator's `R=18/A=1/B=2 → 21 or 1812` demonstration, applied to 184 named objects and to the output of `yellowblueprimes` | 9,722 + 93,118 + 219,630 + 7,172 passwords; ≈ 2.0 M AES; ≈ 356 k privkeys | −2.3 … +2.4 in 24 sub-families (4 rounds of 100 replicas) | **negative confirmed** (critic corrected: L83 has different bits) |
| 2 | `lastwordsbeforearchichoice` **literal** in the Architect's transcript | cut of N words before each "choice", lines, cut blocks; forms + RAB + codec z + compositions | 70,340 unique passwords; 473,568 AES; 211,020 brainwallets; 1.5 M windows | +0.04 / +0.17 global; classes −0.88 … +0.98 | **negative confirmed** (critic: agent windowed only 1 of the 5 occurrences; corrected) |
| 3 | "seven **intertwined** passwords" = interweaving of the characters of the 7 password-level operands | round-robin, 7! orders × k ∈ {1..9} × 2 policies × inversions × 2 cases × 28 sets | 8.84 M distinct materials (agent) + 5.45 M (k 5–9); ≈ 255 M AES; 14.6 M privkeys | +0.14 global (with the right denominator); −1.77 … +1.58 per set | **negative confirmed**; corrects the map (§6) |
| 4 | "over twenty-three ciphers" = family of single-byte **codecs** | 65 codecs × 2 directions over plaintexts, page fields and encoded passwords | 105,519 passwords (633 k AES) + 21,427 multi-byte (129 k AES); ≈ 100 M reinterpretations | −0.27 (A1); \|z\| ≤ 2.89 in 42 cells (A3) | **negative confirmed**; fact: 65 codecs → 2 images over [a-z0-9] |
| 5 | `yinyang` / `half & better half` as structural **duality** of the objects | one member of the pair as the other's password; XOR; cuts; complement; stars | 265,362 distinct passwords; 1.60 M AES; 268,511 privkeys; 5.76 M windows | −2.26 … +0.39 in 7 sub-families (10.1 M AES of null) | **negative confirmed** (critic: coverage inflated 6 %, null with an undeclared cap) |
| 6 | **personal reference** by the creator through the grammar of the phases (verbatim concatenation + sha256) | inventory of 104 items, arity 1–3 (+4–6 on the short list), 5 forms, 7 materials, separators | ≈ 1.7 M candidates; ≈ 32.6 M AES; 454,932 brainwallets; 12.8 M windows | −0.58 … +1.75 per sub-family; **F5 +3.7 (excess, §3.2)** | **negative confirmed** within the coverage; verbatim triples 67.5 % |

Approximate total of the round: **≈ 292 M real AES decryptions** (excluding ≈ 200 M of null and 6 M
of calibration), **≈ 16.4 M direct privkeys**, **≈ 415 M windows of 32 B** swept over the plaintexts
(including the two-address retro of the orchestrator and the final re-scan of the synthesizer, §3.5).
Zero hard hits.

## 2. The six families

### 2.1 Family 1 — `matrixsumlist` as the RAB operator (`rab_a1z26.py`)

**Hypothesis.** On 2021-04-01 the creator wrote, unprompted, `R=18 / A=1 / B=2 … Could also
be 21 or 1812 bit`: it is the explicit demonstration of a word → a1z26 ordinals → **sum** (21) or
**list** (1812) operator. The second step of the roadmap is named `matrixsumlist` (matrix / sum /
list) and the final page uses the "list" branch in reverse (codec z). Applying the operator to each
named object of the puzzle and serializing the result (11 serializations × 10 number→password forms,
each also as sha256 hex) would give the password of SMALL/TAIL32/COSMIC or the privkey.

**Agent coverage.** 168 text entries (7 roadmap tokens isolated, windows of 2–3 and concatenated;
31 page tokens; 11 phase answers; the 23 words of the 3.2 message isolated, in 82 contiguous windows
of 2–5 and the sentence) + 16 numeric entries (type bits of L84 in 3 readings, 25 colored spiral
indexes and the two selections of 23, color sequences, URL bytes, row/column sums) → **9,722 unique
passwords × 3 blobs × 2 KDF = 58,332 AES; 10,994 privkeys; 230 paddings** (all in hex). Operator
control: `--demo` reproduces `ordinais("RAB") = [18,1,2]`, sum `21`, list `1812`; assert rebuilds the
bits `00001000110000100110010` from `G.COLORED` omitting events 22 and 25. Null: 100 resamplings
preserving the number and length of the words / size and range of the lists; z per blob×KDF between
−1.08 and +1.85.

**Critics (two scripts, logs `critico_rab/`, `critico_rab_a1z26/`).**
- `critico_rab.py`: re-scan of the 230 plaintexts with the full oracle, 196,796 windows in both
  orders against the **two** addresses: 0 (**false**: the script called `O.check_privkey`, which only
  tested `1GSMG`; redone with both targets by the final critic, §9). Extension of the declared gaps
  (0-based ordinals, windows of 6–22 words, product/sum of squares/alternating/differences, uppercase
  and double sha256, URL with `.`=27 and `/`=28): 680 text entries + 16 numeric ones → **102,840
  passwords (93,118 new), 558,708 AES, 98,467 privkeys, 2,123 paddings**, null of 100 replicas: z
  between −2.30 (TAIL32/MD5) and +0.51.
- `critico_rab_a1z26.py`: independent recount **matches exactly** (9,722 / 58,332 / 10,994 / 230);
  null with a different seed reproduces the range (−0.91 … +2.01); its own extension (0-based, extra
  serializations, RAB∘z_method chaining, **all** 276 contiguous windows of the 23 words, double and
  uppercase sha256): **219,630 passwords, 1,317,780 AES, 5,033 paddings, 238,471 privkeys,
  4,773,752 windows**: 0 (the extension has no recorded matched null — the `run.log` is empty; exact
  binomial z −1.9, deficit).
- `critico_rab_l83.py` (addendum): the agent wrote `bitsL83 = bitsL84` with the comment "the type
  sequence is the same". **It is false**: in L83 the final `e` of the residue becomes the 23rd marker
  `be`, hence `BITS[83] = 00001000110000100110011` (last bit 1) and of the five selections of 23
  cells that match the colors (§6 of ENDGAME) the agent generated only the two of L84. The addendum
  ran the outputs of `yellowblueprimes` in L83 (bits, 3 index selections, colors) through the same
  operator: 21 objects, **7,172 passwords, 43,032 AES, 7,928 privkeys, 192 paddings**; z between
  −0.23 and +2.42 (SMALL/SHA256: 37 paddings vs 27 expected, p ≈ 0.04 uncorrected, 6 cells) — noise;
  0 hits.

**Result.** Negative confirmed. The token `matrixsumlist` is now attacked in its two plausible
readings (list of matrix sums, already historical; RAB operator, this round), both with zero.
**Left out**: non-contiguous groupings of the 23 words; the number as a parameter of another
operation (index, transposition, shift); the `dbbi`/`faed` residue as input (collides with ENDGAME
§4-B/§6 and was excluded on purpose).

### 2.2 Family 2 — `lastwordsbeforearchichoice` literal (`familia2_lastwords.py`)

**Hypothesis.** The label names a concrete external object: the last words before the "choice" in
the Architect's transcript that the creator paraphrased in phase 3.2. The password would be a literal
cut of that boundary (window of N words before "choice", the line of the two doors, "Hope",
"We won't.", Neo's last line, the cut excerpt) under the phases' conventions (case, no spaces, no
punctuation, initials), raw or sha256, also serialized by RAB and by codec z, and in 8 compositions
with roadmap tokens.

**Agent coverage.** 87 materials × 11 forms = 745 base forms × 32 operators → **23,352 unique
passwords × 6 = 140,112 AES; 23,352 brainwallets; 553 paddings**. End-to-end control: the pipeline
itself, fed with "Causality.", recovers phase 2 (printable 0.981) and does not open it under MD5.
Null: 100 replicas shuffling the word order within each sentence (preserves multiset, count and
punctuation) on a declared subsample of 25/87 materials: z_global +0.04; per class −0.88 … +0.21.
Measured overlap with the historical campaign R1 (`round3_inline.py`): 23 of the 745 forms already
covered.

**Critic (`critico_familia2.py`, `critico_familia2_dois_alvos.py`; verdict CONFIRMADO_NEGATIVO).**
Reproduced the coverage function by function (87 / 745 / 23,352 / 140,112, classes 744 + 2,234 +
1,924 + 570 + 17,880) and the control with `openssl` 3.5.7. Agent errors: (i) "the local file only
has the final excerpt" is false — `ChatExport_2026-09-08/files/MISC.txt` has the earlier scene with
**five** real occurrences of "choice" and three blocks marked *skipped in puzzle*; the agent windowed
only the last one; (ii) the agent's "verbatim" is ASCII, the source uses U+2019/U+2013; (iii)
`corte_todo` was only the tail of the final block; (iv) the privkey arm only looked at `1GSMG`; (v)
the "sum of ordinals" serialization is invariant to word permutation, so 26 % of the RAB passwords of
the null are identical to the real ones (anti-conservative null in that class; irrelevant to the
result). Extension: full transcript in both spellings, 14 window sizes before **each** of the 5
occurrences, cut blocks whole and by sentence, 48 pairs of consecutive lines → **348 materials,
1,952 base forms (1,630 novel), 55,576 passwords (union with the agent 70,340), 333,456 AES,
1,302 paddings (rate 0.003905)**, null of 100 replicas z_global +0.17 (classes −0.25 … +0.98). Oracle
of **two targets**: 211,020 brainwallet keys (sha256, sha256², sha256(sha256hex)) and 1,495,566
windows over the 1,643 unique plaintexts of the two logs: 0.

**Result.** Negative confirmed on the corrected coverage. **Left out**: transcripts beyond the local
`MISC.txt` (jaced.com not downloaded, no network); in the 4 occurrences that only the critic
windowed, the sizes 4, 6, 9, 11, 13, 14, 17–19, 21, 22, 24, 26–29 are missing; compositions of 3+
lines; any path outside `openssl -pass`.

### 2.3 Family 3 — "seven intertwined passwords" as interweaving (`familia3_entrelacamento.py`)

**Hypothesis.** "Intertwined" is braided, not spliced. Every historical reading concatenated, XOR-ed
or chained by sha256; here the material is the round-robin interweaving (one character or block of k
from each wire, in rotation, skipping the exhausted ones) of the seven password-level passwords the
puzzle produced (`theflowerblossoms…`, `causality`, the 227 B junction of phase 3, the 62 B one of
3.2, `thematrixhasyou`, `gsmg.io/theseedisplanted`, the title+address), raw or sha256 hex, as the
password of the three blobs or (via sha256) as privkey.

**Agent coverage (summary.json).** Phase A: 28 sets of 7 operands (S0 of the atlas; 14 swaps for
`thispassword`/`lastwords…`; sha256 of the URL; `theseedisplanted`; the 7 parts of phase 3 as a set
and as substitutes of (3); the seven as sha256; (3) and (4) as sha256) × k ∈ {1,2,3,4} × {pad,
truncate} × {direct, inverted} × {as is, lowercase} = 896 tasks of 5,040 orders. Phase B: the 128
inversion masks per operand in S0 × k ∈ {1,2} × 2 × 2 = 1,008 tasks. **9,108,000 materials distinct
per task; 109,296,000 AES (3 blobs × 2 KDF × {raw, sha256hex}); 2,113,020 privkeys (k ∈ {1,2} of
phase A); 428,706 paddings in hex (COSMIC truncated to 64 B)**; 740 s on 18 workers. Operand
integrity asserts (lengths `[53,9,227,62,15,24,59]`, sha256 of (3) and (7)). Null: 120 replicas
shuffling the characters within each operand, S0/k=1 (483,840 AES each): rate 0.003929 ± 0.000083 vs
real 0.003916 → z −0.16. `printable` ceiling matched in number of paddings per blob: 0.633 / 0.620 /
0.436 (null) vs 0.646 / 0.633 / 0.428 (real).

**Critic (`critico_familia3_entrelacamento.py`, log `critico_familia3_entrelacamento/run.log`; no
textual verdict in the raw).** Pipeline reimplemented; sample verification of 24 tasks: all match.
(H1) coverage: the 9,108,000 are "distinct per task"; globally distinct are **8,835,840** (factor
1.031) — small inflation, declared. (H2) the agent's z = +2.71 vs 1/256 is a denominator artifact: vs
Σ_{p=1..16} 256^-p it gives **+0.14**; the systematic bias is worth z ≈ +2.56 at n = 10⁸. (H3–H4)
privkey on **all** 9,108,000 materials (the agent only on 2.1 M) + 3 new forms (UPPERCASE hex, double
sha256, raw digest): **76,114,080 AES, 298,283 paddings, z −0.37**; blocks k ∈ {5..9} on the 28
sets: **1,120 tasks, 5,453,280 materials, 65,439,360 AES, 5,453,280 privkeys, z +0.01**; retro on
the agent's 428,706 plaintexts with the full oracle and 36,856,852 windows: semantic 0, nested 0,
ebcdic max 0.462, printable max 0.656, privkey 0. The "whole COSMIC" stage (regenerate the 1,328 B
plaintexts, since the agent only logged 64 B) was **cut at 200/1,904 tasks** (3,876,480 AES, 15,164
paddings, 39,304,952 windows, no hit); the `o5up` stage (operand 5 in uppercase, `THEMATRIXHASYOU`
as the README spells it) was written and **did not run**.

**Result.** Negative confirmed, with ≈ 255 M AES and 14.6 M privkeys, 0 hits. Two method findings
(§4): the 1/255 denominator and the scale-dependent `printable` ceiling. **Map correction** (§6): the
"interwoven" line of ENDGAME §4-C came from `v3_interleave.py` over nine roadmap/page tokens, k=1,
without inversion or case — intersection **empty** with the seven password-level operands; the
family is now covered in fact. **Left out**: non-round-robin interweavings (fixed schedule, by
length, in bits); mixed k per wire; partial inversions outside S0/k ≤ 2; 13 wires (13!); operand 5
in uppercase; whole COSMIC on the remaining 1,704 tasks; and the reading in which "seven intertwined"
describes the structure (7 phases, 7 parts, 7 `be`) and not an operation — the reading the prime
segmentation favors.

### 2.4 Family 4 — "over twenty-three ciphers" as a codec family (`familia4_codecs.py`)

**Hypothesis.** In 3.2 the creator already used "cipher" as a codec (field 3 read in Latin-1 and
re-encoded in IBM 1141 = cp273 becomes ASCII; "One for one, four for one"). "Select from over
twenty-three ciphers" would name the family of the ~65 single-byte codecs and the missing step would
be to choose another member to reinterpret endgame material. False if, for every codec C and both
directions: (A1) no already-collected plaintext with padding becomes readable under C; (A2) no field
of the page becomes semantic; (A3) no password derived from C (the codec's name; sha256 of the
token's bytes encoded in C) opens a blob; (A4) there is no second EBCDIC segment in the authentic
plaintexts.

**Agent coverage (final log on disk).** A0 specific control: the high segment of the real 3.2
plaintext gives `lower = 1,000` under cp273, 0.879–0.951 in the other 7 EBCDIC and **0.000** in the
57 non-EBCDIC; the re-encode reproduces `vtkvplmepphl…`. A1: **112,242 AES plaintexts with padding +
684,791 material blobs from 98 files** × 65 × 2 (the agent reported 53,573 / 95 to the orchestrator:
the final on-disk run is later and absorbed as input the records of the critic of the family itself —
see "material" below); 699 firings of the detector, all traced to campaigns that recorded EBCDIC by
construction; 0 hard; null of 100 randomizations of the high bytes: z of the mean −0.27. A2: 19
fields × 65 × 2 = **114 distinct images** (collapse: `dbbi`, `faed`, the z fields, the residues and
the base64 give exactly 2 images; only raw ciphertexts and salts reach 3–6); 1,368 AES, 4 paddings,
0. A3: 15,075 bases × forms → **105,519 passwords × 6 = 633,114 AES, 2,540 paddings (0.00401), 0
hard**; null 100 batches of 3,000 passwords of the same form (μ 70.98, σ 9.0 vs 70.3 expected); 42
cells with z between −1.94 and +2.89 (2 with |z| > 2 in 42 — the expected). A4: phases 2 (648 B) and
3 (4,090 B) have **zero** bytes ≥ 0x80 — a codec segment impossible by construction; 3.2 has the
only one that exists.

**Critics (two scripts; no textual verdict in the raw).**
- `critico_familia4_codecs.py` (66 MB log): C1 — the "65 codecs" are 64 canonical (`cp037` =
  `ebcdic_cp_us`); the stdlib has 69 single-byte canonical ones; `cp1125`, `mac-arabic`,
  `mac-croatian`, `mac-farsi`, `mac-romanian` are missing — none is EBCDIC, hence no new image over
  [a-z]; C2 — the collapse holds in **both** directions (3–11 images per field counting enc and dec;
  the images "outside the 65" are ≤ 1 per field and come from the 5 missing codecs) and "slices" are
  vacuous for alphanumeric material; C3 — recount 105,519 = 105,519, 2,540 = 2,540 paddings,
  z_global +1.35; C4 — the agent's collector read 95 files, the critic's 1,302 (106,235 AES
  plaintexts + 684,455 of material); C5 — full cheap oracle and recording of 247,594 "non-tautological"
  firings (`ascii85+hex64`, 33 `ascii85+wif`) in **material** records of other campaigns
  (`oracles.json`, `materials.json`…). The run was cut before C5's privkey arm and C6 (multi-byte):
  there is no `C5_resumo` nor `FIM`. **The synthesizer closed C5** (§3.3): 247,536 hex64 decoded to
  32 B, tested in both orders against both addresses: 0; the 33 "WIF" are text
  (`the private key is 5KJvsngHe…`) and do not decode.
- `critico_codecs23.py` (multi-byte, the gap the agent declared): ASCII tokens have 7 distinct images
  in UTF-16/32 (BOM+LE, LE, BE) and UTF-8-BOM; planted control (blob encrypted with
  `yellowblueprimes` in UTF-16LE) recovered by the same pipeline; **613 bases, 21,427 passwords,
  128,562 AES, 518 paddings, 0 hard**; 210 cells (7 codecs × 5 forms × 3 blobs × 2 KDF) with
  |z| ≤ 3.63 — a single cell at +3.63 with small n; the expected maximum of |z| among 210 normal
  cells is ≈ 2.9; noise.

**Result.** Negative confirmed. **Fact that closes the family**: over [a-z0-9] the single-byte codecs
collapse into two images (ASCII and a single EBCDIC) — "choosing a member" is not a search space. The
Architect's line is a paraphrase of the film ("23 individuals, 16 female, 7 male"). **Left out**:
codec applied to slices of a field (vacuous over alphanumeric); case-by-case audit of the 699 A1
firings (all with hard oracle 0); the critic's C6 (covered by `critico_codecs23` on the tokens, not
on whole `dbbi`/`faed`); composition grammars beyond 1–3 parts and the roadmap permutations.

### 2.5 Family 5 — `yinyang` as structural duality (`familia5_dualidade.py`)

**Hypothesis.** "THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF" is a structural instruction: the
material contains pairs that the author split in half or published in duplicate (the two base64 lines
of SMALL with `enter` between them; the SMALL and TAIL32 envelopes; the halves of `dbbi`/`faed`/of
the 84 tokens; the matrix and its complement; the two stars of the cover). One member generates the
other's password (raw, base64, hex, sha256) or the dual combination (XOR, swapped concatenation, sha
of the shas) is the password.

**Agent coverage.** Five sub-families (A dual blobs, 11 forms; B complementary matrix/URL + RAB/codec
z; C star pair, with the matrix's W* cell as *proxy*; D 16 cuts in half; E cross product 51 × 50 in
3 compositions): **10,920 listed passwords × 6 = 65,520 AES; 12,864 privkeys; 246 paddings**.
Structural control: re-derives by DFS the `yellowblueprimes` segmentation and asserts the two
segmentations (83/84) and the L84 residue byte by byte. Null: 100 randomizations per sub-family
preserving type, length and alphabet (3.16 M AES): z −0.69 … +0.53.

**Critic (`critico_familia5.py`, `critico_familia5_verificacao.py`; verdict CONFIRMADO_NEGATIVO).**
Pipeline reimplemented: the 246 plaintexts are **identical byte for byte** to the agent's (V3:
246/246; per sub-family 26/11/21/21/167); 40 of them reproduced by the command-line `openssl`. Agent
errors: coverage inflated 6 % (10,920 listed = **10,279 distinct**; 3,846 redundant decryptions);
null of sub-family E with an undeclared `NULL_CAP=2000` (redone without the cap: z −0.93, not
−0.69); privkey only in the forward order and only against `1GSMG`; C is a proxy, not the cover.
Extensions: X1 = **all** cut points of `dbbi` (1..90) and `faed` (1..569) in 8 forms (4,615 distinct,
31,632 AES, z +0.02); X2 = ordered triples 51×50×49 in cat/sha_cat (249,892 distinct, 1,499,400 AES,
binomial z +0.52, without a matched null); X3 = COSMIC split at every 16 B boundary (576 distinct,
3,948 AES, 7 paddings vs 15.4 expected, z −2.26 — deficit; Poisson p 0.016, P(any of 7 so low) 0.08;
a deficit is not a signal). Totals: **265,362 distinct passwords, 1,600,500 AES, 6,274 paddings
re-scanned with semantic/nested/EBCDIC/WIF/hex64 and 5,761,480 windows in both orders against pubkey
and h160 (two addresses): 0; 268,511 direct privkeys: 0; whole-set null 10,110,000 AES,
z ∈ [−2.26; +0.39]**.

**Result.** Negative confirmed. "Blob as the other blob's password", "half + enter + better half",
the stars as words/colors/indexes and the cuts at all points had never been generated; they are now
closed. **Left out**: the real coordinates of the stars of the *Cosmic Duality* cover (there is no
image in the repository — **missing input**, not a negative); triples in sha(sha‖sha‖sha) and
quadruples; cuts at the point in digits/codec z; a matched null for X2.

### 2.6 Family 6 — the personal reference through the grammar of the phases (`familia6_referencia_pessoal.py`)

**Hypothesis.** Every verified password is the exact name/line of something from the creator's world,
reached by oblique description, with the parts concatenated verbatim without separator and lowercase
sha256 hex of the result. "My close friends have the best chance … that is a hint" (2026-07-12)
suggests that the password of the last envelope is a personal reference already present in the public
material, composed by the same grammar. Ethical rule applied: no civil name, address, relative or
spouse was searched; "the better half" entered only as his public gloss.

**Agent coverage.** Inventory of **104 items** (the company and its gloss, public handles of the
farewell, "better half", Venus Project, Decentraland, the book, Mr. Robot/HSM, music, tools) × 5
forms (verbatim, lowercase-no-space, lowercase, no-space-case, UPPERCASE) → F1 337; F2 pairs 9,119 +
9,999; F3 triples in the priority cut 79,464 + 89,760; F4 item⊕roadmap 2,898 + sandwich 3,168; F5
permutations of arity 4–6 of the atlas's short list 3,600 → **198,345 candidates × 3 materials × 6 =
3,570,210 AES; 198,345 brainwallets; 14,002 paddings**. Control: phase 2 injected into `G.BLOBS` and
opened by the same `try_password_all`; grammar self-test (`causalitySafenetLunaHSM11110`, sha256 of
3.2). Null: 100 rounds × 400 candidates with permuted characters: z −0.15 … +0.12 (weak: few trials
per round; see the critic). Data correction: the creator writes `geestveruimend` (without the second
r) in msg #66976; both spellings entered.

**Critic (`critico_familia6.py`, logs in `critico_familia6/`; no textual verdict in the raw; the run
was in three sessions and the final consolidation did not run — the totals below were recomposed by
the synthesizer from the JSONs and the JSONLs).**
- Reproduction: 198,345 distinct; **14,002 paddings, sub-family by sub-family identical** to the
  agent's; exact binomial z per sub-family −0.58 … **+1.75 (F5)**; the agent's z values were an
  artifact of a null with 1–10 candidates per sub-family per round. Null redone (100 × 2,000
  candidates, 3.6 M AES): observed sd = 0.99 × binomial sd — the pipeline behaves as Bernoulli(p).
- Own calibration: **1,000,000 random passwords × 6 = 6 M AES, 23,365 paddings** (0.003894); z per
  cell −1.11 … +0.26.
- Measured overlap with the historical corpus of 466,310 base passwords: **124** of the 198,345
  candidates were already in it (45 of the 337 singles); 198,221 are new.
- Materials declared "out" (raw 32 B digest, double hex sha256, raw+LF, sha256(raw+LF)) over singles +
  pairs + roadmap + short list: 29,121 candidates, **698,904 AES, 2,900 paddings (z +3.05, pulled by
  F5 — §3.2), 58,242 brainwallets**: 0. `sha256hex(sha256hex(s))` over all 198,345: 1,190,070 AES,
  4,652 paddings (z −0.22), 198,345 brainwallets: 0. Separators (space, hyphen, "and"…) on the pairs:
  77,118 candidates, **1,388,124 AES, 5,483 paddings (z ≤ +0.75)**: 0.
- Triples over the **whole** inventory: `T3_low_completo` = **777,816 candidates × 18 = 14,000,688
  AES, 55,244 paddings (z +1.45)**, complete (partial up to index 551,284 + resumption of 226,532);
  `T3_verbatim_completo` = 970,026 planned, **≥ 654,890 completed (67.5 %; last padding at index
  654,889; 46,445 paddings vs 46,228 expected up to there)** — cut by CPU contention, without JSON.
- Re-scan of the agent's 14,002 plaintexts: 12,788,256 windows in both orders (only `1GSMG`), nested
  0, printable max 0.57, EBCDIC max 0.361. (The plaintexts of the critic's extensions — 114,725 —
  were not re-scanned by him; the synthesizer covered them with two addresses, §3.5.)

**Result.** Negative confirmed within the coverage: the form the atlas's synthesis pointed to as "the
most likely" (reuse of a personal fact of the material by verbatim concatenation) is exhausted up to
arity 3 in the inventory (lowercase complete; verbatim at 67.5 %), arity 6 on the short list, 7
materials and separators. **Left out**: the 315,136 remaining candidates of `T3_verbatim_completo`;
arities 4–6 outside the short list; gloss/paraphrase (3.2 rewrites "Sometimes, just one second." as
`giveitjustonesecond` — not enumerable by a mechanical rule); items of his world that the repository
does not record; and the reading that "close friends" points to the hidden laptop, and not to a
string.

## 3. Synthesizer verification (`solver/operador_ensinado_2026_09_17/sintese_verificacao.py`, log `sintese/`)

### 3.1 Claimed hits: none
`grep` for `hard|semantic|hit: true` over all the JSONL/JSON/gz of the round returns **one** record:
`familia5_dualidade.jsonl` line 2, `tipo: controle_positivo` — phase 2 opening with `causality`. All
the `hits.jsonl` have 0 bytes; all the `hits_duros` fields are `[]`. There is nothing to reproduce as
a solution.

### 3.2 The padding excess in F5 (family 6) is a real count and is chance
F6's critic measured 684 paddings in 151,200 decryptions in the `F5_shortlist` sub-family (3 materials
of the agent + 4 of his), against 593 expected: z = +3.75, one-sided p 9 × 10⁻⁵, **0/200 null
replicas ≥ 684** (specific null shuffling the characters of the 3,600 candidates, max 670). I
reproduced it from scratch with my own EVP_BytesToKey and PKCS7, decrypting the whole blobs: **684
paddings, 25,200 distinct passwords (without duplicate), per material exactly the agent's numbers
(97/81/104) and the critic's (95/119/104/84)**, per cell 111–118 (uniform), padding lengths 682 × 1
and 2 × 2 (the expected geometric). That is: there is no counting error and no repeated trial; it is
a deviation of +91 over 593 in independent Bernoulli trials. **It is not a signal**, for three
reasons: (a) a correct password produces **one** plaintext, not more paddings in wrong passwords —
there is no mechanism by which a set of wrong keys raises the padding rate; (b) the excess is spread
over 7 materials and 6 cells, without concentration; (c) the round tested on the order of 350
blob×KDF×sub-family cells (30 in F1, 10 in F2, ~40 in F3, 42 in F4-A3, 210 in F4-multibyte, 12 in F5,
~27 in F6), and the maximum of |z| among ~350 normal cells lands at 2.9–3.1; a +3.75 has p ≈ 0.03
corrected by the look-elsewhere of the whole round. It is recorded as the largest padding deviation
observed in the project so far, so that nobody "discovers" it again.

### 3.3 The C5 arm of F4's critic
247,594 `C5_det` records (247,561 `ascii85+hex64`, 33 `ascii85+wif`) without a summary. Decoded:
247,536 give 32 B; tested as privkey in both orders, compressed and uncompressed formats, against the
pubkey of `1GSMG` and the h160s of the two addresses: **0** (9 s). The 33 "WIF" are text sentences
("the private key is 5KJvsngHe…", `dbbi`, the plaintext of phase 2) and do not pass the base58
checksum.

### 3.4 The two-address oracle
`solver/oracles.py` and `G.fast_priv_scan` only compare against the pubkey of `1GSMG1JC9…` (1.256
BTC, spent, exposed pubkey). The second prize address,
`17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa` (3.751 BTC, 45 tx, never spent, h160 only), **had never been a
target** of any privkey sweep of the project. The orchestrator wrote
`oraculo_dois_alvos.py`/`retro_dois_alvos.py` and re-scanned **694,386 distinct plaintexts** of the
whole `_work/` (81,862,702 windows in both orders, planted control found at offset 13): 0. The
critics of F2 and F5 used the two-target oracle; the others did not. This is an oracle correction of
the same kind as the one of 2026-09-17 (nested blob / EBCDIC) and must enter the kit.

### 3.5 Consolidated re-scan of this round (two addresses, two orders)
Collection of every `hex`/`plain_hex` field in 25 files of the round (JSONL, JSON and JSONL.gz,
including the critics' extensions that nobody re-scanned): **1,331,160 distinct blobs (1,083,580 AES
plaintexts + 247,580 of C5 material), 156.9 MB, 231,207,492 windows of 32 B predicted**.
**Result** (the original V4 died in the multiprocessing `spawn` when the parent process ended —
`WinError 87`; redone by the orchestrator with `v4_rodada_dois_alvos.py`, which reuses the `work()`
of `retro_dois_alvos.py`): **231,207,482 curve checks** (every 32 B window in both orders + hex64 +
WIF, compressed and uncompressed pubkey, against the h160s of the two addresses), 25 files, **0
hits**. Log in `orquestrador/v4.log`, result in `orquestrador/v4_resultado.json`.

### 3.6 `first_hint_literal.py` (orchestrator; had no log)
"our first hint is your last command" read as: the first public hint (22/04/2019, the sha256 of
`theflowerblossoms…` = `5ac40783…746f75`) is the `-pass` argument of the last command. 86 materials
(the hash in argument forms, raw bytes, literal command lines, compositions with the neighboring
labels, iterated sha256 1–8) → 217 passwords, 1,302 AES, 0 hits, 5 paddings (expected 5.1). URL
probes (`segunda_porta_sondas.log`): 10 paths `sha256(title+B…)` on gsmg.io → all 404
(`Hello :-)`), control 200 on the phase 0 path.

## 4. What the round corrects in the method (holds for every future campaign)

1. **Padding denominator.** `G.unpad` accepts lengths 1–16, so the probability of a valid padding in
   noise is Σ_{p=1..16} 256^-p = 0.0039216 (≈ 1/255), not 1/256 = 0.0039063. The difference is
   invisible at n = 10⁶ (z ≈ +0.26) and is worth z ≈ +2.6 at n = 10⁸ — F3 measured z = +2.71 vs
   1/256 and +0.14 vs the right value. The band "−1.2 … +2.1" of ENDGAME §3-9 was calibrated at
   720 k and remains valid at that scale; scripts with ≥ 10⁷ trials must use the exact value (the
   6 M calibration of F6's critic gives 0.003894, compatible with both).
2. **The `printable` ceiling depends on the number of paddings.** With ~143 k paddings per 80 B blob
   the maximum by chance is 0.62–0.65 (F3's matched null), not ~0.60; in COSMIC (1,328 B) it is 0.44.
   Real maxima of this round: 0.656 (F3, 80 B), 0.57 (F6), 0.557 (F1), 0.544 (F2/F5). None above the
   ceiling of its scale.
3. **Two-address oracle** (§3.4): `priv_hit` must also compare against the h160 of `17ucy…`, in both
   byte orders.
4. **L83 ≠ L84 in the bits.** `BITS[83] = 00001000110000100110011` (last bit 1). Any script that
   feeds an operator with "the output of `yellowblueprimes`" must generate both.
5. **Oracle tautologies with decoders.** (a) `printable ≥ 0.85` over decoder output is vacuous
   (already known); (b) the *decode* direction of an EBCDIC codec applied to lowercase ASCII text
   falls into the EBCDIC image of a–z by construction and makes `G.ebcdic_sig` fire with zero
   information. F4 generated 48 false candidates that way before correcting.
6. **Nulls with a subsample or a cap must say so.** Two agents (F5-E with `NULL_CAP=2000`, F6 with
   400 candidates per round) published z values of nulls that did not match the described procedure;
   the exact binomial z against the PKCS7 rate is the cheap control that must always accompany the
   empirical null.
7. **Serializations invariant to permutation** (sum of ordinals) cannot enter a word-shuffling null:
   26 % of the "null" passwords of F2's RAB class were identical to the real ones.
8. **"Distinct" coverage is per global set, not per task** (F3: 9.11 M → 8.84 M; F5: 10,920 →
   10,279). The inflation was small in both cases, but the rule stays.

## 5. What was declaredly left out (consolidated)

- F1: non-contiguous groupings of the 23 words of 3.2; the RAB number as a parameter (index,
  transposition, shift) instead of a password; chaining beyond RAB∘z_method.
- F2: transcripts beyond the local `MISC.txt`; 16 window sizes in the 4 occurrences that only the
  critic windowed; compositions of 3+ lines.
- F3: non-round-robin or bit-level interweaving; mixed k; partial inversions outside S0/k ≤ 2; 13
  wires; operand 5 in uppercase (the `o5up` stage, written and not run); whole COSMIC on
  1,704/1,904 tasks.
- F4: codecs on slices (vacuous over alphanumeric); the C5 privkey arm closed by the synthesizer; C6
  of the critic covered by `critico_codecs23` only on the tokens.
- F5: real coordinates of the cover stars (missing input); triples sha(sha‖sha‖sha) and quadruples;
  cuts at the point in digits/codec z; a matched null for X2.
- F6: 315,136 remaining verbatim triples; arities 4–6 outside the short list; glosses/paraphrases;
  items outside the repository.
- All: any path outside `openssl enc -aes-256-cbc -pass pass:` with EVP-MD5/SHA256 (the cipher
  premises, `-K`, `-kfile` and KDF are closed in ENDGAME §4-D and were not reopened).

## 6. What this changes in the map

**Nothing on the frontier.** No family produced a hit, a new structural fact about `dbbi`/`faed` or a
disambiguation of L83/L84. The diagnosis of ENDGAME §6 ("information is missing, not search") comes
out reinforced: six consecutive negatives with a matched null and adversarial verification, added to
the nine of 2026-09-17, leave the stopping rule (five negatives ⇒ wait for input from the creator)
satisfied three times.

What the round **closes or corrects** in `ENDGAME.md` (to be edited by the orchestrator):

| Where | What | State |
|---|---|---|
| §4-C, line "seven intertwined … interwoven" | the recorded coverage was `v3_interleave.py` over 9 roadmap/page tokens, k=1, without inversion/case — it did **not** cover the 7 password-level operands | now covered: 28 sets, k 1–9, policies, inversions, cases, 5 forms, ≈ 255 M AES, 14.6 M privkeys. The line must declare the set |
| §4-C, new line | `matrixsumlist` as the RAB operator (a1z26 → sum \| list) over 184 + 680 objects and the output of `yellowblueprimes` in L83 **and** L84 | closed (≈ 2.0 M AES, 356 k privkeys) |
| §4-C, new line | `lastwordsbeforearchichoice` literal: 5 occurrences of "choice", two spellings, cut blocks, RAB/codec z/compositions | closed (70,340 passwords, two addresses) |
| §4-C, new line | "twenty-three ciphers" as codec: 65 single-byte codecs **collapse into 2 images** over [a-z0-9] in the *encode* direction (3–7 per field counting both directions, §9); 7 multi-byte images covered on the tokens; phases 2/3 without high bytes | closed as a family; structural fact about the space, not about the puzzle |
| §4-C/§4-E, new line | duality: blob as the other's password, halves (all cut points), XOR, complement, stars (proxy), pairs/triples of 51 representations, COSMIC at every 16 B boundary | closed except the real cover |
| §4-C, new line | personal reference by verbatim concatenation: 104 items, arity 1–3 (lowercase complete, verbatim 67.5 %), 4–6 on the short list, 7 materials, separators; 454 k brainwallets | closed within the coverage; gloss not enumerable |
| §3-9 (calibrated noise) | add: padding p = Σ256^-p ≈ 1/255 (z +2.6 at 10⁸); `printable` ceiling 0.62–0.65 at ~143 k paddings/blob; largest deviation seen so far = F5 of F6, z +3.75, reproduced, chance | calibration correction |
| §3-7 (oracle) | add the second address `17ucy…` to the oracle; retro 694 k plaintexts + 1.33 M of this round: 0 | oracle correction |
| §6 | make explicit that L83 and L84 differ in the **last bit** (`…011` vs `…010`) and that the three color selections of L83 (omitting 22/24, 23/24, 24/25) have also already been used as operator input | precision |

**New fact:** none about the puzzle. The new facts are of method (§4) and of map (the "interweaving
of the seven" cell was marked as closed without having been tested on the set that mattered).

## 7. Cells that remain open (decreasing prior; cost at ≈ 150 k AES/s on 18 workers)

| # | Cell | Why it is still worth something | Estimated cost |
|---|---|---|---|
| 1 | **Creator input**: which segmentation (L83/L84) is the intended one; what "zeroed out" zeroes; how `matrixsumlist` consumes the residue | it is the only lead (ENDGAME §6); everything simple about the residue already gave zero; the creator said the answer is on a hidden laptop | 0 of computation; daily watch already scheduled (`gsmg-monitor-pistas`) |
| 2 | `dbbi` (b/g tokens) as the sha256-hex **password** of SMALL under the 16! bijections | the privkey reading already gave 0 over the 16! (ENDGAME §4-B); the password reading is its sibling and the kernel is validated | 132 h of GPU per variant; 4 variants ≈ 22 days (`solver/gpu_aes16_dbbi_hex/launch.py`) |
| 3 | F3: operand 5 in uppercase (`THEMATRIXHASYOU`) and whole COSMIC on the remaining 1,704 tasks | mechanical gaps of an already-closed family; low prior, minimal cost | ≈ 30 M AES ≈ 4 min; COSMIC ≈ 30 M AES of 1.3 kB ≈ 15 min |
| 4 | F6: 315,136 remaining verbatim triples; arity 4 over the whole inventory | the phases' grammar is the only one the puzzle used; but the atlas's explicit bet (short list) already fell | 5.7 M AES ≈ 1 min; arity 4 ≈ 96⁴ × 18 ≈ 1.5 billion AES ≈ 3 h |
| 5 | F1: **non-contiguous** groupings of the 23 words; RAB as a transposition/index parameter | the operator is the creator's only explicit demonstration; but all direct readings gave zero | 2²³ subsets × 11 × 10 ≈ 1 billion passwords ≈ 5.5 billion AES ≈ 10 h; as a parameter: undefined |
| 6 | F2: missing window sizes in the 4 occurrences; jaced.com transcription | mechanical closure; requires network for the transcription | ≈ 25 k passwords ≈ 150 k AES ≈ seconds (+ download) |
| 7 | F5: real coordinates of the two stars of the *Cosmic Duality* cover; quadruples of the 51 representations | ".... That is very specific" (2022-12-11) about the cover was never materialized because there is no scan in the repository | obtain the image (input); quadruples 51⁴ × 2 × 6 ≈ 81 M AES ≈ 10 min |
| 8 | Inherited from ENDGAME §5/frontier: AES arm of the 256-bit selection of `faed`; ordered concatenation of 7 of the 16 b/g tokens (P(16,7) = 57.7 M, 0.4 % covered) | low prior; both without a positive hint | ≈ 20 M AES ≈ 3 min; 57.7 M × 12 ≈ 692 M AES ≈ 1.3 h |
| 9 | F3: non-round-robin interweaving, in bits, mixed k; 13 wires | ill-defined or unreachable space (13! = 6.2 billion orders ≈ 75 billion AES ≈ 6 days) | from hours to weeks; very low prior |
| 10 | F4: codec on slices; F6: gloss/paraphrase | spaces not enumerable by a mechanical rule | undefined |

None of these cells, alone, justifies reopening a campaign without item 1. What the project can do at
zero cost is keep the watch (site, Telegram, Reddit) and the corrected kit (§4), so that the first new
input from the creator is tested the same day with the full oracle.

## 8. Scripts and logs of this round

| Script (`solver/operador_ensinado_2026_09_17/`) | Log (`_work/operador_ensinado_2026-09-17/`) | Role |
|---|---|---|
| `rab_a1z26.py`; `critico_rab.py`; `critico_rab_a1z26.py`; `critico_rab_l83.py` | `rab_a1z26/`, `critico_rab/`, `critico_rab_a1z26/` | F1 agent, two critics, L83 addendum |
| `familia2_lastwords.py`; `critico_familia2.py`; `critico_familia2_dois_alvos.py`; `TRANSCRIPT_ARQUITETO.txt` | `familia2_lastwords/`, `critico_familia2/` | F2 |
| `familia3_entrelacamento.py`; `critico_familia3_entrelacamento.py` | `familia3_entrelacamento/` (summary.json, paddings.jsonl.gz 60 MB), `critico_familia3_entrelacamento/` (run.log, 2 gz) | F3 |
| `familia4_codecs.py`; `critico_familia4_codecs.py`; `critico_codecs23.py` | `familia4_codecs/`, `critico_familia4_codecs/` (66 MB), `critico_codecs23/` | F4 |
| `familia5_dualidade.py`; `critico_familia5.py`; `critico_familia5_verificacao.py` | `familia5_dualidade/`, `critico_familia5/` | F5 |
| `familia6_referencia_pessoal.py`; `critico_familia6.py` | `familia6_referencia_pessoal/`, `critico_familia6/` (≈ 230 MB of paddings in hex) | F6 |
| `oraculo_dois_alvos.py`; `retro_dois_alvos.py`; `first_hint_literal.py` | `orquestrador/` | two-address oracle, retro, probes |
| `sintese_verificacao.py` | `sintese/` (sintese.jsonl, v4_por_arquivo.json, v4_run.log) | this synthesis (§3) |

## 9. Orchestrator addendum: final critics, V4 and kit

The workflow's critics of F1, F3 and F4 fell to a network failure (`ENOTFOUND`) on resumption. The
orchestrator relaunched them as standalone agents, with the same script (reproduce, audit the oracle,
null, look-elsewhere, complete, re-scan against the **two** addresses). All three gave
**CONFIRMADO_NEGATIVO**. Their own reports in `critico_rab_final/`, `critico_codecs_final/` and
`critico_sete_final/`.

**F1 (RAB), `critico_rab_final.py`.** Byte-for-byte recount of the agent (9,722 passwords, 58,332
AES, 10,994 privkeys, paddings per cell identical). Corrections: (i) `critico_rab.py` said it tested
"both addresses" but called `O.check_privkey`, which only tested `1GSMG` — **false claim**, redone:
253,159 unique privkeys of the four rounds against both h160s, 0; (ii) the 23 bits of the markers had
always been read as decimal digits, never as a **binary integer** — closed (L83/L84 × polarity ×
order, 56 passwords, 64 privkeys, 0); (iii) "184 objects" are 152 distinct under the operator and
"10 forms" are 8 (the deduplication already absorbed the redundancy; the totals are right); (iv) the
previous critic's `critico.jsonl` is truncated with NULs, and the null of the extension of 219,630
passwords never ran — run now, 100 replicas, z −2.24 … +0.52. Look-elsewhere against the exact
binomial 1/255 over 30 sub-families: largest |z| 2.23 (a deficit), Šidák p = 0.54. Verified union of
the four rounds: **230,506 passwords, 1,383,036 AES**. Re-scan of 5,306 unique plaintexts: 5,032,084
windows, two targets, 0.

**F4 (codecs), `critico_codecs_final.py`.** cp273 control reimplemented character by character,
without the agent's tables: a–z = 1,000 under cp273 and 0.000 in the 57 non-EBCDIC. Corrections:
(i) the collapse "65 codecs → 2 images" holds only in the *encode* direction; in both directions
there are 3–7 images per field; (ii) the A1 numbers of the JSON (53,573 / 95 files, z +3.14) are from
an earlier run — the final one gives z −0.27; the +3.14 was a maximum statistic without
look-elsewhere; (iii) 323,591 records of the final corpus came from critics' logs, not new material;
(iv) **oracle gap**: the agent's hard oracle over the translated output returns `None` for the known
positive (field 3 of 3.2 in cp273 is Beaufort, not English), so "699 firings, 0 hard" did not exclude
a 3.2-like segment. Closed by auditing the 699 one by one with Beaufort/`THEMATRIXHASYOU`: best
reading of 8 letters, p = 0.013 in the maximum null (the null produces the same), 0 hard. Census of
22 multi-byte codecs (CJK, ISO-2022, HZ, UTF-7/8): no image beyond the 7 UTF ones already swept.
Re-scan of 3,761 plaintexts: 2,903,074 windows, two targets, 0.

**F3 (interweaving), `critico_sete_final.py` (+ Go for the COSMIC windows).** The agent's z = +2.71
is **proven** a denominator artifact by the padding-length histogram of his own log (427,022 × 1,
1,676 × 2, 8 × 3 against 426,937.5 / 1,667.7 / 6.5 expected; χ² 0.4 with 3 df): against 1/255, z
+0.14; corrected for the duplication of materials, +0.138. Cells blob × KDF × form: χ² 13.4 with 11
df, p 0.34. New coverage: **o5up** (operand 5 as `THEMATRIXHASYOU`, the README's spelling) —
2,513,880 passwords, 30,166,560 AES, z −1.48, 0; **whole COSMIC regenerated** on the 1,904 tasks (the
agent only logged 64 B): 36,432,000 AES reproduced byte for byte, 143,225 identical paddings, 371.5 M
windows of 32 B, 0; privkeys on both keys: 9,108,000 + 2,513,880 = **11,621,880**, 0; re-scan of
983,620 plaintexts (84,562,790 windows, integrity 100 %), 0. Orchestrator verification at the source:
the historical interweaving
(`_work/frontier_2026-09-17/rodada1_scripts/critic/v3_interleave.py`) used the nine tokens
`yellowblueprimes, matrixsumlist, lastwordsbeforearchichoice, yinyang, thispassword, enter, sha256,
anstoo, ourfirsthintisyourlastcommand`, k ∈ {2,3,4,5,7} permutations, without inversion, case or
blocks — empty intersection with the seven password-level operands. The map correction of §6 is
confirmed.

**V4** (§3.5): 1,331,155 distinct blobs, **231,207,482 checks, 0**.

**Kit corrected in this round.** `solver/oracles.py` gained `PRIZE_ADDR_2`, `TARGET_H160_2`,
`PRIZE_ADDRS`, `TARGET_H160S`; `check_privkey` and `check_mnemonic` compare both addresses;
`G.fast_priv_scan` compares the h160 of both pubkey forms against both targets and keeps the old
return (3-tuple), and the kit's self-test gained a planted control for the new path.
`python gsmg_common.py` and `python oracles.py` pass.

**Final totals of the round, adding the redone critics** (order of magnitude; each exact number is in
the family's report): ≈ 355 M real AES decryptions, ≈ 30 M direct privkeys, ≈ 1.1 billion windows of
32 B, of which ≈ 600 M against the two addresses. **Zero hard hits.**
