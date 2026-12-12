---
type: plan
date: 2026-12-12
status: living
topics:
  - salphaseion
  - dbbi
  - faed
  - btcseed
  - completion
related_phases:
  - 218
  - 219
  - 220
  - 229
  - 230
  - 249
scripts:
  - tools/gsmg/salphaseion_segment_verify.py
  - tools/gsmg/salphaseion_bifid_reproduce.py
---

# GSMG SalPhaseIon — completion plan

What still needs decoding, what the wider tree already holds, what the new
probes tried (2026-12-12), and what would actually complete the challenge.
The stage map is [`GSMG_SALPHASEION_CHALLENGE_SUMMARY.md`](GSMG_SALPHASEION_CHALLENGE_SUMMARY.md);
the negatives ledger discipline applies throughout.

## 1. The open parts — the corrected map

`tools/gsmg/salphaseion_segment_verify.py` tiles the authenticated 1,075-symbol
stream (SHA-256 `26e37652…`) into **17 segments** and re-derives all nine
confirmed decodes (self-test OK). The open parts:

| Part | Stream | Status |
|---|---|---|
| **S01+S02 — the 91-symbol a-i pair** | `dbbibfbhccbeg` (13) + `bihabebeih…` (78), both a-i only | open |
| **S04 — FAED** | 570 symbols, a-i only; ends at offset 765 = 17×45 | open |
| **the post-btcseed Bifid output** | FAED → full-period Bifid → 570 chars over the 25-letter square | open (the next layer) |

**Naming fix.** The record's "91-char SalPhaseIon block" is not a separate
segment: it is **S01+S02 read as one 91-symbol a-i object** — and its length
exactly matches the phase-3.2.2 VIC plaintext message
(`INCASEYOUMANAGETO…FUNDS TO LIVE`, 91 characters). The community spotted the
rhyme early ("okay @SoWut dont give any hint, but then please just tell us how
these two texts are exactly 91 length…", Telegram messages28) — it remains the
strongest structural clue on the pair.

**Correction to hossein's notes.** The post-`btcseed` split of the Bifid
output is **odd = 282 (broad alphabet, IC 0.0504 ≈ random) / even = 281
(b/c/d-e ONLY, IC 0.2556 ≈ uniform base-4)** — the notes have the labels
swapped and 282/282 is off by one. The pure base-4 channel hiding in the even
positions is real; its decodings are tested (below).

## 2. What the tree already holds — clues, with witnesses

- **The full-period Bifid artifact, reproduced.** FAED decrypted with the
  5×5 square keyed by the DBBI head's deduplicated letters
  (`DBIFHCEGAKLMNOPQRSTUVWXYZ`, J merged into I, period 570 = full block)
  yields a 570-char stream starting **`btcseed`** — pinned
  (`sha256 15d62c82…`, full string in
  `results/salphaseion_bifid_reproduce.json`). The corpus rendering lives in
  Telegram messages38/39/56/59/60/65 (the chat quotes truncate at `…octdn`).
- **The recipe** (Flo Sku, messages60): *"just removing the duplications from
  dbbi to turn it into a key, then decrypting faed with it"* — exactly what
  the reproduction implements.
- **The debate** (messages60): *"BTCSEED is coincidence IMO"* vs *"btcseed has
  NOT been proven to be a coincidence"*; Sparky's combinatorial objection (the
  sequence yielding `btcseed` has ~quantillion alternatives); Naddiseo's
  request to file the walkthrough as unverified; Harshad's *"focus on
  BTCSEEDDECODED"*. Unresolved either way — the prefix is meaningful-looking,
  the continuation is not.
- **The output's structure** (new, from the reproduction): alphabet
  a–z minus j; exactly **one `z` at index 97** (a separator, mirroring the
  input stream's own z design); census dominated by c/d/e/b (57% — all
  row-0 letters of the square); IC 0.0941 — structured data, not prose.
