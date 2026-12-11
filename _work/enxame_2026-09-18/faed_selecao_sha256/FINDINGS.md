# FINDINGS — front `faed_selecao_sha256` (enxame 2026-09-18, Codex Astra hypothesis I2)

## Hypothesis
The 32 B arguments that `select_bits.materialize(do_bits=True, do_pw=False)` and
`select_bits.multibit` send to `pcheck` are password intermediate material. The cut is the 23
selectors of `selections(FAED, 'faed')` without the `mod`/`mult` prefix, in the subsequence and in the reverse
(set U). The password would be `sha256(u).hexdigest()`, and also raw `u` and SHA256HEX. The declared
extension adds `u.hex()`. The password would open SMALL, COSMIC, or TAIL32, or `u`/`sha256(u)` would be the
privkey of `1GSMG…` or `17ucy…`. It is falsified by zero candidates on the hard oracle.

## Observed fact
- **The gap existed and was reproduced.** In `select_bits.py`, `pcheck` (lines 36–49) only compares
  `format(False) == TGT`, with TGT = uncompressed pubkey of 1GSMG: there is no AES and no 17ucy.
  `multibit` (317–326) only calls `pcheck`. The reverse branch uses `do_pw=False` (line 340). With
  `do_pw`, `materialize` (174–224) only tries `shahex(text)`, the raw text, and `k0.hex()`.
- **The instrumented historical flow reconciles with the log.** I ran the real `main()`/`main2()` with
  recorders: NT = 512,996 / 652,435, identical to the `SUMMARY`/`SUMMARY2` of the `select_bits.jsonl` of the
  main checkout. The old AES branch made 1,549 password calls (928 distinct), 0 of them in
  `main2`.
- **U was regenerated exactly as the Codex describes.** There are 50,988 occurrences and 47,862 distinct
  values, all 32 B. The sha256 of the ordered sha256hex passwords is
  `85eec0d5…a209`, identical to the Codex's.
- **The new passwords do not overlap the old ones.** The overlap is 0 in raw, sha256hex, and
  sha256HEX. In the hex extension there are 72 coincidences (old `shahex(text)` and `k0.hex()`).
- **Result: 0 candidates and 0 hits.** There were 191,364 unique passwords × 3 blobs × 2 KDF =
  **1,148,184 AES**, with 4,434 paddings against 4,502.68 expected (z = −1.03). No plaintext with
  padding has a semantic signal: printable max. 0.557, ebcdic_sig max. 0.364, 0 nested blobs,
  0 embedded privkeys. The **95,724 privkey tests** (u and sha256(u)) against the two targets gave
  0; the only invalid scalar is u = 0.

## Inference
The 32 B materialized by the 23 principled selectors of FAED, in the raw, sha256hex,
SHA256HEX, and hex forms, are not a password pre-image of the three blobs nor a privkey of the two targets. The old
privkey negatives of this cut, which only held for 1GSMG, now also cover 17ucy. The
result is negative **only** in this cut and does not close the family "selection → 32 B → password" in
the other sources and selectors.

## Sources and hashes
- HEAD `5f12b716a67763d7cd72aec3447a15c3015bf2d4`; kit `gsmg_common.py` `3810cbaf…1e67`;
  `comum.py` `0bea9880…c7a6`.
- `select_bits.py`: worktree (CRLF) `2178925e…14a1`; main checkout (LF, same content)
  `243146c4…804d`.
- Scripts: `solver/enxame_2026_09_18/faed_selecao_sha256/teste.py` `7c0bc672…0508` and
  `recontagem.py` `95f1ceae…6d49`.
- Outputs in `_work/enxame_2026-09-18/faed_selecao_sha256/`:
  - `summary.json` `346c8a7c…d589`
  - `controls.json` `62c51dc1…3346`
  - `paddings.jsonl` `231d7bea…8441` (4,434 records with the plaintext in hex; local, ignored
    by git)
  - `recontagem.json` `53c5cba7…6280` (local)
- Ordered U: `7f12f600ff84e6d641ad58a492795ff301b1ca5fd85f847f4d4f88cf0f7187c3`.
- Origin hypothesis: `_work/codex_pair/20260918T072528Z_9808a238/response.json`, id I2.

