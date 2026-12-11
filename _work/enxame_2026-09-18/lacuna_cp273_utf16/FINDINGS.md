# Front `lacuna_cp273_utf16` — cp273 and UTF-16 views over the §3.11 corpus

**Result: negative.** Zero hits and zero candidates after triage, on the 1,894,673
unique contents of the §3.11 corpus. It closes the gap declared in `ENDGAME.md` §3.13.
Script: [`solver/enxame_2026_09_18/lacuna_cp273_utf16/scan.py`](../../../solver/enxame_2026_09_18/lacuna_cp273_utf16/scan.py).
Local outputs: `summary.json`, `controls.json`, and `candidates.jsonl` (9 MB, 13,970 triaged
artifacts, ignored by git).

## Hypothesis and counter-hypothesis

Some content already stored in the §3.11 corpus would have hex64, WIF, a nested openssl blob, ASCII
text of 48 B or more, or a `G.semantic` signal visible only in one of these views: inverse cp273
(the authentic direction of phase 3.2), direct cp273, UTF-16 LE, or UTF-16 BE. The counter-hypothesis was
that the corpus was random padding and that no byte-bijective view would create structure.
The counter-hypothesis was confirmed.

## Observed fact and coverage

- **Re-collection.** The re-collection used a faithful copy of the two `collect()` functions
  (`retro_dois_alvos.py`, `v4_rodada_dois_alvos.py`), with streaming reads and deduplication
  by bytes. The corpus was not written to disk.
- **v4 (taught operator).** Re-collected 1,448,949 contents and 120,664,743 windows. The 25
  files of `v4_resultado.json` match file by file. The only extra file,
  `critico_sete_final/pads_o5up.jsonl.gz` (117,794 contents), is later than v4. Discounting
  it, the reconciliation with 1,331,155 is exact.
- **Retro.** Re-collected 837,728 contents. The files outside the taught operator sum
  693,556, all earlier than the retro. The difference of 830 from the historical 694,386 comes from
  files that were still being written during the retro, which read them halfway. Since those files
  only receive appends, the content of that hour is contained in the current one. The coverage depends on
  no file having been deleted since then.
- **Swept union.** 1,894,673 unique contents and 211,776,899 B: 445,724 from the retro only, 1,056,945
  from v4 only, and 392,004 in both. Multiset fingerprints (Σ sha256 mod 2²⁵⁶): retro `d7e164e5…`,
  v4 `e6a434d5…`.
- **Views.** There were six instances per content:
  - inverse cp273, through the `cp273_inverse_view` of the double oracle;
  - direct cp273, through `decode(cp273).encode(latin-1)`;
  - UTF-16 LE and UTF-16 BE, each at alignments 0 and 1.
- **Search in each view.** hex64 at every nibble offset; WIF with checksum; check of the two
  targets by the kit; `G.semantic` with its sub-causes; ASCII stretches of 48 B or more; `Salted__` and
  `U2FsdGVk` at any offset.
- **Results.**
  - In the six new views: 0 hex64, 0 WIF, and 0 nested blob. The ASCII stretches of 48 B or more
    numbered 60, all coinciding with text already legible in the original view.
  - In the original view, redone at every offset as slack: 710,313 hex64 and 3 WIF, with 706,250
    valid scalars and **0 hits**.
  - The only new sub-cause was `sem:ebcdic`, on 13,970 contents. All were triaged as
    artifacts by two rules:
    - in direct cp273, one byte of the image of a–z corresponds exactly to a lowercase ASCII of the
      original, with proof on the 256 bytes;
    - in inverse cp273, the original was already legible text.
  - 0 contents remained to examine.

## New fact about the corpus

The `collect()` of §3.11 gathers every `hex`, `plain_hex`, `plaintext_hex`, and `pt_hex` field of
`_work/**`, which includes decoder materials and password pre-images. That is why the label
"694,386 plaintexts" is imprecise: the corpus is of **hex contents**, and only part of them is AES plaintext.

## Controls

All went through the same `processar()` of the sweep.

1. The kit self-test opens phase 2 only by EVP-SHA256 and reproduces the 3.2.2 checkerboard.
2. A synthetic key in hex64, in uncompressed WIF, and in compressed WIF was planted in each
   view family, at both alignments (24 cases). All were recovered in the expected format and
   offset. Without the planted target, the same cases gave 0.
3. ASCII text of 82 B and a nested blob, raw and in base64, in each family and alignment (24
   cases): all detected.
4. On the authentic phase 3.2 plaintext (sha256 `b82afeb8…`), `ebcdic_sig` equals 1.0. In the
   inverse view, the ASCII stretch of 1,548 B at offset 442 covers the 1,539 B of the Beaufort.
5. The vectorized UTF-16 view coincided with the Python codec on 1,600 comparisons.

Null: N/A. The coverage is deterministic and finite, and no signal survived the triage.

## Hashes

| File | sha256 |
|---|---|
| `scan.py` | `c1c264e44a53c39b8a41cb73c2e552d5cc4f998e3b6e7e15ecad0f36163a58c5` |
| kit `gsmg_common.py` | `3810cbafa1936652bd6c30fc36b908453036d7d685ecd7f3ec0b33dba9cc1e67` |
| `summary.json` | `f64a8e5da4c52aad4258473d3d0ac3b492b37227dcc1b2b7695077e914a3e958` |
| `candidates.jsonl` | `9346b0994041a276a7b0425113aca5c2c4046e4e1d168a15a5d0855b1e2b01a6` |

Run in 72.8 s with 6 processes, over HEAD `5f12b71`. The `candidates.jsonl` is deterministic:
two runs gave byte-identical files.

## Limits

- (a) The raw32 windows inside the transcoded views were not swept; those of the original
  view are the §3.11 ones.
- (b) In UTF-16, code units above 0xFF become 0x00, so non-Latin text is not examined.
- (c) Bytes without a cp273 image become `?`.
- (d) The retro coverage depends on no file having been deleted since 2026-09-17 23:34 UTC.
- (e) The oracle covers only P2PKH of the two targets, and this front attempted no AES.
- (f) The scope is only the §3.11 corpus. The corpora of §3.12 and §3.13 had already gone through the
  inverse cp273.

## Inference and next question

None of the examined representations hides structure in the §3.11 corpus. The signals
found are an algebraic consequence of the cp273 bijection applied to contents that were already text.
Within this scope, no new question arises from here without new input from the creator.
