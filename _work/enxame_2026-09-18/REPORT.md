# Swarm of 18/09 — gaps reproduced and new hypotheses

**Status: completed; puzzle unsolved.** No AES opening, no candidate, and no
key of the two targets. Coordinator: Claude Code, branch `claude/enxame-2026-09-18`. The Codex Astra
joined as an independent ideation lens. Contract in [`spec.json`](spec.json).

## Why there was a campaign

There was no new input from the creator: the monitor of 17/09 shows the site unchanged, and the exports up to
17/09 have no statements from him. Rule 3 admits two other inputs, and the campaign used both:

- the gap declared in `ENDGAME.md` §3.13;
- families absent from §4 with prior compatible with rule 4.

## Method

1. **Ideation.** Seven independent lenses proposed finite hypotheses: six from Claude and the Codex
   via `tools/codex_pair.py`.
2. **Gate.** One adversarial verifier per hypothesis searched for prior coverage in the repository and
   estimated prior and cost. Full table in [`ideacao/FINDINGS.md`](ideacao/FINDINGS.md).
3. **Test.** Each front began by reproducing the claimed gap or bug and only then ran the
   enumeration, with positive control, null, and reconciled counts.
4. **Review.** One adversarial reviewer per front re-read code and outputs and redid samples with
   independent implementation: `cryptography` library, `openssl` 3.5.7 CLI, and `python-ecdsa`.
   Each `FINDINGS.md` carries the review attached, and the reviewer's corrections prevail.

The 13 hypotheses of the Claude lenses fell at the gate, all with prior 1 or 2 and weak anchoring in the
sources. The verifiers, however, incidentally reproduced three oracle gaps. The four
Codex hypotheses were implementation or workflow gaps, and all of them reproduced.

## Results

| Front | Gap | Coverage | Result | Review |
|---|---|---|---|---|
| [`lacuna_cp273_utf16`](lacuna_cp273_utf16/FINDINGS.md) | §3.13: corpus of §3.11 without inverse cp273 nor UTF-16 | 1,894,673 contents × 6 views; 710,313 hex64 and 3 WIF against the two targets | 0 hits; 13,970 signals, all proven artifacts | controls on the same path |
| [`ebcdic_decimal_inverso`](ebcdic_decimal_inverso/FINDINGS.md) | Codex I1: decimal→EBCDIC search pruned by the repertoire of the wrong cp273 direction (`ebcdic_decimal.cjs:11`), with a demonstrated false negative | 33,819,184 integers of `dbbi` (one zeroable letter) + 13,063,864 configurations (literal and 9! bijections) in the correct repertoire | 0 accepted texts; no AES to run | negative confirmed |
| [`faed_selecao_sha256`](faed_selecao_sha256/FINDINGS.md) | Codex I2: 256-bit selections of `faed` never used as password pre-image nor against `17ucy` | 47,862 values → 191,364 passwords, 1,148,184 AES; 95,723 scalars | 0 candidates; 4,434 paddings at the chance level | negative confirmed |
| [`lista_mais_fala`](lista_mais_fala/FINDINGS.md) | Codex I3: numeric list + statement before "choice", never composed | 270 bases × 233 cuts and extensions: 474,120 passwords, 2,844,720 AES | 0 candidates | negative confirmed |
| [`cbc_sem_padding`](cbc_sem_padding/FINDINGS.md) | §3.13: CBC without PKCS7; Codex I4 | (A) 10,080 passwords in SMALL/TAIL32 without unpad, 3,951,360 raw32 BE/LE checks; (B) COSMIC per block over 1,272,149 forms × 2 KDF | 0 signals, 0 hits | with caveats: the reviewer redid the controls through the real path |
| [`retro_17ucy`](retro_17ucy/FINDINGS.md) | §3.11: historical scalars compared only with `1GSMG` | 17 sources, 11,188,119 valid scalars (F6 complete, brainwallets, corpus of 466,310 bases, 6 `.cjs` families, `prime_host`, `select256`) | 0 hits | with declared-coverage caveats |
| [`orfaos_temp`](orfaos_temp/FINDINGS.md) | plaintexts of 17/09 that stayed in `%TEMP%` and that no re-sweep read | 152,952 contents (150,381 new); 150,230,638 raw32 BE+LE windows; 6 views; 1,153,925 brainwallet tests | 0 hits; 177 signals, all explained | with caveats; the reviewer redid layer A entirely |

