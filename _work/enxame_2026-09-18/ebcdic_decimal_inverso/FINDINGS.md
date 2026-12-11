# FINDINGS: front ebcdic_decimal_inverso (enxame_2026-09-18, Codex Astra hypothesis I1)

**Result: fully negative, with the gap reproduced.** No integer from I1 or from the extensions passed the repertoire of the authentic direction of phase 3.2. Therefore there was no text, password, AES decision, padding, privkey, or candidate.

## Observed fact

### The gap exists and was reproduced

- `solver/ebcdic_decimal.cjs:11` (main checkout, sha256 `b1a14c3c…0f0d`, the hash of the 16/09 REPORT) builds `allowed` by the conventional EBCDIC 1141 reading. That set is, byte by byte, the **direct** cp273 image of printable ASCII.
- The real phase 3.2 uses the inverse direction: bytes = `ASCII.decode('cp273').encode('latin-1')`. Checked on `_work/phase32_plaintext.bin`: the 1,539 B segment at offset 447, passed through `b.decode('latin-1').encode('cp273')`, reproduces the Beaufort line of the README exactly.
  - The 1,539 bytes are in the inverse repertoire.
  - Only 864 are in the old repertoire.
- The two repertoires have 98 bytes each, but only 43 are common; each side has 55 exclusive ones. The a–z alphabet in the authentic direction loses 12 of 26 bytes in the old repertoire.
- Concrete false negative in the old code, run unmodified by `node` + `require`:
  - The text "I've been waiting for you.\nThe matrix has you!" in the authentic direction gives 46 B, 26 of them outside the old repertoire, and becomes 111 digits with the zeros replaced by the letter ℓ.
  - For the 9 letters, the old `search()` finishes complete with 0 hits. The same harness finds the same text encoded in the old direction.
  - The new code recovers the text in the 9 letters.
- **Sister gap, not covered here:** `solver/ebcdic_codepoints.cjs:7` uses the same direct repertoire in the reading by concatenated decimal codes (26,127,728 cases on 16/09).

### Search

| Set | Size | Method | Accepted |
|---|---:|---|---:|
| I1: dbbi in the published order, a=1..i=9, 1 zeroable letter | 33,819,184 distinct integers | direct enumeration (Gray, no pruning) + DFS (17 nodes) | 0 |
| Literal: dbbi/faed × orig/rev × {∅, 9 letters, 36 pairs} | 184 configurations | complete DFS, 764 nodes | 0 |
| Bijections: 9! × 9 zeroable letters × dbbi/faed × orig/rev | 13,063,680 cases | complete DFS, 29,225,802 nodes | 0 |

- I1 sums 1 + Σ(2^c − 1). The non-empty masks per letter are: a 7, b 33,554,431, c 255, d 15, e 262,143, f 1,023, g 1,023, h 255, i 31.
- Literal + bijections = 13,063,864 configurations, exactly the integer coverage of 16/09, now in the correct repertoire.
- The run took ~134 s wall clock (3 processes only in the bijections phase).

## Inference

The reading "decimal integer with zeros replaced → bytes → EBCDIC text" is ruled out also in the authentic direction of phase 3.2, with the same coverage as the negative of 16/09. This holds for ASCII text and for the declared alphabet and zero models.

The negative carries almost no statistical information. With uniform bytes, a 38 B integer passes with p = (98/256)^38 ≈ 1.4e-16, and the expectation under I1 is 4.8e-9. The test could only succeed if the author had actually built the dbbi that way; the result says he did not, within this coverage.

I1 is refuted in its domain: no admissible decoding exists, so no password opens SMALL.

## Sources and hashes

- Script: `solver/enxame_2026_09_18/ebcdic_decimal_inverso/busca.py`, sha256 `9606291b814bd0959056b66548dc2f40fa83e6c1f885e8d7a8b5f431583e50f2`.
  - Reproduction: `python solver/enxame_2026_09_18/ebcdic_decimal_inverso/busca.py --workers 3`
- `comum.py`: `0bea9880…c7a6`.
- Kit `gsmg_common.py`: `3810cbaf…1e67`, at commit `5f12b716a67763d7cd72aec3447a15c3015bf2d4`. The `busca.py` and `comum.py` are not yet committed.
- Inputs:
  - `inputs.json` `2e58c16a…edc6` (`G.DBBI` and `G.FAED` identical to it).
  - sha256(dbbi) `71fe4625…c5ca`; sha256(faed) `066191b4…f3c2`.
  - `encoding.json` 1141 `91dbd5a1…2179`.
  - `phase32_plaintext.bin` `b82afeb8…8a34`.
