# Ideation and gate — enxame_2026-09-18

Seven independent lenses proposed hypotheses: six from Claude (phase grammar, literal script, online tools, duality and colors, implementation audit, creator statements) and the Codex Astra, via `tools/codex_pair.py`, read-only. Each Claude hypothesis went through an adversarial verifier of coverage, prior, and cost. To proceed to testing, the gate required non-full coverage, prior ≥ 3 (rule 4), and cost ≤ 2 h of CPU. The Codex hypotheses went to test with the obligation to first reproduce the claimed gap; all four reproduced.

## Hypotheses of the Claude lenses: all discarded at the gate

| id | Hypothesis | Prior coverage | Prior | Reason for discard |
|---|---|---|---|---|
| `gramatica-hashthetext-2o-endereco` | HASHTHETEXT redone on the second address of the prize (17ucy) | partial | 2 | `17ucy` only appears as the destination of the halvings from 2020 on, after the blobs were published. The anchor is anachronistic. |
| `gramatica-cadeia-hex-fases` | Chain of the password hexes of the phases concatenated and re-hashed | partial | 2 | "Our first hint" is in the singular, and no phase reused earlier passwords. |
| `gramatica-primeiro-igual-ultimo` | 'first hint' (phase 2 answer) paired with 'last command' (pass of 3.2) | partial | 1 | The concatenation of the pair had already been tested (`firstlast_grammar.py`, 48/48 candidates). Only the XOR remains, with no anchor from the creator. |
| `roteiro-blocos-primos` | yellowblueprimes applied to the CBC blocks of the three blobs (prime-index blocks are filler or are the content), with an oracle that does not depend on the published padding | partial | 2 | The core was already covered in SMALL/TAIL32 by `ct_montage_attack.py` and by the blockscan. |
| `roteiro-partes-fase3` | Phase 3 grammar ('parts → sha-256 → password to enter') over the answers of steps 1–3 of the script: Cartesian product never executed | partial | 2 | In phase 3, each part was the unique answer to a riddle. Here each part is a fan of interpretations that already gave a negative on its own (3.3 M passwords). |
| `ferramentas-01` | VIC from dcode with alphabets from the authenticated grammar of 3.2.2 (repeated letter → '.') taken from the page headers and labels, over the §6 residue | none | 2 | The escape-digit frequency of the residue (≤ 21 of 61) is incompatible with VIC of English text (average of 26.8 to 33.5). |
| `ferramentas-02` | VIC from dcode in the 'With a numeric key' mode (mod 10 sum) with the matrix sum lists as key, followed by the checkerboard, over the §6 residue | none | 2 | The components had already been tested separately, and the set would cost ~60 M AES decisions at low prior. |
| `dualidade-17ucy-primeira-peca` | Second door = half of the prize: re-check against 17ucy the direct scalars of the color, matrix, and duality families that were only compared with 1GSMG | partial | 1 | "Half and better half" is from 2019, before `17ucy`. The cheap slice was run as oracle hygiene (front `retro_17ucy`). |
| `dualidade-cosmic-83-sem-padding` | COSMIC (83 blocks = L83) with a per-block oracle, without requiring PKCS7, over the already-tested passwords | partial | 1 | It would require `-nopad` with a plaintext of exactly 1,328 B. It was run as the declared gap of §3.13 (front `cbc_sem_padding`, part B). |
| `auditoria-01` | Orphan corpus in %TEMP%: plaintexts of 17/09 never swept against 17ucy nor in the cp273/UTF-16 views | partial | 2 | The gap is real, but smaller than the hypothesis said. It was run as a reproduced gap (front `orfaos_temp`). |
| `auditoria-02` | G.semantic and G.nested_blob blind to UTF-16 and to multibyte UTF-8: fix the oracle and do the retroactive triage | partial | 1 | The three authentic plaintexts use 1 byte per character, with CRLF and no BOM, which contradicts UTF-16 and multibyte UTF-8. |
| `falas-1` | Case/space grammar '(aBa, connected enf / not enf)' applied to the SalPhaseIon password | partial | 1 | "(aBa, connected not enf)" preserved space within one answer, never between parts. SalPhaseIon has no annotation of that kind. |
| `falas-2` | 'Close friends' as a reference to the project's PUBLIC LORE revealed in the farewell (rule 6) | partial | 2 | The main handles and names were already in the F6 inventory, and the rest has no pointer on the page. The F6 × `17ucy` gap was run on the front `retro_17ucy`. |

The full verdict of each verifier (evidence with path:line, uncovered part, and test plan) stays in the local workflow result, outside git.

## Hypotheses of the Codex Astra: tested

