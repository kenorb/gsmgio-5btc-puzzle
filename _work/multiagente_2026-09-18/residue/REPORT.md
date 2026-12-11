# Residue decoder complement — 18/09/2026

**No authenticated opening or key for either target.** The run completed the
decoders' declared configurations, fixing the marker identification and
removing the linguistic selection before the cryptographic tests. The original
checkout was not altered.

## Hypothesis and coverage difference

The hypothesis recorded in `run1/spec.json`, before generation, is that a valid
password could be in an output that does not look like English, discarded by
the previous ranking, or result from preserving the non-prime `b`s.

The historical script `solver/primos_2026_09_17/resid_decoders.py` declares
**23,164 configurations**, of which **23,114** received a score. Its summary
records **680 passwords**, corresponding to **4,080 AES decisions**, after
choosing the 20 best results per family. The current file already injects the
clean scorer; this campaign does not attribute to it the remaining use of the
contaminated scorer.

Another difference is in `seq_variants`: the historical version replaces a
token with its content, including the legitimate `b`s at the logical positions
**30 and 52**. The corrected version replaces only prime positions. This holds
in both segmentations, L83 and L84. The remaining rules were preserved.

| Family | Configurations |
|---|---:|
| Checkerboard | 19,710 |
| Polybius 3×3 | 216 |
| Bifid 3×3 | 2,904 |
| Frequency substitution | 4 |
| Digit groups | 150 |
| Groups between markers | 20 |
| Direct A1Z26 | 4 |
| Base conversion | 48 |
| Indexes into known texts | 108 |
| **Total** | **23,164** |

There are 27 empty outputs. All non-empty forms reach the oracle, without an
English score: output without `?`, lowercase, uppercase, letters only in
uppercase or lowercase, and dots replaced by spaces with removal of spaces at
the ends. Each material provides a direct password and a lowercase hexadecimal
SHA256.

## Corpus and exact comparison

- **9,068 outputs** change with the mask correction.
- **71,599 materials** and **143,198 passwords** distinct by exact bytes.
- The old generator, without applying its ranking, would produce **71,025
  materials**.
- Intersection of the two generators: **37,920 materials**; **33,679** appear
  only after the correction; **33,105** old forms stop being generated.

This comparison is between the **generators**, not between the passwords
actually tested in the two campaigns. The complete set of the 680 historical
passwords was not preserved. Therefore, it is not claimed that the 143,198
passwords are all new nor that the complement corresponds to the simple
difference between those numbers.

`run1/coverage.json` records hashes of each form separately. For the set
hashes, the bytes are ordered, each item preceded by its uint64 big-endian
length, and the stream receives SHA256:

| Set | SHA256 |
|---|---|
| Old materials generated without gate | `068eb91a254b3fabd9a5ace666083a9514a68e9b179c892fe30b92c59188a518` |
| Corrected materials | `54577ee1dd0b950ca1068c814aef56df06e63325136ef5c827f010f3c4557f9c` |
| Passwords tested | `c2ee7104c0f3a6e97da342def1c48478465a230b6709bda7297054339391b95f` |

The local files `outputs.jsonl`, `materials.jsonl` and `passwords.jsonl`
preserve configurations, bytes and provenance. They are ignored by Git.

## Controls and independent check

- Phase 2 opens with the hexadecimal SHA256 of `causality` and EVP-SHA256; MD5
  fails.
- The checkerboard reproduces the phrase and the 149 exact digits of phase
  3.2.2.
- The `b`s at positions 30 and 52 remain in the corrected sequence.
- Bifid encrypt/decrypt reconstructs the residues at the periods examined.
- A synthetic password that does not look like English goes through the
  checkerboard and the AES test, with both KDFs; the key inserted into the
  plaintext is detected in both synthetic addresses, with
  compressed/uncompressed serializations.
- A separate check extracted **only pure functions** from the historical files
  via the AST, without importing or executing their module commands.
  **46,328 outputs** were checked — 23,164 with each mask — and all six
  normalizations. There was no divergence. Record in
  [independent_verification.json](independent_verification.json).
- Ruff passed on the new script. The oracle used includes the inverse cp273
  correction, SHA256
  `1b927716a5339a5a8cabe8527f1d7197e9bf539fdb508f25562dabafd45eec8d`.

**100 matched nulls** were run, shuffling only the non-prime symbols and
preserving counts and markers. The sample was fixed by position in the sorted
list of configurations: up to eight per family, **64 in total**. All forms of
this sample were tested against the three blobs and two KDFs: **178,116 AES
decisions**, **603 paddings**, no semantic triage. The full bodies are in
`run1/null_padding.jsonl`.

This null is a stratified sample of the mechanism, not a full repetition of
the search. It provides no global p-value; passwords may reappear across
replicas. No ECC sweep of the null plaintexts was done.

## Result of the real run

| Measure | Result |
|---|---:|
| Passwords | 143,198 |
| AES decisions: SMALL, TAIL32, COSMIC × SHA256/MD5 | **859,188** |
| Complete plaintexts with valid padding, all distinct | **3,420** |
| raw32 windows verified, both targets and serializations | **1,635,534** |
| Unique scalars: SHA256 of the passwords + historical numeric derivations | **143,242** |
| Records of historical numeric derivations | 60 |
| hex64/WIF candidates in the paddings | 0 |
| Semantic triages | **0** |
| Keys matching the targets | **0** |

The real cryptographic test took 75.5 seconds; generation, 3.95 seconds;
nulls, 5.91 seconds, on this machine and load. All paddings are in
`run1/padding.jsonl`; `run1/hits.jsonl` is empty. The run checks the stability
of the source hashes before declaring `complete`.

The second target is `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`, destination of the
halvings; its prize condition remains unconfirmed. The sweep is local.

## Limits and reproduction

The negative covers exactly the configurations and forms above. It keeps
historical rules that lose information: isolated trailing escape discarded,
invalid codes as `?`, removal of that `?` in the forms, modules and only the
two Polybius output alphabets originally selected. It adds no families,
parameters, alphabets or hypotheses about the segmentation.

The script is
[residue_complete.py](../../../solver/multiagente_2026_09_18/residue_complete.py).
Use a new directory, inside the worktree:

```powershell
python -B solver/multiagente_2026_09_18/residue_complete.py --run --out _work/multiagente_2026-09-18/residue/repro
```

Without `--run`, it prepares the corpus and prints the count without running
the AES campaign. The `prepare/` run is only the preview;
**`run1/summary.json`** is the final result. There is no process of this
campaign running.
