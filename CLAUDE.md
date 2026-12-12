# CLAUDE.md

@AGENTS.md

Notes only for Claude Code:

- The project's persistent memory lives in the Claude projects' memory directory for
  this project's path, under `~/.claude/projects/` (`MEMORY.md` is the index). It records preferences, environment and the endgame state;
  what is in the repository (`ENDGAME.md`, reports) is not duplicated there.
- Skill `solve-phase` (`.claude/skills/solve-phase/`): reproduces the sha256 → AES pattern
  of any phase. Agent `telegram-digger` (`.claude/agents/`): searches the Telegram export.
- Skills `research-swarm`, `related-problem-ladder` and `proof-certificate`
  (`.claude/skills/`): byte-identical mirrors of the canonical ones in `.agents/skills/`;
  edit there and copy.
- Working with Codex: `python tools/codex_pair.py` (protocol below).
  `result.json` and `.codex/` exist only in the main checkout (see "Dados locais").
- To read new group messages without an export: Telegram Desktop via computer-use, search
  "GSMG Puzzle Solvers", filter "From: Jrk".
- Daily watch routine (app scheduled task, id `gsmg-monitor-pistas`, 08:10 local):
  runs `solver/monitor_pistas.py` (site diff + Telegram via `scripts/tg_monitor.py` if configured),
  reads the group/Reddit and writes `_work/monitor_pistas/relatorio_<date>.md`.
  Reports only; does not commit.

## Paired work (Claude Code ↔ Codex CLI) — the protocol

1. **Parallel writing requires an own branch/worktree** (`claude/<campaign>`, `codex/<campaign>`).
   Read-only calls may run on the coordinator's worktree. `master` only receives merges via
   PR; before merging, bring `master` into the branch.
2. **One coordinator per campaign**: whoever wrote the `spec.json` owns it and the
   `REPORT.md`. The other agent returns findings and writes only in
   `solver/<campaign>/<front>/` and `_work/<campaign>_<date>/<front>/`. The index and
   `ENDGAME.md` belong to whoever integrates the PR (swarm, item 7).
3. **Claude calls Codex** via `python tools/codex_pair.py --prompt-file p.txt [--schema s.json]`.
   By default the wrapper uses `gpt-6-astra` with effort max, `-s read-only` and
   `approval_policy=never`. It ignores the global config, so as not to load foreign MCPs, and keeps
   `windows.sandbox="elevated"`, without which Codex cannot read files. On Windows it
   calls `node codex.js` directly, without going through `cmd.exe`. The prompt goes over stdin. Each
   run gets a fresh folder in `_work/codex_pair/<stamp>_<uuid>/`, outside git, with
   `response.json`, `events.jsonl`, `stderr.txt` and `meta.json`. The `response.json` is checked
   against the schema by `jsonschema`, and `meta.json` stores `thread_id`, exit code, duration, HEAD
   and error. The timeout kills the process tree. `--write` requires `--cwd` with the front's
   directory (or Codex's worktree) and accepts `--add-dir` for its extra directories.
4. **Resumption** only with `--resume <thread_id>` in UUID form. Never use `--last`, which may pick
   another front's session. A per-thread lock refuses two simultaneous calls to the same
   session. Independent review starts on a new thread.
5. **In the prompt to Codex, cite the skill's path**, e.g. "follow
   `.agents/skills/proof-certificate/SKILL.md`". Its global catalog blows the context
   budget and drops the descriptions, so the description-based automatic choice is not reliable.
6. **Codex calls Claude** only when Codex coordinates and runs outside `codex_pair`. The command is
   `claude -p --permission-mode plan --allowedTools "Read,Grep,Glob" --output-format json
   "<prompt>" > _work/<campaign>_<date>/<front>/claude_<stamp>.json`. The plan mode blocks
   edits and, with it, the global commit/PR/merge authorization from `~/.claude/CLAUDE.md`.
7. **What is exchanged is evidence**: facts, inferences, commands, artifacts, coverage and limits,
   in the `FINDINGS.md` format. An agent's response is input; the coordinator reproduces whatever
   is decisive before publishing. Transcripts stay local; what gets published goes in the report.