| id | Hypothesis | Codex prior | Front | Result |
|---|---|---|---|---|
| I1 | Fix the EBCDIC direction before the pruning of the decimal search | 4 | `ebcdic_decimal_inverso` | gap reproduced; negative |
| I2 | Apply SHA256 as password to the materials that only reached the key oracle | 3 | `faed_selecao_sha256` | gap reproduced; negative |
| I3 | Numeric list followed by the real words preceding choice | 3 | `lista_mais_fala` | gap reproduced; negative |
| I4 | SMALL without padding: binary key invisible to the earlier filters | 3 | `cbc_sem_padding (part A)` | gap reproduced; negative |

Codex session: thread `01a0b367-f3a1-7612-9d13-815490b22e53`, 1,292.7 s, HEAD `5f12b71`. Prompt and response in `_work/codex_pair/20260918T072528Z_9808a238/`, local.

## Appendix: observations verified by lens

Facts that each lens checked while reading the repository. The draft paths point to the session's local scratchpad.

### gramatica

PASSWORD GRAMMAR TABLE (extracted verbatim from README.md, phase by phase). In all phases the -pass argument is LOWERCASE SHA256 HEX (64 chars); openssl enc -aes-256-cbc -d -a -pass pass:<hex>.

- Phase 0 (endgame URL): source = banner "GSMG.IO 5 BTC PUZZLE CHALLENGE" + address 1GSMG...; author's "picky" rule = keep only [A-Za-z0-9], CASE PRESERVED -> GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe; op = SHA256 -> lowercase hex = 89727c... (it is the path, does not open AES). This is "HASHTHETEXT".
- Phase 1: 14x14 matrix (black/blue=1, yellow/white=0), counterclockwise spiral from (0,0), groups of 8 bits -> ASCII -> gsmg.io/theseedisplanted. Decoding only.
- Phase 2: password = ONE identified word from a Merovingian quote ("causality"), lowercase as is; SHA256("causality") hex -> -pass. Minimal grammar: 1 keyword -> sha256.
- Phase 3: 7 PARTS concatenated WITHOUT separator, each in its NATIVE CASE: causality+Safenet+Luna+HSM+11110+0x736B...(hex string LITERAL, with "0x")+B5KR/1r5B/2R5/...b - - 0 1 (chess FEN, WITH spaces and slashes). Instruction tokens: /(aBa, connected enf) = preserves case, joins; /(aBa, connected not enf) = preserves case, KEEPS whitespace (that is why the FEN enters with spaces). SHA256(concat) hex -> -pass. Key fact: the sha256 input CONTAINS spaces/slashes/"0x".
- Phase 3.2: 3 riddle answers, LOWERCASE, no spaces, with an embedded instruction word: jacquefresco + giveit + justonesecond + heisenbergsuncertaintyprinciple. Instruction /(aa, connected enf) = lowercase, joins; "giveit" is PREPENDED to answer 2 by explicit order of the plaintext ("just add giveit in front of the answer"). SHA256 hex -> -pass. Keeps the possessive 's' (heisenberg+s).
- Phase 3.2.1: Beaufort (key THEMATRIXHASYOU, hint "beautiful"->beaufort) over the ╬╚ block; EBCDIC 1141/cp273 ("one for one, four for one"->1141). Decoding.
- Phase 3.2.2: VIC/straddling checkerboard, alphabet FUBCDORA.LETHINGKYMVPS.JQZXW (from "fubcd-king & oracle-queen, thingky mvps"), digits 1,4. Decoding.

SalPhaseIon PAGE, tokens decoded in READING ORDER: matrixsumlist (binary abba a=0/b=1, between dbbi and faed) ; [SMALL: between its 2 base64 halves there is the abba binary "enter"] ; lastwordsbeforearchichoice + thispassword (two z-segments, method a=1..i=9,o=0 -> decimal -> hex -> ASCII) ; shabef = sha256 (mixed a1z26: "sha" + b=2,e=5,f=6) ; "our first hint is your last command" (English, letter by letter with spaces) ; [SMALL blob] ; "shabef ans too" = "sha256 answer too". COSMIC = separate textarea. TAIL32 = blob at the end of the 3.2 plaintext. The page has TWO taught numberings: a1z26 (shabef) and a1i9,o0 (z-segments).

DEFINITION OF "hint" and "command" in the earlier phases: "hint" = clue that reveals keyword(s) (poem, image, quote); the HASHTHETEXT operation (phase 0) is literally "the first hint" (hash the text). "command" = the openssl line the solver runs (the -pass is the argument). Hence "our first hint is your last command" = "redo the operation of the first hint (HASHTHETEXT/sha256 of the text) to obtain the -pass of the last command".

