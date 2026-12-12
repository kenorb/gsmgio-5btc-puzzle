# GSMG.IO 5 BTC puzzle — verification record (2026-12-10)

Hands-on verification of the claims gathered in the 2026-12-10 fork/issue
sweeps. Every check below was run locally against primary artifacts; the
oracle used is the catalog's certified `tools/oracle.py` (selftest passed
2026-12-10: address half, AES half, MD5-fails-where-SHA-256-succeeds).

## 1. BESCLLC's `yellowblueprimes` decode — VERIFIED as a token decode (not a key)

Claim: yellow=9, blue=15 → primes≤9 sum 17, primes≤15 sum 41 → `(-41,-17)`.

- Colour census (centre-sampled 14×14 cell centres of `assets/phase0-assets/puzzle.png`,
  1048×1556, top square region): **BLACK 87 / WHITE 85 / BLUE 15 / YELLOW 9**
  — exact match to BESCLLC's counts. (The #106 majority-colour audit's
  86/86 differs only on the rabbit-overlap cell, row 8 col 7 1-based.)
- Prime sums: 2+3+5+7 = 17; 2+3+5+7+11+13 = 41. Exact.
- The coordinates are **creator-published**: the 2020-02-20 hint is a
  Decentraland screenshot at `-41,-17` (hints repo README, §2020-02-20).
- **Verdict**: the creator token `yellowblueprimes` (2023-02-23 binary hint)
  decodes to the Decentraland coordinates. It is an *instruction* pointing
  back at the 2020 hint — **not a private key**. Earlier TODO wording
  ("verify key `(-41,-17)` against the planted addresses") was wrong and is
  corrected. The decode validates the *method* (colour counts + primes) that
  AppleLamps' construction extends.

## 2. AppleLamps-puzle's yin-yang milestone — ALL FIVE ARITHMETIC CLAIMS VERIFIED

| # | Claim | Result |
|---|---|---|
| a | 24 coloured cells in spiral order = `BBBBYBBBYYBBBBYBBYYBYYBY` | **exact match** (down-first counterclockwise spiral, centre sampling) |
| b | consecutive primes 2..89 assigned in order: Blue = 484, Yellow = 479 | **exact** (484 − 479 = 5, and 5 is itself a blue-list prime) |
| c | zeroing the blue prime 5: 479 = 479 | **exact** |
| d | zero-based offset 479 of the A–Z Architect plaintext = the `P` of `PRIVATEKEY` | **exact** (`az[479:489] == "PRIVATEKEY"`; A–Z length 1539; 479 is prime) |
| e | Fresco quote: 23 words, 140 chars punctuation-stripped; passport-date XOR `F73D92 ^ A94021 = 5E7DB3` = 23 bits / 16 ones / 7 zeros | **exact** / **exact** |

