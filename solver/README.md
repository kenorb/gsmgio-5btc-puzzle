# solver/ — kit, oracles and campaigns

The final password and the prize key remain unvalidated (see [`ENDGAME.md`](../ENDGAME.md)).
This folder holds the **kit** that any new test must use, the **verifiers** that support
the refutations, and the **closed campaigns**, kept as reproducible evidence. Nothing here is
a solution. Read the campaign's report (`_work/<name>/REPORT.md`, index in
[`docs/RESEARCH-INDEX.md`](../docs/RESEARCH-INDEX.md)) before running a script.

## Execution rules

- Python: the 3.12 interpreter of the main checkout (the only one with the dependencies). Node 24 for `.cjs`. Go 1.26 for the two Go modules.
- Repository root as working directory, unless stated in the docstring. Many scripts
  write into `_work/<campaign>/` by fixed path: **do not move campaigns nor rename folders**.
- Never run the folder in batch: there are searches of hours and scripts that overwrite evidence.
- Valid AES padding, BIP39 checksum and English score are not a solution. Only the hard oracle
of rule 1 of `AGENTS.md` counts: a privkey that generates `1GSMG…` or `17ucy…`, or a certified AES
  opening. Semantic plaintext (the `hard` of `G.try_password_all`) is a candidate.

## 1. Kit and oracles (do not move: imported by path)

| File | Role |
|---|---|
| `experiments/claude_endgame_2026_09_02/gsmg_common.py` | **active kit**: canonical data (`DBBI`, `FAED`, `BLOBS` SMALL/COSMIC/TAIL32, matrix, spiral, colored cells), EVP_BytesToKey, `aes_try`/`try_password_all` (records plaintext in hex, sweeps privkey, nested blob and EBCDIC signature), `semantic`, `nested_blob`, `ebcdic_sig`, `priv_hit`/`fast_priv_scan`, `checkerboard_decode/encode`, `bifid`, `z_method`. `python gsmg_common.py` = self-test (phase 2, 3.2.2, spiral, KDF). Imported by ~100 scripts by absolute path. |
| `oracles.py` | historical hard oracles (`aes_open`, `check_privkey`, `check_mnemonic`); reads `README.md` from the root. Imported by 82 scripts. |
| [`oraculo_duplo_2026_09_17/`](oraculo_duplo_2026_09_17/README.md) | isolated oracle for `1GSMG…` and `17ucy…`: raw32, hex64 and WIF; both P2PKH serializations; ASCII, cp273 and UTF-16. Collector with provenance, resumable scanner and independent controls. Does not modify the active kit; prize condition of the second address not confirmed. |
| `scorer.py` | quadgrams trained on the Telegram export. **Contaminated**: it learned the quadgrams of `dbbi` itself. Use `primos_2026_09_17/clean_scorer.py` for any text score. |
| `dsl.py`, `search.py` | DSL of operations and Bifid of the old harness; imported by 14/7 scripts. |
| `experiments/claude_endgame_2026_09_02/BRIEFING.md` | data, hints and closed families of the 02/09 rounds (historical reference; the current state is `ENDGAME.md`). |

## 2. Verifiers of the refutations (runnable)

| Script | Proof |
|---|---|
| `verify_community_claims_2026_09.py` | issues #108 (there is no typo in SMALL), #111 (`gros` not reproducible), #110/#99 |
| `final_chain.py`, `strong_oracle_35.py` | reproduction of the community chain (Chain1→4, 35 blocks) **for audit**; it is the refuted mirage, not a path |
| `ct_montage_attack.py`, `ct_montage_corpus_collect.py`, `ct_blockscan_oracle.py` | ciphertext × corpus of 1.27 M passwords montage; block oracle agnostic to IV/order/padding |
| `mitm16_dbbi_hex/` (Go) + `make_config.py` | the 16! bijections of `dbbi` (tokens `b`/`g`) as privkey hex, MITM on the curve; planted control |
| `gpu_aes16_dbbi_hex/` (OpenCL) | the 16! bijections as sha256-hex password of SMALL; validated (`validate_result.json`), **not executed** (132 h/variant); `launch.py` resumes from checkpoint |
| `premissas_2026_09_17/` | openssl cipher/mode, `-kfile`/1st line of file, spectrum alphabet, Unicode passwords, byte forensics, EBCDIC retroactive sweep |
| [`multiagente_2026_09_18/`](multiagente_2026_09_18/README.md) | audit of reverse cp273 and of the stream-mode filter; recovery of complete tails; BE/LE scanner with checkpoints; complement of the decoders, reinsertion of primes and cover geometry. Coverage and limits in the round's report. |
| `primos_2026_09_17/`, `prime_host_*.cjs`, `rabbit_reference_delta.cjs` | segmentation of `dbbi` by primes (the open lead): decoders on the residue, rule on `faed`, structural `matrixsumlist`, markers; `clean_scorer.py` |
| `prize_nonce_bsgs/` (Go), `prize_nonce_recurrence.cjs`, `prize_signature_inputs.cjs`, `gsmg_sig_recover.py` | ECC surface of the prize (small/related/recurring nonces; recovery via OP_RETURN) |
| `verify_*.cjs` (57) | independent check of the homonymous `.cjs` campaigns |