GAPS VERIFIED BY ME (grep in solver/, _work/**/REPORT.md, docs/historico/):
1) The SECOND address of the prize, 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa (holds ~3.75 BTC = 3/4 of the prize; it only entered the project on 2026-09-17), was NEVER used as a password/text STRING: it appears only as a privkey h160 target (grep "17ucy" in password context = empty). hashthetext.py uses only ADDR=1GSMG (lines 61-63). ENDGAME §4-C "second door = sha256(title+17ucy)" refers to 10 URL PROBES (all 404) + the 217 passwords of first_hint_literal, which uses H1 (the 2019 hash), NOT 17ucy. Therefore sha256(banner-picky + 17ucy) as PASSWORD of SMALL/COSMIC/TAIL32 is a real gap.
2) The concatenation of the password hexes of the phases THEMSELVES (PH2 eb3efb..., PH3 1a57c5..., PH32 250f37..., PH0 89727c...) followed by sha256 was NEVER assembled: f4_passwords.py tests each hash INDIVIDUALLY; intertwine_attack.py only does XOR of the sha256s and interleave of STRINGS.

WHAT IS ALREADY COVERED (do not reopen): concatenation in any order/sep of the page tokens incl. join with space (hashthetext.py SEPS=["","," ","\n"] over permutations and the full-concat of 7/8 tokens); the 103-char string in page order with shabef (telegram_miner.py #65298); concat of the full roadmap (salphaseion_passphrase_sweep.py); round-robin INTERLEAVING of the 7 phase-passwords AND of the 7 parts of phase 3 (familia3_entrelacamento.py, set S_p3_partes); "our first hint" literal as the 2019 hash and as a command line (first_hint_literal.py); HASHTHETEXT of the visible text/blobs/shell forms (hashthetext.py, ans_too_ct_text.py). All = 0.

STRUCTURAL CAVEAT (lowers the prior of EVERY password-concatenation hypothesis): the SalPhaseIon page does NOT have the /(aXa, connected [not] enf) notation that governs the "compose text + sha256" grammar of phases 2/3/3.2; and the Architect's plaintext (3.2) scripts the endgame via "return to source codes / reinserting the prime basics / select from over 23 ciphers, 16 encryptions, 7 intertwined passwords / brute forcing" (ENDGAME §6). This indicates that the final step is NOT "concatenate answers and sha256" — it is the primes lead over dbbi. That is why the password space is already nearly exhausted. The hypotheses below are the FINITE slices that remain; the strongest uses genuinely new data (the 2nd address).

### roteiro

1) SATURATION OF THE LITERAL READING. I checked with Grep/Read that almost every literal reading of the page has already been executed. Page labels and texts, as password or as sha256, with shell suffixes (\n, \r\n, \r, space, BOM, UTF-16): hashthetext.py, ans_too_ct_text.py, fresh_designer.py, first_hint_sweep/frontier.py, and first_hint_literal.py. Permutations of 1 to 3 tokens with separators "", " ", and "\n": hashthetext.py. Raw z-segments and the SMALL halves: same, plus family 5. "our first hint" as the phase 0 hash or as the hash published in 2019: 7.34 M AES. Last words of the Architect: 70,340 passwords. RAB. Reinsertion of the primes with two clauses: 1,080 passwords. Binary labels 0/1/removal: 3^9 maps. Zeros in the z method: certificates. I found no literal label → password reading still open at a reasonable prior.

2) QUICK NEGATIVE CHECKS (done by me, no campaign). Scripts in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\ideacao_roteiro\:
 (a) livro.py: row/column sums of the matrix as word indices, counted from the end and from the start, before the 6 occurrences of "choice" in the movie scene (MISC.txt + TRANSCRIPT_ARQUITETO.txt). Unreadable output in all combinations. The values 3–10 only reach the last 10 words and repeat.
 (b) salto.py: residue L84/L83, direct and reverse, as cumulative jumps over letters and words, in both senses, starting from each "choice". Best clean score −6.28; the null of 200 shufflings gives p95 −5.90. No signal.
 (c) vazia.py: Enter-key passwords ("", "\n", "\r\n", "\r", " ", and the sha256hex of each) on the 3 blobs × 2 KDF: 0 paddings.
 (d) intermed.py: intermediate forms of the z segments (decimal, hex, HEX, 0x-hex, concatenations; raw, sha256hex, and SHA256HEX): 34 passwords, 204 AES, 2 paddings (noise, printable 0.38).
 (e) by84.py: dbbi read in the "shabef" convention (a1z26 with digits as letters; b=2=B and be=25=Y at the primes, L83/L84, letters/digits/spaced): 21 passwords, 126 AES, 0 paddings. The reading be=25=Y, b=2=B explains "yellowblueprimes" by the page's own convention; the community already noted it (#49745).
 (f) lagic.py: lag coincidence in faed, lags 1–285, against 400 shufflings. At lags 7, 13, 14, 15, 23, 38, 60, 61, 83, 84, 91, 101, 104, 196, and 285, |z| ≤ 1.7. The largest z was 3.8 at lag 253, within the look-elsewhere of 285 lags. This extends residue_autocorr_*.py, which only covered lags 1–60 (range(1,61)). There is no periodic key of period 61, 91, etc. over biased encoding.
 Phase 2 opens through the kit (gsmg_common OK) and the planted control of blocos_primos.py passed.

