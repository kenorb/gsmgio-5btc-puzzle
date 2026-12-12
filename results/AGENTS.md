# results/ — the run outputs

The recorded outputs of the verification/probe runs. **Every file here is a
witness** — it exists to prove what a run produced, so it is committed
as-is and never regenerated in place.

| File | What it is |
|---|---|
| `salphaseion_unresolved_probe_results.tsv` / `_summary.txt` | hossein's unresolved-section probe (Part 2 / Part 4 / Part 10) — the decode-notes' §7 expected results |
| `salphaseion_bifid_reproduce.json` / `_summary.txt` | the Bifid reproduction battery (2026-12-12): the corpus `btcseed` artifact pinned, the corrected odd/even split, the 96-row post-btcseed battery — all negative, sha-witnessed |
| `password_test_results.txt` / `smart_test_results.txt` | the fork-era Nov-2025 test-run logs (moved from the root; historical — the kit's unwitnessed era) |
| `reproduce_all_bulbs_corrected.py` | the runner that produced the corrected bulb reproduction (kept beside its outputs) |

Rules: a new run's output lands here named after its script
(`<script>_results.<ext>` or the JSON pair); regenerate by re-running, not
by editing; a result that matters to the record is cited from `docs/` with
its path and digest.
