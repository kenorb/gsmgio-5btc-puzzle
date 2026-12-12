# AGENTS.md — the single guide for anyone working in this repository

Applies to Claude Code, Codex and humans. `CLAUDE.md` imports this file and adds Claude-only notes. Respond and document in Brazilian Portuguese.

## What this is

A public hints-and-research file for the **GSMG.IO 5 BTC puzzle** (https://gsmg.io/puzzle).
Phases 0 through 3.2 are solved and documented in `README.md`. The final phase
(**SalPhaseIon / Cosmic Duality**) is **unsolved**: the prize remains intact at
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` (~1.256 BTC; the creator halves it at every halving).
This is not a software project: there is no build, lint or tests. There are research
scripts in `solver/`, each with its own controls.

## Read in this order

**Before working in any subdirectory, load that directory's own `AGENTS.md`** —
they carry per-directory inventories and evidence-handling rules. Every
working directory has one (`find . -name AGENTS.md` lists them): `docs/`,
`hints/` (+ `hints/voice/`), `assets/` and its seven stage dirs, `notebooks/`,
`corpus/`, `unverified/`, `wordlists/` (+ its three), `bruteforce/`, `_work/`,
`results/`, `scripts/`, `tools/`.

1. **`ENDGAME.md`** — the single endgame report: verbatim data, creator hints,
   proven facts, **the table of what has already been refuted**, the only open structural
   lead, and the working rules. No new hypothesis without checking the table.
2. **`README.md`** — the phase 0–3.2 solution, verbatim page transcriptions.
3. **`docs/RESEARCH-INDEX.md`** — the index of the experiment reports
   (`_work/<experiment>/REPORT.md`), each with its negative's exact coverage.
4. **`solver/README.md`** — the kit, the oracles and the script taxonomy.
5. **`docs/history/`** — the old chronological notebook and dated notes. Contains claims
   already refuted ("canonical", "validated", "35 blocks"); for archaeology only.
6. **`FORKS.md`** — the map of the fork merge: what each remote brought, where it lives,
   and the trust level of each top-level document inherited from them (`docs/GSMG_SOLUTION_GUIDE_FORK.md`,
   `docs/GSMG_GAP_ANALYSIS.md`, `ANALYSIS.md`, …).
7. **`FLOWS.md`** — the phase-chain and blob-chain diagrams (mermaid), plus the two
   converted Obsidian canvases (the walkthrough board; the recognition-chain frontier).
8. **The platform summaries** — `docs/GSMG_TELEGRAM_SUMMARY.md`,
   `docs/GSMG_BITCOINTALK_SUMMARY.md`, `docs/GSMG_REDDIT_SUMMARY.md` — the community
   record per venue (the export chain, the thread censuses, the claims registers).
9. **`notebooks/`** — the per-stage walkthrough notebooks (moved from the root; run
   from that directory — their data paths are `../assets/…`).
10. **`TODO.md`** — the open items, each with what would close it.
11. **`PLAN.md`** — the strategic plan above them: the ranked approaches, the
    method discipline, and what would change the plan.

## Layout

| Path | Contents |
|---|---|
| `README.md` | phases 0–3.2: hint → reasoning → password/command → result |
| `ENDGAME.md` | the single endgame report (the state's source of truth) |
| `AGENTS.md`, `CLAUDE.md` | this guide; the second only imports the first |
| `FLOWS.md` | the phase-chain / blob-chain / frontier diagrams (mermaid; converted from the Obsidian canvases in `docs/`) |
| `TODO.md` | the open-items index (checkboxes; each item carries its closing condition and evidence) |
| `PLAN.md` | the strategic plan: the ranked approaches, the method discipline, the decision points |
| `ANALYSIS.md`, `docs/GSMG_ENDGAME_CRYPTANALYSIS.md` (was root `FINDINGS.md`), `docs/GSMG_SOLUTION_GUIDE_FORK.md` (was root `SOLUTION.md`), `QUICKREF.md`, `HINTS.md`, `TIMELINE.md`, `docs/GSMG_VOICE_NOTES.md` (was root `VOICE-NOTES.md`) | the fork-era and working records — see `FORKS.md` for each one's provenance and trust level; `ANALYSIS.md` is the maintained current-state analysis, `FINDINGS.md` the endgame cryptanalysis (distinct from `tools/gsmg/FINDINGS.md`, the phase-ledger) |
| `FORKS.md` | map of the fork merge: remotes, resolution decisions and trust level of the top-level documents |
| `docs/` | ~200 endgame audit pages (`GSMG_*.md`, MOCs, `Brainstorms/`); per-phase index in `docs/GSMG_PHASE_INDEX.md` |
| `unverified/` | unverified solutions (the upstream convention for solution PRs) |
| `results/`, `scripts/` | hossein2002426's Salphaseion probes (TSV, probe script); the reading chain moved to `docs/GSMG_SALPHASEION_CHAIN_ROUTE_2026_07_12.md` and the raw decode source to `assets/salphaseion-assets/` |
| `bruteforce/`, `wordlists/` | password-testing kit and wordlists |
| `assets/phase1-assets/` … `assets/salphaseion-assets/`, `assets/decentraland-assets/` | per-stage evidence (page screenshots, blobs, the Decentraland audio) — each with its own `AGENTS.md` inventory and rules |
| `docs/RESEARCH-INDEX.md` | index of the `_work/` reports |
| `docs/history/` | `ENDGAME_chronological_2026.md`, old notes and plans |
| `solver/` | the kit `experiments/claude_endgame_2026_09_02/gsmg_common.py`, `oracles.py`, verifiers, closed campaigns |
| `_work/<experiment>_<date>/` | report + final run (the `.gitignore` lets `*.md` and some `summary/spec/controls/final_qa.json` in) |
| `_work/archive/`, `_work/gsmg_live_2026-09/` | site captures (Wayback and the revived site), original images |
| `result.json`, `ChatExport_*/` | Telegram exports of the "GSMG Puzzle Solvers" group — **local, never commit**; see "Local data" |
| `scripts/tg_monitor.py` | local group monitor (telethon; credentials outside the repo) |
| `tools/codex_pair.py` | Codex CLI invocation with fixed limits (see "Paired work") |

**Local data.** `result.json` (up to 2026-07-08) and `.codex/` exist only on the main
checkout (the owner's machine); in a worktree, use that checkout's absolute path
(`solver/scorer.py` already does, and the `.pkl` caches rebuild in any copy). The later
intact exports live in the owner's Downloads folder: the 2026-09-08 export (2025-09-01 →
2026-09-08) and the 2026-09-17 export (04/09 → 17/09); the 09-08 copy on the main checkout
is truncated.

## Versioned skills

The canonical copy of each skill is `.agents/skills/<name>/SKILL.md` (Codex reads from there);
`.claude/skills/<name>/SKILL.md` is a **byte-identical** mirror (Claude Code reads from there; no
symlink in this clone). Edit the canonical, copy to the mirror and check with
`git diff --no-index .agents/skills/<name>/SKILL.md .claude/skills/<name>/SKILL.md` (empty output).
A new skill only enters git with the matching `.gitignore` exception, in both directories.
Use only the one matching the work:

| Skill | When to use |
|---|---|
| `research-swarm` | an open question calls for competing hypotheses and evidence synthesis |
| `related-problem-ladder` | a mechanism needs testing on a smaller instance before scaling the campaign |
| `proof-certificate` | a claim needs independent verification or a formal proof before being treated as fact |
| `solve-phase` (Claude only) | reproduce a phase's sha256 → AES pattern; Codex runs `.claude/skills/solve-phase/solve.sh` directly |

## Golden rules

1. **Only the hard oracle declares a solution:** a 32-byte privkey whose h160 (compressed or
   uncompressed pubkey) matches `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` (pubkey `04f4d1bb…bf33559`) or
   `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa` (the halvings' destination; prize condition unconfirmed,
   `ENDGAME.md` §3.11), or an AES blob opened whose plaintext carries forward as in the phases: a
   nested blob that in turn opens, a key matching one of the targets, or text describing the next
   step and read identically by the `openssl` CLI and a second implementation. The semantic signals
   (≥ 85 % ASCII, plausible WIF/hex64, a nested openssl `Salted__` blob, an EBCDIC cp273 signature
   like the phase-3.2 plaintext) mark a **candidate**, and the `hard` of `G.try_password_all` means
   candidate. A candidate only becomes a solution through the `proof-certificate` certificate.
   **Valid PKCS7 padding alone is noise (1/255 at scale).** A valid BIP39 checksum is not a
   solution. An English score is triage, never proof.
2. **KDF:** `openssl enc -aes-256-cbc -pass pass:<password>` with EVP_BytesToKey **SHA256**
   (openssl ≥ 1.1.0). The authenticated blobs of phases 2, 3 and 3.2 open **only** this way; MD5 is
   a secondary control. `G.try_password_all` tests both by default (`kdf="both"`); the report
   states which were covered. The `Salted__` header proves `-pass`/`-k`, not the cipher.
3. **Before coding:** write the hypothesis in prose, finite and falsifiable; check the refuted
   families table in `ENDGAME.md`; run a positive control (phase 2 opens with
   `sha256hex("causality")`; the checkerboard reproduces 3.2.2); run a matched null (≥ 100
   shuffles preserving counts; N/A justified in a deterministic proof). For text scores use
   `solver/primos_2026_09_17/clean_scorer.py`: the `solver/scorer.py` learned the quadgrams from
   `dbbi` itself and inflates readings rich in a–i. **New campaigns** are welcome: new creator
   input, a reproduced coverage gap (like `ENDGAME.md` §3.13) or a family missing from the table
   are strong reasons to open one; creative hypotheses and untested combinations are also welcome.
   The stopping condition is the campaign's `spec.json`.
4. **Complexity ceiling:** the creator built the puzzle in "couple hours" with online tools
   (sha256, openssl, CyberChef, dcode). Hypotheses aligned with the simple tooling tend to pay
   off faster; creative approaches and non-obvious layers remain welcome.
5. **Record every valid padding with the plaintext in hex** (`G.try_password_all` already does)
   for retroactive sweeping when the oracle improves.
6. **Never pursue anyone's real identity.** "Close friends have the best chance" is a hint about
   the type of answer, not an invitation.
7. **When closing a campaign:** `_work/<name>_<date>/REPORT.md` (hypothesis, exact coverage,
   controls, null, result, what was left out); reproducible scripts in `solver/` (the `.gitignore`
   blocks scripts inside `_work/`); a row in `docs/RESEARCH-INDEX.md`; an entry in `ENDGAME.md`
   **only** if it changes the map (new fact, closed family, an oracle correction). Negatives are
   a valid result and must be written as such.
8. **Git:** `origin` is the canonical repository `puzzlehunt/gsmgio-5btc-puzzle`; the
   aggregated fork work lives on the `master-kenorb` branch, with the source forks kept
   registered as remotes (map and resolution decisions in `FORKS.md`). Commits in pt-BR
   (conventional commits). Several agents work in parallel: check `git status` and stage
   only your own hunks; never revert someone else's uncommitted work. Never use plain
   `git stash`: the stack is shared between worktrees; use a WIP commit.

## The repository is standalone

This repository is standalone: **every path a script or document uses resolves inside the
repository root.** Nothing is referenced by a fixed path outside it — no sibling repositories,
no hosting workspace, no user directories, no absolute paths.

- **External material enters as a copy.** If a script needs a file that lives outside, the
  file is copied to the appropriate place inside the repository and the script switches to
  the root-relative path. The copy is committed together with the script that uses it.
- **The run convention is the repository root.** The scripts' relative paths assume it;
  sibling-module imports resolve through the script's own directory.
- **The pre-commit check is mandatory:** a sweep for paths that escape the root — workspace
  prefixes, sibling paths, absolute paths, home — in scripts and in prose. The commit only
  passes clean; anything dirty gets cleaned first.
- **The prose follows the same rule:** cited material must be in the repository; the
  provenance of external copies describes the origin without leaving a usable path.
- **Other tools' internal notation stays out** of the notes: what counts is the general
  description of what was tested, not a specific tool's syntax.

## Swarm investigation mode

Use this mode for an open question with more than one reasonable hypothesis;
do not use it to repeat closed campaigns or inflate an enumeration without a premise.

1. **Contract before parallelizing.** Record in `_work/<campaign>_<date>/spec.json` the
   question, the success oracle, hypotheses, counter-hypothesis, sources, parameters, positive
   control, null, stopping condition and the owner of each file. Split the fronts by
   independent mechanisms, not by arbitrary slices of the same search.
2. **Thesis against construction.** Where applicable, one front looks for a regularity or
   invariant; another looks for a construction that violates it. Both must attack the same
   claim and state what would refute them. Do not force the pair when there is no concrete
   antithesis.
3. **The bridge problem before the expensive campaign.** If the operation is still uncertain,
   first solve a smaller instance that preserves the mechanism. A step is only useful when it
   differentiates hypotheses, calibrates the oracle or eliminates a parameter. A step's result
   is not the puzzle's solution.
4. **Exchange findings in verifiable form.** Each front publishes in
   `_work/<campaign>_<date>/<front>/FINDINGS.md`: the observed fact, the inference, sources or
   hashes, coverage, controls, limits and the next question. Do not pass along a conclusion
   without reproducible evidence, nor sensitive/bulky material outside the Git rules.
5. **Synthesis with exact sets.** Before combining results, compare bytes, passwords,
   parameters and targets; state overlap and do not silently drop duplicate attempts. The
   synthesizer separates what was proven from what merely gained priority.
6. **Certificate before declaring victory.** A supposed key or opening goes through an
   independent implementation. A finite coverage needs hashes, checkpoints and reconciliation.
   For a general mathematical claim, formalize in Lean or another verifier when the model is
   defined and the tool available; the formal proof does not replace validating the puzzle
   modeling.
7. **Organization and ownership.** Reproducible scripts live in `solver/<campaign>/<front>/`;
   the report and the final run in `_work/<campaign>_<date>/`. Each front writes only in its
   own directories. The coordinator owns `spec.json` and `REPORT.md` and proposes in the
   report the delta for the index and for `ENDGAME.md`. Whoever integrates the PR into
   `master` applies and reconciles that delta, and only that role edits those two global
   files. For concurrent changes to the same module, use separate worktrees or serialize the
   editing. The campaign closes with `REPORT.md`, an index row and an `ENDGAME.md` delta
   only if the map changed.

There is no fixed quota of agents, hours or attempts. Scale only until the declared
independent hypotheses are covered; the criterion is evidence quality, not execution volume.

## Paired work (Claude Code ↔ Codex CLI)

The operating protocol — the `tools/codex_pair.py` wrapper, resumption rules
and the Claude-side invocation details — lives in
[`CLAUDE.md`](CLAUDE.md) (it is Claude Code's operating manual). The rules
that bind both agents here:

1. **Parallel writing requires an own branch/worktree** (`claude/<campaign>`, `codex/<campaign>`).
   Read-only calls may run on the coordinator's worktree. `master` only receives merges via
   PR; before merging, bring `master` into the branch.
2. **One coordinator per campaign**: whoever wrote the `spec.json` owns it and the
   `REPORT.md`. The other agent returns findings and writes only in
   `solver/<campaign>/<front>/` and `_work/<campaign>_<date>/<front>/`. The index and
   `ENDGAME.md` belong to whoever integrates the PR (swarm, item 7).
3. **What is exchanged is evidence**: facts, inferences, commands, artifacts, coverage and limits,
   in the `FINDINGS.md` format. An agent's response is input; the coordinator reproduces whatever
   is decisive before publishing. Transcripts stay local; what gets published goes in the report.

## Environment

- **Python:** the main checkout's Python 3.12 install (the only interpreter with the
  dependencies: pycryptodome, coincurve, ecdsa, base58, mnemonic, bip_utils, numpy, PIL,
  pyopencl, opencv-python-headless).
- **Processes and disk:** the C: drive lives nearly full, and the pagefile grows on it under RAM
  pressure. On 09/18, with 20 workers across six fronts, it reached 41.6 GB and zeroed the disk.
  Add at most 12 processes across all parallel fronts, counting the reviewers.
- **Node 24** for the `.cjs`; **Go 1.26** for `solver/mitm16_dbbi_hex/` and
  `solver/prize_nonce_bsgs/`; **GPU** RTX 5060 Laptop (OpenCL via driver; no nvcc/MSVC).
- **Kit:** `import sys; sys.path.insert(0, r"…\solver\experiments\claude_endgame_2026_09_02"); import gsmg_common as G`
  → `G.DBBI`, `G.FAED`, `G.BLOBS{SMALL,COSMIC,TAIL32}`, `G.MATRIX_README`, `G.SPIRAL`,
  `G.COLORED`, `G.aes_try`, `G.try_password_all`, `G.semantic`, `G.nested_blob`,
  `G.ebcdic_sig`, `G.priv_hit`, `G.fast_priv_scan`, `G.checkerboard_decode/encode`,
  `G.bifid`, `G.z_method`. `python gsmg_common.py` runs the self-test. The kit resolves `solver/`
  by its own location, so in a worktree it uses the worktree's oracles. Historical scripts in
  `solver/` still import the kit by the main checkout's absolute path. In a new campaign,
  import by the script-relative path and record the kit's commit and hash in the report.
- **Codex:** `.codex/config.toml` and `.codex/agents/telegram-digger.toml` are local (ignored)
  and only exist on the main checkout. In a worktree, Codex's `telegram_digger` subagent is not
  registered. For it to load, Codex must run on the main checkout with the global config
  (`codex_pair.py --cwd <main checkout> --user-config`), which also brings the global MCPs and
  `web_search`. Without that, use Claude's `telegram-digger`. The agent searches the
  web without dumping it into context. The global `~/.codex/AGENTS.md` (ECC) describes software projects:
  there is no `docs/CODEX-NAVIGATION-GUIDE.md` here, no pipeline, no TDD, no index to run.

## How the puzzle solves (the phase 0–3.2 pattern)

1. A hint (an image, text, a Matrix/Alice/genesis-block/chess/HSM reference…) reveals
   keywords.
2. The words are concatenated in a specific order, with case and spaces preserved
   (the README notes `/(aBa, connected enf)`), and passed through **SHA256**; the hex is the password.
3. The next stage's text is **AES-256-CBC in base64** (`U2FsdGVk…`), opened with
   `openssl enc -aes-256-cbc -d -a -pass pass:<sha256>`.

Phase 3.2 added Beaufort (key `THEMATRIXHASYOU`), EBCDIC 1141 and a straddling
checkerboard (VIC). The final page teaches two decoders (a/b → binary → ASCII;
a–i,o → decimal → hex → ASCII) and leaves `dbbi` and `faed` without a known decoding.

## The state in one sentence

Every decryption in the chain is now OPEN (phases 0–3.2, the SalPhaseIon tokens, all
three endgame AES blobs — `VERIFICATION.md` §3/§15); what remains unsolved is the
interpretation/route from the opened plaintexts to a puzzle-owned address, the third
door's preimage, and the two-keys combine — each needing a rule of the creator's from
the 2020 window read on a non-textual object, or a fresh hint.