3) ORACLE BLIND SPOTS (basis of H1).
 (a) G.aes_try requires valid PKCS7 on the last published block. multicipher_attack.py uses the "last-block oracle" for the CBC modes. The whole decryption history is blind to structures in which the last published block is not the real last block.
 (b) ct_blockscan_oracle.py covers only SMALL/TAIL32 and only with the corpus. Its "clean" requires printable bytes, so it is blind to binary plaintext (raw 32 B key) and to the full padding block 0x10×16.
 (c) COSMIC never went through a block oracle.

4) STRUCTURAL FACTS.
 - COSMIC has 1328/16 = 83 blocks. Removing the prime-index ones 1-based (23 blocks) leaves 60 = |residue L83|; 0-based (22 blocks) leaves 61 = |residue L84|. It may be coincidence: look-elsewhere of about 10%.
 - SMALL and TAIL32 have 5 blocks each. 0-based, removing blocks {2,3} leaves 48 B = 32 B + full padding block. 1-based, removing {2,3,5} leaves exactly 32 B.
 - In SMALL, "enter" sits exactly before block 2 (0-based), because line 1 = header + blocks 0 and 1. This holds for any 80 B blob broken into 64 characters, so it is not evidence by itself.

5) SUSPECT PREMISE. solver/architect_sum_attack.py, paired_extractions(), uses the README line breaks before SELECT, which the 2026-09-11 verification declared editorial (README, note of phase 3.2.1). The arms that use the row/column sums of the matrix ran over non-authentic material. extractions() uses only the faed sums (140…188), not the matrix ones. Check 2(a) covers the gap by legibility.

6) READING OF TAIL32. The VIC output 3.2.2 ("IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE"), together with "Raising the stakes without extra chances of winning" and the creator's "No" (2023-06-10), admits the reading that TAIL32 holds personal keys and is not the prize path. It is interpretation, not fact.

7) HONEST PRIORITY. Neither of the two hypotheses reaches prior 3/5. H1 closes a real blind spot of the whole AES history at a cost of minutes. H2 is a Cartesian extension of low prior and is only worth it if there is slack.

### ferramentas

Everything below was checked on 18/09/2026, read-only on the repository. The drafts are in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\ideacao_ferramentas\ (morbit_count.py, morbit_ctl.py, quick_residuo.py, grammar_cb.py). No AES campaign was executed.

1) INVENTORY OF TOOLS WITH a–i OR 1–9 ALPHABET × COVERAGE.
- Multitap/T9: tested only on dbbi/faed/halves/paired (solver/experiments/claude_endgame_2026_09_02/polybius_pairs.py). On the §6 residue I ran multitap with and without separator: meaningless output (GWMTEPWT.KWTQJPJ…). With T9, a=1 as space would give words of 9, 18, and 30 letters, which is unfeasible.
- Morbit (9!) and Pollux (3^9): tested only on the integer fields (solver/morse_endgame.cjs). I ran both on the residue, in R84, R83, and the reversed versions: 0 valid Morse decodings under all keys. The ACA control passed, "ONCE UPON A TIME" (morbit_ctl.py). On the random null it gave 0/10,000, so the filter is strong and the family is ruled out on the residue.
- Polybius/Bifid 3×3 and Trifid: exhaustive on dbbi/faed; on the residue, 216 and 2,904 configurations (resid_decoders.py).
- A1Z26: on the residue only in fixed groups k=2/3. The variable-length list reading (the "1812") is ruled out by composition: the residue has only three 1s and two 2s in 61 digits, and English in concatenated A1Z26 requires about 25–40% of 1/2. The same holds for faed.
- Pythagorean numerology (letter mod 9, output 1–9 without zero): ruled out by the unigram. On the residue there are a=3 and b=2, against ~9 and ~7 expected, and g=10 against ~3.6. In faed g is 18.8% against 5.9% expected.
- QWERTY coordinates (row 1–3, column 1–9) and phone keypad (key, position): they violate the positional constraint already in the first pairs of dbbi, faed, and the residue.
- Tap code: requires 1–5, so it does not apply.
- Barcodes and checksums: EAN-13 on the 7 rows 7×13 of dbbi gave 0/7 and 0/7; ISBN-10 gave 2/9; Luhn on the 15-rows of faed gave 5/38 and 2/38 (a=1 and a=0); at 38 it gave 1/15. All at chance level.
- Binary labels 0/1/remove (3^9) on the residue, at 7 and 8 bits: no text (before, it had only been tested on dbbi/faed).
- Go 9×9 in SGF (coordinates a–i): 30 pairs of R83 form no glyph and have 4 repeated points (cc, ff, gg, gi), which is illegal as a capture-free game. Shogi uses ranks a–i with digits and xiangqi (ICCS) uses a–i plus 0–9: neither applies to dbbi/faed.
- Base 36 (To Base of CyberChef): the script phrase "itsinfrontofyoureyesbutyourenotseeingit" (39 characters) in base 36 gives exactly 61 decimal digits, the same size as the residue. But the digits do not match under any bijection: there is a conflict at index 3. It is a size coincidence.
- The "native radix" reading (a=10..i=18 in base ≥19) has null prior: the creator cannot produce 91 symbols only a–i by base conversion.
- Base64 and Base58 direct: same argument. An output restricted to a–i does not come out of real data encoding; that is why only tools with an output alphabet ≤ 9 or digit substitution remain.

