# FORKS.md — map of the fork merge

This repository began as the public hints archive for the GSMG.IO 5 BTC puzzle
(`puzzlehunt/gsmgio-5btc-puzzle`). On 2026-12-10 a survey of the public forks was done
and the nine forks with useful content were merged into the local branch
**`master-kenorb`** (kenorb's aggregator, which was already 48 commits ahead of
upstream). This document records what each fork brought, where the material lives now,
and the trust level of each top-level document inherited from the merges.

**The source of truth for the puzzle's state remains `ENDGAME.md`.** No document listed
here overrides the hard oracle defined there.

## Remotes

`origin` points at the canonical repository `puzzlehunt/gsmgio-5btc-puzzle`. The
surveyed forks stay registered as remotes to preserve provenance:

| Remote | Merge disposition | What it brought |
|---|---|---|
| `loginwashere` | merged | phase-numbered negative-results ledger (Nov 2026), `scripts/` |
| `BESCLLC` | merged | yellow/blue-primes claim `(-41,-17)` (**unverified**); its `solver/` files that collided with the local ones were kept under `solver/bescllc/` |
| `devjotaduo` | merged | 145 commits, incl. the observation that 23/16/7 come from the *Matrix Reloaded* script |
| `halbgott29a` | merged | `findings-update-2026-11` — session findings, oracle validation, negatives |
| `Naddiseo` | merged | 2026-07-12 hints, `unverified/11110.md`, `ANALYSIS.md` (MISSING_INFO.md merged into `docs/GSMG_GAP_ANALYSIS.md`) |
| `hossein2002426` | merged | Salphaseion probes (`results/`, `research/`, `scripts/`); their README rewrite was preserved as `docs/salphaseion-decode-notes-hossein.md` |
| `sebasa` | merged | Salphaseion decoding info, `assets/decentraland-assets/spectogram.png`, `assets/phase0-assets/follow_the_white_rabbit.png`, `bruteforce/` kit |
| `consigcody94` | merged | verified-chain research doc; `GAP_ANALYSIS.md` came from one of its `claude/` branches (now `docs/GSMG_GAP_ANALYSIS.md`) (now `docs/GSMG_GAP_ANALYSIS.md`) |
| `rutherlesprojetos-bit` | merged | password tests; the November 2025 batch of Portuguese docs (`RESUMO_FINAL.md`, `SOLUCAO_PENDENTE.md`, `RECOMENDACOES.md`, `ANALISE_E_PROXIMOS_PASSOS.md`, `INDEX.md`) |
| `nathansenn`, `loureed691`, `hethsnow`, `Bradferd247`, `giorgos3215` | contained | their content already arrived via the merges above (`docs/GSMG_SALPHASEION_COSMIC_CRACKING_ATTEMPTS.md` came from a nathansenn `claude/` branch; `SOLUTION.md`/`QUICKREF.md` from a loureed691 `copilot/` branch); no separate merge was needed |
| `tanonen`, `Sazapz`, `Botchendal777`, `deramatamara-lab` | not merged | no relevant new content (junk forks) |

## Resolution decisions

- **Dropped in resolution:** the README claim that the XOR of the seven tokens
  (`matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`,
  `yourlastcommand`, `secondanswer`) "decrypted" Cosmic Duality with the derived key
  `a795de11…`. It is a padding accident: `docs/GSMG_SALPHASEION_COSMIC_CRACKING_ATTEMPTS.md` records the same test
  as *garbage*, and `ENDGAME.md` §4.C classifies `a795de11`/`818af53d` as noise. The
  claim survives only as a refuted record in `docs/GSMG_GAP_ANALYSIS.md` (which presents it as
  "SOLVED" — see the warning at the top of that file).
- **Restored:** the hint-image deletions two forks made (`hints/` remains complete).
  The follow-up cleanup also restored `assets/phase0-assets/puzzle.png` (the challenge's own grid/rabbit/QR
  image) and its README reference, which kenorb's text-inlining commit had removed.