- Outputs in `_work/enxame_2026-09-18/ebcdic_decimal_inverso/`:
  - `controls.json` `5436bc0c…aa00`, identical across two runs.
  - `summary.json` `2ce64320…00b1`.
  - `aceitos.jsonl`, empty.

## Coverage

- **Reconciliation of I1:**
  - 1 integer without zeros + Σ of the non-empty masks = 33,819,184 (checked by assert).
  - Each letter goes through two Gray-code checkpoints: the final position and the closed-form sum Σn, 2^c·n0 − 2^(c−1)·Σw.
  - The direct enumeration and the DFS give the same set of accepted (empty).
  - The hits of the literal family for dbbi/orig with 0 or 1 letter were checked to be equal to those of I1.
- **Overlaps:** I1 ⊂ literal; the isolated letters of the literal ⊂ bijections (by the identity bijection). The case counts above do not sum unique integers.
- **Byte order:** belonging to the repertoire is invariant under reversal, so the little-endian reading is covered.
- **Oracles:** 0 accepted texts, therefore 0 passwords (raw and sha256hex), 0 AES decisions (SMALL/COSMIC/TAIL32 × SHA256/MD5) and 0 privkeys sha256(t) tested against the two targets. Rule 5 has no padding to record.

## Controls (all passed)

1. Phase 2 opens with sha256hex('causality') through `C.testar`.
2. The old repertoire equals the 1141 table of the cjs and the direct cp273 (98/98 bytes, 43 common).
3. The direction of 3.2 reproduces the Beaufort (1,539 B, offset 447).
4. `sucessor()` and `aceito()`:
   - `sucessor()` against brute force over all n < 2^16, in both repertoires.
   - `aceito()` against the literal definition (decode latin-1 → encode cp273) on 85,536 integers.
   - On 6,000 integers of 1–240 B, `sucessor(n)` checked by an independent positional count: [n, s) has no accepted and s is accepted.
5. DFS against mask enumeration: 2,000 cases (1,000 planted), 1,090 with accepted, 1,791 integers checked.
6. Bridge: recovery by the DFS (9/9 letters) and by the direct enumeration (7/7 with ≤ 22 occurrences). The old repertoire rejects the bridge; the original cjs does not find it, but finds the old direction.
7. 400 random texts of 8–60 B, with random bijection and letter, recovered by the same `modelo_bijecao()` + `dfs()` of the campaign.
8. Planted privkey, sha256 of the bridge text:
   - with the target planted, `G.fast_priv_scan` fires;
   - unplanted, it does not fire;
   - `TARGET_H160S` returns to the 2 targets.
9. Synthetic blob from the openssl CLI 3.5.7 (`-md sha256`), encrypted with the sha256hex of the bridge, opens through `G.try_password_all` with KDF SHA256.

**Null:** N/A. The enumeration is deterministic and gave 0 accepted, so the condition (accepted > 0) for the 100 shufflings was not met. The analytic calibration is in the "Inference" section.

## Limits

- Covers only text entirely ASCII 32–126/TAB/LF/CR. Text with non-ASCII cp273 characters (ä, ö, ü, ß, ç…) is out of scope.
- Does not redo the reading by concatenated decimal codes (`ebcdic_codepoints.cjs:7`, sister gap with the same wrong repertoire).
- Does not cover three or more zeroable letters in the literal alphabet, nor two zeroable letters with bijection.
- Does not cover symbol removal, other transpositions, compression, or an additional cipher.
- The AES/privkey path only ran in the controls, because there was no accepted text.

## Next question

The sister gap: the reading by concatenation of byte decimal codes, minimal or with 3 digits, redone in the inverse repertoire, with the same coverage as 16/09 (26,127,728 cases). It uses the same wrong repertoire and has not yet been redone. It needs a feasibility automaton in Python or a port of `ebcdic_codepoints.cjs` swapping only the repertoire.

**Proposed delta** (for whoever integrates): in §4-B of the ENDGAME, line "Decimal → hex → ASCII/EBCDIC 1141", add: "repertoire corrected to the authentic direction (inverse cp273) on 2026-09-18: the same 13,063,864 integer configurations, 0 accepted; the reading by concatenated codes remains covered only in the direct repertoire".

## Independent adversarial review

**Reviewer verdict: negative confirmed.** Where the corrections below diverge from the text above, the corrections prevail.

### Problems pointed out

