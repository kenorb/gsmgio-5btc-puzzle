# wordlists/ — the candidate corpora and their sources

The password-candidate material the sweeps and backfills consume. Three
subdirectories, each with its own `AGENTS.md`:

| Directory | What it is |
|---|---|
| [`gsmg/`](gsmg/AGENTS.md) | the puzzle-specific candidates: the curated tiers (+ provenance), the chat-mined material, the source-derived candidate lists, the permutation expansions — 55 files, ~75 MB |
| [`matrix/`](matrix/AGENTS.md) | the SOURCE corpus the Matrix-language candidates derive from: the trilogy's subtitles (`.srt`) and scripts (`.pdf`) |
| [`bip39/`](bip39/AGENTS.md) | the standard BIP39 English wordlist (2,048 words) — reference for the mnemonic checks |

## Rules

- **These are generated/derived artifacts — do not hand-edit.** The curated
  tiers are built by `tools/gsmg/build_medium_curated_candidates.py` and
  documented line-by-line in `gsmg/medium_curated_provenance.jsonl`-style
  records (`medium_curated_provenance.txt`: candidate → sources → tier).
  A hand edit breaks the provenance and the consumers' digests.
- **Consumers pin exact paths and digests.** E.g. the Rabbit/CryptoJS
  backfill ran a corpus digest (`52b6c35e…`) over
  `gsmg/medium_curated_all.txt` + `gsmg/last_command.txt` + the verified
  prior hashes — editing a consumed list invalidates the recorded runs.
  When a list must change, regenerate it, record the new digest in the
  consuming audit, and re-run or explicitly scope the delta.
- **A list hit proves nothing by itself** — the 1/256 padding rule applies
  to every blob "opening"; only the certified oracle / escrow promotes a
  candidate.
- **New lists enter with their source documented** — either a generator
  script or a provenance note in the file's leading comments (see
  `gsmg/rabbit_key_pattern_256.txt`'s header for the pattern).
- **Dedup on entry**: the consumers deduplicate again, but the lists should
  not carry exact duplicates — the curated pipeline strips them.
