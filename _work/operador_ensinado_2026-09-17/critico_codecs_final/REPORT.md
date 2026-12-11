# Final critic — `codecs_23` family ("over twenty-three ciphers" = single-byte codecs)

Date: 2026-09-17/18. Audited: `solver/operador_ensinado_2026_09_17/familia4_codecs.py` and the attack JSON.
Script: `solver/operador_ensinado_2026_09_17/critico_codecs_final.py`. Log: `critico_codecs_final.jsonl`,
`resumo.json`, `stdout.txt` (this folder). Reused from the previous critic: C1–C4 of
`critico_familia4_codecs.jsonl` and the multi-byte arm of `critico_codecs23.jsonl`.

## Verdict: CONFIRMADO_NEGATIVO (with two reporting errors and one oracle gap corrected here)

## 1. Positive control cp273 — passed (reimplemented char by char, without the agent's tables)
- High segment of the real 3.2 plaintext (1,539 B, 974 high bytes): a–z = **1,000 under cp273**, 0,000 under the
  57 non-EBCDIC codecs, unique argmax; re-encode reproduces `vtkvplmepphl…`.
- Nuance: with the detector's 0.75 threshold, cp037/cp500/cp1140/ebcdic_cp_us (0.951) and cp1026 (0.879) also
  "fire"; his `scan_bytes` keeps only the argmax, so the reported codec would be cp273. Acceptable.
- **Gap:** his hard oracle over the translated output (`duro_traduzido`, copied verbatim) returns
  **None** for the real positive — field 3 under cp273 is Beaufort (English −6.24; clean −7.80; 0 BIP39 words).
  Consequence: "699 detector hits, 0 hard" in the MATERIAL partition did not exclude a 3.2-like segment.
  The kit (`G.semantic` via `ebcdic_sig` = 1.0) recognizes it; he avoided `ebcdic_sig` in both directions.

## 2. Coverage reproduced
| Arm | Attack JSON | His final log | Recount |
|---|---|---|---|
| A1 AES plaintexts / files / material | 53,573 / 95 / 684,413 | **112,242 / 98 / 684,791** | wide collector of the previous critic: 106,235 / 101 / 684,455 |
| A2 distinct transforms | 114 | 114 | **114** (19 fields × 65 × 2) |
| A3 passwords / paddings | 105,519 / 2,540 | 105,519 / 2,540 | **matches** (global z +1.35) |
| A1 null, z of the maximum | **+3.14** | **−0.88** (obs 0.387 vs 0.409 ± 0.024) | look-elsewhere: 6.8 occurrences of `lower ≥ 0.533` expected by chance |

Reporting errors: (a) the A1 numbers and the z = +3.14 from the JSON are from an earlier run, not the final one;
(b) 323,591 records of his final corpus come from logs of **critics** (`critico_familia4_codecs.jsonl`
247,579, `critico_familia6/*` 69,771, `critico_familia5` 6,241) — feedback, not new material.
Codec list: 65 names = 64 canonical (`ebcdic_cp_us` = cp037); 5 stdlib ones are missing, all non-EBCDIC
(identity over ASCII). The "65 → 2 images" collapse holds only in the encode direction; in the 2 directions there
are 3–7 per field (C2), and slices are vacuous (image(slice) = slice(image)). None of that changes the negative.

## 3. Oracle
- The kit's `fast_priv_scan`: only `1GSMG…`, only forward order. The re-scan (§6) uses both addresses
  (`h160` of the compressed and uncompressed pubkey), two orders, embedded hex64/WIF; planted control OK
  at fwd@7 / rev, comp / unc, and does not fire on a foreign key.

## 4. Matched null
His A3 (100 batches × 3,000, μ 70.98 vs 70.31) and the final A1 (z −0.27 / −0.88) are adequate. Added the
analytic look-elsewhere of the maximum (p(a–z | high byte) ≤ 0.203 per EBCDIC table → P(≥16/30) = 6.4e−5 ×
~107 k attempts = 6.8 expected).

## 5. Completed: individual audit of the 699 + multi-byte census
- 699 MATERIAL hits (full hex, ≤ 82 B): 300+4 `frequency_primes`, 144+1 `wavelength_primes`,
  109+67 `utf8_decimal`, 74 `f5_retro_ebcdic`; they fired by `print ≥ 0.95` (not a–z), under cp1026/cp037 dec.
  The translated ones have **2–14 letters** (433 with < 8; 290 with degenerate IoC). Audit oracle with positive
  control: real field 3 → cp273 → Beaufort/`THEMATRIXHASYOU` = "YOURLIFEISTHESUMOFAREMAINDER…" (−3.985 vs
  null −7.96, max −7.87). Among the 699: clean English max −5.74; Beaufort max −4.265 = "PSLIJADQ→EPTERTOS"
  (8 letters), p = 0.013 in the maximum null (1,000 replicas matched by length; the null produces 1 item
  > −4.5 as often as observed); BIP39 0; hard oracle (2 addresses) raw and translated: **0**.
- Multi-byte: 22 codecs (CJK, ISO-2022, HZ, UTF-7, UTF-8) × 31 bases → **0 novel images** beyond the 7 UTF
  ones already swept by `critico_codecs23` (21,427 passwords × 6 = 128,562 decryptions, planted UTF-16LE
  control recovered, 0 hard, padding 0.00403). Caveat: that arm ran in `--rapido` (without the 5,040
  permutations of 7 tokens; null of 20 batches) and with an oracle for address A only — its 518 paddings were
  re-scanned here with both addresses.

## 6. Re-scan with the full oracle and BOTH addresses
3,761 distinct plaintexts (2,540 A3_pad + 4 A2_pad + 699 A1_material + 518 MB_pad): 2,903,074 windows of
32 B × 2 forms × 2 addresses; hex64/WIF/nested blob/ebcdic_sig/printable. **0 hits**; max printable 0.713,
max ebcdic_sig 0.444 (known positive = 1.0; calibrated noise ≤ 0.46).

## Left out
7-token permutations of the roadmap in UTF-16/32 (infinitesimal prior); the 106 k AES plaintexts of the wide
corpus with both addresses (covered by the 81.9 M retro-scan of 2026-09-17 for what already existed then).
Note: `solver/primos_2026_09_17/quadgram_clean.pkl` is a cache generated by `clean_scorer` (not an artifact).