## 3. Closed campaigns (evidence; active premises)

Families over `dbbi`/`faed`, the matrix and the colors, all negative, each with a report:

| Prefix | Family |
|---|---|
| `checkerboard_*`, `joint_checkerboard_*`, `nihilist_*`, `ambiguous_*`, `vic_*`, `straddle_*` | straddling checkerboard / VIC / Nihilist |
| `decimal_*`, `zero_*`, `substituted_*`, `unbounded_*`, `utf8_*`, `joined_*`, `optional_*`, `ebcdic_*`, `brotli_*`, `compressed_*`, `radix127_*`, `source_prime_*`, `zero_free_*`, `ternary_*` | decimal/base readings with zeros, character codes, compression |
| `color_*`, `matrix_*`, `ring_*`, `diagonal_*`, `positional_*`, `count_prime_*`, `frequency_*`, `wavelength_*`, `symbolic_*`, `dbbi_gram*`, `dbbi_distance_*`, `dbbi_matrix_hash*`, `dbbi_columnar*`, `title_position_*`, `url_prime_*`, `zero_cells_*`, `blue_hex_*`, `prime_geometry_*`, `prime_product_*`, `prime_radix_*`, `prime_alphabet_*`, `prime_codepoints*`, `prime_joined_*` | matrix, colors, sums, primes and bases |
| `rsa_*`, `integer_power_*`, `xor_period_*`, `feedback_*`, `morse_*`, `binary_partition_*` | RSA per character, powers, XOR, seeds, Morbit/Pollux, binary labels |
| `lf_*`, `cosmic_book_attack.py`, `miroir_*` | books (*Looking Forward*, *Cosmic Duality*, the p.39 poem) |
| `tg2026_*`, `live_site_2026_attack.py`, `first_hint_*`, `answer_phrase_sweep.py`, `roadmap_sweep.py`, `salphaseion_passphrase_sweep.py`, `new_hints_attack.py` | passwords from tokens, roadmap, site, Telegram |
| `dbbi_hash_*`, `dbbi_repeat_attack.py`, `xor_key_attack.py`, `bip39_passphrase_attack.py`, `exact_plaintext_tail32_attack.py`, `tail32_*` | dbbi as hash, XOR key, BIP39, TAIL32 |
| `experiments/claude_endgame_2026_09_02/*.py` (except the kit) | rounds 1–3 of 02/09: exhaustive 3×3 Bifid, keystreams, permutations, bit selection, running keys, KDFs, brainwallet, PNG stego, Telegram mining |

## 4. Tools of the refuted chain (invalid premise; kept as evidence)

Scripts that import `final_chain`/`strong_oracle_35` or assume `BTCSEED`/`BIF_REST`/`half`/
`better_half` as real: `a1_integrity_checks.py`, `a3_rereads_attack.py`, `a4_controls.py`,
`anomaly_dbbi_attack.py`, `architect_*`, `blue_net_attack.py`, `btcseed_*`, `bifrest_*`,
`chain4pw_frontier.py`, `composition_attack.py`, `direct_combine.py`, `duality_attack.py`,
`eps35_attack.py`, `first_hint_frontier.py`, `intertwine_attack*.py`, `inv1_*`, `inv2_*`,
`inv3_*`, `mask_provenance.py`, `mirror_attack.py`, `neighbors_attack.py`, `new_hypotheses*.py`,
`pop_culture_attack.py`, `seed_*`, `send_blue_sethex_attack.py`, `skeptic_*`, `strong_recheck.py`,
`third_grammar_attack.py`, `matrixsum_attack.py`, `alphabet_group_attack.py`,
`faed_matrix_sum_attack.py`, `color_prime_faed_shift.py`, `colored_prime_dbbi_attack.py`,
`vic_anchor_scan.py`, `prime_attack.py`, `checkerboard.py`. Several import each other by name, which is why
they stay where they are. **Do not use as a base for new hypotheses**; the `skeptic_*` and `a4_controls`
controls are what shows that the chain does not anchor.

The llama3/GPU autonomous harness (`launch.py`, `runner.py`, `gpu_search.py`, `gpu_checkerboard.py`,
`gpu_trifid.py`, `interpret.py`, `selftest.py`, `vector_graph.py`) was removed on 17/09/2026:
it assumed `BTCSEED` as an anchor and depended on torch/Ollama. It is in the git history (`d90f901`).

## 5. How to register a new campaign

1. Hypothesis in prose, finite and falsifiable; check table §4 of `ENDGAME.md`.
2. Script here (subfolder per campaign when there is more than one file), using the kit.
3. Positive control, matched null (≥ 100 shuffles), plaintexts with padding in hex.
4. `_work/<name>_<date>/REPORT.md` with exact coverage and limits; row in
   `docs/RESEARCH-INDEX.md`; entry in `ENDGAME.md` only if it changes the map.
