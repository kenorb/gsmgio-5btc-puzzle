# salphaseion-assets — SalPhaseIon source material

Read-only source material for the SalPhaseIon stage. The stage map, decode
status and open parts live in
[`docs/GSMG_SALPHASEION_CHALLENGE_SUMMARY.md`](../../docs/GSMG_SALPHASEION_CHALLENGE_SUMMARY.md)
and [`docs/GSMG_SALPHASEION_COMPLETION_PLAN.md`](../../docs/GSMG_SALPHASEION_COMPLETION_PLAN.md).

| File | What it is |
|---|---|
| `salphaselon_aes.txt` = `salphaselon_blob.txt` | the **canonical small SalPhaseIon blob** (128 base64 chars; byte-equal to `tools/gsmg/data.py`'s `SALPHASEION_BLOB_B64`) |
| `cosmic_duality_aes.txt` / `cosmic_duality_blob.txt` | **corrupted transcription variants** of the Cosmic Duality blob (187/23-char overlap with the canonical `COSMIC_BLOB_B64` in `tools/gsmg/data.py`) — fork-era copies documenting the chat-corruption phenomenon; **non-canonical, unusable for decryption** — the canonical bytes live in `tools/gsmg/data.py` |
| `SalPhaselonCosmicDuality.png` | the page screenshot showing both textareas (SalPhaseIon + Cosmic Duality) — the presentation evidence the binding/wrap audits analyze |
| `salphaseion_parts.json` | the derived segment parts as JSON (`S91` = the 91-symbol a-i pair, `S570` = FAED, `p1`/`p2` = the a-i-o runs, `p3` = shabef + the instruction) — the input of `scripts/verify_menu_exhaustion.py` and `scripts/verify_claims.py`; cross-checked against the pinned segmentation |
| `Salphaseion_decode_raw.txt` | the community's annotated decode working file: the spaced and no-space streams, the Part1–Part10 segmentation, the CyberChef Bifid link, and the K_C1/K_C2/E_C key-material notes from the small blob's MD5-chain opening |

Rules: read-only; the decode-raw file is a **community working document**,
not a raw page capture — its segmentations and key-material notes are
claims, and its hashes must be recomputed before use (the chat corrupts
transcriptions). The authenticated stream is 1,075 symbols; the regression
harness `tools/gsmg/salphaseion_segment_verify.py --self-test` verifies any
copy of this file against the pinned segmentation.
