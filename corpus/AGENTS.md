# corpus/ — the recovered-plaintext working corpus

LF-normalized working copies of the solved stages' decrypted plaintexts,
consumed as a vocabulary source by `scripts/webdoor_probe.py`
(`extra_vocab()` globs `corpus/blob_*.txt` and mines 1–4-word phrases for
the webdoor probes). **Keep the directory and the `blob_*.txt` naming** —
the glob is the contract.

## The files

| File | What it is | CRLF original |
|---|---|---|
| `blob_656_a089144531c6.txt` | the **phase-2 decrypted plaintext** (642 B on disk, LF; the name's 656 = the original capture's byte count): the keymakers preamble, the `# X 2 S H 4 Y 0 Q B 15 #` riddle with its per-glyph hint lines, and the "worst gear" closing | `assets/phase2-assets/phase2.1.txt` (648 B, CRLF) |
| `blob_4096_9163a38d8c49.txt` | the **phase-3 decrypted plaintext** (4,032 bytes on disk): the three riddles (Merovingian/causality, the cheshire cat + `giveit`, Heisenberg), the *"Phase 3.2 is ciphered with aes-256-cbc base64 and a sha256 pw, yet again."* instruction, and the phase-3.2 AES blob inline | `assets/phase2-assets/phase3.txt` (CRLF) |

The two pairs are **byte-identical after CR-stripping** (verified 2026-12-12)
— the corpus holds the LF working forms the tools read; the stage-asset
copies hold the CRLF originals. Neither pair is a hint artifact, so `hints/`
is the wrong home; and moving the directory under `assets/` would mix a
tool-input corpus with stage evidence while breaking the probe's glob.

## Naming convention

`blob_<size>_<sha8>.txt` — the plaintext's byte size and the first 8 hex of
its SHA-256, self-describing and collision-free within the directory. Keep
it for any new entry: the glob and the convention both depend on it.

## Rules

- **Read-only inputs.** The probe mines them; editing a corpus file changes
  the probe's vocabulary silently. Corrections belong in the stage-asset
  originals (and then a refreshed LF copy here, with the rename following
  the naming convention).
- **New entries must decode from a real puzzle blob** — a corpus file is a
  recovered plaintext, not a scratchpad; anything else belongs in
  `wordlists/`.
- The authoritative solved-chain record is the root `README.md` /
  `ENDGAME.md`; this directory is derivative working material.