2) FACTS ABOUT dcode (WebFetch, 18/09).
- The vic-cipher page uses a 28-character grid (26 letters + '.' + '/'), with parameters "Digit 1"/"Digit 2" and modes "Without key" or "With a numeric key". The numeric key is added digit by digit mod 10. Verbatim example from dcode: key 0248, 86167202522 → 88547240546. The output can be "Digits" or "Letters".
- The deranged-alphabet-generator removes repeated letters and completes in alphabetical order; it has "Reverse fill" and "Random fill" buttons.

3) ALPHABET OF 3.2.2.
- Decoding the authentic message, cells 0–7 and 9–21 are used. Cell 8 ('.') is a marker authenticated by the offset: it is the place of the repeated C of ORACLE. Cells 22–27 ('.', J, Q, Z, X, W) are unused and unauthenticated.
- The "JQZXW" order comes from the README (community). It is not the dcode alphabetical fill.
- The "repeated letter → '.'" grammar was never applied to other phrases: grep for SALPH.., COSMI.DUAL, and THISPA.. gave empty. The keyed alphabets tested (ambiguous_checkerboard, resid_decoders) have the dots at the end or no dots.
- With that grammar, the <title> "GSMG Puzzle", the two <h1> "SalPhaseIon" and "Cosmic Duality", and also "thispassword" and "yinyang" give exactly 28 cells, the board size. "enter" and "ans too" give 27, like the 3.2.2 phrase, which needed an extra '.'.

4) SUSPECT PREMISES.
(a) "R=18 A=1 B=2 Could also be 21 or 1812 bit" (#6913) was posted on 2021-04-01, April Fools' Day. It answers the color count of #6911 ("15+9+1=25 bit… 15*3+9*2+1=64 bit") and continues with "Sometimes I'm glad I don't have to solve this puzzle myself". The simplest reading is a pun, RAB+bit = rabbit, mocking the numerology. ENDGAME §2 and §4-C treat the statement as "operator demonstrated by the creator": the premise is weaker than the document states.
(b) 1GSMG1… has a vanity prefix: 6 characters, about 58^5 attempts, with uncompressed pubkey, typical of vanitygen. The prize key is random. Families that derive the key arithmetically from dbbi/faed (scalar, windows, bit selection) have prior near zero, unless the key digits are embedded. The key must come from an AES opening. The community already noted this (#70598, tg_2026-07_09 summary).
(c) The faed unigram matches uniform decimal in which g is 0 or 7 (χ² 11.5, already recorded in the historical notebook). The residue has g=10/61, which is compatible.

5) The phase 2 control and the 3.2.2 checkerboard one were reproduced by the kit: G.checkerboard_decode with the authentic alphabet and the prefixes (1,4) returns "INCASEYOUMANAGETOCRACKTHIS…".

6) Lens conclusion: the "tool" families with a 9-symbol alphabet are practically exhausted, by the historical tests and my own checks. Two exact gaps remain tied to the only tool the creator demonstrably used for digits → text, the dcode VIC. Both are below.

### dualidade

Facts I checked (read-only; the only test was a check of 12 trivial brainwallets on both targets, with zero hits):

1. The padding oracle has a gap on COSMIC. G.aes_try requires valid PKCS7 (gsmg_common.py, lines 140–154): every decryption with invalid padding is discarded without record. The only per-block oracle, which does not depend on padding or IV, is solver/ct_blockscan_oracle.py. It only sweeps SMALL and TAIL32 (SALTS/CTS = {"S","T"}), and only over the corpus of 1,272,149 forms. COSMIC never went through a per-block oracle. On the live page, COSMIC has 28 lines of 64 characters (1,792 in base64), which give 1,344 B = 16 + 1,328, that is, exactly 83 AES blocks.