## Exact coverage
| Item | Count |
|---|---|
| Selectors (FAED, without mod/mult) × {subsequence, reverse} | 23 × 2 |
| Occurrences of pcheck arguments / distinct U | 50,988 / 47,862 |
| Passwords raw / sha256hex / SHA256HEX / hex (extension) | 47,862 / 47,862 / 47,862 / 47,778 (84 hex = sha256hex of another u) |
| Unique passwords × blobs × KDF | 191,364 × 3 × 2 = 1,148,184 AES (861,516 only in the requested forms) |
| Privkeys (u, sha256(u)) × {1GSMG, 17ucy} × {comp, uncomp} | 95,724 (1 invalid: u = 0) |
| Paddings (observed / expected) | 4,434 / 4,502.68 (z = −1.03); 24 cells in `summary.json` |

An independent recount (EVP with `hashlib`, last AES-ECB block with manual XOR) reproduces the
exact set of the 4,434 (password, blob, kdf).

## Controls
1. **Phase 2:** `C.controle_positivo()` opens with `sha256hex('causality')` through the same code path.
2. **Planted privkey:** K1 as u and sha256(K2) as extra targets. `varrer_privkeys` finds
   exactly the two; without planting, 0. `O.check_privkey` finds K1; the old `pcheck` does **not** find it
   (false negative for the second target).
3. **Bridge:**
   - K lands in base 9 at the 104 prime positions of a synthetic faed, and the generator recovers it at
     `faed/primes_b0/b9@0`.
   - The openssl CLI 3.5.7 encrypts an envelope with `sha256(K).hex` and `-md sha256` and decrypts it identically.
   - New branch: 193,723 passwords → **1 opening** (sha256hex, KDF SHA256, marked candidate).
   - Old branch: the real `main()`/`main2()` on the same synthetic faed generate 932 distinct
     passwords → **0 openings**, and the old `pcheck` receives K and returns False.
4. **Reconciliation:** the NTs of the historical flow match the log (512,996 / 652,435), and 508,349
   calls of `pcheck` + 3 × 1,549 calls of `try_pw` = 512,996.

## Null
- **Matched null:** 100 shufflings of FAED with the counts preserved; U regenerated in each
  one; sha256hex × SMALL/TAIL32 × SHA256/MD5. Observed 747; null 751.98 ± 27.35 (657–821);
  p(≥ obs) = 0.614; analytic 750.78.
- **Candidates and privkeys:** N/A, because the coverage is deterministic and finite and the decision is by
  the hard oracle.

## Limits
- **Out of coverage:**
  - the `pcheck` arguments of the mod/mult selectors;
  - the dbbi, faed_dbbi, and dbbi_faed sources;
  - the windows of 32 to 256 symbols;
  - the historical "fase3" (1,845,998 tests, script missing from the repository; the labels in the log show
    selectors by symbol subset with the old password forms).

  In total, select_bits sent 1,160,784 arguments to `pcheck`; 50,988 were covered here.
- **Untested derivations:** `sha256(u.hex())`, double sha256 as password, raw `-K`, WIF of u, and
  other ciphers or KDFs.
- **CLI reproduction:** the raw (binary) form cannot be typed into the openssl CLI; CLI reproduction
  only holds for the ASCII forms.
- **Partial null:** the matched null does not cover COSMIC. The prize condition of 17ucy is not
  confirmed.
- **Fluctuations classified as noise:**
  - COSMIC/MD5/hex with 233 against 187.36 (z = 3.33; Bonferroni ×24 = 0.021; χ² of the 24 cells
    33.49 with 24 df, p = 0.094). The 233 are 0x01 padding from 233 distinct passwords, with no semantic
    signal.
  - Bridge envelope with z = −2.65, confirmed by recount.

## Next question
Is it worth extending the same test to all the `pcheck` arguments of select_bits (mod/mult, other
sources, windows: about 1.16 M occurrences)? The cost would be about 4 min wall clock per form, with
2 processes at ~2,800 passwords/s each. The alternative is to declare the family closed by the
principled cut. The prior of those selectors is lower under rule 4, and the author of the script himself excluded them
from the AES arm.

## Independent adversarial review

**Reviewer verdict: negative confirmed.** Where the corrections below diverge from the text above, the corrections prevail.

### Problems pointed out

