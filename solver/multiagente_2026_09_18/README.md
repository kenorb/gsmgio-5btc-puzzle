# Finite complements of the oracle and of the search — 18/09/2026

The [round's report](../../_work/multiagente_2026-09-18/REPORT.md) records
scope, hypotheses, results and limits. There is no authenticated solution.

| File | Responsibility |
|---|---|
| `audit_codecs.py` | Reproduces the reverse cp273 encoding of the real phase and the fix of the isolated oracle. |
| `audit_stream.py` | Reproduces the discarding of interior binary keys in stream modes; does not repeat the wide campaign. |
| `audit_recovered_semantic.py` | Examines text, ASCII excerpts and nested blobs in the three views of the recovered plaintexts. |
| `recover_corpus.py` | Recovers four finite sources, regenerates AES with a known password and deduplicates against three previous banks. |
| `scan_delta.py` | Sweeps a closed SQLite, with textual mode or raw32 BE/LE + codecs; records checkpoints actually completed. |
| `scan_delta_v2.py` | Same coverage; fixes the type of the default argument so it can resume without declaring targets explicitly. Use for new runs. |
| `scan_controls.py` | Validates planted hits, offsets, resumption and rejection of tampered sources. |
| `verify_scan.py` | Reconciles corpus, batches, hashes, summary and hits after the conclusion of scanner v1; does not repeat ECC. |
| `residue_complete.py` | Completes the decoders' configurations and fixes the prime-markers mask. |
| `reinsert_primes.py` | Tests the reinsertion of the prime itself in the logical sequence before the sums. |
| `reinsert_architect.py` | Complement restricted to the numeric bases followed by two candidate clauses of the Architect; `reinsert_architect_v1.py` preserves the version prior to the provenance widening. |
| `cover_geometry.py` | Measures the cover's stars and tests a small family of coordinates, with a geometric null. |

All outputs go to `_work/multiagente_2026-09-18/`. Use the Python 3.12
defined in AGENTS.md. Do not publish corpora, plaintexts, exports or hit files.
None of these scripts sends transactions.

The running scanner is frozen by hash. To resume it, declare the targets
explicitly: the first version has a tuple/list type difference in the
default of the argument that makes the contract refuse a resumption without `--targets`.
This was identified during a run and does not change the examined candidates.
`scan_delta_v2.py` fixes only that default; it was validated with resumptions without
`--targets`, in addition to the previous controls. It does not replace the frozen file
nor allow resuming a v1 contract as if it were the same version.

```powershell
& 'python' solver/multiagente_2026_09_18/scan_delta.py --corpus _work/multiagente_2026-09-18/recovered/corpus.sqlite --out _work/multiagente_2026-09-18/scan_recovered --mode both --workers 16 --batch-windows 100000 --targets 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa
```

`--workers` may change on a resumption; corpus, code, batch sizes, mode
and targets must remain identical. The `expected_*` counts are estimates of
the space. Only `complete` status and the reconciliation of the checkpoints prove coverage.
