# Lead of the prime segmentation of `dbbi` — 2026-09-17

Scripts of the campaign on the residue of the `b`/`be` segmentation at the prime logical positions
(see `_work/frontier_2026-09-17/REPORT.md`, §4d). Kit: `solver/experiments/claude_endgame_2026_09_02/gsmg_common.py`.

| Script | Content |
|---|---|
| `resid_decoders.py` | checkerboard (all escapes, 27 alphabets), Polybius/Bifid 3×3, a1z26, bases, indices into texts — on the residue and on the logical sequences |
| `clean_scorer.py` | **decontaminated** quadgram scorer (it drops the Telegram messages that contain the a–i ciphers themselves); `solver/scorer.py` learned the quadgrams of `dbbi` (DIFH = −5.13) and inflates any reading rich in a–i |
| `faed_primes__*.py` | the same marker rule applied to `faed`: 4,248 variants, no segmentation |
| `matrixsumlist_struct__*.py` | structural `matrixsumlist` over the residue (filling of the matrix, grid sums, transposition, parameters 60/61) |
| `marcadores__*.py` | the 23 markers and the two omissions as key/selection/parameter; 16/7/23 |
| `critic4*.py` | critic: reproduction, look-elsewhere (2,925 rules), bits↔colors (p≈6×10⁻⁴), re-sweep of 4,384 paddings, residue as key over `faed`, randomness of the residue |

Result: the lead is a robust structural fact, but the residue is i.i.d. and no simple reading,
nor the SHA256 grammar of phases 2–3.2 (60,005 concatenations), produces a password or a key.
