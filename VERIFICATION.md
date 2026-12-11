# GSMG.IO 5 BTC puzzle — verification record (2026-12-10)

Hands-on verification of the claims gathered in the 2026-12-10 fork/issue
sweeps. Every check below was run locally against primary artifacts; the
oracle used is the catalog's certified `tools/oracle.py` (selftest passed
2026-12-10: address half, AES half, MD5-fails-where-SHA-256-succeeds).

## 1. BESCLLC's `yellowblueprimes` decode — VERIFIED as a token decode (not a key)

Claim: yellow=9, blue=15 → primes≤9 sum 17, primes≤15 sum 41 → `(-41,-17)`.

- Colour census (centre-sampled 14×14 cell centres of `puzzle.png`,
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
at `follow_the_white_rabbit.png`) is the actionable part.

## 3. The #128 MD5 chain — REPRODUCED END TO END; both 80-byte locks OPEN

Reproduced locally from primary blobs (`salphaselon_blob.txt`; the phase 3.2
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
  marker, the first 128 chars match `salphaselon_blob.txt` exactly. The
  circulating `KeJUq`/`Kejuq` variants are corruptions; `KejUq` is correct.
- Capture digests show the page's content evolution: 2023-06 (`PIS4DL63…`),
  2023-11, 2024-11, 2025-10/11 (`SEC427LC…`), 2026-04, then 2026-09 onward
  a stable digest (`MPBQUT3K…`, ~3.3 KB) — the parking page, confirming
  gsmg.io is dead.

## 7. Hint provenance — the #104 questions, answered from the merged corpus

The merged fork material (FINDINGS.md's dated admin-message corpus + the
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

`follow_the_white_rabbit.png` (350×350 = **14×14 grid of 25-px cells**, the
same format as `puzzle.png`) is the **second layer** the chat theorized
("colors and url can be created separately", transcript #81900):

- Cell census: K86 / W85 / **B15 / Y9** (the same colour signal as
  `puzzle.png`) + **one off-white cell (254,254,254) at (7,4)**.
- The spiral decode (down-first, K/B=1, W/Y=0) gives the **same URL**
  (`gsmg.io/theseedisplanted`) — but the tail differs: **`0000` here vs
  `0100` in puzzle.png**.
- The grids differ in exactly **2 cells**: (7,6) — puzzle.png BLACK →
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
pixel dump and the nest grid are in `_telegram/…/_files/`.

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
- **`puzzle.xcf`** — Ash's GIMP layered edit of `puzzle.png` (Nov 2024);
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