**Verdict**: a genuine structural hit — the creator's 2023 token vocabulary
(`yellow blue primes`, `matrix sum list`, `zero out`, `yinyang`) reads off the
primary artifacts with no free parameters except the conventions AppleLamps
themselves flag (consecutive-prime assignment, zeroing semantics, zero-based
indexing — "clue-driven conventions"). **It produces no key by itself**: the
output is a balance and an offset (the Architect plaintext's own "PRIVATE
KEY" phrase — which every solver already knew was there). The offset-479 =
Yellow-sum coincidence is the strongest single fact; whether it is design or
the ~1/1539 look-elsewhere effect of a fitted reading is exactly the
author's fitted-vs-authenticated distinction. Their associated claim of a
**second door branching from the first image** (creator stated 5×, pointing
at `assets/phase0-assets/follow_the_white_rabbit.png`) is the actionable part.

## 3. The #128 MD5 chain — REPRODUCED END TO END; both 80-byte locks OPEN

Reproduced locally from primary blobs (`assets/salphaseion-assets/salphaselon_blob.txt`; the phase 3.2
trailing blob; `AppleLamps-puzle/fresh-start/ciphertexts/salphaseion_cosmic.b64`):

| Step | Construction | Result |
|---|---|---|
| Chain1 | small SalPhaseIon blob, password = five tokens concatenated raw (`matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist`), EVP-**MD5** | valid padding, **79 bytes**, SHA-256 `1449a2178eea7c0e…` — matches the claim |
| Chain2 | Blob 322 (phase 3.2.2 trailing blob, salt `b45a5e3d827593ca`), password = base58check-WIF(uncompressed) of `Chain1[:32]`, EVP-MD5 | valid padding, **79 bytes**, SHA-256 `b40fce72ef5638e4…` — matches |
| Cosmic | salt `2d3f6fe06dc950e6`, password = XOR of SHA-256 digests of the seven tokens (`matrixsumlist, enter, lastwordsbeforearchichoice, thispassword, matrixsumlist, yourlastcommand, secondanswer`), EVP-MD5 | valid padding, **1327 bytes**, SHA-256 `4f7a1e4efe4bf6c5…` — matches |
| Matrix step | first 103×103 bits of the cosmic plaintext, `row_sums[i] + col_sums[(i+7)%103] − 80`, base-38 → 68 bytes | **exact**: half `0423d911…fcc35` + better `48cc46e6…23971` + trail `fc0c1b02` |

**Both 80-byte locks open.** The research page's "never opened" status for
them is superseded. The checkpoint keys are real: the compressed pubkeys of
`half`/`better` are exactly `03b9ebca…`/`02d80a63…`, the keys that signed the
on-chain sweep.

## 4. The decisive negative — the chain does not reach the prize

- **2,802 candidate-key/serialization pairs** (every 32-byte window of
  Chain1, Chain2 and the cosmic plaintext; half; better; 2P, P/2, ±1 of
  each; XOR; sha256 digests) tested against 13 targets (prize, second
  escrow, third door, 9 planted, 2 checkpoint): **only the 2 checkpoint
  matches** — which validate the derivation code, not the prize.
- **16 combine constructions** of half/better (product, sum, difference both
  ways, modular inverses, sha256 of hex/byte concatenations): **0** vs the
  prize address.
- **Provenance is solver-side**: the checkpoint addresses were funded from
  `1C6x3iCWSRaSmUteEia2d7BbzZRYnYcjYe` — a regular wallet, **not** the
  creator's vanity wallet `3GSMG24TujqfMJG1kQoBX18DzJHQLeJYMK` that funded
  every planted address. The holding wallet (one pubkey, `03b9ebca…`) ran an
  OP_RETURN announcement campaign — `matrixsumlistenterlastwordsbeforearchichoicethispassword`,
  `yourlastcommand`, `secondanswer`, `fourfirsthintisyourlastcommand`,
  `isolveditwithanabacus`, `hereismysecret`, `leavethematrix`,
  `Causality Transcended`, `#SOLUTION`, … — paying 546-sat dust **to the
  prize address and the second escrow**, then swept both checkpoints to
  Taproot `bc1pa3wh…` (tx `ff1e82be…`, block 978611, 2026-12-03, 400k-sat
  fee).
- The plaintexts are high-entropy with no header/strings — unlike every
  solved stage — and the "SHA matches" argument is self-referential (#104).

**Verdict**: the chain is real, reproducible mathematics — not a padding
accident (three-plus dependent openings compound to ~1/65k+) — but its
provenance is a solver's construction, not anything creator-attested, and
**no value in it matches any puzzle-owned address**. Naddiseo's "it's all
made up" is falsified by reproduction; killeryoi's "we hold the path" is
unsupported while the prize key is absent. The open question is now sharper:
*if* the creator built this chain, the final combine is un-found; *if* a
solver built it, it is the most elaborate red herring in the puzzle's history.

## 5. The OP_RETURN campaign — full message list recovered, tested negative

The checkpoint wallet (one pubkey per key, `03b9ebca…`/`02d80a63…`) ran a
coordinated announcement campaign across both addresses (2026-02-11 →
2026-12-03): ~30 signed transactions, each paying 546-sat dust **to the prize
address or the second escrow** with an OP_RETURN message. The complete union:

`matrixsumlistenterlastwordsbeforearchichoicethispassword` ·
`yourlastcommand` · `secondanswer` · `yourlastcommandsecondanswer` ·
`fourfirsthintisyourlastcommand` · `isolveditwithanabacus` · `hereismysecret`
· `leavethematrix` · `leavethematrixbc1qks8zrshwmu3m8vgqdzwl2u8jjfgnvgjlezwqcd`
· `yourlastcommandbc1qks8zrshwmu3m8vgqdzwl2u8jjfgnvgjlezwqcd` · `SalPhaseIon`
· `ALPHANOISES` · `THEMATRIXHASYOU` · `There is no spoon` · `From Neo` ·
`The answer is women` · `Halving`/`HALVING` · `#SOLUTION` ·
`Turing Complete.` · `Causality Transcended` · `happy xmas! Everything That
Has A Beginning Has An End`

The messages are the solver's claimed token chain (note `yourlastcommand` and
`secondanswer` — cosmic XOR tokens 6–7 — and `fourfirsthintisyourlastcommand`,
their reading of the SalPhaseIon directive as "four: first hint is your last
command"). **Tested**: 160 message-key candidates (sha256 of each message in
4 case/spelling variants × 2 serialisations) against the 11 puzzle-owned
addresses — **0 matches**. The funding tx (`4535394e…`) comes from the
regular wallet `1C6x3iCWSRaSmUteEia2d7BbzZRYnYcjYe`, not the creator's vanity
wallet — the campaign is solver-side end to end.

## 6. Wayback recon of the SalPhaseIon page (2026-12-10)

Fetched the earliest 200 capture (2023-06-01, the page pre-parking) via the
CDX API. Findings:

- **No creator HTML comments** — the only 3 comments are Wayback's own
  toolbar noise. No hidden markup hints.
- The page is two textareas: (0) the letter stream, 2,149 chars — with the
  small blob **embedded in its own single-character token run**; (1) the
  **cosmic blob in plain base64** (`U2FsdGVkX18tP2/g…`, salt
  `2d3f6fe06dc950e6`) — published directly, not hidden.
- **The small blob's authoritative transcription is verified from the page
  itself**: the token run (starting at token 895) spells the blob as single
  characters with the 40-char `abba`-marker run inside it; removing the
  marker, the first 128 chars match `assets/salphaseion-assets/salphaselon_blob.txt` exactly. The
  circulating `KeJUq`/`Kejuq` variants are corruptions; `KejUq` is correct.
- Capture digests show the page's content evolution: 2023-06 (`PIS4DL63…`),
  2023-11, 2024-11, 2025-10/11 (`SEC427LC…`), 2026-04, then 2026-09 onward
  a stable digest (`MPBQUT3K…`, ~3.3 KB) — the parking page, confirming
  gsmg.io is dead.

## 7. Hint provenance — the #104 questions, answered from the merged corpus

The merged fork material (the endgame cryptanalysis's dated admin-message corpus — `docs/GSMG_ENDGAME_CRYPTANALYSIS.md` + the
hints/ screenshots) settles most of #104's provenance questions:

| Hint | Provenance | Date |
|---|---|---|
| "Yellow has a number and so does Blue" (the poem) | Telegram screenshot (`hints/2020-01-14-roses-are-red.png`) | 2020-01-14 |
| Decentraland `-41,-17` | screenshot (`hints/2020-02-20-decentraland.jpg`) | 2020-02-20 |
| "You are at the prime part already"; primes required | admin messages | 2021-03 |
| "some characters need to be 'zeroed out'" | admin message | 2021-12-26 |
| "another door" | screenshot (`hints/2021-12-02-another-door-hint.png`) | 2021-12-02 |
| "prime numbers very important to get any further" | screenshot (`hints/2023-01-09-prime-number.png`) | 2023-01-09 |
| the token vocabulary `yellow blue primes matrix sumlist last words before archichoice yinyang` | **official** binary hint (`hints/2023-02-23.png`) | 2023-02-23 |
| "once you hit a 'ying yang', you'll be able to solve it the same day" | admin message | 2023-08-06 |
| answer format: "Regular Bitcoin Private key" | admin message | 2024-01-26 |
| "one microstep further and it is solved the same day. You only need the last number of pi" | admin message | 2024-11-29 |
| "My close friends have the best chance… NOTE: that is a hint"; **"The 5 btc was never the actual prize."** | screenshots (`hints/2026-07-12-*`) | 2026-07-12 |
| the internet is not required | admin message | 2023-11-24 |
| the solver finds an "encrypted" private key and "will find a way to decrypt it" | admin message | 2021-08-11 |

Not creator-attested anywhere in the corpus: **"ASCII-127"** and **"esrever"
as a creator hint** — `esrever` appears in the chat transcript only as a
solver observation about the Architect message's tail ("HOPE YOURE THE ONE
[ESREVER]" — the message's own end marks itself for reversal), and as the
explained image-URL mechanic. The 2023-02-23 official hint supplies the
**step order**: yellow/blue → primes → matrix sumlist → last words before
archichoice → yin yang — which the AppleLamps construction (§2) follows
exactly.

Two creator statements re-weight everything: **"The 5 btc was never the
actual prize"** (2026-07-12) is consistent with the solver-checkpoint
discovery (half/better-half keys that move funds) and with the interpretive
last step; and "you only need the last number of pi" (2024-11-29) is an
untested numeric anchor — π's last digit(s) as an index/operand on the
verified constructions is a fresh, cheap family.

## 8. The two-grid structure — the rabbit overlay decoded (2026-12-10)

`assets/phase0-assets/follow_the_white_rabbit.png` (350×350 = **14×14 grid of 25-px cells**, the
same format as `assets/phase0-assets/puzzle.png`) is the **second layer** the chat theorized
("colors and url can be created separately", transcript #81900):

- Cell census: K86 / W85 / **B15 / Y9** (the same colour signal as
  `assets/phase0-assets/puzzle.png`) + **one off-white cell (254,254,254) at (7,4)**.
- The spiral decode (down-first, K/B=1, W/Y=0) gives the **same URL**
  (`gsmg.io/theseedisplanted`) — but the tail differs: **`0000` here vs
  `0100` in assets/phase0-assets/puzzle.png**.
- The grids differ in exactly **2 cells**: (7,6) — assets/phase0-assets/puzzle.png BLACK →
  rabbit.png WHITE (the rabbit drawing covers it), and (7,4) — WHITE →
  off-white (the marker).
- **The rabbit block (2×2 at rows 6–7 × cols 6–7) sits exactly on the URL's
  four dropped tail bits** — spiral positions 192–195. The poem's "the
  rabbit's nest may contain a whole lot more" is literal: the nest is ON the
  tail bits the URL decode drops.
- **The off-white marker at (7,4)**: row-major position 102 (0-based) /
  **103 (1-based)** — the **103×103 bitmap dimension of the cosmic
  plaintext's matrix step**. The marker cross-references the cosmic
  construction. Also a1z26: (7,4) → G,D; spiral position 163/164.

Verified with `scripts/verify_claims.py census` + the grid diff above; the
pixel dump and the nest grid are in the Telegram export's attachment corpus (a copy outside this repository; the provenance is recorded without a usable path).

## 9. The `_files/` deep-dive — hint compilations and artifact analysis (2026-12-10)

The export's file dump (429 files, indexed in `_files/INDEX.md`) carries the
creator's own compiled hint files:

- **`canihaveallhint.txt`** (Denis Golovkin's compilation of Jrk's one-line
  replies) — confirms **"I think I'll be going for ASCII 127"** is
  creator-attested (correcting §7's table), with the full text of the
  zeroed-out hint ("…that is definitely an aspect which is required to
  proceed. Furthermore, along the way, some characters need to be 'zeroed
  out'"), the π hint ("You only need the last number of pi and it might get
  you somewhere"), and "At least higher than sqrt(-1)".
- **`Jrk_Bgrt_Groupchat_History.txt`** (Sycorax's complete creator history,
  2019→) — the provenance table's primary source, plus: **"First or zero"
  (2020-05-21)** — the creator flagging the 1-vs-0 indexing ambiguity right
  after the poem re-post ("answer is there"); "who knows what you'll find
  after opening the 2nd door. The price is in half, but what does it mean";
  the red-rose/black-rose exchange (the phase 3.2.1 "which flower" source).
- **`3.3.1.txt`** — the Architect transcript with the film's original lines
  interleaved (a comparison document for the phase 3.2.1 text).
- **`moretest.py`** — the letters→primes mapping (a→2 … i→23, o→47); tested
  as a prime-digit reading of S570/S91/obj256: 36 pairs, 0 matches.
- **`puzzle.xcf`** — Ash's GIMP layered edit of `assets/phase0-assets/puzzle.png` (Nov 2024);
  **`blueyellow.cpp`** — barrystyle's bit arrays of the yellow/blue cells;
  **`tune_91.midi`** — the S91-as-melody lead (S570's non-melodic verdict,
  AppleLamps v54, does not automatically extend to S91); **`4E`/`4E.zlib`/
  `5B.zlib`** — unexamined binary/zlib blobs; **`found.txt`** — 150,000
  vanity-address candidates for 1GSMG1 (a solver's demonstration, not a
  lead); **`696783482-puzzle-1.txt`** — the troll artifact ("Blob 2:
  wasteyourfreetime" is a troll password).

## 10. The creator's 2026 statements — derived tests (2026-12-10)

The long tail's creator statements (§5's 2026 rows) mapped to tests:

| Statement (2026) | Test / action | Status |
|---|---|---|
| "AI can't see this tiny nudge it needs to progress" (2026-11) | the invisible-channel sweep: zero-width/bidi/tag unicode, whitespace stego, CRLF patterns, comments, ids/data-attrs, favicons — across all archived captures | **done: all clean** — the archives have no invisible channel; the nudge is not in the pages' text layer |
| "42" (2026-11) + "in your prime" (2026-07) + the π hint | the 2026 numeric family: 42 as operand/index/42nd-char/42nd-prime on obj256/faed/S91; "tinynudge" phrases | **done: 82 pairs, 0 matches** |
| "I only need to look at the address. If any of you reaches the next phase, the prize is taken in no-time" (2026-02) | monitor the prize address: creator moves = deposits/withdrawals he makes; distinguish from the OP_RETURN-twins spam | standing watch |
| "if bip360 is going to be a thing. I have to come up with something" (2026-06/07) | the quantum deadline: the prize's pubkey is exposed (P2PKH); watch for a creator migration tx to quantum-safe outputs — a funds move is the creator acting, not a solve | standing watch |
| "I have a hidden laptop which I haven't touched in years. On that thing… is the actual answer" (2026-06/07) | no test — it asserts the puzzle is self-contained (the artifacts suffice; the laptop is his backup). Consistent with "no internet needed" | working assumption |
| "it's hidden in a room with a hidden door" (2026-07, drunk) | the door vocabulary (the Keymaker's "one door / another door / all doors") — reinforces the third door as the answer's location | = lead 1 |
| "Some of you, can find me. Quite a few in this chat, already met me" (2026-06/07) | real-world trace (Rotterdam/NL, meetups) — not a puzzle test; out of scope | skipped (privacy) |

The "tiny nudge" reading: the creator watches AI attempts and withholds a
nudge they can't parse. The archives' text layer is clean, so the nudge (if
on-page) is in a modality text pipelines miss — the rendered page, an image
detail (the banknote's `2/13`), the audio, or the conditional serving of the
bunny-hunter comments (present on the live 2026 fetches, absent from every
Wayback capture and the 2024-03-28 save — the INDEX's key finding). The
conditional-serving test (varied headers/UA/language against the live site)
was not possible — the domain is parked.

## 11. §6 replay batch 1 + the remaining §7 families (2026-12-10)

**§6 replay, first batch**: the filter bug is identified concretely —
`printable_ratio > 0.85` / `is_printable(0.9)` gates in 242 clone scripts +
20 kit scripts, rejecting exactly the high-entropy plaintext shape the real
openings produce (Chain1/Chain2 are ~38% printable). First batch: the
generation patterns of `massive_test.py` / `smart_test.py` / `test_cosmic.py`
re-implemented without the filter — matrix-quote list (~60 quotes) × 5 case/
space/initials variants × sha256 forms; the 11 decoded elements ×
single/pairs(90)/triples(60); the 7-token sequence; the phase passwords; the
XOR-digest forms of all 1/2/3-subsets of the 7 tokens. **812 candidates × 3
blobs × 2 KDFs → 20 valid paddings (accident rate) → 280 reading pairs → 0
matches.** Note: `test_cosmic.py`'s embedded cosmic blob is a corrupted
transcription (`X18/gbcl…` vs the real `X18tP2/gbcl…`) — scripts using it
test garbage ciphertext. Remaining batches: the other ~12 first-batch
scripts, then the wider 242-script set, staged.

**§7 remaining families**: the creator's rules as non-textual readings —
zeroing chars at prime positions (0/1-based) on obj256/faed/S91; zeroing
every 15th/9th/24th char; keeping every 15th/9th; the coloured cells' bits
as integers (**finding: all 15 blue cells carry bit 1 and all 9 yellow cells
carry bit 0 — the colours' signal is their positions, not their bit values**);
the 172 non-coloured spiral bits; the obj256 halves XOR/concat; the 149-digit
string zeroed at primes. **64 pairs → 0 matches.**

**π family**: 216 candidates (π digit strings at the puzzle-significant
lengths, last-digit readings, the hex expansion `243F6A88…`, phrase forms,
position-anchored digits as indices) → 0 matches; no π substring exists in
any opened plaintext.

**chain4 battery**: 564 pairs (35 blocks + header + block-pair XORs with
±1/×2/÷2/sha256 transforms) → 0 matches — closes the gap left in §4's
battery.

**§6 replay, batch 2** (same day): the remaining first-batch scripts'
generation patterns — `advanced_decrypt` (decoded elements + first hints +
known phase hashes + `fourfirsthintisyourlastcommand`, with md5/sha256/sha1
KDFs), `comprehensive_test` (FIRST_HINTS × LAST_COMMANDS cross-product,
MATRIX_SUMS, decoded combos), `final_test` (DECODED permutations of 2/3),
`beaufort_test` (the Issue #65 strings, the 23/16/7 forms, the cosmic AES
key as password), `analyze_grid` (sum passwords). **431 candidates × 3 blobs
× 2 KDFs → 7 valid paddings (accident rate) → 98 reading pairs → 0
matches.** The remaining first-batch scripts are covered by other ledgers:
`joint_attack` (halbgott29a's own negative), the enxame scans (the swarm's
FINDINGS), `anomaly_dbbi`/`blue_net` (loginwashere's ledger). The wider
242-script set remains staged for later batches.

## 12. The colour layer is the URL's LSB stream — the yellow/blue numerology debunked (2026-12-10)

The messages65 claim ("cell color == URL char LSB") **verifies, and it
discredits the yellow/blue-primes family**: all 24 coloured cells sit at
spiral positions **≡ 7 mod 8** — exactly the LSB position of each 8-bit
character in the URL's spiral encoding — and their colours (B=1/Y=0) spell
the URL's 24 character-LSBs **exactly** (24/24):

```
URL chars:      g  s  m  g  .  i  o  /  t  h  e  s  e  e  d  i  s  p  l  a  n  t  e  d
char LSBs:      1  1  1  1  0  1  1  1  0  0  1  1  1  1  0  1  1  0  0  1  0  0  1  0
colour bits:    B  B  B  Y  B  B  B  Y  Y  B  B  B  B  Y  B  B  Y  Y  B  Y  Y  B  Y  B
```

**Blue count 15 = the URL's 15 odd-parity chars; yellow count 9 = the 9
even-parity chars.** The colour layer carries **zero information beyond the
phase-1 URL** — it is a redundant, designer-placed marker of the LSB
positions (a self-documenting hint about the grid's encoding), not an
independent channel.

**Consequence:** the yellow/blue-primes numerology operates on URL-determined
data. BESCLLC's counts (9/15 → 17/41 → the Decentraland coordinates) and
AppleLamps' prime sums (484/479 → the zero-5 yin-yang balance) are functions
of the URL text plus a prime assignment — fitted readings of a redundant
encoding, not independent clues. The 479=479 "yin-yang balance" is a
numerical property of the URL's own LSB pattern. The creator's 2023 hint
(`yellow blue primes matrix sumlist …`) reads, under this light, as a
description of the puzzle's own structure (the colours mark the LSBs; the
primes/sums are the next construction), not a pointer to new data. The
"2 hours max once yingyang is reached" statement then implies yin-yang is a
phase beyond this numerology, not the balance itself.

Verified with the position-mod-8 check (24/24 at ≡7 mod 8) and the LSB
equality; the claim's origin is messages65 ("cell color == URL char LSB",
reported as a verified datum).

## 13. §2 BREAKTHROUGH — the builder tool identified: "Solve Crypto with Force!" (2026-12-10)

The archive site's nav linked `scwf.dima.ninja` — **"Solve Crypto with
Force!"**, a cipher tool built on **Tyler Akins' rumkin.com public-domain
cipher code**. The fingerprint MATCHES on the decisive detail:

- **`bifid.js` is Tyler Akins' implementation, and `Bifid.mangle()` takes NO
  period parameter** — it processes the whole message in one pass
  (full-message-length period), exactly the convention verified on the
  puzzle's own Bifid step (period 570 on S570). The `BIFID_skip`/
  `BIFID_skipto` params are the omitted-letter choice (J→I), not a period.
- The puzzle's other confirmed conventions map to the tool's own modules:
  **`ebcdic.js`** (the EBCDIC-1141 step, table sourced from
  toptip.ca/2011/01/ascii-ebcdic-online-converter), **`lsb.js`** (LSB
  decoding, 4 mask steps), **`base58.js`**, and — the puzzle's own
  vocabulary — **`keymaker.js`** (Tyler Akins' key-generator module; the
  phase-2 page asks "are you looking for the private keymaker?").
- The full cipher set (31 modules: affine, atbash, baconian, base58,
  base64, baseX, baudotmurray, bifid, caesar, code39, coltrans, digraph,
  ebcdic, hash, letternumbers, lsb, maze, morse, otp, playfair, railfence,
  rotate, skip, substitute, transposition, vigenere, romannumerals,
  weirdcrypto, xor, enigma, util) is mirrored in
  `_work/archive/gsmg-archive-org/scwf-js/` for offline analysis.

Caveats: the tool's menu (~31 modules) exceeds the private research's
"fewer than a dozen" bound — either the private note counted differently
(core ciphers vs modules) or the tool evolved. The identification is
fingerprint-based, not author-attested. **Next: run every module against
the unexplained objects** (the Dualite blob's password, the 256-symbol
object's reduction, the third door's preimage) — the menu-exhaustion run,
now possible offline from the mirrored JS.

## 14. Ledger rows to add (catalog clone is read-only; recorded here)

1. Both 80-byte locks open under the MD5 chain (§3) — passwords recorded;
   plaintexts 79 bytes each, high-entropy, chained.
2. Chain battery negative: 2,802 pairs + 16 combines, 0 vs puzzle-owned
   addresses (§4).
3. `yellowblueprimes` → Decentraland coordinates decode verified (§1).
4. AppleLamps yin-yang arithmetic verified 5/5; no key produced (§2).
5. Checkpoint addresses solver-funded; OP_RETURN campaign documented (§4).
6. OP_RETURN message battery: 160 candidates, 0 vs puzzle-owned addresses (§6).
7. chain4 link verified locally: composed password byte-identical to the stored artifact, plaintext 1151 bytes, SHA `e4269ed5…` exact, layout 31+35×32 (§1 of the chain reproduction).
8. Chain1/Chain2 object analysis: 79 bytes each, entropy ~6.1 bits/byte, ~30/79 ASCII-printable, no structure at other cuts, c1^c2 high-entropy — key material, not text; the 15-byte tails are consumed by the chain4 password; trail `fc0c1b02` matches no natural checksum (sha256 of half/better/concat, XOR, sum mod n).

## 15. The menu-exhaustion run (2026-12-10)

The identified builder tool's transform core (SCWF/rumkin conventions:
keyed alphabet with the skip letter, Bifid full-period mangle, the
EBCDIC table, morse/a1z26/letternumbers, railfence/columnar, xor, skip,
baconian) implemented in `scripts/verify_menu_exhaustion.py` and run
against 7 inputs (the 256-symbol object, S570, S91, the Architect
plaintext, the URL, the token set, the 149-digit string):

- **9,120 decryptions** (each output as raw + sha256-hex password, both
  KDFs, three blobs), **52 valid paddings** (0.57% — the accident rate),
  **2,248 key tests** (sha256/raw32 → the 11 puzzle-owned addresses),
  **0 matches**.
- Harness fix: identity-equivalent outputs are skipped — a transform that
  returns its input on a digit-only string re-tests a KNOWN preimage
  (digits149's sha256 IS planted address 18CchrjA's key), which produced
  96 false "matches" in the first run before the fix.
- Remaining un-exhausted: the Enigma simulator (its own key space), the
  JS-only modules (lsb's 4-mask image decoding, maze, digraph,
  weirdcrypto — need their JS read), and the menu's count caveat (~31
  modules vs the private note's "< a dozen").

## 16. The menu-exhaustion run completed — the vocabulary modules read and mirrored (2026-12-10)

§15's "remaining un-exhausted" list is now closed. The JS modules were read
and their exact behavior mirrored into `scripts/verify_menu_exhaustion.py`
(now 432 lines), the 256-symbol object was materialized, and the full battery
re-run:

- **Inputs (8)**: the 256-symbol object (materialized — see below), S570,
  S91, the Architect scene letters (6,053-letter superset of the 1,539-letter
  monologue, from `wordlists/gsmg/matrix_architect_scene_through_choice_words.txt`
  with the `#` header stripped), the URL, the token set (spaced + joined),
  the 149-digit string (verified byte-identical to
  `AppleLamps-puzle/derived/phase32_plaintext.txt`'s line — its sha256 IS
  planted address `18CchrjA…`'s key, so the identity-equivalent guard holds).
- **Newly mirrored modules** (from the scwf-js sources):
  `keymaker.js` — the keyed-alphabet generator with its four checkbox
  variants (plain / last-instance / rev-key / rev-alpha) for every vocabulary
  key; `base58.js` — the codec, including **base58-decode of the 256-symbol
  object** (188 bytes → first32/last32/sha256 readings — the object's
  23-letter alphabet is exactly Base58-valid, the runbook's prime candidate);
  `lsb.js` — the four mask steps (1–4 bits/char) over the text inputs, each
  bitstream read as bytes/hex/chars; `weirdcrypto.js` — the nine custom-base64
  alphabets (Megan-35, Tripo-5, Atom-128, Gila-7, Hazz-15, Esab-46, Tigo-3fx,
  Feron-74, Zong-22), decode on base64-shaped inputs and encode on the
  vocabulary; `hash.js` — md5/sha1 hex forms as passwords; plus base64,
  baudot, romannumerals and playfair (vocabulary keys) from the classical
  menu.
- **Not applicable / deferred**: `otp.js` ≡ the alphabetic Vigenère the
  harness already runs both directions of; `maze.js` needs a hex-grid text
  (no input qualifies); the Enigma simulator stays last (its key space is its
  own, per the runbook).
- **The 256-symbol object materialized**: `wordlists/gsmg/obj256.txt` — the
  0-based-odd stream (2nd, 4th, …) of the verified Bifid decode of S570
  (keyed square `DBIFHCEGAKLMNOPQRSTUVWXYZ`, full-period), with I and O
  removed: exactly 256 symbols over 23 letters (the 0-based-even stream
  reduces to 285 over 4 letters — the wrong parity, recorded here so nobody
  re-derives it). Decode head `BTCSEEDDEOEM` reproduces the verified step.
- **Result**: **17,592 decryptions** (each output as raw + sha256-hex
  password, both KDFs, all three blobs), **76 valid paddings** (0.43% — the
  1/256 accident band), **4,422 key tests** (sha256/raw32/first32/last32 →
  the 13 target addresses), **0 matches**.
- **Oracle validation** (this session, before the run): the harness's
  EVP+padding path reproduces the Chain1 known-good (small blob, five-token
  MD5 password → core sha256 `1449a2178eea7c0e…`), and its P2PKH path
  reproduces `sha256("causality") → 1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ`
  and `sha256(149-digit) → 18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc`. An injected
  known-good (`INJECTED/causality`) correctly printed a MATCH.
- **Assessment**: the builder tool's entire non-Enigma menu, run with its own
  conventions over the puzzle's canonical inputs, produces no key and no
  password for the three locks. The §2 identification stands (the fingerprint
  match is real) but the tool's menu does not hand over the final gate — the
  remaining live routes are the ones the leads file already ranks: the third
  door's preimage via a non-textual rule, or the Dualite blob's password from
  outside the menu. The Enigma simulator remains the one un-run module.

## 17. Tier-1: the raw-digest re-sweep + the urlblob combine battery (2026-12-10)

**The raw-digest re-sweep** (the urlblob lesson generalized — its opening needs the
RAW 32-byte digest of the hash-URL, not the hex string, so the earlier hash-URL
sweeps' hex-only forms left a gap): all **12 distinct 64-hex paths** from the CDX
inventory (the ten probe-era hashes + the real `89727c…` page + `4f7a1e4efe4b…`, the
cosmic plaintext's own SHA-256) × five password forms (hex string, raw 32-byte
digest, `gsmg.io/`+hex, full-URL string, raw-digest-of-host+hex) × the four blobs ×
both KDFs = **480 tests, exactly 1 valid padding — the known urlblob opening**
(`c1780cbb…` raw32/MD5 → 95 B), which doubles as the sweep's witness. **No new
openings**; `4f7a1e4efe4b…` as a password is negative in every form.

**The urlblob combine battery** (`scripts/verify_urlblob_combines.py`): the four
reconstructible objects — Chain1 (79 B), Chain2 (79 B), the cosmic plaintext
(1,327 B), the urlblob plaintext U95 (95 B) — through the pairwise combine classes
(alone, pairwise XOR min-length, the triple XOR, 14 concatenations both orders,
sha256-of-XOR, sha256-of-concat, the U95 halves), every reading against the 13
puzzle-owned addresses, and every combine as a password for all four blobs (both
KDFs):

- **32 combines, 512 decryptions, 3 valid paddings, 534 key tests, 0 matches.**
- The three paddings are the accident class (3/512 ≈ the 1/256 band; none yields a
  readable plaintext or a key): `U95^CX95a` → P32TRAILING (sha256), `U95^CX95b` →
  COSMIC (md5 — self-referential: a cosmic-derived password re-opening cosmic),
  `U95+CX95a` → SALPH (md5).
- Harness notes: the Chain2 password is the **uncompressed WIF = base58check(0x80‖key)**
  — no `0x01` suffix (the `verify_chain.py` convention; adding the suffix fails);
  the cosmic blob must be the FULL constant (`verify_chain.py`'s `COSMIC_BLOB`) — the
  chat's truncated transcription does not decrypt. chain4 (1,151 B) remains the
  #128 claimant's stored artifact — its source blob is not in the four-blob set, so
  its blocks stay out of the combine pool.

## 32. The multisig reading of "two private keys" — closed for the chain pool (2026-12-11)

The creator's "there are two private keys to find - not one" (2025-04-25) read as a
multisig construction, tested with the `cbm` multisig scanner (`src/cbm`):

- **Destination multisig is structurally excluded**: the prize, second escrow, third
  door and the 9 planted addresses are all P2PKH (`1…`, single-key hash160; the
  prize's uncompressed pubkey is exposed on-chain). A multisig destination would be
  P2SH/P2WSH. (The `gsmgio-5BTC-puzzle-final-solution` clone's 2-of-2 claim fails here.)
- **Pool**: every 32-byte window of Chain1/Chain2/cosmic (reproduced end to end:
  `1449a217…`/`b40fce72…`/`4f7a1e4e…` exact), the stage-answer brainwallets, the
  prize pubkey, and the half/better checkpoint pubkeys — 1,405 keys, comp + uncomp.
- **Targets**: the 13 puzzle-owned addresses + the creator's vanity P2SH
  `3GSMG24TujqfMJG1kQoBX18DzJHQLeJYMK` (the only P2SH in scope).
- **Result**: 1of2/2of2/1of3/2of3/3of3 × forms m/s/S = **16.6 B scripts, 24.9 B+ lookups, 0 hits**
  (CPU, ~54 MH/s — no GPU needed at this pool size).
- **Surviving two-keys readings**: two separate P2PKH keys (prize + second escrow —
  the 2024 split tx's two unspent outputs), or key aggregation (already in §4's
  16-combine battery: sum/difference/inverses — 0). Scaling the pool to corpus size
  (brainwallet pubkeys × multisig) is possible on GPU but has no known P2SH target
  beyond the vanity wallet.

Artifacts: `build_pool.py`, the pools and the targets (the session records).

## 18. THE NEXT-PHASE DOORWAY FOUND — the live /theseedisplanted is a new page (2026-12-10)

The live `https://gsmg.io/theseedisplanted` (fetched 2026-12-10, direct and via Tor,
two user-agents — all four responses byte-identical, md5 `e7173eee…`, 832 B) is **not
the archived phase-0 page**: it is a new, tiny page consisting of

- the bunny-hunter comment, ASCII variant: `<!-- Nice to see you around! Good luck
  little bunny hunter ;) -->` (the chat's quoted version had the emoji 😉 — the live
  one is `;)`),
- **eight `<img>` tags with color-prefixed fragment names** — the exact names the
  2025-09→2026-02 probe campaign was feeling for (`ANALYSIS.md` §8): `black_banking
  - war.png`, `blue_ca.png`, `blue_dig_i.png`, `blue_lock_lo.png`, `red_crypto_gic.png`,
  `red_n_you.png`, `red_open_lock_n_ing.png`, `red_t.png`,
- the phase-1 password form (`<form method="post" action="/phase1verification">`),
  still live.

All eight images fetched live (HTTP 200, real PNGs, 506–1,642 B, each ~77–82 × 70 px —
**height 70, the seedisplanted family's height**). Preserved in
`_work/archive/live-theseedisplanted-2026-12-10/`.

**The tiles are interlocking puzzle pieces.** Each renders its name's fragment as
white glyphs on a solid color (black / blue `63,72,204` / red `237,28,36` — the
phase-0 color family), and carries a solid white **connector bar**:

| Tile | Renders | Bar | Width |
|---|---|---|---|
| `black_banking - war` | a large "A" glyph in a box + tiny bottom marks | right | 8 |
| `blue_ca` | "ca" | right | 8 |
| `blue_dig_i` | "dig" + "i" + an inverted-¡ glyph below | right | 7 |
| `blue_lock_lo` | a **padlock icon** (keyhole) + "lo" | right | 16 |
| `red_crypto_gic` | "crypto" + "gic" (two lines) | left | 12 |
| `red_n_you` | "n you" (small text) | left | 13 |
| `red_open_lock_n_ing` | an **open padlock icon** + "n ing" | left | 16 |
| `red_t` | a small plus/cross mark (with an off-color halo at (36–43, 10–14)) | left | 12 |

4 right-bar tiles + 4 left-bar tiles → the bars are the assembly order encoding.
One exact width match: `lock_lo`(16R) ↔ `open_lock_n_ing`(16L). Every tile also
carries a layer of **off-color pixels** (43–385 per tile, e.g. `237,28,80`,
`247,74,36`, `255,219,144` — scattered or clustered, e.g. the halo around `red_t`'s
plus mark) — a second signal layer, un-analyzed.

**This resolves two open questions and opens the main path:**
1. The bunny-hunter comment is on the LIVE page (not conditional per-visitor — all
   four fetches identical) and the archived captures lack it because the page itself
   changed after their dates.
2. The fragment-probe campaign was solvers feeling for THESE filenames — the page
   names them openly now.

**The app.js diff program (§16-adjacent) closed with a structural answer**: 15
distinct builds exist (2019-04-28 → 2024-02-05, content-md5-verified — the `?id=` is
the content md5), and **the client bundle froze at `fae1701…` (2024-02-05)**: all 13
later captures (2024-04 → 2026-03, every probe-era `?id=`) serve the identical
2,387,286-byte bundle. The bundle contains **no puzzle content** (no
theseedisplanted/causality/salphaseion/matrixsumlist strings; the "bunny" hits are
emoji-keyword data, "little" is `littleEndian`) — the puzzle pages are
server-rendered outside the SPA, exactly as the /Puzzle-vs-/puzzle chat discussion
implied. The community's "app.js line 21" pointer does not reproduce on the
d74c75b0 build (its line 21 is webpack boilerplate).

## 19. The tiles read: "CAN YOU DIG IT" — and the URL exists, serving a funds portal (2026-12-11)

**The eight tiles' rebus reading, confirmed by an existing URL.** Assembling the
tiles (bar-width rank order) puts `CA`+`n you` adjacent = **CAN YOU** and `dig i`+`t`
= **DIG IT** — the phrase the chat discussed on day one (2019-04: "can you dig it",
"Can you dig It is also a song"). The icon tiles (bank/$, closed lock + "lo",
open lock + "n ing" = UNLOCKING, "crypto gic" with `lo`+`gic` = LOGIC) are the
theme layer, matching Andrea's 2019-05-08 read ("everything in the image blocks is
a hint for the next website, apart from bank/banking, crypto, +/-, and the locks").

**`https://gsmg.io/canyoudigit` EXISTS** (never captured by any archive): a
3,053-byte "Confirmed Balance" portal — Matrix-green vt323 terminal, a canvas
rendering a QR from `/adr`, polling `/btc` for the balance:

- `/adr` = 73 CJK chars = a packed 33×33 bitmap (15 bits/char, `I = 33*(v>>1)+(t>>1)`,
  drawn = bit==0) — **a QR version 4; decodes to `1Hzv9X65FWxDJw43UBq1xU54CBah3FqyLh`**
  (cv2, inverted polarity + quiet zone).
- `/btc` = the address's balance: **0.00106620 ₿** (73.03688573 received /
  73.03581953 sent — 430 transactions, 419 funding txos: a payment-processing
  address, not a puzzle address).
- The page comment: `Message__: "66 75 6E 64 73 40 67 73 6D 67 2E 69 6F"` (= hex of
  **"funds@gsmg.io"**), `Address__: ""`, `Signature: H3SWD18m…Aw8w=` (65 B).
- **The signature VERIFIES**: Bitcoin signed-message format over the LITERAL
  hex-with-spaces string, header 31 (compressed, recid 0) → recovers exactly to
  `1Hzv9X65FWxDJw43UBq1xU54CBah3FqyLh` — the QR's own address. Self-consistent.

**Assessment — NOT the creator's next phase.** The signing key matches none of the
145 known GSMG addresses (the prize, the vanity wallet, every planted/checkpoint
address) under any message-hash convention tried; the creator's established
identity-proof convention (planted addresses + OP_RETURNs, the vanity wallet) is
not used; and the creator stated (2026-11) "we don't even run the server anymore."
The domain was for sale; the fingerprint interstitial + this funds portal = the new
operator's infrastructure. **Treat /canyoudigit as a third-party funds page — the
classic honeypot shape (GSMG branding + a funds ask + an unverifiable key); do not
send anything, do not treat it as a puzzle stage.** The tiles' "CAN YOU DIG IT"
reading stands as the phase-0 easter egg it always was (day-one chat); whether the
URL ever served puzzle content is unknowable (zero archive captures).

### §19 CORRECTION (2026-12-11, same day — the catch-all false positive)

The claim "**`/canyoudigit` EXISTS**" is **RETRACTED**. Byte-comparison shows the
site serves the IDENTICAL 3,053-byte portal (md5 `0a71a8b4d6…`) for EVERY path —
`/canyoudigit`, `/definitelynotarealpage12345`, `/canyoudigitt`, `/qwertyuiop12345`,
and `/` (the homepage) all hash the same. `/canyoudigit` is not a distinct page; it
is the **catch-all**, which now serves the funds portal. The "tiles → URL confirmed"
inference therefore **collapses**: the rebus reading "CAN YOU DIG IT" remains a
hypothesis, unconfirmed by any URL. (The lesson is the session's recurring one:
a silent catch-all turns every guess into a "hit" — the same class as the openssl
1/256 padding accident, and the reason the negative-control test — a nonsense path —
must run alongside every positive.)

What actually serves distinct content on the live domain (2026-12-11):
`/theseedisplanted` (832 B, the tiles page), `/choiceisanillusion…` (**9,207 B** —
the 2020 capture was 7,253 B: the live dessert page has GROWN — un-diffed),
`/89727c…` (4,536 B ≈ the archived 4,592 B), `/Puzzle` (2,155 B vs the archived
6,518 B — changed), the tile images. `/phase1verification` GETs the catch-all
(POST-only). The funds portal IS the site's front door: every visitor — and every
guessed URL — lands on it. The honeypot-shape warning stands, now stronger.

## 20. The live-site verification: the signature, the gates, the comment timeline (2026-12-11)

Follow-ups on §18/§19 by a second session, all reproducible:

**The /n comment's signature VERIFIED (the chat's claim confirmed, the tooling pinned).**
The comment on the POST-/n balance page (`Message__: "66 75 6E 64 73 40 67 73 6D 67 2E 69 6F",
Address__: "", Signature: "H3SWD18m…8w="`) is a standard Bitcoin signed-message block:
`sha256d("\x18Bitcoin Signed Message:\n" + varint + message)` where the message is the
**hex-spaced string itself** (not the decoded `funds@gsmg.io` — that reading fails all 8
recid/pubkey combos, as do 8 further constructions). Recovery + verification against the
address's own on-chain spend pubkey (`02cc09fb…90ed92549`, extracted from
`1Hzv9X65FWxDJw43UBq1xU54CBah3FqyLh`'s spending txins via the mempool.space API) **verifies
True**. So `Address__` = `1Hzv9X65FWxDJw43UBq1xU54CBah3FqyLh` — the GSMG **business/donation
wallet** (received 73.03688573 / sent 73.03581953 / balance 0.00106620 — exactly what the
`/btc` endpoint serves). Ханыч's `messages73` claim is CONFIRMED; frxxxnk's "ASCII →
`18z9p842…`" is recovery noise (a random digest recovers *some* pubkey ~94% of the time —
"valid" requires verifying against the claimed address's pubkey, which `18z9p842…` cannot
have: it has zero history). The comment is a signed contact block, **not a puzzle gate**.
Recovery script: `scripts/recover_n_signature.py` (the battery in the same file).

**The comment timeline — the gzip artifact corrected.** The `id_` Wayback endpoint returns
gzip-compressed bodies for some captures; a naive `grep 'bunny hunter'` reads 0. After
decompression, **all four 2026 captures of /theseedisplanted carry the comment** (2026-01-05
1,585 B, 2026-04-05 1,585 B, 2026-09-24 832 B, 2026-11-15 832 B). Combined with the 2024-11
chat/urlscan dating (added ~2024-10) the comment has been **continuous since ~2024-10** —
no conditional serving, no add/remove cycles. §18's resolution 1 stands, now with capture
evidence.

**The site was REBUILT between 2026-04-05 and 2026-09-24.** The 2026-01/04 captures are the
Laravel-era page (csrf-token meta, `_token` hidden field, Cloudflare beacon script, 1,585 B);
the 2026-09-24 capture and the live page are the minimal rewrite (832 B — no csrf, no beacon,
form reduced to a bare `POST /phase1verification`). The comment survived the migration —
whoever rebuilt the site carried it over deliberately.

**The gates still work.** `POST /phase1verification` with the phase-1 password
(`theflowerblossomsthroughwhatseemstobeaconcretesurface`) → **302 → /choiceisanillusion…**;
a wrong password → **303 → /theseedisplanted**. `POST /n` serves the balance page for ANY
password (no longer a gate). The choiceisanillusion page's two textareas are
whitespace-normalized **byte-identical 2020 → live** — the page's growth vs the 2020 capture
(7,253 → 9,207 B) is markup reformatting + the bunny-hunter comment only; no new puzzle
content. The SalPhaseIon page (live vs the 2026-04-05 capture) is likewise content-identical.

**Live captures preserved** in `_work/archive/live-2026-12-11/` (all known paths + the POST-/n
balance page + the gate responses); the Wayback decompressed captures in `/tmp` are
re-fetchable via the CDX timestamps above.

## 21. §6 replay batch 3 — the inventory + the top uncovered families (2026-12-11)

**The inventory** (subagent sweep, read-only): the filter actually fires in **132**
scripts (`printable_ratio`/`is_printable` named form + inline ratio gates), 124
distinct after md5 duplicates, 8 covered by batches 1-2, ~6 by §7/other ledgers —
**~110 needed inventory**. The deduped ranking produced 20 uncovered families; the
top ones now tested (below), the rest staged as batch 4: the corpus-phrase n-gram
sweep (~10^4-10^5 x 5 forms), the roadmap 6-slot concat grid (~612k), the SRT
subtitle wordlist, the base-9 transform battery, the primes_matrix lens + door
preimages, experiments 077-081 key materials, the web-door/form oracle class,
weighted-grid sum streams, escape-pair digit-stream decodes, sort-by-sum
permutations, digit-stream direct-key forms, image-sum mod9, the z-method
g-resolution (2^17). Caveat carried: `test_cosmic.py`'s embedded blob is a
corrupted transcription — replays must pull blobs from `verify_chain.py`'s
verified constants (this batch does).

**Batch 3 implemented** (`scripts/replay_batch3.py`, witness control OK — Chain1
opens SMALL at 79 B under md5):

- **F1 creator element orderings**: the six elements (yellow/blue/primes/
  matrixsumlist/lastwordsbeforearchichoicethispassword/yinyang) with spelling and
  numeric-substitution variants, all permutations of 2-6, x 7 extra-token
  prefix/suffix forms — **1,318,616 candidates**.
- **F2 seven-intertwined-passwords sum/XOR**: sha256 digests of the seven stage
  strings, all 2-7 subsets, XOR and sum-mod-n as direct privkeys + hex passwords
  — 240 direct + 240 password tests.
- **F3 cipher-length axis**: the fixed password catalogue under AES-128/192-CBC
  (every prior batch fixed AES-256) x both KDFs — no new paddings.
- **F4 non-concat assemblies**: XOR-of-digests / sha256(XOR) / sha256d(concat) /
  sha256(concat) of the four recipe ingredients (108 combos x 4 forms), as direct
  keys, hex passwords, and under three IV variants (key[:16], sha256(key)[:16],
  salt+salt) — 384 direct + IV set.

**Result: 1,319,000 candidates, 7.9M decryptions, 30,627 valid paddings (=
the 1/256 accident rate: 0.39%), 122,508 reading pairs, 0 matches on all 13
puzzle-owned addresses.**

## 22. The tiles' off-colour layer = sub-pixel antialiasing, not a hidden channel (2026-12-11)

The §18 "second signal layer, un-analyzed" (43-385 off-colour pixels per tile,
e.g. `237,28,80`, `247,74,36`, `255,219,144`) is resolved: **sub-pixel
antialiasing (RGB-stripe ClearType-style fringes), replicated by upscaling** —
a rendering artifact, not a hidden channel. Evidence:

1. The off-colour palette is a small quantized set of fringe levels (deltas
   from the tile base: R {4,6,10,12,15,18}, G {34,46,66,86,97,124,155,193,227},
   B {9,26,44,82,119,153,186,219}) — the renderer's coverage quantisation, not
   data.
2. Every off-colour pixel either IS a glyph edge or hugs a glyph stem as a
   1 px vertical fringe; nothing sits away from glyphs. The counts scale with
   glyph perimeter (blue_dig_i 160 / red_crypto_gic 151 vs blue_ca 13).
3. The repeating 4-column delta motif (B+44 / pale-pink / cream / orange —
   e.g. red_t x=37-40 y=10-20, red_crypto_gic x=55-58 y=12-21) is the `+`
   glyph's fringe column pattern replicated row after row — an upscaled
   sub-pixel fringe, and the motifs always coincide with glyph stems.
4. The fringe colours are impossible as white-blends (pink `255,199,221` on
   the blue tiles) but exactly fit per-sub-pixel coverage (B-heavy, RG-heavy
   fringes) — the RGB-stripe signature.

Rendered check: the isolated off-colour layer drawn in page order reproduces
the tile texts themselves (`CA`, `dig i`, `crypto gic`, `n you`, `n ing`, `t`)
— glyph edges, no independent bitmap. Negative result; the layer carries no
message. Analysis script inline in the session log; visual:
the tiles signal-layer working image (a copy outside this repository).

## 23. S6 replay batch 4 — the three big vocabulary sweeps (2026-12-11)

`scripts/replay_batch4.py` (fast last-block padding pre-filter, no printability
filter, blobs from the verified constants, witness = batch 3's control):

- **B1 corpus-phrase n-grams**: every 1-12 word run of the recovered plaintexts
  (the corpus `blob_*.txt` files + the live choiceisanillusion speech text),
  puzzle-normalised — 8,863 phrases x 5 forms (raw / sha256hex / UPPER /
  sha256hex-UPPER / sha256-of-hex) = 44,315 passwords.
- **B2 the roadmap 6-slot concat grid**: exp19's YB x PR x MX x SL x LW x YY
  lists verbatim (the real MATRIX from `common.py`) — 6,327,271 unique concats,
  sha256hex password form (the inventory's ~612k estimate was 10x low; the full
  product is 6.35M).
- **B3 the Matrix SRT wordlists**: all three films, normalised words + lines —
  12,041 vocabulary entries x 2 forms = 24,082 passwords.

**Result: 6,395,668 passwords x 6 (blob, KDF) pre-filters = 38.4M single-block
AES; 149,998 valid paddings (0.39% = the 1/256 accident rate); 599,992 reading
pairs; 0 matches on all 13 puzzle-owned addresses.** Batches 1-4 together:
~8.1M candidates, all negative. Remaining staged families (the transform-chain
batteries — base-9, image-sum mod9, escape-pair decodes, z-method g-resolution,
the web-door oracle class) are batch 5.

## 24. Batch 5 (transform chains) + EC aggregation + the mp3 closed (2026-12-11)

**Batch 5** (`scripts/replay_batch5.py`, subagent-implemented, witness control
OK, round-trip positive control OK): the six transform-chain families —
base-9 transforms of the SalPhaseIon strings (205 payloads), digit-stream
direct-key forms (14 materials), sort-by-sum permutations (72 streams),
weighted-grid sum streams (662,471 strings), image-sum mod9 payloads (4,626
passwords), the z-method g-resolution (266,240 top-slice ints; the 17-g count
independently corroborated). **933,628 candidates, 1,596,376 password
attempts, 9,578,256 EVP trials, 37,350 valid paddings (= 1/256.4, the accident
rate), 149,400 readings, 0 matches.** Zero fully-printable plaintexts >= 64 B.
One sub-route skipped (F5's prime-residual — toolchain-entangled); F6 ran full
(2^17 both directions).

**The two-keys combine space, part 1 closed** (`scripts/twokeys_ec_aggregation.py`):
the 16-combine battery covered scalar arithmetic + sha256-of-concats; the
never-tested **EC point aggregation** over the 1,400-key chain-derived pool
(every 32-byte window of Chain1/Chain2/cosmic + stage brainwallets + the prize
pubkey) — pairwise point ADD and SUB, both pubkey serialisations — gives
**7,831,602 tests, 0 hits**. The combine space is now: scalar (16), hash
concats, XOR (the cosmic password itself), multisig scripts (cbm, 0), and
point aggregation (0) — all negative. Surviving readings unchanged: two
separate keys (prize + second escrow) or an un-found chain.

**The mp3 is CLEAN — closed.** "Follow the white rabbit.mp3" (2:47, 48 kHz
stereo): reversed spectrogram = ordinary music (brick-wall ~16.5 kHz, no drawn
message); L-R difference = wide elements only; the >16 kHz band = transients
only; sample-LSB plane entropy 7.72 bits/byte with no signatures (gsmg/Salted/
http/PNG/PK none real); no appended data (ID3v2 = 35 B, no APIC/Lyrics3/
embedded images; the tail is frame data); frames.csv (2021) already covered
frame-header steganalysis. Combined with the 2026-12-10 full-mix/L-R
spectrograms: no drawn/spectrogram channel — but the audio_3 envelope finding above
keeps the sub-audible channel open (see `docs/GSMG_VOICE_NOTES.md`, the
2026-12-11 demodulation).

## 29. The GSMG-CLEAN corpus — cross-analysis findings (2026-12-11)

The `GSMG-CLEAN` clone (15 structured research docs, 470 MB) adds four new primary
corpora. Cross-checked against the three site mirrors, the Telegram
export, and the full CDX:

**1. The CommunityGroup export** (`telegram/CommunityGroup_2026-09-10_result.json`):
the GSMG platform's own public group ("GSMG - Community & support group", id
1246576180), 52,913 messages, **2018-04-17 → 2026-09-10** — with **5,421 messages
from "Jrk Bgrt"**: the creator as the platform's operator, from the group's creation
("Supagrup", "Test?"). New day-one puzzle facts (2019-04, his own words):
- "Chaos pixels" — the phase-0 mechanism, named by the creator (2019-04-20).
- The stage-1 hash `5ac40783…` posted by the creator himself with **"256 gl"**
  (2019-04-22).
- **"No puzzle hints here, except maybe a tiny one in the music channel on slack
  for the rabbit phase"** (2019-04-22) — a SLACK music-channel hint
  (`slack-invite.gsmg.io`), a new archive target.
- **"Surebutwewontgiveitaway" posted as HEX by the creator** (2019-04-21:
  `53 75 72 65 …`) — the phrase later hex-decoded in the 2022 captures, seeded by
  the creator himself.
- **"Only 4 chars. The 1's take more time somehow."** (2019-04-19) — unexplained.
- **"It's hinted where it would be impossible to solve but you're not there yet."**
  (2019-04-20).
- The platform origin, his words: "the first orders hit bittrex on **10-6-2017**
  after 9 days of coding 48 hours a day. Just a python script." (2019-04-24).

**2. ChatExport_2026-09-13** (our group to 2026-09-13 — three months past the clone
transcript): the creator's final sessions. **New statements**:
- **"The '5' btc was never the actual prize. That was only a tiny fraction."**
  (2026-07-12) — the real prize is something else entirely.
- **"Some already found it. And understood not to risk it… 🤐 Iykyk"** — found, and
  deliberately not claimed.
- **"I have a hidden laptop which I haven't touched in years. On that thing… is the
  actual answer…. NOTE: that is a hint."** — the answer is a physical artifact, and
  the statement is officially a hint.
- **"Well, it's hidden in a room with a hidden door."** (about the laptop).
- **"My close friends have the best chance of solving it (a few tried). But they
  don't have the skills some of you do."** — the missing ingredient is skills, not
  information.
- **"Some of you, can find me. Quite a few in this chat, already met me."** — a
  real-world contact channel exists.
- **"And IIFF I'm somehow still wrong… it's all still solvable with a few stable
  qubits."** + the BIP-360 thread — the final step may be ECDLP-class.
- **"Give yourself yourself and yourself will be given yourself."** /
  **"Latetly, I'm working with many NOTES."** / **"You have to be in your prime for
  that."** / **"A. I rushed (t)it."** — wordplay ledger additions.
- **"Going dark again. Might be in a specific Ibiza club the 15th."** — a real-world
  pointer (2026-07-12).
- The origin story: the rickroll effect inspired the puzzle; "not a PR stunt until I
  realized it after I published it. The others didnt fully understand/agree."

**3. `newest-puzzle-9.15.26-creator-attachments/`**: the creator's attachment corpus
(photos incl. one from 2026-07-16 — the silence date, stickers, video),
`jrk_messages.txt` (the full creator corpus), and
`jrk_name_matches_other_account.txt` — the "Double shot of Jameson for Jrk" account
(2026-01/02, 94 messages) analyzed: reads as a newcomer/impersonator, not the
creator ("Is this actually a real puzzle?", "Nigerian scammer in my DMs"). Its one
verifiable claim: an **"off pixel in the Puzzle png"** (#59174) and the $500
QR-finder-pixel bet with Denis Golovkin — the QR-in-puzzle.png theory again,
unverified.

**4. `originals/cdx_wayback_gsmg.json`** (the full CDX with digests, 403 rows):
**385 distinct digests** — content is essentially unique per capture; the only
shared digests are the catch-all (`7W7GAAYARLUT` = `/` = `/4f7a1e4e…` =
`/cdn-cgi/rum` — confirming the funds portal IS the homepage), www/apex mirrors,
and same-day duplicate captures. **No hidden page ever served content identical to
a known page** — the duplicate-content shortcut is closed.

**5. the site mirrors cross-checks**: the 8 rebus tiles are byte-identical across all three
sources (GSMG-CLEAN `originals/rebus/` = the live fetches = the community archive's);
`originals/pages/` holds live captures incl. a **14,886-byte
`theseedisplanted.html`** (a version larger than both the 2020 capture and the live
832 B — un-diffed, a new lead).

**Ideas generated** (ranked into the folder's IDEAS.md):
1. Mine the CommunityGroup's 5,421 creator messages (the platform-era language, the
   pre-puzzle period, the Dutch idioms — the "Dutch lens" corpus).
2. The real-prize reframe: the BTC was "a tiny fraction" of the actual prize —
   re-read the endgame objects as pointing at something else (the secret itself).
3. The slack music channel (`slack-invite.gsmg.io`) — archive target for the
   rabbit-phase hint.
4. "Only 4 chars" (2019-04-19) — re-read against the phase-0 grid.
5. Diff GSMG-CLEAN's 14,886-byte `theseedisplanted.html` against the 2020 capture
   and the live 832 B.

## 30. The SalPhaseIon material inventory — what survives from 2020–2021 (2026-12-11)

Prompted by a community request (a solver asking for the SalPhaselon page as it
appeared June 2020 – January 2021, and the original Discord post discussed at
message #5805, 2021-02-16). Inventory of our holdings:

**Held:**
- **The page content as solvers first saw it** — the 2021-04-16 leak: Hii's paste
  of the `d b b i b f b h…` string (#7360) and the AES blob (#7363) in the
  `ChatExport_2026-09-13` JSON (message-id-addressable), plus the hints repo's
  screenshot `hints/2021-04-16-salph.png`. The leak session also records RB's
  verification role, nieods' permutation approach, and the creator's own comment
  (#7396: "I don't care who shares what… As long as people enjoy").
- **The disclosure-sequence screenshots** (hints repo): `2020-06-07-salph-discord.png`
  (VrsN's first Discord mention — TEXT only: "SalPhaselon. Anybody there by now?
  We're stuck for over 2 months now…"), `2021-02-12-salph-mention.png`,
  `2021-04-16-salph.png`, `2021-05-06-salph instructions.png`.
- **Message #5805** (2021-02-16, x7x7x7x6: "original post from Discord" + photo) —
  present in the `ChatExport_2026-09-13` JSON, but **the photo file was NOT
  included** in that export ("File not included"). The original Discord-post
  screenshot is therefore identified but not held.
- **Archived page copies**: the earliest anywhere = **2023-06-01** Wayback capture
  (4,592 B, digest `PIS4DL63U4TW`) — in `gsmg-org/_wayback/` and the clone's
  `endgame/` set (2023-06 → 2026-04, five captures, md5 `e544e210…` for 2023-06);
  the live page (4,536 B, md5 `76a0ed24…`, 2026-12-11) in the live-site mirror (outside this repository); and
  **Robby's 2026-06-21 save** (`_files/salph.html`, 5,308 B, md5 `04cb491d…`) — a
  THIRD variant, differing from both.
- Community saves/tools in the Telegram export's attachment corpus (outside this repository): `live_salphaseion.txt`,
  `salphaseion-streams.json`, `Salphaseion_Decoder.py`, `Salphaseion test tool.html`.

**Not held (the two gaps):**
1. The page as it appeared **June 2020 – January 2021**: no capture exists in any
   corpus — the URL was unlinked/secret until the 2021 hints; the first public
   mention (2020-06-07) was text-only. Best proxies: the 2021-04-16 leak (the
   content, verbatim) and the 2023-06-01 capture (the page itself — a static text
   page, likely near-identical to what solvers saw).
2. **The original Discord post** referenced at #5805: its only known copy is that
   message's photo attachment, missing from the public export. Whoever ran the
   export with file-download enabled can re-extract `photo_2021-02-16_…` (#5805).

**The three-variant page comparison** (md5): 2023-06-01 Wayback `e544e210…` =
endgame_20230601; live 2026-12-11 `76a0ed24…` (−56 B drift); Robby's 2026-06-21
save `04cb491d…` (+772 B — browser-added markup or a different page state).
Un-diffed; a small follow-up.

## 31. `achi_cleaned.txt` — the Architect substitution map (2026-12-11)

`_files/achi_cleaned.txt` (posted by Harshad Panchal, 2026-12-08) is the phase-3.2
plaintext (the EBCDIC→Beaufort output) in cleaned form. Word-diffed against the
canonical Architect speech (`GSMG-CLEAN/reference_texts/matrix_reloaded_architect_scene_transcript.txt`):

**The puzzle text = the Architect speech with a SYSTEMATIC substitution map** —
confirming the chat's 2023 theories (messages12: "Neo→you / Architect→me"):

| Canonical (Matrix) | Puzzle text |
|---|---|
| the **matrix** | this **puzzle** |
| **Neo**, you haven't | **you you** haven't (the doublings = Neo-deletion artifacts!) |
| **architect** | **me** |
| the function of the **One** | the function of the **you** |
| the **sixth** version | the **last** |
| **we** | **i** |
| reinserting the prime **program** | reinserting the prime **basics** |
| **the matrix: 23 individuals, 16 female, 7 male** to rebuild Zion | **over twenty-three ciphers, sixteen encryptions and or seven intertwined passwords** |
| everyone connected to the **matrix** | your will power |
| **Zion** | your will to live |
| the entire **human race** | the entireness of yourself **self** |
| **bullshit bullshit bullshit, Architect** | removed (→ "well… not") |

Plus the creator's INSERTED lines (not in the speech): "please if you find a way to
complete the last part of the puzzle **take the private key youve earned it**";
"what a wise man above hinted at is worth **hundred fourty of the investment** —
that's what **us guys at gsmg** are trying to accomplish… **please just help us
build it**" (the McAfee 140%-of-investment reference, in company voice — the text
alternates Matrix quotes / company pitch / puzzle instructions);
"instead of just waisting your lifetime by hunting for worthless **prices and
throphies**"; "im sorry to tell you that youve come this far but **youll never
finish the last task**"; "good luck nevertheless i really hope **youre the one** —
ciao bella o".

**What this buys:**
1. **The doublings explained** — "it it", "you you", "self self" are artifacts of
   the NEO/pronoun deletions: the creator removed the speech's addressee words and
   the removals left doubled pairs. The DELETED material (Neo, the bullshit line,
   the sixth-version block) is the natural candidate pool for the "29 dropped
   letters" lead (#6).
2. **The 23/16/7 rebus solved** — "23 ciphers, 16 encryptions, 7 passwords" is a
   direct mapping of the Matrix's "23 individuals, 16 female, 7 male" — the numbers
   were never independent instructions; they are the quote, re-keyed.
3. **A validation oracle** — any future decode of the 3.2 raw stream must reproduce
   exactly this substitution map; a decode that yields the plain speech (or a
   different mapping) is wrong.
4. The substitution PAIRS themselves (one→you, architect→me, matrix→puzzle,
   program→basics, sixth→last, zion→will-to-live…) form a small ordered
   vocabulary — a candidate key-material source (untested).

## 25. The web-door oracle class — negative (2026-12-11)

`scripts/webdoor_probe.py`: the door mechanism (pages at `gsmg.io/<sha256hex(x)>`
— the SalPhaseIon precedent) probed with the full replay vocabulary: the puzzle
tokens, the stage strings, the creator phrases, the corpus n-grams (1-4 words)
— **3,003 candidate doors, every response the identical 3,053-byte catch-all
(md5 `0a71a8b4d6…`), 0 distinct pages.** Sequential, 0.15 s delay, single
pass. The door-oracle class is negative for this vocabulary; a door hunt needs
a creator hint (or the bunny-hunter branch's "next step") to aim it.

## Batch 5 status after §24 + this section

Batches 1-5 cumulative: **~9.1M candidates, all negative.** Remaining staged:
the entangled sub-routes (F5's prime-residual toolchain) and any NEW vocabulary
(a creator hint, the tiles' assembly order if it ever yields one).

## 26. The SCWF JS-only modules closed (2026-12-11)

`scripts/scwf_js_modules.py` — the §15 menu-exhaustion remainder, offline from
the mirrored JS:

- **lsb.js 4-mask image decoding**: masks 1/2/3 over RGBA planes of every
  puzzle image (Puzzle_full, follow_the_white_rabbit, the archive assets/phase0-assets/puzzle.png,
  the eight tiles) — only the uniform-region noise class (mask-3 "printable"
  reads are the tile colours themselves: white = 0xff, red-base = 0x43).
  Independently confirms the concurrent session's 396-form pass (research-page
  log, 2026-12-11).
- **maze.js**: the 64-hex hash-URL paths as rectangles (2/4/8/16/32 cols) x
  the arrow orders (transpose / rev-rows / second-row-inversed / reversed) —
  0 readable reads.
- **weirdcrypto.js**: the nine custom-base64 alphabets (Megan-35, Tripo-5,
  Atom-128, Gila-7, Hazz-15, Esab-46, Tigo-3fx, Feron-74, Zong-22) over every
  base64-shaped object (the three blobs, the SalPhaseIon textareas, obj256) —
  no readable output, no Salted__ signature under any alphabet.
- **digraph.js**: a paired-letter substitution SOLVER (quipqiup front-end) —
  not a transform; the puzzle holds no paired-letter object. n/a.
- **Enigma**: own key space (~10^20 machine settings) — not runnable as a
  sweep; needs a crib and an Enigma hint, and the puzzle gives none. The one
  module left un-run, by design.

The SCWF module inventory is now exhausted short of Enigma.

## 27. G6's corpus leg — the 2020-window page text as brainwallet candidates (2026-12-11)

The archived corpus (the gsmg-puzzle-analysis Wayback captures + decoded
blobs + the live pages + the endgame captures) mined as 1-12-word runs and
single words, puzzle-normalised: **213,863 candidates**. GPU 3, cb16 stream
mode, against the 13 puzzle-owned addresses (exact -ih + the 4.247B all-set
witness): the SHA-2-256, SHA-3-256, Keccak-256, HD-seed2b and HD-seed2h
constructions — **all five, 0 matches**
(the only all-set print is the known sha256("causality") noise). The
2020-window corpus does not seed the third door or any puzzle address under
the plain constructions.

## 28. The six voice notes transcribed — no creator hints (2026-12-11)

`scripts/transcribe_voice_notes.py` (faster-whisper small, CPU int8; the HF
Python downloader is rate-limited unauthenticated — pull the model with curl
from `huggingface.co/Systran/faster-whisper-small/resolve/main/` and load the
local dir; av must be pinned <15, av 19 removed the `metadata_errors` kwarg
faster-whisper passes):

| Note | Len | Content |
|---|---|---|
| `audio_2024-03-07` | 18 s | Russian rant — a solver venting about buying tokens and going broke |
| `audio_1@31-12-2024` | 4 s | "Thank you for watching!" |
| `audio_2@30-04-2025` | 23 s | English — a solver: stopped solving, "sharing some informations… hope you're gonna solve it" |
| `audio_3@04-08-2026` | 48 s | **no speech** — and NOT plain noise: the deeper read (`docs/GSMG_VOICE_NOTES.md`) finds a **~15.5–32 Hz amplitude-modulated pulse structure** (the envelope spectrum's dominant band 31.3–32.7 Hz; 69 threshold peaks in burst clusters 0.45–2.6 s apart) — a sub-audible keyed signal — **withdrawn after the demodulation** (`VOICE-NOTES.md`, 2026-12-11): the carrier is 15.3602 Hz = 48000/3125, continuous and non-coherent, the tick counts threshold-unstable, no Morse/PAM/OOK decode — a recorded mechanical room hum with AGC pumping, not a keyed channel |
| `audio_4@08-12-2026` | 23 s | German — a solver on going public with something |
| `ec14602148…` | 1 s | Russian: "What needs to be done?" |

All six are solver voices, none creator-like (Jrk Bgrt's known register is
English); no hint content. The "tiny nudge" modality hunt: the voice notes are
now transcribed and mined like any text — **no creator-voice audio exists in
the export** (consistent with §5's finding that the creator never posted an
attachment).

## 33. The GSMG-CLEAN sync — the third door RETRACTED, and the corpus adjudicated (2026-12-11)

The `GSMG-CLEAN` clone (15 research docs, 470 MB) was read end to end and synced
against this repository. One adjudication outranks everything else in it.

### 33a. RETRACTED: `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` is NOT a puzzle door

The address we have treated as "the third door" — the top open lead, "an exact
offline oracle", creator-planted 2020-04-07 — is the **tip address of a
kangaroo/vanitygen tool**:

- The tool's own banner, posted in chat 2025-08-13 (transcript line 131895):
  `[# Pollard-kangaroo PrivKey Recovery Tool #] … [# Tips: 1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9 #]`
  ("based on engine of VanitySearch 1.15").
- **Source-verified**: `keyjoke/vs-kangaroo-hybrid` `main.cpp` line 455 prints
  `[# Tips: 1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9 #]` — the repo is a fork chain
  (Telariust/vs-kangaroo ← JeanLucPons/VanitySearch).
- A 2024 chat line says it plainly: "1NULY7… donation to vanitygen repo".
- GSMG-CLEAN 05 §4 concurs: "#5241 is Saber's post; #47068/#56452 identify a
  kangaroo-tool tip address."

**Consequence**: the 2020-04-07 funding from the creator's vanity wallet was the
creator **tipping the tool author** — consistent with the creator using
VanitySearch-family tooling for the `1GSMG1` vanity prefix. There is no puzzle
preimage to find; the "exact offline oracle" lead dissolves. The following are
retracted or reframed: the research page's lead 1, `BLOCKCHAIN.md` §8's "third
door" framing, `planted-addresses.csv`'s `open` row, and every "third door"
reference in the timelines. The remaining open surface after this retraction:
the interpretation/route from the opened plaintexts, the two-keys combine, and
the yin-yang/next-phase question.

### 33b. The other GSMG-CLEAN adjudications and gaps filled

- **The SalPhaseIon layout, exact** (01 §6): `[0:91]` DBBI · `[91:195]`
  matrixsumlist · `[195:765]` FAED · `z` · `[766:829]` lastwords · `z` ·
  `[830:859]` thispassword · `z` · `[860:895]` shabef+ourfirsthintisyourlastcommand ·
  `[895:959]` b64 line 1 · `[959:999]` enter · `[999:1063]` b64 line 2 ·
  `[1063:1075]` shabefanstoo. **The `z` at position 895 belongs to the
  ciphertext**; the circulated 127-char copy that drops it can never decrypt.
  Textarea 2 is ONE cosmic blob (1,792 b64 chars) — "14 blobs" is wrong.
- **The locked-envelope table** (01 §8): Terminal salt `b45a5e3d…` (96/80 B, sha
  `291dfd6f…`), SalPhaseIon short `3ab58534…` (sha `9e2831e1…`), Cosmic
  `2d3f6fe0…` (1,344/1,328 B, sha `b1895055…`). **The Terminal envelope was in
  chat 2020-05-09 13:44 UTC — ~30 hours before block 630,000** — so its key
  cannot come from the halving block. Creator #8569 (2023-06-10): "Correct."
  (Terminal not decrypted), "No." (not where the salph hint is), "Can't say"
  (X2SH).
- **The poster census** (01 §1): black 86, white 85, blue 15, yellow 9,
  `#fefefe` 1; the `#fefefe` cell = spiral index 163, holding bit 3 of byte 20
  (the `n` of "planted"; flipping gives `pla~ted`); the coloured cells sit on
  bit 7 of their characters (blue = odd code); the low bits spell `F73D92`;
  the QR is a stock encoding of the blockchain.com address URL (all
  Reed-Solomon syndromes 0, no stego); the 4 centre cells (spiral 192–195) are
  surplus; the rabbit covers 7 cells.
- **The Architect text, exact** (01 §5a): 1,539 letters; `PRIVATEKEY` at
  [479, 1238] (letters-only indexing; 480 in the 1,544-char form — always use
  letters-only); the speech contains **no `CHOICE`** (the film has five) — so
  "last words before archi choice" cannot point at a literal CHOICE; the
  change list (One→YOU, source→SOURCE CODES, program→PRIME BASICS, the 23/16/7
  re-key, added HOPEFULLY/ACTUAL PRIVATE KEY/BRUTE FORCING/WISE MAN
  ABOVE/HUNDRED FOURTY/CIAO BELLA; UNBALANCED EQUATION is in the film).
- **The checkerboard key tail is assumed** (01 §5b): the 149 digits never use
  cell 10 or cells 44–49 — the `. / J Q Z X W` tail is unproven (both `.` and
  `/` decode identically).
- **The L5 lead** (03 §2): DBBI's `bg` tokenisation (64 tokens / 16 codes) has
  the shape of a sha256 hex digest's repeat pattern — if DBBI *is* a
  substituted digest, the correct answer checks itself against DBBI with no
  envelope (chance ≈ 2⁻¹⁰⁰ per candidate; the exact gate is 2⁻²¹¹·⁷). The
  backcheck over every string ever tried (16.8 M strings, 1.1 × 10⁹ digest
  checks, 8/8 controls) gave **0 matches** — a real null for exactly those
  strings.
- **The "unforeseen hint" identified** (09 §1): #5966/#5969 (2021-03-01) —
  "You are at the prime part already???" / "Oh wait, shouldn't have said that.
  That might have been a hint 🤔." — with #6514 "Hush hush" pointing back to
  the colour poem #1710. Corroborated by #8446's stream order
  (yellowblueprimes → matrixsumlist) and #8000/#8330.
- **The straddle wordplay** (12 §2): "Raising the stakes without extra chances
  of winning" = a poker **straddle** — the wordplay that names the straddling
  checkerboard, which actually decodes the adjacent 149 digits. The older
  "never consumed by anything" claim is too strong.
- **The closed-system statements** (15): #9607 (2023-08-06, replying to "is
  there another URL… otherwise brute force?"): **"No need. You have all the
  info."**; #16624 (2023-11-24): internet still required? **"Nope."** —
  personal biography, new URLs, missing media and new hints are ruled out as
  required inputs.
- **The Dutch-lens corrections** (07): "price" = *prijs* = **prize** (throughout);
  "the better half" = his **partner** (the marker address may still enjoy the
  double meaning); the NOTES/music reading **weakened** (#66962 was a joke echo
  of his own "NOTE:"); "bunny" = *proefkonijn* (test rabbit — the bot's testing
  tier vocabulary); the Dutch forwards translated (the "welcome puzzle solved
  within 2 hours" confirms the April-2019 start).
- **The π(84)=23 correction** (14 M1): "23 prime cells" in DBBI's 84-cell parse
  is arithmetic (π(84) = 23), not independent evidence — only the 16 b / 7 be
  split and the parse's existence (0/20,000 shuffle controls) are evidence.
- **The printable-filter pitfall** (01 §5, 11 §1): the phase-3.2 plaintext is
  only ~60% printable — any sweep with a printable/ASCII gate would have
  DISCARDED the correct result. The community's `aesdecodemultiprocessing v5.py`
  bails on a non-printable first block: a real historical blind spot.
- **The structural key-format audit** (15): 38,615 retained outputs → 463,290
  unique valid scalars (raw32 both endians, hex64, base64-to-32, WIF-shaped,
  198 explicit half checks) — 0 valid WIFs, 0 marker/prize matches: keys are
  not already present in the recovered outputs.
- **The dead-end ledger** (04): the scoped null tables (millions of trials per
  family, with the weaker-null caveats — pre-Add.21 gates, the Base58Check bug,
  printable/English/hex64/top-5 filters) are the reference for what has
  actually been tried.
- **The site-state facts** (01 §10): unknown paths return a 9-byte `Hello :-)`
  404 (not a door); the 2026-09-12 root read "The lights are off. / Nine years
  of chaos ended. One mystery remains. / Follow the white rabbit →"; Wayback
  captures of made-up paths after July 2026 are placeholders.
- **The next-move prediction** (01 §9): the halving pattern (blocks 630,001 →
  840,725) suggests the next move around block 1,050,000 (~2028) — a guess
  from the pattern.

## 34. The DEEP_RESEARCH_REPORT adjudication + the creator-message catalog (2026-12-11)

Two GSMG-CLEAN sources synced: `evidence/web_archive/DEEP_RESEARCH_REPORT_2026-09-12.md`
(the web-archive deep research) and `telegram/sourcebooks/CREATOR_MESSAGES.md` (the
complete creator-message catalog — 493 ID-anchored messages from both exports,
2018-04 → 2026-09; the citation source for every creator statement in these records).

### 34a. What the deep-research report establishes (stronger than our prior records)

- **The Decentraland clue is recovered from a primary, content-addressed source**: the
  Catalyst API returns the scene deployed at parcel −41,−17 on **2020-02-20T15:12:16Z**
  (entity `QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v`, owner
  `0x5D801b2B…`, title "GSMG.io Puzzle piece"); all four objects (the entity JSON,
  `bin/game.js`, `scene.json`, `sounds/puzzlepiece.mp3`) **recompute their advertised
  CIDv0 hashes exactly** — stronger than any community mirror.
- **The scene's original TypeScript is recovered from the inline source map**
  (`01_01_game.ts`): a cube at (8,1,8), the AudioClip, a click-to-play-once handler,
  nine boxes arranged as a question mark, the text "GSMG.IO / 5 BTC PUZZLE CHALLENGE".
- **The deployment is tied to the creator**: his parcel screenshot (message #1743) has
  a Unix time **19 min 41.8 s after** the Catalyst deployment; #1837 "Only −41,−17
  matters".
- **The MP3 frame anomaly is quantified and separated from interpretation**: frames
  **4, 15, 131** are the three internal frames with header `fffbe240` and mode
  extension 0, and the three highest L−R energies (0.0150/0.0182/0.0188 vs the next
  ordinary 0.0077); a pinned 2021 community script independently isolates the same
  three frames. **No second message is established** — the (4,15)/(131=32nd prime/S=32)
  numeric pattern is a multiple-comparison-prone test lead only. The side-channel
  periodicity (the strongest L−R lag 684 samples = 64.47 Hz, r = 0.936) characterizes
  the engineered carrier of the visible spectrogram.
- **The URL census is the largest**: 2,994 Wayback capture rows → 831 exact URL
  strings across eight hosts; urlscan adds nine; **Certificate Transparency adds three
  historical hosts** (`api.gsmg.io`, `api-staging.gsmg.io`, `openpgpkey.gsmg.io` — no
  A/CNAME, no archived paths); 843 observed-or-inferred candidates total. On a fresh
  GET test of the supplied 403 URLs: 19 × 200, 384 × 404 — and historical 200s include
  arbitrary-path Vue fallbacks, so **a 200 capture is not proof a named page existed**.
- **Only four routes have recovered puzzle-bearing evidence**: `/puzzle`,
  `/theseedisplanted`, the choiceisanillusion route, the `89727c…` route;
  `/phase1verification` is the verified POST target (its archived GET is the generic
  shell).
- The misinformation controls: genuine puzzle bodies distinguished from generic-shell
  and parked-domain captures; the inventory is provenance-qualified.

### 34b. The creator-message catalog (the ID anchors)

`CREATOR_MESSAGES.md` anchors every creator statement used in these records:
Hint 1's poem = **#1710**; the halving/second-door message = **#3923** (2020-05-11);
the SalPhaseIon hints = **#6491/#6509/#6514** (2021-03-14/15) with the unforeseen
"prime part" at **#5966/#5969** (2021-03-01); the 2023-02-23 binary = **#8446**; the
Terminal Q&A = **#8566–#8569** (2023-06-10); the closed-system statements =
**#9607** (2023-08-06, "No need. You have all the info.") and **#16624** (2023-11-24,
"Nope."); the July 2026 session = #66549–#66976; the Decentraland screenshot = **#1743**
and "Only −41,−17 matters" = **#1837**. Cite creator statements by these IDs.