- **Preserved with attribution:** hossein2002426's README rewrite became
  `docs/salphaseion-decode-notes-hossein.md` instead of replacing the aggregator README.
- **No collisions:** where a fork's files collided with local ones (BESCLLC's
  `solver/`), the fork's material was kept in its own subdirectory
  (`solver/bescllc/`).

## Trust level of the top-level documents

| Document | Origin | State |
|---|---|---|
| `README.md` | kenorb (aggregator; upstream hints archive) | current — phases 0–3.2 |
| `ENDGAME.md` | kenorb | **source of truth** for the endgame |
| `FINDINGS.md` | kenorb (sessions 1–3, Nov 2026) | reproduced negatives, current |
| `AGENTS.md`, `CLAUDE.md` | kenorb | working guide, current |
| `ANALYSIS.md`, `MISSING_INFO.md` | Naddiseo (Dec 2025) | dated snapshot; balance/state of the time — MISSING_INFO merged into `docs/GSMG_GAP_ANALYSIS.md` |
| `docs/GSMG_SALPHASEION_COSMIC_CRACKING_ATTEMPTS.md` | nathansenn via agent (Nov 2025) | negative-results record — valid as history |
| `GAP_ANALYSIS.md` → `docs/GSMG_GAP_ANALYSIS.md` | consigcody94 via agent (Dec 2025) | **contains a refuted claim** ("7 passwords SOLVED"); see the warning at its top |
| `SOLUTION.md` → `docs/GSMG_SOLUTION_GUIDE_FORK.md`, `QUICKREF.md` | loureed691 via copilot (Jan 2026) | covers phases 0–3.2 only; the "Complete Solution Guide" title overclaims — see the note at its top |
| ~~`INDEX.md`, `RESUMO_FINAL.md`, `SOLUCAO_PENDENTE.md`, `RECOMENDACOES.md`, `ANALISE_E_PROXIMOS_PASSOS.md`~~ | rutherles (original author), Nov 2025 | the whole early-phase Portuguese doc set was **consolidated and dropped** on 2026-12-10: `ANALISE_E_PROXIMOS_PASSOS.md`'s unique content (the original 14×14 matrix statistics) and the batch's unlisted password negatives (HASHTHETEXT combinations, small permutation sets) were merged into `ANALYSIS.md`; everything else was already covered there or in `docs/GSMG_SALPHASEION_COSMIC_CRACKING_ATTEMPTS.md`. Recoverable from git history if needed |

## Directories brought in or expanded by the forks

| Directory | Origin | Contents |
|---|---|---|
| `results/`, `research/`, `raw/` | hossein2002426 | Salphaseion probes: results TSV, verified reading chain (the document itself disclaims being a private key), raw decode source |
| `scripts/` | hossein2002426/loginwashere + root helpers | Salphaseion probes and simulation scripts; on 2026-12-10 the loose root helper scripts (`solve_puzzle.py`, `cipher_tools.py`, the `test_*` password testers, `tg_monitor.py`, …) were moved here — they still expect the **repo root as working directory** (their data-file paths are root-relative) |
| `bruteforce/` | rutherles/sebasa | password-testing kit (`web_brute.py`, wordlist, phase secrets) |
| `reports/` → `results/puzzle_simulation.html` | Naddiseo | the generated simulation report (the `reports/` dir retired 2026-12-12 — its name collided with `docs/` and `_work/*/REPORT.md`); generated by `scripts/puzzle_simulation.py` |
| `unverified/` | upstream + Naddiseo | unverified solutions, per the upstream convention |
| `wordlists/` | kenorb | wordlists (`bip39/`, `gsmg/`, `matrix/`) |
| `docs/` | kenorb | ~200 endgame audit pages (`GSMG_*.md`, MOCs, `Brainstorms/`); per-phase index in `docs/GSMG_PHASE_INDEX.md` |
| `solver/bescllc/` | BESCLLC | the fork's `solver/` files, preserved without colliding |
