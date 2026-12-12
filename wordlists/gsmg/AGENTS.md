# wordlists/gsmg/ — the puzzle-specific candidate corpora

55 files, ~75 MB. Grouped by origin; the curated tier system is the
backfill-grade core, the rest are per-source candidate lists.

## The curated tier system (the backfill-grade core)

| File | What it is |
|---|---|
| `medium_curated_tier1_primary.txt` (24,554) | tier 1 — primary sources: the stage answers, the creator statements, the page strings, the on-chain material |
| `medium_curated_tier2_derived.txt` (10,590) | tier 2 — derived forms: case/format variants, concatenations, command forms of tier-1 material |
| `medium_curated_tier3_broad.txt` (31,297) | tier 3 — broad: thematic and speculative extensions |
| `medium_curated_all.txt` (66,441) | the union the corpus-grade backfills consume (e.g. the Rabbit/CryptoJS backfill's digest-pinned corpus) |
| `medium_curated_provenance.txt` | the per-candidate provenance (JSONL: candidate → sources → tier) — the tier system's record |
| `curated_v2_core/full/bounded.txt` | the earlier curated generation (kept for run reproducibility) |
| `build_medium_curated_candidates.py`'s home | the generator is `tools/gsmg/build_medium_curated_candidates.py` — regenerate, never hand-edit |

## The chat-mined material

`chat_mined_lines.txt` (63,741 lines — every chat line mined as a candidate),
`chat_mined_words.txt`, `chat_theme_content_words.txt`,
`chat_theme_lines_raw.txt`. Caveat: chat lines are **corrupt quotes** —
hashes and blob transcriptions mined from them inherit the corruption
(`eb3efb5161…` vs the correct `eb3efb5151…`); recompute before use.

## The source-derived candidate lists (one per source)

`architect_coded.txt`, `architect_gnostic_synonyms.txt`,
`architect_wiki_deepdive.txt`, `matrix_architect_scene_through_choice_words.txt`,
`matrix_script_windows.txt`, `matrix_scripts_words.txt`, `matrix_trilogy.txt`
(the Matrix corpus), `cosmic_duality_book_*` (the book's text/OCR/pages),
`jacque_fresco_candidates.txt`, `hegel_marx_candidates.txt`,
`safenet_luna_hsm_candidates.txt`, `yinyang_matrix_symbolism.txt`,
`looking_forward_candidates.txt`, `three_sexes_candidates.txt`,
`other_half_candidates.txt`, `original_riddle_candidates.txt`,
`matrixsumlist_choice_candidates.txt`, `full_macro_clue_chain_candidates.txt`,
`blockchain_metadata_candidates.txt`, `first_piece_color_candidates.txt`,
`fefe_plated_seed_candidates.txt`, `yellowblueprime_matrixsumlist_variants.txt`,
`anchor_x_vocab_combos.txt`, `oracle_coded.txt`, `riddle_combinations.txt`,
`salphaseion_own_keywords_combined.txt`, `session_combined_for_chain.txt`,
`phase382_1141_offset_candidates.txt`, `content_word_filtered.txt`.

## The permutation expansions (generated, large)

`macro_clue_permutation_combinations.txt` (9 MB) and
`macro_clue_permutation_combinations_k8.txt` (6.5 MB) — the macro-clue
word permutations; `single_fragments.txt`; `phrases.txt` / `phrases-joined.txt`.

## The special files

- `last_command.txt` (16 lines) — the "your last command" instruction's
  command forms; a digest-pinned backfill input.
- `obj256.txt` — the 256-symbol object material.
- `discovered_paths.txt` — the discovered gsmg.io paths.
- `rabbit_key_pattern_256.txt` / `rabbit_key_pattern_256_community.txt` —
  the 16×16 rabbit-block grids (the image's pixel colors per block; the
  community variant sourced from the 2023-09-20 export), header-documented.

## Rules

- Generated lists: regenerate from the documented generator/source; never
  hand-edit (the provenance file and the consumers' digests are the record).
- The chat-mined material inherits the chat's corruption — recompute hashes.
- A list's hits mean nothing without the certified oracle (the 1/256 rule).
