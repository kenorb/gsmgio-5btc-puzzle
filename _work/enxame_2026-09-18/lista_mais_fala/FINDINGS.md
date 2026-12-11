# FINDINGS — `lista_mais_fala` front (Codex Astra hypothesis I3)

Campaign `enxame_2026-09-18`. Script: `solver/enxame_2026_09_18/lista_mais_fala/lista_mais_fala.py`.
Outputs: `_work/enxame_2026-09-18/lista_mais_fala/{summary.json, controls.json, paddings.jsonl}`.

## Hypothesis

`matrixsumlist → lastwordsbeforearchichoice` calls for two operands concatenated in page order:

- `b`: one of the 270 numeric lists isolated from `reinsert_primes.generate_materials`, with the prime p reinserted into the DBBI markers (L83/L84);
- `f`: the 1–30 words immediately before one of the 5 occurrences of "choice" in the Architect scene, glued without spaces, with case and apostrophe preserved, plus the lowercase form.

The password is `sha256hex(UTF8(b+f))`. The hypothesis is refuted if no password opens SMALL, COSMIC or TAIL32 (EVP SHA256 or MD5) with a candidate and if `sha256(b+f)` is not the privkey of one of the two targets.

## Observed fact

**Negative.** There were 474,120 distinct passwords and 2,844,720 AES decisions, with zero result:

- 0 candidates: no semantic plaintext, no nested blob, no hex64, WIF or EBCDIC;
- 0 embedded privkeys;
- 0 of 474,120 sha256 digests matched `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` or `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`.

There were 11,196 valid PKCS7 paddings against 11,155.77 expected (z = +0.38). The maximum printable was 0.582.

| Group | Passwords | AES | Paddings (exp.) | z | Cand. |
|---|---:|---:|---:|---:|---:|
| I3 core: sha256hex(b+f), F with U+2019 | 62,910 | 377,460 | 1,460 (1,480.24) | −0.53 | 0 |
| ext.: raw(b+f) | 62,910 | 377,460 | 1,468 (1,480.24) | −0.32 | 0 |
| ext.: f+b, sha256hex and raw | 125,820 | 754,920 | 2,986 (2,960.47) | +0.47 | 0 |
| ext.: F with ASCII apostrophe or no apostrophe (206 new strings) × {b+f, f+b} × {sha256hex, raw} | 222,480 | 1,334,880 | 5,282 (5,234.82) | +0.65 | 0 |
| **total** | **474,120** | **2,844,720** | **11,196 (11,155.77)** | **+0.38** | **0** |

The groups are disjoint: each group only received passwords not seen in the previous ones.

The privkey was tested against 474,120 distinct digests:

- 237,060 `sha256(material)`, equal to the sha256 of the raw passwords;
- 237,060 `sha256(sha256hex password)`.

Both targets were tested with compressed and uncompressed pubkey.

## Gap, reproduced before execution

**By the code.** No previous generator composes a numeric list with real speech:

- `reinsert_primes.py:179` (`compose_materials`) glues the list only to the literal labels `lastwordsbeforearchichoice` and `thispassword`;
- `reinsert_architect.py:24` uses 2 fixed clauses;
- `critico_familia2.py:206` and `familia2_lastwords.py:209` (`COMPOS`) compose the speeches only with fixed labels.

**By the sets.** The intersection with the passwords and materials of this front gave 0 in all sources:

- critico_familia2, re-run from its own definitions via `ast`, without the module effects: 55,576 passwords, count equal to the one in the summary in `run.jsonl`;
- reinsert_primes, all compositions: 3,240 values;
- reinsert_architect: 1,080 passwords;
- the 14 corpora of the `reinsert_architect_evidence` audit: 188,142 values, with the sha256 of each file checked;
- the 1,610 `pw` fields of the familia2 padding logs.

## Exact coverage

**B.** There are 270 bases:

- L83 and L84;
- both, only b, only be modes;
- all exact rectangles;
- row and column sums, direct and reversed;
- concatenated and CSV serialization.

The bases match byte for byte with `reinsert_primes_v2/materials.jsonl`.