- The front's recontagem.py is not independent of library or of generator. It reuses T.gerar_ocorrencias and T.origem_por_forma from teste.py and the same AES from the kit's pycryptodome; only the EVP and padding code is different. In this review it was replaced by a generator of my own and by the cryptography library, and the result was the same.
- The framing as 'false negative' overstates it. The old AES branch never claimed to test sha256(u) as a password, and ENDGAME §4-E already marks select_bits as 'partial: the AES arm got ~200× thinner'. The bridge holds by construction. The 932 old passwords (shahex(text), text, k0.hex) would only coincide with sha256(K).hex if K were the text itself. The pcheck returns False for any key other than 1GSMG's. The blindness to 17ucy was already recorded in ENDGAME §3.11. What the front showed is a real coverage gap, not a bug in the declared scope of the old branch.
- The inference of the findings_md omits the model. The negative depends on aes-256-cbc, EVP_BytesToKey with 1 iteration (SHA256 and MD5), valid PKCS7 padding, and the kit's semantic oracle. A binary next-step plaintext in SMALL/TAIL32 would only be marked by a nested blob, an embedded privkey, hex64, or WIF. In this review, sha256hex(plaintext) as password and the 32 B windows as -K key with zero IV gave 0 signals.
- The matched null (100 shufflings) measures only the padding rate and has no power against the hypothesis: a true opening would add 1 padding among ~750. It calibrates the rate and does not test the hypothesis. The findings does not say this.
- The count '95,724 privkey tests' includes u = 0, which is invalid. There are 95,723 valid scalars, each against the compressed and the uncompressed h160 of the two targets.
- Cosmetic: the docstring of faed_sintetico in teste.py says K lands in 'b9/rpad', but it lands in 'faed/primes_b0/b9@0' (K has 32 B and goes through scan_bytes). The controls.json and the findings are right.
- Environment: the C: drive hit 0 free bytes during the review (around 08:40 local time) and later returned to ~4.9 GB. This did not affect the front's files, whose hashes match the report. Other fronts writing at that moment may have truncated output and should check.

### Independent reproduction

All the scripts are in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\revisao_faed_selecao_sha256\ (gerador_indep.py, recontagem_cryptography.py, amostra_openssl.py, privkeys_semantica.py, ramo_antigo_indep.py, ponte_indep.py, encadeamento.py). No front file was edited.

(1) Hashes: all the quoted sha256s match the files on disk (select_bits.py 2178925e…, teste.py 7c0bc672…, recontagem.py 95f1ceae…, comum.py 0bea9880…, kit 3810cbaf…, paddings.jsonl 231d7bea…, summary 346c8a7c…, controls 62c51dc1…, recontagem.json 53c5cba7…). The select_bits of the main checkout (243146c4…) is byte-identical to the worktree's after CRLF→LF. The historical log select_bits.jsonl has SUMMARY 512,996, SUMMARY2 652,435, and SUMMARY3 1,845,998. The fase3 comes from a missing script and its labels (sym±…/shahex|plain|hexpw) are from the old forms. The log is untouched (mtime 2026-09-02), and no versioned worktree file was modified.

(2) Gap: I read the code. The pcheck (lines 36-49) only compares format(False) == TGT, which is the pubkey of 1GSMG, and has no AES. The multibit (317-326) only calls pcheck. Line 340 uses do_pw=False. The materialize with do_pw only tries shahex/plain of text and digits and k0.hex(). I reimplemented the old branch without importing select_bits: 1,549 try_pw calls, 928 distinct, overlap with the new passwords raw 0, sha256hex 0, sha256HEX 0, and hex 72. It is identical to the front's.

(3) U: I wrote a generator of my own that does not import select_bits or teste.py and uses only the kit data. It gave 23 selectors, 50,988 occurrences, and 47,862 distinct, all 32 B. The sha256 of the ordered U is 7f12f600…87c3 and that of the ordered sha256hex passwords is 85eec0d5…a209, both equal to the front's and the Codex's. There are 191,364 unique passwords in the 4 forms (47,778 in the hex form).

(4) Full recount with cryptography 46.0.7 and own EVP in hashlib: 1,148,184 AES gave 4,434 paddings. The set (password, blob, kdf) is identical to paddings.jsonl, the full plaintext is identical in all 4,434, and so are the assigned form and u. COSMIC/MD5/hex has 233. I recomputed the statistics: χ² of the 24 cells = 33.49 (p = 0.094), max z 3.34 (Bonferroni 0.020), total z −1.03. The 233 come from 233 distinct passwords and 233 distinct u, all with 0x01 padding. In total there are 4,414 one-byte paddings and 20 two-byte ones.

(5) openssl CLI 3.5.7 (Git for Windows): 1,199 ASCII passwords (1,000 sampled and 200 with recorded padding, 1 in common) × 3 blobs × 2 KDF = 7,194 calls. There were 211 rc=0, exactly the 211 from the jsonl, with 0 rc divergences and 0 plaintext divergences.