- **The 140-symbol claim** (messages74: *"words from btcseed on prime numbers
  have 140 simbols combined?"*) — checked by the probe: the puzzle-vocabulary
  words present in the output combine to **4** characters, not 140; the
  claim's word set is unestablished. Recorded, not reproduced.
- **Earlier attempts on the 91-pair**: a `primetest.py` decode (Latin-extended
  garbage, messages10); *"the letter f is the end of every word"*
  (messages37); hossein's group-sums (L3 → `shposnitover…`, not accepted).
- **The stuck-state consensus** (messages74): *"all stuck on 91 570 a-i
  segments. And three salted AES."*
- **The creator's cap**: dbbi/faed = **"side quest"** (2025-04-28) — while
  *"salphaseion is 100% solveable? — Yes"* (2026) and *"once we got to salph,
  the internet is no longer required"* (2023-11-24) both stand.

## 3. The new probes (2026-12-12) — scripts and results

- **`tools/gsmg/salphaseion_segment_verify.py`** — the regression harness:
  17-segment tiling, all confirmed decodes reproduce, the blob's cut structure
  documented (the small blob = 63+64 base64 chars around the `enter`
  instruction; 127 chars + padding = 96 bytes). `--self-test` OK.
- **`tools/gsmg/salphaseion_bifid_reproduce.py`** — reproduces the corpus
  artifact (`--self-test` OK, the encrypt round trip closes) and runs a
  **96-row battery** on the open parts, every row scored and SHA-witnessed
  (`results/salphaseion_bifid_reproduce.{json,_summary.txt}`):
  - the post-btcseed stream as a coordinate stream (square coords → base-5 /
    base-25 → bytes, offsets and skips);
  - the row-0 (b/c/d/e) channel as base-4 → 2-bit bytes, 8 skips;
  - Bifid re-applied to the output (periods 2/5/10/25/50, both directions —
    the encrypt direction now correct and round-trip-verified);
  - Vigenère/Beaufort with the nine confirmed tokens as keys;
  - hossein's Part-2 TODO: **S02 Bifid under the DBBI square** (periods
    78/39/26/13/6/4/2, both directions) and the 91-pair as one Bifid block
    (periods 91/45/30/13/7);
  - the 91↔91 rhyme as a paired reading: the a-i pair combined with the VIC
    message (mod-9 sub/add, two message mappings, two alphabet offsets —
    8 variants), then through the a-i→hex→ASCII decode.
- **Result: all negative.** The only vocabulary hit anywhere is `seed` (from
  the `btcseed` prefix itself); one chance `code` inside garbage
  (`s02-bifid/dec/p4`); the paired readings peak at 0.447 printable. Every
  row carries its `sha8` witness — do not re-run these families without new
  evidence.

## 4. What would complete the challenge

Honest framing first: the creator named dbbi/faed a **side quest**
(2025-04-28), and the record's open surface for the *prize* is the
interpretation layer on the already-opened plaintexts — not these segments.
SalPhaseIon-internal completion would look like:

1. **S01+S02 (the 91-pair)** — the length rhyme with the VIC message is the
   lead. The simple paired readings are now negative (§3). What remains
   untested: the pair as a *keyed transformation of the message* under a
   rule the creator used elsewhere (the Beaufort/VIC family of phase 3.2,
   the EBCDIC layer), or the pair as the message's own coordinates
   (91 symbols ↔ 91 letters — a per-letter selector). Any hit must survive
   the certified oracle.
2. **The post-btcseed stream** — the `btcseed` prefix is either the creator's
   label for what follows (a seed, per the name) or the strongest coincidence
   in the puzzle. Untested next: the output as Bifid ciphertext under a
   *different* key (the confirmed tokens deduplicated, the phase-3.2
   keywords), the z-split runs as independent objects, and the "140 on
   primes" hint taken literally (prime-indexed symbols as a substream).
3. **The route question** — if SalPhaseIon is a branch ("work around for
   those that couldn't continue from phase3.2"), completing it may not be
   required for the prize at all; the main line would run 3.2 → the
   interpretation layer directly. A creator statement is the only thing that
   can settle this.

**Reopen conditions** (mirroring the audits' discipline): a creator statement
naming dbbi/faed as main-line, a construction producing readable text that
reduces to a puzzle-owned address, or an oracle hit. Everything else here is
bounded and witnessed.

## 5. Reproduction

```bash
python3 tools/gsmg/salphaseion_segment_verify.py --self-test
python3 tools/gsmg/salphaseion_segment_verify.py --json
python3 tools/gsmg/salphaseion_bifid_reproduce.py --self-test
python3 tools/gsmg/salphaseion_bifid_reproduce.py --json > results/salphaseion_bifid_reproduce.json
python3 tools/gsmg/salphaseion_bifid_reproduce.py | tee results/salphaseion_bifid_reproduce_summary.txt
```
