# notebooks/ — the phase walkthrough notebooks

The executable walkthroughs: one notebook per stage, reproducing the
decode chain cell by cell (the root [`README.md`](../README.md)'s
walkthrough links here). They are the fork-era originals, kept runnable —
the authoritative solved-chain record is the root `README.md`/`ENDGAME.md`
and `VERIFICATION.md`.

## The notebooks

| Notebook | Stage | Notes |
|---|---|---|
| `phase0.ipynb` | Phase 0 — the bunny image | the spiral unwrap → `gsmg.io/theseedisplanted` |
| `phase1.ipynb` | Phase 1 — The Warning | the icon rebus, the song identification, the form password |
| `phase2.ipynb` | Phase 2 — Mr Robot | the AES + the seven parts; its "Phase 2.1"/"Phase 2.2" sections carry the X2SH and parts-5-7 work |
| `phase3.ipynb` | Phase 3 — Free Will | the three riddles; writes the phase-3.2 material it opens |
| `phase3.2.ipynb` | Phase 3.2 — the locks | EBCDIC/Beaufort, the VIC checkerboard, the P32TRAILING provenance |
| `salphaseion.ipynb` | SalPhaseIon | the binary + a-i-o decodes; the page screenshot as a cell attachment |
| `decentraland.ipynb` | Decentraland | the audio side quest → `HASHTHETEXT` |

## Rules

- **Run from this directory** (Jupyter's default): the notebooks' data paths
  are `../assets/<stage>-assets/…` — relative to here, not to the root.
- **The notebooks are historical walkthroughs, not the oracles** — the
  certified oracle is `tools/oracle.py`, the regression harnesses live in
  `tools/gsmg/`; a notebook cell's output is evidence of the walk, not of
  the current state.
- **Re-derive before citing**: the notebooks quote chat-era transcriptions;
  recompute hashes and re-fetch blobs before using any byte (the
  transcription-corruption rule).
- **Cross-links between notebooks stay relative** (`./phase3.ipynb`) — they
  survive the directory move; links from the root docs use
  `notebooks/<name>.ipynb`.
- The Naddiseo semantic-concordance audit
  (`docs/GSMG_NADDISEO_SEMANTIC_CONCORDANCE.md`) indexes these notebooks
  cell-by-cell against the fork's original — the cell references there are
  keyed to the fork's commit, not to this directory.
