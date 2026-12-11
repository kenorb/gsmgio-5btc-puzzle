# Isolated two-address oracle

To query the balances of **any key found**, including outside the
puzzle's targets, see the [balance query](SALDOS.md) (`balances.py`).

It fixes the coverage of the additional address associated with the halvings without
modifying `gsmg_common.py` nor `solver/oracles.py`. It contains no solution
and does not create/broadcast transactions.

Campaign of 17/09/2026 completed: **zero hits**, 592,339 unique contents,
58,357,232 raw32 attempts, 674 hex64 and 3 valid WIFs. Coverage and
limits in the [report](../../_work/oraculo_duplo_2026-09-17/REPORT.md).

Mainnet P2PKH targets:

- `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`: the puzzle's published address.
- `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`: destination of the funds withdrawn at the
  halvings; additional prize condition not confirmed by the creator.

`oracle.py` compares the full hash160 of compressed and
uncompressed public keys. It rejects scalars outside `1 <= k < n`, without reducing them
modulo n. It walks all the raw32 windows of the original bytes, hex64
overlapping including by nibble and WIF with Base58Check, version and suffix
valid. The textual representations include ASCII, cp273 and UTF-16 LE/BE
in both alignments. The transcodifications preserve the offsets in the
source bytes; they do not add artificial raw windows.

## Reproduction

At the root of this worktree, with the Python indicated by AGENTS.md:

```powershell
$python = 'python'
$sourceRoot = '.'
& $python solver/oraculo_duplo_2026_09_17/controls.py --source-root $sourceRoot --out _work/oraculo_duplo_repro/controls.json
& $python solver/oraculo_duplo_2026_09_17/collect.py --self-test
& $python solver/oraculo_duplo_2026_09_17/collect.py --source-root $sourceRoot --out _work/oraculo_duplo_repro/corpus
& $python solver/oraculo_duplo_2026_09_17/scan.py --corpus _work/oraculo_duplo_repro/corpus/corpus.sqlite --out _work/oraculo_duplo_repro/scan --workers 4
```

The collection requires a new folder. To resume the sweep, repeat exactly the
`scan.py` command: it reuses only the completed batches whose
corpus/code/targets contract coincides. SQLite with pending WAL/journal is
refused; the collector must finish and close the bank before the sweep.

## Evidence and limits

`corpus.sqlite` stores the unique contents, their origins and the hashes of the
input snapshots. `manifest.json` records selection, fields, errors,
truncations and exclusions. Records with only a prefix are marked;
the unpreserved tail cannot be examined. Ambiguous logs keep
alternative representations explicitly identified.

`scan/summary.json` only receives `status: complete` after checking the
total of contents/bytes/windows, the stability of the corpus and the stability
of the code. Every coincidence is repeated with python-ecdsa. Eventual keys
stay in the git-ignored local files `checkpoint.sqlite` and `hits.jsonl`;
they do not appear in the summary or in the progress.

`partition.py` allows sweeping a stable snapshot in advance and,
when the collection finishes, extracting only the complement. It verifies the common
bytes, rejects overlap between previous parts and requires that all
be contained in the complete corpus. The final report must check
the disjoint union of all the parts.

The number of attempts is not the number of distinct scalars: different
contents and offsets may repeat the same key. The campaign does not recover
the millions of historical candidates discarded without persistence.

## Check of the preserved execution

`snapshot.py` freezes only the payloads already confirmed by transaction
in the bank of the active collector. `partition.py` extracts the complement without changing
the corpus. `audit_explicit_hex.py` checks, with an independent parser, hex fields
explicitly labeled and quoted against the main snapshot;
it records sources that no longer reproduce the original bytes.
`recover_partial.py` recovers only the specific 789-byte prefix
audited in this campaign, requiring the exact hashes of the source and of the prefix.

With the five batches and the local corpus preserved:

```powershell
& $python solver/oraculo_duplo_2026_09_17/finalize.py --campaign _work/oraculo_duplo_2026-09-17 --source-root $sourceRoot
```

The finalizer requires coherent hashes, contracts and totals, confirms the disjoint
union A+B+C, counts the overlap of the supplements and writes `summary.json`
and `final_qa.json`. The active source may change; collecting it again does not
promise to reproduce the old snapshot. The banks and files with possible
keys stay ignored by Git; reports and compact summaries may be
versioned.