2. The direct-key arm of the color, matrix, and duality families before 17/09 compared only with 1GSMG:
   - select256.py (l. 49), ybp.py (l. 166), yinyang_sweep/roundB/roundC, cores163.py (l. 30), and infrared_spectrum.py (l. 33) use TGT = TARGET_PUBKEY_HEX (folder _work/frontier_2026-09-17/rodada*_scripts of the main checkout).
   - brainwallet.py uses TARGETS = h160 of 1GSMG only.
   - The .cjs url_prime_reinsertion, zero_cells_prime_sums, color_factor_sum_passwords, and prime_codepoint derive target_h160 from the pubkey of 1GSMG. The reports of prime_host_delta and prime_host_l84 say "public point of the prize and its negation".
   - oracles.check_mnemonic only derives m/44'/0'/{0,1}'/{0,1}/{0..4}.
   The re-sweep of §3.11 covered plaintexts with padding, not these direct scalars. This matches §3.11 itself: "the other historical privkey negatives hold only for 1GSMG".

3. 1GSMG1… has a vanity prefix of 5 characters (random chance of 58⁻⁴). So its key is essentially random, or text plus nonce, and must be stored literally in an envelope. Scalars derived from text had almost no power against 1GSMG. 17ucy is not vanity: it is the only target in which brainwallet or derivation is plausible. This consequence is not in the ENDGAME.

