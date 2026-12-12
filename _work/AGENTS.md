# _work/ — the campaigns' working area

The experiments' working area: one directory per campaign, the site
captures, and the timestamped chat transcript. **Most of this tree is
local-only** — see the git mechanics below before assuming anything here is
in the repository.

## Layout

| Path | What it is |
|---|---|
| `<experiment>_<date>/` | one directory per campaign, the swarm contract's home: `spec.json` (the frozen scope, owned by the coordinator) → `<front>/FINDINGS.md` (per-front evidence) → `REPORT.md` (the final report). The root `AGENTS.md`'s "Swarm investigation mode" defines the contract |
| `archive/` | the site captures — **tracked**: the five pre-parking endgame HTML captures (2023-06 → 2025-10), the revived-site capture set, the eight tile PNGs, `Puzzle_full.png`, the gsmg-archive-org mirror |
| `chat_transcript.txt` | the **timestamped twin** of the Telegram export (51,177 messages, 2019-04-20 → 2026-06-12, `[dd.mm.yyyy hh:mm:ss UTC-05:00] Name` headers) — the dating/speaker authority for the export's early pages; tracked |
| `gsmg_live_2026-09/` | the revived-site capture set (2026-09) — tracked |
| `telegram_<date>/` | the per-export review extracts (contact sheets, overlap records, replay JSONs) — **local-only** (the original reviewer's environment) |
| `codex_pair/<stamp>_<uuid>/` | the Codex-bridge run folders (`response.json`, `events.jsonl`, `meta.json`) — local-only, outside git by design |
| `monitor_pistas/` | the daily watch routine's reports — **fully gitignored** |
| `endgame_review_2026-09-11/`, `denis_full_corpus/`, … | the one-off analysis extracts — local-only unless force-added |

## The git mechanics (read before committing anything here)

- `_work/` is **gitignored by a blanket rule** (`.gitignore`'s late
  `_work/` line). The earlier exception block (`!/_work/**/*.md`,
  `summary.json`, `spec.json`, `controls.json`, `final_qa.json`,
  `independent_verification.json`, the archive captures) is **overridden by
  that blanket for new files** — the 742 already-tracked files stay tracked,
  but anything new needs `git add -f _work/<path>`.
- **What deserves tracking**: a campaign's `spec.json`, `REPORT.md`, and
  its per-front `FINDINGS.md` — the reproducibility record. **What stays
  local**: extracts, dumps, media, contact sheets, credentials-adjacent
  material, and anything bulky (the repo's disk discipline).
- **Cite untracked `_work/` paths as local-only** — the documents that
  reference them (the Telegram reviews, the endgame-review pointer) mark
  them as the original environment's files; a clone consumer cannot see
  them. If a result JSON matters to the record, commit it under `docs/evidence/`
  or beside the script in `tools/gsmg/` instead.

## Rules

- **Never commit the Telegram exports or credentials** — `result.json` and
  `ChatExport_*/` live at the repository root, local-only by the root
  `AGENTS.md`'s "Local data" contract; nothing from them is copied into git
  beyond the mined/derived artifacts the exceptions allow.
- **One directory per campaign, named `<experiment>_<date>`** — do not
  stack campaigns in a shared directory; the coordinator owns `spec.json`
  and `REPORT.md`, each front writes only its own `FINDINGS.md`.
- **Do not prune other campaigns' directories** — cleanup is per-campaign,
  by the campaign's owner, with the temp-file discipline (literal paths
  from the create-time list, never a shared-directory glob).
- **The campaign closes with its record**: `REPORT.md`, an index row in
  `docs/RESEARCH-INDEX.md`, and an `ENDGAME.md` delta only if the map
  changed — the working files stay here, the conclusions move to `docs/`.
- Transcripts and raw exports stay local; what gets published goes in the
  report (the paired-work rule).
