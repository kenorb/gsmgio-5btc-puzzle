# GSMG Bitcointalk record — summary

One-page map of the puzzle's Bitcointalk footprint: the thread census, the
claims register, and the negatives. Compiled 2026-12-12 from a full-forum
survey (every board, case-insensitive, all separator spellings of the
SalPhaseIon token included); live thread fetches are authoritative for dates
and post counts. Companion page: [`GSMG_REDDIT_SUMMARY.md`](GSMG_REDDIT_SUMMARY.md).

## 1. The census — the puzzle has almost no Bitcointalk footprint

Four real threads and two non-thread mentions. Everything else that matches
a "gsmg" search on the forum is base64/spam coincidence.

| Topic ID | Title | What it is |
|---|---|---|
| **5151725** | "Anyone working on this new 5 BTC puzzle ?" | the original pointer thread — 2019-06-07, **loopixus** links the Reddit announcement ("Found this on reddit… Anyone solving?"). 4 posts at the 2025 snapshot; 12 by 2026-12, including YaKorshun's independent audit (2026-10-15, see §3) |
| **5532424** | "Need help Puzzle GSMG.IO 5BTC" | **mabdlmonem**'s question (2025-02-18): "I decrypted the phase 2 and phase 3… a plaintext flag (e.g., `FLAG{...}`)" — no flag published — plus **jeremy97**'s checkpoint post (2026-02-20, see §3) |
| **5529880** | "GSMG.IO PUZZLE" | **miller420**'s proposition cross-post (2025-02-11, Off-topic) |
| **5529568** | "Trying to reach Retired Coder..." | **miller420**'s proposition + follow-ups (2025-02-09 → ~2025-04-05); **deleted on live Bitcointalk** (404) — the survey snapshot preserves it |
| **5472654** | "Compilation of fake/unsolvable puzzles/challenges" | **seoincorporation** (2023-11-04) lists the GSMG puzzle among privatekeys.pw's unsolved as a candidate for that compilation — a reputation data point, not a clue |
| **5099393** | "AUTOMATED TRADE BOT" | **boshugo96**'s user review of the GSMG trading platform (2019-01-19) — the platform's only other presence, pre-puzzle marketing |

## 2. The claims register (all unverified — none moves the escrow)

- **miller420** (Newbie; three posts across 5151725 / 5529568 / 5529880,
  2025-02-09 → ~2025-04-05): claims a "hidden key" found ~8 months earlier,
  *"stumped on how to use it… adding it to the main puzzle then reconverting
  the new lines"*, offering Retired Coder 0.25–0.5 BTC of the prize for
  applying it. The third post is a Matrix-allegory narrative (*"the Oracle…
  gave me a red candy (the prime program/key)"*, *"the SUM of all the
  anomalies within the Matrix"*, *"According to the puzzle maker, this
  'attachment to humanity' feature of 'The One' is purposefully designed"*) —
  Matrix canon restated with a claimed creator-intent quote; no key, no
  derivation. He posted `12fdR7eLWYCLd767wXMkLQnS3eVdm9Zi22` ("Not my
  main") — **0 funded / 0 spent / 0 tx on-chain**: the proposition never
  transacted. A public ask for details (5151725, 2025-03-12) went unanswered.
- **mabdlmonem** (Jr. Member, 5532424 OP, 2025-02-18): the "plaintext flag
  (e.g., `FLAG{...}`)" claim — no actual flag published ("e.g." is his own
  hedge), and the known phase-2/3 plaintexts are the `theseedisplanted`
  pointer and the VIC message, not `FLAG{}` strings; the question itself
  ("what is the method to use it") shows no derivation in hand.
- **jeremy97** (Newbie, 5532424, 2026-02-20): a "🎉 GSMG Puzzle SOLVED -
  Phase 3 Complete" post publishing the half/better-half checkpoint keys in
  hex — **verified: both derive the checkpoint addresses**
  (`0423d911…` → `1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu`, `48cc46e6…` →
  `145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ`, compressed) — i.e. exactly the
  reproduced MD5 chain's checkpoint keys, nothing beyond them — plus
  "proof of ownership" signatures and a "REQUEST TO CREATOR 'JRK'" asking
  for "the FINAL STEP to claim the 1.25 BTC". This is the public face of the
  solver-funded checkpoint campaign: the derivers hold the checkpoint keys
  and still do not hold the prize. (His "spent Feb 15, 2026" date disagrees
  with the ledger's co-sweep of 2026-12-03.)
- **YaKorshun / @simkas45** (Jr. Member, 5151725, 2026-10-15): a full
  independent audit that cross-confirms the record end to end — re-derives
  every solved phase, reproduces the padding/entropy kill arguments against
  the 1327-byte cosmic chain, reports his own 0-hit campaign (~1,000
  password candidates × EVP/PBKDF2/scrypt × AES-128/192/256 in
  CBC/CTR/CFB/OFB/GCM ≈ 5,200 combos per blob × 3 blobs; colour-plane
  reads; cross-blob attacks; ECDH vs the published pubkey; LSB stego), and
  states the community's one open formula `k_new = cc[833:865] XOR
  ca[280:312]` where `ca`/`cosmic_A.bin` (SHA-256 prefix `cd3fea3d…`) was
  never published — an operand this repository's records already catalogue
  as never published and possibly never existing. His creator quotes
  ("once we got to salph, the internet is no longer required"; "Jrk doesn't
  read this repository") are secondhand restatements of known statements.

## 3. The negatives

- **The SalPhaseIon token: zero mentions** on Bitcointalk in any separator
  spelling. The token never crossed the forum.
- **No stage-URL, token-run, or prize-address quotes** anywhere outside the
  5472654 listing (which quotes the address as part of the privatekeys.pw
  listing text).
- No creator posts anywhere; no solver discussion of substance beyond the
  threads above. The puzzle's discussion home was Telegram/Reddit/GitHub.
- The forum's own "gsmg" match noise (base64 blobs, bounty spam) is dense —
  any future survey must filter on body text, never on raw substring counts.

## 4. Dating notes

The survey snapshot's relative timestamps ("Today at…") resolve to each
thread's own capture date, so live pages are authoritative: e.g. the
5532424 OP is 2025-02-18 (not the snapshot's capture day), and 5529568's
deletion is observable live but its content survives only in the snapshot.
