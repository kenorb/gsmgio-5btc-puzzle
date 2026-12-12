---
type: summary
date: 2026-12-12
status: living
topics:
  - telegram
  - exports
  - reviews
  - creator
---

# GSMG Telegram record — summary

One-page map of the Telegram evidence family: the export chain, each review
window's outcome, the standing conclusions, and where the artifacts live.
Every claim here is backed by the linked window documents; this page adds no
new findings. Companion platform records:
[`GSMG_BITCOINTALK_SUMMARY.md`](GSMG_BITCOINTALK_SUMMARY.md) and
[`GSMG_REDDIT_SUMMARY.md`](GSMG_REDDIT_SUMMARY.md).

## 1. The export chain

| Export | Rows | ID span | SHA-256 (prefix) | Creator posts |
|---|---:|---|---|---:|
| `ChatExport_2026-07-26` (the baseline) | 57,729 | 1–67,267 | — | — |
| `ChatExport_2026-08-09 (1)` | 1,026 | 67,203–68,343 | — | — |
| `ChatExport_2026-08-30` | 1,722 | 68,280–70,186 | — | — |
| *overlay (latest-copy-wins)* | *60,375* | *through 2026-08-30* | — | — |
| *(September 19 export — comparator only, max id 72416; not separately documented)* | — | — | — | — |
| `ChatExport_2026-09-28` | 1,394 | 72247–73868 | `2ca4773e…` | 0 |
| `ChatExport_2026-10-07` | 1,517 | 73817–75648 | `cde17d9b…` | 0 |
| `ChatExport_2026-11-04` | 2,828 | 75556–78805 | `eaf63cfe…` | 0 |
| `ChatExport_2026-11-17` | 3,523 | Nov 4 – Nov 17 (new: 78806–82533) | `dd6c35c5…` | **19** |

- Group identity verified in every review: **GSMG Puzzle Solvers / `1166734859`**;
  creator attribution by the stable account ID **`user9815232`** (never display names).
- The second group (**GSMG Community & support**, 2026-07-29 export, 52,851
  records) is covered by the creator-media completeness audit; the parent
  folder's GSMG-CLEAN corpus uses a later, different export of that group
  (52,913 messages, 2026-09-15) — the counts are not comparable.
- **Artifact locations:** `_work/` is gitignored — the per-window extracts
  (`_work/telegram_<date>/`) live in the original reviewer's environment and
  are not in the merged repository. The committed evidence is the scripts
  under `tools/gsmg/`, the result JSONs beside them, and
  [`evidence/TELEGRAM_REVIEW_2026_11_17.json`](evidence/TELEGRAM_REVIEW_2026_11_17.json).
- The overlay baseline ([GSMG_TELEGRAM_EXPORT_OVERLAY_BASELINE.md](GSMG_TELEGRAM_EXPORT_OVERLAY_BASELINE.md))
  is explicitly "through 2026-08-30"; the later windows are tracked by the
  review chain, not by the overlay.

## 2. The review chain — one line per window

**Historical retrospectives (2019–2025):** the baseline export's
transcript-aligned record is reviewed year by year — [2019](GSMG_TELEGRAM_UPDATE_REVIEW_2019.md) ·
[2020](GSMG_TELEGRAM_UPDATE_REVIEW_2020.md) · [2021](GSMG_TELEGRAM_UPDATE_REVIEW_2021.md) ·
[2022](GSMG_TELEGRAM_UPDATE_REVIEW_2022.md) · [2023](GSMG_TELEGRAM_UPDATE_REVIEW_2023.md) ·
[2024](GSMG_TELEGRAM_UPDATE_REVIEW_2024.md) · [2025](GSMG_TELEGRAM_UPDATE_REVIEW_2025.md) —
each fixing what the creator said, what the solvers established, the claims
and their fates, and the year's disposition. Dates are transcript-aligned
(the early export pages carry no timestamps); authors are named as the chat
knew them.

