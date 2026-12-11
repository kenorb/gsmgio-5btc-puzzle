# Claude snapshot — GSMG endgame (2026-09-02)

Snapshot recovered from the local scratchpad of the Claude session
`75ecc5a7-abb3-48d5-913f-974737310a51` on 2026-09-04.

The directory was kept flat on purpose: several experiments import
`gsmg_common.py` and read corpora, models and results from the directory of the
file itself. Physically separating those items would break the reproduction of the sweeps.

## Start here

- `BRIEFING.md`: consolidated map of the hypotheses, controls and closed families.
- `gsmg_common.py`: canonical data, blobs, KDF/AES, oracles, scores and ciphers.
- `round3_inline.py`: battery of the R1/R2/R3/R5 readings.
- `symbol_map_variants.py`: symbol→value maps and planted controls.
- `running_key_gate.py`: statistical triage of running keys.
- `external_running_key.py` and `erk_followup.py`: OCR of *Cosmic Duality*.
- `bifid3x3_exhaustive.py`, `bifid3x3_pass2.py` and `bifid3x3_pass3.py`:
  Bifid 3×3 search and fast padding oracle.
- `raising_variants.py`: variants of the "Raising the stakes…" paragraph.

## Preserved content

- 76 Python scripts, including utilities, controls and experimental attacks.
- 62 JSONL files with complete results.
- corpora and textual extracts used by the searches.
- `.pkl` models/objects, `.json` reports, logs and diagnostic images.
- 287 original files, totaling 75,061,891 bytes before this index.

The heavy outputs remain present locally, but the `.gitignore` of this
directory keeps only the scripts and the documentation versioned. This avoids
accidentally adding about 74 MB of results and reference material.

## Environment

Use the Python 3.12 documented by the project:

```powershell
& 'python' .\solver\experiments\claude_endgame_2026_09_02\<script>.py
```

The preserved scripts still depend on `solver/oracles.py` and on other data
from the repository. The references that pointed to `%LOCALAPPDATA%\Temp\claude`
were updated to this directory.

## Provenance

- Session transcript:
  `C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle\75ecc5a7-abb3-48d5-913f-974737310a51.jsonl`
- Consolidated memory:
  `C--Users-<owner>-Desktop-puzzle-gsmgio-5btc-puzzle\memory\endgame-map-2026-09.md`

No positive result was found in this round. Consult `BRIEFING.md`
before repeating an attack family.