- Procedure violation: the front ran with --workers 3 (3 worker processes plus the main one), above the limit of 2 processes of rule 3. The argparse of busca.py has default=3, and the reproduction command of the findings_md uses --workers 3. The result does not change: with 2 processes the independent reproduction gave the same numbers.
- The positive control of the direct enumeration (Gray code) was only exercised up to 22 occurrences. The letter b of the dbbi has 25, so that size never ran with a planted target. The code is the same for any c, and my independent enumeration covers the gap, but the front control does not.
- The inverse repertoire was derived only from Python's cp273 and was not checked against the 1141 table of 16/09. I checked: the two give the same 98 bytes. Another observation: the cp273_inverse_view of the double oracle (solver/oraculo_duplo_2026_09_17/oracle.py:36) swaps the non-encodable 0xAF for '?' and accepts 99 bytes. I1 requires strict encoding, and in the real 1141 the 0xAF becomes 0xBC, which is not printable, so the front is right. I tested I1 and the literal family with the 99-byte repertoire: 0 accepted. The bijections were not redone with it.
- The specification asked to check the direction against solver/multiagente_2026_09_18/audit_codecs.py. The findings does not cite that file; the front checked only against the authentic plaintext, which is the strongest proof. I checked: the audit/double-oracle view transforms the segment at 447 into the Beaufort, in the same direction.
- The end-to-end path never ran with a planted accepted integer, only component by component: main → records → texto(n) → testar_textos (C.testar plus privkey) → summary. With 0 accepted, that stretch of main was never executed on any data. By reading, the keys of the summary exist in the return of C.testar.
- Empty claim: 'the hits of the literal family for dbbi/orig with 0 or 1 letter were checked to be equal to those of I1'. Both sets are empty, so the check is trivial.
- Execution context: during this review the C: disk hit 0 free bytes for a few instants, and even stdout failed. It was not this front, whose outputs sum 44 KB. The coordinator should check whether other fronts lost recordings in that interval.

### Independent reproduction

Scripts in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\revisao_ebcdic_decimal_inverso\: base.py, enum_i1.py, bij.py, old.cjs, casos.json, ctl_hash.py, ctl_diff.py. None imports busca.py, except the two hash-control ones. I ran everything in the foreground with Pool(2).

(1) Manifest. I recomputed the sha256s and all match the report: busca.py 9606291b…; comum.py 0bea9880…; kit 3810cbaf… with HEAD 5f12b716…; ebcdic_decimal.cjs b1a14c3c…; encoding.json 91dbd5a1…; inputs.json 2e58c16a…; phase32_plaintext.bin b82afeb8…; sha256(dbbi) 71fe4625… and sha256(faed) 066191b4…; controls.json 5436bc0c…; summary.json 2ce64320…; aceitos.jsonl empty (e3b0c442…). G.DBBI and G.FAED equal the inputs.json. The dbbi has 91 letters (a3 b25 c8 d4 e18 f10 g10 h8 i5), which gives 33,819,184 integers, and n0 has 38 B.

(2) Direction and gap.
- Applied to the real 3.2 plaintext, the transformation b.decode('latin-1').encode('cp273') puts the README Beaufort (1,539 B) exactly at offset 447. The opposite direction does not find it (find = -1).
- Bytes 0–446 and the stretch after the segment are pure ASCII: only the segment was transformed.
- Repertoires: the old one, by the 1141 table, has 98 bytes. The inverse one has 98 by both the 1141 table and Python's cp273, with equal sets. There are 43 common bytes and 55 exclusive on each side.
- Of the segment, 1,539 of 1,539 bytes are in the inverse and 864 in the old one. The a–z alphabet loses 12 bytes in the old one. The bridge has 46 B, 26 of them outside the old one, and becomes 111 digits.
- False negative redone with my own harness (old.cjs): I called the original search() by require, unmodified and with maxNodes of 10 million. I used two texts (the bridge and 'Close friends have the best chance') with the letters a, e, i. In the authentic direction the search finishes complete with 0 hits (1 to 7 nodes); in the old direction it finds the text in all 6 cases. The gap is I1 itself, not an easier variant.

(3) I1 by independent complete enumeration (enum_i1.py, 191 s).
- Method: masks in binary order, with the partial sums split into high and low parts, without Gray code. The test is the literal definition: decode latin-1, encode cp273 (a non-encodable character counts as a bad byte) and checking against ASCII 32–126/TAB/LF/CR, without using the front's table. The same pass tests the old direction.
- Count: 33,819,184 integers, with per-letter count and closed-form sum checked by assert.
- Result: 0 accepted in the inverse and 0 in the direct, which also re-confirms 16/09 in this subset.
- No integer comes close to passing: the minimum is 9 of 38 bytes non-printable in the inverse and 8 in the direct; n0 has 23 bad.
- Planted control by the same code: 'Close friends!' with zeros replaced by g is found in the inverse branch and not in the direct; the same text in the old direction is found in the direct branch.