In total there were 6,577,522 real AES decisions and about 168 million privkey tests against the
two targets. These are tests, not distinct keys: there is overlap between fronts, declared in each one.

## New facts

1. **Label correction.** The corpus of §3.11 is not only AES plaintexts. The `collect()` gathers
   every `hex` field of `_work/**`, which includes decoder materials and password pre-images.
2. **Re-collection bug.** The re-collection of §3.11 splits lines with `str.splitlines()`, which also
   breaks on `\x85` and on U+2028/2029 inside the `head` fields, and the pieces fall into a silent
   `except`. There are 7,279 lines in 62 files and 772 missing contents. All of them are in the
   corpora of §3.12/§3.13, but did not go through the direct cp273 and UTF-16 views.
3. **Sister gap.** `solver/ebcdic_codepoints.cjs:7` uses the same repertoire of the wrong direction,
   in 26,127,728 cases of reading by concatenated codes. It was not redone.
4. **Blobs and kit re-checked.** SMALL and COSMIC reconstructed from 7 HTML captures are
   identical to the kit. The split of the `enter` binary in SMALL is unique by arithmetic: only the full
   removal of the 40 symbols gives 80 B. In 720 decryptions, the kit and the `openssl` CLI never diverged.
5. **Asymmetry between the targets.** `1GSMG…` has a vanity prefix of 5 characters, so its
   key is essentially random and can only come literally from an envelope. `17ucy…` is not
   vanity: it is the only target in which a brainwallet derivation is plausible, but the gate kept
   prior 1 for the hypothesis that it comes from the puzzle.

## What remains open

Each item is a coverage gap, not a clue:

- stream modes, with about 14.2 billion windows (§3.13);
- raw32 without unpad of the corpus of 1.27 M forms in SMALL/TAIL32, with about 498.7 M checks;
- `ebcdic_codepoints.cjs` in the correct repertoire;
- layers C (330,613 fields, 1,118 of them from stream modes) and D (12.75 M montages) of the orphan
  corpus, against `17ucy` and in LE;
- negation (N − k) against `17ucy` in the `.cjs` families and `prime_host`;
- the 772 lines lost to `splitlines`, in the direct cp273 and UTF-16 views;
- GPU 16! of §5.

The sources of layers C and D are in the scratchpad of an old session in `%TEMP%` and are the only
copy. If they are revisited, it is advisable to copy them to a persistent location, outside git.

## Process: what went wrong

- **Excessive process allocation.** The coordinator distributed 20 workers among the six
  fronts (3, 2, 2, 4, 4, and 5), on a 20-core machine that also ran the parent processes, the
  reviewers, and other applications. Each front respected its own limit. The reviewers of
  `ebcdic_decimal_inverso`, `retro_17ucy`, and `orfaos_temp` reported "violation of the limit of 2",
  but it was a coordinator error: the review prompt swapped `WORKERS` for 2 in the common text.
  With memory under pressure, the pagefile reached 41.6 GB and the C: disk hit 0 B free several
  times. Part of `orfaos_temp` failed with ENOSPC and was redone from scratch, and three parts
  exceeded the tool's 10 min ceiling and went to the background. No result was
  lost. `AGENTS.md` now limits the total number of processes across parallel fronts.
- **Controls outside the real path.** In `cbc_sem_padding`, `orfaos_temp`, and part of
  `lista_mais_fala`, the front controls did not go through the same path as the enumeration. The
  reviewers redid the controls through the real path, and all passed. Rule 3 already requires this;
  it was the adversarial review that caught it.
- **Report by subagent.** The harness refuses `.md` written by a subagent, so the
  coordinator wrote all the `FINDINGS.md` from the structured responses.

## Reproduction

Scripts in `solver/enxame_2026_09_18/<front>/`. The common executor
[`solver/enxame_2026_09_18/comum.py`](../../solver/enxame_2026_09_18/comum.py) runs the phase 2 control
and a noise null in its own `__main__`; in three nulls of 240 thousand AES decisions, the z of the
number of paddings was +0.68, −1.41, and +0.94. Kit `gsmg_common.py` with sha256
`3810cbaf…1e67`, HEAD `5f12b71`. The hashes of each front are in its `FINDINGS.md`.

## Proposed delta

- `ENDGAME.md`: new §3.14 with the closed gaps and the ones that remain open; §3.11 and §3.13
  refer to it; notes on the affected lines of §4-B and §4-D.
- `docs/RESEARCH-INDEX.md`: one line for this report.
- `AGENTS.md`: process limit across parallel fronts, because of the pagefile.
