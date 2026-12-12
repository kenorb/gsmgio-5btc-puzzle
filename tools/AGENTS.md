# tools/ — the oracles, the bridge and the gsmg toolset

| Path | What it is |
|---|---|
| `oracle.py` | **the certified oracle** — the final-gate candidate checker (the address half against the on-chain pubkey; the AES half against a blob with a known password). `--selftest` first, always; needs pycryptodome + ecdsa + base58 |
| `codex_pair.py` | the Codex CLI bridge — the protocol is `CLAUDE.md`'s "Paired work" section |
| `gsmg/` | the working toolset (~1,300 files): the audit scripts (`salphaseion_*`, `telegram_*`, `first_piece_*`, …), the findings ledger (`FINDINGS.md` + `findings/P00NNN.md` — the per-phase records the "FINDINGS.md Phase N" citations mean), the wordlist builders, the replay/campaign scripts, `data.py` (the canonical blob constants — `SALPHASEION_BLOB_B64`, `COSMIC_BLOB_B64`, `P32_TRAILING_BLOB_B64`, `URLBLOB_B64`) |
| `gpu_oracle/`, `bifid_gpu_search{,16}/`, `crib_csp/` | the GPU/native oracles (Rust/CUDA; the build files in-tree) |

## Rules

- **`data.py` is the blob-bytes source of truth** — the canonical
  `U2FsdGVk…` constants; the copies in `assets/` and `bruteforce/` are
  evidence/working sets, some corrupted on purpose (documented in their
  AGENTS.md files).
- **The findings ledger is append-only** — a new phase appends
  `findings/P00NNN.md` + a `FINDINGS.md` line; never rewrite a phase entry.
- **The audit scripts follow the frozen-scope discipline** — the protocol in
  `docs/Brainstorms/` (or the doc's own header) before the run; the result
  JSON beside the script or in `docs/evidence/`.
- `oracle.py`'s self-test is the gate for any session that will judge
  candidates — run it first, cite it in the record.