4. Creator statements not in ENDGAME §2 (checked in the main checkout's result.json):
   - #3923, 2020-05-11: "who knows what you'll find after opening the 2nd door. The price is in half, but what does it mean".
   - #4589, 2020-08-02, answering the suspicion that the halves address was already set and the link of 17ucy: "Or the same puzzle, or just not at all". Right after, #4590: "Really nobody managed to find the extra door…".
   - #5069 "We have our reasons halving the price money"; #5365 "It'll be split on the next halving".
   - #8364: does not deny the question "the solver could receive prizes from both addresses".
   - #60314: "If any of you reaches the next phase, the price is taken in no-time".
   - #4102/#4104/#4105: "answer is there", then the question about "another door from the 1st piece", answered with "First or zero" (the answer is in the first piece).

5. Context correction of RAB. The statement #6913 ("R=18/A=1/B=2 … 21 or 1812 bit") came two minutes after #6911 (Saber: "15+9+1= 25 bit... 15*3+9*2+1=64 bit", count of the colors) and #6904 ("there is 1 pixel here look"). So it was not spontaneous, contrary to what the F1 report says, and "RAB"+"bit" may be a pun on rabbit. "Infrared" (#6250) is followed right away by #6252 "No hints 🤡", in response to a joke ("xor … or we need sum for red xD").

6. Structural inferences (not proof):
   - b/be = a1z26 of B(2) and Y(25). "Yellow has a number and so does Blue" explains the spelling of the markers; the community already noted it (#49745–6). #FEFEFE appears as B.
   - L83 corresponds to the first 23 colored events in spiral order (skips 24 and 25), with no free choices, and ends at a marker at the 23rd prime, 83. L84 requires skipping event 22. The L83 residue has 60 symbols and fits a grid (6×10, 5×12); L84's has 61, which is prime. COSMIC also has 83 blocks. This favors L83 by Occam's razor, and only that.
   - Byte 20 ('n') is the only one of the URL with two marks: W at bit 3 and Y at the LSB. It would be the white star plus the yellow one on the cover.
   - #FEFEFE is on line 7, well ahead of the rabbit's face (eye at (7,7), facing left), which matches "in front of your eyes but you're not seeing it" / "Bingo".
   - {1},{4},{21} was only tested literally (telegram_miner.py). In the colored events counted from 1, 21 is the W, and the 21st prime (73) is W's slot in dbbi.

7. I found no new high-prior hypothesis in this lens. §4-C (F5, duality) and §6 exhausted the textual and numeric operations. The two hypotheses below close reproduced gaps, anchored in the lens and cheap; the priors are declared without inflation.

### auditoria

Everything below was checked in read-only mode. The check scripts stayed in C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle-oraculo-duplo\8577a684-4fe9-4572-b8ca-d4298a0fcc6f\scratchpad\ideacao_auditoria\ (blobs_audit.py, openssl_audit.py, overlap.py, overlap_all.py, overlap_311.py).

(a) BLOBS: no bug.
- SMALL and COSMIC were reconstructed from 7 HTML captures: 5 from Wayback in _work/archive/endgame/ (from 20230601 to 20260405), _work/archive/endgame_20230601.html, and the live body _work/gsmg_live_2026-09/body_89727c…. All are byte-identical to G.BLOBS.
- The `enter` binary has 40 a/b symbols, contiguous between 'z' and 'Q', at offset 64 of the compacted base64 (64+64 characters). The split is unique by arithmetic. If k a/b symbols were from the base64, with k ∈ {8,16,24,32,40}, the ciphertext would have 86, 92, 98, 104, or 110 B, and none of those sizes is a multiple of 16. Only k=0 gives 80 B.
- COSMIC has 28 lines of 64 characters, with LF, which gives 1344 B.
- TAIL32 was extracted from the authentic phase 3.2 plaintext, opened by the kit with sha256hex(jacquefresco…principle) and EVP-SHA256. The plaintext has 2422 B, uses CRLF, and ends in 'NAv4', with no final newline. The extracted TAIL32 is identical to G.BLOBS.

(b) KIT against the real openssl CLI (C:\Program Files\Git\mingw64\bin\openssl.exe, OpenSSL 3.5.7): no bug.
- I compared 720 decryptions (120 passwords × 3 blobs × {sha256, md5}) of G.evp + AES, with -nopad. Result: 0 byte divergences. The padding decisions of G.unpad match the openssl exit code (4 valid in both).
- Phase 2 opens through the CLI with the default md.
- TARGET_H160S matches the base58 of the two addresses, and the pubkey of 1GSMG generates the correct h160.

(c) FORMS AND FILTERS: no new bug in the password campaigns.
- The forms are {raw, lowercase sha256hex without newline, SHA256HEX}, which covers what phases 2, 3, and 3.2 used. first_hint_literal also includes variants with \n and space.
- Filters before AES already addressed:
  - the top-N of bifid3x3 pass 1 was fixed by bifid3x3_pass2, which is exhaustive;
  - the top-20 of resid_decoders was fixed in §3.13;
  - O.aes_open(min_ascii=0.90) is legacy, and the corpus of 1.27 M was redone by multicipher_attack, which recorded every padding;
  - the stream-mode filter is already known (§3.13).

BUG 1: ORPHAN CORPUS IN %TEMP% (reproduced).
- Where it is: …\Temp\claude\C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle\bd1a3ae7-baeb-4498-9cf8-1a8d8944473a\scratchpad\.
- What it contains:
  - premissa_cifra/survivors_*.jsonl: 360,074 records, 424 MB;
  - montagem_ct/survivors_*.jsonl: 797,172 records with D_hex+iv_hex, 516 MB, plus corpus.pkl;
  - rerun_ext, infrared, unicode_yinyang, kfile_first_line, markers, forense_bytes.
- All the runs finished by 17/09 15:05. Commit 9062dc7 (14:57) shows G.fast_priv_scan comparing only format(False) == pubkey of 1GSMG. The two-target fix (0ce4185) is from 17/09 23:21. priv_at, the priv_scan of ct_montage, and the priv_ok of tail32_history also compared only with 1GSMG.
- No later inventory read the %TEMP%:
  - retro_dois_alvos and v4 (§3.11) read only MAIN/_work and MAIN/solver;
  - collect.py (§3.12) reads only _work and solver;
  - recover_corpus.py (§3.13) reads 4 fixed files;
  - the front lacuna_cp273_utf16 reads only the §3.11 re-collection.
- Measured by SHA256: 1,140,554 contents, with 248,194,162 raw32 windows, are outside v3 + supplement + partial + recovered (818,193 hashes).
- Of the 20,070 aes-256-cbc plaintexts of SMALL/COSMIC from the historical corpus, only 19 are in the §3.11 re-collection (1,894,673 contents).
- Overlap control: the TAIL32 aes-256-cbc of the same corpus appears 100% in the already-swept corpora (9,786 in §3.11; the rest in v3). This shows the comparison method works.
- The %TEMP% files are volatile and are the only copy of these data. The hashes must be frozen before any cleanup.

BUG 2: G.semantic and G.nested_blob are blind to UTF-16 and to multibyte UTF-8.
- UTF-16LE text with BOM containing a WIF: semantic False, printable 0.487, wif False.
- Base64 `U2FsdGVk…` in UTF-16: nested_blob False, semantic False.
- UTF-8 CJK (陰陽 ☯ 太極): semantic False, printable 0.167.
- The proposed detectors gave 0 false positives on 200,000 random buffers of 79 and 1,327 B.

MINOR (outside the hypotheses):
- _B64_RE of nested_blob rejects multi-line base64 armor. In ASCII this is harmless, because printable ≥ 0.85 already catches the text.
- The brainwallet arm against 17ucy never ran over the 1,272,149 forms of the historical corpus: tail32_history.priv_ok compares only 1GSMG. Cost ≈ 1 CPU-min, but prior ≈ 1/5: 17ucy holds the creator's own halvings (the "better half"), so it is unlikely to be a brainwallet of a puzzle phrase. 1GSMG is vanity and cannot be a brainwallet.
- The historical corpus lacks some obvious spellings: 'SalPhaseIon', the roadmap with spaces, 'sha256', 'YinYang'. It is trivial.

Costs measured on this machine: ECC 23.3 µs per attempt (coincurve, 2 pubkey forms, 2 h160); full AES decision 6.6 µs.

### falas

I read ENDGAME.md in full (§2 statements, §4 families, §6 primes lead), README.md (phases 0–3.2), the campaign spec.json, and the Telegram summaries; I extracted and read ALL 492 creator statements (from_id user9815232) from the three exports (result.json up to 08/07/2026; ChatExport 09-08 and 09-17), with reply context and all forwards of old statements.

FACTS I CHECKED (positive control: phase 2 opens with sha256hex("causality") under EVP-SHA256; I ran it via the kit G.try_password_all). All the direct readings below gave 0 hard / chance-level padding — I record them now to serve as a "refuted line nearby" and so they are not re-proposed:
- Slack banner "chaos pixel / spiraling down the rabbit hole" (a3SBaWpXe4k), quoted by the creator as "a tiny one in the music channel on slack for the rabbit phase" (#28293, fwd; original 2019): 96 passwords (raw/sha/dsha), 3 blobs, 2 KDF = 576 AES → 0. I also probed gsmg.io/spiralingdowntherabbithole and its sha256: 404. These terms do NOT appear in solver/ (grep 0), but the reading as password is now closed by me.
- "your last command" = pass of the last openssl (phase 3.2 250f37…, phase 3 1a57c…) as password of SMALL/COSMIC/TAIL32: 30 passwords → 0.
- Ordered concatenation of the roadmap (yellowblueprimes…verylaststep…) raw AND as sha256hex: 0. Decoded SalPhaseIon segments in page order (matrixsumlist,enter,lastwords,thispassword,…) raw and sha256hex: 0. Intermediate representations (a–i, decimal, hex) of "thispassword"/"lastwords" as password: 0.
- All the 64-hex published in the puzzle (89727c…url, 5ac407…2019, eb3ef…, 1a57c…, 250f37…) as -pass and the raw one as -K (IV=0): 0.
- sha256("first hint") of each first-hint candidate (poem #1710, "follow the white rabbit", "hush hush", hashthetext, theflowerblossoms…) as -pass: 82 passwords → 0.

MAP CONFIRMATIONS: (a) the rabbit in the live PNG is uniform pixel-art in 5px mini-cells, 5 exact colors, nothing new sub-pixel (matches §5); (b) the New Year binary message 2026-01-01 #53342 decodes "Happy new year! Make the best of everything. Oh, and here's a 'tiny hint' <3." — the "tiny hint" is the joke itself (binary), with no new operation (consistent with telegram_miner); (c) the farewell #61385 (13/04/2026, fwd) carries a lot of the project's PUBLIC LORE (MR ROIbot, d0d, Darky, Greengras, Bloctite, EPIPREMNUM AUREUM, Sydney 2017, Poloniex, "June 10 8:30") — late input possibly missing from the §4-C "personal reference" inventory (17/09).

STRUCTURAL CONCLUSION (not a gated hypothesis, it is a reframe): "shabef ans too" = "sha256 answer too" (the SalPhaseIon page) and "our first hint is your last command" imply CHAINING: the key of the 2nd blob = sha256 of the answer of the 1st. If that holds, sweeping COSMIC/TAIL32 independently is structurally sterile (consistent with all the negatives), and the budget should go to SMALL (the inline 80 B blob). A cheap retro-sweep ABSENT from the reports (the §3.11–3.13 retro-sweeps only looked for embedded privkey, never used sha256(plaintext) as the KEY of another blob): take the ~1.3 M plaintexts already logged with padding, sha256 of each → test as key/password of COSMIC/TAIL32. Cost ~8 M AES (~15 min on 20 cores). Low HIT prior (it requires that the true SMALL plaintext is already in the corpus, which does not happen), but it closes the chaining reading at the corpus level. I recommend it to the coordinator as a closing scan, not as a gated front.

HONESTY WARNING: the "statements" lens is strongly exhausted — the creator gave very little operational instruction and almost everything became a test. Consistent with ENDGAME §6: only new input from the creator or a reproduced gap moves the frontier. The two hypotheses below are the defensible slices that remain; both have declared coverage risk. I did NOT pursue anyone's identity (rule 6): the references used are the project's public lore, the "type of answer" the "close friends" statement indicates.

### codex

I propose four hypotheses, with priority I1 → I3 → I2 → I4. I did not alter files nor execute the four proposed searches. I reproduced the opening of phase 2, the exact hashes of phases 3/3.2, and the 1,539 bytes of the inverse cp273 segment. I enumerated the sets of I2 and I3: they have no intersection with each other nor with a conservative set of 376,213 values reconstructed from 14 historical artifacts, whose hashes checked out. This supports novelty in the examined corpora, without proving absence in all unpreserved history. The costs distinguish accumulated CPU from wall-clock time: I measured approximately 7.8 µs per AES decision with the last-block filter and 23.4 µs per ECC scalar, including the two pubkey serializations. The estimates with 20 processes include margin, but scalability was not measured. In all proposals, stop = exhaust the set; padding and plausible text are candidates only. Null N/A for deterministic enumeration without a statistical claim; if scores or rates are compared, add 100 matched shufflings. Every possible solution requires a proof-certificate.
