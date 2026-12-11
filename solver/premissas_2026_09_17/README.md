# Premises round — 2026-09-17

Scripts of the five families that questioned endgame premises (see
`_work/frontier_2026-09-17/REPORT.md`, §4c). All use the kit
`solver/experiments/claude_endgame_2026_09_02/gsmg_common.py` and Python312.

| Script | Family | Result |
|---|---|---|
| `multicipher_attack.py` | 16 ciphers/modes of `openssl enc` × corpus of 1.27 M forms | 122 M tests, 0 |
| `kfile_attack.py`, `lines_attack.py` | password as the 1st line of a file (`-kfile`/`-pass file:`), digests, every text line | 767 k decryptions, 0 |
| `infrared_spectrum.py` | a–i as colors of the spectrum (nm/THz) | 11.9 M, 0 |
| `unicode_yinyang.py` | Unicode passwords (☯, CJK, emojis, UTF-8/16) | 4.5 M AES, 0 |
| `f2_segment.py`, `f3_html.py`, `f4_passwords.py` | byte forensics of the authentic plaintexts and HTMLs | no exploitable anomaly |
| `retro_ebcdic.py` | retroactive sweep with the EBCDIC cp273 signature (critic) | 431 k plaintexts, 0 |

The output paths point to the original session's scratchpad; adjust `HERE`/`OUT`
before rerunning. No final password was found.
