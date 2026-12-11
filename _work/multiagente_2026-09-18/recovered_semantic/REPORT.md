# Semantic triage of the recovered plaintexts

## Hypothesis and coverage

Finite hypothesis, recorded before the execution in `spec.json`: a fully
recovered plaintext may contain a textual opening or a nested OpenSSL blob
in a region absent from the historical prefixes. This test examines
those possibilities without repeating the ECC search in a separate run.

The three views preserve one position per byte: original, conventional cp273
decoded to Latin-1 and the phase 3.2 inverse cp273. The conventional view
does not convert all high characters into ASCII `?`, because that would fabricate
readability in random data. In the inverse direction, the only Latin-1 byte
not mappable (`af`) becomes a `?` delimiter and keeps its offset.

Criteria fixed before reading the results:

- `G.semantic` over the whole view, without changing its thresholds.
- `G.nested_blob` at the start of the view.
- A continuous run of at least 48 bytes in TAB/LF/CR or printable ASCII
  (`20..7e`), at any position.
- `Salted__` at any position, provided at least 32 bytes remain;
  or a validated Base64 armor that decodes to that header and size.

Each candidate would preserve payload, view, offsets and reasons in
`candidates.jsonl`, a local file ignored by Git. The stdout and the publishable
JSONs contain only counts, parameters and hashes. The criteria
are for triage: none of them, on its own, authenticates a solution.

## Controls

- Kit self-test: phase 2 and checkerboard 3.2.2.
- Authenticated phase 3.2, 2,422 bytes: the mixed ASCII/EBCDIC triggers
  `G.semantic`; the inverse view recovers the continuous 1,539-byte excerpt.
- Synthetic AES blob, correctly encrypted with EVP-SHA256: raw `Salted__`
  and Base64 armor, at the start and after 19 binary bytes.
- Synthetic textual instruction in the interior region, in the three encodings.
- 600 uniformly random buffers: 100 for each real corpus
  length (77, 78, 79, 1,325, 1,326 and 1,327 bytes). **Zero signals**.
- 100 shufflings preserving the counts of the real plaintext of
  phase 3.2: **100 triggers of `G.semantic` in the original view**. The frequency
  signature is preserved, showing why that signal is not proof
  of a coherent instruction. The long-excerpt/blob criteria did not trigger.

The `python-reviewer` reviewed code and controls read-only and
found no concrete failure. The code stayed frozen during the
execution, SHA256:

`4afb902e21a8ef1090003d2df930ca22e725f4ebf90bbe13dbcbb79493b73160`.

## Execution result

**Execution completed: 225,854 payloads, 260,180,711 bytes, zero candidates
under the declared criteria and the three views.** There were 677,562 view
inspections, with no ECC operation. Scan time: 210.797 seconds, besides the
controls and opening hashes. The local candidates file stayed empty.

[`summary.json`](summary.json) was written only after equality of
counts/bytes, SHA256 validation of each payload and confirmation of the final
hashes of the corpus and code. [`controls.json`](controls.json) preserves the
positives, the nulls and the hashes. No textual opening was identified
in the bytes recovered by this triage. The result does not change the limits
of formats, thresholds and snapshots listed in this report.

## Limits and reproduction

It does not cover all codecs, short text, arbitrary fragmentation, compression
or an additional cryptographic layer. The key search belongs to the
independent scanner. The absence of signals does not demonstrate that the bytes
are devoid of any meaning.

Run `solver/multiagente_2026_09_18/audit_recovered_semantic.py` with
the Python 3.12 indicated in the project, option `-B`, `--corpus <closed-SQLite>`
and `--out <new-folder>`. SQLite is opened with `mode=ro&immutable=1`, pending
journals are refused and the existing output is not overwritten.
