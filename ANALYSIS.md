# GSMG.IO 5 BTC Puzzle Analysis

This document contains comprehensive analysis of the puzzle's current state and attempted solutions.

## Puzzle Status (Updated December 2026)

The puzzle remains **UNSOLVED** — but the three endgame AES blobs now OPEN (2026-12-10,
the reproduced MD5 chain: `VERIFICATION.md` §3/§15); their plaintexts are high-entropy key
material that reaches no puzzle-owned address. The VIC step is solved (a 91-char plaintext).
The unsolved surface is the interpretation/route and the two-keys combine (the "third
door" lead was RETRACTED 2026-12-11 — `1NULY7…` is a tool tip address). This document's Dec-2025 body below is superseded on those points.

The Decentraland clue is now recovered CID-verified from Decentraland's Catalyst API
(the scene, its source-map TypeScript, and the MP3 — the deep-research report in the
GSMG-CLEAN corpus, outside this repository); the MP3 frames 4/15/131 anomaly is
quantified but no second message is established.

**Prize Address**: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
**Current Balance** (2026-11-04, the last independent check): **125,649,674 sat = 1.25649674 BTC** — earlier snapshots differ by dust (1.25635374 at the 2026-09-03 check; 1.2563451 at the 2026-08-16 snapshot); `ENDGAME.md` carries the dated line
**Total Received**: 8.75713469 BTC
**Transactions**: 35

The prize is real and still claimable!

## Solved Phases Summary

### Phase 1: Binary Matrix
- Decode 14x14 binary matrix (spiral read pattern)
- Result: `gsmg.io/theseedisplanted`

### Phase 2: The Warning
- Password: `theflowerblossomsthroughwhatseemstobeaconcretesurface`
- Redirects to Phase 3

### Phase 3: Causality
- Password: `causality` (The Matrix Reloaded reference)
- SHA256 hash used for AES decryption

### Phase 3.1: Seven-Part Key
1. `causality`
2. `Safenet`
3. `Luna`
4. `HSM`
5. `11110` (Executive Order 11110)
6. `0x736B6E616220...` (Bitcoin genesis block data)
7. Chess FEN notation: `B5KR/1r5B/2R5/2b1p1p1/2P1k1P1/1p2P2p/1P2P2P/3N1N2 b - - 0 1`

Combined and SHA256 hashed for next phase.

### Phase 3.2: Jacque Fresco
- Password: `jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple`
- References:
  - Jacque Fresco: "The future is ours"
  - Alice in Wonderland: "How long is forever? Just one second"
  - Heisenberg's uncertainty principle

### Phase 3.2.1: Beaufort Cipher
- Key: `THEMATRIXHASYOU`
- Uses IBM EBCDIC 1141 encoding hint

### Phase 3.2.2: VIC Cipher
- Alphabet: `FUBCDORA.LETHINGKYMVPS.JQZXW`
- Digits 1 and 4
- Decoded message: "IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE"

## SalPhaseIon Phase (the tokens solved; the route open)

*(Status 2026-12-12: the tokens decode, the small blob OPENED (Chain1), the Bifid
step yields the 256-symbol object — the section below is the Dec-2025 snapshot;
the current map is `docs/GSMG_SALPHASEION_CHALLENGE_SUMMARY.md`.)*

### How to Access
SHA256(`GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`) = `89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32`

URL: `gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32`

### Decoded Elements

#### Binary (abba) Sections
Using `a=0, b=1`:
1. `matrixsumlist` - suggests calculating matrix sum
2. `enter` - possibly indicates newline or submission

#### Number-to-Letter Encoding
Using `a=1, b=2, ... i=9, o=0`, then converting to base 16 (hex) to ASCII:
1. `174161018595377387932283725836301293648834223172419022725145445` → `lastwordsbeforearchichoice`
2. `36026487402470099740341006948` → `thispassword`

#### Text Hints
- `sha b e f our first hint is your last command` - indicates SHA256 encryption, with first hint being the final key
- `shabefanstoo` - possibly "SHA256 answer too" or similar

### The SalPhaseIon AES blob
```
U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z
QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ
```

This is AES-256-CBC encrypted, base64 encoded, with salt (indicated by `Salted__` prefix when decoded).
*(Superseded 2026-12-12: the blob **opened** 2026-12-10 — Chain1 under the reproduced MD5
chain, `VERIFICATION.md` §3; the "unsolved" framing below is the Dec-2025 snapshot.)*

## Password Attempts

The following password patterns have been tested without success:

### Matrix-Related
- `theproblemischoice`
- `yourgreatestweakness`
- `hope`, `humphhope`
- `quintessentialhumandelusion`
- `denial`
- `anomaly`, `theone`
- Various Architect quotes

### Puzzle-Related
- `matrixsumlist`, `enter`, `matrixsumlistenter`
- `theseedisplanted`
- `causality`
- Previous phase passwords

### Numeric
- Matrix sum values (422, 100110001001, 2441)
- Various binary/hex conversions

### Other
- Bitcoin-related terms
- Logic (The Warning song)
- Chess-related terms

## Key Observations

*(Status 2026-12-12: observations 1 and 4 are now structural facts — the tokens
are the MD5-chain password material; observation 2 is resolved — the Architect
reading is the confirmed one; observation 3 became the matrixsumlist audits.)*

1. **"lastwordsbeforearchichoice"** - The password appears to be the Architect's last words before presenting the choice in Matrix Reloaded. However, standard interpretations haven't worked.

2. **"archi"** might not refer to "Architect":
   - Could be a name
   - Could be "architecture"
   - Could be an abbreviation for something else

3. **Matrix sum hint** - "matrixsumlist" suggests calculating some sum from the SalPhaselon letter grid. The grid uses letters a-i representing 1-9.

4. **First hint = last command** - The phrase suggests the solution involves using an early puzzle element as the final key.

## Numerical Motifs Worth Testing

*(Status 2026-12-12: the noise class — no selector, disposed in
`docs/GSMG_GAP_ANALYSIS.md`'s appendix; not pursued.)*

Several dangling hints and community comments reference recurring mathematical constants and digit patterns that have not been folded into the password search yet:

- **3-6-9 pattern** – Tesla famously called these the "keys to the universe". Try treating them as a repeating passphrase (`369369...`) or as offsets when summing the SalPhaselon grid (e.g., summing every 3rd/6th/9th cell in the spiral order).
- **137 / 1 3 7** – The fine-structure constant (~1/137) appears in many crypto riddles. Candidates: `137`, `1.37`, `0.007297` (α), SHA256 of those values, or appending/prepending them to known strings (`matrixsumlist137`, `theseedisplanted137`).
- **Pi linkage** – The number π might be used as decimal/hex digits for padding a key. Tests: first 16 digits of π as AES key seed (`3141592653589793`), π concatenated with decoded hints (`enter314159`), or π-derived offsets when reading the abba binaries.

These could explain the "magical number" wording seen in puzzle chatter and may combine with the "sha b e f" (SHA256) instruction. Next steps: script quick trials that hash these motifs alone and attached to `matrixsumlist`, `enter`, and `lastwordsbeforearchichoice` to see if any unlock the AES blobs.

## Cosmic Duality Section

*(Status 2026-12-12: OPENED — the seven-token XOR, no SalPhaselon-first dependency;
`VERIFICATION.md` §3.)*

A separate AES blob exists in the Cosmic Duality section below SalPhaselon. This may require solving SalPhaselon first, or could be an alternative path.

## Recommendations for Future Solvers

*(Status 2026-12-12: items 1–5 are done or closed — the native Architect stream is
the record, the Architect reading confirmed, the matrix sums quantified (101/101),
the Decentraland MP3 recovered CID-verified, the stego audits closed negative;
item 6 is the chain itself. The live recommendations are `PLAN.md`'s.)*

1. **Research the exact Architect dialogue** - The specific wording matters
2. **Explore alternative meanings of "archi"** - May not be "Architect"
3. **Calculate matrix sums** - Try different sum operations on the letter grid
4. **Visit Decentraland** - The coordinates `-41, -17` may have additional clues
5. **Check for steganography** - Images may contain hidden data
6. **Consider multi-step passwords** - May need to combine multiple elements

### New 2026 Test: "HASH THE TEXT" Literally

The Decentraland audio hint "HASHTHETEXT" was interpreted as hashing the Beaufort-decrypted paragraph from Phase 3.2.1. Using the exact uppercase paragraph (one sentence per line, no extra whitespace) produces:

```
SHA256(beaufort_paragraph) = 216411b7026a3661134f4dcc140d49b0b3599b683ed2afa837ab3ef4244597ba
```

Applying this digest directly as the AES-256-CBC password for the 64-byte blob immediately after the Beaufort section still results in an OpenSSL "bad decrypt" error. The hint therefore likely requires a different text selection (e.g., EBCDIC 1141 bytes, lowercase, or punctuation preserved) or an additional transformation such as PBKDF2.

## Comprehensive Password Testing (November 2025)

### Passwords Tested (500+ combinations)

An earlier parallel session (rutherles, 2026-11-24, ~100 combinations — the old
`RESUMO_FINAL.md`/`SOLUCAO_PENDENTE.md`/`RECOMENDACOES.md`/`INDEX.md`, consolidated here
and dropped on 2026-12-10) tested the same families below at smaller scale, plus these
combination passwords, all failed: `matrixsumlistHASHTHETEXT`,
`HASHTHETEXTmatrixsumlist`, `enterHASHTHETEXT`, and the 2/3/4-word permutations of
`enter`/`matrixsumlist`/`lastwordsbeforearchichoice`/`thispassword` (with and without
separator characters).

#### Matrix Theme
- All major dialogue quotes from The Matrix trilogy
- Architect's exact final words: "she is going to die and there is nothing that you can do to stop it"
- Red pill/blue pill scene quotes from Morpheus
- "theproblemischoice", "hope", "denial", "causality", etc.

#### Decoded Elements as Passwords
- `matrixsumlist` (raw and SHA256)
- `enter` (raw and SHA256)
- `lastwordsbeforearchichoice` (raw and SHA256)
- `thispassword` (raw and SHA256)
- All permutations and combinations of the above

#### Matrix Sum Values
- Row sums: 57, 75, 74, 57, 63, 71, 25
- Total sum: 422
- Binary: 100110001001
- Various formats: comma-separated, space-separated, concatenated

#### Original 14×14 Matrix Statistics
Statistics of the phase-1 puzzle matrix itself (merged from `ANALISE_E_PROXIMOS_PASSOS.md`, Nov 2025 — distinct from the SalPhaselon letter-grid sums above):

- Row sums: 6, 10, 8, 7, 6, 6, 5, 4, 9, 9, 7, 8, 7, 9
- Column sums: 8, 10, 8, 10, 8, 7, 3, 6, 7, 5, 9, 6, 6, 8
- Total: 101 · main diagonal: 7 · anti-diagonal: 8
- Tested as AES passwords without success: the row-sum concatenation `610876654997879`, the column-sum concatenation `8108108736759668`, the SalPhaseIon access hash `89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32` itself, and `GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`

#### Previous Phase Passwords
- All passwords from phases 1-3.2.1
- SHA256 hashes used in previous phases
- Concatenations of multi-part keys

#### "First Hint" Interpretations
- `theseedisplanted` (first decoded URL)
- `gsmg.io/theseedisplanted` (full first hint)
- `matrixsumlist` (first decode in SalPhaselon)
- Various SHA256 hashes of these

#### Alternative "Archi" Meanings
- Archimedes-related: "eureka", "donnotdisturbmycircles"
- Archbishop, Architecture, Archetype
- Greek "archē" (first/primary)

#### Technical Variations
- Different OpenSSL digest modes: -md md5, sha256, sha512, sha1
- PBKDF2 with various iteration counts
- XOR combinations of decoded elements
- Different case patterns (uppercase, lowercase, mixed)

### Key Insight: Clue Structure

The hint "sha b e f our first hint is your last command" should be parsed as:
- `sha b e f` = SHA256 (where b=2, e=5, f=6 in the puzzle's encoding)
- `our first hint` = either "theseedisplanted" (puzzle's first URL) or "matrixsumlist" (SalPhaselon's first decode)
- `is your last command` = use this as the final password

Despite this clear instruction, SHA256 of these values does not decrypt the AES blob.

### Possible Explanations

1. **Multi-layer encryption**: The decrypted text from Phase 3.2.1 mentions "SIXTEEN ENCRYPTIONS AND OR SEVEN INTERTWINED PASSWORDS"
2. **Missing information**: There may be clues in Decentraland (coordinates -41, -17) or other locations
3. **Non-standard encoding**: The password might use special characters or encoding not yet tried
4. **Deliberate obfuscation**: The puzzle creator may have included misleading clues

## Next Steps for Future Solvers

*(Status 2026-12-12: all five done or closed — the MP3 recovered, the spectrogram
work quantified, the stego audits closed, the per-platform summaries recorded, the
on-chain record systematized. The live next steps are `PLAN.md`'s.)*

1. **Visit Decentraland**: Go to coordinates -41, -17 for potential audio clues
2. **Analyze audio spectrogram**: The hint "HASHTHETEXT" was found via audio analysis
3. **Check for steganography**: Images may contain hidden data requiring specialized tools
4. **Community collaboration**: Check Bitcoin forums and puzzle communities for new insights
5. **Blockchain analysis**: Study transaction patterns for possible clues

## NEW FINDINGS FROM ONLINE RESEARCH (November 2025)

### GitHub Issue #56 - Seven Token Password Theory

A detailed analysis in [GitHub Issue #56](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/56) proposes a **seven-token password sequence** for the Cosmic Duality phase:

1. `matrixsumlist`
2. `enter`
3. `lastwordsbeforearchichoice`
4. `thispassword`
5. `matrixsumlist` (repeated)
6. `yourlastcommand`
7. `secondanswer`

**Decryption Process (Proposed):**
- SHA-256 hash each token (32 bytes each)
- XOR all hashes sequentially to produce a final 32-byte key
- Use as EVP_BytesToKey input with salt for AES-256-CBC decryption
- Result: 1327-byte binary containing Matrix-themed narrative

*(Status 2026-12-12: the XOR construction was **reproduced** 2026-12-10 — it is the cosmic
password of the MD5 chain (`VERIFICATION.md` §3). It opens the blob; the 1,327-byte
plaintext is high-entropy and reaches no puzzle-owned address — the "theory" is a
confirmed chain step, not a solution.)*

### "Half and Better Half" Discovery

The decrypted message states: *"IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE."*

**Implication:** The final phase may require:
- Finding two Bitcoin addresses hidden in the puzzle
- Funding these addresses to "activate" the final solution
- Current status: Both revealed addresses show 0 balance

### Architect's Exact Last Words Before Neo's Choice

From [The Architect Transcript](https://scottmanning.com/content/the-architect-transcript/):

> "An emotion that is already blinding you from the simple, and obvious truth: **she is going to die, and there is nothing that you can do to stop it.**"

This is the Architect's final statement before Neo walks to the left door. Possible password interpretations:
- `sheisgoingtodieandthereisnothingthatyoucandotostopit`
- `theproblemischoice`
- Various condensed forms

### Decentraland Clue (Coordinates -41, -17)

The [GSMG.io Puzzle Piece on Decentraland](https://decentraland.org/places/place/?position=-41.-17) contains:
- An audio file with steganographic content
- **Solution method**: Split stereo track → invert one channel → mix back → mix to mono → create spectrogram
- **Hidden message**: `HASHTHETEXT`
- The NFT description mentions "White Rabbits everywhere"

### GitHub Issue #15 - Solution Claims

User Hilltopperjm claimed to have a solution (July 2023). Community observations:
- SalPhaselon may be required to get the Cosmic Duality key
- "dbbi/faedg" was discussed as a partially solved element
- 127+ comments with various collaboration attempts
- No explicit solution was publicly shared

### Alternative Interpretations of "archi"

The term "archi" in `lastwordsbeforearchichoice` may refer to:
1. **Architect** (Matrix) - Most common interpretation
2. **Archimedes** - Famous quote: "Give me a lever long enough and I shall move the world" or "Eureka!"
3. **Archi** - Could be a name or abbreviation
4. **Greek "archē"** - Meaning "first principle" or "origin"

### New Password Candidates to Test

Based on online research:
```
# Seven-token XOR method (from Issue #56)
SHA256(matrixsumlist) XOR SHA256(enter) XOR SHA256(lastwordsbeforearchichoice) XOR SHA256(thispassword) XOR SHA256(matrixsumlist) XOR SHA256(yourlastcommand) XOR SHA256(secondanswer)
Result: a795de117e472590e572dc193130c763e3fb555ee5db9d34494e156152e50735

# Architect's exact last words
sheisgoingtodieandthereisnothingthatyoucandotostopit
sheisgoingtodieandthereisnothingyoucandotostopit

# HASHTHETEXT related
HASHTHETEXT
hashthetext
SHA256(HASHTHETEXT) = 5968dc5e02cbdf8181d135f143372e7062504cc06268e094ceae25b56c5a72ae

# Half and better half
halfandbetterhalf
halfbetterhalf
```

### Password Testing Results (November 2025)

**Tested approaches that DID NOT work:**
1. Seven-token XOR (matrixsumlist, enter, lastwordsbeforearchichoice, thispassword, matrixsumlist, yourlastcommand, secondanswer)
2. Architect's exact last words (all variations)
3. HASHTHETEXT and SHA256(HASHTHETEXT)
4. Previous phase passwords (causality hash, 7-part hash, Jacque Fresco hash)
5. Matrix sum values (422, row sums in various formats)
6. First puzzle hints (theseedisplanted, its SHA256)
7. Literal decoded elements as passwords
8. Combined elements in various orders
9. All major OpenSSL digest modes (md5, sha256, sha1)

**Key SHA256 values computed:**
- SHA256(matrixsumlist) = e7546e3076294907ed2a0ecaa9c33062f6e602b7c74c5aa5cc865df0ff345507
- SHA256(enter) = e08d706b3e4ce964b632746cf568913cb93f1ed36476fbb0494b80ed17c5975c
- SHA256(lastwordsbeforearchichoice) = 77094e7a1591fb81379f1582cf88db5aa6ab8e77176a4d8428a1ff5decfd102d
- SHA256(thispassword) = 74c1d7592daf4f89b0a7ba5e368bb59cc9e19c6a4ebb7f33cd8ccf8f3edacac0
- SHA256(HASHTHETEXT) = 5968dc5e02cbdf8181d135f143372e7062504cc06268e094ceae25b56c5a72ae
- SHA256(theseedisplanted) = 6e3f5a7baf924d8546f5f7af94a43b8424e3c810983f9795eb8451ad4243d860

### Technical Notes

The AES blob format observed:
- Base64 encoded
- Begins with `U2FsdGVk` (decoded: "Salted__")
- 8-byte salt follows the "Salted__" prefix
- Remainder is AES-256-CBC ciphertext
- OpenSSL default key derivation: EVP_BytesToKey with MD5

### Reddit/BitcoinTalk Discussions

Active discussion threads:
- r/bitcoinpuzzles: "gsmgio_5_btc_puzzle" and "gsmgio_5_btc_puzzle_challenge"
- BitcoinTalk: topic=5532424 (2024-2025 discussions)
- BitcoinTalk: topic=5151725 (original thread)

*(The full per-platform census — every thread, the claims registers, the negatives — is in
`docs/GSMG_TELEGRAM_SUMMARY.md`, `docs/GSMG_BITCOINTALK_SUMMARY.md` and
`docs/GSMG_REDDIT_SUMMARY.md`.)*

### Puzzle Status Summary

| Phase | Status | Key |
|-------|--------|-----|
| Phase 1 (Binary Matrix) | ✅ Solved | `gsmg.io/theseedisplanted` |
| Phase 2 (The Warning) | ✅ Solved | `theflowerblossomsthroughwhatseemstobeaconcretesurface` |
| Phase 3 (Causality) | ✅ Solved | `causality` |
| Phase 3.1 (Seven Parts) | ✅ Solved | SHA256 of 7-part concatenation |
| Phase 3.2 (Jacque Fresco) | ✅ Solved | `jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple` |
| Phase 3.2.1 (Beaufort) | ✅ Solved | `THEMATRIXHASYOU` |
| Phase 3.2.2 (VIC Cipher) | ✅ Solved | `FUBCDORA.LETHINGKYMVPS.JQZXW` |
| SalPhaselon (abba blocks) | ✅ Solved | `matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword` |
| SalPhaselon (AES blob) | ✅ **OPEN** (2026-12-10) | Chain1 — the five tokens raw, EVP-MD5 (`VERIFICATION.md` §3) |
| Cosmic Duality | ✅ **OPEN** (2026-12-10) | the seven-token XOR → 1,327 B (`VERIFICATION.md` §3) |
| **The route to the prize** | ❌ Open | the interpretation/route from the opened plaintexts; the two-keys combine; the yin-yang/next phase |

## EXTENSIVE PASSWORD TESTING SESSION (November 26, 2025)

### Summary
Over **1500+ unique passwords** were tested using multiple approaches. None produced readable output from the SalPhaselon AES blob.

### Testing Approaches Used

#### 1. Standard OpenSSL Decryption
Tested with multiple digest modes:
- Default (MD5)
- `-md sha256`
- `-md sha1`
- `-md sha512`

#### 2. Python Crypto Library
- EVP_BytesToKey key derivation
- PBKDF2 with various iteration counts (1, 10, 100, 1000, 10000)
- Direct key/IV decryption

#### 3. Seven-Token XOR Method
From GitHub Issue #56:
```
Seven tokens: matrixsumlist, enter, lastwordsbeforearchichoice, thispassword, matrixsumlist, yourlastcommand, secondanswer
XOR result: a795de117e472590e572dc193130c763e3fb555ee5db9d34494e156152e50735
```
This XOR key was tested as both a password and direct AES key - no success.

#### 4. Matrix Quotes Tested
Every significant line from The Matrix trilogy was tested, including:
- Architect's exact last words: "she is going to die and there is nothing that you can do to stop it"
- "the problem is choice"
- "hope it is the quintessential human delusion"
- "denial is the most predictable of all human responses"
- All Neo, Morpheus, Oracle, and Merovingian quotes
- Various concatenations and SHA256 hashes of all quotes

#### 5. Cipher Analysis
- Beaufort cipher with THEMATRIXHASYOU on blob - produced non-ASCII
- Vigenere cipher variants tested
- Affine cipher (P = 2(C-8) mod 9) on letter grid

#### 6. Letter Grid Analysis
- Grid uses letters a-i (representing 1-9)
- Row length 14 gives sums: [57, 75, 74, 57, 63, 71, 58]
- First 6 match known sums exactly (last differs: 58 vs 25)
- Total sum: 3239 (with full extracted grid)
- Various sum formats tested as passwords

#### 7. Direct Key/IV Testing
From GitHub Issue #55, claimed Cosmic Duality decryption:
```
Key: 6ac438facf366702b60d6dfcebd39815b582f19b591b3fdf69240c6966f4fc23
IV: c6ff2e39d98843bc3c26b8a33a15b5c9
```
Tested on SalPhaselon blob - produced high-entropy (random) output, not readable text.

### Password Categories Tested

| Category | Count | Examples |
|----------|-------|----------|
| Matrix quotes | 200+ | All dialogue, spaceless, SHA256 |
| Decoded elements | 100+ | matrixsumlist, enter, etc. |
| Archimedes | 30+ | noliturbarecirculosmeos, eureka |
| Numeric | 50+ | 422, row sums, binary |
| Previous phases | 20+ | All known passwords/hashes |
| Bitcoin/crypto | 30+ | satoshi, genesis, address |
| XOR combinations | 50+ | Various hash XORs |
| First hint variations | 40+ | theseedisplanted + variations |
| Permutations | 500+ | All element orderings |

### Key Technical Findings

#### SalPhaselon Blob Details
```
Salt (hex): 3ab585348552415d
Ciphertext length: 80 bytes
Format: Salted__ + 8-byte salt + AES-256-CBC ciphertext
```

#### Decoding Verification
The README decoding method works:
- `cfobfdhgdobdgooiigdocdaoofidh` → digits → base16 → hex → "thispassword" ✓

The first encoded string doesn't decode cleanly using the same method:
- `agdafaoaheiecggchgicbbhcgbehcfcoabicfdhhcdbbcagbdaiobgbeadedde` → garbage output

### GitHub Issues Analyzed

| Issue | Content | Useful? |
|-------|---------|---------|
| #55 | Claims Cosmic Duality decryption with key/IV | Key produced random output |
| #56 | Seven-token XOR theory | Tested extensively - failed |
| #64 | "NEW DOOR" - metaphorical hints | No concrete password |
| #65 | "SUMREMAINDERUNBALANCEDEQUATION" | Tested - failed |
| #66 | Phase 5 solution claim | Dismissed as nonsense |

### Possible Explanations for Failure

1. **Output is Binary**: The decrypted content may not be ASCII text but another encrypted blob or image
2. **Wrong Blob**: The SalPhaselon blob may not be the correct target; Cosmic Duality may come first
3. **Missing Element**: A clue from Decentraland or elsewhere may be required
4. **Multi-Step Process**: May need to decrypt SalPhaselon to get Cosmic Duality password, or vice versa
5. **Non-Standard Derivation**: The password derivation may use a custom method not tested

### Remaining Avenues to Explore (the Dec-2025 list; status 2026-12-12)

1. **Visit Decentraland (-41, -17)** — **done**: the MP3 recovered CID-verified (the deep-research report); the HASHTHETEXT reading established.
2. **Steganography on images** — **closed negative** (the image-stego audits; the tiles' off-colour layer = antialiasing).
3. **Blockchain transaction analysis** — done (the on-chain record; the planted-address CSV).
4. **Alternative cipher modes** — covered by the audits' cipher matrices (CBC/ECB/stream/key-wrap).
5. **Character encoding issues** — covered (the Unicode/encoding families in the negatives ledger).
6. **Community insights** — done: the per-platform summaries (`docs/GSMG_TELEGRAM_SUMMARY.md`, `…_BITCOINTALK_…`, `…_REDDIT_…`).

### Test Scripts Created

All test scripts are available in the repository:
- `scripts/test_passwords.sh` - Bash script testing 500+ passwords
- `scripts/smart_test.py` - Python script with readability validation
- `scripts/comprehensive_test.py` - Based on clue analysis
- `scripts/advanced_decrypt.py` - PBKDF2 and direct key/IV testing
- `scripts/analyze_grid.py` - Letter grid sum analysis
- `scripts/beaufort_test.py` - Cipher testing
- `scripts/massive_test.py` - 764 unique passwords
- `scripts/final_test.py` - Permutations and combinations
- `scripts/test_cosmic.py` - Cosmic Duality blob testing

## Sources
- [puzzlehunt/gsmgio-5btc-puzzle GitHub](https://github.com/puzzlehunt/gsmgio-5btc-puzzle)
- [Private Keys Directory](https://privatekeys.pw/puzzles/gsmg-puzzle)
- [GitHub Issue #6](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/6)
- [GitHub Issue #15](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/15)
- [GitHub Issue #29](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/29)
- [GitHub Issue #55](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/55)
- [GitHub Issue #56](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/56)
- [GitHub Issue #64](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/64)
- [GitHub Issue #65](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/65)
- [Matrix Architect Transcript](https://scottmanning.com/content/the-architect-transcript/)
- [Archimedes Last Words](https://en.wikiquote.org/wiki/Archimedes)
- [Decentraland Puzzle Piece](https://decentraland.org/places/place/?position=-41.-17)
- [GSMG.io Official Puzzle Page](https://gsmg.io/puzzle)
- [Screen Rant: Architect Speech Explained](https://screenrant.com/matrix-reloaded-architect-speech-choice-explained/)