**F_core.** There are 233 distinct strings, coming from 300 textual occurrences (5 occurrences of "choice" × 30 windows × 2 cases). The occurrences are at indices 180, 184, 347, 356 and 733 of 830 words. The scene comes from `cena_completa` over MISC.txt, and the words follow the critic's regex, `[A-Za-z][A-Za-z'’]*`.

The sha256 of the sorted concatenation of the 62,910 core passwords is `ba03b9f52e8466c009a758fe19a953cd60ac662cc39bd0f7f5fd7ffe8af88b3d`, checked.

**Blobs and KDF.** SMALL, COSMIC and TAIL32 × EVP-SHA256 (primary) and EVP-MD5 (control).

**Plaintexts with padding.** They went through `fast_priv_scan` (raw32 direct), `nested_blob` and `semantic`. All are in hex in `paddings.jsonl`, with provenance: group, material, form, order and variant.

## Controls

All passed:

- **Phase 2:** opens with `sha256hex("causality")` through `comum`.
- **Phase 3 bridge:** the same concatenator applied to the 7 parts gives `1a57c572…30d5`, which opens PHASE3 only with EVP-SHA256.
- **openssl CLI 3.5.7:** opens phases 2 and 3 with `-md sha256`.
- **Bases:** the 270 are identical to the ones saved in the v2 reinsertion.
- **Planted synthetic key:** I planted a key in an encrypted blob with a password from the core. `C._um` (the same `try_password_all`) recovered it in SHA256 and in MD5.
- **Privkey sweep:** with the h160 of `sha256(material)` planted as target, the sweep fires; with another material, it does not fire.
- **Restoration:** the synthetic targets were removed at the end; `TARGET_H160S` went back to the 2 real targets.

## Null

The padding rate was compared with the analytical reference ≈ 1/255: total z = +0.38 and |z| < 0.7 in all groups. The distribution by blob and KDF is homogeneous. I did not run a shuffling null: it is a finite deterministic sweep, with no score to compare.

## Inference

The I3 reading — reinserted list followed by real speech before "choice", concatenated and passed through SHA256 — is refuted in the declared scope. The same goes for the extensions: raw form, reverse order and the two apostrophe normalizations. The paddings are noise compatible with 1/255.

## Sources and hashes

- Commit (HEAD and kit): `5f12b716a67763d7cd72aec3447a15c3015bf2d4`
- `gsmg_common.py`: `3810cbaf…1e67`
- `lista_mais_fala.py`: `44188452…ad59`
- `comum.py`: `0bea9880…c7a6`
- `reinsert_primes.py`: `c335e1ae…aa9b`
- `critico_familia2.py`: `69162e22…2f74`
- MISC.txt: `223d7f76…5ac7`
- `paddings.jsonl`: `bf8f1d14…d571` (11,196 lines, 15.2 MB)
- `summary.json`: `de859611…6e6e`
- `controls.json`: `83085f84…1b2b`

Run time: 138 s with 2 processes.

## Limit

- **Outside the scope:**
  - separators and intermediate labels (`thispassword`, `yinyang`);
  - uppercase sha256HEX and double sha256 as password;
  - PBKDF2 and iterations;
  - windows with more than 30 words or after "choice";
  - other transcriptions of the scene.
- **Bases premise:** the 270 bases depend on the reinsertion of the prime p into the markers, which is an inference.
- **Scene source:** MISC.txt is not an authenticated creator source. The first occurrence of "choice" in the parser falls after "I’ll fuckin’ kill you", an artifact of the reconstruction order.
- **Plaintext sweep:** I did not sweep raw32 little-endian nor the cp273/UTF-16 views. The plaintexts stayed in hex for retroactive sweeping.
- **Gap audit:** compares with re-run generators and preserved corpora, which does not prove absence across the whole historical search.

## Next question

Do any of the 11,196 plaintexts of `paddings.jsonl` show structure in the reverse cp273, direct cp273 or UTF-16 views, or in raw32 little-endian? The `lacuna_cp273_utf16` front can run over that file with `processar()`.

Otherwise, the only I3 variation with prior compatible with rule 4 would be an explicit separator between the operands (space or comma, as in the CSV of the list). It should only be tested if there is input that justifies it.

## Independent adversarial review

**Reviewer verdict: negative confirmed.** Where the corrections below diverge from the text above, the corrections prevail.

### Problems raised

- ENVIRONMENT (urgent for the coordinator): during the review the C: disk reached 0 bytes free (Get-PSDrive C: Free = 0; the rtk failed with 'Insufficient disk space'). The front's files were already written and their hashes check out, but any new write (FINDINGS.md, other fronts) may fail or come out truncated. I deleted nothing.
- Controls described as 'through the same code path of the campaign', but not all of them go through it. Only (a), phase 2, goes through C.testar → Pool → _um → try_password_all. The planted one (e) calls C._um in the main process, without testar, without Pool and without the group and candidate loop of main(). The phase 3 bridge (b) uses G.aes_try directly and the concatenar() function, which montar() does not call (the enumeration uses b + f directly). The equivalence is semantic, not the same code.
- No control exercises the candidate registration path of main() (g[c['senha'].encode('latin-1')], the reproduction through openssl and candidatos.jsonl). From reading the code the risk is low, but a bug there would go unnoticed.
- The homogeneity by blob and KDF was claimed citing only the core. In the ext_apostrofo group, the COSMIC/EVP-SHA256 cell has 968 paddings against 872.47 expected (z = +3.24), the largest |z| of the 24 cells. Everything points to noise: the global chi-square gives 24.93 with 24 cells (p ≈ 0.41), and the Bonferroni value over the 24 cells is ≈ 0.03. The cell has 968 distinct passwords, no duplicates, spread over the four combinations of form and order (265/253/238/212). The padding bytes are compatible (964 with pad 1, 4 with pad 2), and my independent implementation reproduces the same 968. The report should declare this instead of omitting it.
- The sentence about 'I’ll fuckin’ kill you' attributes the position of the 1st occurrence of 'choice' to an artifact of the reconstruction. It is not: in MISC.txt (block 1 '*skipped in puzzle*'), the line 'TV Neos: … I’ll fuckin’ kill you!' comes immediately before 'Neo: Choice. The problem is choice.', and the parser only preserves that order from the file.
- The gap was reproduced only against the audited adjacent generators (4 scripts, the 14 corpora and 2 logs), but the text says 'no previous generator'. In practice the gap is trivially true because the 270 B bases only exist since 2026-09-18 (reinsert_primes). The architect_sum_attack.py already crossed sum lists with the Architect transcription, but as indices, not as concatenation. A sensitivity control of the intersection was also missing, that is, showing that the procedure flags a known overlap. For the sha256hex passwords, which are ASCII, the risk of spurious zero by encoding is nil; for the raw forms with U+2019, it was not tested.

### Independent reproduction

Own script in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\revisao_lista_mais_fala\indep.py, with result in indep_resultado.json and openssl_amostra.py in the same folder. The script does not import the kit, comum.py, reinsert_primes or critico_familia2 to decide anything; the kit only enters to compare blob and target bytes.

(1) Recoded enumeration. I read the DBBI from the README and recoded the segmentation by b/be primes as a breadth-first search, the both/b/be modes, all rectangles, the direct and reversed sums and the concat and csv serializations. It gave 270 bases, identical to the ones isolated from reinsert_primes_v2/materials.jsonl. I recoded the scene parser over MISC.txt (sha256 223d7f76…5ac7 checked): there are 830 words, with 'choice' at indices 180, 184, 347, 356 and 733. That yields 300 windows and 233 F strings; the sha256 of the sorted core gives ba03b9f5…8b3d, equal to the specification's. The disjoint groups match the front (62,910 / 62,910 / 125,820 / 222,480, total 474,120). The 206 new F strings split into 103 with ASCII apostrophe and 103 without apostrophe.

(2) Independent AES, on the ENTIRE set and not a sample. I used the cryptography library (not pycryptodome) and EVP_BytesToKey via hashlib. The padding was checked through the last block, D(C_n) xor C_{n-1}, with full CBC decryption only on the paddings. The blobs came from the sources: SMALL from the salph lines 6 and 8 of MISC.txt, COSMIC and TAIL32 from the README. There were 2,844,720 decisions in 36 s. Result: 11,196 paddings, with the same set (password, blob, KDF) as the front's paddings.jsonl. None appears on only one side, no plaintext hex diverges, no password is outside the set and no group diverges. The jsonl has 11,196 lines, unique keys and unique plaintexts. Per group: 1,460 / 1,468 / 2,986 / 5,282. Positive control through the same varre_aes: phase 2 opens with sha256hex('causality') and phase 3 with 1a57c572…30d5, both only in SHA256.

(3) openssl CLI 3.5.7 (Git for Windows), with password by file. 40 sampled paddings reproduce the plaintext byte for byte (40/40), and 40 decisions without padding fail (40/40).

(4) Own semantic triage of the 11,196 plaintexts. Maximum printable 0.582, equal to the reported one. Salted__, U2FsdGVk, hex64 and WIF: zero. Maximum ebcdic_sig 0.351. The letter fraction under cp273 has maximum 0.747, equal to the maximum of a null of random bytes with the same lengths (0.747). Printable in UTF-16 LE/BE: maximum 0.051.

(5) Privkey. The addresses were decoded by own base58check and match O.TARGET_H160S; the h160 of the 1GSMG pubkey also checks out. I passed the 474,120 digests through coincurve, with my own code: 0 hits. On a sample of 2,000 digests through python-ecdsa, the compressed and uncompressed h160s coincide with coincurve's in 2,000 of 2,000, with 0 hits. The planted control of my scanner detects the synthetic target.

(6) Raw32 on the plaintexts with padding, in BOTH byte orders. I swept all 7,404 of SMALL and TAIL32 plus 150 sampled from COSMIC: 1,099,514 windows, 0 hits. This goes beyond the direct order the front swept.

(7) Hashes checked: lista_mais_fala.py, comum.py, gsmg_common.py (no diff against HEAD 5f12b716), reinsert_primes.py, critico_familia2.py, MISC.txt, paddings.jsonl, summary.json and controls.json match the declared ones. The line numbers cited in the gap evidence (reinsert_primes.py:179, reinsert_architect.py:24, critico_familia2.py:206, familia2_lastwords.py:209) check out.

From reading the code, there is no top-N, filter or silent limit. The only swallowed except is the one for invalid secret in fast_priv_scan, with probability of ~2^-128. The per-group counts match the generated items.

### Corrections to the report

1. In Limit/'Scene source' (and in item 3 of 'limits'): 'The first occurrence of "choice" in the parser falls after "I’ll fuckin’ kill you", an artifact of the reconstruction order.' → Replace with: 'Occurrences 1 and 2 (indices 180 and 184) are Neo's lines ("Choice. The problem is choice."), which in MISC.txt come right after the TV Neos line "…I’ll fuckin’ kill you!" (the file's own order, block 1). Occurrences 3 and 4 (347 and 356) are in the Architect's canonical fragment "Please As I was saying…", and only the 5th (733) is the Architect's "the problem is choice". The windows cross speech boundaries.'

2. In 'controls': 'All passed, through the same code path of the campaign.' → Replace with: 'All passed. Phase 2 goes through the same path (C.testar → Pool → try_password_all). The planted one uses C._um, the same try_password_all, outside the Pool and the group loop. The phase 3 bridge uses G.aes_try and concatenar(), which the enumeration does not call (it uses b + f directly). The openssl CLI is independent by construction. No control exercises the candidate registration of main().'

3. In Controls/'Phase 3 bridge': 'the same concatenator applied to the 7 parts gives 1a57c572…30d5' → Replace with: 'the concatenation without separator (the same b + f operation, done by concatenar()) applied to the 7 parts gives 1a57c572…30d5'.

4. In Null: 'The distribution by blob and KDF is homogeneous.' (citing only the core) → Add: 'Of the 24 group×blob×KDF cells, the largest is ext_apostrofo COSMIC/SHA256, with 968 against 872.47 (z = +3.24). The global chi-square is 24.93 with 24 cells (p ≈ 0.41) and the Bonferroni of the maximum cell ≈ 0.03. The cell has 968 distinct passwords, spread over form and order (265/253/238/212), and is reproduced by independent implementation. It is compatible with noise.'

5. In 'Gap, reproduced before execution': 'No previous generator composes a numeric list with real speech' → Replace with: 'None of the audited adjacent generators (reinsert_primes, reinsert_architect v1/v2, critico_familia2, familia2_lastwords) composes a numeric list with real speech. The 270 bases only exist since 2026-09-18. The architect_sum_attack.py crossed sums with the transcription, but as indices, not by concatenation.'

6. In Limit/'Plaintext sweep' and in item 4 of 'limits': add that the review swept raw32 in both orders on all 7,404 plaintexts of SMALL/TAIL32 and on 150 of COSMIC (1,099,514 windows, 0 hits). The reverse cp273 (maximum equal to the null, 0.747) and UTF-16 LE/BE (maximum 0.051) show no structure. Only the reverse raw32 on the other 3,642 plaintexts of COSMIC and the full views of the lacuna_cp273_utf16 front remain outside.

7. In 'Next question': remove or downgrade the suggestion of running processar() over this paddings.jsonl, since the review answered it partially (item 6).

8. (Optional) In Observed fact: add that the independent reproduction, with cryptography and own base58, gave the same set of 11,196 paddings byte for byte and 0 hits on the 474,120 digests.
