# Endgame — SalPhaseIon / Cosmic Duality (resolution status)

> **Reading guide — full review of 11/09/2026:** this file preserves
> historically incompatible conclusions. "Validated", "proved" and "closed"
> must be read with the scope of each test and its later corrections. No
> opening of SMALL, TAIL32 or COSMIC has been demonstrated. Reading the 2,923
> lines preceding this note recovered X's original script and confirmed that
> it matches the local reconstruction. See
> [reconciliation, sources and limits](../../_work/endgame_review_2026-09-11/LEITURA_ENDGAME.md).

**Verified** consolidation of the endgame state of the GSMG.IO 5 BTC puzzle.
Principle: the puzzle **has a solution** — what is signal and what has already
been refuted is recorded here, so dead ends are not repeated. Negatives are
reported because they *narrow* the problem. Sources: GitHub issues/PRs
(#68, #82, #88, #93), the Telegram export (`result.json`), and our own local
verification.

## On-chain
Prize still **not claimed**: ~1,256 BTC in
[`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`](https://www.blockchain.com/btc/address/1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe)
(≈125 txs, all "dust"). No public "solution" is real.

## The real frontier
**Correction 2026-08-30:** Chain1→4 is a reproducible construction, not a
validated solution. The first "plaintexts" have high entropy and passed only
the PKCS#7 padding check; re-encrypting the same bytes and obtaining the same
hashes is not an independent oracle. [Issue #104](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/104)
documents the retraction. The verifiable frontier goes back to deriving the
password that produces semantic plaintext in the original AES blobs of the
SalPhaseIon/Cosmic page.

Reproducible sweeps from this correction:

- `solver/salphaseion_passphrase_sweep.py`: 231,993 passwords derived from the
  page's tokens, the Architect scene (including original punctuation) and the
  primary hints; 1,780 random paddings, no plaintext with ≥85% ASCII in the
  small blob;
- `solver/architect_sum_attack.py`: pairing of the row/column sums of the
  14×14 matrix with the 14 line endings before `SELECT`, and of the 15 `faed`
  sums with the last 15 words; 6,492 passwords, zero semantic plaintext;
- `solver/dbbi_repeat_attack.py` and `solver/joint_attack_v2.py`: the literal
  sums of the `dbbi` block in 7×13/13×7, three mappings and two cipher
  families produced 33,350 + 6,696 constructions; the best score (`-6.637`)
  fell below English (`-4.5`);
- `solver/faed_matrix_sum_attack.py`: `faed` in 15×38 with a=0 produces the
  list `[140,171,129,168,150,174,184,176,188,179,175,179,169,164,163]`. The
  first value repeats the "hundred fourty" of phase 3.2 and the last repeats
  the spiral index `163` of pixel `#FEFEFE`, a new structural fit. As BIP39
  indices, the list ends in `behave` with an invalid checksum; keeping the
  160 entropy bits and recomputing only the checksum swaps the last word for
  `bike`. About 720 thousand BIP32/BIP44 derivations, with and without
  checksum and with literal passphrases, did not generate the prize address;
  2,436 forms of the list also did not open the AES.

The 2026-08-20 sections below are preserved as a history of hypotheses and
tests, but their claims of "canonical", "real" or "validated" must be read as
refuted by this correction.

The endgame reduces to decoding **two strings** over the 9-symbol alphabet
`a–i`, both extracted from the SalPhaseIon page:

| String | Size | Nature (measured) |
|---|---|---|
| **`dbbi`** | 91 = 7×13 | **structured/decodable key** — IoC 0.151 (uniform-9 = 0.111); `b`=27%,`e`=20% |
| **`faed`** | 570 = 15×38 | **high-entropy payload** — IoC 0.118 ≈ uniform, no repeated n-grams |

- **Cipher family = VIC / straddling checkerboard**, validated by reproducing
  the already-solved phase 3.2.2 (`INCASEYOUMANAGE…`). `matrixsumlist` = a
  mod-9 over-encryption step.
- Key↔grid match: `len("matrixsumlist")=13` ↔ `dbbi`(13×7);
  `len("lastwordsbeforearchichoice"+"thispassword")=38` ↔ `faed`(15×38).
- **Pipeline:** `sha256(first hint)` → decodes the key of `dbbi`/`faed` →
  **ANSWER** → `sha256(ANSWER)` = AES key → opens Cosmic Duality. (reading of
  "shabef … ans too")
- **The blocker is interpretive, not computational.** Each guess pins only 1
  of ≥4 unknowns (checkerboard alphabet + `a–i`→digit mapping + transposition
  + keystream), and there is no verification signal until the AES loop closes.
  Blind search does not converge (PR #93's joint 4-parameter attack tried
  4904 forms → 0 hits).

## Campaign 2026-07-14 — GPU/oracle framework + 8 control-validated fronts (DO NOT repeat)
I built a reproducible harness in `solver/` (local Llama proposes, the GPU
cryptanalyzes, HARD oracles judge: BTC address / BIP39-checksum /
AES-padding). Each GPU engine is **control-validated** (it recovers a *known*
encrypted English text, so its negatives carry weight — they are not
incapacity). All fronts below came out NEGATIVE by oracle:

1. **Short-period Bifid** (`gpu_search.py`): GA on GPU, period-15 control =
   100% match. On faed: stalls at −5.5 (noise). Period-570 (which yields
   BTCSEED) is undecipherable by square search (the CANON square is given by
   the dbbi, not searchable).
2. **Straddling checkerboard / VIC** (`gpu_checkerboard.py`): the proven
   cipher of phase 3.2.2; fitting 9 symbols → 7+9+9=25 slots. Control 100%.
   On faed: −5.6 (noise).
3. **Trifid / base-3** (`gpu_trifid.py`): 9=3², 570×2=1140=3×380. Control
   87%. On faed: −6.8 (worse than noise).
4. **Direct key** (`seed_sweep.py`): faed(base-9)/BIF(base-26)/trigrams →
   priv key + BIP39 (canonical + 11-bit indices), 2 endiannesses → 50 priv +
   250 BIP39, 0 hits.
5. **Community keywords** (`interpret.py`): llama3 read 1088 messages about
   the "first hint" → 96 Polybius squares tested against the oracle. None
   beats the CANON.
6. **Prime basics** (`prime_attack.py`): VERIFIED fact — in the dbbi, `d` is
   the only letter appearing only at non-prime positions. 104 constructions
   (prime masks, zeroing D, prime keystream) → 0 solves, top −5.28.
7. **matrixsumlist+enter** (`matrixsum_attack.py`): the real LIST of sums
   (row=[6,10,8,7,6,
   6,5,4,9,9,7,8,7,9]) as mod-9 keystream and columnar transposition,
   before/after the Bifid. 186 constructions → 0 solves, top −6.36.
8. **Phrases given by the page** (`focused_aes.py`): sha256("our first hint
   is your last command") and all phrases
   (lastwordsbeforearchichoice/thispassword/enter) with the HASHTHETEXT
   grammar against SMALL/COSMIC → 185 passwords, 0 hits.

**Structural corrections from this campaign (raw re-reading, without
assuming BTCSEED):**
- `enter` (2nd abba section) is **embedded in the AES blob**, between the two
  base64 chunks (`...rd9` `z` `[enter]` `QvX0...`) — it is **not** an
  instruction of the faed.
- the `z` between the chunks is **necessary** for the SMALL base64 to close
  (128 chars → ct 80B).
- SMALL as `c1z` alone (2 blocks) also does not open with the given phrases.

**Meta-conclusion:** the computational space of known hypotheses is
exhausted; everything built on the BTCSEED anchor fails. It is possible that
BTCSEED is a coincidence (the B/C/D/E bias favors the word). The real unlock
= new external info (the creator's next hint) or a reading of the faed that
the fixation on BTCSEED blinded. Control via the `/gsmg-solver` skill.
## FALSE dead ends — verified locally (DO NOT repeat)
1. **Base-9 affine (issue #51)**: the `faed`(570) block → "Cryptography is the practice…"
   via affine (a=5,b=8). **False**: its key generates hex `29d23a21…`, not the posted
   `43727970…` ("Crypto…"); none of the 54 invertible affine keys yields ASCII.
   Hallucination.
2. **XOR key `818af53daa…`** (issues #69/#79/web): reproduces from the XOR of sha256 of
   7 tokens, but **does not decipher** (PKCS7 padding of the last block invalid;
   independent of the IV).
3. ~~**XOR key `a795de117e4725…`** (PR #68): also fails the padding as direct `-K` in
   the salted format.~~ **CORRECTED 2026-07-23 — the dead end was WRONG.** `a795de11…`
   is **not** a `-K` key: it is the **PASSPHRASE** of the Cosmic (the 32 RAW bytes via
   EVP_BytesToKey/MD5, like `openssl -pass`). Re-verified locally: PKCS7 padding
   **valid** (0x01) → **1327 bytes**, `sha256 = 4f7a1e4efe4bf6c5…a5e9c081` (community
   anchor, exact match). The body is 38.9% ASCII — near-random **on purpose**: it is a
   bit matrix, not text (which is why `aes_open`, which requires ≥90% ASCII, always
   returned `[]`). See the "GalloClaudio64 chain" section below.
4. **Direct AES passwords**: padding oracle over hundreds of thematic candidates
   ({raw,upper,lower,sha256hex} × {sha256,md5} KDF) on the Cosmic **and** the small
   SalPhaseIon blob → only false positives (~expected by chance; all <45% ASCII).
   Confirms the pipeline requires decoding `dbbi`/`faed` **first**.
5. Refuted by PR #93 (with null-model): "matrixsumlist triangle" (apophenia),
   steganography in the PNGs, book cipher (Cosmic 0/27, Game of Logic 1/27).

## FALSE dead ends — session 2026-07-14 (verified locally, code in the scratchpad)
Five tests, all NEGATIVE but each narrowing the problem. Each script is
reproducible and uses oracles/controls (not a guess):
6. **Monoalphabetic substitution over `BIF_REST`** (the 563 chars after BTCSEED):
   hill-climb with 40 restarts × EN quadgram model (corpus = `result.json`) and
   BIP39. **Control validated**: a real 563-char English text encrypted by random
   substitution was recovered at **97.3%** (score/char −4.37). The real `BIF_REST`
   scores **−5.45** — worse than a random 25-string (−4.56). **It is neither English
   nor BIP39 by substitution** (consistent with the B/C/D/E bias and IoC 0.094).
7. **Bifid period**: sweep 2..570 of the transposition period, including the thematic
   `101`(matrixsumlist)`,91,13,38,7,15,16,140,163`. **Only period 570 (full length)
   produces `BTCSEED`**; no other period gives readable output or an anchor word.
   The Bifid transposition is whole-message, not in blocks.
8. **Taught method (a–i→1–9 → base-16 → hex→ASCII)** applied to the whole `faed`.
   This is the method the README itself uses right above the faed; **I reproduced
   `lastwordsbeforearchichoice` and `thispassword` exactly** (proof of correct
   application). On the full `faed` → garbage (33% ASCII). The long payload does not
   use the same method.
9. **`matrixsumlist` as mod-9 keystream over `faed`** (the "over-encryption"):
   **row** sums `[6,10,8,7,6,6,5,4,9,9,7,8,7,9]` and **column** sums
   `[8,10,8,10,8,7,3,6,7,5,9,6,6,8]` (both sum to 101), addition **and** subtraction,
   all 14 offsets, before the Bifid — **all destroy the BTCSEED**. Columnar
   transposition by matrixsumlist likewise. **BTCSEED comes out of the RAW `faed`**:
   matrixsumlist is NOT pre-Bifid over-encryption over the faed (link "(a)"
   eliminated — its role, if any, is elsewhere: alphabet, dbbi, or post-Bifid).
10. **`BIF`/`BIF_REST` as direct key material** (HARD oracles: compressed/uncompressed
    BTC address vs. `1GSMG…` and target h160 `a9553269…`, BIP39 with checksum, WIF):
    base-5 refraction of the square coordinates, A1Z26→BIP39 indices, base-26→
    priv, nibble→hex, `sha256(*)`. **Zero real hits.** The only "valid BIP39" is a
    degenerate false positive (9/15 distinct words, all among the first 26 of the
    wordlist — a ~1/32 checksum coincidence; it does not derive a related address).

## FALSE dead ends — session 2026-07-19 (vector graph + color-prime clues)
New approach: I built/ran a **local textual vector graph** over README, docs,
solver and `result.json` (`solver/vector_graph.py`, 7456 chunks) to pull non-obvious
semantic connections. The graph surfaced three recent Telegram leads:
`abcdefghi → 2 56 1 34 789`, `yellow blue prime sum list (17,41)` and
`24 colored squares = 24 primes < 91 = len(dbbi)`. All were converted into small,
falsifiable tests with hard oracles:

11. **Permutation `abcdefghi→256134789` + `17/41` as alphabet/square/password**
  (`solver/alphabet_group_attack.py`): 273 constructions. I tested the direct and
  inverse permutation, Bifid squares derived from the reordered prefix, thematic
  keywords `YELLOWBLUEPRIME1741`, `MATRIXSUMLIST1011741`, thematic periods
  `[570,285,190,114,95,57,41,38,19,17,15,13,7]` and direct/sha256 passwords.
  **Zero hits** on AES SMALL/COSMIC and privkey. The best candidate remained the
  canonical baseline `BTCSEED...` (`identity|canon|p570`, score −5.577).
12. **24 colored squares ↔ 24 primes below 91 applied to the `dbbi`**
  (`solver/colored_prime_dbbi_attack.py`): 182 constructions. I mapped the spiral
  sequence `BBBBYBBBYYBBBBYBBYYBYYBY` to the 1-indexed primes
  `[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]`;
  zeroed/removed/replaced letters at the yellow/blue primes and used the mutated
  `dbbi` as a Bifid keyword source. **Zero hits** on AES/privkey. Mutating yellows
  does not change the canonical square; mutating blues worsens readability.
13. **`Y=17`, `B=41` as mod-9 keystream applied directly to the `faed`**
  (`solver/color_prime_faed_shift.py`): 208 constructions. Structure tested:
  `len(faed)=570=6×91+24`, six blocks of 91 + a tail of 24; at the 24 primes of
  each block, convert `a-i` by the clue
  `a→2,b→5,c→6,d→1,e→3,f→4,g→7,h→8,i→9`, add/subtract `B=41≡5` or `Y=17≡8 (mod 9)`,
  with `FEFEFE`/prime 73 as original/neutral/blue/yellow; then canonical Bifid and
  oracles. **Zero hits**. The best outputs with `nonprime=to_a` are artificial
  (`ETET...`) and worse than the baseline; with `nonprime=keep`, none improves the
  canonical `BTCSEED`.

**Balance:** the color-prime front in its natural readings is now also covered by
reproducible negatives. The `abcdefghi→256134789` lead seems useful as a community
annotation, but not as a direct permutation of the alphabet/payload. Still missing
is an **unequivocal** operation connecting `yellow blue primes`/`FEFEFE` to the
pipeline without destroying the only robust signal (`BTCSEED`).

## Creator clues (Jrk Bgrt / @SoWut) — Telegram
- "At least a **prime number** is very important to get any further." (2023-01-09)
- "Some characters need to be **'zeroed out'**." + "prime positions" (2021-12-26) — in
  the `dbbi`, the letter `D` is the only one outside a prime position.
- "Another door might be found on **{1},{4},{21}**" (2021-04-01). (cf. escape digits ≈ 1,4)
- "Are you really looking for **just the btc…**?" (2023-08-03) — the target is a seed/key.
- "It **can be solved**, albeit very difficult… you have to understand how to interpret
  all the hints." (2023-04-14)
- Decentraland: audio → spectrogram → **HASHTHETEXT**.

## "btcseed" — VERIFIED as a real signal (but the loop does not close)
I reproduced and tested Sycorax's claim rigorously (my own, 2026-07-08):
- **Bifid(`faed`, period 570)** with the alphabet `DBIFHCEGAKLMNOPQRSTUVWXYZ` —
  keyword = first-occurrence order of `dbbi` (`d,b,i,f,h,c,e,g`) + alphabetic filler
  (**canonical** Polybius construction) → **`BTCSEEDDEOEMCKEAD…`**. Reproduction
  confirmed.
- **Null-hypothesis test**: over 3000 fully random alphabets, **0** give "BTCSEED";
  fixing the keyword and randomizing only the filler, **1/3000**. That is, the
  canonical alphabet derived from `dbbi` (the structural partner of `faed`) hits an
  extremely rare and thematically perfect event. **It is signal, not apophenia** —
  the direction `dbbi`→keyword, `faed`→Bifid is very likely correct, and "btcseed"
  is an **embedded header**.

**But the loop does not close (yet):**
- The 563 chars after `BTCSEED` are **not** English (dominant B/C/D/E freq.);
  hill-climbing the filler (anchored on the `dbbi` keyword, over the 570 chars) does
  **not** make them readable.
- `sha256(Bifid output)` (several forms: full/rest, upper/lower, hex/raw) opens
  **neither** the small SalPhaseIon blob **nor** Cosmic Duality → the mechanism is
  not direct Bifid→sha256→AES.
- `dbbi` as a running key (Vigenère mod 26, ±, over the Bifid output) does **not**
  reveal the rest. `dbbi` via Bifid also gives no text.

**Implication:** "btcseed" is a REAL, verified foothold. What is missing is **a
single interpretive step** between the header and the seed (the exact nature of the
563 post-header chars — possibly high-entropy seed material by design, or a 2nd
layer with a still-unknown parameter). This is the most promising attack point of
the endgame.
## Exhaustive attack on the 563 post-"BTCSEED" chars (12 families, verified by oracles)
I ran a multi-agent attack (12 families × real code × hard oracles: `aes_open`,
`bip39_valid`, `wif_valid`, `priv_to_address` vs. `PRIZE_ADDR` and `TARGET_H160`),
with adversarial re-verification. Result (2026-07-08):
- **No solve.** Zero hard oracles passed in any family: no password opens
  `SMALL`/`COSMIC`; no key extraction matches the targets; no real WIF/BIP39.
  Covered: BIP39, direct-key, Vigenère/Beaufort/autokey on the rest, sweep of 2760
  alphabets×periods, decode of the `dbbi`, injected-AES-key, z-segments method,
  positional/primes/{1,4,21} extraction, refraction, matrix-keystream, dbbi+faed
  combination.
- **CORRECTION (apophenia brought down by verification):** the "285-pair structure"
  (even indices of the Bifid output ⊂ `{B,C,D,E}` = the 2×2 corner) **is a
  mathematical artifact** of even period over A-I input (which only occupies rows
  0-1 of the square). 2000 random A-I strings reproduce it; odd period 569 breaks
  it. **It is not signal** — do not confuse.
- **Quantitative characterization of `BIF_REST`:** 25 letters (A-Z without J),
  strong bias (C=95,D=86,E=76,B=65), H=3.88 bits/char, **IoC=0.094** (above English
  0.067; well above random-25 0.04), χ²=779. It is **not** clean random seed
  material — the bias is dominated by the Bifid+A-I mechanics. Signature compatible
  with a pending 2nd substitution layer, OR with the real material not being in raw
  `BIF_REST`.
- **Balance:** the only robust fact remains the **"BTCSEED"** header (0/3000 in the
  null test) — real, but **sterile**: it does not extend, and no transform of the
  rest closes an oracle. This weakens (does not kill) the Bifid hypothesis: btcseed
  may be a real header whose payload method is still unknown, or a rare coincidence
  of the canonical alphabet.

## Phase 1 — the "second door" (a real creator clue, NOT solved by anyone)
The creator left clues that the phase-1 14×14 matrix has MORE than the URL
`theseedisplanted`: *"only one door... the rabbit's nest may contain a whole lot
more"*, *"Roses are White but often Red. Yellow has a number and so does Blue"*,
*"another door might be found on {1},{4},{21}"*, *"prime numbers... some
characters need to be zeroed out"*. Investigation (own + community search):
- **`matrixsumlist` = 101** = the matrix sum (total of 1s) — verified. It is a
  **password component** of the endgame (issue #32:
  `sha256([dbbi]+101+[faed]+[lastwords])`), but #32's exact guess
  (`gsmg101adressapril`) does **not** open the blobs. The `101` is the missing
  phase-1→endgame link, but insufficient without decoding dbbi/faed.
- **Blue/yellow colors** = parity (blue=1/yellow=0) → redundant with the URL. The 24
  colored cells sit exactly at the zero-based spiral indices `7,15,23,...,191`, that
  is, at bit 7 of each of the 24 bytes; the sequence `BBBBYBBBYYBBBBYBBYYBYYBY`
  matches bit for bit the LSBs of `gsmg.io/theseedisplanted`. Therefore the "local
  position + color sign" hypothesis has only the constant offset 7: the two
  orientations produce `nztn'pv6malzll]pziehgml]` and `` `lf`5bh({o^l^^kblwsZu{^k ``,
  both noise. QR = the address only. No hidden red in the matrix (`guy29278`'s stego
  claim does not hold; contested by `wat96`). 16 color→bit mappings × traversals
  (spirals/rows/columns/diagonals) → only the 1st door appears.
- **Numeric reading of the colors — new, reproducible signal:** filtering the 24
  colored cells in row-major order, yellow=`1` gives `0x41D464` and blue=`1` gives
  the complement `0xBE2B9B`. In the original palette, blue=`#3F48CC` and
  yellow=`#FFF200`; the sums of the hex digits are `54` and `47`. Thus
  `54+47=101` explains `matrixsumlist` and `54-47=7` explains the Chain4
  marker/operand `+-...7`. The link is strong, but it still does not by itself pin
  the final key.
- **FEFEFE pixel** ("1 white square different", issue #14): exactly 1 cell
  (254,254,254 instead of 255) at position **(7,4) = spiral index 163 (prime)**,
  in front of the rabbit. Community: *"we just have no clue what to do with it"*.
- **`{1},{4},{21}`** = probable troll (1-Apr-2021, hint day + rickroll).
- Readable community attempts — `SEND THE BLUE TO SET HEX` (XOR dbbi×faed +
  blue/yellow mask) and `key eyes` (prime row sums) — classified as **coincidence**
  by the most rigorous analysts; none validates on an oracle.

**Honest balance:** the second door is a real clue, but it has **never been
solved** — neither here nor by the community after years. The `101` and the FEFEFE
pixel are real facts; the mechanism that turns them into the key remains unknown.

## Endgame map (verified synthesis of ALL phases)
I re-derived and verified from scratch phases 1→3.2.2 (a 19-agent workflow) and
correlated the hints. The method is partially *specified* in the decoded texts:

- **Pipeline (SalPhaseIon reading order, verified):** `DBBI[91]`
  (key/keyword-source, digits a-i=1-9) → `matrixsumlist` (use the sum list of the
  Phase-1 matrix) → `FAED[570]` (payload) →
  `lastwordsbeforearchichoice`/`thispassword` (decoded FAED = AES password) →
  `shabef`(=sha256) `our first hint is your last command` → **SMALL blob** →
  `shabef ans too` (sha256 of the answer too) → **COSMIC blob**. Rule: each answer
  is sha256'd → the next blob's password. Likely COSMIC.pw =
  `sha256(plaintext of SMALL)`.
- **Technique family (proven in 3.2.2):** source phrase → first occurrences →
  Polybius square/checkerboard → filler (FREE tail, underdetermined) → decode with
  escape digits. DBBI plays the source-phrase role (`DBIFHCEGA` = start of
  `CANON_ALPHA`); Bifid 5×5 (I=J, period 570) over FAED already yields the
  **BTCSEED** header (verified). The 563 post-BTCSEED chars remain unreadable →
  2nd layer OR still-wrong alphabet/period/transposition.
- **Password grammar (verified F2→F3):** concatenate N ordered parts without
  separator → SHA256 hex → openssl pw. Modifiers `aa`(lowercase)/`aBa`(preserves
  case)/`enf`(removes space). Terminal operation = `HASHTHETEXT` (UPPERCASE sha256
  without space; proven: sha256(
  GSMGIO5BTCPUZZLECHALLENGE+addr)=89727c…=the endgame URL).
- **Key numbers of the texts:** 23 ciphers / 16 encryptions / 7 intertwined
  passwords ("FIND THE ACTUAL PRIVATE KEYNOTE", "BRUTE FORCING MIGHT BE REQUIRED"),
  140, **1141** (=escapes 1,4), **101** (matrixsum, prime), **163** (FEFEFE, prime),
  91=7×13, 570=15×38, 15/9 (blue/yellow). "REINSERTING THE PRIME BASICS" +
  "RETURN TO THE SOURCE CODES".
- **Goal:** "HALF AND BETTER HALF" / Cosmic Duality = **TWO** private keys (2 blobs).
  Validate the final product via `priv_to_address == PRIZE_ADDR`.

**Unresolved links (the strongest):** (a) the exact use of `matrixsumlist` (row vs
col) over DBBI/FAED; (b) the alphabet/filler/period/transposition that makes **the
whole BIF_REST** readable (today only BTCSEED comes out); (c) the real SMALL
password (=decoded FAED); (d) the DBBI's role beyond keyword-source. **The 9
correlated hypotheses were tested with an oracle → all NEGATIVE.** The
family-method is mapped; the exact parameters nobody has pinned are missing.

## PENDING front closed — monoalphabetic hill-climb over BIF_REST (2026-07-23)
The `ENDGAME.md`/`solver/README` listed substitution over `BIF_REST` (25 letters)
as the pending rigorous test. **Run and closed** (`solver/bifrest_hillclimb.py`,
hill-climb with EN quadgrams + statistical control):
- **Control**: a known 563-char English text, encrypted by random substitution over
  the same alphabet (A-Z without J), was **recovered at 100%** (score −4.11). The
  engine works → the negative below carries weight; it is not incapacity.
- **Real BIF_REST**: best score **−5.52** (10 restarts), far below the EN ceiling
  −4.11. The top plaintext is garbage (`AILIDEBIMAYONEYABOAENAB…`). **It is not
  English by monoalphabetic substitution** — confirmed, no longer merely suspected.
- **IoC = 0.0938** — *above* English (0.067), not below. Freq. C=95,D=86,E=76,B=65
  (45% in 3 letters). Signature of **systematic repetition** (transposition/periodic
  keystream or the already-diagnosed Bifid+A-I artifact), not of natural text under
  substitution.
- **AES**: plaintext (raw/upper/lower/sha256) as password → **0 hits** on
  SMALL/COSMIC.
- **Balance**: the last known monoalphabetic front is covered by a control-validated
  negative. It reinforces that, if BIF_REST is text, it needs a 2nd layer
  (transposition or keystream), not substitution — the bottleneck remains
  interpretive (pinning alphabet/keystream via the "first hint"), not computational.

## Where the endgame really stands
Even with a verified exhaustive attack, the bottleneck is the one already diagnosed
by PR #93: the **interpretation of the "first hint"** that pins the
checkerboard/cipher alphabet is missing — the AES oracle is binary (no gradient),
so blind search does not converge. Real next steps:
- **Substitution/hill-climb over `BIF_REST`** (25 letters): **ALREADY RUN AND
  CLOSED** (see section above, 2026-07-23) — control-validated negative. Do not
  repeat.
- **Joint 4-parameter attack** (PR #93 `_work/joint_attack.py`): the only correct
  computational path — it only wins if the checkerboard alphabet is a natural
  candidate (the "first hint"). Expand the seed-alphabet set with the canonical
  construction of `dbbi`.
- **New official hint**: the creator said he would release one more if unsolved.

## Fronts closed in this session — endpoint/password + post-Bifid transposition (2026-07-23)
Besides the BIF_REST hill-climb (above), I closed three more deterministic fronts,
all with a hard oracle (AES SMALL+COSMIC / priv / BIP39). Scripts in `solver/`,
logs in `_work/`:

1. **Does the SalPhaseIon page have hidden text?** — `_work/salphaseion.html` (raw
   Wayback HTML, decompressed). **NO**: only the 2 `<textarea>`s (dbbi/faed already
   transcribed) + 1 script. No text outside the known content. Same for
   `theseedisplanted` = phase 2 (hidden form already solved with
   `theflowerblossoms…`), not a new door.
2. **`first hint`/matrix/URL-hash as AES password** (`solver/first_hint_sweep.py`,
   56 cands): the 14×14 matrix (with/without space), the URL hash `89727c…`,
   `GSMGIO5BTC…`, the colors phrase, `our first hint is your last command`,
   `ans too`, `shabef`, `followthewhiterabbit` — each in raw/sha256hex × forms.
   **0 hits.** (result.json confirms: the community already exhausted this.)
3. **Decoded ANSWER phrases as password** (`solver/answer_phrase_sweep.py`, 78
   forms): `lastwordsbeforearchichoice`/`thispassword` concatenated/spaced/
   `enter+…`, in raw/sha256/double-sha256. **0 hits.** (result.json: the community
   tested `matrixsumlistenterlastwordsbeforearchichoicethispassword…` with openssl
   md5/sha256 — same.)
4. **POST-Bifid columnar transposition** (`solver/bifrest_transpose.py`, 164
   constructions): `matrixsum_attack.py` only transposed BEFORE the Bifid; here I
   transposed BIF_REST **and** the full BIF by grids of thematic width
   (91,13,38,7,15,19,…570), with columns read in natural order, rowsum, colsum
   **and the matrix spiral order** (validated: it decodes `theseedisplanted`
   exactly). **Top score −5.577 (pure CANON baseline), 0 oracles opened.**
   Post-Bifid transposition reveals no text — negative.

**Session balance:** 6 fronts closed, 0 solves. Confirmed (empirical + community)
that the bottleneck is NOT computational. All "endpoint" routes (phrase→hash→AES)
and mechanical transposition routes are covered by negatives. The unlock requires
the interpretive piece that pins the 2nd layer — nobody (the community in ~6
years, nor this session) has found it.

**Technical pending item:** `_work/joint_attack_v2.py` is corrupted on disk
(`ENDGAME.md` calls it the "only correct computational path"). Restore via git
before any future computational campaign.

## joint_attack_v2 RECONSTRUCTED and tested — last computational route CLOSED (2026-07-23)
The original `joint_attack_v2.py` got corrupted and was never committed (no git
history). **I rebuilt from scratch** (`solver/joint_attack_v2.py`) the front no
script had combined: over-encryption (keystream `matrixsumlist` mod-9) applied
**BEFORE** the straddling checkerboard, with an alphabet **derived from the dbbi**
— not random search. Motivation: `checkerboard.py` searched random squares and
plateaued at −5.592 for 620k generations (log `gpu_cb.log`); `matrixsum_attack.py`
only applied the keystream before the Bifid, never before the checkerboard.
- **1008 constructions**: 4 seed alphabets (dbbi first-occurrence, sha256(dbbi),
  CANON, phase-3.2.2) × 36 escape pairs (e1,e2) × 4 keystreams
  (rowsum/colsum/spiral9/none) × directions.
- **Top score −6.753** (worse than the −5.592 plateau and far below English −4.5).
  **0 oracles opened** (AES SMALL/COSMIC, priv, BIP39).
  Over-encryption+checkerboard(dbbi) reveals no text.
- **Conclusion:** the last known computational route is closed with a negative.
  The AES oracle is binary (no gradient) → blind combinatorial search does not
  converge. Independently confirmed that **the bottleneck is interpretive, not
  computational.**

**STOP to automatic attacks:** the computational space of known hypotheses is
exhausted. No new sweep should be run without a CONCRETE, FALSIFIABLE and NEW
hypothesis derived from the hints (written in English/Portuguese BEFORE becoming
code). Interpretive routes not yet exhausted: (a) the Decentraland audio →
spectrogram → `HASHTHETEXT` + the `Press enter and start talking…` context; (b)
re-reading the "Roses are White" poem/FEFEFE@163 as the source of the missing
single operation. The real unlock = human insight or the next official hint.
- Complete and **validated** blobs inline in [README.md](../../README.md)
  (verbatim from the domain via Wayback; Cosmic identical to the one used by the
  community — same salt `2d3f6fe0…`).
- The `/solve-phase` skill (sha256→AES) and the **last-block padding oracle**
  (cheap, IV-independent) for triaging candidate keys.
- Reference research: **PR #93** (`halbgott29a`, `FINDINGS.md` + `_work/`) and
  **PR #68 / issue #88** (`GalloClaudio64`, `zemnovodnuy`, `robotixcoder`).

## Campaign 2026-07-23 — multi-agent debate (round 1+2, verified by oracle)

Seven agents (4 debaters + 3 adversarial skeptics) plus 3 frontier leads attacked
the Salphaseion/Cosmic Duality endgame. **Global result: 0 hard-oracle solves.**
All negative, but the problem space narrowed concretely and reproducibly. All
numbers below come from `aes_open`/`check_privkey`/`check_mnemonic` (hard truth),
never from readability — readability appears only as triage/control.

### 1) The 4 theses and why each one falls

| Thesis | Front | Hard result | Best signal (triage only) |
|---|---|---|---|
| **A — matrixsumlist as an arithmetic/keystream/transposition operator** over the a-i strings | 202 constructions | 0 hard oracle; a3 = 0 hits in 37,114 forms | readable -6.40, **worse** than baseline -5.58; null-model (400 random keystreams) the same as the 168 real ones |
| **B — keyed Vigenère/Beaufort** over bif_rest/bif_full A-Z | sweep A-Z and A-Z-without-J | `aes_open(REST)` and the 6 forms (raw/lower/upper × 3 sha256) = `[]` | best decode -6.307 is **worse** than raw -5.590; periods 15/38 are factors of 570 (full BIF), not of 563 (REST, prime) |
| **C — tail = BIP39 entropy** (bytes → privkey/mnemonic) | c2a 11-bit indices + c2b entropy→mnemonic | 0 match; check_mnemonic = False | checksum apophenia (~1/16), never derives `1GSMG...` |
| **D — keyword locked, only the filler varies** in the Bifid square | hill-climb 12×3000 | converges to the exact alphabetic filler; full baseline solve=False, 0 hits | alphabetic outlier honestly used as "optimum but in the noise", never as a solve |

### 2) What the adversarial verification confirmed / qualified

The 4 skeptics reproduced byte-for-byte from the `solver/` Python312. **All 4
negatives hold** (`negative_sound=true`, `method_ok=true`). Real confirmations and
qualifications:

- **Genuine oracle engine** (A, B, D): `aes_open` does EVP MD5+SHA256, PKCS7, 90%
  ascii cut; it rejects garbage and `sha256('test')` without false positives. It is
  not readability in disguise.
- **Valid negative control** (B): encrypted English is recovered at -3.966,
  cleanly separating it from the pack (-6.3) and from random (-7.85).
- **Completeness gap closed by the skeptics themselves** (they ran it and also got
  a negative):
  - A: the **additive** branch (Vigenère/Beaufort mod-26/25) over bif_rest A-Z —
    never covered by a1(mod-9)/a2(transposition). 672 constructions, 0 hits,
    readable -7.46.
  - B: Vigenère/Beaufort on the **CANON25** alphabet (DBIFHCEGA..., the real
    Polybius space) — 10 thematic keys, best -7.432, 0 solves.
  - C: **dense** entropy sweep (step=1, previously only step=11) +
    **digit-reversed** tail (the code only reversed BYTES, never the DIGIT order
    before base conversion) — 3,390 derivations, 0 match.
  - D: the controllable-183 channel **in isolation** — the non-alphabetic filler
    beats the alphabetic one (-6.823 vs -7.313), but the text remains garbage.
- **Honest methodological gap that does NOT bring down the verdict** (B): the
  BIP39 arm of `hard_oracles` is **inert** — A1Z26 generates indices 0..25 and
  `WORDLIST[i%2048]` only touches `words[0..25]`, so `check_mnemonic` was called
  but never had a real chance of firing. "0 BIP39" there is an empty test, not
  evidence. The verdict rests on English+AES, which are solid.

### 3) The 3 new frontier leads

| Lead | n_tests | Solve | Verdict |
|---|---|---|---|
| **cumulative-index** (matrixsumlist as a selection INDEX → 14-string → key) | 2,564 | ❌ | NEGATIVE. 249 "valid BIP39" appeared, but the **null-model kills them: 100% (3000/3000)** of random 14-char selections reproduce the same checksum effect, 0 real match. The positional reading of matrixsumlist is exhausted (complements the arithmetic dead end). |
| **odd-285 channel** (the only Bifid channel with real payload, as raw key material) | 36,619 | ❌ | **STRONG NEGATIVE.** It is not a key in any base (25/26/16/10), window or endianness, nor after a 2nd keystream layer mod-25/26/9 keyed by dbbi/matrixsumlist/BTCSEED. It closes the "next steps" that C and D left open. |
| **1st-layer-alphabet** (7 natural squares × 13 thematic periods) | 273 views / 91 runs | ❌ | **STRONG NEGATIVE.** `canon_ij|p570` is the top in ALL views (full -5.577); no merge/filler/period variant beats it — varying only DEGRADES the only robust signal. The 1st Bifid layer's parameter is the optimum. |

### 4) New STRUCTURAL FACT (even vs odd of the Bifid)

Independently confirmed by D and by the odd-285-channel lead: of the 570 symbols
of the Bifid render (== bif_full, starts with BTCSEED),

- **the EVEN channel is locked to 4 symbols {B,C,D,E}** (idx ∈ {0,1,5,6}) — it is
  a structural artifact of the canonical square, carries ≤2 bits/char, **no
  payload information**;
- **the ODD-285 channel spans the 25 letters** — it is the **only channel with
  real payload**;
- of the 285 positions, **183 are controllable and 102 are locked**; and (a second
  lock, which D underestimated) the 183 free ones only admit **K-Z, with no vowels
  A/E/I** — hence this channel is structurally incapable of containing raw
  English.

**Implication:** any thesis of "raw seed/key read straight from the Bifid" is
dead — the payload is not on the square's surface. The usable material is only
the odd channel, and it has already been exhaustively refuted as a direct key
under ≤1 thematic Vigenère layer.

### 5) Addendum — last lead closed (columnar transposition by matrixsumlist)

The only lead the synthesis had left named — `matrixsumlist` as a **reading
order** (columnar transposition keyed by the RAW sum list `[6,10,8,...]`, not sum
nor selection) — was tested afterwards (`scratchpad/debate/F_last_transposition.py`):
transposition by row/col (and reverses) over odd/full/rest/even channels, byte
extraction in 5 bases × windows × 2 endiannesses + sha256→privkey + AES password +
BIP39 entropy = **1,280 hard-oracle queries, 0 hits.** Columnar transposition by
matrixsumlist over any Bifid channel is also exhausted.

### 6) State after the campaign — the bottleneck is EXTERNAL

All **internal** parameters of the 1st Bifid layer are now covered by reproducible
negatives: square, period, merge, filler, channel (even/odd), and the three
readings of matrixsumlist (arithmetic, positional/index, transposition). The
bottleneck is proven **not to be in the 1st layer** — it is in the **2nd layer
over the post-BTCSEED payload, whose parameter is external and unknown**. The AES
oracle is gradient-free (blind search does not converge), so the verified
recommendation is to **stop sweeping the Bifid** (exhausted) and:

1. **seek new info from the creator** (the hint that pins the 2nd layer's
   alphabet/root password) — the real unlock;
2. the only use of matrixsumlist that does not yet collide with a dead end is the
   **AES password grammar applied AFTER decoding the `faed`** (link b) — but it is
   only testable once the `faed` is open, which depends on (1).

Artifacts of this campaign in `scratchpad/debate/` (scripts A–D, F_* frontier
ones, reports, SYNTHESIS.md).

## Triage 2026-07-23 — ALL 88 GitHub issues (3 agents + local verification)

Complete sweep of the issues (#1–#99) in 3 clusters, with immediate testing of
every concrete artifact against a hard oracle. Guiding fact: **the on-chain prize
is intact ⇒ every "solution" is false by construction**; only the *method* can
have value.

- **"Cosmic deciphered" cluster** (#55, #66, #80, #91, #94, #99): **noise/false,
  0 hits.** #94's "master key" is the `a795de11…` re-packaged by an LLM; #55's
  hash `36b5a88e9feac3f5…` (jackdevs66 repo) was the only one not catalogued —
  tested (password, privkey, raw `-K` in 3 IV conventions) → **negative**. #80 is
  a scam (it asks to send the prize to `bc1q…`; it signs with the addresses
  `1JG648…`/`145ZQ9…`, which are NOT the prize and also circulate without
  derivation in #99).
- **"Creator hints" cluster** (#2–#77, 15 issues): **exhausted, nothing new.** #73
  confirms that **the creator does not post on GitHub** (no issue is a primary
  source). Only micro-item: #77 notes the deliberate spelling "HUNDRED FOURTY" in
  the Architect's monologue — it reinforces the already-known key number 140, with
  no new operation.
- **Technical cluster** (#15, #17, #29, #51, #68, #81, #82, #87, #88, #92):
  **substantial finding** — see the next section. Loose candidates from #15
  (eazytest, mikorist, 9 hexes) → 0 hits; `04f4d1bbd9…` is the target **pubkey**
  (h160 = `a9553269…` = the oracle's `TARGET_H160`), known since 2023, not a
  privkey.

## GalloClaudio64 chain (Chains 1→4) — VERIFIED up to the final payload

The pipeline of issues #68/#81/#82/#88 was reproduced byte for byte with the
README blobs and the public values recovered from `result.json`. The minimal
reproducer is in `solver/final_chain.py`; all checkpoints below are explicit
comparisons, including when Python runs with `-O`.

1. **CHAIN 1 — SMALL decodes** (solves #17/#29): password
   `matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist`
   (with `matrixsumlist` DUPLICATED, EVP/MD5) → valid 0x01 padding → **79 B of key
   material** (`sha256 1449a217…`, 37% ASCII), with `E_C = 38d4f4c9…` at index 64.
   That is why `aes_open` (≥90% ASCII) never flagged it.
2. **CHAIN 2 — short blob decodes**: password = the uncompressed WIF of the first
   Chain1 scalar, `5K2byJ…pz8AT` (EVP/MD5) → **79 B**, `sha256 b40fce72…f4d004`,
   with `E_S = 740a25de…a23a2` at index 64.
3. **CHAIN 3 — COSMIC decodes**: passphrase = the 32 RAW bytes of
   `a795de117e4725…` (EVP/MD5) → **1327 B** = `cc`,
   `sha256 = 4f7a1e4e…a5e9c081` (corrects dead end #3).
4. **103×103 matrix → half/better_half**: the first 10609 bits of the Cosmic form
   the matrix; `secondary[i] = row_sum[i] + col_sum[(i+7)%103]`. The 103 base-38
   digits produce exactly 68 B =
   `0423d911…fcc35 ‖ 48cc46e6…23971 ‖ fc0c1b02`.
5. **CHAIN 4, XOR step**: `cc[158:-1]` XOR repeated key `b657264f2f6e6921` →
   starts **exactly** with `Salted__` + salt `5bbd88ac32481bca` (verified byte for
   byte; a random XOR would not produce the header). The AES password is
   `E_C‖E_S‖E_B[:2] = 38d4f4c9…a23a259cc`; the result is **1151 B** with
   `sha256 e4269ed5…ea135b`.

Chain4 ends in a 31 B prefix (`+-…7`) and **35×32 B** of ciphertext,
`sha256 43d3fe43…35c142`. Half/better_half are keys of intermediate addresses, not
of the prize. The canonical frontier is the operation that derives the AES-256
key from those 35 blocks.

## Audit 2026-08-20 — canonical frontier

- `solver/final_chain.py` reproduces Chain1, Chain2, Cosmic, the matrix/base-38,
  the XOR blob and Chain4 under normal execution, `python -O` and
  `python -m solver.final_chain`.
- The exact Chain4 format is `+-` + 28 bytes + `7` + 35 blocks of 32 B.

- The tail `fc0c1b02`, read as signed bytes, fills `X,H,Y,Q` in the old table and
  produces five pairs `(-4,2),(32,12),(4,27),(0,2),(-16,15)`. Reducing `(x,y)`
  modulo 14 and using them as `(column,row)` of the initial matrix gives
  `(10,2),(4,12),(4,13),(0,2),(12,1)`: all are black cells/`1`. Hence the table
  generates **`11111₂ = 31`**, exactly the prefix size and the offset of the
  35-block body. This fit explains the cut reproducibly; it does not yet derive
  the final key.
- The alternative reading of the five pairs as affine permutations of a 5×7 grid
  was tested with XOR triangle, rotations by the header28, addition/subtraction
  and AES ECB/CBC: **1334 distinct keys, 0 hits** on the address.
- The direct fit `header28 ‖ fc0c1b02` (and reverse order) as AES-256 also fails.
- `11111` as a direct key (`SHA256("11111")`, integer 31 or repeated byte
  `0x1f`), in AES ECB/CBC with natural IVs from the prefix, also gives **0 hits**;
  its observed function is to indicate the offset 31.
- The zero-based reading has primary support: when asked whether the first piece
  was index one or zero, Jrk answered **"First or zero"** (Telegram, 2020-05-21).
  He also confirmed that a prime number was necessary (2021-12-26 and
  2023-01-09); `31` is prime.
- The geometry `28 = 7×4` and `35 = 7×5` was treated as seven groups of five
  operands and four `+/-` selectors. Parity/MSB, contiguous/columnar order and
  arithmetic modulo `2²⁵⁶`/secp256k1 generated 176 keys; AES-ECB and 880 AES-CBC
  combinations with natural IVs gave **0 hits**. This direct algebraic reading is
  closed.
- Interpreting the header as signed bytes, zeroing non-primes and completing with
  the final `7` produces `[-71,-79,47,-17,-113,5,7]`. The corresponding selection
  of seven blocks, combined by XOR, signed sum or SHA256, also gave **0 hits**.
  Since six primes in 28 bytes is close to what is expected by chance, this
  reading must be treated as refuted apophenia.
- The colors fit was taken to the oracle: `header28 ‖ {0x41D464,0xBE2B9B,
  0xFFFFFF,0x7C5737,0xF73D92} ‖ "7"` forms five exact AES-256 keys. ECB and CBC
  with six natural IVs gave **0 valid padding and 0 privkey hits**. Using the
  primality of the header's 28 bytes or of the 28 row/column sums as the `+/-`
  signs between seven groups of five operands, followed by XOR of the seven, XOR
  of their SHA256s or XOR triangle, produced 12 additional keys: again **0 hits**.
- The public "XOR triangle" clue was tested on the four canonical geometries of
  the 35 blocks (full 1D triangle, `7×5`, rows `2..8` and `8..2`). No apex is the
  privkey; as an AES key in ECB/CBC, none generates padding or a 32 B slice
  matching the prize address. The header28 likewise does not reduce to the `7` by
  1D triangle (`0x20`) or by rows `1..7` (`0x96`).
- The HTML and the two PNGs of `gsmg-archive.org` carry no additional operand,
  comment or metadata; they reproduce the already-transcribed artifacts.

**Remaining blocker:** the rule that converts the prefix/table/35 blocks into the
single AES key. There is no reproducible public solution nor known private key of
the prize as of this date.

## Hunt for cosmic_A (#92) — 2026-07-23

> **Note 2026-08-20:** this is a historical trail and not the canonical blocker.
> The name `cosmic_A` appears without verifiable bytes, size or full hash; the
> genuine Chain4 is independent of it and is now reproducible. Preserve the
> negatives below, but do not treat `cosmic_A` as a demonstrated requirement of
> the puzzle.

**(1) What `ca`/`cosmic_A` IS according to the issues/forks — and there is no
public recipe.**
`ca == cosmic_A == cosmic_A.bin`, a binary file identified ONLY by the prefix
`sha256 = cd3fea3d…`, with ≥312 B (to admit `ca[280:312]`), treated as an
**EXTERNAL companion operand** of `cc` (=`cosmic_correct`, 1327 B, `4f7a1e4e…`,
reproduced with the anchor matching). The formula
`k_new = cc[833:865] XOR ca[280:312]` comes from ONE message by @zemnovodnuy
in #88 (the "Hi GalloClaudio64" block), labeled by its own author as
**"LCP=5 (statistical)"** — a partial match of ~5 chars of the address, NOT a
solved privkey. No source provides the bytes, the full SHA256, the size or a
derivation: @andersonbig says literally that he did **NOT derive**
`cosmic_A.bin` ("missing external operand", "externally defined companion
input"); @WabiLipa does not have it ("checked all pages… nothing");
@marcofortina + @valleytainment swept (65 forks + 82 issues + PR #68 + Wayback
CDX of `gsmg.io/*`) → "still did not find a public reproducible definition, byte
dump, full SHA256+length, or derivation". `cc[833:865] = f1b49e99…c97e4565`
(valid slice).

**(2) Reconstructions tested — 5 families, 4714 hard-oracle tests, 0 hits.**
Each family reconstructs a `ca` candidate from the known material and runs the
full geometry `k_new = cc[833:865] XOR ca[280:312]` (+ neighboring offsets ±8,
reversed `ca`, reversed `k_new`, `sha256(k_new)`, `k_new` as raw/hex passphrase)
against the hard oracle (`O.check_privkey` + `O.aes_open`):

| # | reconstruction (`ca` candidate) | n_tests | result |
|---|---|---|---|
| 1 | `chain4-1151B` (reproducible Chain4 stage artifacts) | 108 | 0 hits |
| 2 | `small-keymat` (the 79 B of SMALL key material) | 2954 | 0 hits |
| 3 | `cosmic-sha256kdf` (COSMIC via SHA256-KDF, the "A side" of the duality) | 63 | 0 hits |
| 4 | `small-plain-as-key` (SMALL as the password to decipher the "A side") | 1080 | 0 hits |
| 5 | `cc-self-second` (2nd reading of `cc` itself: reverse/mirror/double-layer) | 509 | 0 hits |

Anchors reproduced in all: `cc`=1327 B `4f7a1e4e…`; SMALL keymat=79 B
`1449a217…`. Key verification: `sha256` of ALL known artifacts (`cc`=4f7a1e4e,
`cosmic_ct`=
43cb531c, SMALL_plain=1449a217, `cc[158:]`=018e1dc4, `cc[0:312]`=f765af6f,
COSMIC-SHA256KDF=
8d3ef569) — **NONE starts with `cd3fea3d`**. Hence `cosmic_A` is neither a slice
nor a trivial transform of any artifact we have. `cc` does NOT contain an
embedded `Salted__` block (refutes the double-layer hypothesis).
**Correction 2026-08-20:** the genuine Chain4 plaintext (1151 B, `e4269ed5…`) and
the half/better_half matrix were reconstructed; the old irreproducibility claim
was wrong. The window sweep remains negative.

**(3) VERDICT: `ca`/`cosmic_A` is EXTERNAL, not derivable from the known material
— and it did NOT close.** Convergence of three independent pieces of evidence:
(a) the explicit consensus of the issues/forks/Telegram that nobody has the bytes
or a recipe; (b) `cd3fea3d…` does not match the `sha256` of any known artifact
nor of its slices/trivial transforms; (c) 4714 hard-oracle tests across 5
reconstruction families = **0 solves** (neither the privkey of the target
`1GSMG…`/h160 `a9553269…`, nor the opening of any AES blob). This is NOT a
refutation of the formula on content — it is a **lack of a reproducible source**,
exactly the declared nature of `cosmic_A`. Honesty caveat: the formula itself is
a statistical best guess ("LCP=5") from ONE possibly-LLM account (Naddiseo: "thy
knowledge hast been poisoned by prior bad llm assumptions"); it is plausible that
`cosmic_A`/`cd3fea3d` never existed as a real artifact. The unlock depends on
**new external information** — consistent with the "closed deterministic
boundary" of #81/#82 and with the rest of this ENDGAME.

**(4) The remaining REAL, falsifiable next step.** There is only ONE
non-speculative path: **recover the real bytes of `cosmic_A.bin`** and test them
directly (`k_new = cc[833:865] XOR cosmic_A[280:312] → O.check_privkey`).
Falsifiable routes, in cost order: (i) ~~**exhaustive Wayback/CDX for
`.bin`**~~ **ALREADY DONE 2026-07-23 → NEGATIVE.**
CDX `url=gsmg.io*&matchType=domain&filter=original:.*\.(bin|dat|raw|key|enc)` = **0 results**
(sanity check: the same API returns the HTML captures of gsmg.io, so the
emptiness is real). No binary asset was archived under `gsmg.io`; the
"archivable side file" hypothesis is **refuted** — if `cosmic_A` existed, it was
a private artifact of the #88 author or hosted elsewhere. (ii) ~~**GitHub
code-search global** for raw `cd3fea3d`~~ **ALREADY DONE 2026-07-23 → NEGATIVE.**
`gh search code cd3fea3d` and `cosmic_A.bin` = only substring coincidences in
unrelated repos (blacktop/ipsw, cms-sw, audreyt/parse-afp); no published
`cosmic_A.bin`. Reinforces "external/private, never published". (iii) If and when
the password of the hidden blob `cc[158:]` (salt `5bbd88ac…`, CT 1152 B,
150+ passwords already failed) appears, decipher it and check whether the
plaintext (≥312 B) has `sha256=cd3fea3d…` — the only internal candidate not yet
exhausted. As long as `cd3fea3d…` remains without public bytes, the phase is
**terminal for lack of operand**, not for algorithmic exhaustion.

## Session 2026-08-20 (b) — ECC closed + Chain1→4 VALIDATED independently

ECC front (elliptic curve) and re-verification of the chain, all by hard oracle
(address).

**(1) Direct ECC on the prize key — CLOSED.** The address `1GSMG1JC9…` has
**already spent** (6 inputs in `88cdb3cd…` and `2aa9a4a9…`), revealing the pubkey
`04f4d1bbd91e65…bf33559` (h160 `a9553269…` = `TARGET_H160`). I extracted `(r,s)`
from the 6 signatures: the six `r` values are distinct, so they do not provide
the usual reused-nonce attack. This does not demonstrate the impossibility of
every algebraic attack nor identify the final path. **Correction 2026-09-16:**
the old negative of `solver/gsmg_sig_recover.py` was invalid due to an API error
and omission of the `GSMGJH` header. The corrected rerun over 43 messages also
had zero matches; see the
[audit](../../_work/signature_audit_2026-09-16/REPORT.md).

**(2) Chain1→4 is REAL — validated by a new derivation.** `half` and
`better_half` (the two 32 B of the Cosmic base-38 matrix), used as a **private
key**, derive exactly:
- `half` → **`1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu`**
- `better_half` → **`145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ`**

These are precisely the addresses that appear "without derivation" in
issues #80/#99 (the scam). That is: the scammers had `half`/`better_half` (they
reconstructed the chain up to there) but **not the prize**. This **confirms that
the `final_chain.py` Chain1→4 reconstruction is correct** end to end (it is not
LLM-poisoned narrative) and that "the private keys belong to half and better
half" refers to these two addresses — **which are not the prize `1GSMG1…`**.

**(3) New negatives on the Chain4 frontier (they were not documented):**
- `half`/`better_half`/`sha256(half±bh)`/`half^bh` as **direct privkey** → not
  the prize.
- The 35 blocks AES-decrypted with `half`/`bh`/`sha256(half‖bh)` (ECB and CBC,
  IVs 0/header/tail), `pt[:32]`/`pt[-32]` as privkey → **0 hits** (490 tests).
- Each of the 35 blocks as raw privkey candidate + XOR (half/bh/tail/header) +
  `sha256(block)` → **0 hits**.
- **Structure of the 35 blocks:** entropy ~4.9/5.0 bits/byte per 32 B block
  (≈maximum), **independent** (no pair with an all-zero XOR). They are pure
  ciphertext/randomness — **no exploitable internal structure**. It confirms that
  the AES-256 key of the 35 blocks requires the **external/interpretive
  derivation rule**; binary oracle + maximum entropy ⇒ blind search does not
  converge.

**Balance:** the only reproducible internal point (Chain4) is now re-verified at
the deepest level as **terminal without external info**. The prize remains
protected by the rule that converts prefix/table/35 blocks into the key — not
found by anyone as of this date.

## Session 2026-08-20 — the creator's 2026 hints + GSMG on-chain trail (all NEGATIVE on oracle)

**Record correction:** `solver/final_chain.py` (committed) reproduces the
**entire** Chain1→4 chain with asserts — including the password of the hidden
blob `cc[158:-1]` (XOR `b657264f…`), which sections above still treated as
unknown ("150+ passwords failed"). Chain4 = 1151 B, `sha256=e4269ed5…` confirmed
locally. Final sweep of this session: **4750 32 B windows** across all stages
(chain1/chain2/cosmic/chain4/half/better_half/
sha256 of each) → **0 hits** on `check_privkey`. The public chain is sterile,
reconfirmed.

### (a) The creator's hints in 2026 (they were outside this file — extracted from `result.json`)
- **2026-01-01 00:15–00:20** — five messages `.` `..` `...` `....` `.....` followed
  by binary that decodes to: `Happy new year! Make the best of everything. Oh, and
  here's a "tiny hint" <3.` The "tiny hint" was never identified with certainty
  (candidates: the dots 1-5, the phrase, `<3`).
- **2026-03-03** — visit to the group. Key sequence: gnomad points to DG's comment

  *"it's in front of your eyes but you're not seeing it"* → the creator answers
  **"Bingo"**. DG asked whether it was a recommendation to read **"Looking
  Forward"** (Jacque Fresco's book, 1969) — no direct answer; the creator said
  *"Jacque was quite an inspiring lad"* and that he would "rewatch episode 3.5
  with the better half" (Mr. Robot, cf. `eps3.4_…` of phase 2).
- **2026-05-28** — *"Ah, ofcourse. The puzzle is still valid!"* (sites being down
  do not matter; the community keeps a mirror at `gsmg-archive.org`).
- Re-anchoring: the **roadmap** attributed to the creator (reversed binary,
  2023-02-25): `yellowblueprimes → matrixsumlist → lastwordsbeforearchichoice →
  yinyang` + *"we wont give away the password its in front of your eyes but
  you're not seeing it"* + *"very last step is a true give away promised"*. And
  2023-08-06: *"Once you hit a ying yang, you'll be able to solve it the same
  day."*

### (b) Tests of this session (hard oracle, all NEGATIVE)
1. **`five_gaps.py`** (written on 2026-07-23, never run — now executed): 5
   deterministic gaps (ordered concat of the page's tokens, HASHTHETEXT over the
   matrix, sha256 of URLs, 101 mod 9 as a scalar shift on the faed + Bifid,
   sha256(matrixsumlist/
   101)) → **0 hits** (`_work/five_gaps.jsonl`).
2. **`roadmap_sweep.py`** (new): 368 passwords from the roadmap grammar (ordered
   permutations, tails, `yinyang`/`salvation`, YB-prime extraction from the Denis
   Golovkin `ncsyangcahiriasogaleafayanestve`, "tiny hint" phrases) × {raw,
   sha256, upper, double} → **0 hits** on SMALL/COSMIC
   (`_work/roadmap_sweep.jsonl`).
3. **On-chain sweep of the prize's 125 txs** (never documented here): the
   OP_RETURNs are third-party noise ("The answer is women", "There is no spoon",
   "THEMATRIXHASYOU", candidate passwords sprayed on 2026-02-24). **Real
   finding:** the address
   **`3GSMG24TujqfMJG1kQoBX18DzJHQLeJYMK` appears in transactions since 2020-03**
   (OP_RETURNs "GSMG.io: Right, this is causality", "phase3.2 pass OK", "You are
   here because 227 chars were correct", "Good job, Neo!", "Halving" 2020-05-11 —
   the day of the halving that reduced the prize — and 2021-07-18 **"GSMG.io
   neighbors, half and double"** paying 5000 sats to 4 addresses: `1G1kRAFR68…`,
   `16eEXbSuKN8…`, `1KHMK2C8uBpt…`, `1PhXF3xVQ8Sg…`). **Correction 2026-09-16:**
   the authorship of these messages was not authenticated. The phrase
   **"neighbors, half and double"** cannot be promoted to a primary hint merely
   for mentioning the puzzle.
4. **1GSMG9VDLTU6 trail (2026-05-15/16)**: cheap vanity (1GSMG = ~minutes;
   community, "ns": "don't believe the spam") sent 5 OP_RETURNs
   (`hereismysecret`, `leavethematrix`, `isolveditwithanabacus`,
   `yourlastcommand`, `secondanswer`), then **`GSMGJH`+65 B** (tx `808f812f…`,
   blk 949653) and **`GSMGBH`+65 B**, and a pointer
   `GSMG WITNESS BLK 949653 TX 808f812f` **to the prize address**. The 65 B have
   the format of a compact Bitcoin signature (header 0x20/0x1f in the 27–34
   range). **Correction 2026-09-16:** `gsmg_sig_recover.py` had 43 messages, an
   invalid API argument and the missing JH header. Its result was invalid. The
   corrected rerun had 688 configurations and 344 recovered keys, all checked by
   independent verifiers: **zero sought addresses** in that set.
   [Data, limits and reproduction](../../_work/signature_audit_2026-09-16/REPORT.md).
   Direct battery: 1195 candidates (32 B slices, XOR JH^BH, sha256 of forms) →
   **0 privkey hits, 0 AES hits**. Verdict: probably cosplay/spam; even if it is
   a hint, it does not decode without the signed message.
5. **Original image recovered** (`gsmg-archive.org` →
   `_work/archive/follow_the_white_rabbit.png`, 350×350 RGBA): pixel-by-pixel
   re-verification confirms **all** the visual facts of this file — 87 K / 83+1 W
   / 15 blue / 9 yellow; **FEFEFE exactly at (7,4)** = spiral index **163
   (prime)**; spiral color sequence `BBBBYBBBYYBBBBYBBYYBYYBY` (24 squares)
   identical to the one used in the color-prime attacks. Nothing new in the
   image.

### (c) State after 2026-08-20
This historical conclusion was superseded by the Chain1→4 reproduction described
above: `dbbi`/`faed` and `cosmic_A` are no longer necessary blockers. The
canonical frontier is only the rule that converts `+-` + header28 + `7` + 35
blocks into the final key. The creator's 2026 hints remain **interpretive**
("it's in front of your eyes", yin-yang = a proximity marker), not operational.

### (d) "neighbors, half and double" — TESTED and CLOSED (2026-08-20, `solver/neighbors_attack.py`)
The 2021-07-18 on-chain hint was mapped to the secp256k1 arithmetic reading and
tested with a hard oracle (`check_privkey` against the prize address and the
target h160):
- **Facts:** `better_half ≠ 2·half` and `half ≠ 2·better_half` (mod n) — the
  103×103 matrix artifacts do NOT hold a half/double relation to each other.
- **243,900 candidates:** each base artifact (`half`, `better_half`,
  `chain1[:32]`, `chain2[:32]`, `cc[833:865]`, the chain4 header) under `×2`,
  `×inv(2)`, `±d` (d up to 10,000 + thematic
  101/163/227/1141/140/38/103/570/91/1327/1151); pairs `half±better_half`, XOR,
  `(h+bh)/2`, `(h+bh)·2`, sha256 of concatenations (incl. `matrix_tail`); the 35
  chain4 blocks under double/half/adjacent pairs/all pairs/XOR and combinations
  with half/better_half. **0 hits.**
- **h160 of the 4 "neighbors" addresses** (`1G1kRAFR68…`, `16eEXbSuKN8…`,
  `1KHMK2C8uBpt…`, `1PhXF3xVQ8Sg…`): no half/double relation with the prize h160;
  sha256 of the addresses (all 24 arrangements) and of the phrase in 5 forms ×
  {privkey, AES raw/sha256} → **0 hits** (34 tests).
- **Verdict:** the "numerically neighboring/half/double keys" reading is
  refuted. The social reading remains: the tx paid 4 contemporary solvers ("Good
  job, Neo!" was the creator's encouragement pattern) — probably a shout-out,
  not a key hint.

## Session 2026-08-20 (c) — reproduction re-confirmed + 3 new readings closed
I re-ran `py -3.12 -m solver.final_chain`: **the whole Chain1→4 chain reproduces**
with the canonical sha256s (chain4 `e4269ed5…`, blocks `43d3fe43…`, half
`b9736fe0…`, better_half
`37ec1d87…`). Real confirmed state. Three specific readings that the previous
tests did **not** cover were tested (hard oracle, all NEGATIVE):
1. **Hidden ASCII in the whole chain4** (2026 hint "it's in front of your eyes"):
   the only printable bytes are `+-` and `7`; the 33 ASCII runs ≥3 in the body are
   the statistically expected noise of 1120 random B. The 35 blocks are **all
   distinct** (35/35) and with no XOR relation between adjacent ones. There is no
   literal text on the surface.
2. **Duality as key+IV** (the two halves as the two AES-CBC parameters on the 35
   blocks): key ∈ {half, bh, half^bh, sha256(half‖bh), sha256(bh‖half)} × IV ∈
   {bh16,
   half16, bh_hi, half_hi, hdr16, zero} + ECB = **35 tests, 0 valid padding**.
   (The previous 490 tests used IV ∈ {0, header, tail}, never the other half as
   IV.)
3. **"half and better half" = half of each** (assembling the prize privkey with
   16 B from each artifact, not the whole 256-bit scalars): 54 candidates —
   concatenations of the four half-halves {hL,hH,bL,bH}, reverses, byte-by-byte
   interleave, and sha256 of them — → **0 hits** on `check_privkey`. It
   complements the scalar tests (`half±bh`, `xor`, `(h+bh)/2·2`) that were
   already negative.

**Balance:** no surprise — it reinforces the verdict. The Chain4 surface has no
text, the duality is not key+IV, and the privkey is not a trivial composition of
the two halves. The blocker remains **external/interpretive** (the rule that
converts prefix/header28/35 blocks into the key).

## Session 2026-08-20 (d) — `+-`/header28/`7` attacked by the exact structure

Oracle used in all tests: the uncompressed pubkey revealed on-chain,
`04f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a4649c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559`;
its HASH160 was recomputed locally as
`a9553269572a317e39f0f518cb87c1a0ee1dbae4`.

1. **Exhaustive sum/subtraction in point space — CLOSED.** Meet-in-the-middle
   with Gray code/libsecp256k1 exhausted the `0/1` selections and the `+/-` signs
   of the 35 blocks, in big-endian and little-endian readings: `4 × 2^35` logical
   cases, **0 hits**. The synthetic control recovered the expected sum. This
   refutes any key that is simply the sum of a subset or a signed sum of all
   blocks; it does not refute non-linear operations or an external operand.
2. **`28 = 7×4`, `35 = 7×5`: four bytes as operators.** For contiguous and
   round-robin groups, the four bytes selected `+/-` by LSB, MSB and popcount
   parity (with both polarities). Arithmetic modulo `n`, modulo `2^256` and per
   byte were used; the seven results fed all natural orders of the 28-node XOR
   triangle, and the header addressed bytes by low-5, high-5 and one-based index.
   Result: **22,882 unique keys**, 0 privkey, 0 target AES block. There were 490
   paddings in five AES modes — compatible with noise (`≈447` expected); best
   ASCII fraction `0.425`.
3. **Four bytes as the order of the five operands.** Covered were selection
   shuffle, Fisher–Yates and factoradic index big/little-endian (also inverses),
   four alternating `+-` patterns, two layouts and three arithmetic domains. The
   same routing through the triangle produced **130,644 unique keys**: 0 direct
   privkey; 2,645 paddings in five modes (`≈2,552` expected), all random; and
   **4,572,540** 32 B AES-ECB blocks converted into secp256k1 points, **0 hits**.
4. **Seven 4 B words as checksums/routers.** All `C(35,5)=324,632` combinations
   were compared against the seven words under CRC32, Adler32, SHA-256, MD5,
   BLAKE2s, normal/reverse concatenation and XOR/sum folds of block properties:
   **0 matches**. Hence the header does not partition the 35 blocks by any of
   these common signatures.
5. **Seven IVs/salts + seven intertwined passwords.** The seven token SHA256s
   were tested against seven five-block streams (contiguous/round-robin), with
   per-header-word IVs (repeated, padding, digest and windows) and EVP/MD5 or
   EVP/SHA256 with five natural salts. No model generated a 7/7 match; the best
   EVP was 1/7, exactly noise. Zero decrypted blocks produced the target pubkey.

**Provenance of the triangular clue:** GalloClaudio64's public comment says only
"the only way out will be an XOR triangle" and admits not having solved the next
step; it provides no formula, orientation or operand. The search for the exact
prefix found no known format/protocol nor an independent source with the rule.
The broadest public audit located (`AppleLamps/puzle`, `VERIFICATION_REPORT.md`)
converges on the same limit: Chain4 is reproducible, but `cosmic_A`/`ca`,
`row1-4` and `K_I1` have no authenticated public bytes/derivation.

**Verdict:** the two natural grammars that used *all* the payload lengths were
falsified by hard oracle. The next productive step is not to expand arbitrary
transformations: it is to obtain the lost original instruction or an
authenticated definition of the operand linking the header28 to the 35 blocks.
Without that, the rule space is unrestricted and any "solve" would be fitting to
the target, not a derivation from the puzzle.

### Gap closed — roadmap/community phrases against the FRONTIER (not only SMALL/COSMIC)
Mining of `result.json` (the `telegram-digger` agent) clarified that the "hints
2023–2026" are, for the most part, **re-readings of ONE roadmap phrase** that the
creator decoded (reversed binary, 2023-02-25, id 8448): `yellowblueprimes ·
matrixsumlist ·
lastwordsbeforearchichoice · yinyang · wewontgiveawaythepassword ·
itsinfrontofyoureyesbutyourenotseeingit · verylaststepisatruegiveaway · promised`. Hence
`yinyang`/"in front of your eyes"/"give away" are **pieces of the same string**,
not independent hints. Concrete community proposals (all **untested/unconfirmed**):
"The Venus Project" and "The Choice Is Ours" (Venus Project doc., for the
`lastwordsbeforearchichoice` slot) as the password; `eps3.5_kill-process.inc`
(Mr. Robot); FEFEFE via Baudot/ITA2 → `NXBPGBBKFSQLVXJDNYBPRBJSFSBQ`; "tiny
hint" = `<`/LSB/TINY INT (BIP39 already refuted by null-model). **Key fact:** the
old `roadmap_sweep.py` tested these phrases only against **SMALL/COSMIC — which
are already open** (they are chain inputs), so it was an empty test at the
frontier. I closed the gap: **47 phrases** (ordered roadmap, the whole
meta-phrase, Venus/Choice-Is-Ours/Fresco, cosmic-duality, tiny-hint) × forms
{raw, UPPER=HASHTHETEXT, lower} tested at the **real frontier** —
`sha256(phrase)` as a direct **privkey** ("give away") and as the **AES-256 key
of the 35 blocks** (CBC IVs z/header/half + ECB, double-sha256) → **0
valid padding, 0 privkey hits**. The roadmap phrases do not open the frontier.
The final "give away" is **not** the `sha256` of any known phrase.

## Session 2026-08-20 (d) — the "two doors" philosophical reading + enumeration of archived pages
New interpretive direction (Matrix theme: *"the problem is choice"*, two doors,
path of the One vs path of Neo; yin-yang; *"rewatch ep3.5 with the better half"*;
and the community's outburst *"maybe all of us have chosen the wrong door"*). Two
concrete hypotheses:

1. **Unified duality — the phase trail is the KEY of the 35 blocks.** The repo
   treated dbbi/faed and Chain1→4 as alternatives and **disconnected** them. The
   philosophy says the opposite (the two intertwined halves). I tested the
   phase-trail output (`BIF`=Bifid(faed,CANON,570) starting at `BTCSEED`,
   `BIF_REST`, `BTCSEED`, faed, dbbi) as material for the **AES-256 key of the 35

   blocks** and as a **direct privkey**: 34 keys
   (sha/sha2/raw32/xor-halves/concat-with-half-bh) × CBC(5 IVs)+ECB → **0 padding,
   0 hits**. The phase trail, in the direct readings, is not the key.

2. **"Second door" via archived URL — CLOSED with proof.** The puzzle's mechanic
   is `answer → sha256 → gsmg.io/<hash>`. **New fact:**
   `sha256(cosmic_plaintext) = 4f7a1e4e…` (the "Cosmic anchor") **is a real URL**
   — `gsmg.io/4f7a1e4e…` exists in the Wayback. The ENDGAME treated `4f7a1e4e`
   only as a hash, never as a door. I enumerated **all** archived
   `gsmg.io/<64-hex>` pages (CDX domain): **13 pages**. Classification:
   - `89727c…` = SalPhaseIon/endgame (known; captures 2023→2026, ~4.6 KB of real
     content).
   - `4f7a1e4e…` = the Cosmic hash; **only 2026 capture = FingerprintJS gate →
     parked domain** (`abovedomains.com/forsale`); no active-era content; 404 on
     the mirror.
   - **11 undocumented pages** (`0b0f37, 10d6a2, 21ef05, 53616c, 673e3b, a2aefdb,
     aca20a, c1780c, c2eef3, e24bd2, f9719d`): **all with only 2025-2026 captures
     of ~12 KB = parking app-shell**, none from the active era. **Decisive
     test:** `sha256` of **61 known artifacts** (chain1-4, the 35 individual
     blocks, BIF, BTCSEED, dbbi, faed, addresses…) → **none** matches the 11
     (only `cosmic→4f7a1e4e`). Hence the 11 are **not artifact-derived doors** —
     they are probes by other solvers (who also test "answer→sha256→URL")
     archived by chance as parking. The `53616c7465645f5f…` decodes literally to
     `Salted__`+salt`74c974e3…`+16 B — probably a solver's toy, not a door.
   - Mirror `gsmg-archive.org` = a curated site (does not serve by hash-path; 404
     even on 89727c).

**Balance:** the "two doors" philosophical reading was solid and was executed
rigorously, but the concrete route (a door hidden in the archive) is **dead**:
there is no active-era page beyond the known endgame; the domain died and became
parking; the only real hash-artifact (`4f7a1e4e`) leads to contentless parking.
If the "other door" existed, its content was lost with the domain (never archived
in the active era). It reinforces that the unlock is the **derivation rule of the
35 blocks**, not one more URL/page.

## Session 2026-08-20 (e) — BIP39 `blood→blind`, the 163 anomaly and the DBBI matrix

A new, reproducible construction emerged from `gnomad`'s Telegram discussion
(2024-10-22, ids 28055–28087): the 24 colored squares can be split into two groups
of 12 with sum 1188 by moving `7,15,31`; the zero-based BIP39 index 1188 is
`nest`. Stronger: the 11 colored **prime** indices
`[7,23,31,47,71,79,103,127,151,167,191]`, plus the FEFEFE=`163` anomaly in the
numeric order, give the BIP39 words
`abstract actual advance album angry antique artefact avocado base behave belt blood`.
The checksum is invalid; recomputing it changes only the last index `191→190`,
that is, **`blood→blind`**, literally zeroing the last bit. The corrected mnemonic
is valid and the sum of its indices is 1159, whose zero-based BIP39 word is
**`movie`**. The fit is consistent with *"in front of your eyes but you're not
seeing it"* and with the roadmap's next step, *"last words before archi choice"*.
There is no message in the Telegram export recording this checksum correction or
the `movie` output.

Falsifiable test (`solver/anomaly_dbbi_attack.py`): I interpreted *"the anomaly
revealed as both beginning, and end"* as the 13-column list
`[163,7,23,31,47,71,79,103,127,151,167,191,163]` (also with `191→190`). The
product `DBBI(7×13) × list(13×1)` gives seven scalars, which were aligned to the
header's seven four-byte words and to the Chain4's seven groups of five blocks.
Only the motivated readings were covered: `a=0/1`, raw/mod-9 list, direct/reverse
order, opposite B/Y colors, alternation, opposite halves and the prefix's seven
`+/-` signs.

- **288 structural hypotheses**, **71,922 unique AES keys**, 71,922
  direct-privkey tests and **2,517,270** 32 B AES-ECB plaintexts compared against
  the prize pubkey: **0 hard hits and 0 soft hits**.
- The shifted DBBIs produced only 44 distinct Bifid squares; the best plaintext
  scored −6.2899, worse than the canonical baseline `BTCSEED…` (−5.5770). None
  opens the frontier.
- In the most natural reading (corrected checksum, `a=1…i=9`, alternating signs),
  the seven products are `[-140,258,1568,-507,-573,2545,256]`. The first row's
  `−140` is rare: in a null-model of **1,000,000** shufflings of the same DBBI
  multiset, `|dot|=140` in the first row occurred 509 times (0.0509%); in any
  row, 3,396 (0.3396%). It is suggestive, but it was observed after exploring
  several readings, so it is not standalone proof.
- An even stronger signal appears when reducing those seven products modulo 26.
  Before correcting the checksum, the opposite alternating polarity gives
  **`PHASHFG`**; after `191→190`, it gives **`QYINZXW`**. Hence `HASH` and `YIN`
  are literal, without correcting or permuting letters. In the same million
  nulls, `HASH` appeared 10 times (0.001%), `YIN` 269 (0.0269%) and **both
  together, zero times**. The exact Telegram search also does not find
  `PHASHFG`, `QYINZXW`, `HASH YIN` or `blood blind`: the observation seems
  unprecedented. The null-model is conditioned on the chosen natural reading and
  does not correct all the retrospective selection bias; so it supports the clue
  but does not by itself turn it into proof.
- The Telegram already interprets `HUNDRED FOURTY` as the length, including
  `0x`, of the hex of the genesis-block headline used in the previous phase (ids
  6144, 13453 and 26099). Since `140=35×4`, the 140 characters were split into 35
  quartets, one per final block, in the 7×5/5×7 orientations: 288 families,
  10,080 direct-key tests and 20,160 AES-ECB/CBC decryptions with header. Again
  **0 hard/soft hits**.
- `HASH(YIN)` was tested as a literal SHA-256 and as the hash of the corrected
  BIP39 side (`…belt blind`: phrase, entropy and seed), along with `hash(YANG)`,
  XOR, sum/subtraction, concatenations, halves and per-block operations: 545
  keys, 76,300 AES candidates and 7,280 algebraic candidates, **0 hits**. The
  reading **seven letters = seven passwords** (`HASHYIN`, `YINYANG`, `PHASHFG`,
  `QYINZXW`) over the seven groups of five blocks also failed: 288 families, 696
  keys, 20,160 plaintexts and 10,944 aggregations, **0 hits**.

Reproduction: `./puzzle-env/Scripts/python.exe solver/anomaly_dbbi_attack.py`;
full report in `_work/anomaly_dbbi_attack.json`.

**Verdict — CORRECTED by oracle verification (Claude, 2026-08-20).** The previous
verdict ("strong null-model, probably an authentic instruction") **does not
hold**: the measured rates themselves are **chance-level**, not enriched.
Analytically, in a 7-letter A-Z string: `P('HASH')=8.75e-6` (measured 1.0e-5) and
`P('YIN')=2.84e-4` (measured 2.69e-4) — **identical to random** ⇒ the real matrix
does NOT produce HASH/YIN more than a shuffling. The `joint=0/1M` is expected
(joint prob. ~2.5e-9), not revealing rarity. Add to that: (i) the seed is
**self-constructed** from the "prime list" (indices
`[7,23,31,47,71,79,103,127,151,163,
167,190]`, all primes + `blood→blind` only forces the checksum ~1/16); (ii)
**incoherence** — `HASH` comes from `PHASHFG` (PRE-correction reading, discarded)
and `YIN` from `QYINZXW` (POST-correction): it mixes draft with answer; (iii) the
oracle has **already falsified** every mechanization (`HASH(YIN)`, mnemonic,
`HASH(YANG)`, XOR, ±, 7 passwords, header/35-blocks = 0 hard/soft hits). The
escape "YIN = some artifact, not the word" is **moving the goalposts**
(unfalsifiable). **Conclusion: apophenia, FRONT CLOSED.** Preserve only `140` as
a numeric checkpoint and `movie` as a curiosity — do not reopen
`blood→blind→HASH(YIN)` without a rule with **prediction-before-test + zero
degrees of freedom + oracle closure** (all three together; none present here).

## Session 2026-08-20 (f) — the creator's 2026 hints attacked at the FRONTIER (4 hypotheses, 0 solves)

Four **new** hypotheses derived from the creator's primary 2026 hints, all
falsified by hard oracle (`matches_pubkey` vs the on-chain pubkey
`04f4d1bbd…bf33559`, and `aes_open`/PKCS7-padding over the 35 blocks). New
scripts in `solver/`, logs in `_work/`. Each fills a concrete gap the previous
tests did **not** cover.

**Gap closed in each:**
- `first_hint_sweep.py` tested `89727c…` (the 1st hint's hash / the endgame URL)
  **only against SMALL/COSMIC** (already open → empty test). The later gap tested
  **47 other** phrases at the 35-block frontier, **never** `89727c…` itself.
- `eps3.5_kill-process.inc` was recorded above as an "untested/unconfirmed"
  proposal; none of the 47 frontier phrases included it.
- `CHAIN4_PASSWORD` (`E_C‖E_S‖E_B[:2]`, **exactly 32 bytes**) only opened the
  chain4; it was never applied to the 35 blocks.
- The `28=7×4`/`35=7×5` tests used the 7 words as **operators/checksums/
  order**, never as **direct selection indices** of 7 blocks.

### 1) "rewatch episode 3.5 with the better half" (creator, 2026-03-03) — CLOSED
Mr. Robot episode S03E06 = `eps3.5_kill-process.inc`, the **28th of the series**
(the Chain4 header = 28 bytes). Themes echoing the puzzle: **HSM + code-signing
certificate theft** (phase 3 = Thales HSM), `shred -uzn3` → **zero out** (the
hint "some characters need to be zeroed out"), **misdirection** ("in front of
your eyes but not seeing it", confirmed by Bingo), 71 buildings / Red
Wheelbarrow. `solver/eps35_attack.py`: ~40 strings from the episode (title in 4
spellings, kill-process, process.inc, Red Wheelbarrow, 71, 28, "rewatch…with the
better half", eps3.4+3.5) + combinations with `better_half` (concat/XOR/sha) +
the reading "kill-process = zero out

header" + "28th ep = header28 as key" + "71 as scalar/offset".
**469 unique keys × ~10 IVs × {CBC-stream, CBC-perblock, ECB} = 200,370 AES tests
+ 316,099 privkey → 0 HARD, 0 SOFT.** Top printability 0.433 (≈noise).

### 2) "our first hint is your last command" — `89727c…` as the key of the 35 blocks — CLOSED
The literal phrase of the SalPhaseion page + "give away" + "in front of your
eyes" suggests: the 1st hint's hash = the last step's key.
`sha256(GSMGIO5BTCPUZZLECHALLENGE
1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe) = 89727c…` has **exactly 32 bytes** =
AES-256. `solver/first_hint_frontier.py`: `89727c…` in bytes/hex/UPPER,
sha256/double-sha256, HASHTHETEXT over visible texts
(matrixsumlist/enter/lastwords…/thispassword/
address/URL), "our first hint is your last command" and variants, XOR/concat with
half/better_half/tail, and EVP_BytesToKey (MD5+SHA256) with chain4/cosmic salts.
**89 keys × ~15 IVs × {stream, perblock, ECB} = 51,086 AES + 135,903 privkey →
0 HARD, 0 SOFT.** The most elegant reading ("the hash everyone knows is the last
key") is refuted.

### 3) The Chain4 password (32 B) as the key of the 35 blocks — CLOSED
"First hint is your last command" read as self-reference: the password/command
already used to open the chain4 is reused at the last layer.
`CHAIN4_PASSWORD = chain1[64:79]‖chain2[64:79]‖cosmic[64:66]` = **32 bytes**.
`solver/chain4pw_frontier
.py`: the password, its sha256/sha256hex, the real EVP/MD5 and EVP/SHA256 AES
keys that deciphered the chain4, slices of chain1/chain2/cosmic, `chain4[:32]`,
`sha256(chain4)`. **7,456 AES + 19,424 privkey → 0 HARD, 0 SOFT.**

### 4) DIRECT readings (without AES) of the 35 blocks as privkey — CLOSED
`solver/direct_combine.py`: XOR/sum of all 35, prime indices, **the 1D XOR
triangle apex** (C(34,i) odd → positions 0,2,32,34), **header28 as 7 uint32 →
indices mod 35 → they select 7 blocks** (a reading not covered before), header28
as 28 indices, 7×5 and round-robin groups, sha256 of concatenations, and
combinations with half/better_half (yin-yang). **40 candidates → 0
matches_pubkey.**
`header7words mod 35 = [13,5,26,21,14,18,19]_big / [23,15,11,16,29,3,34]_little`
(the little one ends at 34, but no hit).

**Balance:** four new primary readings (eps3.5, 89727c-as-last-key, reused-
chain4-password, direct-combinations-incl.-header-as-index) closed with hard
oracle. It reinforces the consolidated verdict: the canonical frontier's
bottleneck (the rule that converts `+-`+header28+`7`+35×32B into the final key)
is **interpretive/external**, not computational. No visible string of the
material, no 2026 hint from the creator, and no direct combination of the blocks
closes the oracle. The real unlock remains either a next official hint, or the
interpretive insight that 6 years of community + extensive automation + this
session have not found.

## Session 2026-08-20 (g) — the "the SEED is PLANTED" philosophical reading + BIP39/BIP32 (~973 tests, 0 solves)

A NEW interpretive hypothesis, derived from the puzzle's botanical metaphor:
*"the **seed** is **planted**"* (phase 1) → *"the flower **blossoms**"* (phase 2)
→ *"**return** to the source"* (endgame) → *"very last step is a true **give
away**"*. If the BIP39/HD-wallet SEED is PLANTED in the bits of the 14×14 matrix
(the first thing everyone sees = "in front of your eyes"), and "return to the
source" = going back to that seed, then the prize address is a leaf of the BIP44
tree derived from the matrix. Nobody had tested the **matrix bits as BIP39
entropy** — the ENDGAME only tested BIP39 of the *colored indices* (primes),
which was apophenia refuted by null-model.

Four fronts, all with hard oracle (`check_privkey` / `aes_open` / BIP44 →
`PRIZE_ADDR`), all NEGATIVE:

### 1) 14×14 matrix → BIP39 entropy → BIP44 → address (`seed_return_attack.py`)
- 4 readings of the 196 bits (row-major, col-major, CW spiral, CCW spiral) × 3
  entropy sizes (128/160/192 bits = 12/15/18 words) × {BIP39→BIP44,
  SHA256→privkey, int-mod-N→privkey, SHA256→AES-35-blocks}.
- **Confirmed:** the CCW spiral from the upper-left produces exactly
  `gsmg.io/theseedisplanted` (reading validation).
- 48 tests → **0 hard, 0 soft.** The URL's mnemonic (18 words:
  "guess opinion flush fresh notice nut spider arrow inflict clinic flip spray
  damage curtain mad soldier grace canyon") does not derive the prize.

### 2) BIP39 of the matrix + thematic passphrase (`bip39_passphrase_attack.py`)
- "Press **enter** and start talking" (Decentraland) → passphrase = "enter"?
- 20 entropies (4 readings × {16/20/24B + SHA256-32B} + URL + the phase-2/3
  passwords) × 24 thematic passphrases (enter, HASHTHETEXT, matrixsumlist,
  yinyang, hash-89727c, address, causality, flower, shabefanstoo, 7, +-, 101,
  etc.).
- 456 combinations → **0 hard.** The thematic "25th word" does not reveal the
  prize.

### 3) "Cosmic Duality" = BIP32 child derivation half × better_half
- `half` as parent_priv + `better_half` as chain_code (and vice versa), indices
  0-9 + hardened 0-4 + thematic ones (44', 0', hardened-root).
- HMAC-SHA512(half, better_half) [:32] and [32:] as privkey and AES key.
- 85 tests → **0 hard, 0 soft.** The yin-yang "marriage" does not generate the
  prize child.

### 4) Duality as BIP39 entropy + passphrase (72 combinations)
- `half`, `better_half`, `sha256(half+bh)`, `sha256(bh+half)`, `half^bh`,
  `sha256(half^bh)` as BIP39 entropy (32B → 24 words) × 12 passphrases (the other
  half in hex, enter, yinyang, etc.) → BIP44 + master-priv + AES.
- 72 combinations → **0 hard.**

**Balance:** the puzzle's most elegant philosophical reading ("the seed is
planted in phase 1; return to the source; the cosmic duality marries the halves;
the last step is a give-away of what is in front of the eyes") is **refuted by
oracle**. The 14×14 matrix as BIP39 entropy, with or without passphrase, in any
reading or size, does not derive the prize address. The half/better_half duality
in BIP32 does not either. The idea was strong enough to deserve a test — and the
negative narrows the problem: **the puzzle's "seed" is neither a BIP39 seed of
the matrix bits nor a BIP32 derivation of the halves.** Scripts in `solver/
seed_return_attack.py` and `solver/bip39_passphrase_attack.py`.

## Session 2026-09-01 — VIC/checkerboard: residual gaps attacked (`solver/vic_full_attack.py`)

Sweep of the VIC/checkerboard gaps that the previous attack map left open. Full
log in `_work/vic_full_attack.jsonl`; cross-validation of the vectorized decoder
against the exact decode + the real `Scorer` (mean |Δ| 0.019).
**Result: 0 oracle hits over ~104.5 million decodes.**

- **F1 — dbbi: EXHAUSTIVE a–i→digit mapping × checkerboard.** All 9! mappings ×
  2 digit universes (0–8, 1–9) × 36 escape pairs × 4 alphabets (first occurrence
  DBIFHCEGA+filler, VIC 3.2.2, A–Z without J, ETAOIN-first) =
  **104,509,440 decodes (100% of the space covered)**. Best score **−4.902**,
  but the top-50 are ETAOIN soup (the etaoin alphabet inflates the score by
  construction, not by recovered structure) — below real English (−4.1 to −4.5)
  and without firing the oracle trigger. **Conclusion: dbbi is not a straddling
  checkerboard with a known fixed alphabet and simple escapes.** If it is a
  checkerboard, the square is keyed (hill-climb space, already covered by
  `checkerboard.py`/`gpu_checkerboard.py`) or the a–i→digit layer is not a simple
  permutation.
- **F2 — dbbi transposed by `matrixsumlist` (13 letters ↔ 13 columns).** 7×13
  and 13×7 grids, key in alphabetical order ± reverse, in/out = 12 streams × 3
  mappings × checkerboard + use as keystream→Bifid = 3,840 constructions; best
  −5.532 (checkerboard) / −6.945 (Bifid). NEGATIVE.
- **F3 — VIC chain-addition (lagged Fibonacci).** 13 thematic seeds (101, 163,
  140, 1141, 7, 28, 35, 256134789, the dbbi digits, sha256 of the first-hint…)
  × mod 10/9 × ± × a=0/a=1 × universes = 29,952 constructions; best −6.155
  (noise). NEGATIVE.
- **F4 — faed 15×38 transposed by `lastwordsbeforearchichoicethispassword`
  (38 letters ↔ 38 columns) + boustrophedon + spiral.** 2,592 constructions;
  best −6.188. NEGATIVE.
- **F5 — F1's best plaintext as AES password/sha256/Bifid keyword/transposition
  key.** All < −7.3; no oracle.

**Balance:** the three largest VIC modeling gaps pointed out in the review
(exhaustive mapping, transposition keyed by the length-matching strings,
chain-addition) are **closed by oracle**. The frontier remains the same: the rule
that derives the password is missing; the space of simple substitution ciphers
over a–i is exhausted in both directions.

## Session 2026-08-30 — 6 layers of new hypotheses about the 35 blocks (0 solves)

`final_chain.py` reproduced (all checkpoints OK). Six scripts (`solver/
new_hypotheses.py` … `new_hypotheses_6.py`), ~2,000 unique keys tested against
the hard oracle (`matches_pubkey` vs the on-chain pubkey; padding+ASCII as soft):
**0 HARD hits, 0 SOFT hits** in all layers.

1. **Layer 1** (157 keys): SHA256 of the prefix31 and variants with `+-7`;
   alternating `+/-` in groups of 7 and over 35 blocks (signs by header
   parity/MSB); step-7; header7words mod 5 (`[3,0,1,1,4,3,4]`) and mod 35 as
   selectors; trivial keys (`0x07`, 7); `half·bh mod N`; header28+padding
   (16 forms); EVP_BytesToKey (MD5+SHA256); XOR cycling; EBCDIC; BIP39 of the
   blocks; ~40 thematic passwords (phases 2/3/3.2/roadmap).
2. **Layer 2**: decodings of the Bifid output (base-26, base-9, WIF
   base58, slices as AES key, 2nd Bifid layer); the 7 phase passwords per
   group of 5 blocks; alternative ciphers (3DES, RC4, ChaCha20, XOR 0x07);
   BIF_REST as EVP passphrase; reversed/wordswap blocks; SHA256/dblsha256
   per block; the 14×14 matrix bits as key; slices of half‖bh; groups of
   5 in ECB with half/bh.
3. **Layer 3**: binary encodings of BIF_REST (A-M/N-Z, A-I/K-Z,
   vowel/cons, offsets 0-96); base-25 of BIF_REST/BIF (offsets 0-55);
   the Bifid square coordinates in base-5; **correct Bifid ENCRYPT** of faed
   (13 periods); the 7 primes as selectors → XOR/sum → AES; interleave of the 7
   phase-3 parts; 16 rounds of AES-ECB with the same key; half±bh scalars
   (15 combinations mod N); the matrix row/col sums as keystream.
4. **Layer 4**: correct Bifid encrypt (p=570 gives `BCEEDCB…` — different from
   the decrypt, nothing readable); double/triple Bifid decrypt; "BTCSEED" and 9
   variants as password (AES/EVP on the 35 blocks); EVP on the chain4_blob with
   8 passwords; BIP39 entropy per block (12/24 words); XOR/sum of all 35;
   consecutive and symmetric pairs XOR/ADD.
5. **Layer 5** (reading orders): **transposed** — columns j=0..31 of the 35
   blocks (3 subsets of 32); diagonals/anti-diagonals; strides 35/33/34/36/37/
   7/5/23/16/17/19 with offsets (on the body and the 1151 blob); header28 as
   positions in the body; interleaves (groups 2/4/7/8); reversed
   (body/blocks/blob);
   block i as the key of block i+1; **first 32 primes as bytes**;
   7/16/23 primes; header28+16 paddings; prefix31+9 pads; XOR/sum of subsets
   (prime/multiples of 5/7/first7/last7); 7 groups of 5 and 5 groups of 7
   (XOR/sum/concat 4-6-7 bytes of each); bit rotations; the 7th byte of each
   block; byte 23/16; header28 as block indices.
6. **Layer 6** ("7 intertwined passwords" literal): the 7 uint32 words of
   the header28 as passwords (sha256 raw/hex/decimal, word×8, EVP/MD5 with 5
   salts) for 7 groups of 5 blocks (contiguous/round-robin, CBC+ECB); word g as
   the password of block i (cycling); concatenated words + padding as key;
   words as scalars; 23 blocks ± XOR/add with cycling words; 16
   AES rounds with rotating keys of the 7 words; concat/XOR of the 7 sha256s.

**Balance:** ~2,000 additional structural hypotheses closed by hard oracle
(no privkey hit, no padding+ASCII, top printability 0.44 ≈ noise). The
most natural remaining families (transposed/columns, strides, primes as
bytes and selectors, header-words-as-passwords, bidirectional Bifid, BIP39 per
block) are now covered. Consistent with the consolidated verdict: the bottleneck
is **interpretive/external** — the rule that converts `+-`+header28+`7`+35
blocks into the final key is not any known structural combination of the
payload itself. Do not reopen these families without a new hypothesis derived
from a real hint.

## Session 2026-08-30 — pop culture + the Architect's diff (2 fronts, 0 solves)

Two "non-obvious" readings derived from the phases' cultural references,
both falsified by oracle (`matches_pubkey`, padding+ASCII, EVP SMALL/
COSMIC ≥85%). Scripts: `solver/pop_culture_attack.py`, `solver/architect_diff.py`.

1. **Titles/names as the Bifid square keyword** (64 keywords: SALPHASEION,
   COSMICDUALITY, ALPHANOESIS — `SALPHASEION` is an exact anagram of
   `ALPHA+NOESIS` —, KEYMAKER, TEMETNOSCE, MEROVINGIAN, NEBUCHADNEZZAR,
   WHITERABBIT, GOASKALICE, HAL9000/SAL9000, QU4RTZ, WHITEROSE etc.), periods
   570/91/38/13/7 on the faed and 91/13/7 on the dbbi + top-5 as AES/EVP
   password. **Best keyword: −6.078** (NEBUCHADNEZZAR:dbbi p7), much **worse**
   than the canonical (−5.577). Useful result: *it reinforces* that the square
   `DBIFHCEGA…` derived from the dbbi is the only one with signal (BTCSEED is
   not a keyword coincidence).
2. **The literal mapping of the Architect's ORIGINAL speech**: "select from
   the matrix 23 individuals — 16 female, 7 male — to rebuild Zion" ↔ "select
   from over twenty-three ciphers, sixteen encryptions and or seven
   intertwined passwords". Read as 7 passwords (the header28 words) × 16
   "receptive" ones (a 16 B IV): 8 7-word keys × 15 IVs (half/bh halves,
   XOR, blocks 0/34, header, cosmic, chain1/2[64:80], c4pw) + the inverse
   direction (key=duality × IV=7 words) = ~140 CBC/scan combinations → **0 hits**.
3. **~120 canonical phrases** (Matrix: "no one can be told what the Matrix is/
   you have to see it for yourself" — an exact mirror of the "in front of your
   eyes" hint with the creator's "Bingo" —, TEMETNOSCE, KNOCKKNOCKNEO, two
   doors, METACORTEX, MARK3NO11, MOBILAVE, DUJOUR; 2001/HAL; the eps3.5 double
   `qu4rtz.decr1p7.nd4c0de.perl`, the complete Red Wheelbarrow poem, BONSOIR
   ELLIOT, FSOCIETY00DAT; Jefferson Airplane; Venus Project; the "wrong"
   spellings of the monologue itself FOURTY/WAISTING/THROPHIES/YINGYANG) as
   password on the 35 blocks, SMALL and COSMIC (raw+sha256hex) → **0 hits**.
4. **Word-by-word diff of the monologue vs the film's script** (matrixfans/
   scottmanning, concordant; reproducible in the script). Unique deviations:
   insertions **YOU / ME / WELL / NOT / CODES / HOPEFULLY**, "WE"→"I" (2×),
   SIXTH→LAST, ONE→YOU, MATRIX→PUZZLE, PROGRAM→BASICS, ZION→"YOUR WILL TO
   LIVE AND", "ENTIRE HUMAN RACE"→"ENTIRENESS OF YOURSELF **SELF** … CIAO
   BELLA O", + the GSMG plea with HUNDRED FOURTY/WISEMAN ABOVE. Mechanical
   tests of the diff: inserted/duplicated words as password; extra letters
   of the spellings (U,I,H + the G of THINGKY from the pre-text — 24
   permutations "UIHG"); the ONE→YOU letter map (O→Y,N→O,E→U) applied to the
   Bifid; the duplicates' positions as block indices; 7+16=23 block selections
   (7 from the header + 16 complements, XOR/sum); 140 char/word slices of the
   monologue and the faed → **0 hits**.

**Balance:** the natural pop-culture readings (name keywords, the film's 16+7,
canonical phrases, the mechanical diff) are closed. Facts that survive as
**non-mechanized interpretive clues**: the three echoes "YOU"/"ME"/"SELF"
(+ "AND WILL") seem deliberate and do not close an oracle as a formula — it
suggests a semantic role (people of the duality?), not arithmetic; the final
"O" of "ciao bella o" and the "ying yang" spelling remain unexplained. Do not
reopen any without prediction-before-test + zero degrees of freedom.

## Session 2026-09-01 (b) — checkerboard↔Bifid composition CLOSED + unprecedented creator hints mined

**Composition (`solver/composition_attack.py`, log `_work/composition_attack.jsonl`,
Bifid validated by reproducing the BTCSEED baseline −5.577):**

- **G1** checkerboard→Bifid and Bifid→checkerboard over faed (2 mappings × 36
  pairs × 5 alphabets × 14 periods) = 18,000 constructions; best −5.577 = the
  BTCSEED itself re-emerging through the identity composition (it validates the
  pipeline, it is not a new signal). NEGATIVE.
- **G2** dbbi as keystream ± mod 25/26 over the top-200 checkerboard outputs
  = 2,400 constructions; best −7.356. NEGATIVE.
- **G3** dbbi as a columnar transposition key (widths 91/13/7/38, letters and
  digits) over faed → checkerboard = 5,184 constructions; best −6.479. NEGATIVE.

With this, the VIC composition gaps listed in the review are exhausted.

**Mining of `result.json` (427 creator messages, 2019–2026) — hints NOT
documented before in this file:**

- 2021-04-01: **"R=18 / A=1 / B=2. Could also be 21 or 1812 bit 🧐."** — confirms
  a1z26 (consistent with shabef=sha256) and suggests the numbers 21 and 1812
  (bits?).
- 2023-12-26 **"Have you tried the purple pill already?"** + 2025-09-15
  **"Carrots were originally purple, until the Dutch turned them orange in the
  1600s…"** (a direct answer to "anything else for us?") — the PURPLE theme =
  red+blue, a possible bridge with the phase-1 colors (yellow #FFF200 / blue
  #3F48CC, hex sums 47/54) and the poem "Roses are White but often Red".
- 2021-12-31 + 2023-05-02: **Neo's passport expiration date** (Matrix: 11 SEP
  2001) pointed out twice as the only date given.
- 2023-08-04: **GSMG = "Globally supporting my generation"**.
- 2024-01-26: **"Regular Bitcoin Private key"** — the target is an ordinary
  privkey (it tensions with the already-refuted BIP39/seed lines).
- 2023-01-09: **"@barrystyle provided a very specific hint already"** (it refers
  to barrystyle's post about the "Cosmic Duality" image/book, 2022-12-11:
  "you'll see how scary specific that is") + "prime number is very important".
- Creator confirmations: the blockchain messages discussed in August 2023
  **were not his nor part of the puzzle** ("Correct", 2023-08-29, answer #12653
  to #12580); this does not determine the authorship of later posts. The SHA256
  of the phase-1 text confirmed with "the author is a bit picky what he
  considers to be text" ("Good point");
  "Has anyone passed the salvation part?" → **"Partly"** (2023-08-06).

## Session 2026-08-30 — confirmed hint: p.39 "Le Miroir de la Vie et de la Mort" + mirror oracle (0 solves, 1 gap closed)

> **Provenance correction, 11/09/2026:** the #8310 attachment the creator
> replied to was recovered: it is the **Cosmic Duality cover with a yin-yang**,
> not page 39. The parenthetical "Cosmic Duality Book Page — Life and Death"
> below appears in Diego Schmidt's compilation (#43344), but is absent from the
> original message of the creator (#8328). Therefore, the page and the poem are
> not an explicit indication from him. See
> [evidence and new priority](notes/PRIORITIES_ANALYSIS.md).

**NEW primary evidence (own mining of `result.json`, via Diego Schmidt's
2025-06-13 quote):** Jrk Bgrt, **2023-01-08**: *"@barrystyle, provided
a very specific hint already. **(Cosmic Duality Book Page — Life and Death)**"*.

The parenthetical with the exact page was not documented — only the generic
reference to barrystyle's post.

1. **The identified book:** Time-Life Books, the *Mysteries of the Unknown*
   series, volume **Cosmic Duality** (1991). Publisher's synopsis: "pairs of
   opposites such as life and death, **male and female**, and especially, evil
   and good" (the same duality as the Architect's "16 female, 7 male"). Scan:
   archive.org `cosmicdualitymys0000time` (downloaded to
   `_work/cosmic_duality.pdf`, 152 pp., not versioned — regenerable from the
   identifier). **Book p.39 = PDF p.43** = the 17th-century French engraving
   **"Le Miroir de la Vie et de la Mort"** (the "ultimate duality" cited in the
   p.38 caption; book credit: Bayerische Staatsbibliothek, Munich; color version
   at the Musée Carnavalet via Bridgeman ID 419521). Printed translation on
   p.38: *"To love beauty is unwise, for time destroys it. In this world of
   contrasts, everything changes, and the moment we start to live, we start to
   die."*
2. **French verse (partial reconstruction, multi-OCR consensus)** — engines:
   the scan's tesseract layer + Windows.Media.Ocr (en-US and pt-BR) via
   `_work/winrt_ocr.ps1` over 600 DPI crops:
   `LE MIROIR DE LA VIE ET DE LA MORT / [?] la beauté d'un [vis]age, / [?]
   aymer; ce n'est point estre sage, / le temps en moins d'une heure [?] /
   tout ce monde et nostre [?] à peu [estre,] / qu'on commençons à vivre, on
   commençons à mourir.` The beginnings of lines 1–2 were not recovered (old
   italic type at the OCR limit); saved in `_work/miroir_verse.txt`. Routes to
   the complete verbatim: local tesseract, BSB digitization, the Bridgeman
   419521 asset (MeisterDrucke 403 on fetch; the Paris Musées portal does not
   filter by phrase — 451k results — and a site: search found no record with
   that title).
3. **Tests of the material** (`solver/miroir_attack.py`, 56 passwords): the
   verse (partial/reconstruction/EN translation) in raw/UPPER/no-spaces as EVP
   SMALL/COSMIC (≥85% ASCII), sha256→privkey, AES-256 on the 35 blocks (IVs
   zero/header/half); FR/EN titles; **book cipher with prime indices** over
   the verse (1/0-based letters, initials and words at prime positions);
   the **pre-Bifid** mirror mechanics (atbash of the faed/dbbi, reversals,
   the square derived from the mirrored dbbi, atbash of the output) → **0
   hits**; all mirror variants score −6.8 to −8.3, **worse** than the canonical
   −5.577 — the mirror is not a pre-Bifid layer (one more negative reinforcing
   the canonical square as the only signal).
4. **MIRROR ORACLE (new — never tested in the whole campaign;**
   `solver/mirror_attack.py`): the engraving teaches to see one thing through
   its opposite; in secp256k1, for each x there are two y (y and p−y) and the
   privkey of the mirror point is **N−k**. If the puzzle *delivers* N−k, every
   historical scan (oracle = exact pubkey) would have been wrong by a sign.
   Mirror point of the target: `04f4d1bbd9…464638c2da…dd40cc6d6` — the
   "death" address **`1LzLrZVkafbXLpam3qibRDdMe5sttUoCq4`**. Results:
   - **better_half ≠ N−half** and the two halves **do not share x** — the
     "two halves" are NOT mirror twins (it refutes the most elegant structural
     reading of the yin-yang);
   - ~3,704 32 B windows across all stages + N− of all base artifacts + the 35
     blocks and N−blocks + sha256 per block + layer combos (XOR/sum of subsets,
     symmetric pairs, header selections) + AES plaintexts of the natural keys —
     all against the mirror oracle **and** the direct one → **0 hits**. Gap
     closed for the natural families; the mirror oracle enters the permanent
     toolkit (every future candidate must check both points).

**Balance:** the confirmed hint's exact page is identified and reproducible;
its material does not close an oracle in the natural readings; the formalized
mirror mechanics (EC-negation) is refuted in the structural and natural
readings. The page's "scary specific" remains interpretive — the obvious
mechanical readings of the mirror are dead. Real next steps on this front:
(i) the complete verbatim of the verse to expand the battery (verse/book
cipher); (ii) neighboring pages of the book (p.18: Jung, "liberation from
opposites", already cited by gnomad; back cover/summary).

## Session 2026-08-30 — PROVEN RECIPE of the Cosmic passphrase ("intertwined = XOR") + complete forensic image

**1. THE GRAMMAR OF THE "SEVEN INTERTWINED PASSWORDS" IS PROVEN (positive!).**
Mining of `result.json` (k1ng's message, 2025-08-23): *"the combined
passwords produce what he said, but you need to **hash them individually and
then xor them together**"*. Verified locally with zero degrees of freedom
(`solver/intertwine_attack.py`):

```
a795de117e4725…50735 = sha256("enter") ⊕ sha256("lastwordsbeforearchichoice")
  ⊕ sha256("thispassword") ⊕ sha256("yourlastcommand") ⊕ sha256("secondanswer")
```

Equivalent to the XOR of the 7 parts of the combined password
(`matrixsumlist·enter·lastwords…·thispassword·matrixsumlist·yourlastcommand·
secondanswer`) — the duplicated `matrixsumlist` **cancels out** in the XOR ("7
intertwined passwords"). The tokens ALL come from the page (`yourlastcommand` =
*"our first hint is your last command"*; `secondanswer` = *"shabef ans too"*).
**Strategic implication:** the Cosmic passphrase has a meaningful derivation
from the page's tokens — the cosmic step of the chain is NOT a padding false
positive (it partially rehabilitates the chain against the #104 retraction);
the XOR-of-sha256 grammar is the puzzle's real mechanics.

**2. The same grammar does NOT close the 35 blocks** (batteries v2–v4:
`intertwine_attack2/3/4.py`, ~1,900 selections): chronological pool of the 31
passwords of the puzzle (selections by 0/1-based prime indices,
first-7/16/23, header-words as indices), **all C(12,7)=792 7-subsets** of the
page's core, recipe + 1 token (all extensions), the film's **16+7=23**
(16 password-parts page+
phase-3; the 7 passwords of the 7 steps in 3 forms), sliding windows of
7/16/23 words over the monologue and the 3.2.2 text, the 7 words of *"our
first hint is your last command"* (as the SMALL password — the 69-char one
remains the only one that opens), inserted diff words
(YOU/ME/WELL/NOT/CODES/HOPEFULLY), Architect phrases, `a795de11` raw as AES
key. **0 hits** (dual target+mirror oracle, CBC 6 IVs + ECB + privkey scan).
The final selection of the 35-block key is not the XOR-of-sha256 of any
natural selection.

**3. Complete puzzle image recovered and full forensic (closed).** CDX of the
Wayback revealed `gsmg.io/Puzzle` = a **real active-era PNG** (2020-11-12,
29,931 B, 1048×1556; saved to `_work/archive/Puzzle_full.png`, never present
in the repo — the ENDGAME only knew the matrix crop). Complete geography
(System.Drawing, scripts `_work/pixel_*.ps1`/`zone_map.ps1`): the 14×14 matrix
(75 px/cell, FEFEFE at (7,4) = x300–374/y525–599 ✓), the **red line
y=1047–1061** (15×1047 px 100% solid #ED1C24, zero variation), the gray footer
(y1065–1552) with: the blue GSMG logo, the "GSMG.IO 5 BTC PUZZLE
CHALLENGE" banner (OCR), the black QR (the known one — it decodes to the
address), and the prize address (OCR of the second strip). **Zero purple
pixels, zero anomalies beyond the documented FEFEFE, red line without
steganography.** The "purple pill" hides no pixel-level channel — k1ng's
conclusion ("500 hours… nothing relevant") confirmed programmatically. The
text strips below the red line = banner + address (the "text" whose sha256 =
89727c…).

**4. Sweep of the domain's archived images/pages (complete CDX).**
- `img/red_*/blue_*/black_*` (crypto_gic, n_you, open_lock_n_ing, t, ca,
  dig_i, lock_lo, banking-war): homepage assets (2020-11-15), a **marketing
  rebus** ("crypto logic", "digital", "banking war"…), not puzzle. Saved in
  `_work/archive/` for the record.
- `gsmg.io/door.png` and `img/puzzle.png`: **parking-era** captures (2025/26,
  compressed HTML) — solver probes, dead end.
- `gsmg.io/choiceisanillusion…averyspecialdessertiwroteitmyself`
  (2020-11-12, active): **it is the known phase-3 page** (README §3) — the two
  FENs (w = the given position; b = the "buddhist move" answer) and the PHASE 3
  blob match what is documented. Independent re-verification, nothing new.
- `/merovingian`, `/final_stage`, `/followthewhiterabbit`, `/phase1..3`,
  `/eps3.4_runtime-error.r00` etc.: parking-era captures (probes).
- The Wayback's `follow_the_white_rabbit.png` = byte-identical to the local
  one.

**Session balance:** the only POSITIVE is the Cosmic recipe (above) — the
first meaningful derivation of a puzzle password outside literal
concatenation; it changes the map: the grammar "intertwined = XOR of
individual sha256s" is proven and the "shabef ans too" pipeline closes
semantically. The negative: the 35-block key does not use this grammar in any
natural selection, the complete image has no hidden channel, and the new
archived doors are marketing or probes. The frontier remains: the rule that
converts `+-`+header28+`7`+35 blocks into the final key — now with the
additional strong hypothesis that it must be **a grammar derivable from the
tokens** (like SMALL=concat and COSMIC=XOR), still not found.

## Session 2026-08-31 — DBBI/FAED candidate: `SEND THE BLUE TO SET HEX`

> **Source update, 11/09/2026:** the original `dbbi_sum_faed.py` file was
> recovered from the Downloads export: X, #63518, 22/05/2026, 1,899 bytes.
> Its matrix and its three outputs match `blue_net_attack.py` exactly. The
> historical pending item of missing code is closed. This confirms the

> the reproduction, not the cryptographic interpretation of the fragments. See
> [verification](../../_work/endgame_review_2026-09-11/original_script_check.json).
> The later test that excludes `dbbi` as sums of pairs of 14 values does not
> exclude this other recipe, which uses `dbbi` as weights and then sums the edges.

A script shared on Telegram by **X** on 2026-05-22 (messages 63504–63520,
public copy at [Ideone fZkIsw](https://ideone.com/fZkIsw)) revealed a structural
checkpoint not yet documented. The construction has two exact fits:

- `len(dbbi)=91=C(14,2)`: `a=1…i=9` fills the upper triangle of a symmetric
  14×14 matrix; its 14 row sums form a periodic key;
- `len(faed)=570=38×15`: the FAED becomes 38 lines of 15 characters; each line
  sum is XORed with the key and reduced modulo 26.

The base output contains `SENDTHE` at the zero-based offset 11:

```text
JLIQFOPGVBLSENDTHECZAGJJYDSWCGUDJNFTWB
```

The blue/yellow/prime zero-mask applied to the FAED produces `BLUENET` at
offset 9; zeroing in the key matrix the edges indicated by the yellow cells
produces `TOSETHEX` at offset 11:

```text
JLUPFLPGLBLUENETDICZAGAJQDSWCGUDONFHWB
OLIQUBROVQLTOSETHEXQYOJSSICJFGUDCCVBWQ
```

The script's author published the interpretation
**`SEND THE BLUE TO SET HEX`**. The `NET` was added later by other solvers: the
three markers do not start in the same column and there was no confirmation
from Jrk. Therefore `SENDTHE`, `BLUE` and `TOSETHEX` are the reproduced
markers; `BLUENET` is a community extension. The fit `91=C(14,2)` naturally
explains the DBBI's size and gives the "zeroed out" hint a concrete
application, but the complete recipe remains post-selected.

Reproduction and null-model:
[`solver/blue_net_attack.py`](../../solver/blue_net_attack.py),
report in `_work/blue_net_attack.json`. In 2×20,000 permutations with symbol
counts preserved, none matched the published markers; a one-sided 95% upper
bound conditioned on the recipe ≈`1.50e-4`. That number does **not** correct
for the researcher's degrees of freedom nor for the post-hoc choice of words.

Short battery at the final frontier: 27 structural materials, 58 keys and 79
passphrases; ECB plus five CBC decryptions per key, EVP with real key+IV,
byte-by-byte scalar scan and direct/mirror oracles. Result: **0 private-key
hits, 0 semantic plaintexts and 0 paddings at the final layer**. A casual
padding appeared on SMALL with printability 0.418, correctly classified as
noise. Hence no tested interpretation amounts to "using the blue
positions/color/network directly as the AES key". The next frontier is to
determine the technical verb **SEND** and the destination **SET HEX**, without
promoting `NET` to a confirmed clue.

### Operationalization of the `SEND`/`SET HEX` verb — 5 readings, 0 solves (`send_blue_sethex_attack.py`)

I treated `SEND THE BLUE TO SET HEX` as the "first hint" that pins the 2nd
layer and tested concrete operationalizations of the verb NOT covered by the
previous battery. Script:
[`solver/send_blue_sethex_attack.py`](../../solver/send_blue_sethex_attack.py)
(it reuses `oracles`/`final_chain`/`blue_net_attack`), report in
`_work/send_blue_sethex_attack.json`. **73 32B keys + 20 passphrases + 6 IVs**;
hard oracle = the target pubkey `04f4d1bbd9…` + mirror, the prize address,
BIP44/BIP32 and the SMALL/COSMIC blobs. Result: **0 privkey/address hits, 0
BIP32 seed, 0 pubkey-markers on the 35 blocks, 0 semantic opens**. A single
casual PKCS7 padding (ECB under `sha256(faed@amarelo)`, ratio 0.389) = ~1/256
noise.

- **H1 — "SET HEX" = the a-i→digit→HEX decode of FAED/DBBI is the hex value.**
  FAED (570 a-i chars) decodes to 570 digits, all in 1-9 (valid hex nibbles;
  the `faed` prefix itself →`6154`). I tested the digits read as hex
  (`[:32]`/`[-32:]`, the maps a=1..i=9 and a=0..i=8), `sha256(digits)` and
  `sha256(raw)` of faed/faednp/dbbi as privkey, BIP32 seed (including the long
  285B hex) and AES key of the 35 blocks. **Nothing.**
- **H2 — "SEND THE BLUE" = select by the blue mask.** The FAED subsequence at
  the 15 linear blue positions and the 15 DBBI letters at the blue edges
  (`bbbhibeeehefbfe`), plus the yellow one (9). Decode→hex/sha256 → same
  oracles. **Nothing.**
- **H3 — colors as direct HEX value.** `0xBE2B9B` (blue) and `0x41D464`
  (yellow) — which are **exact complements** (`BE2B9B ⊕ 41D464 = FFFFFF`) — as
  key (repetition→32B, `sha256` of raw/ascii-hex/decimal, concatenated pairs)
  and as the **IV** of the 35 blocks. **Nothing.**
- **H5 — instruction-string as password.** `sha256` of
  `SENDTHEBLUETOSETHEX`/`SET HEX`/etc. as the blocks' AES key; colors and
  faed/dbbi digits as EVP passphrase on SMALL/COSMIC. **Nothing** (it confirms
  and extends what `blue_net_attack.py` already turns).

Incorporating the ground-truth gleaned from `result.json` (the coordinator's
corrections):

- **X's verbatim recipe (id 63520):** "dbbi row sums = repeated key; faed
  570=38×15 → 38 lines of 15, summed; XOR with the key; blue/yellow zero-masks
  → SENDTHE, BLUE, TOSETHEX". It is **exactly** what `blue_net_attack.py`
  already reproduces byte for byte. The `ideone fZkIsw` is NOT X's script (it
  is a prime generator from another user); the real `dbbi_sum_faed.py` is not
  in the export.
- **Reframe by the senior solvers:** *gnosis* (id 64922) — the markers read as
  **verifiers**, not the final AES key; what would be missing is "one last
  binary-composition step that Jrk called **yinyang**". *Vasilis Dragon*
  (id 65629) — "the s15 / P-M 'set hex' readings are curve-fit, they're dead"
  and he already ran all the retained values as key under EVP-md5/sha256 →
  nothing. **My 0s on H1-H5 are an independent confirmation of that verdict.**
- **H6 — the "yinyang"/verifier hypothesis (new front).** If the markers only
  validate the dbbi/faed alignment, the key would come from binary-composing
  the two halves. I tested concrete endgame pairs: `HALF ⊕ BETTER_HALF` (the
  two halves already decoded from the cosmic), `sha256(half‖better_half)`,
  `bluepos ⊕ yellowpos`, `blue ⊕ set-hex`, and the base/blue/yellow rails
  XORed → privkey + AES-35-blocks. I also tested `half` and `better_half`
  **alone** as privkey. **Nothing** — no obvious binary composition yields the
  key.
- **H7 — the EI E lead (id 66216).**
  `BLUENET as hex = 061119242f3a5863767e81a3aab9c1` (15B = the 15 blue
  positions); the only missing hex digit is **`d`** (0x0d); in DBBI `d`
  appears 4× (pos. 1,48,55,74; sum **178** → row 13 col 10 = the last yellow
  in row-major). I tested the 15B hex and the completions with `d` (pad-0,
  `+0x0d`, repetition→32B, `sha256`, and `178` as material) as key/privkey.
  `blue_net_attack.py` already covered `sha256`/`repeat16` of `blue16` and of
  the set `0123456789abcdef`; the direct 32B forms added here also give **0**.

**Balance:** the "set hex → key" readings are now exhaustively NEGATIVE on hard
oracle, corroborating Vasilis's verdict that they are curve-fit. What I
**cannot** pin without more information: (a) the "yinyang"/final
binary-composition step Jrk mentioned — the published material has no unique
definition of WHICH two operands to compose nor WITH WHICH operation (I tested
the most literal pairs; the space of arbitrary compositions is too large for
gradient-free blind search); (b) X's real `dbbi_sum_faed.py` script and the
associated image (outside the Telegram export). The front remains
interpretive: the markers are probably **alignment verifiers**, and the rule —
not yet published — that turns the verified material into the AES key of the
35 blocks is missing.

## Session 2026-08-31 (b) — multi-agent campaign: verification of the positives + 4 fronts closed + Telegram intelligence

A campaign of 4 parallel agents, with independent re-verification of the
"load-bearing" findings and of the suspicion of an oracle error. **Balance: 0
solves, but the verified positives and the bottleneck re-confirmed as
EXTERNAL.**

### 1) Positives re-verified (independent, byte for byte)
- **`intertwined = XOR`**: `sha256("enter") ⊕ sha256("lastwordsbeforearchichoice")
  ⊕ sha256("thispassword") ⊕ sha256("yourlastcommand") ⊕ sha256("secondanswer")`
  == the Cosmic passphrase `a795de117e472590…52e50735` **(exact match
  reproduced)**. Since hitting 256 exact bits is not brute-forceable, the
  grammar XOR-of-sha256 is real (not a padding coincidence). It reinforces the
  partial rehabilitation vs. #104.
- **Canonical chain**: `final_chain.reproduce()` gives `half=0423d911…`,
  `better_half=48cc46e6…`, header `+-`+28B+`7`, 35×32B. The sha256 checkpoints
  match those of the senior solver Vasilis Dragon (Telegram id 65629): cosmic
  `4f7a1e4e`, the post-AES chain4 1151B `e4269ed5`, the 35 blocks 1120B
  `43d3fe43`. **Confirmed that we attacked the canonical chain**, not the
  broken #68 derivation (`a80a399a`, "wrong bytes").

### 2) SUSPECTED ERROR investigated — oracle blind spots (real, though benign)
`solver/strong_oracle_35.py` + `solver/strong_recheck.py`. The old detector
(`intertwine_attack.full_battery`) had 3 REAL blind spots: (a) the privkey scan
only at multiples-of-16 offsets (it missed an unaligned privkey); (b) no WIF,
BIP39 or HEX-ASCII privkey; (c) only 5 IVs. **But removing the three revealed
NOTHING**: 38 already-"exhausted" families × 6 CBC IVs + ECB × byte-by-byte
sweep + WIF + BIP39 + hex-ASCII (target+mirror) → **0 hard, 0 soft**. Important
nuance: the 80% ASCII gate of `valid_pt` only affected the SOFT report — the
raw privkey scan already ran independently, so it never hid a raw privkey.
**The old negatives of the 35 blocks hold even without the blind spots** — the
doubt "what if the detector was weak?" is closed. `strong_oracle_35.py`
becomes the canonical detector.

### 3) Third grammar over artifact-bytes — CLOSED
`solver/third_grammar_attack.py`. It applied the PROVEN grammars
(`XOR(sha256_individual)` / `sha256(concat)` / header-selector) to the
**chain's intermediate artifacts** (half, better_half, E_C, E_S, keymat79,
cc[833:865], header28, the XOR of the 35 blocks) — a gap `intertwine_attack.py`
had left (it had only tested token strings). **103 keys, 0 hard, 0 soft** under
the strong detector. The strongest a priori keys (`sha256(half‖better_half)`,
`XOR(sha(half),sha(bh))`, `XOR(sha(E_C),sha(E_S))`) all negative. The two
halves do **not** form the privkey by XOR/mul/sha/and/or/add-bytewise nor ±mod
N (verified separately).

### 4) SEND THE BLUE TO SET HEX — CLOSED (see the detailed section above)

`solver/send_blue_sethex_attack.py`, 7 hypotheses, 73 keys + 20 passphrases, 0
hits. Independent confirmation that "set hex" is curve-fit (Vasilis's verdict)
and that the SENDTHE/BLUE/TOSETHEX markers are **alignment verifiers**, not the
key (gnosis's reframe). New fact: FAED → 570 digits **all in 1-9** (valid hex
nibbles); exact complementary colors (`BE2B9B ⊕ 41D464 = FFFFFF`).

### 5) Telegram intelligence (read-only gleaning of `result.json`) — UNPRECEDENTED here
- **Creator (Jrk Bgrt / @SoWut), 2025–2026 — NO operational hint.**
  2026-03-03: *"No hints, only free will."*; the only social pointer: *"Looks at
  gnomad. 👀"* (it points to the user **gnomad** as the one on the path);
  *"I only need to look at the address. If any of you reaches the next phase, the
  price is taken in no-time."*; *"I'm going to rewatch episode 3.5 with the better
  half."* (Mr. Robot + partner). 2026-05-28: *"The puzzle is still valid!"*.
  The New Year's binary message (2026-01-01) decodes to *"…here's a 'tiny hint'
  <3"* — probably a tease. "better half" = **his partner** (confirmed
  2025-04-28), not a cryptographic artifact.
- **Decisive framing hint (2024-01-26): "Regular Bitcoin Private key"** —
  the target is an **ordinary 32 B privkey**, not a seed/BIP39. It reorients: the
  final plaintext of the 35 blocks must *contain a raw privkey*; the BIP39 lines
  are probably noise (consistent with all the BIP39 negatives).
- **Community state-of-the-art (Vasilis Dragon, id 65629):** he already ran ALL
  the retained values as key (8 K-values, 4 E-fields, the cosmic key, header28,
  C32, the faed s15 rail + completions, yellow-prime+blue, the "68-byte
  half/better-half thing", two-primes) under the exact EVP KDF → nothing. His
  diagnosis of the blocker: *"either it's a transform nobody's hit in seven
  years, or the missing piece died with the site"* — and what is publicly
  missing is **the live salphaseion/cosmic page (the instruction text around the
  blobs) and the 2019 first hint verbatim.**
- **gnosis (id 64922):** what is missing is *"one last binary-composition step =
  yinyang"*.

### Campaign verdict
The 4 attacked fronts close with a control-validated negative; the suspicion of
an oracle error was investigated and is **benign** (the negatives hold). No new
computational path opened. The bottleneck is re-confirmed
**external/interpretive**: the rule that converts `+-`+header28+`7`+35 blocks
into the prize's regular privkey is not derivable from the public material — it
needs the original live page or the 2019 first hint verbatim (converging with
the community's senior solver). **Do not reopen sweeps over the 35 blocks
without a new hypothesis derived from a real external hint.**

## Session 2026-08-31 (c) — exhaustive web archaeology: the "external unlock" theory REFUTED

A workflow of 6 recovery agents + synthesis (Wayback CDX + `id_`, decompile of
the `app.js`, cross-check in `result.json` and Reddit). Motivation: the
community's senior solver (Vasilis Dragon) diagnosed that two EXTERNAL pieces
would be missing — the SalPhaseIon/Cosmic *live* page with "instruction text
around the blobs", and the 2019 first hint *verbatim*. **Both were investigated
to the end; neither exists. The external-unlock theory is refuted.**

### (a) Does the live page have a hidden instruction? — NO (refuted)
The 6 snapshots / 5 distinct digests of `gsmg.io/89727c…` (2023-06-01 →
2026-04-05) were downloaded and diffed byte for byte. In ALL of them, the only
text outside the two `<textarea>`s is: `<title>GSMG Puzzle</title>`, the meta
description, `meta robots noindex`, the two `<h1> SalPhaseIon </h1>` /
`<h1> Cosmic Duality </h1>`, and `body{font-family:'arial'}`. **Zero comments,
zero `<p>/<div>/<a>`, zero payload.** Timeline changes are only cosmetic (tag
case, reindentation) and, from Oct 2025 on, a `<script>` that is only the
Cloudflare beacon (it does not read the textareas, does not decode, does not
redirect). The SPA's `/salphaseion` route has only a 2026 capture = an empty Vue
shell. **ADDITIONAL OWN VERIFICATION:** the repo's transcription (README) of the
two textareas matches **byte for byte** the 2023-06-01 live page (SalPhaseIon
1075 chars, Cosmic 1792 base64 chars, whitespace-normalized) — there is no
transcription error in the endgame's base.

### (b) The 2019 first hint verbatim — RECOVERED
In 2019 `gsmg.io` was the trading platform (a Vue SPA); the puzzle lived on the
`/puzzle` route, with markup embedded in the `app.js` bundle. The component has
`script: null` (100% static markup). The first hint verbatim is **only**:
```
<h1 class="headline">GSMG MEGANIGMA || 5 BTC</h1>
<img src="/img/follow_the_white_rabbit.png" alt="Follow the white rabbit">
```
- Source: the `app.js` of 2019-04-28; the `/puzzle` route's `render` function is
  byte-identical in 2019 and 2020 (md5 `a7dda948140b3619ef2e9336edd0b282`).
- `follow_the_white_rabbit.png` (350×350) = the Phase-1 14×14 matrix itself; no
  tEXt/iTXt/zTXt chunks; immutable digest 2019→2026.
- Verbatim corroboration: the solver `silver_anth` (the 1st to solve Phase 1,
  2019-04-20) posted the photo of the announcement: *"originally was just this
  image"*; Reddit `r/bitcoinpuzzles/comments/dfwcqk` (OP `Sandalphon69`,
  2019-10-10) describes Phase 1 the same as the README.
- **The first hint has NO prose/instruction around it** — it is only the matrix
  image under the heading. Nothing hidden is missing.

### Unprecedented items (minor, no puzzle payload)
1. **The original title "GSMG MEGANIGMA || 5 BTC"** (the README noted "GSMG.IO 5
   BTC PUZZLE CHALLENGE"; note that `GSMGIO5BTCPUZZLECHALLENGE` remains the
   string HASHTHETEXT that generates the URL of the endgame — a separate, intact
   fact).
2. **The comment `<!-- Nice to see you around! Good luck little bunny hunter ;) -->`**
   in `theseedisplanted`, present only in the 2026 snapshots (absent in
   2020/2022) — dead-domain era, Matrix flavor, no payload.
3. All the Matrix hash-paths and quote-paths (`merovingian`, `whiterose`,
   `hopeisthequintessential…`, and the `4f7a1e4e…` = sha256 of the Cosmic
   plaintext) have only a 2025-2026 capture = empty Vue shell / 530 error /
   "for sale" page. **No genuine post-Cosmic stage exists in the archive.** The
   2025 `app.js` has zero occurrences of
   `salphaseion/cosmic/89727c/choiceisanillusion`.

### Test of the new strings (ultracode, bounded, unprecedented)
`GSMG MEGANIGMA` (all forms), `MEGANIGMA`, and the "bunny hunter" comment
(15 strings × {raw, upper, no-space}) as: sha256→AES key of the 35 blocks
(strong target+mirror oracle, 6 CBC+ECB IVs, byte-by-byte scan) and
raw→EVP passphrase on SMALL/COSMIC. **0 hits, 0 soft.** The new strings are not
a key/password.

### Verdict
The web archaeology **produced no new external lever**. The two supposedly
missing pieces do not exist: the live page was always only the two textareas
(byte-correct in the repo), and the first hint was always only the matrix image.
The web is dead and for sale; there is no uncaptured page, stage, instruction
prose or external artifact. **Implication (map change):** the missing piece — if
it exists — is **INTERNAL to the decipherment of the 35 blocks themselves** (or
a re-reading of the Chain4→35-blocks chain that #104 marked as "a reproducible
construction, not validated"), **not** a hint/page lost on the web. This refutes
the dominant "external unlock" hypothesis and reorients all future work into the
payload already in hand.

## Multi-agent synthesis A1–A4 (2026-08-31) — verdict and stopping criterion

A campaign of 4 agents (chain-auditor, mask-hunter, H1–H3 re-reads, skeptic)
consolidated and **re-verified byte for byte** in this session. Runnable
scripts: `solver/a1_integrity_checks.py`, `solver/mask_provenance.py`,
`solver/a3_rereads_attack.py`, `solver/a4_controls.py`.

### 1. Hard oracle — NOTHING opened
No candidate produced the target pubkey `04f4d1bb…f33559`, its EC mirror, nor
the prize address `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` (h160 `a955…bae4`).
`_work/a3_rereads_attack.jsonl` = **0 bytes** (0 hits over 87 keys). **There is
no SOLVE.**

### 2. Chain — the 35 blocks (`43d3fe43…`) are **SUSPECT**, not the right bytes
Reproducibility (`final_chain.py`) proves only that the pipeline is
**deterministic**, not correct. The **only two strong anchors** — (a) the COSMIC
password `a795de11…` = the XOR of sha256 of 5 phrases; (b)
`half`/`better_half` → `1JG648…`/`145ZQ9…` (external match, CHECK 5) — live on
the **COSMIC→matrix** branch, which is **TERMINAL** (it does not feed the 35
blocks and does not give the prize). The branch that PRODUCES the 35 blocks
(Chain1→Chain2→Chain4) has its decisive node, the **Chain4**, classified as
**padding-only with a circular anchor**.

**Chain4 mask = CONSTRUCTED (not derived), byte-exact:**
`CHAIN4_MASK = b657264f2f6e6921 == cosmic[158:166] XOR "Salted__"`
(`equals_mask=True`, A1-CHECK1 and A2-TESTE1). The mask's 8 bytes are
**entirely consumed** when forcing the 8B `Salted__` header; the salt
(`5bbd88ac…`) and body become deterministic. The header, therefore, is
**tautological — imposed, not an independent anchor**. The search for a
derivation of the mask (A2 D1–D8: sha256/md5 slice, XOR of subsets, artifact
slices, salts; + A4: concat→sha256/md5, reverse, self-XOR) came back **all
empty**. The only residual non-tautological signal: PKCS7 pad = `0x01` (1/256,
very weak). **The #104 critique PROCEEDS.** The non-trivial ties of the
35-block branch are weak: a unique uncompressed WIF (CHECK3, ~2%), a unique
offset-64 in the Chain4 (CHECK4, but ~25% hit by chance), and only 2 anchored
bytes (`cosmic[64:66]`). **Confidence in the 35 blocks based on the header =
ZERO.**

### 3. H1–H3 re-reads — CLOSED under strong oracle
87 keys (H1 header28-as-privkey = 20; H2 sha256 of the plaintexts = 41; H3
XOR-sha256 of the plaintexts = 26), **0 hard hits, 0 soft**. The missing
**POSITIVE** control was written and runs (`a4_controls.py`,
`ALL_PATHS_FIRE=true`): the detector recovers a needle planted on the 6 paths
(unaligned offset, AES-CBC pipeline, keyself, WIF, hex-ASCII, BIP39-derived).
**The negatives carry weight — they are not engine incapacity.**

### 4. STOPPING CRITERION → **(c)** one proven padding-only/suspect link
It is not (b): (b) requires "all links ANCHORED", and the **Chain4 is provenly
padding-only/circular** (A1+A2, confirmed by A4). The named constructive step is
**re-anchoring the Chain4 with a hard anchor** — however this does **NOT
authorize a blind sweep**; the circularity only breaks with an independent
source for `b657264f…`/offset-64/the `[158:-1]` slice, and that source today
**does not exist in the repo** (all plausible derivations already came back
empty). Concrete, falsifiable actions, without sweep:
- **(c1) — the most decisive one, external archaeology:** check whether
  `CHAIN4_SHA256` (`e4269ed5…`) and `BLOCKS_SHA256` (`43d3fe43…`) were
  **published by the creator/Vasilis BEFORE** this pipeline. If so, the Chain4
  is genuine; if they were born from the pipeline itself, they are
  self-referential and the Chain4 remains **unfalsified** (outside the repo's
  byte-exact reach). The only item capable of changing the Chain4's
  classification.
- **(c2) — a bounded internal probe (the only one not covered by H1–H3):**
  the header28 `ca9e…e705` under **endianness/byte-inversion** as a raw 32B
  privkey — defensible by the creator's 2024-01-26 hint ("Regular Bitcoin
  Private key" = a raw 32B, not a seed). A3 only tested the direct order. It is
  a new hypothesis (it does not repeat the H1 family), testable against the
  strong oracle.

**Beyond that: STOP.** The internal computational space is exhausted; without a
concrete hypothesis derived from a real hint/insight, no new sweep is justified.

### 5. Recorded open items (not verifiable from the repo / real blind spots)
- External attestation of `CHAIN4_SHA256`/`BLOCKS_SHA256` (item c1).
- BIP39 blind spot: `oracles.check_mnemonic` requires ≥60% distinct words → a
  degenerate/low-diversity mnemonic would be **silently lost** (orthogonal to
  H1–H3, which are high-entropy outputs).
- The header28 endianness variant in H1 (item c2).

## Session 2026-08-31 (d) — REDIRECTION: the "35 blocks" are a community fabrication; the real frontier is the Cosmic plaintext `cc`

Close-out of the `.claude/plans/endgame-internal-frontier.plan.md` plan (Phase
0→2, the A1–A4 team + provenance archaeology + own verifications). **The
strategic conclusion that changes

the map:** the "35 blocks" target that the community (and previous sessions of
this repo) had been attacking **is not the creator's path** — it is a
self-referential construction. The VERIFIED frontier retreats to the Cosmic
plaintext `cc`.

### Evidence (3 independent angles, all verified byte for byte)
1. **Chain4 mask CONSTRUCTED:** `b657264f2f6e6921 == cosmic[158:166] XOR
   "Salted__"` — the mask's 8 bytes are exact reverse engineering to impose the
   `Salted__` header. The header is tautological, **not** an independent anchor
   → the issue #104 critique **proceeds**. Every search for a hard derivation of
   the mask (A2 D1–D8 + A4) came back empty; it never appeared on Telegram
   (`b657264f` = 0 occurrences in `result.json`).
2. **Self-referential provenance:** the hashes `e4269ed5` (chain4) and
   `43d3fe43` (35 blocks) appear **a single time** in the whole export (Vasilis,
   2026-06-21), labeled by the author himself as coming "from the issue dumps" —
   without precedent, without independent attestation, ~10 months AFTER the
   `4f7a1e4e`. The creator **never** mentioned "35 blocks"/"Chain4"/the 103²
   matrix/the intermediate `Salted__`. (The phrase "half and better half" is
   genuine puzzle text; the matrix *mechanics* is a solver derivation.)
3. **Terminal branch → scam addresses:** the 103² matrix → `half`/`better_half`
   derives (compressed pubkey, verified in this session)
   `1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu` and
   `145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ` — exactly the addresses of issues
   #80/#99, which are **not the prize** and have no legitimate derivation to it.
   This branch is TERMINAL.

### The genuine endpoint: `cc` (Cosmic plaintext)
- **Doubly anchored:** the passphrase `a795de11…` (the XOR-of-sha256 derivation
  of the 5 tokens, proven) deciphers the Cosmic blob into **1327 bytes with
  `sha256 = 4f7a1e4e…`** — the independent, multiply attested anchor (Cuevabit
  2025-08-09, before everything). Verified now.
- **Characterization:** 1327 bytes and **1327 is PRIME** (creator: "a prime
  number is very important"); entropy 7.87 bits/byte (high, encrypted/dense);
  0.48 printable; 255/256 distinct bytes; `1327×8 = 10616 ≈ 103² = 10609`
  (7 left over). It is high-entropy bit material.

### Bounded tests of this session (all negative, control-validated)
- **(c2) header28 in inverted endianness** as a raw privkey (11 forms): 0 hits.
- **cc swept for the prize's privkey/WIF:** 1296 offsets + embedded WIF + sha of
  natural slices + the 103² row/col-sums → **0 hits**. The privkey is NOT
  embedded raw in `cc`.
- **half/better_half** and direct combinations as privkey: 0 (session b).
- **H1–H3 internal re-reads** (87 keys) + strong_oracle_35: 0 (with the positive
  control `a4_controls.py ALL_PATHS_FIRE=true`).

### Verdict and next frontier (honest)
Nothing opened; **it is not solved**; the prize remains intact on-chain. But the
map changed: stop attacking the "35 blocks" (a fabricated target). **The real
frontier is the correct interpretation of `cc` (1327 B, prime, high entropy)
that produces the prize's "Regular Bitcoin Private key"** — a reading DIFFERENT
from the community's 103² matrix (which is terminal). This requires a new,
concrete and falsifiable hypothesis about `cc` (a 2nd cipher layer? another
geometry of the 1327/103²? the role of the prime 1327?) — **not** another sweep.
The bottleneck remains interpretive/external (a new creator hint or human
insight), now with the target re-centered on the right artifact.

## Session 2026-08-31 (e) — team on `cc` (0 solve) + BTCSEED CONFIRMED real → the prize comes from the faed branch, not the Cosmic

An INV1/INV2/INV3 round + skeptic (the `gsmg-cc-frontier` workflow) over the
Cosmic plaintext `cc`, plus the own resolution of H-NEXT-1. **0 SOLVE**,
control-validated negatives. But the endgame map became coherent for the first
time.

### Fronts closed in this round
- **half/better_half = the OWNER addresses, not the key (on-chain, live):**
  `1JG648…` received 1,756,275 sats in 101 txs, **balance 0**; `145ZQ9…`
  likewise — dust from ~90 deposits, **burned** keys (the privkeys leaked in the
  #80/#99 scam, "Donate to my btc"). They are the duality "half and better half
  … also need funds to live" turned to dust by third parties, NOT the prize.
- **half/bh ≠ the faed 2nd-layer key** (INV1): as keystream over the BIF_REST
  (563 chars), 12 outputs, all worse than raw; a null-model of 500 random
  keystreams → half/bh fall WITHIN the noise (mean −7.86). Refuted,
  not-apophenia.
- **The prime 1327's geometry (INV2): 37 readings, 0 hits** (bits 8·1327, bytes
  2·3·13·17, 7 bits left over, cc mod N, base-38). Transposing high entropy
  remains high entropy.
- **A 2nd layer on cc by derived grammar (INV3): 284 unique keys, 1420
  decryptions, 0 hits** (SMALL=concat→sha256, COSMIC=XOR(sha256), sha/sha² of
  the answer, half/bh). cc does not open.

### H-NEXT-1 RESOLVED — BTCSEED is a REAL signal, not circular
The skeptic's doubt: was the faed Bifid's CANON alphabet fitted to the word
"BTCSEED" (circular)? **No.** Verified byte for byte:
- The first-occurrence order of the 9 symbols in the `dbbi` is **`dbifhcega`** =
  exactly the keyword of `CANON_ALPHA` (`DBIFHCEGAKLMNOPQRSTUVWXYZ`). The
  alphabet is **deterministically forced** by the dbbi artifact — zero freedom
  to fit the word.
- `solver/skeptic_btcseed_null.py`: only **8 of 362880** A–I permutations give
  the "BTCSEED" prefix (2.2e-5); 200k random permutations → 7 hits (3.5e-5).
  BTCSEED is genuinely rare, and the CANON alphabet (unfitted) hits that event.
  **Real signal, legitimate foothold.**

### COHERENT FINAL MAP of the endgame (synthesis of all sessions)
- **The SalPhaseIon/Cosmic page** (byte-verified, no hidden instruction) has TWO
  branches:
  1. **The faed/BTCSEED branch (SalPhaseIon)** = the INTENDED path of the
     `1GSMG` prize. BTCSEED is a real header; the **2nd layer over the BIF_REST
     (563 post-BTCSEED chars) → the "Regular Bitcoin Private key"** is the
     FRONTIER. Locked by an external parameter (the 2nd layer's alphabet/cipher)
     that blind search does not pin — exhaustively attacked, computational space
     closed.
  2. **The Cosmic/cc/103²-matrix branch (Cosmic Duality)** = a DEAD END. It
     produces half/better_half (the "owners", now burned dust); the downstream
     "Chain4/35-blocks" is a community FABRICATION (constructed mask,
     self-referential hashes, the creator never attested). It is NOT the prize's
     path.
- **Conclusion:** years of community effort and of previous sessions were spent
  on the WRONG branch (Cosmic/35-blocks). The prize depends on deciphering the
  **BIF_REST**'s 2nd layer, and the real unlock = the creator's external hint
  that pins that layer's parameter (or human insight). The pattern is confirmed:
  interpretive/external bottleneck, now with the right branch isolated.

### Concrete threads not yet exhausted (for the next one, without sweep)
- **H-NEXT-2:** the SMALL blob (`U2FsdGVk…QvX0…`) of the SalPhaseIon textarea is
  a GENUINE `Salted__`; attacking it with material derived from the **faed**
  pipeline (not the Cosmic XOR passphrase) is finite.
- **The BIF_REST 2nd layer:** the real target, but it needs the external
  parameter (alphabet/keystream) — name the parameter's source (hint) before any
  new code.

**Verdict:** not solved; prize intact. This session's gain: the prize branch was
ISOLATED (faed/BTCSEED), the dead end (Cosmic/35-blocks) was proven fabricated,
and the only positive signal (BTCSEED) was confirmed real. What is missing is
external.

## Session 2026-09-01 — 3 direct tries at the 2nd layer (all negative, control-validated)

Direct attack on the two threads named in session (e), + 1 unprecedented
crossing. All with hard oracle (target/mirror privkey, AES SMALL/COSMIC ≥85%
ASCII) and the English Scorer.

1. **Genuine SMALL blob (H-NEXT-2):** 216 principled passwords — concat→sha256
   and XOR-of-sha256 (proven grammars) over the page's tokens + the faed's
   decoded phrases + "our first hint is your last command" + BTCSEED — via EVP.
   **0 readable plaintext, 0 SMALL→COSMIC link (sha256(pt) does not open
   COSMIC), 0 privkey.** The SMALL does not open to instruction/answer under any
   derived password grammar.
2. **The decoded dbbi as the 2nd layer's keystream (BIF_REST):** dbbi (a-i→1-9),
   cumsum, matrixsumlist and dbbi+matrixsum as a mod-25 keystream
   (vig_dec/enc/beaufort) over the 563 chars. **All outputs GET WORSE** (best
   −7.56 vs raw REST −5.59); 0 hard oracle. The 2nd parameter is NOT the decoded
   dbbi.
3. **RAW `cc` crossing the faed branch (Cosmic Duality = combining,
   UNPRECEDENTED):** the Cosmic plaintext `cc` (1327B) as a mod-9 keystream over
   the PRE-Bifid faed (then canonical Bifid) and mod-25 over the BIF_REST
   (offsets 0/7/158/163/833), + cc slices as AES key. **0 hard hits, all outputs
   worse than raw.** The two halves of the "duality" do not combine at the raw
   level to reveal the payload.

**Balance:** the remaining concrete threads are closed. Decisively and multiply
confirmed that **the BIF_REST 2nd layer's parameter is NOT derivable from any
artifact in hand** (dbbi, faed, cc, half/bh, matrixsumlist, the page's tokens)
by any tested combination operation. The prize comes from the faed/BTCSEED
branch (identified), but the final step requires **external information** (the
creator's hint that pins the 2nd layer's alphabet/keystream) — neither the
community in ~6 years nor this session's multi-agent campaigns have found it.
Stop sweeping; the unlock is external.

## Session 2026-09-01 (continuation) — post-commit external audit and resumption criterion

The term **"external unlock"** above needed disambiguation, since session (c)
had already refuted two strong versions of the hypothesis: there is no lost
instruction text on the live/Wayback page and there is no "2019 first hint"
different from the preserved material. The correct conclusion is narrower:
**the entire known public historical corpus is exhausted**; only a genuinely new
primary hint from the creator (or a new, provenanced primary artifact) can pin
the missing parameter.

### Sources verified in this continuation

- The local `result.json` export ends on **2026-07-08**. The previous mining
  already covers the 427 messages attributed to the creator up to that cut; the
  group's latest messages contain no new post by Jrk/@SoWut. Hence the only
  concrete temporal blind spot is content published **after 2026-07-08**.
- The current public search for GSMG/SalPhaseIon/BTCSEED/"Regular Bitcoin
  Private key" revealed no primary hint later than the export. Reddit,
  Bitcointalk and the main public repository repeat already-archived material or
  claims without provenance.
- The recent repository `jackdevs66/GSMG5_CDuality`, presented as a
  "reproducible solution", **is not a solution of the prize nor does it carry
  the FAED 2nd layer**. It only reproduces the already-known Cosmic branch: the
  seven words, the passphrase `a795de11…` and the plaintext of
  `sha256=4f7a1e4e…`. It does not publish the privkey of the `1GSMG` address,
  does not close the on-chain oracle and adds no primary material. It is an
  independent confirmation of the `cc` endpoint, nothing more.

### Operational rule (avoids reopening dead sweeps)

**RESUME only if** at least one of these falsifiable signals appears:

1. a primary message from Jrk/@SoWut later than 2026-07-08;
2. an original artifact with verifiable provenance that alters `dbbi`, `faed`
   or the instruction around them;
3. a human hypothesis that explicitly names the 2nd layer's cipher **and**
   derives its parameter from a still-untested clue.

Repos, posts or scripts that merely reproduce `a795de11…`, `4f7a1e4e…`,
half/better_half, Chain4 or the 35 blocks must be classified as **duplication of
the Cosmic branch/dead end**, not as progress. Until one of the three signals
above exists: **STOP — monitor the primary source, do not sweep.**

## Session 2026-09-01 (h) — `BTCSEED` taken literally (5 new hypotheses, 0 solve)

This resumption exceptionally satisfies item 3 above: instead of varying the
Bifid yet again, five concrete meanings for the `BTCSEED` header were written
before testing, each with a finite space and a hard oracle. The positive controls
verify the implementations; no language score was accepted as a solution.

1. **Bitcoin standards (`solver/btcseed_standard_attack.py`).** `BTCSEED` was
   interpreted as the normative BIP32 operation
   `HMAC-SHA512(key="Bitcoin seed", data=seed)`. BIP32 vector #1 matches byte
   for byte. **109 natural materials** were tested (FAED/BIF/REST, base-9/hex,
   interleaved 285 halves, prime subsequences and the B/C/D/E channel),
   **21,578** direct-privkey queries and **82,790** children on 85 common paths.
   The 104 zero-based prime positions of the full BIF were also preserved raw:
   `104=2×52`, so their halves and alternating channels enter as WIF/seed
   without remapping. Of the **28** materials with 51/52 characters, **0 are
   valid Base58Check WIFs**. Global result: **0 hits**.
2. **Safe-prime duality (`solver/btcseed_duality_attack.py`).** The Telegram id
   43442 observation was confirmed: `len(BIF_REST)=563`, 563 is the 103rd prime
   and, more specifically, **`563=2×281+1`**, with 281 also prime. Removing the
   header deterministically separates `rest[0::2]` into 282 base-25 symbols and
   `rest[1::2]` into 281 `{B,C,D,E}` symbols. These four are exactly the CANON
   square's 2×2 corner, that is, a base-4 digit; pairing the channels gives
   base-100 with no free key. The two coordinate orders, two positions of the
   surplus symbol, direct/integer base-100 and the geometric operations
   `+/-/reflection` produced **52 texts** and **70 unique binary streams**, with
   **29,976** privkey windows: **0 AES/privkey hits** and all textual scores
   worse than the baseline.
3. **Seven intertwined letters (`solver/btcseed_intertwine_attack.py`).** The
   authentic grammar `XOR(SHA256(part_i))` first reproduces the exact Cosmic
   control `a795de117e472590…52e50735`. Applied to the seven letters of
   `BTCSEED`, it generates
   `e0b6613e9db7370d2e45aa68b55e23b67fbbc6aa10d689804bf44f1e635b7c82`; it is not
   the prize's privkey and does not open SMALL/COSMIC in raw/hex. The diagnostic
   lowercase form also fails.
4. **Bazeries (`solver/btcseed_bazeries_attack.py`).** The report immediately
   after the finding (Telegram id 43274) said the REST had a "full match" with
   Bazeries on dCode; this was a named cipher not yet implemented in the repo.
   The public vector `UNIVERSITY --900004--> QMHATRMGXS` validates the
   implementation. Numeric keys strictly anchored in `563`, `103`, `570` and
   `matrixsumlist=101`, with the traditional keyword, `BTCSEED` or `DBIFHCEG`,
   gave **16 candidates**, **0 hits**; the best score was −7.35, much worse than
   raw REST −5.59. The community classifier was a false positive.
5. **The usable channel and the title (`solver/btcseed_payload_attack.py`).**
   The 282-symbol base-25 channel was attacked by statistical Vigenère/Beaufort
   recovery at periods 1–50,57,91,94,141: **216 candidates**, 0 oracles. The
   artificial −4.22 score at period 141 uses only two observations per key
   symbol and is overfitting; sustainable periods show no English. Since
   `SALPHASEION` is an exact anagram of `ALPHA NOESIS`, the "title as the 2nd
   layer's parameter" gap also received **72** direct tests (`SALPHASEION`,
   `ALPHANOESIS`, `NOESIS` and `SAL/PHASE/ION`, three directions, two alphabets,
   REST/channel). **0 hits**; best −7.38.

Full reports: `_work/btcseed_standard_attack.json`,
`_work/btcseed_duality_attack.json`, `_work/btcseed_intertwine_attack.json`,
`_work/btcseed_bazeries_attack.json` and `_work/btcseed_payload_attack.json`.

**Verdict:** `BTCSEED` remains an authentic signal and the prize's branch, but
it does not mean direct BIP32/WIF, the seven letters in the XOR grammar,
Bazeries, the base-100 fusion of the channels, nor Vigenère/Beaufort with the
title. **0 solve.** The second layer's unequivocal parameter remains absent from
the public corpus. STOP this recipe: do not expand the enumeration without a new
primary hint or a cipher+parameter derived before testing.

---

## Audit 2026-09-02 — the community chain is a MIRAGE; the real KDF is EVP-SHA256; no blob was opened

Two multi-agent rounds (18 + 8 families completed, ~14 million hard-oracle
tests, **0 hits**) turned over this file's premises. Three results invalidate
earlier passages and must be read before any new work.

### 1. Chains 1→4 / `cc` / half / better_half / "35 blocks" are padding false positives

All four of the chain's "decrypts" (Chain1 79 B, Chain2 79 B, Cosmic `cc` 1327
B, Chain4 1151 B) end with `0x01` padding. A real message would have pad = 1 in
only 1 of 16 cases; four in a row give 1 in 65,536. The plaintexts are
high-entropy, structureless. The passphrase `a795de11…` that opens the Cosmic
was **constructed** by XOR of SHA-256 of tokens, and with a constructed password
the chance of landing a valid padding is 1/256 per attempt among thousands. The
section "GalloClaudio64 chain (Chains 1→4) — VERIFIED up to the final payload"
therefore describes noise.

### 2. The creator uses EVP_BytesToKey with SHA-256, not MD5

The authentic blobs of phases 2, 3 and 3.2 were re-opened locally: each one
deciphers **only** with `EVP_BytesToKey`-SHA256 (openssl ≥ 1.1.0) and never with
MD5. The community chain used MD5 — a second independent piece of evidence that
it is a mirage. Every future sweep must use SHA-256 as the default.

The `kdf_variants` family closed the KDF definitively with 1.21 million tests:
PBKDF2-HMAC-SHA256 (1,000 / 2,048 / 10,000 / 100,000 iterations), PBKDF2 with
SHA-1 and SHA-512, `EVP_BytesToKey` with
md5/sha1/sha224/sha384/sha512/ripemd160, raw `-K` key in nine IV variants, and
AES-128/192, all negative, with nine positive controls generated by real openssl
re-opening exactly at the expected derivation. The decisive argument is
structural: the three blobs carry the `Salted__` header followed by 8 bytes of
salt, and `openssl enc -K` **does not write that header**. Hence the creator
used `-pass`/`-k` with EVP-SHA256. **The unknown is the password, not the KDF.**

### 3. The "matrix of 102 ones" is a sampling artifact

The reading that the original image would have 102 black cells, with cell (7,6)
at spiral index 193 (prime), is wrong. Measuring the dark-pixel fraction per
cell in the image `_work/archive/follow_the_white_rabbit.png` (350×350, 25 px
cell), 189 of the 196 cells give exactly 0.00 or 1.00; the remaining seven, all
in the center, give intermediate values:

| cell | (6,6) | (6,7) | (7,6) | (7,7) | (7,8) | (7,9) | (8,6) |
|---|---|---|---|---|---|---|---|
| black fraction | 0.16 | 0.36 | 0.24 | 0.12 | 0.36 | 0.16 | 0.08 |

The center contains the **drawing of a white rabbit at 5 px resolution** (ears,
eye, body, tail) crossing the 25 px grid — the image title's "white rabbit". It
is not per-cell binary data. The real bit matrix is the README's, with **101
ones**. Discard all reasoning built on "102 ones", "spiral 193 is prime" and
"central tail 0100". The pictogram's bitmap (270 bits) was tested as
bits, bytes, decimal, SHA-256 and private key: negative.

**Scope correction on 16/09/2026:** the spiral indices `0..191` do have
**91 zeros and 101 ones**, the 24 bytes of `gsmg.io/theseedisplanted`.
The four central bits are zero; the complete matrix has **95 zeros**.
The difference between the old matrix and the current one lies only at
`[7,6]`, spiral index 193, outside that stretch. Therefore, it does not
invalidate the DBBI distribution over the 91 zero cells of the URL region.
The previous wording of this paragraph rejected that correct count as well.
[Matrix comparison and subsequent tests](../../_work/zero_cells_prime_sums_2026-09-16/REPORT.md).

### 4. The TAIL32 is real, was never opened, and is now exhausted over the known vocabulary

The AES block at the end of phase 3.2 (80 B of ciphertext) never entered
`oracles.aes_open`, which only had SMALL and COSMIC. The creator confirmed on
2023-06-10 that it is real and that it is not the SalPhaseIon hint. The
`tail32_history` family regenerated 466,310 base passwords — 308,031 from all
the historical scripts in `solver/` plus 158,279 from the phase-3.2 grammar — in
three forms each, against the TAIL32 with SHA-256 and MD5, plus 933 thousand
private-key checks. The valid paddings landed exactly at the 1/256 noise rate,
with no plaintext having 60% printable bytes. If the TAIL32 uses the
`sha256(concatenation)` grammar, its words are neither in the community's
vocabulary nor in the phase-3.2 tokens.

### 5. What the statistics of `faed` already exclude

`faed` (570 a–i symbols) behaves as an independent, identically distributed
source, with a biased unigram (g and i sum to 32%, the typical shape of
checkerboard escapes) but **without serial memory**. Two independent families
confirmed this, each with a positive control that recovers the planted signal:

- `checkerboard_keystream` built 18,426 re-keyed streams (41 keystreams ×
  rotations × sum/subtraction/Beaufort/autokey) and filtered by conditional
  entropy and index of coincidence against shuffles. The largest real deviation
  was 5.57 sigmas, within the null model's tail; the correct key on the control
  produces −31, and even a wrong rotation of the right key leaves −5.5. An
  additive layer keyed by three or more residues is refuted.
- `permutation_search` tested 3,381 structured permutations of `faed` and 2,900
  of `dbbi` (primes, colored indices, residues modulo k, 16 grids with 24
  readings each, halves, columnar transposition with 50 keys × widths 5 to 40,
  all with inverses). The largest deviation was 3.67 sigmas, equal to the
  expected maximum of 3,381 normal samples. The control recovers the exact
  inverse permutation of the phase-3.2.2 checkerboard. The hill-climb has no
  discriminative power: it gives 76.8 on `faed` and 75.3 on shuffled `faed`.

Corollary: direct **and permuted** checkerboard and VIC over `faed` are
excluded, with statistical power four times greater than the phase-3.2.2
control's. The Bifid-570's `BTCSEED` depends only on `faed[0:4]` and
`faed[285:289]` and must be treated as a probable coincidence, not as the
prize's branch.

### 6. Other families closed in these two rounds

`hashthetext`; `brainwallet` (3,246 phrases × 10 forms); the halves' arithmetic;
checkerboard with 60 phrase alphabets × 72 escapes; Bifid 5×5 with 120 alphabets
and all periods; Bifid 3×3 with 6 squares; Polybius 9×9/27/T9; the matrix as
keystream, transposition and password; 27 geometric sum lists of the `dbbi`;
z-method with zeroed primes; the blobs' structure; 99 keystreams × 7 modes;
765 geometric readings of the `faed` and 136 of the `dbbi`; Bifid seed
extraction; mining of the

Telegram; `dbbi` filling the spiral's zero cells; bits at prime positions and
the image's R/G/B/infrared/XOR channels; the hash of the blobs' own base64 text
and shell-input forms (including `sha256hex` + newline and UTF-16-LE); and the
phase-2 table in the phase-3 grammar (2,304 sequences × 5 forms, 80 keyed
alphabets, 1,920 keystreams).

About the table `# X 2 S H 4 Y 0 Q B 15 #`: S = 32 (klingon `cha' + vagh × jav`),
B = −16, H = −42 (the creator answered "42" on 2023-01-25). For Q the most
defensible readings are *phishing/phish* (swordfish without *sword*, the hacker
spelling `ph`, "extend" = `+ing`) and *Twofish* → 2 (the Blowfish extension);
82 would be the ASCII of `R`, matching "worst gear" = reverse. "The I and W are
below" remains without a firm reading.

### 7. Where the frontier stands now

Decode `dbbi` (91 symbols) or `faed` (570) into a password, and open SMALL (80
B), COSMIC (1328 B) or TAIL32 (80 B) with EVP-SHA256. No endgame blob has ever
been opened. The principled readings that survived everything above are in the
campaign briefing (`BRIEFING.md` in the session's scratchpad): bit selection by
index instead of permutation, the weak digraph index-of-coincidence residue,
additive keys of two or three residues, and the phase-2 table read as bytes,
keyboard or transposition program.

### 8. Second half of round 2 (resumed after a session limit) — 0 hits in 30 M more tests

| family | tests | what it closed |
|---|---:|---|
| `select_bits` | 3,011,429 | 32 bytes / 256 bits **selected** from `faed`/`dbbi` by indices (0/1-based primes, colored, blue/yellow, the README matrix's 0/1 cells, i mod k for k=2..19, g/i positions, first/last occurrence, the `dbbi`'s jumps, 32–256 windows at every offset) in base 9/10, decimal pairs/trios, nibbles, 1–4 bits per symbol, reverse, sha256 — none is the key nor opens a blob. There is no "natural" selection of exactly 256 bits. |
| `computed_lists` | 5,160,965 | `dbbi`/`faed` are **not** lists computed from the matrix (row/column pairs in 5 orders × 8 operations × 5 reductions), nor digits of constants (π, e, √2, φ, ln2, γ, Champernowne, with/without zeros), nor digits of hashes/pubkey/address, nor base58; as a number, `faed` has no structure (it is not a square, a power of 2, nor has a useful cofactor). |
| `residue_autocorr` | 1,095,534 | The digraph index-of-coincidence residue is a **baseline shift** of the unigram bias, not a key signature (family-wise p 0.44–0.71). An additive layer of **few residues** (25 named keys + 8,030 binary keys of period ≤ 12, ±k, 4 configurations) falls within the shuffled-`faed` null. Control: checkerboard + a binary key still gives H_cond z≈−6 with the wrong key; raw `faed` gives −0.45. |
| `phase2_table_bytes` | 798,572 | The `# X 2 S H 4 Y 0 Q B 15 #` table as bytes/nibbles/hex/decimal with X,Y swept over 0..99 and thematic ones, Q in 6 readings, as password/-K/IV/privkey; keyboard cipher in 3 layouts × 5 directions; an 8th part at the 6 inner joints of the phase-3 password (27,648 passwords); fill+kw alphabets and dot-style of the 39 phase-2 phrases; the table as the order of the 7 parts (5,040 permutations). |
| `yinyang_interleave` | 99,008 | The 9×9 joint distribution of (A[i], B[i]) and the other 4 pairings is **independent** (z between −0.75 and +0.66; a real keyed 9×9 square gives z=+131). `faed` is not the (row, column) of a 9×9 square nor a 2-digit code over 81 symbols. |
| `pop_culture_exact` | 102,104 | "Last words before the choice" extracted programmatically from the puzzle itself (README, ENDGAME, the creator's messages) and short names/titles of the Matrix/Alice/Mr. Robot universe, in 8 forms × 3 blobs + brainwallet. |
| `dutch_german_scorer` | 22,920 | Calibrated nl/de quadgram models: the **English** scorer already gives −5.45 on real Dutch against −6.66 on shuffled text, so the triages of rounds 1–2 were **not blind** to Dutch/German; checkerboard and substitution hill-climb over `dbbi`, REST563 and the odd channel with a parity-class-matched null: noise. |
| `bifid3x3_exhaustive` | 19,754,906 | **All** 60,480 classes of 3×3 squares (= the 362,880 by row/column conjugation, verified) × all periods × 2 modes, on `faed` and `dbbi` = 2.18 M outputs, each as raw password and sha256 on the 3 blobs, as privkey and via the z-method; label-invariant triage with its own null (the best real z −8.2 falls within the null −6.3..−8.0); planted text recovered 1st among 1.81 M. Tool gain: a padding test with a single AES-ECB on the last block, 30× faster. |
| `permutation_search` (2nd pass) | 469,073 | Two-sided routes, double columnar and halves with different routes; the control recovers the true permutation 1st among 26,680. |

Inline tests of this session, also negative: inserting zeros at the prime
positions followed by the z-method (1,836); `faed`/`dbbi` with a wildcard at
each letter within the first 100 thousand digits of 13 constants; each symbol as
a delimiter with lengths and octal fields scored against a null (360 readings);
"follow the white rabbit" and 51 neighboring phrases as password in 5 forms
(896).

Two new statistical facts to orient the next step:

- The `faed` unigram (a54 b49 c52 d49 e69 f57 **g107** h58 i75) is incompatible
  with uniform base 9 (χ²=43.7, df 8) and with a 16→9 hexadecimal map (χ²≈41),
  but **compatible with uniform decimal digits in which `g` represents two
  digits** (χ²=11.5, p≈0.17). The `g` count of 107 is the only prime among the
  nine symbols and stands 5.7 sigmas above the expected.
- The halves differ in composition (χ²=17.4, p≈0.02 at the a priori cut at 285),
  but the best free cut falls at 220 and does not survive the search correction
  (p≈0.06). The non-stationarity is weak.

The operational verdict of the two rounds: `faed` is not the output of any
classical text cipher (fractionation, keyed substitution, transposition,
checkerboard, Bifid, additive of few or many residues), nor a selection or
positional reading of a key, nor a computed list. What survives is an object
**serially i.i.d. with a unigram bias** whose function in the puzzle has not yet
been identified.

### 9. The round-2 critic's synthesis and the round-3 leads

Balance: 16 families, 36.1 M tests in this round, ~50 M accumulated, **0 hits**.
The valid-padding floor measured independently by three large families: 0.00387
to 0.00388 against 1/256 = 0.00391. No AES plaintext exceeded 53% printable
bytes; no decoded text exceeded −5.2 on quadgrams (real English ≈ −3; the
planted control scored −3.9).

**Positive documentary result:** the phase-2 table
`# X 2 S H 4 Y 0 Q B 15 #` is resolved without residue (Q=82 by Mr. Robot's
Qwerty fish, B=25 by the i5, H=42, S=32, X=E, Y=N; the reversed string gives
51°52'28.0"N 4°24'23.2"E, the SafeNet zone in Rotterdam). The work is the
Telegram group's (2020–2023) and had never entered the README; it is now in the
phase-2 section. Corollary: **B=−16, used in all previous work, is wrong.** The
table exists to confirm "Safenet" in the phase-3 password and does not feed the
endgame.

**The model that survives everything:** `faed` is high-entropy material, not a
message. Signature: MI at lag 285 ≈ 0, conditional entropy at the null, no joint
dependence across two halves, n-gram autocorrelation at the null. This is (i)
hash expansion / key material, or (ii) the ciphertext of a stream cipher with a
**high-entropy aperiodic running key**, the only additive layer the power
diagnosis does not exclude (binary key: 0% of the 685 planted samples come out
as flat as `faed`; ternary: 2.9%). The only structural trace is the unigram
compatible with uniform decimal digits in which `g` is 0 or 7, and `faed` has no
`o` (the page's zero): the only thread linking the statistics to the hint "some
characters need to be zeroed out".

**Second human look recommended by the critic:**

- `faed[438:446]` = `bbeibbei` and `faed[453:461]` = `ieeeieee`: two tandem
  repeats of 4 symbols 15 positions apart. Expected 0.12 over the whole `faed`;
  observing 2 gives p≈0.006, but 1,250 statistics were swept, so it is not
  significant jointly. It is the `faed`'s only local structure.
- `aedgg` appears 3 times (indices 1, 36, 215) and `faed` starts with
  `f`+`aedgg`; a 5-gram with 3 occurrences has probability ≈3%. The start of the
  `faed` is the region with the most coincidences.
- No principled selection of `faed` has 32/64/128/256 bits (primes=104, the
  matrix's ones=101, g/i escapes=182, complement=388, the `dbbi`'s jumps=91).
  This reinforces "`faed` → text password" and weakens "`faed` → raw key".

**Round-3 leads (ordered by the critic), with the state at the end of this
session:**

1. R1: `lastwordsbeforearchichoice` with the real lines of the Architect scene.
   Agents were blocked twice by a content filter. Tested inline in this session
   with short phrases (see the addendum below).
2. R2: TAIL32 × phase-3 password components × chess tokens of the phrase
   "fubcd-king & oracle-queen … as wide as the first one seen". Tested inline
   (addendum below).
3. R3: "our first hint is your last command" = the literal `openssl` command
   line. Tested inline (addendum below).
4. R4: a non-identity symbol→value map (CANON, frequency, the 3.2 alphabet,
   reverse) before any materialization. Running by agent (round 3).
5. R5: `g` as selective zero, with color/matrix/ordinal selectors, followed by
   the z-method. Tested inline (addendum below).
6. R6: an aperiodic running key with a conditional-entropy gate. Running by
   agent (round 3).

**What the critic recommends to a human:** the frontier has shifted from "which
cipher?" to "which input is missing?". After ~50 M tests with matched nulls and
positive controls recovered first, every reading of `faed`/`dbbi` as a message
is refuted with measured power, and the community's password vocabulary (>1.3 M
forms) is burned against the three blobs. Actions beyond an agent's reach: ask
the creator whether the TAIL32 opens with phase-3 or SalPhaseIon material; sweep
the whitespace variants of the "Raising the stakes…" paragraph in the live
Wayback snapshot; and examine the physical book *Cosmic Duality* (Time-Life),
p. 39, "Le Miroir de la Vie et de la Mort", since `yinyang` is the only one of
the roadmap's four steps without a decoded referent.

**Calibrations that become rules:** any z between 5 and 8 in a large funnel is
noise (the empirical null reaches 5.5 with 25–60 thousand permutations and −8.0
with 2 M Bifid candidates); nulls must preserve structure (position classes in
the Bifid, marginals in the symbol-pair, parity in the hill-climb); and the
padding test with a single AES-ECB on the last block is 30× faster than
deciphering the whole blob.

**Addendum — R1, R2, R3 and R5 executed inline in this session (0 hits):**

| reading | tests | coverage |
|---|---:|---|
| R1 final lines of the Architect scene | 62,760 AES + 20 k privkeys | 96 short phrases (the Architect's and Neo's last lines, the two doors, "the problem is choice", hope, "we won't") × 11 spellings × 4 forms, plus the `giveit` prefix, the page tokens' suffixes and the roadmap composition `yellowblueprimes`+`matrixsumlist`+phrase+`yinyang` |
| R3 the `openssl` command line | 43,656 AES + 14 k privkeys | 3,638 line variants (`enc -aes-256-cbc`, `-d -a`, `-in` with 11 names, `-pass pass:`/`-k` with the sha256s of phases 2, 3, 3.2 and the URL), raw, space-free and alphanumeric-only, × 4 forms |
| R2 TAIL32 × phase 3 × chess × 3.2 | 569,370 AES + 190 k privkeys | 126 tokens (the 7 parts of the phase-3 password with the genesis hex and the two FENs, board pieces and squares, `fubcd`/`king`/`oracle`/`queen`/`thingky`/`mvps`/`sadboard`/`aswideasthefirstoneseen`, the 3.2 tokens) in 1, 2 and 3 parts, with 4 parts on the core of 12, with and without the `.` separator |
| R5 `g` as selective zero | 704 z-methods + 8.4 k AES | 88 selectors (0/1-based primes, prime ordinal, blue/yellow/colored, the README matrix's 0/1 cells in spiral and row-major, parity, residues mod 2..9, first/last k, halves, all/none) × 2 polarities × faed/halves/reverse; best printable 0.49 |

Valid padding in the AES sweeps: 2,486 in 624,408 and 2,277 in 569,370, both ≈
1/251 = noise. With this, of the critic's six readings only R4 (the
symbol→value map) and R6 (the aperiodic running key) remain, both running by
agents at the end of this session.

**Addendum — R4 and R6 executed by agents (round 3, 0 hits):**

- R4 `symbol_map_variants` (1,647,689 tests): 14 symbol→value maps (CANON, the
  `faed`'s 1st occurrence, increasing/decreasing frequency, the 3.2 keyed
  alphabet, reverse, each in 1..9 and 0..8, plus global `g`=0 and `g`=7) × 9
  sources × 57 selections × 26 materializations, with windows of
  32/64/77/78/80/81 symbols at every offset: 890 k privkey checks and 757 k
  padding checks, all at the 1/256 floor. Three planted controls recovered. If
  `faed`/`dbbi` encode the key, it is not by a fixed global symbol→digit map.
- R6 `running_key_gate` (18,972 real streams): 51 running keys ≥ 570 digits
  derived from the corpus (the Architect, the phase-2/3/3.2 plaintexts, the
  repeated `dbbi`, sha256 of the tokens, the URL, π/e/√2, the matrix, the page's
  binaries, `faed` as autokey) × 4 configurations × 31 alignments × 3 modes,
  with a conditional-entropy gate |z| ≥ 10. The control (checkerboard + π)
  passes at rank 1 with z=−30.5 and 0 false positives in the blind sweep; real
  `faed` only approves the self-symmetric artifact of lag 285 and, outside it,
  sits at 7.7 = the null's tail (5.7–5.9). The last open additive layer is
  refuted for corpus-anchored keys; only external running keys remain.

Accumulated total of the 2026-09-02 campaign: **~54 M hard-oracle tests, 0
hits.**

**Addendum — EXTERNAL running key: the text of the *Cosmic Duality* book
(inline, 6.4 M streams, 0):** the book's complete OCR
(`_work/cosmic_duality.txt`, 265 thousand letters) as a running key in a1z26 and
a0z25, all 265,156 alignments × 4 configurations × 3 modes, with a vectorized
conditional-entropy pre-filter and the full gate on the 150 smallest of each
combination; the same pipeline over a shuffled `faed` as null. Control: the
3.2.2 checkerboard + the book key at offset 12345 gives z=−24.9 on the right key
and −1.4 shifted by 1. Result: a single real stream passed the 30-shuffle gate
(z=−10.5, offset 252770, `m10i0`/Beaufort), but with 3,000 shuffles the z
stabilizes at **−5.4**, the matched null reaches −7.8, the book passage at that
offset is the index, and the decodes (checkerboard −6.5, Bifid −7.2, z-method
38% printable) are noise. Lesson: a gate z with 30 shuffles inflates extremes;
always confirm with ≥1,000. With this, of the critic's six readings, **all six
are closed**; the "Cosmic Duality book" lead

as a running key is negative for the OCR text (only the p. 39 engraving remains,
as an image).

**Addendum — the "Raising the stakes…" paragraph in variants (inline, 6,360
oracles, 0):** 16 slices of the paragraph (the whole, each sentence, each
comma-separated segment, "fubcd-king", "oracle-queen", "the first one seen"…) ×
31 whitespace/HTML-entity/line-break/punctuation/case/ tag variants × 6 forms
(raw, sha256hex, SHA256HEX, sha256², raw digest, UTF-16-LE), plus concatenations
with the 3.2 grammar and the endgame tokens. Valid paddings 19 in ~4,800 = noise.

## Session 2026-09-04 — the `matrixsumlist` ASCII mask × prime positions

A new reading derived directly from the primary artifacts, without community
vocabulary: the a/b layer that decodes `matrixsumlist` has **104 bits**, exactly
the number of prime indices below `len(faed)=570`. The p.39 engraving of *Cosmic
Duality* was extracted directly from the PDF (physical page 43): the vertical
life/death division motivated treating a/b as polarity and testing direct/mirrored
order. Hypothesis: align the 104 bits, one by one, to the 104 prime positions of
`faed`, in bases 0 and 1, and zero the "dead" polarity indicated by a or b.

`solver/prime_ascii_mask_attack.py` covered base 0/1 × direct/mirrored mask ×
both polarities, materializing the full zeroed stream, only the zeroed primes,
live primes, dead primes and the stream without the dead ones; each in digits,
the `o=0,a=1…i=9` alphabet, uppercase, z-method and reverse. The 256 unique
outputs were verified as sha256→privkey and as hex password on the three blobs
via EVP-SHA256 (**768 AES tests**). Positive control: the same code opened phase
2 with `sha256(causality)` and recovered a 98.1% printable plaintext.

Result: **0 hard hits, 0 semantic texts**. A single valid padding appeared on
COSMIC (38.9% printable), below what is expected by chance and clearly noise.
The structural coincidence 104 bits ↔ 104 primes is real and is recorded, but
the literal interpretation "a mask that zeroes prime positions" is closed in
those polarities and orders. Full report:
`_work/new_approach_page39/prime_ascii_mask_attack.json`.

### Addendum — the 104 bits as route/permutation

The next alternative preserved all characters: the ASCII bits of `matrixsumlist`
came to order the 104 characters extracted from the prime positions of `faed`.
Covered were stable partition 0→1/1→0, inverted groups, interleaving, deque
routing and local sorting of the 13 bytes × 8 bits in row/column reading. Each
route was run in both directions, with four justified bitstream orientations
(direct, mirror, inverted bytes and inverted bits within each byte), 0/1-based
prime positions and two outputs: the isolated prime stream or reinserted into
`faed`.

After deduplication, `solver/prime_ascii_permutation_attack.py` produced **96
routes**, 384 streams and 7,440 materializations (symbols, case, digits,
z-method, reverse and canonical Bifid at anchored periods). All were verified by
SHA256→public key — including the negated secp256k1 point — and by
sha256hex→AES on the three blobs: **22,320 AES tests, 0 hard hits and 0 Bifid
candidates at the semantic threshold**. The 82 valid paddings match chance
(87.19 expected); the best random plaintext had only 51% printable bytes.
Controls: the 96 route/inverse pairs round-tripped, both conventions have 104
primes and the pipeline opened phase 2 with `sha256(causality)`.

Conclusion: the "one bit per prime position" reading remains a strong structural
coincidence, but the natural families in which the bit **zeroes** or **orders**
the character are closed. Report:
`_work/new_approach_page39/prime_ascii_permutation_attack.json`.

## Session 2026-09-04 — the p.39 forensics and `lastwordsbeforearchichoice`

The *Cosmic Duality* p.39 engraving (physical page 43 of the PDF) was
re-extracted instead of relying on the partial OCR. The page is an MRC
composition with a 963×1214 RGB JPEG, a 2889×3641 RGB JPEG layer and a
same-resolution JBIG2 mask. `qpdf --check` found no structural damage; the JPEGs
have no EXIF nor unused DQT tables, and after the last `%%EOF` there is only
CRLF. Thus, no simple hidden payload appeared in metadata, JPEG quantization,
post-EOF overlay or a separate PDF layer. The combined 300 DPI render is at
`_work/new_approach_skills/page43_render_300dpi.png`.

The render made the complete verse of **Le Miroir de la Vie et de la Mort**
legible. The verbatim transcription used in the attack is in
`_work/miroir_verse.txt`; it even preserves `n'auons` and `Quen`. The
already-decoded clue `lastwordsbeforearchichoice` yields the objective selection:

`visage sage perir asseurée durée mourir`

The first terms (`Mondains Scachez Puis Nous Tout Quen`), the acrostic `MSPNTQ`,
the telestich `VSPADM`, the extremes of each line and the full text were also
tested. The mirror geometry limited the routes to direct, reverse, outside→in
and inside→out, plus the 0/1-based prime subsets. For each reading,
`solver/miroir_verbatim_attack.py` covers separators, case, accent/punctuation
stripping, textual reverse and the XOR of the individual SHA-256s — the latter
reuses the operator already demonstrated by `intertwined` in an earlier phase.

After deduplication there were 583 textual candidates, 20 XOR keys and 603
unique final keys. The three blobs were tested with raw password, hex SHA-256
and raw digest, in both EVP-MD5 and EVP-SHA256: **10,494 AES attempts**. Each
final key also went through **3,618 decryptions** of the 35 blocks (ECB and CBC
with five anchored IVs) and a sweep of every 32-byte window against the target
secp256k1 public key and its negated point. Positive controls opened phase 2
with `sha256(causality)` and reproduced the known SHA-256 of the COSMIC
plaintext.

Result: **0 hard hits**. There were 49 valid paddings against ~41 expected by
chance; none was semantic and the best had only 48.1% printable bytes.
Therefore, the literal reading of the poem's last words — including its natural
mirror and XOR combinations — is closed. The full report is in
`_work/new_approach_skills/miroir_verbatim_attack.json`.

## Session 2026-09-04 — the last Claude commit × the `g=0/7` ambiguity

Provenance was audited before the new attack. Claude's last commit is `6315bca`
(`raising_variants`, 6,360 oracles, negative); it is on `master`. There is no
other local branch, stash or worktree. The session's original snapshot and
memory were recovered in
`solver/experiments/claude_endgame_2026_09_02/`. The complete phase-3.2.2
plaintext was already in the `tail32_history.py` grammar, so there was no simple
omission of "answer too".

The usable new fact from the memory was statistical: `faed` has 107 occurrences
of `g` and its unigram is compatible with uniform decimal digits if `g`
represents **0 or 7**. This was crossed with the 104 a/b bits that literally
decode `matrixsumlist`. The tested hypothesis was: the bits choose 0/7 at the
occurrences of `g`; the three surplus `g`s are the removed "extra" ones or
receive all 8 possible binary combinations.

`solver/g_ambiguity_matrixsum_attack.py` covered 8 natural routes (linear and
the 15×38/38×15 grids, columns and boustrophedon), 4 mask orientations, 2
polarities, mask aligned to the start/end, the 8 3-bit endings and discarding
the 3 leading/trailing symbols. There were **1,152 assignments**, 29,592 unique
materials, **532,656 AES tests** (raw password, hex SHA-256 and raw digest;
EVP-MD5/SHA256; SMALL/COSMIC/TAIL32) and **1,317,336 secp256k1 windows** against
the target and its negated point. The control opened phase 2 with
`sha256(causality)` and 98.1% printable bytes.

Result: **0 hard hits**. The 2,084 valid paddings match almost exactly the
2,080.69 expected by chance. The best decimal→hex output had 53.3% printable
bytes and score −7.90 (real text ≈ −3), so it is also noise. The reading in
which the `matrixsumlist` ASCII mask directly resolves the `g`s' 0/7 ambiguity
is closed. Report:
`_work/new_approach_claude/g_ambiguity_matrixsum_attack.json`.

## Session 2026-09-04 (b) — the post-export Telegram Desktop sweep and the community's "YOUWON"

> **Context caveat, 11/09/2026:** "Pfff. Coincidence." (#70307) has no
> `reply_to_message_id`. The conversation immediately before it deals with the
> numerology derived by Diego Schmidt (#70303, including 13224), not with an
> isolated question about the original YOUWON. Do not treat it as a formal
> refutation of that fragment by the creator; preserve the negative tests below
> separately.

The `result.json` export ends on 2026-07-08. The group was read directly in
Telegram Desktop (filter "From: Jrk Bgrt"); the creator returned on **12/07,
16/07 and 01/09/2026**. Transcription of the relevant lines in
`_work/tg2026_scan_attack.jsonl` (the `creator_msgs` field). What changes the
map:

- **"My close friends have the best chance of solving it (a few tried). But they
  don't have the skills some of you do." → "NOTE: that is a hint."** (12/07).
  Direct reading: the final step requires something the close friends know and
  the community does not — personal knowledge, not cryptanalysis. It matches
  "THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF" (3.2.2) and the creator
  calling his partner "the better half" (2025, 2026): *half & better half* = the
  creator and the partner.
- **"Couple hours, and no."** (01/09) in answer to "how long did it take to
  create the puzzle / were you alone?". The endgame mechanics was assembled in a
  few hours, with online tools (like phases 1–3.2: sha256, openssl, dcode,
  CyberChef). This disfavors any elaborate decoding family and favors:
  digit→letter substitution (like `shabef` and the z-segments), sha256 of words.
- "salphaseion is 100% solveable?" → **"Yes"**; "it's all still solvable"
  (12/07). "I have a hidden laptop which I haven't touched in years. On that
  thing... is the actual answer." "The '5' btc was never the actual prize. That
  was only a tiny fraction." "Some already found it. And understood not to risk
  it..." — the real prize is not (only) the 1GSMG address; it is not actionable.
- Asked whether `dbbi`/`faed` should be decoded like the other segments or are
  only an "ingredient": he answered with the zipper-mouth emoji (01/09). No
  information.
- 16/07 is conversation about BIP360/drugs ("Lately, I'm working with many
  NOTES", "You have to be in your prime for that", "Meta hunting. Like it.") —
  no content.

**Evaluated community finding — "YOU WON" (Vasilis Dragon, 12–13/07).** `M91` =
the 3.2.2 plaintext (`INCASEYOUMANAGE…FUNDSTOLIVE`) has **exactly 91 letters =
len(dbbi)** (noted since 2023). `(dbbi[a=0..i=8] − M91) mod 26` =
`VOZIJBDTIQBRGVEOMZNBC**YOUWON**XCPKWGBNAXDGJGDUNNVMPABTAFPAAXMJYLZBUWERDNXYDESKUOBXCAMVDJLQTSGA`
(index 21). Reproduced in `solver/tg2026_youwon_m91.py`. Label-free null
(`solver/tg2026_youwon_null.py`): the best quadgram score over the 8 natural
variants (±key, ±M, a=0/1) = **−5.63**; 3,000 shuffles of `dbbi` → null maximum
−7.00 (p < 3.3·10⁻⁴); 3,000 of `M91` → likewise. But the statistic is dominated
by the 6 letters: P(some BIP39 word ≥6 letters in some of the 8 variants) =
0.001 by chance, and scaling to the ~20 thousand 6-letter words/phrases a human
would accept, **p ≈ 3%**. The remaining 85 characters are noise (−7.7 to −8.1 in
the other variants); `dbbi` has 9 symbols, so `dbbi = (P + M91) mod 26` cannot
be the cipher of an arbitrary P; and the creator answered **"Pfff.
Coincidence."** (01/09). The chain's next steps ("borrow rail" → DEL, `KMODEST`
→ "BE MODEST", sha256(YOUWONBEMODEST)) are numerology. Closed as password: 72
forms × 3 blobs = 216 AES (3 paddings = chance) + sha256(phrase)→privkey: **0**.
Diego Schmidt's derivatives (31/08: "Yellow BLUE primes = DEL FE",
`enter`→13224→EO 13224) come from the same chain.

**Three cheap readings of the new material (all negative):**

- `firsthint_hash` (27): "our first hint" = the creator's first literal hint on
  Telegram (2019-04-20), the hash `5ac407…` =
  sha256(`theflowerblossomsthroughwhatseemstobeaconcretesurface`);
  raw/upper/sha256/digest/+\n on the 3 blobs: 0 paddings.
- `matrix_zeros_fill` (1,024): "zeroed out" as *the matrix's 1s become 0 and the
  91 zeros of the 192 bits receive dbbi* (4 orders × 2 matrices × 192/196 ×
  polarity × a=0/1 × fill × alignment × reverse) → z-method + password: best 54%
  printable, 0 hits.
- `base9_int` (168): dbbi/faed/halves/concatenations as an integer in base
  9/10/16/26 → bytes, privkey at every window and raw/hex password: 0 hits (the
  base-16's 0.83 is a nibble 1–9 tautology).

**Remaining leads (non-computational):** (1) the "close friends" hint points to
the creator's personal knowledge — the only public vocabulary is the Telegram one
itself (Jacque Fresco/Venus Project, Mr. Robot, Cyberpunk 2077, GSMG = "Globally
supporting my generation", "the better half", Ibiza/Rotterdam, Blueprint/NAD,
Neo's passport), already mined in `brainwallet`/`pop_culture` without hits; the
real identity of the creator or the partner must **not** be pursued. (2) "Couple
hours" imposes a complexity ceiling: any new hypothesis must be executable in
minutes with CyberChef/ dcode/openssl.

### Addendum — the "23 / 16 / 7 / &8 / Hb_m!%D" chain (Codex session, 2026-09-04)

Origin: it is not from Telegram, it is from a Codex Desktop session. Chain:
`dbbi` at the prime positions (base 1) filtered by the URL's LSBs → integer in
base 9 → `17 6c386f4f4b` (1st byte 23); `faed` at the prime positions filtered
by the `matrixsumlist` bits → base 9 → `10 eb5a8d…842c` (1st byte 16); 5 + 18 =
23 bytes; `l8oOK` read as "look 8"; `byte & 8` separates 16 + 7 bytes; removing
bit 3 from the 7 gives `Hb_m!%D`. Reproduced bit for bit in
`solver/tg2026_codex_hbm_null.py`.

A null built over the **Codex's own variant space** (24 dbbi streams × 80 faed
ones): 4 pairs have 1st bytes in {7,16,23}; 394 pairs have 23 bytes; 94 admit
some bit that cuts 16/7; **15 of those produce 7 all-printable bytes** after
removing the bit — `Hb_m!%D` is one of ≥15 equivalent artifacts. P(7 values of 7
bits all printable) = 12%. Each link has a p of tens of percent; the product is
what one expects from a search over ~2 thousand pairs with rules chosen a
posteriori.

Oracles: `Hb_m!%D` + 13 derivatives × 3 blobs (EVP-SHA256 and MD5) = 42 AES, 0
paddings; privkey 0. Codex itself reported BIP38 (plain and EC-multiply) on the
35 blocks and the 16-byte block as OpenSSL: 0. The 35 blocks are the mirage
chain (pad 0x01, EVP-MD5) — see "The real frontier". **Closed.** Operational
warning: Codex and Claude controlling the same desktop at the same time fight
over the Telegram window; run one at a time.

## Session 2026-09-05 — the 2026-03-03 "Bingo" = *Looking Forward* (Fresco & Keyes, 1969)

**Re-reading of the primary hint.** The exact Telegram sequence on 2026-03-03
is: Denis Golovkin asks *"Wasn't 'it's in front of your eyes but you're not
seeing it' a recommendation to read **Looking Forward** btw.?"* (22:22) →
creator: *"Looks at gnomad 👀"* (22:27) → gnomad: *"Looks at DG's comment 'its in
front of your eyes but you're not seeing it'"* (22:27) → creator: **"Bingo"**
(22:29). Three minutes earlier he had said *"Jacque was quite an inspiring
lad"*. That is, the "Bingo" endorses DG's comment, and DG's comment **is** the
book suggestion. No group member ever took this forward (48 mentions of
Fresco/Venus Project in the export, zero tests of the book), and "running key
EXTERNAL to the corpus" was the only principled family that had survived rounds
1–3. Text obtained from the University of Edinburgh's public PDF (121 pages,
294,341 letters, `_work/looking_forward.txt`).

**The book's three natural readings, all with a matched null, all negative:**

1. `looking_forward_password` (`solver/lf_password_attack.py`) — the proven
   phase-1 grammar is a **verbatim** phrase of a work (a *The Warning* lyric),
   lowercase and without spaces → sha256. All 3,298 sentences, all n-grams of 2
   to 12 words and the chapter titles were swept: **641,668 candidates × 3 forms
   × 3 blobs = 5,775,012 AES tests** (the fast oracle of 1 AES-ECB on the last
   block; the positive control opened phase 2 with `sha256(causality)`, 98.1%
   printable). Valid paddings **22,710 against 22,559 expected** by chance
   (ratio 1.007) and **0 hard hits**.
2. `looking_forward_runningkey` (`solver/lf_runningkey_attack.py`) — the book as
   a running key over `faed`, reusing the calibrated round-3 gate: 2 maps × 4
   configs × 3 modes × 293,772 alignments = **7,050,528 streams**. Best
   conditional-entropy z **−9.35** against **−8.03** for the matched null
   (shuffled `faed`) and −30.5 for the control with the right key. None passed
   the |z| ≥ 10 gate.
3. `looking_forward_bookcipher` (`solver/lf_bookcipher_attack.py`) — the new
   reading: `faed` is 570 digits 1..9 and behaves as i.i.d., which is what one
   expects from a stream of **indices**; 570 = 3×190 = 2×285. Groups of 2 and 3
   digits, decimal and base 9, base 0/1, direct and reverse, over
   words/lines/sentences/letters, initials and whole words = 168 readings. Best
   quadgram −4.25, but the matched null (200 shuffles of the `faed`, same
   pipeline) gives mean −4.26 and maximum −4.15: **z = +0.26, p = 0.375**. The
   "readable" text is an artifact of concatenating whole sentences of an English
   book, independent of the indices. 480 AES on the top 40: 0.

**Conclusion.** The creator's best available objective hint is tested and closed
in the three forms in which a book can serve this puzzle. The book also has no
vocabulary overlap: zero occurrences of *yang*, *salvation*, *matrix*, *rabbit*,
*architect*; *cosmic* appears 1 time. If *Looking Forward* really is the answer
to "in front of your eyes", the missing link is not the book's text, but
something specific inside it (a Fresco illustration, a page named by a hint)
that no public source identifies.

### Addendum — the *Looking Forward* illustrations and "lookingforward" as a word

The PDF (Edinburgh) contains **16 unique images**, all referenced as a shared
resource by all 121 pages; it is recomposed text, without printed page numbering
(0 numbers detected), so the test "puzzle number = book page" (101, 163, 193,
42, 140…) is not possible with this source. Contact sheet and the two relevant
engravings in `_work/looking_forward_img/`. Reading with puzzle eyes: **u04** is
a projection dome with a grid of light/dark squares and two people looking up —
thematically "the matrix in front of your eyes", but it is a 1969 drawing in a
455×292 px scan, with no extractable regular grid; **u11** is a vehicle with the
number **243** (243 = 3⁵; 285 − 243 = 42 is numerology); **u15** is three gears
"VALUES / METHOD OF THINKING / TECHNOLOGY". None contains puzzle data, and
steganography in this PDF would be the scanner's, not the creator's — it was not
run.

"lookingforward" as a **word** (the "Bingo" may endorse only Denis Golovkin's
pun, "to see what's in front of your eyes you need to be looking forward"):
1,064 texts = permutations of 1–3 roadmap/page/book tokens containing
`lookingforward`, in 3 cases and 3 separators × 4 forms (raw, sha256hex,
SHA256HEX, digest) × 3 blobs × 2 KDFs = 25,536 AES; paddings 105 against 100
expected; privkey by sha256(phrase): 0. **Negative.**

Puzzle numbers as **pages** of the real 1969 scan (archive.org,
`page_numbers.json` + `djvu.xml`, 92 of ~165 pages mapped;
`_work/looking_forward_pages_1969.json`): pages 7, 9, 14, 15, 16, 23, 24, 39,
42, 163 (101, 140, 193, 243, 285 outside the mapping or the book) × {whole page,
1st/last sentence, 1st/last word, first/last 5, 1st+last} × 4 forms × 3 blobs ×
2 KDFs = 1,920 AES, paddings 8 = expected, privkey 0. **Negative.** With this
the book is closed in all public readings: text (password, running key, book
cipher), engravings, the title word and pages.

## Session 2026-09-05 (b) — the roadmap `yellowblueprimes → matrixsumlist` and literal readings of the blob line

**`roadmap_yb_matrixsum`** (`solver/roadmap_yb_matrixsum_attack.py`). The
creator's roadmap is sequential and the first two steps have an exact numeric
fit: the 24 colored cells (spiral indices 7,15,…,191) are exactly 24 = the
number of primes < 91 = `len(dbbi)`, and the spiral order
`BBBBYBBBYYBBBBYBBYYBYYBY` marks each prime as blue (15) or yellow (9) — with 15
being the width of the `faed` 15×38 grid and 9 the alphabet size.

First a sharp test: would `dbbi` at the 9 yellow prime positions be a
**permutation of a–i**? Base 0 gives `ebedggdfb` (5 distinct symbols), base 1
gives `bhgfceeba` (7 distinct) — **no**. The chance would be 0.00022, so the
negative is informative: the color→substitution layer does not exist in that
form (it adds to what was already known, that blue/yellow do not give a
single-column permutation).

Then the full pipeline: blue/yellow/all as a **columnar transposition key**
(stable order, repeated letters allowed) over `faed` 15×38 and 38×15, direct and
inverse, row and column reading, base 0/1, direct and reverse; on each output
the step-2 `matrixsumlist` as the sum of the row/column lists mod 9, step 101
and mod-101 selection. That is 112 candidates. **Matched null: 300 random
reassignments of 15 blues among the 24 primes, same pipeline** — mean −5.740, sd
0.102, max −5.415; real −5.80 → **z = −0.59, p = 0.693**. Oracles: 1,776 AES
(fast-padding, the control opens phase 2), 3 paddings against 6.9 expected,
privkey 0. **Closed.**

**`first_hint_literal`** (inline). The line
`shabef our first hint is your last command` read literally: "our first hint" =
the puzzle's first hint (the matrix → `gsmg.io/theseedisplanted`, and the prize
address/HASHTHETEXT) and "your last command" = the last `openssl` you ran (the
phase-3.2 password `250f37…`/`jacquefresco…`, and those of phases 2 and 3). 255
texts = the two lists isolated, all pairs concatenated in both orders and each
with its own line and with `ans too` → 1,501 forms (raw, uppercase, sha256hex,
SHA256HEX, raw digest, sha256²) × 3 blobs × EVP-SHA256 and MD5 = **9,006 AES**;
paddings 32 against 35.2 expected; privkey 0. **Negative.**

## Session 2026-09-05 (c) — RESOLVED: the Wayback verification that was open

Round 3 closed `raising_variants` with the caveat *"without the live Wayback
snapshot, which only a human can check"*. That pending item is now **resolved by
program**, in two parts.

**(1) The endgame page, five snapshots, byte by byte.** The CDX API gives 5
captures of `gsmg.io/89727c…` with distinct digests: 2023-06-01, 2023-11-27,
2024-11-23, 2025-10-31 and 2026-04-05 (4,556, 4,556, 4,588, 5,092 and 5,092
bytes after decompressing the gzip). Differences:

- **2023-06 → 2023-11: `<h1> SalPhaseIon </H1>` became `<H1> SalPhaseIon
  </H1>`.** The creator **edited the page** in that window, normalizing the
  opening tag to match the closing one. It corrects the map: the "unique
  `<h1>…</H1>` asymmetry" recorded in round 1 existed only until 2023 and was
  removed by him; `<h1> Cosmic Duality </h1>` remains all lowercase. It is a
  cleanup, not a hint, but it is the creator's only documented touch on the
  HTML.
- 2023-11 → 2024-11: only indentation (the server's minification switching
  on/off).
- 2024 → 2025 → 2026: insertion and version bump of the Cloudflare beacon.

**Identical content in all five.** Verified against the repository: `dbbi` and
`faed` present and byte-for-byte equal, the SMALL blob present, the
`matrixsumlist` and `enter` binaries present, `shabef` present. Outside the two
`<textarea>`s the page has **only** the doctype, a head with
`<title>GSMG Puzzle</title>`, four metas, a `<style>` of
`font-family: arial`, the two `<h1>`s and `</body>`. No HTML comments, no extra
attributes, no third field. **The README is faithful; the page hides nothing.**
Copy at `_work/salphaseion_wayback_20241123.html`.

**(2) The exact plaintexts, instead of guessed whitespace.** The "Raising the
stakes" paragraph and the TAIL32 blob do not live on a page: they are the
deciphered text of phase 3.2. Deciphering on the spot (phase 2 =

648 B, sha256 `e2f9dd65…`; phase 3.2 = 2,422 B, sha256 `b82afeb8…`, saved to
`_work/phase32_plaintext.bin`) one obtains the **true CRLFs**. The blocks are
separated by `\r\n\r\n` and the plaintext ends at the blob, with no final newline.
`solver/exact_plaintext_tail32_attack.py`
uses this material verbatim — the whole text, each block, each line, each ASCII
run ≥25, cumulative prefixes and suffixes and the chaining between phases — in
173 forms × 3 blobs × 2 KDFs = **1,038 AES**; paddings 2 against 4.1 expected,
privkey 0. **Negative**, but now without the whitespace caveat.

**Interpretive note.** "on a sad board but as wide as the first one seen" was
tested as a grid parameter: no relevant length (149 digits, the M91's 91, the
CT's 80, the faed's 570) is divisible by 14. The phrase is already consumed by
the known checkerboard, which decodes the 149 digits into the 91-letter text. No
parameter is left in it.

## Session 2026-09-05 (d) — complete domain sweep on the Wayback: no unpublished page

A CDX API sweep with `matchType=domain` over `gsmg.io` (618 captures, 489 with
status 200; raw list in `_work/wayback_gsmg_domain_cdx.txt`). Goal: find out
whether there is any puzzle page that never entered the README.

**Result: there is none.** The only puzzle pages are the five already documented
(`/puzzle`, `/theseedisplanted`, `/phase1verification`,
`/choiceisanillusion…iwroteitmyself`, `/89727c…`).

What looked promising and was verified one by one:

- **`alpha.gsmg.io/89727c…`** (2026-05-18, 4,843 B) — it is a **live mirror** of
  the endgame page. Downloaded and compared: **identical** to `gsmg.io` byte for
  byte, except for the Cloudflare beacon's `<script>`. Useful fact: when the
  creator says "the puzzle is still valid" (2026-05-28), the page is still
  served — at `alpha.gsmg.io`, not on the root domain.
- **`gsmg.io/4f7a1e4e…`** — this hash is the SHA-256 of the community chain's
  "Cosmic" plaintext, and the URL answers 200. It seemed it could reopen the
  mirage question. **It does not reopen it**: the 1,224 B body is the parking's
  *fingerprinting* page (`FingerprintJS` + a redirect with `tr_uuid`/`fp`). The
  historical chain remains refuted.
- **`gsmg.io/53616c7465645f5f74c974e3…`** — `53616c7465645f5f` is "Salted__" in
  hex, it looked like an AES blob published as a URL. It is some solver's
  probing: the server returns the SPA.
- Dozens of thematic paths (`/salphaseion`, `/merovingian`,
  `/TheArchitectChoice`, `/whiterose`, `/whiteroseredqueen`, `/final_stage`,
  `/thepuzzlestartshere`, `/followthewhiterabbit`, `/phase1`…`/phase3_2_2_2`,
  `/hopeisthequintessentialhumandelusion…`, `/youme{,i,is,iz}andself`,
  `/eps3.4_runtime-error.r00`, `/digitallogiccryptography`, 10 sha256-looking
  URLs, and the `banking-war`/`crypto-gic`/`dig-i`/`lock-io`/`n-you`/`open-lock-ning`
  variants) — **all false-200**. Verified at `/whiterose`: it returns the GSMG
  trading application (36,627 B, title `GSMG`), which answers 200 on any route
  through client-side routing. The uniform compressed size of ~12 kB is that
  false-200's signature.
- `beta.`, `help.`, `stats.`, `slack-invite.`, `wishes.` — the trading platform's
  product/documentation, unrelated to the puzzle.

**Conclusion.** The domain's public archive is exhausted and verified: no page,
no HTML comment, no hidden field beyond what the README already carries. Added
to sessions (c) and (d), the four public sources — the page, the book pointed to
by the "Bingo", Telegram and the phases' plaintexts — are all checked at the
source. What the endgame lacks is nowhere one can read.

## Session 2026-09-05 (e) — public research: on-chain state, the original repository's issues

**Hard fact first.** The prize address
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` has **126 transactions, 8.7599 BTC received
and a balance of 1.25635374 BTC**, never spent (last movement 2026-08-29, dust
inputs). **The puzzle remains open**; none of the dozens of published "SOLVED"
moved a satoshi.

### Issue #108 ("the small blob has TWO typos on the live page") — **REFUTED**

Claim: the live page would have `R` at position 18 and `k` at 51 of the base64,
and correcting them to `J` and `s` would make the blob open. Verified against the
**six captures** I downloaded (5 from `gsmg.io` + `alpha.gsmg.io`): the live page
already carries **`J` and `s`** — exactly the values the issue calls
"corrected". Extracting the base64 from the `<textarea>` and removing the
`enter` marker (40 a/b characters between the two lines) and the following
`shabefanstoo`, the live blob is **byte-for-byte identical** to the repository's:
zero differences in 128 characters. **There is no typo at all.**

The decipherment the issue presents is the already-documented mirage: with the
password `matrixsumlistenter…matrixsumlist` and **EVP-MD5** the padding is valid,
79 bytes, **last pad byte = 0x01**, 38% printable, and the result is the
community chain's `9fa9db91…`. Under **EVP-SHA256** — the KDF that actually opens
phases 2, 3 and 3.2 — the padding is **invalid**. Privkey sweep over every 32 B
window of the plaintext: none. Issue #103 builds on the same chain (the XOR key
`a795de11…`, EVP-MD5) and falls with it.

### Issue #106 (eliooooooot) — serious, and it converges with this repository

An independent report of ~2.5 billion tests that **confirms four of our
findings**: the real KDF is EVP-SHA256 (the sweeps done with MD5 in
`open-crypto-puzzles` are null); the creator's 2023 binary message is ASCII with
bits inverted per byte; the color frame at the spiral indices {8,16,…,192} proves
the reading convention; and the 2026 "solutions" rest on a single valid PKCS7
padding, with a measured rate of **1/236** over 49,664 attempts (we measured
~1/256). It also confirms what session (d) found: the thematic URLs
`/followthewhiterabbit`, `/TheArchitectChoice`,
`/hopeisthequintessentialhumandelusion…` **have no active-era capture** — only
2025–2026, on the SPA's false-200.

**Correction needed to that issue.** It lists as *"author-confirmed red herring
(2021-02-12): '#…# wasn't used' → the phase-2 table is NOT part of the
solution"*. In the Telegram export that phrase appears on **2021-02-13**, in a
**summary written by a member** (account later deleted):
`"summary: / #..# wasnt used. / 2nd way from start wasnt founded (shared). / blobs in mp3 didnt recovered. / 'salphaselon' is unknown from where was taken and didnt confirmed."`
It is not the creator's speech. When asked directly about the table
(2024-12-02), the creator answered **"Can't say anything about this"** — a
refusal, not a dismissal. Therefore the phase-2 table is **not confirmed as a red
herring**, and the resolution documented in the README (Q=82, B=25 → the SafeNet
coordinates) stands as the community's reading.

**New and unpursued lead** (the same 2021 source, still without the creator's
confirmation): *"2nd way from start wasnt founded"* — there would be an
alternative path from the initial image, never found. It matches "Roses are
White… go back to the first puzzle piece… the rabbits nest may contain a whole
lot more" and the "second door" already recorded in this file.

## Session 2026-09-05 (f) — the "second way from the start" and the rabbit's nest

Lead from session (e): *"2nd way from start wasnt founded (shared)"* (a member's
summary, 2021-02-13) + *"Go back to the first puzzle piece… It might have shown
you only one door, beware that the rabbits nest may contain a whole lot more."*
(creator, 2020-01-14). Two fronts, both closed.

### (1) Another traversal of the matrix — CLOSED (`solver/second_door_traversals.py`)

If there is a second door on the same grid, it is another reading order of the
same 196 cells. Space enumerated exhaustively: **20 traversals** (spirals at the
4 corners × 2 directions × 2 initial axes, rows/columns with reverse and
boustrophedon, 4 diagonals) × 2 matrices × bit inversion × per-byte bit order =
**160 readings**. Exactly **two** give 100% printable text, and both are the
known URL `gsmg.io/theseedisplanted` (counterclockwise spiral from (0,0),
vertical first, MSB) — the positive control. The third-best reading has 75% and
is garbage. **There is no readable second traversal.**

### (2) The nest: exact measurement of the image — structure confirmed, no signal

`_work/archive/Puzzle_full.png` (1048×1556) measured in 15 px sub-pixels (**5×5
per 75 px cell**; confirmed because `#FEFEFE` occupies 5,625 px = exactly one
cell, blue 15 cells, yellow 9). Control: of the 196 cells, **189 are perfectly
uniform**; only **7 are not** — and their spiral indices are **172, 184, 187,
192, 193, 194, 195**. That is, the **4 cells the URL does not use (192–195) are
among them**, and the drawing overflows into 3 cells the URL uses. It is
literally the nest. The isolated drawing (15×20 sub-pixels, 137 black) is a
rabbit with two ears, head and body.

Hard consequence: the nest's 4 cells are worth **0** in the bit matrix (the tail
is `0000`, not `0100`) — the `MATRIX_IMG[7][6]=1` reading remains sampling of the
drawing. **The 4 cells carry no bit; what is there is the stroke.**

Tested (`solver/rabbit_nest_attack.py`): the per-cell ink counts — spiral 172=4,
184=2, 187=9, 192=4, 193=6, 194=3, 195=9, all in 1..9 like the a–i alphabet — in
7 orders (spiral, row-major, isolated nest, reverses) as digits, letters,
uppercase and z-method; plus the 300-bit bitmap in row/column/reverse/inverted
readings × MSB and LSB; plus the nest's 100 bits alone. That is 50 materials →
200 forms × 3 blobs × 2 KDFs = **1,200 AES**, paddings 6 against 4.7 expected,
privkey at every window: **0**. And the null dismantles the apparent coincidence:
for a stroke with the measured density (0.211), **P(the 7 counts all falling in
1..9) = 0.82** — it is not signal.

**Conclusion.** The "whole lot more" in the rabbit's nest is not extractable
data: neither bit, nor count, nor bitmap. Together with (1), the puzzle's first
piece is exhausted — the only message it carries is the URL. If the "second way"
exists, it is not in the initial image.

## Session 2026-09-08 — two new Telegram exports, the revived site and the "dbbi = 64/16" lead

### Input

- **Export A** (`ChatExport_2026-09-08/` in the repository, JSON truncated at
  the end): 2,553 messages from 2025-09-01 to 2025-11-05 — **100% were already
  in `result.json`**. What was new were the 24 attachments (Alex's Mind Map,
  Человек's `puzzle.xlsx`, k1ng's `MISC.txt`, Septa's `*Hush.py` scripts, the
  MadHatter cipher PDF, the 2019 puzzle-rickroll's `-.js`, Jacob's bitplane
  reports).
- **Export B** (`Downloads/Telegram Desktop/ChatExport_2026-09-08/`, complete,
  114 attachments): 19,711 messages from 2025-09-01 to **2026-09-08**; **4,416
  later than `result.json`** (which stopped at 2026-07-08), with **65 from the
  creator**, now verbatim in `_work/creator_msgs_2026-07_09.txt` (the 04/09
  session had only read them off screen). Complete summaries by subagent, with a
  message id for everything: `_work/tg_2026-07_09_summary.md` (the new period)
  and `_work/tg_2025-09_11_summary.md`.

### Creator — what is new verbatim (Export B)

- 12/07 #66589: *"And IIFF I'm somehow still wrong, which I'm most likely not as
  I've verified many times back then after some sad rushed mistakes, it's all
  still solvable with a few stable qubits."*
- 12/07 #66592/#66593/#66600: *"I held quite a secret in my head which I
  seriously wanted to share with the planet"*; *"The '5' btc was never the actual
  prize. That was only a tiny fraction."*;

  *"Some already found it. And understood not to risk it... 🤐"* → #66604 *"Iykyk"*.
- 16/07 #66903 (about the laptop): *"it's hidden in a room with a hidden door."*;
  #66961: *"Give yourself yourself and yourself will be given yourself."* (an
  answer to a request for 1 BTC); #66962: *"Latetly, I'm working with many
  NOTES."* — conversational, not operational.
- 01/09 #70311 (to "how could you afford this?"): *"A. I rushed (t)it. B. Yes,
  have quite some time for stupid stuff."*; #70325: 🤐 to "should dbbi/faed be
  decoded like the other segments or are they only an ingredient?"; #70336
  *"Couple hours, and no."*; #70377 *"Same same"* (vs. "two sloppy days").
- No technical hint. No open-blob claim was validated by him (Anderson's #69905,
  MrNobody's #68249–#68259, Andy's "DBBI & FAED Research" — which sells "ZION"
  for 1 ETH — and Kashin's fall on their own; see the summary).

### The site is back — a hard fact, verified byte for byte (`_work/gsmg_live_2026-09/`)

The creator **renewed the domain** (gnomad #68869, whois) and `gsmg.io` answers
again since **2026-08-15 23:16 UTC** (the pages' `Last-Modified`; the root is
from 17/08 03:22). What exists:

| path | bytes | content |
|---|---|---|
| `/` | 35,785 | "shutdown sequence": the blue logo shatters → terminal `WARNING: carrier anomaly` / `Trace program: running` → 80 random 14×14 grids → `finalGrid` + `SYSTEM FAILURE` → Matrix rain → finale: the golden "restored" logo, **"2017 — 2026 / The lights are off. / Nine years of chaos ended. One mystery remains. / Follow the white rabbit →"** (a link to `/puzzle`) |
| `/puzzle` | 29,931 | the complete 1048×1556 PNG, **sha256 `38125bbd…` = `_work/archive/Puzzle_full.png`** |
| `/theseedisplanted` | 832 | identical to the Jan/2026 archive, incl. `<!-- Nice to see you around! Good luck little bunny hunter ;) -->` |
| `/choiceisanillusion…` | 9,207 | textareas identical to the 2020-11-12 Wayback; a **new comment** `<!-- You made it to the next step! Good luck little bunny hunter ;) -->` |
| `/89727c…` (endgame) | 4,536 | `dbbi`, `faed`, blobs and binaries **identical** to the 2024-11-23 Wayback; `<H1>` went back to `<h1>`; no comment |
| `/img/follow_the_white_rabbit.png` | 1,958 | identical to the Wayback (`5e8d84b8…`) |
| `/img/logo_GSMG.png` / `_restored.png` | 8,590 / 8,128 | the same alpha over 310,000 px; "restored" = a golden recoloring (505 RGB deltas, all tonal) — it is the 2017 logo |
| `/font/vt323-regular.ttf` | 149,688 | Peter Hull's VT323 v2.000; vs. the Google copy only `f_i`, `f_l`, `zero.zero` (standard ligatures) and the `name` table differ |
| `/robots.txt` | 1,379 | a rabbit in ASCII + the "Follow the white rabbit" banner; `Disallow: /` |
| `/sitemap.xml`, `/register`, `/help-center`, `/phase1verification` | 9 | **404** — the 404 body is `Hello :-)` (the group's "sitemap = Hello ;)" was this) |

- The JavaScript's `finalGrid` is **the original matrix** (101 ones;
  counterclockwise spiral → `gsmg.io/theseedisplanted`; a cell-by-cell diff
  against the README matrix: **no** difference).
- The glyph rain = `"0101…01" + "GSMG.IO5BTCPUZZLECHALLENGE"` (the
  already-consumed phase-0 text). Constants: 3400, 1441, 2442, 13950, 5000, 4100
  ms.
- The new nginx gives a **clean 404** (the old one gave a false-200 on
  everything), so path probing became meaningful: **71 thematic paths**
  (`/salphaseion`, `/yinyang`, `/anotherdoor`, `/hint`, `/2026`,
  `/thelightsareoff`, `/btcseed`, `/img/door.png`, `/.well-known/`, the prize
  address…) → **all 404**.
- **Conclusion:** the "new hint on the main page is crazy" (#69031) is the
  farewell staging. No puzzle byte changed; no new page exists. The `CLAUDE.md`
  was corrected (the domain is no longer parked).

### New lead tested and CLOSED — `dbbi` as a SHA-256 digest (X's PROGRESS.md, #70983, 04/09)

Claim: reading `dbbi` (91) with `b` and `g` (2 and 7, primes) as 2-character
prefixes yields **64 tokens with 16 distinct codes** = the shape of a hex SHA-256
under substitution.

- **Reproduced.** Tokens: `d bb i bf bh c c be gb i h a be be i h be gg e ge be
  bb ge h h e bh h f ba bf d h be f f c d bb f c c c gb f be e gg e c be d c i
  bf bf f gi gb e e e a be`; the equality pattern
  `01234556728966286abc61c88b48de3086dd501d5557d6bab5605233df7bbb96`. Among the
  36 pairs, `b/g` is the **only** one with 64 tokens **and** 16 distinct. Own
  null (20,000 count-preserving shuffles): P(b/g giving 64) = 10.1%, P(b/g
  giving 64 and 16) = **0.05%**, P(some pair giving 64 and 16) = 0.27%. The
  structure is real and rare.
- **Pre-image by equality pattern** (`solver/dbbi_hash_preimage.py`,
  `dbbi_hash_direct.py`): if `dbbi = sha256(X)` under a token→nibble bijection,
  the partition of `sha256(X)`'s 64 nibbles must be the same — a
  false-positive-free test (P ≈ 1e-50) that does not need the map. Candidates:
  81 curated + `matrixsumlist` serializations (rows
  `[6,10,8,7,6,6,5,4,9,9,7,8,7,9]`, columns
  `[8,10,8,10,8,7,3,6,7,5,9,6,6,8]`, total 101, 5 separators) + 2,048 BIP39 +
  **4.19 M BIP39 pairs** + 7,472 terms of the creator's vocabulary/plaintexts,
  singles and pairs (**≈55.8 M**). Total ≈ 60 M sha256s, **0 equal patterns** (in
  both orientations).
- **Tokens as direct key**: 7 natural token→nibble mappings (1st occurrence,
  alphabetical, frequency, a1z26 rank, and reverses) × 2 directions → the 64 hex
  as AES password (SMALL/COSMIC, 2 KDFs, lower/upper), as a 32 B privkey and as
  BIP39-24 entropy: **0**.
- **Straddling checkerboard** (the SAME family proven in 3.2.2, escapes 1 and
  4): under `b/g`, `faed` gives **451 tokens with exactly 25 symbols** — the full
  capacity of a 7+9+9 board = a 25-letter alphabet. Substitution hill-climb
  (quadgrams, `solver/straddle_bg_attack.py`) with a control of **387
  characters**, not 451 as previously announced (correction 2026-09-16): `faed`
  does not come out (`OTENDEENOAXTPIDATNAOENN…`). Complete sweep
  (`solver/straddle_sweep.py`): **all** 1–3-digit escape sets (99 for `dbbi`, 37
  for `faed`) with a matched null of 8 shuffles → `dbbi` −0.0558 vs null-max
  −0.0546, `faed` −0.0105 vs −0.0103: **within the null, no signal**. If the
  tokens are key material (not English), the test is blind by construction — but
  then the 16! bijection only comes out with the pre-image, which did not
  appear.

### MadHatter (Kaeding 2020, `2020-301.pdf`, posted by E on 2025-09-03) — CLOSED

A cipher that hides **two** texts in one ciphertext with A–I symbols (radices
2,2,2,3 → blocks of 4 with exactly one symbol from each group). A perfect theme
(Alice, duality, A–I), but: `dbbi` has `ccc`/`eee` runs, `faed` has 7 runs ≥ 3
(up to `ggggg`), and 91 and 570 are not multiples of 4. Exhaustive test of the
**7,560 (2,2,2,3) partitions × 4 offsets × 2 strings = 60,480 configurations: 0
valid**. Denis Golovkin (#48711) was right.

### The new site's texts as password — CLOSED

477 candidates (the finale, the terminal, the comments, robots, glyphs, the
creator's new lines, permutations of E's #71180/#71197
`title+enter+address`, Che's minikey #50514
`SDnA8pZCnGFRoEbAr4SWUQrF5v5Lpb`) as raw password, sha256 (lower/upper) and
HASHTHETEXT, on the **3 blobs (SMALL, COSMIC and the phase-3.2 TAIL32, salt
`b45a5e3d…`) × 2 KDFs**: 9 valid paddings (11.2 expected), **0 readable**;
minikey → privkey does not match. `solver/live_site_2026_attack.py`.

### Also in the new material (so as not to reopen)

- `-.js` (Slack, 2019): the same author's earlier puzzle-rickroll. Layers:
  binary → reversed words ("HOW DID CAESAR SEND HIS MESSAGES? … 13 IS DEFAULT
  AND THE NUMBER C IS THE 2ND HINT?") → Caesar −3
  (`removethecorrecthinttoproceedtothenextstage`, `reverse`) → inverted inner
  binary → `BASE64aHR0cHM6…` →
  `https://www.youtube.com/watch?v=dQw4w9WgXcQ`. It confirms the "online tool,
  few layers" style, but it is not part of the puzzle (E #50192).
- k1ng: the image's 75×75/72×72 blocks and the "25×25 QR of the privkey on the
  grid" — the grid is the URL, already measured in sub-pixels in session
  2026-09-05 (f). Jacob's bitplanes: garbage (his own author).
- The period's "solve" claims (Worldmaker `17CY5…`, Stake VIP, Jay Gudic — walked
  back in #50346, jackdevs66's "XOR 7 passes → 1327 B" = the mirage chain with
  pad 0x01 + MD5): nothing validated.
- Cheap still-untested ideas, listed in the summaries (A007522 vs the spiral
  indices, the PNG's filter bytes/Adam7, the Core's ckey format, "salphaseion"
  deduplicated = 9 letters, Denis's LSB `0xf73d92`, X's column reading 16763473,
  Kashin's 6 salts): numerology without prediction — only run if someone writes
  the hypothesis in prose with a null beforehand.

### Verdict

Prize intact: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` with **1.25635374 BTC** (126
tx, mempool.space on 2026-09-08). The two exports add **one** hard fact (the site
is back, byte-for-byte equal, with a farewell) and **one** real structural lead
(dbbi 64/16), which was closed with ~60 M pre-images, direct maps and the whole
straddling family under a null. The creator reaffirmed that the answer is on a
hidden laptop, that "close friends" have the best chance and that the 5 BTC
"were never the actual prize". The stopping rule (5 negative families with a null
⇒ wait for new input) remains valid; this time's input arrived, was consumed and
did not change the map.

## Session 2026-09-08 (b) — new approaches: Decentraland, the passphrase-XOR as key, dbbi/faed as password

The request "try other approaches". Three angles distinct from the previous
sweeps, all with a hard oracle; artifacts in `_work/decentraland/` and
`solver/xor_key_attack.py`.

**1. Decentraland (parcel −41,−17) — the primary source recovered; the known
message confirmed.** Downloaded from the catalyst
(`peer.decentraland.org/content/entities/scene?pointer=-41,-17`, entity
`QmRK2YoLei9…`, deploy 2020-02-20, owner `0x5D801b2B…`): `scene.json`,
`bin/game.js` (164 KB) and `sounds/puzzlepiece.mp3` (212 KB, 5.2 s). The
unminified `game.js` contains the whole `game.ts` (via sourcemap): **9 decorative
cubes** at the positions
`(8,{1,3,4,5,6,6,7,7,7.5},{8,8,8,9,6.75,9.5,7,9,8})`, an `AudioSource` that plays
the mp3 on click and a `TextShape("GSMG.IO \n5 BTC PUZZLE CHALLENGE")`. No hash,
no URL, no `fetch`. **The mp3 is the known hint**: the MID channel = broadband
noise; the SIDE channel (L−R) has the message **painted on the spectrogram in the
0–300 Hz band** = the hex bytes
`48 41 53 48 54 48 45 54 45 58 54` = **HASHTHETEXT** (already in the README as
the audio's solution). Per-channel spectra in `py_SIDE_*.png`. These inspections
did not identify another message in the signal.
This does not constitute a general exclusion of steganography. The container
audit on 2026-09-16, described at the end of this file, separately bounded
metadata and unallocated areas.
- The only by-product: the deploy's ECDSA signature (`0xd0fce2cc…`) and the
  deployer's address `0x5D801b2B0B216790A49898b322246282547b546b` (the creator's
  ETH wallet in 2020) — it is not actionable for the BTC prize (different
  curve/use) and pursuing identity is out of scope.

**2. The "seven intertwined passwords" as a RAW AES KEY (not a password) —
CLOSED.** The proven XOR
`a795de117e472590e572dc193130c763e3fb555ee5db9d34494e156152e50735` (32 B) is
exactly an AES-256 key. All the sweeps used it as a *password* via EVP; here as a
raw `-K` against SMALL/COSMIC/TAIL32 with 8 IVs (zero, salt‖salt, salt‖zero,
ct[:16], sha(key)[:16], key[:16], key[16:], ECB) × K5/K7 (identical, the
duplicated `matrixsumlist` cancels): **0**. As a raw privkey, sha256(key) and
sha256(hexstr): **0**. The control (a blob we encrypted with the same key) opens
100%. The COSMIC's `Salted__` header already implied `-pass`, not `-K` —
confirmed empirically.

**3. `dbbi`/`faed` as the TEXT that becomes a password (not something to
"decode") — CLOSED.** The creator gave 🤐 when asked whether they are an
ingredient or decodable (#70325). The most literal was tested: `dbbi`, `faed`,
concatenations, a1z26 and decimal forms (g=0), and the whole transcription, each
raw + sha256 hex (lower/upper) + digest, on the 3 blobs × 2 KDFs (48 tests): **0
readable paddings**; sha256(dbbi/faed)→privkey: **0**.

**Session (b) verdict:** the three "new" angles remaining in the fresh material
are closed. The Decentraland audio was HASHTHETEXT (known); the XOR key is not a
block key; dbbi/faed are not a literal password. Consistent with the rest: what
is missing is not a cipher to break, it is the information the creator holds
("hidden laptop… the actual answer", "close friends have the best chance", "the 5
btc was never the actual prize"). Without a new official hint that NAMES the
final operation/input, no additional sweep has positive expected value.

## Session 2026-09-11 — an exhaustive conditional test of g→0/7

**Result: not solved.** No new password or key of the prize address was found.
The negative below is an exclusion of one specific model; it does not prove that
public information is missing, that the creator needs to intervene, or that all
possible ciphers have been discarded.

### Source and controls

The final page was downloaded again over HTTPS: 4,536 bytes, SHA256
`a83d3de7810f26b19b4965339b76d403e44f6b6877e5d7de2555480ca1779d77`,

identical to the local copy of 08/09. Sources extracted: `dbbi` 91 symbols,
`faed` 570; the SMALL/TAIL32 ciphertexts with 80 bytes each and COSMIC with
1,328. The `gsmg_common.py` self-test passed. Phase 3.2 was deciphered again with
`SHA256(jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple)`:
EVP-SHA256 recovers the published beginning and a valid padding; EVP-MD5 does not.
This confirms the known control, without establishing the KDF of the unopened
blobs.

### Hypothesis → algorithm → result

**Explicit hypothesis:** each `g` independently represents 0 or 7;
the other symbols keep `a=1,…,i=9`. The whole decimal sequence is converted
into minimal big-endian bytes by the page's own decimal→hex method.
The previous tests chose masks; this test covers all choices
under two output restrictions: (1) printable ASCII plus TAB/LF/CR;
(2) any 7-bit byte, including all control characters.

The algorithm uses exact integers. In each branch, the still-undefined `g`s
delimit a minimum/maximum interval. The smallest integer of that interval whose
bytes belong to the allowed alphabet is computed. If it exceeds the maximum, no
descendant can work, and the whole branch is discarded. There is no sampling nor
English heuristic. The node limit was not reached in any case.

Readings examined: `dbbi`, `dbbi[4:]`, `faed`, `faed[4:]`, the two halves of
285 symbols, the even and odd symbols of `faed`, each also with
the symbol order inverted: **16 readings × 2 restrictions, zero candidates**.
The cuts and reverses are auxiliary hypotheses, not confirmed operations of the
puzzle.

A short proof explains the most important case. For the whole `faed`, all the
`2^107` choices lie between numbers whose bytes begin with
`1bd4b0e6ea00079f…` and `1bd5951d3c34f95f…`. Therefore, the second byte is
always `d4` or `d5`: never 7-bit ASCII. In `dbbi`, the bounds begin with
`21380d6646a1dd3f…` and `21380d6646de5143…`; the sixth byte always lies between
`a1` and `de`, also outside ASCII. This is independent of whichever prime, color
or matrix mask one chooses to decide which `g`s to zero.

**Validation:** comparison with full enumeration of five small patterns under
both restrictions; independent tests of the integer successor; recovery of
a control message with **59 ambiguous positions** among `2^59` choices
(the control also admits two ASCII variants at the end, distinguishable by
the known text). An independent implementation enumerated the 1,024 choices
of `dbbi` and confirmed zero 7-bit outputs.

Reproduction, without external dependencies:

```powershell
node solver/zero_decimal_constraints.cjs
```

Code: [`solver/zero_decimal_constraints.cjs`](../../solver/zero_decimal_constraints.cjs).
Local reports: `_work/session_2026-09-11/zero_decimal_constraints.json` and
`independent_checks.json`. **Limits:** it does not cover UTF-8 with high bytes,
binary material, headers removed after conversion, other symbol→digit maps,
other transpositions, nor conversion into blocks of other sizes. It is not a
general refutation of the "zero out characters" clue. No candidate went on to
be tested in AES because there was no output meeting the declared restrictions.

### Public update

The public discussion was checked up to the 11/09 message at 01:43 UTC.
In [issue #99](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/99#issuecomment-5628153255),
a participant again claimed a solution, but was still promising to present a
signature; the claim did not come with verifiable proof in that query.
It does not change the local state. Nor can one conclude, from the absence of
public proof alone, that nobody holds the solution in private.

## Session 2026-09-11 — X's original recipe: blue, primes and hexadecimal

After recovering `dbbi_sum_faed.py` (#63518, X, 22/05/2026), new consequences
of the community reading `SEND THE BLUE TO SET HEX` were tested.
**No validated opening of SMALL, TAIL32 or COSMIC.**

1. The blue positions by rows/base 1 become
   `061119242f3a5863767e81a3aab9c1` in hex. Deduplicating by first
   occurrence and adding the only missing digit, `d`, gives
   `061924f3a587ebcd`. Using that alphabet on the 64 tokens/16 types of the
   `b/g` reading of `dbbi`, with 144 declared variants: 864 passwords, negative.
2. The blue primes `17,47,163,193`, reduced by `(p-1)%9+1` as in the
   script of X, give **`8,2,1,4`**: four binary weights. The subset sums
   provide the alphabet `082a193b4c6e5d7f`. All 24
   orders of the weights × three orders of types × two directions of the tokens:
   another 864 passwords, negative. The equality is real; its intent was not
   confirmed. The row-wise `163` is different from the spiral `163` of the
   `FEFEFE` pixel.
3. The sums, the raw XORs and their remainders/quotients before the conversion
   into X's letters generated 17 lists, 81 materials and 162 passwords: negative.
4. The 288 mapped hashes were also inserted into the hypothesis
   `SHA256(dbbi + matrix + faed + last_words)`: 3,456 passwords,
   negative. It only covers the full/rows/columns matrix, `faed` literal or
   `a=1..i=9`, and `to` or the sentence started by `reinserting` before
   `SELECT`; those interpretations are not resolved.

**Total:** 5,346 distinct passwords, 32,076 attempts on the three original
blobs with EVP-SHA256/MD5, 129 valid paddings, zero matches
with the target key or its negation. The ASCII maximum was 50.63%; none
of the binary formats examined validated the outputs. The two false
gzip markers found failed at decompression.

Controls include the original phase 3.2, 12 binary AES messages and the
known public key of scalar 1. The cross-check reproduced
all the attempts, positive and negative, and the complete plaintexts.
Padding remains triage only. These results do not refute
all of X's recipe, nor the color/prime clues.

Code: [`blue_hex_constraints.cjs`](../../solver/blue_hex_constraints.cjs),
with the `--prime-bits` option, and
[`verify_blue_hex.cjs`](../../solver/verify_blue_hex.cjs).
Formulas, candidates, pre-images and limits in the
[report](../../_work/blue_hex_2026-09-11/REPORT.md).

The priority remains **SalPhaseIon → SMALL**. To advance this branch,
what is missing is to deduce from the clues the tokens' map and the role of
`faed`; expanding substitution orders without that link would repeat the same
uncertainty.

## Session 2026-09-11 — the shared map, ASCII 127 and prime bases

**No validated opening.** The ASCII 127 remark was located in the export:
Jrk Bgrt, #32613, 29/11/2024, answering ArchOptic's question (#32600)
about which character to imagine. X related the remark to DEL in #32615, but
had already recorded the same interpretation in #25419, on 06/05/2024. The origin
of the sentence is confirmed; it does not specify a numeric base or which
characters to delete/zero. Context preserved in the report below.

The 36 prefix pairs were examined in the original greedy reading.
Only `b/g` gives 64 tokens/16 types in DBBI; the same prefixes give
451 tokens/25 types in FAED. This excludes the two fields as hexadecimal
under **a single shared bijective substitution**, without excluding
different alphabets or functions for each field.

Another hypothesis used the full decimal integer with `a=1..i=9`, allowing
each `g` as 0 or 7, converted into digits in prime bases and then
direct ASCII. All 55 primes up to 257 were examined, accepting
only 32–126, TAB, LF and CR. The 55 DBBI bases and 54 FAED ones were
excluded entirely in that model. **FAED/base127 remains partial**:
3,932,596 accumulated nodes, a resume point saved, 177 ASCII candidates
of 271 characters. ASCII was imposed as a restriction, not discovered
as evidence of an intentional message.

Those 177 candidates generated 1,416 distinct passwords and 8,496 attempts
AES on the three blobs with EVP-SHA256/MD5. There were 28 valid paddings, no
validated opening and zero matches in 206,556 distinct tests
of scalars against the target or its negation. A second verifier
reproduced all the AES attempts, including failures and complete plaintexts.

All 1,024 removal/keep masks of `g` in DBBI were also excluded in the 55
prime bases and in base 256; they represent 576 distinct integers. Twelve
deterministic masks for FAED/base127, derived from primes or the matrix bits,
likewise generated no complete ASCII. These results do not exclude binary data
or different transformations.

The [report of this session](../../_work/shared_numeric_2026-09-11/REPORT.md)
gathers the primary source, the limits of each exclusion, the factor triage,
the candidates and the controls. Code: [`prime_radix_constraints.cjs`](../../solver/prime_radix_constraints.cjs)
with `--resume` to continue the partial search, and
[`verify_prime_radix.cjs`](../../solver/verify_prime_radix.cjs) to check the
already-tested set. No process was left running in the background.

## Session 2026-09-11 — plan execution: the dependencies of X's recipe

**No validated opening.** The controls planned in the
[plan](notes/NEXT_STAGE_PLAN.md) were executed: 5,288 single-symbol alterations and

135 swaps between a blue cell and a yellow one. The 602,832 output-position
predictions agreed with the recalculation; X's original functions confirmed
all the alterations and swaps.

The fragments `SENDTHE`, `BLUE` and `TOSETHEX` depend only on FAED's lines
10–19: 420 of the 570 positions do not enter those words. Of the
single-symbol alterations, 48 in DBBI and 3,361 in FAED preserve the fragments;
eight color swaps also preserve them. The three complete outputs are
a different criterion: no color swap preserves them, while three
single-symbol alterations in FAED are hidden by the transformation.

A collision was constructed that modifies four DBBI positions and 442 of
FAED, keeping both keys, both sum lists and all the outputs.
The rank of DBBI's linear restrictions is 22 for 91 weights when both
keys are considered. These results measure the information loss
of the sums; **they do not prove the recipe is false**.

Three bounded models were implemented: the OR of the zeroed values
`1,2,4,8` as a hex digit; the occupation of the four columns `2,6,13,14` as
four bits; and the simultaneous application of X's two zeroings. The 11 materials
were tested via SHA256, alone or with DBBI's sums and two
documented extractions of the last words. **55 passwords, 330 AES tests,
one valid padding and zero matches in 7,769 scalar tests.**
The independent run reproduced the candidates, all the AES tests,
the complete plaintext and the key checks.

The 27/10/2001 script was consulted in the digitized pages: the line
about Hope occurs after Neo starts going to the left door. This limits
its interpretation as a pre-choice line in that version, without excluding
other roles. The README's line breaks were not used as a clue.

The [execution report](../../_work/recipe_audit_2026-09-11/REPORT.md) gathers
the sources, the dependencies, the models and their limits. Code:
[`recipe_dependency_audit.cjs`](../../solver/recipe_dependency_audit.cjs) and
[`recipe_consequences.cjs`](../../solver/recipe_consequences.cjs). SMALL remains
the main target; new variations of X's alphabets are demoted until
an independent consequence arises. FAED/base127 was not resumed.

## Session 2026-09-11 — an unforeseen clue, sums and prime factors

**No new decipherment.** The answer #6509, from 14/03/2021, points to
an earlier clue without identifying it. The recovered context contains two
plausible antecedents: primes (#5966/#5969, 01/03) and `Infrared` (#6250,
05/03). The specific proposals of 2, 3, 5, 7, XOR and sum came from
participants. That does not make them the creator's instructions.

A direct model was inverted: a fixed integer per color, remaining cells
with the original/inverted/zero bits, sums of 14 rows or columns and
minimal decimal concatenation, with 0 and 7 encoded by `g`. The 24 cases
were excluded for **all integers greater than or equal to 2**. Repeated
sums require repeated stretches; the largest repeated stretch has length
4 in DBBI and 5 in FAED. This limits the values and the possible length of
the output, which stays below 91/570. It is not a search with a prime ceiling.

Another 90 cases were completed: binary positional values for DBBI,
28 row and column sums, and the original spiral's groups. None
reproduced a complete field. The additional test of `N*p` and `N/p`, for
the 44 primes up to 196, concluded 176 cases with no output entirely of seven
bits. Bounds on division, product, sum, difference and XOR of FAED with
DBBI also force bytes greater than 127, for all the `g→0/7` masks.

The programs went through planted controls and bounded enumeration; an
independent implementation reconstructed the profiles, checked the bounds and
the searches. These exclusions do not cover using the sums as a key,
prime factors outside the declared range or binary outputs.

[Report with sources, scopes and reproduction](../../_work/matrix_hint_2026-09-11/REPORT.md).
Code: [`color_sum_constraints.cjs`](../../solver/color_sum_constraints.cjs),
[`color_sum_extended.cjs`](../../solver/color_sum_extended.cjs) and
[`prime_scale_constraints.cjs`](../../solver/prime_scale_constraints.cjs).
No new AES passwords were generated in this round. The intended transformation
of `matrixsumlist` remains unknown; SMALL remains the priority.

## Session 2026-09-11 — DBBI/FAED as compressed data

**Implemented and run; no valid output recovered.** The model
interprets the whole original field as decimal, with each `g` able to
be 0 or 7, and converts the number into minimal big-endian bytes. The output of
decompression may be binary; there is no ASCII filter in this round.

The zlib, gzip, ZIP, bzip2, XZ and 7z headers are incompatible with the
fixed first byte of DBBI (`21`) and of FAED (`1B`): 12 complete exclusions.
Headerless, dictionary-less DEFLATE is also impossible: DBBI contains
incompatible length/complement; FAED starts by trying to copy non-existent
previous bytes. Four prefixes cover all the `2^107` masks of FAED. None of
these files were physically enumerated.

As an additional hypothesis, DBBI could serve as a dictionary. Its decimal
conversion always measures 38 bytes. FAED remains invalid with any dictionary
content up to that size; seven branches cover all the masks.
Dictionaries of 91 and 32,768 bytes received 256-node probes each,
both **incomplete**. Their pending states were preserved.

The solver recovered the controls of stored, fixed and dynamic Huffman blocks,
and rejected truncations, excess bytes and altered checksums.
A second program reads the stored/fixed blocks' bits directly,
checks the decimal bounds and the non-overlapping coverage. It confirmed
12 certificates of the complete models and the eliminated branches of the partial
probes, besides enumerating the 1,024 masks of DBBI separately.

Code: [`compressed_payload_constraints.cjs`](../../solver/compressed_payload_constraints.cjs)
and [`verify_compressed_payload.cjs`](../../solver/verify_compressed_payload.cjs).
[Report, results and reproduction](../../_work/compressed_payload_2026-09-11/REPORT.md).
There was no new material to derive AES passwords. The exclusion does not cover
all compression algorithms, larger dictionaries, other maps/bases
nor removed or reordered bytes.

## Session 2026-09-15 — which symbol can be zeroed?

**Not solved.** The #8000 clue does not identify the characters to zero. The
previous `g→0/7` test was generalized: each of the nine symbols `a..i`,
individually, may be zero or its original digit at each occurrence.
The other symbols keep `a=1..i=9`. Complete DBBI/FAED, original and
inverted, are converted from decimal to bytes, requiring all below
128, controls included.

The **36 cases were excluded entirely**: 144 search nodes and 90
interval certificates, with no candidates or pending branches. The four
cases with `g` reproduce the previous conclusion. Leading zeros are included;
inverting only the bytes does not change the seven-bit text exclusion.

Control: 54 exhaustive comparisons on small inputs, 27 recoveries
of planted messages and accounting of the interrupted search. A second
program, which does not import the searcher, counts the admissible integers in
each interval and confirms the bounds, the absence of overlap and the full
coverage. The 90 certificates, 65,536 small controls and 600 length-change
controls passed.

No passwords arose to test in AES. The exclusion does not cover multiple
simultaneous ambiguous symbols, other bases/maps, lists, removals, insertions
or additional layers. FAED/base127 keeps the previous partial state.

Code: [`zero_symbol_constraints.cjs`](../../solver/zero_symbol_constraints.cjs)
and [`verify_zero_symbol.cjs`](../../solver/verify_zero_symbol.cjs).
[Report, limits and reproduction](../../_work/zero_symbol_2026-09-15/REPORT.md).

## Session 2026-09-15 — continuation: lists, periodic keys and the nine symbols

**No final password or final decipherment validated.** The investigation added
five explicit families, preserving the verbatim DBBI/FAED inputs and
the three original blobs. The numbers below are the models actually
run, not a claim of exhausting every interpretation of the puzzle.

| Family | Completed space | Result |
|---|---:|---|
| Matrix lists, per-digit decimal arithmetic | 2,012 keys; 24,144 cases | Zero whole-number outputs in seven-bit bytes |
| Lists/colors, decimal arithmetic with carries | 3,326 keys; 39,912 cases | Zero outputs; 1,600 additional pre-images tested in AES without validation |
| All decimal keys of lengths 1–6 in FAED | 4,444,440 key/direction/operation combinations | Zero outputs and zero pending cases |
| Direct Morbit/Pollux, all substitutions | 1,530,252 decodings | Zero Morbit; 12 Pollux with no validated consequence |
| Fixed maps for 0/1/removal, ASCII/Bacon | 629,856 decodings | 23,350 distinct outputs; no validated AES opening |

The decimal families cover all the independent `g=0/7` choices;
they require converting the decimal integer into minimal big-endian bytes below
128. The lists include colors, sums, positions and prime weights declared
in the `spec.json` files. Spectrum and resistor code are color-numbering
hypotheses, not instructions confirmed by the creator.

The candidates produced by the three password-bearing families resulted in
**567,084 AES attempts**, using SHA256 and MD5 in EVP_BytesToKey, and 2,229
padding acceptances. None presented coherent content confirming

a password. The passwords were deduplicated within each family; global
deduplication is not claimed. No candidates were sent to external services.

An independent interval verifier confirmed the lists' 64,056 cases, the
91,519 exclusion certificates and the associated 9,600 AES attempts.
The short-key search passed 240 comparisons against another searcher and
recovered 12 planted messages; it did not receive a second full enumeration.
Morbit/Pollux reproduced the examples published by the ACA, plus their own
controls. The known phase 3.2 is the AES positive control.

Another verifier re-enumerated all the Morse/binary maps and confirmed the
remaining 557,484 AES attempts, including the bytes of the 2,198 outputs with
accepted padding. Candidate hashes, 32-byte pre-images and all consecutive
32-byte windows of the outputs were compared with the prize public key's
x coordinate: **1,074,236 checks, zero matches**, including the possibility of a
negated key. The comparison does not cover every possible derivation nor claim
that the checked scalars are distinct.
[Independent check](../../_work/binary_partition_2026-09-15/independent_verification.json).

[Complete report, scripts, sources and reproduction](../../_work/decimal_keystream_2026-09-15/REPORT.md).
The frontier remains the operational transformation of `matrixsumlist` and the
authentic opening of SMALL/TAIL32/COSMIC. There is no recovered private key.

## Session 2026-09-15 — unknown decimal substitution and segmentation

**The final goal still not reached.** The requested `find-skills` skill was
used to search cryptanalysis. `classical-cipher-analysis` was already
installed; its step of identifying the representation motivated the test of a
premise the previous rounds kept fixed: `a=1..i=9`.

All `9!` bijections between the symbols and the digits 1–9 were exhausted,
with any of the nine symbols also able to be zero independently
at each occurrence. Whole fields, original and inverted, converted from
decimal to minimal big-endian bytes below 128: **13,063,680 complete cases,
42,443,886 nodes, no pending cases**.

FAED has no candidates. DBBI has 183, all with ambiguous `b`, none fully
printable even admitting TAB/LF/CR. They were tested as 366 direct passwords
or SHA256-hex on the three blobs and two KDFs: 2,196 attempts, six paddings,
zero validated decipherments. Hashes and binary windows provided 7,509
comparisons with the pubkey, without a hit. A verifier with another
permutation generator and arithmetic interval counting confirmed all the cases
and the 183 candidates; another CBC/PKCS#7 path confirmed the AES tests.

Separately, keeping `a=1..i=9`, all possible widths of decimal blocks
and each symbol as a possible zero were examined: **11,898
models excluded**, with 15,464 certificates checked by counting.
The reading of variable-length decimal ASCII codes also has no
valid segmentation in any of the 36 cases. These tests do not combine
unknown substitution and segmentation simultaneously.

An additional hypothesis, Gödel numbering of strictly positive lists,
fails by parity for the original fields with the known map and `g=0/7`:
they end in 5 and 3, while the usual encoding contains a positive power
of 2. The undeclared list/base/order variants are not excluded.

[Report, controls, code and limits](../../_work/substituted_decimal_2026-09-15/REPORT.md).
Do not simply resume other permutations or another symbol for zero in that
same representation. A hypothesis explaining the additional operation is
needed; the final password remains pending.

## Session 2026-09-15 — numeric seeds and column order

**No final password recovered.** Two additional models of the role of
`matrixsumlist` were completed and checked, keeping as the test the
representation of the whole decimal result in minimal big-endian bytes below
128.

- **Growing keys:** 43 lists produced 156 seeds; the 1,024 `g=0/7` masks
  of DBBI, direct/inverted, provided another 2,048 for FAED.
  Chained addition with/without an initial seed, feedback by plaintext or
  ciphertext, three modulo-10 operations, complete direct/inverted fields:
  **56,640 cases**, 105,178 nodes, 80,909 certificates, zero candidates.
- **Transposition:** the 43 lists and three decoded labels produced 168
  keys. Incomplete columnar with two tie-breaks and Myszkowski, ascending/
  descending orders, permutation/inverse and input/output reversals
  gave 6,240 distinct permutations of DBBI and 6,184 of FAED. Any of the
  nine symbols may, individually, also be zero at each occurrence:
  **111,816 cases**, 357,956 nodes, 234,886 certificates, zero candidates.

There were no partial cases. Two verifiers that do not import the searchers
confirmed all the certificates by arithmetic counting, the completeness of the
models and, in the second family, all the permutations by another algorithm.
Controls with examples published by the ACA and 162 recoveries of
planted messages passed. The known phase 3.2 was the AES positive control.

There were no new candidates or AES attempts. The exclusions do not cover
arbitrary keys, all column orders, double transposition, another base or
binary data. The use of these mechanisms is our hypothesis, not guidance
confirmed by the creator. Do not resume the same families merely changing the
zeroed positions, already covered entirely in the model.

[Report, sources, controls, programs and reproduction](../../_work/feedback_decimal_2026-09-15/REPORT.md).

## Session 2026-09-15 — repeated XOR after the decimal conversion

**No prize password or key recovered.** Hypothesis: the whole field
as decimal with `a=1..i=9` and a single optionally-zero symbol, converted
into bytes and deciphered by repeated XOR to obtain seven bits per byte.

For seven-bit plaintext, the ciphertext's high bits must repeat
the key's high-bit pattern. This allows excluding all the keys of
a period, without enumerating key words or bytes. Original fields and with
the symbol order inverted, periods 1–32:

- FAED: all nine symbols individually zeroable, **576 cases excluded**.
- DBBI: `g=0/7`, **62 cases excluded** in periods 1–31. At period 32,
  32 direct and 16 inverted masks pass only the high-bit condition.
- All 640 cases finished, with 2,361,112 nodes and 1,180,828 certificates.
  Independent arithmetic counting confirmed all the intervals; full
  enumeration of DBBI's masks confirmed the 48 compatibilities.

None of the 48 DBBI cases allows plaintext with only lowercase, digits and
whitespace. Upper/lowercase letters are compatible, but they do not reveal
a key. 14,042 raw SHA256 keys of old pre-images derived from matrices were
tested: none of the 674,016 pairs with those masks generated complete seven
bits. Another implementation checked the XOR bodies directly.

DBBI was then examined with **any of the nine symbols zeroable** and the
same keys: **252,756 complete cases**, 588,584 nodes, 420,668 certificates.
Only two seven-bit bodies, both with `b=0/2`, none printable. The key
comes from the pre-image `OCSILOTAKOUTEZ`, a historical extraction dependent on
the editorial line breaks already de-authenticated. This does not validate a
message. Four passwords derived from the bodies gave **24 AES tests, zero
padding**; ten candidate scalars do not match the pubkey. A separate verifier
confirmed the whole coverage, candidates, AES and scalar comparison.

The two fixed-key tests overlap in the `g` case; their counts do not
represent disjoint families. General XOR of larger period, other
alphabets/bases, binary data or several zeroable symbols were not excluded.
For DBBI with a symbol other than `g`, the exclusion is limited to the fixed
keys.

[Report, algorithms, sources, controls and reproduction](../../_work/xor_period_2026-09-15/REPORT.md).

## Session 2026-09-15 — integer powers

**No prize password or key recovered.** Hypothesis: DBBI/FAED as the
whole decimal `N=P^e`, where `e>=2` is an integer and the minimal big-endian
bytes of `P` are all below 128. The relation to primes as exponents is
conjecture; the test includes all possible integer exponents.

With any of the nine symbols individually zeroable and both orders
of the symbols, the arithmetic limit of the exponents is 301 in DBBI and 1,892 in
FAED. **39,438 complete cases, 42,960 nodes, 41,199 certificates, zero
candidates and zero AES attempts.** A verifier that does not import the
searcher used binary-search roots and seven-bit integer counting, confirming
all the intervals and the masks' coverage. Root controls,
planted messages and direct enumeration passed.

It does not exclude modular/RSA exponentiation, blocks, transposition or
another encoding. [Report and reproduction](../../_work/integer_power_2026-09-15/REPORT.md).

## Session 2026-09-15/16 — checkerboard with ambiguous zeros and classifier bias

**No final password or prize key recovered.** The checkerboard reading used
in phase 3.2 was applied to DBBI/FAED keeping the zero choices
inside the parser. 38,880 direct models were examined (12
alphabets, all ordered pairs of prefixes, any alias, both directions/fields)
and 16,848 models with 156 decimal keys of the matrix lists,
three modulo-10 operations and the known phase-3.2 table. Fixed alignment;
it is not the full VIC cipher with transpositions.

The historical classifier trained on Telegram **includes the ciphers
themselves**: 65 messages with a long DBBI fragment and 25 with a FAED
beginning pass its filter. Rebuilding the training reproduced all the cache
values. The same search was then repeated with independent general English
statistics. Do not add the two profiles as distinct cryptographic families.

Per profile: **55,728 cases, 47,080 complete top-score readings and 8,648
without a complete reading**. Dynamic programming covers all the zero choices
to maximize the quadgram average. A separate implementation confirmed
the paths, scores, optimal bounds and unreadability.
Maximizing the score does not guarantee the true phrase: the general profile
recovered exactly only 25 of the 72 planted messages. The other paths were not
all sent to the oracles. No reading of the real fields is coherent.

The union of the two profiles produced **946,400 distinct passwords,
5,678,400 AES tests and 473,200 scalars**, with no pubkey match or decipherment
validated. The 22,153 isolated paddings have at most 59.50% printable/
whitespace bytes. All those bodies were fully reproduced with
PyCryptodome; that second check did not repeat the rejections nor the curve
points. The AES positive control was the known phase 3.2.

This round does not cover arbitrary alphabets, all the phases of VIC, all the
key offsets, classic-cipher padding discard or all the lower-score readings.
Use the new general model in future classifications;
preserve the old one to reproduce historical results.

[Report, sources, controls and reproduction](../../_work/ambiguous_checkerboard_2026-09-15/REPORT.md).

## Session 2026-09-16 — unknown alphabet together with the zeros

**No final password or prize key recovered.** A joint search of the A–Z
alphabet with two reserved positions and of the independent `g=0/7` choices in
FAED was implemented. It uses the general English model, all the 45
unordered pairs of prefixes and both directions. Permuting the rows
absorbs the prefixes' order swap. It does not include other keys/transpositions.

The prototype that ignored scores favored deleting rare letters. The main
campaign requires continuous A–Z text. The zero optimizer passed 288 small
models compared with enumeration of 816 masks. On the three long controls, the
edit distances were 0.72%, 29.50% and 73.86%: **the method is not
reliable for excluding the hard ambiguous-separation configurations**.

With eight restarts of 20,000 iterations per configuration, 90 real
configurations and 270 control shuffles were run. The 47,831,645
evaluations and 1,312,343 mask optimizations are heuristic search, not
full enumeration of the alphabets. Best real score: `-5.082816`; best
scores of the three shuffles: `-5.061486`, `-5.051942`, `-5.114248`.
There is no useful separation nor coherent message. Another program checked the
18,449 saved paths, their scores and the reserved positions' viability.

The 4,269 real texts of global improvements/best restarts produced
17,076 passwords, **102,456 AES tests and 8,538 scalars**. No match
with the pubkey and no validated decipherment. The 412 isolated paddings have
at most 56.97% printable/whitespace bytes. PyCryptodome and coincurve
reproduced all the AES decisions, including rejections, and all the
point comparisons. The shuffles' texts were not tested as passwords.

Do not prolong this same search merely because it is incomplete. The operation
between the clues and the fields remains absent; full VIC and other
mappings remain outside the exclusion.
[Report, controls, limits and reproduction](../../_work/joint_checkerboard_2026-09-16/REPORT.md).

## Session 2026-09-16 — decimal reading, UTF‑8 and two zeroable symbols

**No password found.** The previous decimal-reading tests
restricted the output to seven bits. This round admits the whole UTF‑8
grammar, including accents, Unicode punctuation and controls, without a
permissive decoder. It compares the integer's minimal representation in
big-endian and little-endian, for the complete fields in both symbol orders.
It is not a search of normalized password variants nor of truncated text.

All occurrences of one chosen letter, or of two chosen letters,
may independently become zero or keep their digit `a=1..i=9`.
The nine individual choices and the 36 pairs produce **360 complete cases**,
318,942 nodes and 126,243 excluded intervals. FAED admits no UTF‑8. The 33,408
UTF‑8 sequences of DBBI contain C0/C1 controls besides TAB/LF/CR; no
form is common text without those controls. Those bytes were not discarded.

A verifier by counting Unicode value sequences, without importing
the searcher's automata, checked each interval and the masks' coverage.
The searcher recovered 270 known controls, including non-ASCII text,
and passed 270 comparisons with enumeration; both implementations were also
compared with strict decoders on short inputs.

The complete bytes and their hex SHA256 hashes generated **66,816 passwords,
400,896 AES decisions and 33,408 secp256k1 comparisons**. No validated
decipherment nor target key. The 1,487 accepted paddings had at most 56.97%
printable/whitespace ASCII bytes. PyCryptodome and coincurve reproduced
all the decisions, including rejections and comparison with the target's
negation.

This exclusion is conditioned on the specified decimal map and zeroing;
it does not cover another cipher, three or more zeroable letters or another
charset. The lack of ASCII by itself does not explain FAED's previous results.
Do not automatically expand the zeroing: the more flexible model multiplied
DBBI candidates without producing a message. The previous operation remains
unknown. [Report and reproduction](../../_work/utf8_decimal_2026-09-16/REPORT.md).

## Session 2026-09-16 — the prime numbers of the yellow/blue counts

**No final password.** The public query found no new comments
after the last 11/09 item already examined. Naddiseo's fork, pinned at commit
`81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac`, also leaves DBBI and FAED without
solution. [Query scope](../../_work/public_recheck_2026-09-16/REPORT.md).

The inference `9 yellows → 9th prime = 23`, `15 blues → 15th prime = 47`,
assigning the weights to the cells and summing rows/columns, was tested. The
other pixels keep their bits or become zero. The four lists gave 352 decimal
distinct keys, with no coincidences with the keys of the previous 43 lists.

Digital and carried addition/subtraction/Beaufort, all cyclic alignments,
both orders of the fields and of the bytes and all the `g=0/7` choices
gave **16,896 complete cases, 32,740 certificates and zero UTF‑8 outputs**.
An independent counter verified each interval and the masks' coverage,
besides reconstructing the colors, primes, lists and keys.

The lists' direct representations and explicit compositions with the last
words were also checked: **500 pre-images, 1,000 passwords, 6,000
AES decisions and 500 scalars**, with no validated opening nor target key. The 18
paddings did not exceed 49.37% ASCII/whitespace. PyCryptodome and coincurve
reproduced all the decisions, including rejections and point comparisons.

These exclusions do not eliminate the 23/47 weights under other algorithms nor
the color/prime clue in general. Do not automatically expand dictionaries or
values: the missing operation remains unidentified.
[Report and reproduction](../../_work/count_prime_matrix_2026-09-16/REPORT.md).

## Session 2026-09-16 — digit substitution and variable ASCII codes

**No final password.** The round combined two choices previously examined
separately: any bijection `a..i → 1..9` and a concatenation of the decimal
codes of TAB/LF/CR/ASCII 32..126, allowing a letter to also mean
zero per occurrence. It includes both complete fields in both directions.

**13,063,680 models** were decided with coverage of all the masks
and segmentations. **FAED is incompatible with all**; DBBI admits 50,808 models.
An independent arithmetic decoder, walking the permutations in another
order, checked all the decisions and all the counts.

DBBI's count is 1,208,192,544 model/path pairs, not necessarily
distinct texts. No path contains only letters/spaces; all require
at least seven other characters. Only **3,600 entirely
printable paths** exist, and they were all enumerated. The large remainder, with
TAB/LF/CR, was counted and not fully tested as password.

The 3,600 printable sequences generated **7,200 passwords, 43,200 AES decisions and
3,600 scalars**. No validated opening nor match with the prize
key. The 165 paddings had at most 53.16% ASCII/whitespace.
PyCryptodome and coincurve reproduced all the decisions, including failures.

A common encoding of the two fields by this mechanism is excluded
by FAED's result. No general exclusion of DBBI, of grammars
with other characters or of more than one zeroable letter is claimed. No
language classifier was used to decide FAED's impossibility.
[Report and reproduction](../../_work/substituted_codepoints_2026-09-16/REPORT.md).

## Session 2026-09-16 — the origin prime base and base-127 prefixes

**No final password.** The reading of the field in a prime base was
distinguished from the conversion of a decimal integer into that base. The first hypothesis was

was checked for the 51 primes from 11 to 257, both fields and directions and
all nine letters as a possible zero per occurrence. The **1,836 cases** were
entirely rejected under the broad condition of all bytes being in
0..127, controls included. The proof has 3,200 nodes and 2,518 intervals; another
program reconstructed and counted the intervals and checked the full coverage.
No candidates arose for AES or for the prize key.

In the already-researched inverse operation, decimal → base127 with `g=0/7`,
DBBI in both directions necessarily begins with control 1. Inverse FAED contains
fixed controls 23/27; original FAED necessarily begins with `9i` or
`9j`. This excludes the direct textual reading in the first three situations,
but keeps original FAED open with numbers/punctuation. The 177 candidates and
the previous partial search were preserved, without new enumeration.

There is no general exclusion of prime bases, other encodings or mechanisms
with a previous transformation. [Report and reproduction](../../_work/source_prime_radix_2026-09-16/REPORT.md).

## Session 2026-09-16 — Nihilist and the minimum key size

**No final password.** The `matrixsumlist` clue was confronted with an
operation not yet examined in the consulted scripts: the sum of the
text and key coordinates on a 5×5 grid, as in the ACA's Nihilist. The
association is hypothetical; the cipher was not identified as the creator's
method.

In the two-digit form, FAED's 285 pairs require a key period of
at least **277 in the original order or 275 in the inverse**, even allowing
any bijection `a..i → 1..9` and any letter additionally zeroable per
occurrence. All periods 1..285 were decided. Another program
walked all 362,880 bijections per direction and fully reproduced
the viable-map lists; the 22 witnesses of the minimum periods were
re-ciphered. They prove numeric viability, not an original message.

The variant of unreduced sums, written with two or three digits and
concatenated, was examined without even requiring key repetition:
**13,063,680 models, zero valid segmentations** on the complete fields,
with all the maps, zeroable letters and directions. An independent arithmetic
parser confirmed all the automaton's decisions.

There were no password candidates or AES tests in this round. The direct
interpretation with a short key is excluded; other grid dimensions, more
zeroable letters and previous transformations remain outside this scope.
[Report, source and reproduction](../../_work/nihilist_2026-09-16/REPORT.md).

## Session 2026-09-16 — parity of the distances between vectors

**No final password.** DBBI's geometric test was extended to
distances between integer vectors, using `91 = C(14,2)`. In the eight
triangular readings declared, all letters are forced to even values.
Even ignoring any one of the nine letters entirely, the other
eight remain necessarily even. This is incompatible with any
bijection `a..i → 1..9`, which has only four even values available.

The property holds for binary Hamming, Manhattan and squared Euclidean
distance between integer vectors, including with integer weights per
coordinate. Releasing one letter is broader than choosing which of
its occurrences become zero. The proof covers any permutation of the 14
vertices; it does not cover arbitrary permutations of the 91 edges.

**648 certificates for 80 models** were generated. The verifier checked
the edge sums and independently enumerated **655,360 parity assignments**
of the vertices. Controls with known vectors passed.

Without an undetermined letter, even an injective renaming by arbitrary
values would require a dimension of at least 18 for Hamming: there are nine
distinct positive even distances, and there are no vertices compatible with
identical vectors. This excludes the 14×14 binary matrix as the direct source
of those distances, without excluding DBBI as input weights, inner products or
other ciphers. [Report and reproduction](../../_work/dbbi_distance_parity_2026-09-16/REPORT.md).

## Session 2026-09-16 — the matrix sums as pre-image of the possible DBBI hash

**No final password.** The complete pattern of the 64 tokens/16 types of DBBI
was used as a SHA256 restriction, without guessing its substitution by hex.
The 72 parses with two prefixes, in both directions, confirmed only
`b/g` original in that format; both token orders were considered.

The blue/yellow weights were all the pairs of `0`, `1` and primes up to 196,
plus the pairs of prime divisors of the respective RGB integers. The blue
factorization contains 9341, adding two pairs to the finite weight grid. There
were **2,118 pairs and 4,236 matrices**, keeping the non-colored bits or
zeroing them.

Sum lists by rows/columns, their concatenations, interleaving and total,
in two directions and the declared textual/binary representations, produced
**525,468 SHA256 evaluations and 1,050,936 comparisons**. No complete
pattern match. The counts include eventually-equal representations.

An independent verifier reconstructed each matrix and pre-image, computed
the hashes and compared patterns by another mechanism, fully reproducing
the 4,236 evaluation digests. There was no candidate for AES testing.
This eliminates only those pre-images in the DBBI=substituted-hash model;
it does not eliminate other functions of the lists nor confirm that DBBI is a
hash. [Report and reproduction](../../_work/dbbi_matrix_hash_2026-09-16/REPORT.md).

## Session 2026-09-16 — DBBI as FAED's columnar key

**No final password.** A composition absent from the consulted campaigns
was tested: lists derived from DBBI order FAED's columns, and the result
is interpreted as a decimal integer converted into seven-bit bytes.
The previous tests with those lists used Bifid/checkerboard; the columnar
test followed by decimal→bytes used lists of the initial matrix.

DBBI's ten occurrences of `g` received all the 0/7 choices. For
each mask, the literal sequence, four lists of the 7×13/13×7 grids and
three lists of the 14×14 upper triangle were used in both directions.
The 16,384 constructions reduce to **5,694 key patterns**. Included
were columnar transposition with two tie-break criteria and Myszkowski,
ascending/descending orders, direct/inverse operation and FAED reversals.

This generated **250,400 distinct permutations**, with no overlap with those of
FAED's previous columnar test. Each was examined with all nine
letters as an additional zero alias, independently per occurrence:
**2,253,600 complete cases, zero candidates, zero partial cases**.
Consequently, there were no AES or scalar tests in this round.

An independent verifier regenerated all the lists and permutations and
checked the **4,482,213 exclusion certificates**, counting the integers
with valid bytes in the intervals and demonstrating coverage of all the
masks. All the results coincided, with positive controls.

The `g` alias in DBBI, the use of the lists as keys and the final
representation are declared hypotheses. The result does not exclude other
aliases in DBBI, alphabets, routes, double transposition or additional
transformations. [Report and reproduction](../../_work/dbbi_columnar_2026-09-16/REPORT.md).

## Session 2026-09-16 — all the colors' integer weights in a decimal key

**No final password.** The search was expanded from lists with specific
weights to a whole class: blue and yellow receive any
fixed integers; black and white receive, independently, 0 or 1. The
sums of the 14 rows or columns are reduced modulo 10 and used as a
periodic key of decimal addition, subtraction or Beaufort.

Only the remainders of the colors' values influence this operation.
Therefore, the hundred remainder pairs cover even **all the primes,
with no numeric ceiling**. This reduction does not apply to hashes of the
sums or to the concatenation of their complete decimal representations.

The two orders and all the lists' alignments produced 22,038
keys and 60,695 distinct operators. With both fields, their two
directions and any of the nine letters additionally zeroable per
occurrence, there were **2,185,020 complete cases**, none interrupted.

FAED produced no seven-bit bytes. DBBI produced 39 candidates,
all with controls besides TAB/LF/CR and all using `b=0/2`. The two
byte orders generated 78 materials and 156 passwords: **936 AES decisions**,
two paddings without authenticated structure and **356 scalars**, with no hit
on the target public key or its negation.

The verifier reconstructed all the matrices and operators and checked
**4,536,865 certificates**, the masks' coverage and all the candidates.
PyCryptodome and coincurve reproduced all the AES decisions, the two
complete bodies and all the point comparisons. The controls passed.

The result bounds this additive cipher with the declared representation;
other operations of `matrixsumlist` remain open.
[Report and reproduction](../../_work/color_residue_2026-09-16/REPORT.md).

## Session 2026-09-16 — decimal carrying in the color keys

**No final password.** The same 22,038 remainder lists, covering

all the integer weights of blue/yellow and four binary backgrounds, were
used as periodic integers `K` of DBBI's or FAED's width. `C+K`, `C-K` and
`K-C` were examined, both modulo `10^L` and as non-negative integer results.
This covers carrying between places, absent from the previous round.

There were **4,760,208 complete cases**, with both fields, directions and
any of the nine letters additionally zeroable. FAED had no seven-bit
output. DBBI had 55 paths, corresponding to **38 distinct
sequences**, all with unusual controls and with no overlap with the
39 outputs of the round without carrying.

The two byte orders produced 76 materials and 152 passwords: **912
AES decisions**, three paddings without authenticated structure and **342
scalars**, with no match with the target pubkey or its negation. PyCryptodome and
coincurve reproduced all those decisions and all the bodies/points.

The independent verifier reconstructed the keys, split intervals at the
arithmetic boundaries and checked **9,218,926 certificates**, complete
mask coverage and all the candidates. Enumeration controls,
planted messages and intervals with carrying passed.

The result bounds the operations with the sums already reduced modulo 10;
it does not cover concatenating the complete sums nor other representations.
[Report and reproduction](../../_work/color_carry_2026-09-16/REPORT.md).

## Session 2026-09-16 — inner products as DBBI's 91 pairs

**No final password.** A gap in the distance analysis was examined:
DBBI as the inner products between the initial matrix's 14 rows or columns,
including independent weights for blue, yellow, black, white
and the near-white cell. The encoding admits any bijection of the nine
positive digits and one letter additionally zeroable per occurrence.

For non-negative integer weights, the requirement of products at most 9
imposes weights `0..3` on the four repeated colors. The near-white uses `0..9`
when it influences the products and can be represented by zero when
inert. This reduction covers all the family's weights: **5,120 cases,
zero compatible histograms**, even arbitrarily permuting the
91 pairs. The bounds have explicit witnesses in the matrix.

Modulo 10, the five integer weights reduce to one hundred thousand remainder
vectors per orientation. Of the **200,000 cases**, four have compatible
frequencies, all in the columns, with `b` representing zero in 13 of its 25
occurrences. The four vectors and all the bijections are preserved in the
report.

Those candidates were compared with eight triangular orders. All the
**128 cases**, equivalent to 32 graphs with order after deduplication,
fail on the set of color counts incident at each vertex.
That certificate excludes any permutation of the 14 vertices. It does not
exclude an arbitrary, independent permutation of the 91 edges; compatible
frequencies alone do not constitute a decipherment.

Independent verifiers reconstructed all the products by
coordinates, regenerated the bijections and validated each certificate.
Positive and bound controls passed. No text candidate,
AES test or private-key test was produced in this round.
[Report and reproduction](../../_work/dbbi_gram_2026-09-16/REPORT.md).

## Session 2026-09-16 — concatenated fields and spectral primes

**No final password.** Two additional interpretations were examined.

In the first, DBBI and FAED form a single decimal number, in any
order and with independent inversions. Each field admits up to two letters
zeroable per occurrence. The decomposition `A × 10^L + B` allows relaxing
the whole second field into an interval of values.

A proof of **180 trees, 1,274 nodes and 727 certificates**, checked by
an independent counter, excludes all the 32,400 models when the bytes
of the output must be below 128. The second field may even be
any number of the declared length, not just a FAED
or DBBI mask.

For full UTF-8, the prefixes exclude **32,130 models**. 270 remain,
all starting with DBBI and using `b,d` or `b,e` as zeroable letters.
The prefix trees were fully verified. The residual search
was interrupted by cost; its 9,837 complete records were
preserved, with no candidates, but they did not receive complete independent
verification. They do not constitute an additional certified exclusion of
Unicode. [Report of the concatenated fields](../../_work/joined_fields_2026-09-16/REPORT.md).

In the second interpretation, the blue/yellow weights are the 21 pairs of
primes in the conventional ranges 450–495 nm and 570–590 nm. The link with
"Infrared" is a hypothesis, not an instruction confirmed by the creator. The 42
matrices generated 168 lists and 5,880 password materials, including two
readings of `lastwordsbeforearchichoice`.

There were **70,560 AES decisions**: 281 paddings, no authenticated body.
The 5,880 pre-image hashes did not reach the pubkey. All the matrices,
passwords, AES decisions and points were reconstructed with an independent
implementation. On the bodies with accepted padding, 264,375 scalars derived
from hashes and 32-byte windows also did not match the target pubkey
or its negation.
[Report of the wavelengths](../../_work/wavelength_primes_2026-09-16/REPORT.md).

## Session 2026-09-16 — prime frequencies and a signature audit

**No final password.** The spectral hypothesis was extended to integer
frequencies in THz, with exact bounds derived from the same blue and
yellow ranges. The 33 pairs of primes produced 264 lists, 9,240 materials,
18,480 passwords and **110,880 AES decisions**. There were 439 paddings without
authenticated plaintext; the pre-image hashes and 399,509 scalars derived from
the bodies also did not match the target pubkey or its negation.
All the bounds, materials, AES decisions and points received independent
checking. The 15,120 materials of the two spectral rounds also
failed the conditional pattern DBBI = hex hash by substitution.
[Report of the frequencies](../../_work/frequency_primes_2026-09-16/REPORT.md).

The historical test of the `GSMGJH/GSMGBH` OP_RETURNs contained two defects:
an invalid `recid` argument for the coincurve API and the absence of the
`0x20` header of JH. The two transactions' bytes were recovered and their txids
recomputed. The 43 old messages, with the eight headers, produced
688 configurations: 344 recoveries and 344 mathematically impossible branches.
All the recovered signatures were verified by Python/ecdsa and
Node/OpenSSL, with recomputed addresses: **zero matches** in the
declared set. The OP_RETURNs' authorship remains unauthenticated;
the negative does not exclude other messages. The old claims above were
corrected. [Audit and artifacts](../../_work/signature_audit_2026-09-16/REPORT.md).

## Session 2026-09-16 — direct sums with unknown alphabets and order

**No final password.** The exclusion of the 14 decimal sums was expanded
to any bijection of `a..i` with the nine positive digits and up to two
letters additionally zeroable per occurrence. The uniform weights of the
colors are any integers `p,q≥2`, covering all the primes. Black
and white use 0 or 1 independently.

Normalizing the zero aliases preserves the equality between repeated sums.
The largest pair of equal non-overlapping substrings bounds those sums and,
consequently, the weights. Of the 2,944 cases with rows/columns and both the
directions of the fields and lists, **2,896 fail by length and 48 by
segmentation**, with 620 nodes and no survivor. An independent verifier
checked all the bounds and cases, with 4,092 exhaustive routine controls and
24 planted controls.

The extension to **any permutation of the 14 sums** reduces the problem to
736 combinations: 724 fail by length. In the 12 remaining, no
arrangement of equal substrings allows accommodating the repeated groups
in disjoint intervals with sufficient length. Two independent algorithms
enumerated the same placements and validated the negative.

This excludes the direct decimal concatenation in the declared model; it
does not exclude using the sums as a key, other bases or other operations. No
AES or scalar candidate arose in this round.
[Proof, bounds and reproduction](../../_work/symbolic_color_sums_2026-09-16/REPORT.md).

## Session 2026-09-16 — positional prime bases and the tokens' routes

**No final password.** The reading of each row/column as
a number in prime base `r` was examined, with uniform prime blue/yellow
digits `2≤p,q<r` and binary backgrounds. Monotone length bounds cover
arbitrarily large bases. DBBI fails in 14 profiles by length;
in the two remaining, `r=3` and `p=q=2`. Their histograms allow at most
24 or 20 occurrences of a letter, even giving it all the zeros;
DBBI has 25 `b` letters. This excludes those profiles under any bijection
of the digits, order of the 14 sums and field direction. For FAED there are only
necessary bounds, not a complete search. The independent check
reconstructed all the 32 bound sets and the two histograms.
[Report of the positional bases](../../_work/positional_prime_bases_2026-09-16/REPORT.md).

On the other front, FAED was tokenized with the `b,g` prefixes, in both
directions: 451 tokens and 25 types in each case. 11×41 and 41×11 grids, with
rows, columns, alternation, spirals, reflections and inverses, generated 70
routes. After each route, an unknown substitution alphabet was searched.
Three controls of exactly 451 letters were recovered fully.

The 140 real configurations and 280 shuffles received the same effort:
**96,921,451 evaluations**. In both directions, the real score fell between
the two controls' scores. No output formed coherent text. The
independent verifier checked the 420 cases, the routes and 25,502 paths
saved. The alphabet search is heuristic, not a global exclusion.

The 8,120 distinct real texts generated **194,880 AES decisions**, with 816
paddings without authenticated plaintext, and 16,240 scalar hashes without a
hit. Another 723,118 scalars of the bodies also did not match the target pubkey
or its negation. PyCryptodome and coincurve reproduced all the declared
decisions, bodies and comparisons. The historical control of 387 letters,
previously described as having 451, was corrected above.
[Report of the token routes](../../_work/checkerboard_token_routes_2026-09-16/REPORT.md).

## Session 2026-09-16 — optional null symbols and zeros

**No final password.** The interpretation of "zeroed out" as removal,
not confirmed by the creator, was tested in three decimal models with
`a=1,…,i=9`, on both fields and directions. Each occurrence of the chosen
letter can be kept/removed (36 cases) or kept/zeroed/removed (36 cases).
A third family has one letter always zero and another removable, covering
the 72 distinct choices for each field/direction (288 cases).

The search groups by the number of removals and uses exact suffix extremes.
All the **360 cases** were completed: **62,687 nodes, 40,802 certificates
and 13,580 roots**. The independent verifier redid the extremes with strings,
counted seven-bit integers in the intervals and checked complete coverage
of the masks, including shared states. Exhaustive controls of the
counter and the extremes, plus planted messages, passed.

FAED had no seven-bit output. DBBI had **22 outputs**, only in the
original direction with `b` able to be 2, zero or removal; all contain
unusual controls. The two byte orders generated 44 materials and
88 passwords: **528 AES decisions**, two paddings without authenticated
plaintext, and 352 scalars with no match with the target pubkey or its
negation. PyCryptodome and coincurve checked the materials, decisions,
bodies and points.

The negative does not cover different alphabets, several removable letters,
full Unicode or a removable letter with another independently
zeroable one. [Models, proofs and reproduction](../../_work/optional_null_decimal_2026-09-16/REPORT.md).

## Session 2026-09-16 — the EBCDIC 1141 clue in the decimal readings

**No final password.** The phase-3.2 reference to EBCDIC 1141 motivated
checking a limitation of the ASCII tests. The table was obtained in .NET;
its 98 bytes for ASCII 32–126 and TAB/LF/CR match the cp273 implementation
of Python. The two differences outside that repertoire were recorded.
Reapplying the clue to SalPhaseIon remains a hypothesis.

Each reading covers DBBI/FAED in both directions, `a=1,…,i=9` with up to two
zeroable letters, and all the bijections to `1..9` with one zeroable letter.
As a complete decimal integer, **13,063,864 configurations** and 19,018,074
nodes produced no bytes entirely belonging to the EBCDIC repertoire.
The result is invariant under the byte order. An independent counter
of allowed integers confirmed all the cases and nodes.

Two additional readings concatenate each byte's decimal codes:
minimal codes or always padded to three digits. Their
**26,127,728 cases** had no complete segmentation. Another algorithm,
based on code boundaries and numeric tables, confirmed the coverage
and the negative. Exhaustive controls of the routines and planted messages
passed.

There was no candidate for AES. The tests do not exclude EBCDIC with other
characters, additional transformations or the zero models outside the scope.
[Results, sources and reproduction](../../_work/ebcdic_decimal_2026-09-16/REPORT.md).

## Session 2026-09-16 — exact masks and words in the checkerboard

**No final password.** The low recovery of the previous controls was
investigated: even with the true alphabet, the best quadgram path
can contain incorrect words. The new search optimizes the mask at each
alphabet proposal and then uses a Telegram-independent vocabulary
to simultaneously optimize words, boundaries and zeros. The alphabet is
refined over up to twenty complete rounds of swaps between positions.

Of the three old controls, two were recovered fully; the third
ended nine edits away from the correct text. Three crops with exactly 570
symbols had distances 0, 7 and 274. Therefore, there is still an important
recovery failure; the method remains heuristic for the alphabet.
The independent verifier checked 12 small models over 303 masks,
184 outputs with words, 376 quadgram paths and 18 optima with
a fixed alphabet. The known phase-3.2 message was also recovered
exactly when its alphabet was given to the word decoder.

A campaign of 180 configurations was started: 45 pairs of prefixes,
two directions, real FAED and one shuffle, with the same parameters.
The 90 real cases were already checked: 4,745 outputs with words, 4,986 paths
of quadgrams and 314 optima for fixed alphabets, including the calibration.
The 10,330 distinct texts generated **247,920 AES decisions**, with 954
paddings without an authenticated message, and **919,404 scalars**, with no
match with the target pubkey or its negation. PyCryptodome and coincurve
reproduced all the candidates, decisions, bodies, scalars and points.

The whole campaign finished with output 0. There were 2,261,344 quadgram
evaluations and 1,041,193 word ones. The complete check validated 9,468
outputs with words, 9,459 quadgram paths and 610 optima for fixed alphabets,
including the calibration. The shuffle beat the real score in both directions;
no output formed a coherent message. There is no process of this round active.
[Calibration, results and limits](../../_work/checkerboard_exact_mask_2026-09-16/REPORT.md).

## Session 2026-09-16 — compressed headers with unknown digits

**No final password.** DBBI and FAED, in both directions, were treated as
decimal integers with any bijection `a..i → 1..9` and optional zero
occurrences for up to two letters. The minimal bytes, from the most
significant to the least significant, would have to begin with a file's
signature.

All the **1,104 cases**, covering six formats, were checked by an
independent verifier of intervals, witnesses and certificates: 7,460
intervals and 28,281 nodes. GZIP/DEFLATE, ZIP, bzip2, XZ and 7z are not
compatible in that model. Zlib has 110 header-compatible cases, which does
not prove the existence of a valid stream.
[Scope, proofs and formats](../../_work/substituted_format_headers_2026-09-16/REPORT.md).

For zlib **without zeros and without a prior dictionary**, the nine remaining
intervals were rejected in 1,391 nodes. An independent enumeration in Python
checked the **1,451,520 configurations** of the four fields/directions and of
all the bijections. The 1,320 integers with a compatible header failed at
decompression.

The expansion with up to two zeroable letters remained **inconclusive**. Twelve
intervals reached 100,000 nodes each, with no solution and 502 pending states;
another 534 were not fully searched. The execution was interrupted,
preserving the records. An independent implementation checked the coverage,
the extremes and the 599,978 certificates of those twelve intervals, including
599,846 zlib decisions. That verification does not close the pending states.
There is no active zlib process nor a negative conclusion for the model with
zeros. [Completed pilot and interrupted expansion](../../_work/substituted_zlib_2026-09-16/REPORT.md).

## Session 2026-09-16 — closing the positional reading of FAED

**No final password.** The necessary bounds of the prime bases, recorded
previously, were completed by a proof of the decimal prefixes. Each
row/column is worth `A(r)·B + C(r)·Y + D(r)`. Fixing one color's prime and
varying the other over all its primes delimits an interval. Common leading
digits that contradict the symbol bijection reject the whole interval.

In the original or inverse order of the rows/columns, the 13,950 cases of
profile, base and first line produced **54,620,160 certificates**. All were
checked independently, including the bounds that cover bases with no
arbitrary ceiling. No case remained compatible. The implementation went
through 3,072 small models and 96 planted numbers.
[Proof of the prefixes](../../_work/positional_prime_prefix_2026-09-16/REPORT.md).

The extension to **any permutation of the 14 numbers** examined the other
twelve first-line possibilities, besides the two already rejected. Their
83,700 additional cases gave 327,720,907 per-interval rejections. Only
53 intervals required resolving the other color's value: of 108,710
assignments, 3,861 failed on the first number and 103,693 on the total
length. In the 1,156 remaining cases, all 13 second-line possibilities
contradicted FAED. No order of the rest can repair those contradictions.

Another implementation checked all the certificates, assignments and trees;
sixteen controls of planted orders also passed. The two searches and
their verifiers finished with output 0. There are no processes or pending
cases of this round, nor a candidate for AES.

The negative keeps explicit premises: a uniform prime base, the colors'
prime digits below the base, 0/1 weights for black/white, a uniform internal
orientation and minimal decimal concatenation. It covers both field
directions, any bijection of the positive digits and up to two zeroable
letters. It does not cover colors outside the base, transpositions within
each number or previous transformations.
[Free order, results and verification](../../_work/positional_prime_order_2026-09-16/REPORT.md).

## Session 2026-09-16 — RSA and the colors' prime factors

**No final password.** `p·q` moduli with distinct prime factors of the two
RGB numbers were tested, including the factor 2 as a relaxation, and
all the invertible classes of exponents. The per-character reading covers
ASCII 32–126, TAB/LF/CR, minimal or padded decimal, `a=1,…,i=9`, up to
two zeroable letters per occurrence and both directions of DBBI/FAED.
Its **9,661,104 models** have no complete path. Another implementation
checked all the decisions; Python also checked 2,572,060 codes and
their inversions. [Domain and proofs](../../_work/rsa_color_blocks_2026-09-16/REPORT.md).

The extension to multi-byte blocks included the pair `47,23`, derived
from the 15/9 counts of colored cells. Its **9,742,064 models** have
9,924 compatibilities by the ASCII repertoire, of which 4,068 admit
only printable characters and none admits only letters/spaces.
On the moduli with two selected odd primes, the only ten
compatibilities belong to DBBI with an identity-class exponent.
All the eleven compatible FAED models use `9341·2`.

The remaining paths are numerous and do not constitute a decipherment.
All the decisions, counts, lengths and 9,924 witnesses were
checked independently. [Multi-byte blocks](../../_work/rsa_color_multibyte_2026-09-16/REPORT.md).

An exact filter of all those paths rejected the key formats
hexadecimal, with or without `0x`, and the 51/52-character WIF, in BE/LE per
block: **79,392 decisions** checked. With uniform sizes and a possibly
smaller final block, only two-byte blocks remained compatible,
in 8,058 DBBI models and six FAED ones.

The selection bounded by minimum counts of controls and characters
outside letters/spaces produced **51,335 distinct texts**. The 616,020
AES tests of direct texts and their hashes, on the three blobs with SHA256/MD5,
were reproduced in PyCryptodome. The 2,421 accepted paddings produced no
recognizable text; the largest printable fraction was 58.23%. The 2,389,116
derived scalars were compared with the prize's public key by
libsecp256k1, with no match or matching negation.

The format negatives are exact within the domain; the password tests
are a sample, not an exclusion of all possible texts. All the
processes of the round finished with output 0.
[Candidates, tests and checks](../../_work/rsa_color_candidates_2026-09-16/REPORT.md).

## Session 2026-09-16 — unknown digits and a product of primes

**No final password.** The per-character RSA search was expanded to any
bijection of `a,…,i` onto `1,…,9` and up to two zeroable letters per
occurrence. All the 211,784 models with letters/spaces-only output were
excluded and checked. For ASCII/TAB/LF/CR, this round's final state is
**211,666 checked negatives, 58 compatibilities and 60 inconclusive cases**.
No process remains active; the inconclusive cases are preserved.

An independent proof of the search resolved FAED's reading in decimal
pairs below 74: the letters of the digits 8 and 9 need to consume the
two zero possibilities; the letter of 7 could have at most five
neighbors, but all have at least seven. The contradiction holds in both the
directions and for any exponent or plaintext repertoire.

The 71 saved witnesses gave 57 distinct texts: **684 AES decisions**,
one padding without recognizable text and 212 secp256k1 comparisons,
without a hit. The tests were reproduced independently. That check confirms
the recorded results, but it does not eliminate other paths of the compatible
models. [Scope, states and evidence](../../_work/rsa_substituted_digits_2026-09-16/REPORT.md).

Another hypothesis interprets the matrix as the exponents of the first 196
primes: black/white exponents at 0/1, blue/yellow as two uniform primes >=2.
The resulting integer would be the complete decimal field. The 32 routes of
rows, alternating rows and spirals, with reflections/rotations/reversals, give
256 cases with the backgrounds and fields. Exact integer bounds cover all the
prime exponents that could fit, without an arbitrary search ceiling.

DBBI has no pairs with the right length. FAED has eleven combinations
compatible by length; all 22 direct/inverse readings
contradict the symbol bijection or the allowed zeros. The products,
bounds, routes and contradictions were checked in another implementation.
There is no AES candidate nor pending case in that model.
[The matrix's prime product](../../_work/prime_product_matrix_2026-09-16/REPORT.md).

## Session 2026-09-16 — closing the FAED/base-127 search

**No final password.** The partial search recorded on 11/09 was completed.
The model keeps `a=1,…,i=9`, each `g` as 0/7 per occurrence, the decimal
integer complete and its minimal representation in base 127, with digits
restricted to TAB/LF/CR/ASCII 32–126. There are no cuts or additional maps.

An implementation that reuses fixed prefixes generated the proof of the whole
domain: **4,176,355 nodes, 2,087,990 rejected intervals and exactly 188
outputs**, covering all the `2^107` masks. Another program used exact
per-interval string counting to verify all the nodes, the coverage and
the candidates. The producer has 1,600 control intervals, eighteen mask
cases and three planted texts; the verifier has a thousand controls.

The 177 old candidates were recovered byte for byte; the eleven new
ones come after the previous checkpoint. The historical files were
preserved. The 44 new text forms and 88 passwords gave **528 AES
decisions**, five paddings without a validated result and 16,276 scalar
comparisons, with no match with the public key or its negation.
PyCryptodome and libsecp256k1 reproduced the tests.

With the previous round, the 188 outputs had **1,504 distinct passwords and
9,024 AES decisions**, with no authenticated opening. That result closes the
model's enumeration, not all the ways of interpreting the clues.

The direct decimal conversion into base 128 also fails the textual
repertoire: the first code is fixed at 1 in both DBBI directions, 6 in
original FAED and 4 in inverse FAED. There was no removal of those controls
nor shift of the bits' start. All the processes finished; **FAED/base127 has
no more pending masks** in this hypothesis.
[Proof, candidates and checks](../../_work/radix127_completion_2026-09-16/REPORT.md).

## Session 2026-09-16 — primes as character codes

**No final password.** Ten tables of primes indexed by letters or
ASCII codes, two directions, two decimal formats and three digit/zero
rules resulted in 240 models: 238 exclusions and two
compatibilities, all checked independently. There is no bounded
pending case. Only DBBI accepts `A=2, B=3,...`, space=0, with an unknown
map.

The exception was exhausted over **52,254,720 configurations** of bijections,
zeroable pairs and fields/directions. There are 498 compatible configurations
in original DBBI, 42 in inverse DBBI and none in FAED. Another automaton, with
reverted codes, reproduced all the decisions, counts and witnesses.

No complete path passes the declared Norvig-corpus word filter. This does not
exclude space-free text, names, other languages or another ciphered layer. The
sample of 530 distinct witnesses had 25,440 AES decisions, 106 paddings
without an authenticated result and 234,488 secp256k1 comparisons
without a hit; everything was reproduced with PyCryptodome/coincurve. The
remaining paths of the compatible models were not tested as passwords.
[Model, bounds and evidence](../../_work/prime_codepoints_2026-09-16/REPORT.md).

## Session 2026-09-16 — conclusion of the sixty bounded RSA cases

**No final password.** The sixty inconclusive cases of the RSA round
with unknown digits were completed: 58 incompatible and two
compatible. Automata representing all the cuts and zeros examined
**653,184,000 configurations**. Another implementation reverted codes and
sources, redid the powers and reproduced all the decisions. The old records
remain preserved, with a link to the updated state.

The final classification of that family's 423,568 models is: **423,508
excluded and checked, 60 compatible, none inconclusive**. The
compatible ones are 59 from DBBI and one from FAED. The latter uses
n=74/e=7, minimal decimal and inverse FAED; its 24 configurations admit many
paths, but all contain at least nine TAB/LF/CR and 363 characters.
Thus, no FAED model of that family generates only ASCII 32–126.

The new DBBI compatibility, n=362/e=133, has three maps and exactly
360 paths, all enumerated and checked. With FAED's declared witnesses and
optimal outputs, 465 distinct texts were authenticated:
**26,640 AES decisions**, 126 paddings without validation and **391,340
scalars**, with no match with the prize. PyCryptodome/coincurve reproduced
everything. FAED's remaining paths were not tested as passwords.

There is no process of this round running. The close-out holds for the
declared moduli, codes and rules, without excluding other ciphers or
providing the final key.
[Proof and updated state](../../_work/rsa_pending_dfa_2026-09-16/REPORT.md).

## Session 2026-09-16 — per-character codes with no zeroable-letter limit

**No final password.** The limit of two zeroable letters was removed:

any occurrence of the nine letters may be zero or its positive
digit, with all the 9! bijections. Thirteen prime/ASCII tables,
two formats and four fields/directions gave **37,739,520 decisions**,
reproduced by a second automaton. Of the 104 models, 95 are incompatible.
FAED does not admit the declared ASCII codes even in this expansion.

The exception A=2,...,Z=101 with space=0 admits outputs made only of spaces.
An additional search, checked in the reverse direction, shows that FAED needs
**at least five zeroable letters** in the minimal decimal. The three- and
four-letter combinations gave 152,409,600 additional negatives; re-encoded
witnesses prove existence with five. For three padded digits,
a proof by position pairs forces all nine letters to be
zeroable. These results bound compatibility; they do not recover text.

DBBI's 3,600 printable maps were counted exactly, but their
paths were not fully enumerated. No complete text fits
the five declared 32-byte key formats (direct or Base64).
Word filters produced 107 selected candidates: **4,644
AES decisions**, twelve paddings without validation and **19,562
secp256k1 comparisons**, without a hit. PyCryptodome/coincurve reproduced
everything. The remaining paths remain unauthenticated.
[Scope, proofs and samples](../../_work/unbounded_zero_codepoints_2026-09-16/REPORT.md).

## Session 2026-09-16 — the colors' factors and sum lists

**No final password.** The review of the sources keeps colors, primes,
`matrixsumlist` and the last words as clues, without a confirmed formula.
The choice of prime factors of three values of each color was tested:
the sum of the hex digits, the R+G+B sum and the RGB integer. The colors were
checked in the preserved PNG of the restored domain.

The 14 pairs of factors, two backgrounds and explicit row/column orders
gave 280 lists. Six declared serializations and compositions with the two
already-fixed clauses produced **8,370 materials, 16,740 passwords and
100,440 AES decisions**. There were 411 paddings without an authenticated
result and **455,646 scalar comparisons** without a hit. Another
implementation regenerated all the materials; PyCryptodome/coincurve
reproduced the tests.

Old claims in the README that promoted equalities and fragments of the
unauthenticated chain to confirmed clues were also corrected.
The historical results were preserved with their limits.
[Rules, factors and checks](../../_work/color_factor_sums_2026-09-16/REPORT.md).

## Session 2026-09-16 — the prime ASCII values of the initial URL

**No final password.** A distinct interpretation of the prime positions
was tested: selecting by the primality of the ASCII values of the URL the
image decodes, reinserting those values into the colored cells or zeroing
unselected bytes and computing sum lists. The link between colored
cells and bytes is verifiable; the operation is a solver hypothesis.

Nine matrices, 90 lists and fixed compositions with the two last-words
clauses generated 1,625 materials and **3,250 passwords**. **19,500 AES
decisions** were checked, with 80 paddings without validation, and **3,250
scalars** without a hit on the prize. Another implementation reconstructed
the spiral and all the materials; PyCryptodome and coincurve confirmed the
results. [Derivation, scope and check](../../_work/url_prime_reinsertion_2026-09-16/REPORT.md).

The next-stage plan was also updated to reflect the FAED/base127
close-out: 188 candidates, with no pending masks. There is no process
of this round running; the transformation that yields the password remains
unidentified.

## Session 2026-09-16 — Brotli and Zstandard headers

**No password or content recovered.** The original decimal conversion,
with each `g` independently 0/7, was examined as a complete Brotli
stream. DBBI in both directions and original FAED were excluded by
invalid prefixes: original FAED's tree ends at 275 nodes,
covering all the `2^107` masks. Inverted FAED reached the limit of
200,000 nodes and keeps 97 pending branches; it was not declared
impossible.

Python reconstructed the bounds and coverage of all the certificates and
re-examined them via Brotli in stream mode. The two APIs use the same
decompression library; the arithmetic check is independent.
A reading of the bits without that library confirmed the five certificates
of DBBI. Forty-two short constructions had their result sets compared with
full enumeration, including positive controls.

The Zstandard headers and skippable frames also contradict the fixed
prefixes in the four cases. This does not cover headerless data or other
transformations. There is no process of this round running.
[Scope, results and pending items](../../_work/brotli_decimal_2026-09-16/REPORT.md).

## Session 2026-09-16 — the decimal integer with no zeroable-letter limit

**No final password.** The reading of the whole decimal field was expanded
to allow any occurrence of any letter to be zero or its
value `a=1,...,i=9`. Twenty models, with five textual repertoires in two
fields and directions, finished entirely. The repertoires and their
limitations are in the
[report](../../_work/unbounded_zero_integer_2026-09-16/REPORT.md).

The 18,215 certificates cover `2^91` choices in each DBBI case and `2^570`
in each FAED case. Another implementation counted the admitted integers in
each interval and checked coverage and candidates. The union has 42 outputs
of up to 15 bytes; all need to zero occurrences of the nine letters and
long prefixes. There is no sum list or complete hash in those candidates.
Their declared compositions gave 2,808 AES decisions and 468 scalars,
with no validated result, with a PyCryptodome/coincurve check.

Two pilots of broader repertoire on original FAED remain partial:
printable ASCII/TAB/LF/CR and lowercase/punctuation with digits. Their 26,562
found candidates generated 318,744 AES decisions and 53,124 scalars,
also checked and without a hit. This does not exhaust the pending masks.
There is no process of this round running.

## Session 2026-09-16 — the zeroable integer with word restrictions

**No final password.** The decimal integer's conversion with all the
occurrences zeroable was examined with two vocabularies and two case
rules. Each maximal letter sequence must be a corpus entry;
digits and explicit punctuation separate those sequences. The corpus also
contains acronyms and abbreviations, so that filter does not prove coherent
language.

Ten of the sixteen models finished: DBBI's eight and FAED's two with
the higher-count vocabulary and per-word case. The two continuations
run in this round finished; six other FAED models remain
partial. The current states have 2,754,072 certificates, including pending
masks. Another implementation reconstructed the vocabularies and verified
intervals, coverage and candidates, without reusing the successor algorithm.

The found lists have 100,404 distinct outputs. In the direct and
hex SHA256 forms, they generated 200,808 passwords, **1,204,848 AES
decisions** and **200,808 scalar comparisons**, with no authenticated result.
PyCryptodome and coincurve reproduced all the decisions. The forms with
additional clauses and the still-pending branches were not exhausted.

[Specification, current results and checks](../../_work/unbounded_integer_words_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — the fields' sums in rectangular tables

**No final password.** The literal reading of the fields as tables was
examined in all the exact rectangular dimensions: 12 DBBI partitions and
84 FAED ones, row/column sums and both directions. Each model allows
zeroing occurrences of one chosen letter among the nine, keeping `a=1..i=9`.

There are 2,592 structural models. All the 864 that interpret the sums as
`A=2,...,Z=101`, with zero=space, fail before the lexical filter. A1Z26
also fails on DBBI. 302 models with non-empty ASCII/A1Z26 domains remain.

Two vocabularies and rules with separated or concatenated words gave
10,368 complete cases and 490 compatible ones, with 355 best distinct texts.
An additional quadgram optimization, without requiring the dictionary,
selected one output per non-empty domain. Controls and independent
implementations confirmed the partitions, sums, counts and optimal scores.

The selected texts, numeric lists, compositions with the last words
and declared normalizations generated **35,328 distinct passwords**, with no
validated opening nor hit on the public key. PyCryptodome/coincurve reproduced
the decisions. The compatible paths were not all authenticated; the
result does not exclude other readings of `matrixsumlist`.

[Models, controls and results](../../_work/matrix_sum_words_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — DBBI as a scalar with hidden zeros

**No final password.** The interpretation of the complete DBBI
field as the decimal integer `a=1..i=9`, with occurrences of up to two
letters independently zeroable, in both directions, reduced by the secp256k1
order `n` or prime `p`, was exhausted. No valid scalar matched the
prize's public key or its negation.

The 144 models sum 35,538,237,967,872 binary choices, with
overlaps. A search split into two halves covered that space
using 20,499,712 table records and 31,374,048 point queries.
Those counts do not represent distinct keys or AES passwords tested.

An independent binary-tree enumeration reproduced the counts,

the fingerprints of all the records and the absence of matches.
It shares libsecp256k1 with the producer. Separately, Node/OpenSSL
and JavaScript affine addition checked all the 7,452 preserved samples.
The planted controls include collisions, carries and invalid scalars.

The hypothesis is not an instruction confirmed by the creator. The negative
does not cover three or more zeroable letters, FAED, hashing, another digit
map or additional transformations. SMALL, COSMIC and TAIL32 remain without
an authenticated opening.

[Specification, method, controls and checks](../../_work/dbbi_curve_zero_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — filling the zeros and applying the colors' primes

**No final password.** The audit confirmed that the URL's 192 bits
have 91 zeros and 101 ones; the complete matrix has 95 zeros. The only
incorrect bit of the historical matrix is at spiral index 193. The
note that also rejected the valid count of 91 zeros was corrected; the old
DBBI distribution outside the center is not invalidated by that error.

The combination of filling those zeros with DBBI and substituting
blue/yellow with the 14 already-declared RGB prime-factor pairs was tested,
preserving or zeroing the near-white. The 56 matrices generated 560 lists,
16,800 pre-images, 33,600 passwords and 201,600 AES decisions, with no
authenticated opening. All the results were reproduced by an independent
implementation; 34,351 scalars also did not match the prize's key.

The lists as repeated decimal keys of FAED gave 249,408 complete cases,
all incompatible with UTF-8 in the specified models.
The 552,652 certificates and the coverage of all the `g→0/7` choices were
checked. The result does not exclude other operations of `matrixsumlist`.

[Formulas, audit, results and limits](../../_work/zero_cells_prime_sums_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — the MP3's metadata and unallocated areas

**No final password.** The two preserved MP3 files are identical.
The ID3 block contains only the Logic Pro X version, `iTunNORM` and
`iTunSMPB`, followed by 3,815 zero bytes. There are 199 continuous frames,
with no attached bytes. FFprobe checked all the bounds, and FFmpeg decoded
all the frames.

The headers' and side info's private bits are zero. The 179 bytes of
MPEG padding follow exactly the `44/49` size compensation, phase 43.
The audio lengths declare 199 unallocated regions, totaling
121,875 bits: all zero. Another implementation reproduced that count and
all the bounds, lengths and backpointers; six deliberate-corruption
controls verified the change detection.

That audit obtained no other message besides `HASHTHETEXT`, already known,
nor a new grounded AES candidate. It does not exclude steganography in the
coefficients or other transformations of the signal. The old characterization
of Decentraland as entirely closed was corrected.

[Source, reproduction, results and limits](../../_work/mp3_container_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — the decimal sums of the seven rings

**No final password.** The first phase's spiral motivated testing the seven
concentric rings as a sum list. The direct reading of DBBI/FAED
as that list was excluded for all the integer blue/yellow
weights `p,q ≥ 2`, including all the primes, with no arbitrary search
ceiling.

The model keeps `a=1,…,i=9`, allows up to two letters to also represent
zero per occurrence, both directions of the fields and the list, and four
0/1 treatments of the non-colored bits. There are 1,472 models: 1,144 fail
on the constant center; the others admit 64,756 length separations.
None produces the six remaining sums. The length bounds are
derived from the ratios between the rings' linear expressions.

Another program reconstructed the geometry and all the separations. Testing
only the weights' remainders, it rejected 64,749 cases modulo 10 and the
remaining seven modulo 100. Twenty planted controls and twelve exhaustive
comparisons passed on the producer; twenty controls passed on the verifier.
There was no candidate for AES. The result does not exclude other functions
of the rings or other character maps.

[Hypothesis, proof, controls and reproduction](../../_work/ring_sum_decimal_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — the bases 29/31/37 as letter alphabets

**No final password.** The complete decimal integer was tested with
`a=1,…,i=9`, all the `g→0/7` choices, both directions, and six explicit
alphabets in the bases 29/31/37. This differs from interpreting the digits as
ASCII codes. Requiring separated words from the 333,296-entry corpus,
all the 24 models were excluded, with 39 intervals checked by
another algorithm and the 12,288 DBBI masks also enumerated directly.

The extension to concatenated words uses 26,264 higher-count entries.
It finished 19 of 24 models and found 35,965 distinct texts. Five FAED
remain partial. All the candidates were re-encoded and checked
by independent segmentation; the masks' coverage was checked,
but the partial models' internal exclusions were not certified
independently. Acronyms and abbreviations explain why compatibility
with that vocabulary is not proof of a readable message.

The declared forms gave 287,712 password cases, 1,726,272 AES decisions
and 6,644 paddings, with no authenticated opening. PyCryptodome reproduced all
the decisions and the bodies. With coincurve, 294,356 scalar hashes also
did not match the prize or its negation. No exclusion was claimed
of the still-unknown candidates in the five partial models.

[Alphabets, grammars, coverage, controls and results](../../_work/prime_alphabet_words_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — language scoring in the partial prime bases

**No final password.** The five partial FAED models in bases 29/31
were examined by a search that keeps 1,024 `g→0/7` masks per
step, scoring the already-fixed prefix in the output base. That search does
not require the previous vocabulary and is not exhaustive.

Eight known messages were recovered fully: seven in
first place, one in second. On the five real entries, the best
quadgram averages ranged from −6.397 to −6.244; on the five shuffled
comparisons, from −6.402 to −6.227. The controls ranged from −4.259 to −4.076.
The complete real texts still have no identified coherent message.
One shuffled comparison per model provides no statistical significance.

The 5,120 retained real candidates, all absent from the previous lexical
list, generated 40,960 password cases and 245,760 AES decisions, with no
authenticated opening. Another implementation reproduced all the decisions;
41,942 scalar hashes also did not reach the prize or its negation. The
calibrations' and shuffled comparisons' candidates did not enter the AES
tests.

The reconstruction and scores of all the 18,432 final candidates
of the 18 runs were checked, plus 704 assignments in twelve small exhaustive
controls. This does not prove the global optimum. The five previous models
remain partial and were not resumed by the lexical search.

[Algorithm, controls, comparison, authentication and limits](../../_work/prime_radix_beam_2026-09-16/REPORT.md).
There is no process of this round running.

## Session 2026-09-16 — the titles' capitalization masks

The six examined HTML copies preserve `SalPhaseIon` (capitals at
1,4,9) and `Cosmic Duality` (1,8, counting the space). The match with
squares and cubes is an observation, without confirmation as an instruction.

The masks of those positions and of the titles' periodic capitalization
generated 224 DBBI/FAED transformations, 3,200 materials and 6,400 password
cases. The 38,400 AES decisions were fully reproduced by another
implementation. No coherent output or prize key was obtained;
6,554 scalars also did not match the public point or its negation.

[Sources, finite family, controls and limits](../../_work/title_position_masks_2026-09-16/REPORT.md).

## Session 2026-09-17 — diagonal sums with an unknown alphabet

**No final password.** The reading of DBBI/FAED as the decimal
concatenation of diagonal sums was tested directly, without using words
extracted by community recipes as the target. Included were the two diagonal
directions, with and without continuation at the opposite edge, integer
blue/yellow weights `>=2`, binary 0/1 backgrounds, an unknown bijection of
the non-zero digits and up to two letters that can also represent zero.

All the 128 models finished. The length and constant-diagonal
restrictions leave 542 partitions, but none admits the sums'
arithmetic. Another implementation reconstructed the geometry and the
partitions: 42 remainder pairs survive modulo 10 and none modulo 100.
Both programs recovered the 48 planted controls.

The conclusion covers the weights with no arbitrary ceiling, therefore also
the primes, but only the declared orders and representations. No AES password
was generated; the meaning of `matrixsumlist` remains unknown.

[Model, demonstration, controls and reproduction](../../_work/diagonal_sum_inverse_2026-09-17/REPORT.md).

## Session 2026-09-17 — community frontier refuted, nine new families and the oracle correction

**No final password; prize intact** (1.25635374 BTC, 126 tx). The attacked
data was checked byte for byte against the live page (`Last-Modified`
2026-08-15, unchanged).

**The community claims of Jul–Sep/2026 (issues #99/#108/#110/#111)
fall.** #108 ("two typos in the SMALL blob") is refuted with character
precision: the page **already** has `J` at position 18 and `s` at 51 and
**already** has the
salt `3ab585348552415d` that the issue calls corrected; the "decrypt" is the
known Chain1 (EVP-MD5 only, pad `0x01`, ASCII 0.38). #111's 2432 B `gros` is
not reproducible (2432 is the size of phase 3.2's **ciphertext**; no blob
generates a plaintext of that size), so FirstHalf/BetterHalf/`Reduction` have
no anchoring. #110/#99 operate on the unauthenticated chain's cosmic. Script:
`solver/verify_community_claims_2026_09.py`.

**Round 1 (6 agents + critic, ~17.1 M AES + 6 M privkey, 0 hits):** TAIL32 by
board (the phrase "sad board… as wide as the first one seen" is
self-descriptive of the 3.2.2 board); the `faed`'s 256-bit selection (closed on
the privkey arm); color as a selector over `dbbi` at primes (24 = 24);
the yin-yang/"Infrared" inversion; the "our first hint is your last command"
grammar; "seven intertwined" (concatenation, XOR, chained and interlaced). The
critic calibrated the noise with 720 k random passwords: a padding z between
−1.2 and +2.1 and `printable` ≤ 0.60 are what is expected by chance; all the
best results fell within that.

**Round 2 (3 agents + critic, 0 hits):**
- **The CT × historical corpus montage — REFUTED with complete coverage.**
  120 permutations of the 5 blocks × crossed salt SMALL↔TAIL32 × 2 KDF ×
  1,272,149 forms of the regenerated corpus (466,310 base passwords, identical
  to 2026-09-02) = 1.22 billion logical tests (203.5 M padding checks; 12.75 M
  montages deciphered; 339.5 M privkey windows). The control recovers the exact
  order on the shuffled phase 2. The critic went further with a **per-block**
  oracle, agnostic to IV/order/padding: 10,177,192 key×CT pairs, **0** with
  ≥ 2 clean blocks (7e-5 expected). The ~700 k historical negatives are
  **password** negatives; the `enter` between the base64 lines is not a
  reordering mark.
- The colors' numbers (479/484 and derivatives) as width/rotation/decimation
  and cell 163 as a pointer (symbols and bits), plus 15 URL variants with the
  blue bits zeroed: negative, within the 100-replica null.
- Re-execution of the 6 families with the extended oracle: the 66,945
  plaintexts with valid padding (counts identical to round 1) + the 9,967
  historical ones of 2026-09-02 swept for `Salted__`/`U2FsdGVk` at any offset,
  pure base64, privkey over 33 M windows, hex64/WIF and `sha256(plaintext)`:
  **0** on everything. "SIXTEEN ENCRYPTIONS" as nested encryption with a
  header is closed.

**New fact (the only one):** `#FEFEFE` is a **whole cell** (25×25 px) at (7,4)
= spiral index 163 = byte 20, bit 3 of the URL — the image has 25 marks, not
24; it weakens the "24 primes < 91" pairing. As a pointer it is already
closed.

**Corrected kit (`gsmg_common.py`):** `nested_blob()` in `semantic()` (0 false
positives in 200 k), `try_password_all()` sweeps the privkey at every valid
padding and returns the plaintext in `hex`, `checkerboard_encode()` (its
inverse validated against the 3.2.2's 149 digits). Decisive scripts in
`solver/ct_montage_attack.py`, `ct_montage_corpus_collect.py`,
`ct_blockscan_oracle.py`.

**Left out, declared:** round-1 candidates (~17 M, not logged) × montage with
the blockscan (~10 min, low priority); the AES arm of the 256-bit selection;
P(16,7) of the b/g tokens (0.4% covered); nested encryption with `-nosalt`
(untestable by construction).

Nine consecutive negative families with a matched null and independent
adversarial verification: the stopping rule is satisfied with room to spare.
Only new password input moves the frontier.
[Complete report, tables and artifacts](../../_work/frontier_2026-09-17/REPORT.md).

**Addendum (same session) — `dbbi` as a hex private key: the 16! bijections
exhausted, 0 hits.** `dbbi`'s 64 `b/g` tokens (16 types) were treated as the
64 hex digits of a "Regular Bitcoin Private key" under an unknown bijection.
Since `d = Σ π(t)·W_t (mod n)`, a meet-in-the-middle on the curve (A = 7
tokens, 57.7 M points; B = 9 tokens, 4.15 bi leaves × 2 signs; Go +
dcrd/secp256k1, 20 CPUs, ~15 min per order) covers the 20.9 trillion
bijections **exhaustively**. Control: a planted random bijection recovered
exactly (1 candidate = the planted key). Real: 4 reading orders (direct,
inverted, inverted bytes, inverted bytes with swapped nibbles) × {d, n−d} =
**1.67 × 10¹⁴ logical keys, 0 64-bit candidates, 0 verified**. Code in
`solver/mitm16_dbbi_hex/`. The sister reading (`dbbi` as the SMALL's
sha256-hex **password**) requires AES brute force over the same 16!: an
OpenCL kernel validated in `solver/gpu_aes16_dbbi_hex/`, 44 M/s → 132 h per
variant, **not launched**.

**Addendum (same session) — a premises round, 0 hits over ~148 M tests.**
Five families that question premises instead of decoding: the cipher (16
`openssl enc` ciphers/modes × a corpus of 1.27 M forms = 122 M tests,
per-cipher control with the real CLI); the password as a FILE
(`-kfile`/`-pass file:` = the 1st line; 89 public artifacts, PNG chunks, byte
digests, 128 k text lines); "Infrared" as a spectrum alphabet (a–i ↔ IR…UV,
11.9 M tests); Unicode passwords (☯, CJK, emojis; 4.5 M AES); byte forensics
of the authentic plaintexts (nothing beyond CRLF and the EBCDIC segment,
which is an exact cp273 bijection). Methodological finding: phase 3.2's real
plaintext (printable 0.589) was being discarded by the oracle;
`ebcdic_sig()` entered `G.semantic` and 431 k plaintexts were re-swept (0).
Visual inspection of the PNG/QR/HTML: nothing hidden.
[Complete table](../../_work/frontier_2026-09-17/REPORT.md#4c-rodada-de-premissas).

**Addendum — the 17/09 export lead (community atlas), reproduced:** `dbbi`
with `b`/`be` at the prime logical positions segments in exactly 2 ways
(L83/L84) and 0/20,000 shuffles; L84 has 16 `b` + 7 `be` = 23 markers (the
Architect's numbers), whose types match the matrix events' colors omitting 2
events (= `yellowblueprimes`). The L84 residue (61 symbols) under quick tests
(bases 9/10, zeros, the `matrixsumlist` keystream, grids vs the matrix sums,
column = the label's letter): negative. **Campaign over the residue (4 agents
+ critic, ~600 k tests, 0 hits):** classic decoders on the residue
(checkerboard/Polybius/Bifid/a1z26/bases/indices, 23 k configurations with a
paired null); the rule applied to `faed` (4,248 variants: no segmentation);
structural `matrixsumlist` (48.5 k passwords, 81 k privkeys);
markers/omissions/16-7-23 (209 k); the phases-2–3.2 SHA256 grammar over the
new material (60,005 concatenations). Critic: specificity 1/2,925 rules,
bits↔colors p 6×10⁻⁴ (but L83 and L84 both match: the colors do not
disambiguate), 4,384 paddings re-swept, the residue as a key over `faed` 0,
the **residue i.i.d.** (χ² p 0.11). Second methodological finding:
`solver/scorer.py` learned `dbbi`'s quadgrams (DIFH −5.13); a–i-rich readings
score z +6.9 with it and z 1.5 with the clean scorer
(`solver/primos_2026_09_17/clean_scorer.py`). Verdict: an intentional, robust
structural fact; as a path to the password, exhausted without knowing which
segmentation is intended and what "zeroed out" zeroes. See report §4d.

## Session 2026-09-17 — a new export, prime markers and the rabbit reference

**No final solution.** The user-provided export contains 1,209 messages from
04–17/09 and Doober's `GSMG IO ATLAS.pdf` (#71971). There are no new creator
lines in that interval. The atlas was treated as community research, with
local reproduction of its claims.

The `b|be` grammar at the prime logical positions consumes DBBI entirely in
exactly two ways: 83 positions (15/8 markers, a residue of 60) or 84 (16/7, a
residue of 61). Recursion and dynamic programming agree. **New caveat:**
besides the 84/{22,25} selection, the 83/{22,24} selection also represents 23
distinct bytes of the figure. The first uses bytes 1–23; the second, 1–22 and
24. "One representative per byte" does not choose 84 without the additional
requirement of discarding byte 24.

The residues, the coordinates of the five compatible selections, new sum
lists and the `DBBI + binary matrixsumlist + zero` hypothesis on 14×14 gave
17,003 materials and 204,036 AES decisions, with no authenticated result.
PyCryptodome reproduced all the decisions; 786,312 scalars did not
match the prize's public point or its negation. The continuation with 1,067
decimal keys of those lists over FAED excluded all the 6,402 seven-bit
models, with 10,088 certificates checked.

Photo #72118 corresponds to paramouse's item 541878964 in the Shutterstock
catalog. The geometric comparison, limited to the 144 sub-cells with a known
background, found seven visible differences in the rabbit. They generated
another 3,408 AES decisions and 9,226 scalar comparisons, also negative, with
independent cryptographic checking. The JPEG does not allow determining the
origin of FEFEFE's exact RGB.

[Sources, models, controls, reproduction and limits](../../_work/prime_host_delta_2026-09-17/REPORT.md).
The missing operations remain unknown; no process of this
round remains running.

## Session 2026-09-17 — L84/16+7 adopted for testing

The user asked that the 84-position reading be chosen and tested. The round
fixed L84 and selection A: FEFEFE blue, events 22/25 omitted, one
representative of each byte 1–23. The ambiguity did not prevent the run.

The seven yellow markers select `TO PRIVATE KEYS BETTER THEY ALSO TO`
in the 23-word message. Their characters were interlaced in the 7! orders. In
the community Bifid construction, the same markers, now as logical positions,
select seven Ds at the pairs 39/91/113/164/207/224/269; the neighboring
intervals, concatenated or interlaced, were tested. Finally, L84's two views
as seven 12-character streams were permuted and tested as decimal integers,
with all the independent g=0/7 choices.

Result: 40,320 complete decimal models with no seven-bit output; 13,539
materials, 27,078 password cases and 162,468 AES decisions with no
recognized opening. An independent implementation reproduced all the models
and decisions. The 640,486 derived scalars do not match the prize's public
point or its negation. **The solution remains unvalidated; the negative is
limited to that branch's declared consequences.**

[Models, controls, reproduction and limits](../../_work/prime_host_l84_2026-09-17/REPORT.md).

## Session 2026-09-17 — paths without the community's choices

**The solution remains unvalidated.** The round stopped fixing L84/Bifid or
selecting Telegram words and derived models from the nine-symbol alphabet and
the prize's own public signatures.

Bijective base 9, decimal ASCII/CP1141 codes with all the zeros erased
and grouping of five trits per byte produced 11,612,160 compatibility
decisions. An independent implementation reproduced all of them. FAED
admitted no seven-bit text in those direct models. DBBI admitted
192,969 zero-free code grammars; the nine CP1141 models had all their
10,356 texts enumerated, but the ASCII paths remained ambiguous. One
dictionary-chosen path was tested in each compatible model, without claiming
the other paths were exhausted.

The 123,464 distinct materials generated 1,481,568 AES decisions, reproduced
by PyCryptodome, with no recognized opening. None of the 5,485,056 scalars
compared with the prize's public key matched. The 64-character hex formats,
including mixed case, and the 51/52 WIF were incompatible with those models.
[Models and limits](../../_work/zero_free_numerals_2026-09-17/REPORT.md).

The prize address's six spending signatures were reconstructed from the raw
transactions and validated with OpenSSL and libsecp256k1. The algebraic
search found no nonces, differences or nonce sums with signed modulus below
2^40. An additional affine-recurrence hypothesis with an unknown multiplier
shared by the two lots generated 2,304 cases, fully solved, and 100 distinct
candidates; none matched the public key. The bounded search's 36 points and
all the recurrence's cases were checked independently; the 40-bit BSGS walk
was not repeated in another library.
[Signatures, controls, reproduction and limits](../../_work/prize_nonce_2026-09-17/REPORT.md).
