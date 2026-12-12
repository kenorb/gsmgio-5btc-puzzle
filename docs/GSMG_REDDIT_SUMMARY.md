# GSMG Reddit record — summary

One-page map of the puzzle's Reddit footprint: the thread census, the
provenance facts, the claims register, and the negatives. Compiled
2026-12-12 from a site-wide survey of the public archive (comments
2017-01 → 2025-12 complete; submissions 2017-01 → 2021-08 complete; the
2021-09 → 2025-12 submission tail unscanned — the 2021-2023 comment yield
was marketing spam only, so the unscanned tail is the same era's promo
class). Companion page: [`GSMG_BITCOINTALK_SUMMARY.md`](GSMG_BITCOINTALK_SUMMARY.md).

Survey noise class worth remembering: Reddit's base36 ids randomly contain
"gsmg" (`dcsgsmg`, `dgsmgc4`, …) and SMG-name coincidences abound
(auto-summary bots, sports/gossip handles) — filter on body/title text,
never on ids.

## 1. The thread census — three puzzle threads and one help thread

| Thread | What it is |
|---|---|
| **t3_bf7siz** — r/bitcoinpuzzles, "GSMG.IO 5 BTC PUZZLE CHALLENGE" | **u/fecell**, 2019-04-21 — a **repost of the announcement image**; in the comments fecell states the provenance: *"originally it was posted at telegram group: t.me/GSMG_bot"* (2019-04-22) — the announcement chain is **Telegram → this Reddit repost → the Bitcointalk pointer (topic 5151725, 2019-06-07)**. fecell is already "at phase4, seems a final phase" (2019-04-21). His 2019-06-05 update: the **puzzle picture changed to PNG "for better hidden things quality"** — the creator's own hidden-content statement (the Telegram copy was JPG, the site PNG). The thread stayed active to 2025-06 |
| **t3_dfwcqk** — r/bitcoinpuzzles, "GSMG.io 5 BTC puzzle" | **u/Sandalphon69**, 2019-10-10, 76 comments — the main discussion. The OP names Logic's *The Warning*; a follow-up posts the **full lyrics with the song's own Phase one/two/three labels** — the earliest dated full transcription. Also: the eight tile filenames attested (2019-10-11, u/nopedudewrong — the tiles are creator-era content), a tile reading with the +/− signs, the phase-1 form's session tokens (conceded CSRF plumbing), the phase-1 solve posted (2019-10-17), the seven phase-3 clues worked out collaboratively, and the halving-as-proof reading |
| **t3_galkeh** — r/bitcoinpuzzles, "GSMG.io 5 BTC puzzle hints" | **u/xeohive**, 2020-04-30 — links the community hints repository, **proving it existed by then**. Comments: the VIC checkerboard independently identified; a claimed phase-3.2.2 "key" `71e3af17…` (the hash's earliest dated appearance — countered in-thread "opens nothing"; it resurfaces in the Telegram corpus in 2024); the "one for one, four for one" / "SEVEN INTERTWINED PASSWORDS" readings; a "this puzzle has no solution" verdict; a 0.5 BTC bounty offer |
| **t3_mjhex1** — r/codes (help thread, ~2021-07 → 2025-07) | stuck-solver thread outside the puzzle venues. A 2023-06 comment quotes the SalPhaseIon blob **with the correct transcription** (corroborating the authenticated reassembly against the corrupted circulating copies); a 2025-07 comment reads "Sal Phase I on" as "Phase 1" |

## 2. Provenance facts the Reddit record pins

- **The announcement chain**: t.me/GSMG_bot (original) → Reddit repost
  (2019-04-21) → Bitcointalk pointer (2019-06-07).
- **The image upgrade**: JPG (Telegram) → PNG (site), June 2019, "for
  better hidden things quality" — the creator stating the image carries
  hidden content.
- **The Warning-song connection**: hinted by 2019-06-20 ("Use logic and
  look for the song"); fully transcribed with phase labels 2019-10-10.
- **The tiles**: the eight filenames attested 2019-10-11 — identical to the
  live page's tiles years later.
- **The hints repository**: publicly linked by 2020-04-30.
- **The `71e3af17…` hash**: earliest dated appearance 2020-05-09 (Reddit),
  years before its Telegram-corpus recurrences.

## 3. The claims register (all unverified)

- **Swimming-Implement25** (2024-12-08, bf7siz): *"Hey guys I solved the
  puzzle but i got only congrats....is this a scam?"* — a claimed solve
  ending in a congratulations-only response; no key, no proof.
- **FerretComfortable313** (2025-06-02, bf7siz): *"I have extracted the
  three hidden ICONS of the QR code"* — vague; no content.
- **haiaune** (2020-05-09, galkeh): the phase-3.2.2 "key" above — countered
  in-thread; the known 3.2.2 plaintext makes it a non-password.
- **Katepano_BeFree** (2023-11-11, bf7siz, Russian): "phase4 = the
  cosmicduality task?" — a reading, not a claim.
- **CoruNethronX** (2025-07-18, r/LocalLLaMA): proposes gsmg.io/puzzle as an
  "impossible" LLM stress test — a modern mention, no intel.
- **Capable_Leather_9237** (2025-03-29, dfwcqk): the LSB-stego hint-sheet
  ("BMP / EXE / GZIP signatures + the token `N82BIV`") with
  `SHA256(N82BIV)`-style constructions — tested and negative (this
  repository's attempt ledger keys none of the blobs on it; the
  three-signatures-at-once reading is the textbook LSB false-positive).
- **legendarykaiouji** (2025-08-14, dfwcqk): the hypothesis that the
  SalPhaseIon section is *"a work around for those that couldn't continue
  from phase3.2"* (SalPhaseIon as an alternate branch), plus a quoted
  phrase found in no mirror or corpus — *"The rabbit hole goes deeper than
  you think. Keep searching, explorer."* — whose normalized forms are
  oracle-negative.

## 4. The platform/creator presence (non-puzzle)

- **u/gsmgio** — the platform's official account — two promo submissions
  (2020-12-07, 2021-07-01).
- The trading bot's marketing predates the puzzle: a 2018-08-20 review
  (`beta.gsmg.io`), a 2019-01 r/btc post **removed by moderators** (a
  censorship-mirror bot preserved it), a 2020-12 shill, and the 2021-11-24
  referral-spam wave (one account, four subreddits, same day).

## 5. The negatives

- **The prize address** appears only in balance-check links.
- **No Reddit post quotes a stage password, token run, or blob** beyond the
  help-thread transcription (which matches the authenticated reassembly).
- **No creator posts anywhere**; r/bitcoinpuzzles held the 2019 solver wave
  and then drive-by questions.
- **The SalPhaseIon token**: five comments total (2023–2025) — none decodes
  anything new.
- Everything cryptographic in these threads corroborates the record's
  existing reconstructions; the value is provenance dating and the claims
  above.
