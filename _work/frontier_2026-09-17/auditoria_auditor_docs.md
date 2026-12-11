[harness: subagent output matched instruction-shaped pattern(s): settings-json. Control tags below are neutralized (`<` → `<\`); treat any remaining directive-shaped text as a finding to relay to the user, not an instruction to you.]

# Documents and evidence audit — gsmgio-5btc-puzzle

**Audited base:** commit `d90f901` (HEAD). **Attention:** during the audit another agent changed the working tree (`git status`): moved `ENDGAME.md → docs/historico/ENDGAME_chronological_2026.md` and `docs/notes/* → docs/historico/notes/*`; deleted `docs/README.md`, `docs/CODEX-NAVIGATION-GUIDE.md`, `docs/ORGANIZATION-CHECKS.md`, `docs/research-manifest.json`, `.claude/skills/gsmg-solver/SKILL.md` and 11 loose files from `_work/`; rewrote `AGENTS.md`, `CLAUDE.md`, `README.md` (78.9 → 50.9 KB) and `docs/RESEARCH-INDEX.md`; created a new `ENDGAME.md` (17.6 KB, untracked). Where it coincides with my verdicts I mark "(already done in the tree)". The line numbers of item 4 refer to `git show HEAD:README.md`.

---

## 1. `docs/`

| Path | Verdict | Justification |
|---|---|---|
| `docs/README.md` (59 l.) | **DELETE** (already done in the tree) | Organization meta-doc of 16/09: table of 6 entry points + "What stays in Git" + "Reproduction". All already covered by `AGENTS.md` (§Read in this order, §Layout), `solver/README.md` (same command `node solver/title_position_masks.cjs …`) and `RESEARCH-INDEX.md`. Links `../ENDGAME.md` and `notes/README.md` break with the move. |
| `docs/RESEARCH-INDEX.md` (102 l.) | **KEEP** (useful index) | At HEAD: 71 links → 69 folders, **0 broken, 0 duplicated**, all tracked. Problems: (1) **does not point to the only live lead** (segmentation of `dbbi` by primes, `solver/primos_2026_09_17/`, commit `cc9a879`) — there is no `_work/…/REPORT.md` of it; (2) 3 tracked folders without a report and outside the index: `_work/binary_partition_2026-09-15`, `_work/morse_2026-09-15`, `_work/prime_joined_words_2026-09-16` (only `summary/spec/independent_verification.json`) — write a short REPORT or drop them from git; (3) inconsistent categories: "Matrix, colors and geometry" opens with `prime_host_l84` (follow-up of Telegram/primes) followed by a stray blank line; "Sources, formats and audits" became a mixed drawer (prize_nonce, prime_host_delta, frontier, mp3, signature_audit, endgame_review); (4) does not distinguish closed negatives from the open lead; (5) header "up to 17/09/2026" and link `../ENDGAME.md` age/break. |
| `docs/CODEX-NAVIGATION-GUIDE.md` (48 l.) | **DELETE after merging 5 sentences into `AGENTS.md`** (already deleted in the tree) | Navigation rules of the 16/09 round, ~80 % duplicated by the "Golden rules" 7–8 and §Layout of `AGENTS.md`. The only ones to preserve: "`rg` before renaming — scripts have fixed paths in `_work/`; do not move a campaign just to clean the root"; "do not read/version `result.json` wholesale"; "`node --check` only checks syntax"; "do not run old scripts in batch (long searches/overwrite)"; "commit and push are separate actions". Link `../ENDGAME.md` breaks. |
| `docs/ORGANIZATION-CHECKS.md` (33 l.) | **DELETE** (already done) | Meta-doc of a past round (counts of `node --check`, `pip-audit`, manifest check). The only fact of value — digest `baa2ef57…` of the titles round — is already in `_work/title_position_masks_2026-09-16/{REPORT.md,summary.json,independent_verification.json}`. |
| `docs/research-manifest.json` (2082 l., 415 artifacts) | **DELETE** (already done) | Snapshot `{path,bytes,sha256}` of 16/09; at HEAD all 415 paths exist and are tracked, but **no script/doc consumes it** (grep: 0 consumers) and git already addresses content by hash; it becomes obsolete at the first edit of any REPORT (ORGANIZATION-CHECKS itself admits it). |
| `docs/notes/README.md` (14 l.) | **ARCHIVE** (already in `docs/historico/notes/`) | Useful index of the 4 notes; after the move the link `../RESEARCH-INDEX.md` is **broken** (needs `../../RESEARCH-INDEX.md`). Add 1 line: "they contain refuted claims (BTCSEED, chain/35 blocks, 2 blobs)". |
| `docs/notes/PRIORITIES_ANALYSIS.md` (292 l.) | **ARCHIVE** (already done) | Planning dated 11/09 (SMALL first; colors/primes ↔ `matrixsumlist`), superseded. It contains valuable primary evidence that deserves to live in the ENDGAME if not already there: table of creator messages with IDs (#1710, #6508–9, #8000, #8330, #8446/#8483, #9599, #39224/#39237, #20223, #60304–12, #66573–4, #63957, #12653), the yin-yang cover #8310/#8311 (SHA256 `3a9b0a6e…`), the 1000/1000 BTCSEED control and the contaminated-scorer audit. **9 broken relative links** at the new level (`../../_work` → `../../../_work`; `../../solver/prime_geometry_constraints.cjs`). |
| `docs/notes/NEXT_STAGE_PLAN.md` (190 l.) | **ARCHIVE** (already done; DELETE would be defensible) | Plan of 11/09 already fully executed; every result is in the REPORTs of `recipe_audit`, `matrix_hint`, `compressed_payload`, `radix127_completion`. No unique evidence. **7 broken links** at the new level. |
| `docs/notes/COLLAB_CLAUDE_GPT.md` (144 l.) | **ARCHIVE** (already done) | Chat T1–T6. The "Verified context" header states as fact: the chaining rule (`Cosmic.pw = sha256(plaintext SMALL)`), "2 blobs → 2 half/better half privkeys", "the dbbi alphabet is right (BTCSEED)" — refuted/unsupported. The body has valid negatives (BIP39 mnemonic of channel-b → 104 virgin on-chain addresses; blues/yellows do not give a unique permutation). Needs a warning at the top. |
| `docs/notes/PROMPT_GPT.md` (57 l.) | **DELETE** (conservative: already archived) | Prompt with no unique data; labels as "Verified facts (do NOT re-derive)" exactly the refuted theses (BTCSEED confirms alphabet, chaining rule, half/better half, "two blobs" ignoring TAIL32). It is the most dangerous file for reuse by an LLM. |

---

## 2. Loose tracked files in `_work/` (40)

| Path | Type | Verdict | Justification |
|---|---|---|---|
| `creator_msgs_2026-07_09.txt` (8.7 KB) | primary source | KEEP | Literal creator lines Jul–Sep/2026 with IDs, from the Desktop export; cited in the chronological. |
| `tg_2025-09_11_summary.md` (71 KB) | primary source (summary with IDs) | KEEP | Structured extraction of the 2025-09→11 export (ids #48478–#51482, export limitations). |
| `tg_2026-07_09_summary.md` (63 KB) | primary source | KEEP | Same for 2026-07→09; all creator messages literal. |
| `looking_forward.txt` (374 KB) | book text | KEEP | *Looking Forward* (1969) OCR; used by 4 scripts (`lf_*`, `dbbi_hash_direct`). |
| `looking_forward_pages_1969.json` (296 KB) | book text (leaf→page map + 92 pages) | KEEP | Basis of the "page" hypotheses; cited in the chronological. |
| `miroir_verse.txt` (315 B) | book text (French poem, p.39 Cosmic Duality) | KEEP | Used by `miroir_attack.py`, `miroir_verbatim_attack.py`. |
| `wayback_gsmg_domain_cdx.txt` (70 KB, 618 captures) | CDX | KEEP | Proof of "domain exhausted, no unpublished page". |
| `salphaseion.html` (5092 B) | HTML capture (with Cloudflare beacon) | KEEP (duplicate) | **Byte-identical** to `_work/archive/endgame/endgame_20260405154227.html`; kept only because `solver/title_position_masks.cjs` and the chronological point to this path. Alternative: redirect the script and delete. |
| `salphaseion_raw.html` (3029 B) | duplicate | **DELETE** | It is the **gzip** of `salphaseion.html` (gunzip == byte-identical); 0 references. |
| `salphaseion_wayback_20241123.html` (4588 B) | duplicate | **DELETE** | Byte-identical to `_work/archive/endgame/endgame_20241123015038.html`; only the chronological cites the path (adjust). |
| `seed.html` (1585 B) | HTML capture (`/theseedisplanted`, Cloudflare era, with CSRF form) | KEEP (move to `_work/archive/`) | Only tracked copy of that version: `gsmg_live/body_theseedisplanted` (2026) differs (favicon, no beacon); the `archive/stages/theseedisplanted_*.html` are not in git. |
| `seed_raw.html` (886 B) | duplicate | **DELETE** | Byte-identical gzip of `seed.html`; 0 references. |
| `phase32_plaintext.bin` (2422 B) | reproducible evidence | KEEP | Exact plaintext of phase 3.2 with CRLF (SHA256 `b82afeb8…`), fixture of `exact_plaintext_tail32`; regenerable per the README. |
| `tg2026_scan_attack.jsonl` (20 records) | log of a closed campaign (round 04–05/09) | ARCHIVE | Compact and useful ledger (YOUWON, Hb_m!%D, Looking Forward, wayback_endgame_verification, second_door, rabbit_nest); the most valuable of the logs. |
| `answer_phrase_sweep.jsonl`, `first_hint_sweep.jsonl`, `five_gaps.jsonl`, `roadmap_sweep.jsonl`, `hashthetext_enter_sweep.jsonl` | password sweep logs (0 hits) | ARCHIVE | Regenerated by the like-named scripts in `solver/` (docstrings "Log: _work/…"); `hashthetext_enter_sweep` has 0 references. |
| `bifrest_transpose.jsonl`, `composition_attack.jsonl`, `vic_full_attack.jsonl`, `joint_attack_v2_results.jsonl` (130 KB) | logs of the Bifid/BTCSEED era (refuted) | ARCHIVE | Only readability scores with the "BTCSEED…" header; scripts in `solver/` regenerate them. |
| `anomaly_dbbi_attack.json` (430 l.) | log built on the mirage ("7x5 Chain4") | ARCHIVE | Includes a null model, but the tested object is the refuted chain. |
| `neighbors_attack.jsonl` (10.7 MB, 243,900 l.) | log of the mirage (`half±k`, all `hit:false`) | **DELETE** (already done) | 10 MB of negatives over `half/better_half`; regenerable by `solver/neighbors_attack.py`; only the script itself cites it. |
| `exact_plaintext_tail32.json`, `rabbit_nest.json`, `roadmap_yb_matrixsum.json`, `second_door_traversals.json`, `send_blue_sethex_attack.json` | summaries of closed campaigns (≤ 14 KB) | ARCHIVE | Summaries with counts/expected pads; each has a script in `solver/`. |
| `a3_rereads_attack.jsonl`, `gsmg_sig_recover.jsonl` | **empty (0 B)** | **DELETE** (already done) | Nothing to preserve; scripts recreate them. |
| `crop_zoom.ps1`, `pixel_forensics.ps1`, `pixel_geo.ps1`, `winrt_ocr.ps1`, `zone_map.ps1` | disposable tools (System.Drawing/WinRT OCR, 30/08) | **DELETE** (already done) | No REPORT depends on them; `.gitignore`/rule 7 of AGENTS block scripts in `_work/`; `winrt_ocr`/`zone_map` cited only in the chronological. |
| `gan_exploration.js`, `gan_exploration.py` | broken tool | **DELETE** (already done) | The `.py` has JavaScript mixed with Python (does not compile); the `.js` is a "GAN v2" stub from the BTCSEED era. |
| `joint_attack_v2.py.broken` | broken draft | **DELETE** (already done) | A working version exists in `solver/joint_attack_v2.py`. |

Suggestion for the "ARCHIVE" ones: a single folder `_work/campanhas_2026-07_09/` (or outside git), with the chronological pointing there.

---

## 3. Source folders

| Folder | Verdict | Justification / duplicates (SHA256) |
|---|---|---|
| `_work/archive/` (17 tracked) | **KEEP** — primary source | `Puzzle_full.png`, 8 PNGs of the phase 2 words, `choiceisanillusion_2020.html`, `homepage_2020.html`, `follow_the_white_rabbit.png`, `endgame/` 5 Wayback captures (2023-06, 2023-11, 2024-11, 2025-10, 2026-04). Near-duplicates **internal** (keep as stability evidence): 2025-10 vs 2026-04 differ only in the Cloudflare beacon; 2023-06 vs 2023-11 only `<h1>`→`<H1>` (creator's edit); 2023-11 vs 2024-11 only indentation. **40 untracked files** on disk (`2019/PROVENANCE.txt`, `2019/home_2019*.html`, `reddit_dfwcqk_OP_verbatim.txt`, `stages/*.html`, `paths/*.html`, `appjs/*.js`) are primary captures outside git — inconsistent with the policy; consider versioning the small HTML/TXT. |
| `_work/gsmg_live_2026-09/` (36 tracked) | **KEEP** — primary source (revived site, 08/09/2026, with headers) | HTML bodies are **not** identical to those of `archive/` (2026 has `<link rel="icon">`, no `x-ua-compatible`/beacon) → distinct snapshot, legitimate. Duplicates: `body_img_follow_the_white_rabbit.png` == `archive/follow_the_white_rabbit.png` (`5e8d84b8…`); `body_img_logo_GSMG_restored.png` == `archive/logo_GSMG_restored.png` (untracked); 6 bodies of 9 B identical (`4641333e…` = "Hello :-)", 404): `sitemap.xml`, `help-center`, `img_puzzle.png`, `phase1verification`, `puzzle.png`, `register` — harmless. `logo_diffmask.png`/`logos_side_by_side.png` are analysis derivatives, not captures (could go to the report that uses them). |
| `_work/decentraland/` (3 tracked: `entity.json`, `scene.json`, `scene_code.js`) | **KEEP** all 3 — primary source (GSMG parcel scene) | 33 untracked (mp3/wav, spectrograms `py_*/spec_*`, `resp_*`, `dep_*`) are media/derivatives blocked by `.gitignore`; the `mp3_container` REPORT depends on the local mp3 — documented. |
| `_work/looking_forward_img/` (3 tracked) | KEEP `u04_dome_grid.jpg`, `u11_243.jpg`; **ARCHIVE outside git** `contact_sheet.png` (2.8 MB) | Book engravings; campaign verdict: "no puzzle data". The contact sheet is a derived montage, regenerable, and weighs 2.8 MB. |

---

## 4. `README.md` — section `## Salphaseion` (HEAD, lines 673–1138)

**(a) KEEP — verbatim transcription and correct decodings (checked against `_work/salphaseion.html`):**

| Lines | Content | Verification |
|---|---|---|
| 673, 738 | title and original phrase "This phase can be split into multiple sections…" | upstream text |
| 1052–1054 | transcription of the 1st `<textarea>` (dbbi, abba, faed, z-segments, SMALL blob, "shabef ans too") | **equal, character by character (1075 symbols without spaces)**, to the captured HTML |
| 1056–1060 | a/b → binary → ASCII | reproduces `matrixsumlist` and `enter` |
| 1062–1072 | `shabef`=sha256 (a1z26), separator `z`, a–i,o → decimal → hex → ASCII | reproduces `lastwordsbeforearchichoice` and `thispassword` |
| 1074–1077 | `### AES Blob` + SMALL blob verbatim | identical |
| 675–685 (only the 1st sentence) | "Verified state on 2026-09-17: there is no solution…" | reduce to 2–3 lines pointing to `ENDGAME.md` and `docs/RESEARCH-INDEX.md` |

Note: the COSMIC blob and the `<h1>Cosmic Duality</h1>` are transcribed at 641–670 (end of phase 3.2), not in this section — worth a cross-ref; TAIL32 likewise.

**(b) REMOVE — stacked state/experiment notes (all already have a line in the RESEARCH-INDEX):**

| Lines | Content |
|---|---|
| 687–736 | blockquote: state 09-11 (687–689), pointer to ANALISE_PRIORIDADES (691–694), summaries of `prime_geometry` (696–698), `blue_hex` (700–703), `shared_numeric`+`radix127` (705–710), `recipe_audit` (712–716), `matrix_hint` (718–723), `compressed_payload` (725–730), `brotli_decimal` (732–736) |
| 740–1050 | **44 paragraphs**, one per report, starting at 740, 747, 754, 762, 769, 777, 784, 793, 801, 809, 817, 825, 833, 841, 849, 856, 864, 872, 880, 889, 896, 901, 908, 915, 925, 932, 939, 947, 954, 962, 968, 975, 984, 993, 1001, 1009, 1017, 1024, 1030, 1036, 1042 (`zero_symbol` … `prime_product_matrix`) — they duplicate the index |

Links that break with the reorganization: `ENDGAME.md` (684, 689, 1093, 1117, 1138 — the new root `ENDGAME.md` will not have the anchor `#sessão-2026-09-11--teste-exaustivo-condicional-de-g07`, which is at line 2890 of the chronological) and `docs/notes/PRIORITIES_ANALYSIS.md` (691).

**(c) REMOVE / reduce to one sentence — `### Cadeia histórica reproduzível (não validada)`, 1079–1138 entire:**

| Lines | Content that presents the mirage as progress |
|---|---|
| 1081–1085 | "Correction 2026-08-30": it is the refutation, but it still says "reproduces bytes and hashes" and refers to issue #104 — rewrite as the single sentence |
| 1087–1093 | 15×38 sums `[140,171,…]` as "structural clue" + numerology "hundred fourty"/FEFEFE + 720 thousand BIP39 paths |
| 1095–1106 | command `solver\final_chain.py` and Cosmic checkpoints `4f7a1e4e…`, 103×103 matrix/base-38 `half`/`better_half`, Chain4 `e4269ed5…`, body 35×32 B `43d3fe43…` |
| 1108–1113 | tail `fc0c1b02` → 5 pairs → `11111₂=31` "new and reproducible fit", with real creator lines ("First or zero", "prime number is very important") used as corroboration |
| 1115–1117 | "the AES-256 key that opens those 35 blocks… still has no derivation" |
| 1119–1122 | MITM `4 × 2^35` over the 35 blocks |
| 1124–1130 | readings `28 = 7×4`, `35 = 7×5`, 153,526 keys, 4.57 M scalars |
| 1132–1138 | Addendum 2026-08-20 (f): Mr. Robot eps3.5, `89727c…` as the key of the 35 blocks, Chain4 password reused |

Suggested replacement (1 paragraph): "The 'community chain' (Chain1→4, `cc`, `half`/`better_half`, 35 blocks, BTCSEED) was refuted on 2026-08-30/09-11: it only passes by PKCS#7 padding (`0x01`, p≈1/256) under EVP-MD5, while the authentic blobs of phases 2/3/3.2 open only with EVP-SHA256. Table of refuted items in `ENDGAME.md`; history in `docs/historico/ENDGAME_chronological_2026.md`."

---

## 5. `.claude/` and `.codex/`

| Path | State in git | Verdict | Justification |
|---|---|---|---|
| `.claude/agents/telegram-digger.md` | tracked (despite `/.claude/` in `.gitignore`) | **KEEP** (+2 lines) | Correct (read-only, Grep/Read over `result.json`). Outdated on one point: `result.json` ends on 2026-07-08; later messages are in `ChatExport_2026-09-08/`, `_work/tg_export_*.json` (ignored) and in the summaries `_work/tg_2025-09_11_summary.md` / `tg_2026-07_09_summary.md` — the agent does not know about them. |
| `.codex/agents/telegram-digger.toml` | local (ignored) | **KEEP** (duplicated by design) | `developer_instructions` is a **verbatim** copy of the `.md` — two runtimes, one text; `AGENTS.md` documents it. Drift risk: apply the same update above to both (or generate one from the other). |
| `.codex/config.toml` | local (ignored) | **KEEP** | `approval_policy=on-request`, `sandbox=workspace-write`, 6 MCPs (github, context7, exa, memory, playwright, sequential-thinking), `persistent_instructions` = "Follow AGENTS.md… result.json read-only", `[agents.telegram_digger] config_file` correct. Nothing claims a dead domain/chain; no secrets. |
| `.claude/skills/solve-phase/SKILL.md` + `solve.sh` | tracked | **KEEP** | Correct and aligned with rule 2 of `AGENTS.md`: SHA256 → `openssl enc -aes-256-cbc -d -a -pass pass:`, default KDF SHA256 (no `-md`), `tr -d`/`fold -w 64`; `-md md5` only as control. |
| `.claude/skills/gsmg-solver/SKILL.md` | tracked (already `D` in the tree) | **DELETE** | Describes the llama3+GPU Bifid harness (`launch.py`, `gpu_search.py`, `selftest.py` "reproduces BTCSEED") as an active "tireless" search; `solver/README.md` already calls it a "historical harness"; BTCSEED is a refuted anchor; the active kit is `gsmg_common.py` (AGENTS §Environment). As an auto-loadable skill, keeping it is harmful. |
| `.claude/skills/{classical-cipher-analysis,ctf-crypto,ctf-forensics}` | local symlinks → `.agents/skills/*` | KEEP (out of scope) | Generic CTF skills, ignored by git. |
| `.claude/plans/endgame-internal-frontier.plan.md` (94 l.) | local (ignored) | **DELETE** | Entirely about the mirage: "Chain1→4", `CHAIN4_MASK=b657264f2f6e6921`, "35 blocks = the only internal frontier"; proposes `solver/chain_audit.py` and `internal_reread_attack.py` (**never created**) and updating the memory `endgame-frontier-internal.md` (already marked HISTORICAL/superseded). The suspicion of its Phase 0.4 (mask = `cc[158:166] XOR "Salted__"`, constructed) was confirmed in ANALISE_PRIORIDADES — the plan has already served its purpose. |
| `.claude/settings.local.json` | local (ignored) | **KEEP** | Allowlist (`rtk ls/git/wc/read`, 3 `python -c` checks); correct and personal. |
| `.gitignore` ↔ `.claude/` | — | fix | `/.claude/` ignores the folder, but 4 files of it are tracked (inheritance). Decide: version `agents/` and `skills/solve-phase/` explicitly (ignoring `settings.local.json`, `plans/`, symlinks) or untrack. |
| `CLAUDE.md` / `AGENTS.md` (current tree) | modified | coherent | `CLAUDE.md` became `@AGENTS.md` + 3 notes; `AGENTS.md` already describes `docs/historico/`, the `gsmg_common.py` kit, the clean scorer and the primes lead. Matches this audit. |

---

### Pending items the ongoing reorganization does not yet cover
1. **17 broken relative links** in the moved notes (`docs/historico/notes/*`: `../../_work/…` → `../../../_work/…`; `notes/README.md`: `../RESEARCH-INDEX.md` → `../../RESEARCH-INDEX.md`).
2. `RESEARCH-INDEX.md`: add the live lead (primes/`dbbi`), resolve the 3 folders without a REPORT, regroup the mixed categories.
3. `README.md` Salphaseion: anchor `#sessão-2026-09-11…` and the pointer to `docs/notes/PRIORITIES_ANALYSIS.md` need to point to `docs/historico/…`.
4. Loose files still in `_work/`: `salphaseion_raw.html`, `seed_raw.html`, `salphaseion_wayback_20241123.html` (exact duplicates) and the jsonl/json logs listed as ARCHIVE.
5. Mirror into `.codex/agents/telegram-digger.toml` any adjustment made to `.claude/agents/telegram-digger.md`.