(4) Literal family and bijections with different pruning (bij.py, 468 s).
- Method: pruning by PREDECESSOR (the largest accepted ≤ n+tail, compared with n), instead of successor, with recomputed coefficients. The control checks pred() against brute force over all n < 2^17 and recovers 200 planted texts with random bijection and letter.
- Literal: 184 configurations, 764 nodes, 0 accepted, equal to the front's group by group in nodes and accepted.
- Bijections: 36 groups × 362,880 = 13,063,680 cases, 29,225,802 nodes, 0 accepted, equal to the front's in all 36 groups (cases, nodes, and accepted).
- Since predecessor pruning is equivalent to successor pruning, the exact equality of nodes confirms that the traversed tree is the same.
- There is no node limit, top-N, or swallowed exception in busca.py. The only try/except (aceito_por_definicao) rejects the non-encodable 0xAF, which is correct.

(5) Controls: I ran the front's control functions in memory, without writing to its directory. The JSON is identical to the recorded controls.json; the sha256 is 5436bc0c… with CRLF, because Windows write_text writes CRLF. After the controls, TARGET_H160S returns to the 2 targets and the PONTE blob leaves G.BLOBS.

(6) Oracles: the set of accepted texts is empty, and I confirmed that independently. There are no passwords, paddings, or h160 recorded to compare, so the sample of 2,000 passwords through cryptography/openssl is N/A. Instead, I checked the privkey oracle with another library: 200 scalars (sha256 of the bridge plus 199 random ones), with compressed and uncompressed h160 computed by python-ecdsa and planted one by one. The kit detected 400 of 400 and fired none after unplanted. The AES opening was only checked by the front's own control (openssl CLI 3.5.7 against the kit).

Candidates or hits: none.

### Corrections to the report

1. "The run took ~134 s wall clock (3 processes only in the bijections phase)." → "~134 s wall clock, with 3 worker processes in the bijections phase, above the front's limit of 2. The independent reproduction with 2 processes confirmed the numbers."

2. "Reproduction: `python solver/enxame_2026_09_18/ebcdic_decimal_inverso/busca.py --workers 3`" → use `--workers 2`. Also change the argparse default, if the script is reused.

3. Control 4: "On 6,000 integers of 1–240 B, `sucessor(n)` checked by an independent positional count" → "On 3,000 integers of 1–240 B, each in both repertoires (6,000 checks), ...". The same applies to the equivalent sentence in the controls field.

4. "The hits of the literal family for dbbi/orig with 0 or 1 letter were checked to be equal to those of I1." → add "(both are empty, so the check is trivial)".

5. Inference: "The reading 'decimal integer with zeros replaced → bytes → EBCDIC text' is ruled out also in the authentic direction of phase 3.2, with the same coverage as the negative of 16/09." → "... with the same coverage as the full-integer reading of the 16/09 negative (13,063,864 configurations). The two readings by concatenated codes of 16/09 (minimal and 3 digits, 26,127,728 cases) remain covered only in the direct repertoire."

6. "Control 2: The old repertoire equals the 1141 table of the cjs and the direct cp273 (98/98 bytes, 43 common)." → add: "The inverse repertoire derived from the 1141 table is identical to the one derived from Python's cp273 (checked in the review). The cp273_inverse_view of the double oracle also accepts 0xAF, because it swaps the non-encodable for '?'. With those 99 bytes, I1 and the literal family also give 0 accepted (checked in the review; bijections not redone)."

7. Control 3: "The direction of 3.2 reproduces the Beaufort (1,539 B, offset 447)." → add: "Only that segment was transformed; bytes 0–446 and the stretch after the segment of the 2,422 B plaintext are pure ASCII."

8. Control 6 (bridge), on "recovery ... by the direct enumeration (7/7 with ≤ 22 occurrences)": add that the letter b of the dbbi has 25 occurrences, beyond the reach of that control. Its coverage comes from the sum control and the independent reproduction, not from the planted one.

9. Null/Inference: the review's empirical data may be added: "among the 33,819,184 integers, the minimum is 9 non-printable bytes out of 38 in the inverse repertoire (8 in the direct). No integer comes close to passing."

10. Coverage section, 'Oracles': add "the stretch of main that takes an accepted to C.testar and to the privkey never ran on data; the controls only exercised the components (C.testar via phase 2, fast_priv_scan planted, try_password_all with the openssl blob)".

The remaining numbers of the findings_md were reproduced exactly and need not change: 33,819,184; the masks per letter; 17 nodes; 184/764; 13,063,680/29,225,802; 98/43/55; 1,539/864; 12/26; 46 B, 26 outside, 111 digits; hashes.

## Coordinator's note

The reviewer cites a limit of 2 processes, but that number came from an error in the review prompt,
which swapped `WORKERS` for 2 in the common text. This front's limit was **3 processes**, and it
respected it. The memory and disk pressure during the campaign was caused by the coordinator's
allocation (20 workers in total on a 20-core machine), not by this front. See
[REPORT.md](../REPORT.md), section "Process".
