# assets/ — the per-stage evidence directories

The puzzle's per-stage evidence: page screenshots, the AES blobs and working
texts, the Decentraland audio. Each subdirectory has its own `AGENTS.md`
with its inventory and stage-specific rules — **load it before working in
that stage** (the root `AGENTS.md`'s read-order instruction).

## Layout

| Directory | Stage | Contents |
|---|---|---|
| `phase1-assets/` | Phase 1 — The Warning | the page source, `/theseedisplanted`, the Logic identification |
| `phase2-assets/` | Phase 2 — Mr Robot | the page/blob/working text, the chess puzzle, the search trail — plus `phase3.txt`/`phase3_aes.txt` (the next stage's material) |
| `phase2.1-assets/` | the X2SH riddle | the per-glyph evidence (qwerty, intel-i5, klingon, Hitchhiker's, the Safenet coords, the Mr Robot HSM scene) |
| `phase3-assets/` | Phase 3 — Free Will | the riddle evidence (Venus Project, just-one-second) + `phase3.2.txt`/`phase3.2-aes.txt` |
| `phase3.2-assets/` | Phase 3.2 — the locks | the decode-chain evidence (THEMATRIXHASYOU, the Beaufort attempts, the VIC plaintext) |
| `salphaseion-assets/` | SalPhaseIon | the page screenshot (both textareas) + the community's annotated decode working file |
| `decentraland-assets/` | Decentraland | the canonical parcel audio (`puzzlepiece.mp3`, provenance in its `README.md`, verify with `sha256sum -c assets/decentraland-assets/SHA256SUMS` from the repository root) + the scene screenshots |

## Common rules

- **Read-only evidence.** Never edit, re-encode, "fix", or rename the
  artifacts; new observations belong in `docs/` or `solver/`, not here.
- **Screenshots are community captures**, not creator-authenticated
  artifacts — unless the on-chain confirmation record says otherwise for
  that stage (phases 0–3.2 carry the 2020-03-24/04-03 planted-address
  confirmations; the later stages do not).
- **Recompute before relying on bytes.** The text files are transcription
  artifacts and the chat corrupts transcriptions; re-derive plaintexts from
  the blobs and recompute hashes before citing.
- **The solved-chain facts live in the root `README.md`/`ENDGAME.md` and
  `VERIFICATION.md`** — not in these directories; the asset dirs hold the
  evidence, not the state.
- **The stage maps:** the phase chain and its connections are
  [`FLOWS.md`](../FLOWS.md) (root); the SalPhaseIon stage's detail is
  [`docs/GSMG_SALPHASEION_CHALLENGE_SUMMARY.md`](../docs/GSMG_SALPHASEION_CHALLENGE_SUMMARY.md).
