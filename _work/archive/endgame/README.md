# _work/archive/endgame/ — Wayback captures of the SalPhaseIon page

Wayback Machine captures of `gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32`
(the page reached by hashing the first puzzle page's text). File names carry
the capture timestamp (`YYYYMMDDhhmmss`).

| Capture | Wayback digest | Note |
|---|---|---|
| `endgame_20230601222752.html` | `PIS4DL63U4TW723SKYUPDAVRLEUS4IBC` | earliest 200 capture |
| `endgame_20231127181947.html` | `C5CE3I64NAW5SQYHXKU5RSB7BNNWCB5K` | |
| `endgame_20241123015038.html` | `UWTLTBB72FEHBG5FODOFR7QHO5JKYWJN` | |
| `endgame_20251031153559.html` | `SEC427LCGQGUFTQMRMHO77A4BP2F6CHO` | same digest 2025-11-12 |
| `endgame_20260405154227.html` | `VAK2OQL45FHW4P3E3CBJPDOHFHZTXS6M` | last distinct content |

Each holds two textareas: the letter stream (with the small SalPhaseIon blob
embedded in its single-character token run — strip the 40-char `abba` marker
run; the first 128 chars are the blob, matching `salphaselon_blob.txt`) and
the cosmic blob in plain base64 (`U2FsdGVkX18tP2/g…`, salt
`2d3f6fe06dc950e6`). No creator HTML comments in any capture.

Post-2026-09 captures share the stable digest `MPBQUT3K…` (~3.3 KB) — the
domain-parking page; gsmg.io is parked/for-sale and no longer serves the
puzzle. Those captures are not archived here (no puzzle content).

Verified 2026-12-10: the token-run reassembly from `endgame_20230601222752.html`
reproduces `salphaselon_blob.txt` byte-for-byte (see `VERIFICATION.md` §6).
The five captures are byte-identical to `G.BLOBS` per
`_work/enxame_2026-09-18/ideacao/FINDINGS.md`.
