# A1 and A2: the last two cheap open items, closed

**State: both negative.** No candidate, no key. With this, the only declared open item remaining in
§3.14 is the **stream modes**.

## A1 — raw32 without unpad of the 1.27 M corpus on SMALL/TAIL32

**The gap.** The swarm's `cbc_sem_padding` front (18/09) closed two halves and left the crossing:
part A tested the 7 operands (10,080 passwords) against SMALL/TAIL32 without requiring PKCS7, and part B
tested the historical corpus of 1,272,149 forms against the COSMIC per block. What was missing was the **whole** corpus
against SMALL/TAIL32 without unpad, sweeping the 80 B of plaintext as 32 B windows.

**How it ran.** [`raw32_corpus_nopad.py`](../../solver/lacunas_2026_09_18/raw32_corpus_nopad.py) reuses
`_a_um` from `cbc_sem_padding/scan.py` **without editing it** — the same function that ran in part A: it decrypts without
unpad, calls `scan_raw32` (BE and LE windows, compressed and uncompressed h160, confirmation by
`G.priv_hit` with `python-ecdsa`) and `semantic_extra`, and records every valid padding with the plaintext in
hex (rule 5). It runs in 12 deterministic parts (`k::12` classes) with per-part checkpoint.

| | |
|---|---|
| Corpus forms | 1,272,149 (from 466,310 bases) |
| Decryptions (2 blobs × 2 KDF) | 5,088,596 |
| raw32 windows (49 × BE/LE) | **498,682,408** |
| **Candidates** | **0** |
| Observed paddings | 19,833 |
| Expected paddings (1/255) | 19,955.28 |
| **z** | **−0.87** |
| Time | 1,577 s, 10 processes |

The z of −0.87 is noise. The `corpus.pkl` matches the sha256 part B recorded
(`a8dc8c5d…b350`), so it is exactly the same population of forms.

**Controls.** With no target planted, `_a_um` returns no candidate. With the key of a real window
planted at offset 17 of a plaintext **without unpad**, it is found in BE — the whole path, including
the confirmation by the hard oracle. The two h160s are those of the prize addresses.

## A2 — family 4 codecs over the contents recovered by `splitlines`

**The gap.** Item 7 (PR #4) fixed `retro_dois_alvos.collect()`, which lost `.jsonl` lines to
`str.splitlines()`. The 1,723 recovered contents went through raw32 BE/LE and the 7 views, but
stayed outside the family 4 codecs (§4-C, "twenty-three ciphers") — because `familia4_codecs.py` and
`critico_familia4_codecs.py` collect with the same `splitlines()` pattern and their campaigns are
closed.

**How it ran.** [`codecs_1723.py`](../../solver/lacunas_2026_09_18/codecs_1723.py) reuses the exact family 4
logic (`CODECS`, `scan_bytes`, `traduz`, `duro_traduzido`, `varre`) by importing the module with
`open` redirected during the import — it opens the log in write mode at import, and without that the
17/09 artifact would be overwritten.

| | |
|---|---|
| Contents | 1,723 (774,293 B) |
| With ≥ 8 high bytes | 1,706 |
| Codecs × directions | 65 × 2 |
| Reinterpretations | 223,990 |
| **Detector fired** | **0** |
| **Hard oracle** | **0** |
| Best `lower` of the whole set | 0.457 (`cp037`/`dec`) — threshold is 0.75 |

The `sha256` of the contents set (`a50eef75…f4d`) is identical to the one recorded in item 7, which
reconciles the two campaigns. I added what family 4 did not do: every hex64/WIF of the translated
output becomes a privkey tested against **both** targets — none appeared.

**Control.** A content built so that the translation by `cp273`/`dec` yields a `Salted__` header
is detected as `nested_blob` by the hard oracle, and the translation is reversible.

## Effect on the map

`ENDGAME.md` §3.14 listed two open items: stream modes and the corpus raw32. **Only the first remains.**
The §4-D line marking "corpus raw32 on SMALL/TAIL32 open" becomes closed.

Nothing here changes the underlying conclusion: what remains in §6 are the two interpretation questions (which
segmentation is intended and how `matrixsumlist` consumes the residue), and neither is a space to sweep.
