# GSMG.IO 5 BTC — open items

The open-work index: every item carries **what would close it** and where its
evidence lives. Sources of truth: `ENDGAME.md` (the state), `VERIFICATION.md`
(the reproductions), `docs/RESEARCH-INDEX.md` (the experiment index), the
per-platform summaries. Discipline: check the declared coverage before
reopening a family; a negative without a witness is not a record.

## The endgame route (the main line)

- [ ] **The interpretation/route** — find the operation connecting the opened
  plaintexts to a puzzle-owned address (2,802 candidate/serialization pairs +
  16 combine constructions + ~9.1M replay candidates: 0). *Closing:* a derived
  key matching a puzzle-owned address on a real derivation, or a blob opening
  with valid padding **and** readable plaintext reducing to such a key.
  *Evidence:* `ENDGAME.md` §3/§6, `VERIFICATION.md` §3–§4.
- [ ] **The two-keys combine** — creator-voice: two private keys, both findable
  by solving; the combine rule is unknown. *Closing:* a rule producing both
  keys (or the prize key). *Evidence:* `ENDGAME.md` §2; the checkpoint work.
- [ ] **The yin-yang / next phase** — creator-named ("2 hours max" once
  reached); unfound. *Closing:* a creator statement or a demonstrated entry.
  *Evidence:* `ENDGAME.md` §2, the Telegram record.
- [ ] **The open lead: `yellowblueprimes` in `dbbi`** — the L83/L84
  segmentations (23 primes, 16 `b` + 7 `be`) are reproduced; the **consumer is
  unknown**. *Closing:* a rule turning the segmentation into an operation.
  *Evidence:* `ENDGAME.md` §6.

## Ready work not executed

- [ ] **The GPU AES 16!-bijection brute** — the OpenCL kernel is built and
  validated end to end (`solver/gpu_aes16_dbbi_hex/`), 44 M/s → **132 h per
  variant**; not launched. *Closing:* a launch with a deadline, or a reason to
  retire it. *Evidence:* `ENDGAME.md` §5.

## SalPhaseIon's open parts

- [ ] **S01+S02 — the 91-symbol a-i pair** — the length rhyme with the VIC
  message; the paired readings tested negative. *Closing:* a construction
  producing readable text. *Evidence:*
  `docs/GSMG_SALPHASEION_COMPLETION_PLAN.md` §1/§4.
- [ ] **The post-`btcseed` stream** — the 96-row battery negative; untested:
  the output as Bifid ciphertext under a different key, the z-split runs, the
  "140 on primes" hint taken literally. *Closing:* a decode. *Evidence:* the
  completion plan §3–§4.
- [ ] **The route question** — is SalPhaseIon the main line or a branch ("a
  work around for those that couldn't continue from phase3.2")? *Closing:* a
  creator statement. *Evidence:* the completion plan §4.
- [ ] **Part 2 — the 78-symbol segment** — unresolved; the controlled tests
  negative. *Evidence:* `docs/salphaseion-decode-notes-hossein.md` §5.1.
- [ ] **Part 4's odd/even substreams** — the corrected split (even =
  b/c/d/e-only, 281); no accepted plaintext. *Evidence:* the decode notes
  §5.2, the completion plan §1.

## Community-thread follow-ups

- [ ] **J's promised SalPhaseIon recipe** (account `user5677911315`) —
  undisclosed; becomes testable with the exact input bytes, password/KDF,
  output and independent validation. *Evidence:* the 11-17 review.
- [ ] **The 5-byte padding suffix's provenance** (Boulayo's `adipfBrr`) —
  derived from an independently named artifact, or mined against the
  ciphertext? *Evidence:* the 10-07 review + NEW_PATHS.
- [ ] **LOGIN/PEX's upgrade** — the exact image-coordinate list producing
  `BGVUDIFGQEVPFI`, the rule selecting NEVERFAIL and shifts 5/12, the
  FAED→87-bit mapping. *Evidence:* the 11-17 review.
- [ ] **The undisclosed claims** — Boulayo's ten BTCSEED characters, Lexane's
  stages, Bx's paper setup, Good Job Oleg's completion. *Evidence:* the 11-17
  review.
- [ ] **The creator's unanswered threads** — the typo question (is the spelling
  deliberate?), FEFEFE's role, what "42" selects. *Evidence:* the 11-17 review.
- [ ] **The typo-channel hypothesis** — a narrowly defined comparison of the
  authored spelling differences against the native 1,539-letter stream.
  *Evidence:* the 11-17 review §2.

## Parked branches (reopen only on the stated condition)

- [ ] **The responsive-wrap branch** — reopen only if primary evidence fixes a
  viewport, column count or resize action. *Evidence:*
  `docs/GSMG_SALPHASEION_RESPONSIVE_WRAP_AUDIT.md`.
- [ ] **The urlscan/archive branch** — reopen on a capture whose main-document
  hash is not one of the pinned variants. *Evidence:*
  `docs/GSMG_SALPHASEION_URLSCAN_HISTORY_AUDIT.md`.
- [ ] **The `unverified/` intake** — the entries await verification; promotion
  on an escrow/oracle hit. *Evidence:* `unverified/AGENTS.md`.
- [ ] **The DBBI/FAED side quest** — creator-deprioritized; reopen on a creator
  statement naming it main-line. *Evidence:* `ENDGAME.md` §4.B.

## Tooling / hygiene

- [ ] **The standalone sweep script + pre-commit hook** — the rule's mandatory
  check is unimplemented (`scripts/check-standalone.py` proposed; it would
  catch the escaping-path class automatically). *Evidence:* `AGENTS.md`,
  "The repository is standalone".
- [ ] **The voice notes' re-pass** — the tiny-model transcriptions deserve a
  base/small re-pass. *Evidence:* `docs/GSMG_VOICE_NOTES.md`.
- [ ] **The phase index's maintenance** — new phase docs append their row (the
  2026-12-12 backfill closed 16 gaps). *Evidence:* `docs/GSMG_PHASE_INDEX.md`.
- [ ] **The `_work/` extracts** — the per-window Telegram extracts are
  local-only; commit a result JSON under `docs/evidence/` when it matters.
  *Evidence:* `_work/AGENTS.md`.

## The watch

- [ ] **The creator's return** — the Telegram group (the creator drops hints
  when active; last posts 2026-11-10/13). *Evidence:* the Telegram summary.
- [ ] **The escrow** — the prize address unmoved (the last check 2026-11-04:
  125,649,674 sat); re-check on any claim. *Evidence:* `ENDGAME.md` §1.
