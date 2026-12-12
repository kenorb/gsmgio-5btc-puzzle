# scripts/ — the fork-era test scripts and the active verifiers

Two eras share this directory. **Know which is which before running.**

## The fork-era test scripts (historical — Spanish-commented era)

`advanced_decrypt.py`, `analyze_grid.py`, `beaufort_test.py`,
`comprehensive_test.py`, `decrypt_phases.sh`, `demo_solution.py`,
`final_test.py`, `massive_test.py`, `puzzle_simulation.py`, `smart_test.py`,
`test_cosmic.py`, `test_password.sh`, `test_passwords.sh`,
`test_solutions.py`, `wordlist-gsmg.py`.

- They read the blobs from `assets/salphaseion-assets/` (repointed 2026-12-12)
  and write results to `results/`.
- **Their success criterion predates the 1/256 padding rule** — a "decrypted!"
  from these proves nothing; the certified oracle
  (`tools/oracle.py --selftest`) is the arbiter.
- Do not modernize or extend them; historical record.

## The active verifiers (the project's own)

- `verify_chain.py` — the MD5-chain reproduction (the endgame openings).
- `verify_claims.py` — the claim battery (raw/SHA-256/hex/double-SHA forms ×
  the oracle set; consumes `assets/salphaseion-assets/salphaseion_parts.json`).
- `verify_menu_exhaustion.py` — the menu-exhaustion census (the same parts
  file; an argv path override exists).
- `verify_urlblob_combines.py`, `verify_battery.py` — the URLBLOB combine
  and battery checks.
- `webdoor_probe.py` — the webdoor vocabulary probe (globs
  `corpus/blob_*.txt` — the directory contract).
- `salphaseion_unresolved_probe.py` — hossein's unresolved-section probe
  (outputs to `results/`).
- `replay_batch3/4/5.py` — the replay batches (the filter-bug inventory's
  families; outputs ledgered in the catalog's `tested.md`).
- `twokeys_ec_aggregation.py` — the EC point-aggregation campaign.
- `solve_puzzle.py` — the fork's password/hash generator (the README's
  "Main Solver").
- `transcribe_voice_notes.py`, `tg_monitor.py` (local credentials outside
  the repo), `recover_n_signature.py`, `scwf_js_modules.py`,
  `cipher_tools.py` — the support tooling.

Rules: the verifiers' outputs land in `results/`; a changed verifier
invalidates its recorded outputs — re-run and re-commit the pair.
