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
- Working with Codex: `python tools/codex_pair.py` (protocol in `AGENTS.md`, "Trabalho em
  dupla"). `result.json` and `.codex/` exist only in the main checkout (see "Dados locais").
- To read new group messages without an export: Telegram Desktop via computer-use, search
  "GSMG Puzzle Solvers", filter "From: Jrk".
- Daily watch routine (app scheduled task, id `gsmg-monitor-pistas`, 08:10 local):
  runs `solver/monitor_pistas.py` (site diff + Telegram via `scripts/tg_monitor.py` if configured),
  reads the group/Reddit and writes `_work/monitor_pistas/relatorio_<date>.md`.
  Reports only; does not commit.