| Window | Document(s) | Outcome |
|---|---|---|
| residual (Stage-1 sweep) | [residual-discovery audit](GSMG_TELEGRAM_RESIDUAL_DISCOVERY_AUDIT.md) | 1,760-message residual classified: 381 covered, 1,378 noise, **1 new lead** (msg 66722 → Phase 387, `KMODEST` checkpoint); the BTCSEED origin recovered by the technique/surprise axis |
| executable recipes | [executable-recipe residual audit](GSMG_TELEGRAM_EXECUTABLE_RECIPE_RESIDUAL_AUDIT.md) | 142-message frozen lane: 88 covered, 51 noise, **2 real constructions** (FEFE/GF(2) — statistically ordinary; the BTCSEED-rail BIP39 mnemonic — checksum expected by chance, wallet derivation negative); 22 literal roots × oracles = 31,680 attempts, 0 hits |
| media completeness | [creator-media completeness audit](GSMG_TELEGRAM_CREATOR_MEDIA_COMPLETENESS_AUDIT.md) | every declared media file exists locally (0 missing); 39 absent parent records are a reply-graph loss, not a media loss — E2 closed negative |
| 2026-09-28 | [update review](GSMG_TELEGRAM_UPDATE_REVIEW_2026_09_28.md) | 0 creator posts; one recipe shortlisted (DBBI column sums → `ANTIYBCORETNT` — extraction verified, significance unclaimed); the 7-color key and rabbit-XOR proposals preserved as unselected hypotheses; Phases 547/548 completed negative |
| 2026-10-07 | [update review](GSMG_TELEGRAM_UPDATE_REVIEW_2026_10_07.md) + [new paths](GSMG_TELEGRAM_NEW_PATHS_2026_10_07.md) | 0 creator posts; 7 strings + 1 padding claim checked exactly (all negative or explained); DBBI mirrors = scaffold-explained (upper ~7% under host-preserving controls); the 5-byte padding claim is real but its suffix provenance unresolved; **Rabbit/CryptoJS axis closed** (66,436 candidates → 1,397,054 materials → 44,705,728 trials incl. planted controls, 0 hits) |
| 2026-11-04 | [merged review Part 1](GSMG_TELEGRAM_UPDATE_REVIEW_2026_11_17.md) + [independent verification](GSMG_TELEGRAM_INDEPENDENT_VERIFICATION_2026_11_04.md) | 0 creator posts; 21 registered + 11 supplemental strings × 15 forms = 0 hits on every oracle; posted WIFs/addresses checked (none a target); the prize balance independently confirmed (125,649,674 sat — the "swept" claims false); J's undisclosed SalPhaseIon opening downgraded to "unverified" (the 79-byte assumption retracted); the 25,442-page solver archive = bounded negatives, not a reproduction package |
| 2026-11-17 | [update review](GSMG_TELEGRAM_UPDATE_REVIEW_2026_11_17.md) | **the pivot window — 19 creator posts (Nov 10/13)**: *"Yes"* — the final key can be derived from published material; *"Everything is on zeh interweps"*; *"42"* (consumer unknown); *"Im not dislexjsic at all"*; third-party hosting confirmed. LOGIN/PEX = the most concrete partial recipe (one verified interior step, incomplete derivation). No new opening; 84 bounded password attempts negative |

## 3. Standing conclusions (as of 2026-12-12)

1. **No verified endgame opening** in any window. Every padding-class claim
   (1-byte and the 5-byte case) is explained; every disclosed recipe replayed
   negative; every undisclosed claim stays unverified pending exact inputs.
2. **The creator's November 10 answer is primary evidence against a required
   private secret** — stronger than the hidden-laptop/close-friends readings.
   It does not select which public artifacts suffice.
3. **The creator returned in November.** The earlier "silent since 16 July
   2026" note (from the third-party `gsmg-5btc-research` repo, copied into
   the hosting workspace's research page and this clone's timeline) is superseded
   by the 19 direct posts of Nov 10/13 — see the 11-17 review's complete
   creator-message index.
4. **The hosting is third-party** ("We don't even run the server anymore…
   Ask K1ng"; "the puzzle itself is still there. The community archived it") —
   current-site behavior cannot be promoted to creator-authored evidence
   without historical corroboration.
5. **The open threads carried by the family:** J's promised SalPhaseIon
   recipe (account `user5677911315` — still absent); Boulayo's 5-byte padding
   suffix provenance; the undisclosed claims (Boulayo's ten BTCSEED
   characters, Lexane's stages, Bx's paper setup, Good Job Oleg's
   LOGIN/PEX completion); the LOGIN/PEX upgrade requirements (the exact
   image-coordinate list, the NEVERFAIL/shift rule, the FAED→87-bit mapping);
   and the creator's unanswered threads (the typo question, FEFEFE's role,
   what "42" selects).

## 4. Artifact map

| Artifact | Where |
|---|---|
| Per-window checkers + result JSONs | `tools/gsmg/telegram_2026_*_claims_check.py` / `*_result.json`; `telegram_2026_11_04_independent_{verify.py,result.json}`; `telegram_2026_11_17_review.py` |
| Structural replays | `telegram_2026_10_07_structural_replay.py`; `rabbit_cryptojs{,_backfill}.py` + result JSON |
| Sweep/classification audits | `telegram_stage1_residual_classification_audit.py`, `telegram_export_all_hit_context_clusters.py`, `telegram_export_technique_surprise_sweep.py`, `telegram_executable_recipe_residual_audit.py`, `phase387_btcseed_kmodest_checkpoint_audit.py`, `phase394_telegram_recipe_leads_authentication_audit.py` |
| Media audits | `telegram_creator_media_completeness_audit.py`, `telegram_export_anchor_media_triage.py`, `telegram_shortlist_thumbnails.py` |
| Export manifests | `telegram_export_manifest.py`, `telegram_export_overlay_manifest.py` |
| Machine evidence | `docs/evidence/TELEGRAM_REVIEW_2026_11_17.json` |
| Local-only extracts | `_work/telegram_<date>/` (gitignored — original reviewer's environment) |

## 5. Consistency notes (2026-12-12 pass)

- The 2026-10-07 review's message-type list originally read "1,384 text
  messages" — a digit transposition of **1,345**; corrected in place (the
  types must sum to the 1,442 messages that with 39 service events make the
  1,481 new rows, as the structural audit of the same export records).
- The `_work/telegram_*` links in the new-paths document resolve only in the
  original reviewer's environment; annotated there.
- The "silent since 16 July 2026" claims are superseded (§3.3).
- Everything else cross-checked: export SHA-256s, ID spans, row/message
  arithmetic (09-28: 1,190+37=1,227; 10-07: 1,481+36=1,517; 11-04:
  2,641+136=2,777; 11-17: 3,453+54=3,507), the creator-post counts, the
  oracle attempt totals (84; 315; 165; 2,640; 31,680; 44,705,728 incl.
  planted controls), and all cross-referenced documents/scripts exist.