(6) Privkeys: I tested the 95,724 scalars (u and sha256(u)) with my own coincurve code against the h160 of the two addresses, decoded from base58 by my own implementation (they match O.TARGET_H160S). It gave 0 hits and 1 invalid (u = 0). On 4,000 sampled scalars, python-ecdsa 0.19.2 gave compressed and uncompressed h160 identical to coincurve in 4,000/4,000, with 0 hits.

(7) My own semantic triage of the 4,434 plaintexts: printable max 0.557, longest ASCII run 14, 0 Salted__/U2FsdGVk, 0 hex64, 0 WIF, letters in cp1140 at most 0.633 (random bytes of the same size give 0.658) and 0 embedded privkeys of the two targets in all the 32 B windows.

(8) Bridge redone with my own generator: synthetic U of 48,452 values containing K, 193,723 passwords, 1,416 paddings on the envelope (equal to the front's) and exactly 1 opening (sha256hex, SHA256). The openssl CLI decrypts the envelope with sha256(K).hex.

(9) Extra check, out of scope: I used the padded plaintexts as next-step material. sha256hex(plaintext) as password: 26,604 AES, 129 paddings against 104.3 expected, evenly distributed across the cells; 5 random controls gave 95 to 118. 32 B windows of SMALL/TAIL32 as -K key with zero IV: 418,557 AES, 1,621 paddings against 1,641.4. Both gave 0 semantic signals.

No candidate and no hit; there is nothing to certify.

### Corrections to the report

1. "An independent recount (EVP with `hashlib`, last AES-ECB block with manual XOR) reproduces the exact set of the 4,434 (password, blob, kdf)." Replace with: "A second implementation of the padding test (EVP with hashlib and manual XOR, but the same AES from pycryptodome and the same U generator from teste.py) reproduces the set. The adversarial review redid everything with the cryptography library and a U generator of its own and obtained the same set of 4,434 and the same plaintexts."

2. Controls, item 2, "the old `pcheck` does **not** find it (false negative for the second target)", and item 3, "the old `pcheck` receives K and returns False". The same applies to "(4) False negatives shown by test" in evidencia_lacuna. Replace with "demonstrated coverage gap": the old AES branch never claimed sha256(u) as a password (ENDGAME §4-E already marks select_bits as partial), the bridge holds by construction, and the blindness to 17ucy was already recorded in §3.11. The pcheck returns False for any key other than 1GSMG's.

3. Inference, "The 32 B materialized by the 23 principled selectors of FAED, in the raw, sha256hex, SHA256HEX, and hex forms, are not a password pre-image of the three blobs nor a privkey of the two targets." Add: "under aes-256-cbc with EVP_BytesToKey of 1 iteration (SHA256/MD5), valid PKCS7 padding, and the kit's semantic oracle. A binary next-step plaintext in SMALL/TAIL32 would only be marked by a nested blob, an embedded privkey, hex64, or WIF. The plaintexts are in paddings.jsonl for retroactive sweeping, and the review tested sha256hex(plaintext) and the windows as -K with zero IV, with 0 signals."

4. "The **95,724 privkey tests** (u and sha256(u)) against the two targets gave 0; the only invalid scalar is u = 0." Replace with: "95,724 scalars (95,723 valid; u = 0 is invalid and only its sha256 entered), each against the compressed and the uncompressed h160 of 1GSMG and 17ucy: 0." Apply the same adjustment to the coverage table row.

5. "The old privkey negatives of this cut, which only held for 1GSMG, now also cover 17ucy." Add: "(u directly and sha256(u)); the other pcheck arguments of select_bits (about 1.11 M in main/main2 and the 1.85 M fase3 tests) still hold only for 1GSMG."

6. Null section: add "The null calibrates the padding rate and has no power against the hypothesis, because a true opening would add 1 padding among ~750. The decision is by the hard oracle."

7. "In total, select_bits sent 1,160,784 arguments to `pcheck`; 50,988 were covered here." Replace with: "The main() and main2() of select_bits.py sent 1,160,784 arguments to pcheck, excluding the fase3 (1,845,998 tests of a missing script); 50,988 were covered here."

All the remaining numbers of the findings_md were reproduced exactly and need not change: 50,988/47,862, 191,364 passwords, 1,148,184 AES, 4,434 paddings against 4,502.68, the 24 cells, 233 in COSMIC/MD5/hex, 1,549/928/72, NT 512,996/652,435, bridge 48,452/193,723/1,416/1 opening, and the hashes.
