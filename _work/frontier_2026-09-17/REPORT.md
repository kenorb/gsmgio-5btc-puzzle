# Session 2026-09-17 — community frontier refuted, two multi-agent rounds and the oracle fix

**No final password. No privkey. The prize remains untouched** (`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`,
1.25635374 BTC, 126 tx, empty mempool on 2026-09-17).

This session did three things, in this order: (1) tested with a hard oracle the latest claims from the
community (issues #99, #108, #110, #111 of the original repository, Jul–Sep/2026); (2) attacked, in two
multi-agent rounds with an adversarial critic, nine families that the records marked as not
covered; (3) discovered and fixed an oracle hole that ran through all previous campaigns.
Everything below is reproducible from the scripts preserved in this folder.

## 0. Integrity of the attacked data

- `dbbi`, `faed`, SMALL and COSMIC from the README are **byte for byte** those of the live page
  `gsmg.io/89727c…` (downloaded in this session; `Last-Modified` 2026-08-15 23:16:42, unchanged).
- Site root: sha256 equal to the 2026-09-08 capture. No new puzzle bytes.
- Kit `gsmg_common.py`: self-test green (BTCSEED, z-method, spiral, checkerboard 3.2.2, KDF).

## 1. Community claims (Jul–Sep/2026) — all fall

Script: [`solver/verify_community_claims_2026_09.py`](../../solver/verify_community_claims_2026_09.py).

| Issue | Claim | Result |
|---|---|---|
| **#108** ("[SOLVED] two typos in the SMALL blob") | the page would have `R` at position 18 and `k` at 51 of the base64; correcting to `J`/`s` the blob would open | **REFUTED with character precision.** The published blob (live site, README and 6 captures) **already** has `J` at 18 and `s` at 51 and **already** has the salt `3ab585348552415d` that the issue calls "corrected". Nothing was changed; the "decrypt" is the known Chain1, which opens only under EVP-**MD5** with pad `0x01` and ASCII 0.38 (false positive), and does not open under EVP-SHA256, the KDF of all authenticated blobs. |
| **#111** (FirstHalf/BetterHalf/`Reduction(SOURCE_4)`) | `gros_decrypted.bin` (2432 B) would give FH = `8048c428…`, `gros[1161:1177] = 3be6ecf1…` | **NOT REPRODUCIBLE.** 2432 is exactly the size of the **ciphertext** of phase 3.2; no published blob can yield a 2432 B plaintext (it would require ct ≥ 2448). Using the community cosmic (1327 B) the values do not match. The 5 openings with valid padding under `sha256^k("theseedisplanted")` are noise (ASCII ≈ 0.38). `SOURCE_4` is just the 2nd base64 line of the SMALL. |
| **#110 / #99** (12 addresses extracted from `cosmic_decrypted.bin`) | `CC[X*32+16:X*32+32] ‖ BE32(X)` → P2PKH | They operate on the same 1327 B community cosmic of the community chain, whose opening was never authenticated (pad `0x01` + MD5 + constructed mask). The addresses are not the prize. |

Consequence: the external "new input" of 2026 does not move the map. The frontier remains
decoding `dbbi`/`faed` → password(s) → opening SMALL/TAIL32/COSMIC.

## 2. Round 1 — six uncovered families (6 agents + critic)

Each agent wrote the hypothesis in prose before coding, used the kit and the hard oracle (privkey vs
on-chain pubkey; plaintext ≥ 85 % ASCII or WIF/hex64), ran a matched positive control and null.
Raw result in `rodada1_resultado_bruto.json`; scripts in `rodada1_scripts/`; logs in `rodada1_logs/`.

| Family | Hypothesis (summary) | n_tests | Critic's verdict |
|---|---|---|---|
| TAIL32 by board | the phrase "Raising the stakes… on a sad board but as wide as the first one seen" is a board specification (width 14/8, Polybius without escapes) for the TAIL32 password material | 21,244 passwords / 127,464 AES | **CONFIRMED NEGATIVE**. The phrase is self-descriptive of the 3.2.2 board (8 useful cells, 2 dead). The `.`-at-8-and-22 (distance 14) is forced by the 8+10+10 layout, it is not a clue. |
| 256-bit selection of `faed` | principled subset of positions (primes, colored, `g`/`i`, multiples, pairs i/i+285) materialized as raw key | 3.77 M privkey + ~17 k AES | **PARTIAL NEGATIVE**: closed on the privkey arm (the right arm for "regular private key"); AES arm ~200× thinner and denominator misreported. |
| Color as selector over `dbbi` at primes (24 = 24) | the 24 symbols of `dbbi` at prime positions aligned with the 24 colored cells; color = zero/flag/bit | 2.73 M + 724 k AES | **CONFIRMED NEGATIVE** (padding z +1.02 and +2.23, within calibration). |
| Yin-yang inversion / "Infrared" | complement of the matrix, blue↔yellow, color channels as numbers | 945 k AES | **PARTIAL NEGATIVE** — but it brought the only new fact of the round (see §4). |
| "our first hint is your last command" as grammar | composition (first hint × form × last openssl command × form × order) | 7.34 M AES | **CONFIRMED NEGATIVE**. Trailing `\n` in the password refuted on openssl 3.5.7; `enter` inside the base64 refuted structurally (110 B CT). |
| "SEVEN INTERTWINED PASSWORDS" literal | 7 components named by the puzzle by concatenation, XOR of sha256, chained sha256 (+ round-robin interlacing, run by the critic) | 6.68 M + 2.40 M AES | **CONFIRMED NEGATIVE**. "23/16/7" have no objective referent in the data (inventory of ~30 counts). |

Independent calibration by the critic (720 k random passwords): padding z per sub-family between
−1.2 and +2.1 is normal noise; maximum `printable` by chance ≈ 0.60 (p99.9 = 0.53). All the
`best_readable` of the round (0.47–0.61) fell under that ceiling.

## 3. Round 2 — the three second rounds the critic prioritized (3 agents + critic)

Raw result in `rodada2_resultado_bruto.json`; scripts in `rodada2_scripts/`; logs in `rodada2_logs/`.

### 3.1 Ciphertext montage × historical corpus — **REFUTED, full coverage**

The only hypothesis that, if true, would rescue all previous negatives: the binary `enter`
between the two base64 lines of the SMALL would mark a reordering of the 5 CT blocks.

- Corpus regenerated with the collector of `tail32_history.py`: **466,310 base passwords → 1,272,149 forms**
  (identical to the 2026-09-02 run; TAIL32 identity class reproduces the 9,967 paddings bit for bit).
- **Complete** coverage: 120 permutations × 4 salt/CT combos (SMALL↔TAIL32 crossed) × 2 KDF ×
  1,272,149 forms = **1.22 billion logical tests**, realized as 203.5 M padding checks
  (trick: in CBC the padding of the last block depends only on the pair (last, previous) → 20 classes per key).
  797,172 survivors → 12.75 M decrypted montages with the extended oracle; 339.5 M 32 B windows
  swept for privkey.
- Controls: real phase 2 (41 blocks) shuffled → the pipeline recovers the **exact** order and the plaintext;
  synthetic 5-block blob → a single semantic permutation = the true one; wrong password → 0.
- Null: 100 replicas × 60 k random forms; real rate 0.0039165 vs 1/255; max |z| per class 2.57,
  below the null's mean (2.91).
- **The critic went further**: **per-block** oracle (`critic2/blockscan.py`), agnostic to IV, order and
  padding — it counts, among the 25 candidates `D_i⊕iv` and `D_i⊕C_j`, how many are 100 % clean; the right key
  gives ≥ 4 regardless of the IV. Whole corpus, **10,177,192 key×CT pairs: 0 with ≥ 2 clean**
  (expected by chance 7e-5), 49 with 1 (expected 54.1).

**Hard conclusion:** the ~700 k historical negatives are negatives of **password**, not of montage,
for any block order and any IV. The `enter` is not a reordering mark.

### 3.2 Color numbers as parameter + cell 163 as pointer — **CONFIRMED NEGATIVE**

479/484 (sums of the primes < 91 per color), 22, 5, 963, 9, 15, `3F48CC`, `FFF200`, 47, 54, 101 as
width/rotation/decimation over `dbbi`/`faed`; 163/102/72 as key-window start and "half/better half" cut;
15 URL variants with the blue bits zeroed ("zeroed out" where the colors are — never run before). 21,997 passwords, 132,252 AES, 986,874 privkey checks, 100 null replicas:
everything within the null (z −1.59 to −0.43). The critic also closed 163 as pointer on the **192 bits** of the
spiral (140 passwords, 0). Neither the agents nor the critic claim statistical significance for 479/484
(p = 0.43 after look-elsewhere); it was run because of the hint's text.

### 3.3 Re-run of the six families with the extended oracle — **CONFIRMED NEGATIVE**

The 66,945 plaintexts with valid padding of round 1 (66,933 + 12 from the `-K` path never counted)
were regenerated with **identical** per-script counts and swept by: `Salted__`/`U2FsdGVk`
(nested blob — what "SIXTEEN ENCRYPTIONS" predicts), pure base64, privkey at every 32 B window
(33 M windows), hex64/WIF, `sha256(plaintext)`/`sha256d` as privkey, and `Salted__` at **any**
offset. **71,409 unique plaintexts: 0 on everything.** Maximum `printable` 0.608. The 9,967 historical plaintexts
of 2026-09-02 (`tail32_history.jsonl`) received the same retroactive sweep: 0.

## 4. The only new fact and the kit fix

- **`#FEFEFE` is a whole cell** (25×25 px, deliberate color, exactly 625 px in three identical captures),
  not "a pixel". The image has **25** marks, not 24: 15 blue + 9 yellow on the 8k+7 frame (LSB of each byte of the URL) **plus** the cell (7,4) = spiral index 163 = byte 20, bit 3 — the
  only mark outside the verification frame. This weakens the pairing "24 primes < 91 = 24
  cells" on which several families relied. As a pointer (symbols and bits), it is already closed (§3.2).
- **Oracle hole fixed in `gsmg_common.py`**: `nested_blob(p)` (True for raw `Salted__` or
  base64 `U2FsdGVk`; 0 false positives in 200 k random) entered `semantic()`;
  `try_password_all()` now sweeps privkey at every valid padding and returns the plaintext in `hex`
  (before, plaintexts were discarded and could not be swept retroactively).
- **`checkerboard_encode()`** (exact inverse of `checkerboard_decode`, validated against the 149 digits
  of phase 3.2.2) entered the kit with an assert in the self-test. It allows re-encoding any text on
  any board to generate numeric material.
- Reusable by-product: corpus of 71,409 unique plaintexts with valid padding
  (`rodada2_logs/rerun_ext__*`); any future oracle can be tested on it in ~90 s.

## 4b. `dbbi` as hex private key under bijection: the 16! bijections exhausted (0 hits)

The strongest structural signal of the page is that `dbbi` (91 symbols), tokenized with `b` and `g`
as prefixes, gives **64 tokens of 16 types** (p = 0.05 % under a count-preserving null): the exact
shape of a 32-byte hex key. Until now only 7 "natural" token→digit maps had been
tested (2026-09-08). This round exhausted **all 16! = 20,922,789,888,000 bijections**, on the two
readings the creator authorizes — "Regular Bitcoin Private key" and "brute forcing might be required" —
using the linearity of the key in the tokens:

`d = Σ_t π(t)·W_t (mod n)`, with `W_t = Σ 16^(63−j)` over the positions `j` of token `t`, hence
`pub = Σ_t π(t)·(W_t·G)`. Meet-in-the-middle on the curve group: side A = 7 tokens (57,657,600
sums, table sorted by x-low64 + 2³²-bit bitmap, 14 s), side B = 9 tokens (4,151,347,200
leaves × 2 signs, one Jacobian addition per leaf, Montgomery batch inversion, 20 CPUs,
~15 min per order). Each 64-bit collision is reconstructed into π, converted to `d` and verified
by `d·G == pub`. Code: `solver/mitm16_dbbi_hex/` (Go + dcrd/secp256k1; `make_config.py` generates the
weights and the control).

| Run | Target | 64-bit candidates | Verified | Time |
|---|---|---|---|---|
| **Control** (planted random bijection, seed 163) | pub of the planted key | **1** | **1 = the planted key** `b06a811c…773c`, identical π | 915 s |
| `fwd` (digit 0 = 1st token) | prize pub and −pub | 0 | 0 | 971 s |
| `rev` (inverted digits) | same | 0 | 0 | 895 s |
| `byterev` (inverted bytes) | same | 0 | 0 | 923 s |
| `byterev_swap` (inverted bytes, swapped nibbles) | same | 0 | 0 | 929 s |

Coverage: 4 orders × 2 signs × 16! = **1.67 × 10¹⁴ logical keys**, exhaustive (not sampled).
Expected false collisions by chance ≈ 0.013 per order; observed 0. **Verdict:** under the
`b/g` tokenization, `dbbi` is **not** a hex private key under any bijection, in any
of these orders. The sister reading — `dbbi` as **password** sha256-hex of the SMALL (the page says `shabef`
= sha256 right before the blob) — has no linear structure and requires brute-force AES over the same 16!
bijections: the OpenCL kernel was built and validated end to end (`solver/gpu_aes16_dbbi_hex/`,
controls A and B exact, nested blob included), but yields 44 M/s sustained on this RTX 5060 →
**132 h per variant**; it was not launched (user's decision; `python launch.py` resumes from checkpoint).

## 4c. Premises round: cipher, `-pass file:`, spectrum, Unicode, byte forensics (0 hits)

At the user's request ("without following the community, try different paths"), five agents
questioned premises no campaign had touched, instead of decoding `dbbi`/`faed`.
Raw result in `rodada3_resultado_bruto.json`; scripts in `rodada3_scripts/`; logs in
`rodada3_logs/`. The critic reproduced each chain with the kit and with the real `openssl` 3.5.7.

| Premise attacked | Coverage | Result |
|---|---|---|
| **The cipher is aes-256-cbc** (the `Salted__` only proves `-pass`) | historical corpus of 1,272,149 forms × 3 blobs × 16 ciphers/modes (aes-128/192/256-cbc, ecb, cfb, ofb, ctr, chacha20, bf, des-ede3, cast5, rc2, camellia, seed, idea, sm4) × 2 KDF = **122,126,304 tests**; per-cipher control with the real CLI (32/32) | 0 hits; 359,520 paddings vs 359,194 expected; max |z| 2.95 within the null's envelope (2.99); stream: max printable 0.675 vs 0.65 of the null |
| **The password is typed text** (`-kfile`/`-pass file:` uses the 1st line of a FILE) | 89 public files (site, archive, Wayback, Decentraland), 138 PNG chunks and ID3 frames, 934 materials, 7 "1st line" readings validated against the real `openssl`, digests of the bytes; plus 128,345 lines of 57 text files → **127,842 forms, 767,052 decryptions, 64,653 privkeys** | 0 hits; paddings in the null (z < 1.6). Every PNG gives `\x89PNG`; the TTF font is rejected (1st line starts with NUL) |
| **"Infrared" is a theme, not an operation** (a–i ↔ IR, R, O, Y, G, B, I, V, UV; values in nm/THz; `len(faed)=570` = yellow in nm) | 13 named tables + 1,152 combinations, 4 orders, IR/UV zeroed or not, lists/sums/z-method → **11,879,120 tests**, null of 100 shufflings | 0 hits; 39,310 paddings vs 39,311 expected; everything within ±1.4σ |
| **The password is ASCII** (☯, trigrams, 陰陽/阴阳/太極/음양, taijitu, creator's emojis, UTF-8/UTF-16, NFC/NFD, combinations with the tokens) | agent died at 3.6 %; the critic completed it: **223 bases, 754,446 unique passwords, 4,526,676 AES, 266,108 privkeys** | 0 hits; z +0.55; max printable 0.595 |
| **The authentic plaintexts hide something in the bytes** (phases 2, 3, 3.2; HTMLs) | every byte outside ASCII, whitespace/Bacon, trailing, BOM/zero-width, line structure, the raw EBCDIC segment, Architect typos as password (630 bases × 6 forms) → **8,537,880 tests** | 0 exploitable anomalies: only CRLF and the EBCDIC segment; the segment is an exact cp273 bijection of a–z; the SalPhaseIon `enter` is inline in a single 2,149 B line |

**Real methodological finding (forensics):** the authentic plaintext of phase 3.2 has `printable` 0.589
because of the EBCDIC segment and **was discarded by the historical oracle as noise**. The kit gained
`ebcdic_sig()` (fraction of bytes ≥ 0x80 in the cp273 image of a–z; real ≈ 1.0, maximum in noise 0.46)
inside `semantic()`. The critic re-swept **431,164 plaintexts** with valid padding of this round
with that signature: 0.

**Visual inspection (orchestrator):** footer QR = URL of the address on blockchain.com; uniform
red band (the 15 white pixels are the image's last column); uniform alpha; matrix with
exactly 5 colors; rabbit = simple pixel-art; endorsed cover = yin-yang of star fields with
one white star and one yellow one. HTML of the final page: title, two `<h1>`, two `<textarea>`,
nothing else.

Conclusion of this round: the chain "text password + `openssl enc`" is exhausted in the three dimensions
(password, cipher, KDF) for all public input. Left out, with low priority: `aria-256-cbc`
(only via ctypes in libcrypto), the cipher × KDF product outside MD5/SHA256 on the 15 new ciphers, rc4 and
simple des, Wayback captures of images (CDX down).

## 4d. New lead from the 17/09 export: `dbbi` segmented by markers at the primes

The user gave the parallel agent a Telegram export up to 17/09 (1,209 messages, none from the
creator). In it, the community atlas (Doober, 15/09) carries a rule that **I reproduced and verified**:
numbering the logical positions of `dbbi` from 1, at a **prime** position one consumes `b` or `be`
from the physical text, at the others one symbol, and full consumption of the 91 symbols is required. There are exactly
**two** segmentations (L83 and L84, which differ only in the final `e`) and **0 in 20,000 shufflings**
preserving counts. In L84: 23 primes, **16 `b` + 7 `be`**, the Architect's numbers
("twenty-three ciphers, sixteen encryptions and or seven intertwined passwords"). The 23 types
(b=0, be=1 → `00001000110000100110010`) coincide position by position with the colors of the 25 events of the
matrix in spiral order (`BBBBYBBBYYBBBBYBBYYBWYYBY`, #FEFEFE counted as blue) omitting events
22 and 25: it is the `yellowblueprimes` step of the roadmap. L84 residue (61):
`difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeeae`.

Quick orchestrator tests on the residue, all negative: base 10 (a=1) and base 9 (a=0) →
bytes, reversed; each letter alone as zero; `matrixsumlist` keystream (rows, columns, both,
101; add/sub; mod 9/10) → bytes/decimal; raw residue/sha256 as password; all exact grids of the
residue and of the 84 tokens (markers = 0/2/5/25) against the matrix sums (no equality; the
residue sums 337, the matrix 101); "column j = letter j of the label" on 7×13/13×7 and 15×38/38×15 (no
identical group for repeated letters; mod 9 coincidences at the null level). The campaign over the
residue (classic decoders on the residue, the rule applied to `faed`, structural `matrixsumlist`,
markers/omissions) is recorded below.

**Campaign over the residue (4 agents + critic; scripts in `solver/primos_2026_09_17/`,
raw in `rodada4_resultado_bruto.json`):**

| Family | Coverage | Result |
|---|---|---|
| Classic decoders on the residue/logical sequences | checkerboard (all escapes 1–9 and 0–9, 27 alphabets), Polybius/Bifid 3×3, a1z26/a0z25, bases 9/10→26/27/36/58, indices in 3 texts; 23,114 configurations × 200 paired shufflings; top-20 per family as password/privkey | 0; counts of p<0.005 = expected by chance |
| The rule applied to `faed` | 4,248 variants (81 pairs, free suffixes, triples; primes 1/0-based, from the end, composite, physical) + 459 over pairs + 810 after keystream | **none** segmentation; largest segmentable substring 18/570 |
| Structural `matrixsumlist` | residue in the 0/1/colored/prime cells of the matrix → sums; sums of all grids; matrix sums as reading order; 60/61 as parameters → 48,508 passwords, 291 k AES, 81 k privkeys | 0; no list equals the matrix sums |
| Markers and omissions | events 22/25 as parameter/password; 23 bits as selection/XOR/permutation/number; 16/7/23 as partitions, XOR-of-sha256, iterated sha256; `be` primes as indices → 209 k tests | 0; 834 paddings, printable ≤ 0.532 |
| Grammar of phases 2–3.2 (orchestrator, suggested by the critic) | ordered concatenations of 1–3 tokens (roadmap, residues, bits, sums, URL) × separators × case → **60,005 base passwords**, 180 k forms × 3 blobs × 2 KDF, 120 k privkeys | 0 |

**Critic (reproduced everything):** segmentation specificity = **1 family in 2,925 rules**
(letter × suffix × 11 position schemes × logical/physical counter), 0/5,000 in the rule's null and
0/1,000 in the familiar null; "First or zero" with base 0 **kills** the segmentation. Bits ↔ matrix
colors: only the spiral order matches, **familiar p 6.3 × 10⁻⁴**, but both segmentations (L83/L84)
match, so the colors **do not disambiguate** and carry no information beyond the segmentation itself.
Re-sweep of the 4,384 distinct paddings of the round with the full oracle (including nested
chain: each plaintext as password): 0. Residue as periodic key over `faed` (287,496
segmentations attempted): 0. **The 61-symbol residue is indistinguishable from i.i.d.** (χ² p 0.11,
autocorrelation p 0.20, bigrams p 0.67), which kills textual decoding by construction.

**Methodological finding (second of the session):** `solver/scorer.py` is contaminated by the Telegram
corpus and learned the quadgrams of `dbbi` itself (DIFH = −5.13, GEHH = −4.49 vs
THEQ = −4.06); the identity reading of the residue scores z = +6.9 with it and z = 1.48 (p 0.07) with the
clean scorer (`clean_scorer.py`). Every historical `english_score` over outputs rich in a–i is
inflated and must be re-read with the clean scorer.

**Lead verdict:** as a structural fact, alive and intentional (the author inserted `b`/`be` at the
primes). As a path to the password, exhausted with the current input: it is unknown which segmentation
(L83/L84) is intended and what "zeroed out" zeroes; without that, every new decoder over an i.i.d. residue is spend without priority.

## 5. What was explicitly left out

- Candidates of rounds 1 (~17 M passwords, not logged) × CT montage with the `blockscan`
  (~10 min); low priority — the hypothesis has no positive hint at all and fell with full coverage
  on the historical corpus.
- AES arm of the "256-bit selection" family (the privkey arm, which is the right one for the target, is closed).
- Ordered concatenation of 7 over the 16 b/g tokens of `dbbi` (P(16,7) = 57.7 M orders; 0.4 % covered).
- Nested encryption with `openssl -nosalt` (without a header there is no oracle; untestable by construction).
- `dbbi` (b/g tokens) as **password** sha256-hex of the SMALL under the 16! bijections: kernel ready and
  validated, 132 h of GPU per variant (fwd/lowercase/SMALL); reverse, uppercase, TAIL32 and COSMIC
  are only parameterization. Not launched.

## 6. Endgame state after this session

Nine consecutive negative families in two days, ~40 M AES decryptions + ~1.3 billion logical
montage tests + ~350 M privkey windows, all with matched null and independent adversarial verification,
and the three latest community claims refuted with character precision. The project's stopping rule
(5 negatives with null ⇒ wait for new input) is satisfied with room to spare.

The bottleneck remains **information, not search**: the roadmap `yellowblueprimes → matrixsumlist →
lastwordsbeforearchichoice → yinyang` is the only thread, and the creator himself (2026-07-12) said that
"close friends have the best chance… NOTE: that is a hint" and that the answer is on a hidden
laptop. Without a **new** password or operation from the creator, re-testing corpora against oracle,
montage or parameter variants is exhausted.
