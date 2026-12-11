# Index of the experiments

Reports in `_work/<experiment>/REPORT.md`; updated on 18/09/2026.
**The final password was not validated.** Each report defines the exact coverage of its negative;
being listed here does not mean the whole family is excluded. The consolidation of what each
family excluded is in [`ENDGAME.md`](../ENDGAME.md), section 4; the working rules in
[`AGENTS.md`](../AGENTS.md); the chronological history in
[`docs/historico/`](historico/ENDGAME_chronological_2026.md); the running of the scripts in
[`solver/README.md`](../solver/README.md). Raw data may be local: the `.gitignore`
keeps in git only the reports and the final runs.

## Open lead

- [Segmentation of `dbbi` by the `b`/`be` markers in the primes (`yellowblueprimes`): reproduction, residue, campaign and limits](../_work/frontier_2026-09-17/REPORT.md) - scripts in [`solver/primos_2026_09_17/`](../solver/primos_2026_09_17/README.md).
- [Export of 17/09: prime markers, annotated matrix and differences from the rabbit](../_work/prime_host_delta_2026-09-17/REPORT.md).
- [L84/16+7 adopted as a premise: tested consequences](../_work/prime_host_l84_2026-09-17/REPORT.md).

## Public claims, audits and sources

- [Odd hex: leading zero × CyberChef's From Hex, and `faed` as 95 colors — 18/09/2026](../_work/hex_paridade_2026-09-18/REPORT.md). Real bug: the kit (`G.z_method`) and ~40 scripts complete odd hex with a leading zero; CyberChef reads pairs from the start. Narrow reach: printable text always yields even hex, and there the two coincide. CyberChef reading (3,296 passwords, 19,776 AES), `faed` as 95 RGB colors (109,440 passwords, 656,640 AES) and raw32 without a padding filter over the outputs (629 M windows): 0. Script: `solver/lacunas_2026_09_18/hex_paridade.py`.
- [The residue as a direct scalar in bases 2–19 — 18/09/2026](../_work/residuo_escalar_2026-09-18/REPORT.md). MITM by positional weights (`k = Σ d[c]·W[c] mod n`, identity checked 5000/5000): 72 configurations, 3.15 billion configuration/assignment pairs, 0 matches. Only valid for `1GSMG` — `17ucy` never spent, so it has no known pubkey.
- [The L83 × L84 discriminant was in the Architect's line — 18/09/2026](../_work/l83_cosmic_2026-09-18/DISCRIMINANT.md). "Reinserting the prime basics… twenty-three ciphers, sixteen encryptions and or seven intertwined passwords": L84 gives 23 = 16 `b` + 7 `be`; L83 gives 15 + 8. It provides the **justification** that `prime_host_l84` declared missing when fixing L84 — but the note was corrected twice: L84 was already the premise in use, and **the numbers 23/16/7 come from the *Matrix Reloaded* script** ("23 individuals — 16 female, 7 male"), not a choice by the creator. The argument survives as conditional and weak; no result changes.
- [The residue as selection: jumps over `faed` — 18/09/2026](../_work/residuo_saltos_2026-09-18/REPORT.md). First concrete instance of the hypothesis "the residue is not language". Self-bound: the sum of the jumps (341/336) fits in `faed`'s 570, limiting the offset to 230/235. 3,712 exhaustive selections: best score −6.516 (English −3.679), 0 keys, 0 candidates in 44,544 AES.
- [The residue *as* the list of 28 sums, and PR #6's isolated hits — 18/09/2026](../_work/residuo_como_somas_2026-09-18/REPORT.md). Reverses the role of the `matrixsumlist` label and closes the gap that `symbolic_color_sums_2026-09-16` left explicit; weight bounds derived from the data (blue in 22/28 sums, yellow in 15/28): 0 in 524,288 + 1,564,864 combinations. Also: 144 paths of PR #6 = 136 distinct scalars, no isolated hit, and the intermediates tested as AES password (8,976 decryptions) and as key (8.3 M windows).
- [A1 and A2 — 18/09/2026: raw32 without unpad of the 1.27 M corpus against SMALL/TAIL32 (498.7 M windows) and the family-4 codecs over the contents recovered by `splitlines`](../_work/lacunas_2026-09-18/REPORT_A1_A2.md) - scripts in `solver/lacunas_2026_09_18/`. Both 0; padding z −0.87. They close the last two cheap open items of §3.14; only the stream modes remain.
- [The creator's personal-informal register as a password class — 18/09/2026: the 41 items of 12/07 and 16/07 that family 6 did not inventory](../_work/vocabulario_2026-07/REPORT.md) - script in `solver/lacunas_2026_09_18/vocabulario_2026_07.py`. 19,913 candidates, 358 k AES, 19,913 brainwallets: 0, z +1.16; matched null z +0.57. Disjunction with family 6 guaranteed by construction.
- [Rereading "half and better half" — 18/09/2026: SalPhaseIon as a key pair (1GSMG + 17ucy), not a blob password; pair test (560 structural operations) negative](../_work/half_betterhalf_2026-09-18/REPORT.md) - script in `solver/lacunas_2026_09_18/par_half_betterhalf.py`. Reframe of the target and of the oracle; discusses the hypothesis that the final step is non-computational.
- [Gaps of 18/09/2026: EBCDIC by decimal codes in the authentic direction, recollection of §3.11 without `splitlines()`, N−k negation and layers C/D of the orphan corpus](../_work/lacunas_2026-09-18/REPORT.md) - scripts in `solver/lacunas_2026_09_18/`. Zero keys in ~997 M curve multiplications against the two targets; none of the 58.2 M EBCDIC paths exceeds 52% letters and space.
- [Swarm of 18/09/2026: cp273/UTF-16 gap of §3.11 closed, decimal EBCDIC in the authentic direction, `faed` selections as password, list + statement, CBC without padding, `17ucy` in the historical scalars and orphan plaintexts from `%TEMP%`](../_work/enxame_2026-09-18/REPORT.md) - scripts in `solver/enxame_2026_09_18/`. Results: 6.58 M AES decisions, ~168 M privkey tests against the two targets, zero candidates. The 17 hypotheses and the gate are in [`ideacao/FINDINGS.md`](../_work/enxame_2026-09-18/ideacao/FINDINGS.md).
- [Multi-agent round — 18/09/2026: reverse cp273, tail recovery, BE/LE sweep completed, decoders, reinserted primes and cover geometry](../_work/multiagente_2026-09-18/REPORT.md). 225,854 plaintexts recovered; 506,358,474 raw32 BE/LE windows against two targets, zero hits; controls and final audit in the report.
- [Round "taught operator": `matrixsumlist` as an RAB operator, the Architect's last words, seven intertwined passwords, codecs, duality and personal reference; two-address oracle (`1GSMG…` and `17ucy…`) and retroactive re-sweep — 17/09/2026](../_work/operador_ensinado_2026-09-17/REPORT.md) - scripts in `solver/operador_ensinado_2026_09_17/`.
- [Query of the 3,370 addresses of textual candidates: zero balance; 12 with history — 17/09/2026](../_work/oraculo_duplo_2026-09-17/saldos_candidatos/REPORT.md). Additional check of 18 addresses on a second provider.
- [Two-address oracle, independent review: 592,339 unique contents, 58,357,232 raw32 windows, zero hits — 17/09/2026](../_work/oraculo_duplo_2026-09-17/REPORT.md). Finite snapshot of the saved bytes; prize condition of the second target not confirmed.
- [`lastwordsbeforearchichoice`: verified boundaries](../_work/recipe_audit_2026-09-11/FRONTEIRA_TEXTUAL.md).
- [Public recheck — 16/09/2026](../_work/public_recheck_2026-09-16/REPORT.md).
- [DBBI/FAED: common map, prime bases and origin of ASCII 127](../_work/shared_numeric_2026-09-11/REPORT.md).
- [Plan execution: X's dependencies and three consequences](../_work/recipe_audit_2026-09-11/REPORT.md).
- [Community frontier refuted (#108/#111), CT × corpus assembly and extended oracle — 17/09/2026](../_work/frontier_2026-09-17/REPORT.md).
- [Full reading and reconciliation of ENDGAME](../_work/endgame_review_2026-09-11/LEITURA_ENDGAME.md).
- [Operations of X's recipe and their sources](../_work/recipe_audit_2026-09-11/OPERATIONS_AND_SOURCES.md).

## Classical ciphers and language

- [Checkerboard with ambiguous zeros and audit of the English model](../_work/ambiguous_checkerboard_2026-09-15/REPORT.md).
- [Checkerboard: exact masks and words — round completed](../_work/checkerboard_exact_mask_2026-09-16/REPORT.md).
- [FAED: unknown alphabet and zeros in the checkerboard](../_work/joint_checkerboard_2026-09-16/REPORT.md).
- [Morbit and Pollux directly over a-i](../_work/morse_2026-09-15/REPORT.md).
- [Nihilist: coordinate sums and limit of the repeated key](../_work/nihilist_2026-09-16/REPORT.md).
- [Binary labels 0/1/removal and Bacon](../_work/binary_partition_2026-09-15/REPORT.md).
- [b/g tokens of FAED in 11×41 and 41×11 grids](../_work/checkerboard_token_routes_2026-09-16/REPORT.md).

## Digits, zeros and encodings

- [Unknown alphabet and decimal ASCII codes — 16/09/2026](../_work/substituted_codepoints_2026-09-16/REPORT.md).
- [Compression signatures with unknown digits](../_work/substituted_format_headers_2026-09-16/REPORT.md).
- [Prime bases with concatenated words (partial search)](../_work/prime_joined_words_2026-09-16/REPORT.md).
- [Brotli and Zstandard headers in the decimal conversion](../_work/brotli_decimal_2026-09-16/REPORT.md).
- [Zero-free encodings, without a community word choice — 17/09/2026](../_work/zero_free_numerals_2026-09-17/REPORT.md).
- [Decimal codes without a zeroable-letter limit — 16/09/2026](../_work/unbounded_zero_codepoints_2026-09-16/REPORT.md).
- [DBBI as a secp256k1 scalar with hidden zeros](../_work/dbbi_curve_zero_2026-09-16/REPORT.md).
- [DBBI and FAED as a single number](../_work/joined_fields_2026-09-16/REPORT.md).
- [DBBI in the zero cells, primes of the colors and lists of sums](../_work/zero_cells_prime_sums_2026-09-16/REPORT.md).
- [DBBI/FAED as compressed data — 11/09/2026](../_work/compressed_payload_2026-09-11/REPORT.md).
- [FAED/base 127: search completed](../_work/radix127_completion_2026-09-16/REPORT.md).
- [zlib streams after decimal substitution](../_work/substituted_zlib_2026-09-16/REPORT.md).
- [Decimal integer with any zeroable occurrence](../_work/unbounded_zero_integer_2026-09-16/REPORT.md).
- [Zeroable decimal integer with word restrictions](../_work/unbounded_integer_words_2026-09-16/REPORT.md).
- [Decimal reading with zeros and UTF‑8 — 16/09/2026](../_work/utf8_decimal_2026-09-16/REPORT.md).
- [Decimal reading in EBCDIC 1141 — 16/09/2026](../_work/ebcdic_decimal_2026-09-16/REPORT.md).
- [Lists as seeds and as column order](../_work/feedback_decimal_2026-09-15/REPORT.md).
- [Optional removal of symbols and zeros in the decimal conversion](../_work/optional_null_decimal_2026-09-16/REPORT.md).
- [RSA per character with the unknown digits](../_work/rsa_substituted_digits_2026-09-16/REPORT.md).
- [SalPhaseIon: lists, decimal keys and nine-symbol alphabets](../_work/decimal_keystream_2026-09-15/REPORT.md).
- [Sums of the seven rings of the matrix — 2026-09-16](../_work/ring_sum_decimal_2026-09-16/REPORT.md).
- [Unknown decimal substitution and segmentation](../_work/substituted_decimal_2026-09-15/REPORT.md).
- [Zeroing of any symbol — 15/09/2026](../_work/zero_symbol_2026-09-15/REPORT.md).

## Matrix, colors and geometry

- [Modular blocks: key formats and authentication of samples](../_work/rsa_color_candidates_2026-09-16/REPORT.md).
- [Capitalization of the titles — 2026-09-16](../_work/title_position_masks_2026-09-16/REPORT.md).
- [Keys of the colors with decimal carry](../_work/color_carry_2026-09-16/REPORT.md).
- [Counts of the colors as prime indices — 16/09/2026](../_work/count_prime_matrix_2026-09-16/REPORT.md).
- [Continuation of X's recipe — 11/09/2026](../_work/blue_hex_2026-09-11/REPORT.md).
- [DBBI as inner products of the rows or columns](../_work/dbbi_gram_2026-09-16/REPORT.md).
- [DBBI as SHA256 of the matrix sums](../_work/dbbi_matrix_hash_2026-09-16/REPORT.md).
- [DBBI as a distance table: parity contradiction](../_work/dbbi_distance_parity_2026-09-16/REPORT.md).
- [Exclusion of the 14 decimal sums, without choosing the primes or the order](../_work/symbolic_color_sums_2026-09-16/REPORT.md).
- [Prime factors of the colors as weights of the matrix — 16/09/2026](../_work/color_factor_sums_2026-09-16/REPORT.md).
- [Prime integer frequencies as weights of the colors](../_work/frequency_primes_2026-09-16/REPORT.md).
- [Lists of sums of the DBBI and FAED fields](../_work/matrix_sum_words_2026-09-16/REPORT.md).
- [Matrix as exponents of a product of primes](../_work/prime_product_matrix_2026-09-16/REPORT.md).
- [Unforeseen clue, colors and primes — 11/09/2026](../_work/matrix_hint_2026-09-11/REPORT.md).
- [Primes of the colors and RSA per character](../_work/rsa_color_blocks_2026-09-16/REPORT.md).
- [Primes of the colors: modular blocks with several bytes](../_work/rsa_color_multibyte_2026-09-16/REPORT.md).
- [Primes in the conventional blue and yellow ranges](../_work/wavelength_primes_2026-09-16/REPORT.md).
- [SalPhaseIon: execution of the investigation of colors, primes and sums](../_work/prime_geometry_2026-09-11/REPORT.md).
- [Sums of the colors as a decimal key: all integer weights](../_work/color_residue_2026-09-16/REPORT.md).
- [Diagonal sums: arithmetic inversion with an unknown alphabet](../_work/diagonal_sum_inverse_2026-09-17/REPORT.md).

## Primes, bases and RSA

- [Prime bases as alphabets — 2026-09-16](../_work/prime_alphabet_words_2026-09-16/REPORT.md).
- [Prime bases on the input and output bounds in base 127](../_work/source_prime_radix_2026-09-16/REPORT.md).
- [Conclusion of the sixty inconclusive RSA cases — 16/09/2026](../_work/rsa_pending_dfa_2026-09-16/REPORT.md).
- [FAED as a list of numbers in prime bases: prefixes](../_work/positional_prime_prefix_2026-09-16/REPORT.md).
- [Rows of the matrix interpreted in prime bases](../_work/positional_prime_bases_2026-09-16/REPORT.md).
- [Positional list in prime bases: any order of the rows](../_work/positional_prime_order_2026-09-16/REPORT.md).
- [Integer powers before the conversion into bytes](../_work/integer_power_2026-09-15/REPORT.md).
- [Primes as character codes — 16/09/2026](../_work/prime_codepoints_2026-09-16/REPORT.md).
- [Language prioritization in the five partial models — 2026-09-16](../_work/prime_radix_beam_2026-09-16/REPORT.md).
- [Prime ASCII values of the URL and reinsertion into the matrix](../_work/url_prime_reinsertion_2026-09-16/REPORT.md).

## Operations, streams and transpositions

- [DBBI as a transposition key of FAED](../_work/dbbi_columnar_2026-09-16/REPORT.md).
- [XOR repeated after the decimal conversion](../_work/xor_period_2026-09-15/REPORT.md).

## Media and signatures

- [Signatures of the prize: small, related or recurring nonces — 17/09/2026](../_work/prize_nonce_2026-09-17/REPORT.md).
- [Decentraland audio container — 2026-09-16](../_work/mp3_container_2026-09-16/REPORT.md).
- [Correction of the historical signature-recovery test](../_work/signature_audit_2026-09-16/REPORT.md).
