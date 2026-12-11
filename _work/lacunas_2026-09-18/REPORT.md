# Gaps of 18/09: EBCDIC by codepoints, split re-collection, N−k negation and orphan layers C/D

**State: completed; puzzle unsolved.** No key of either target, no readable text and
no opening. Coordinator: Claude Code, branch `claude/lacunas-2026-09-18`. Contract in
[`spec.json`](spec.json).

## Why there was a campaign

The swarm of 18/09 (`ENDGAME.md` §3.14) closed the reproduced gaps and left four
cheap coverage gaps declared. Rule 3 admits a "reproduced coverage gap", and each item below
closes one of them. None started from new creator input, and the prior of all is low: the goal is
to take those lines off the open list, not to chase a clue.

## Results

| Item | Gap | Covered set | Result |
|---|---|---|---|
| 6 | `ebcdic_codepoints.cjs` used the wrong EBCDIC-direction repertoire | 26,127,728 cases (those of 16/09) in the authentic 3.2 repertoire | 45 segmentable cases, 58,232,392 paths; no path exceeds 52 % of letters and space |
| 7 | the §3.11 re-collection lost lines to `str.splitlines()` | 1,723 recovered contents, 1,441,760 raw32 windows BE+LE and the 7 views | 0 hits; 11 signals, all 32 B materials without text |
| 8 | N−k negation against `17ucy` on the `.cjs` and `prime_host` families | 11,188,119 scalars of the 17 `retro_17ucy` sources, as k and N−k | 0 hits in 44,752,476 h160s |
| 9C | layer C of the orphan corpus (15 other ciphers) without `17ucy` and without LE | 330,037 contents, 305,725,358 raw32 windows BE+LE and the 7 views | 0 hits, 0 signals |
| 9D | layer D (block montages) without `17ucy` and without LE | 797,172 survivors, 12,754,752 montages, 339,511,437 unique windows in BE and LE | 0 hits; counts equal to 17/09's |

In total, 997,378,111 curve multiplications against both targets (the N−k ones come from the same
multiplication of k), with no key, and no readable text in the EBCDIC reading.

## Item 6: EBCDIC by decimal codepoints, authentic direction

**Hypothesis.** `dbbi` or `faed`, original or inverted, are the concatenation of the decimal codepoints
(minimal or with 3 digits) of the bytes of a text stored as in phase 3.2: byte `b` enters if
`latin1(b).encode('cp273')` is ASCII 32–126, TAB, LF or CR. The alphabet and the zeroable letters are those
of the 16/09 search (9! bijections with one zeroable letter; literal alphabet with up to two).

**How it ran.** The historical scripts `solver/ebcdic_codepoints.cjs` and
`solver/verify_ebcdic_codepoints.cjs` ran unedited, byte for byte equal to the hashes of the 16/09 report. A preloaded module ([`ebcdic_inverso_patch.cjs`](../../solver/lacunas_2026_09_18/ebcdic_inverso_patch.cjs))
hands them the inverse table and redirects the outputs. The resulting repertoire has 98 bytes, is
identical to the one derived by Python's `cp273` codec and contains the 1,539 bytes of the Beaufort segment of
3.2; only 43 bytes are common with the old repertoire.

**Result.** Unlike the old direction, the inverse accepts complete segmentations: 45 cases,
all in `dbbi` with minimal codepoints (18 in the published order, 27 inverted), totaling 58,232,392
paths. Accepting only means the digits split into repertoire codepoints; the inverse
repertoire includes many small bytes (4, 5, 6, 7…) whose ASCII image is punctuation, and the texts come out
with 60 % punctuation. Six cases exceed the searcher's limit of 100 thousand enumerated texts, so
the conclusion does not come from a sample:

- [`ebcdic_inverso_verifica.cjs`](../../solver/lacunas_2026_09_18/ebcdic_inverso_verifica.cjs)
  recounts the accepted ones with the historical verifier's `accepts()` (DP over word boundaries,
  independent of the searcher's automaton): the same 45 mappings, group by group, over the 26,127,728
  cases.
- [`ebcdic_inverso_legivel.py`](../../solver/lacunas_2026_09_18/ebcdic_inverso_legivel.py)
  rebuilds each case's graph in Python, checks the path count against the searcher's (45/45 equal) and computes, by Dinkelbach over the DAG, the **exact maximum** fraction of good characters among
  **all** paths:

| Class | Characters | Maximum fraction over the 58.2 M paths |
|---|---|---|
| words | letters and space | 0.522 |
| password | letters and digits (hex64, WIF, base58, base64 without signs) | 0.576 |
| prose | letters, space, line breaks and `.,;:'"!?-()` | 0.839 (the best path is loose punctuation: `/.~onk.-y .-.-Y^mm…`) |

English prose exceeds 0.95 in letters and space, and a hex or WIF password has fraction 1. The planted
controls (prose text, words-only phrase and hex, encoded in the same direction and mapped by
bijection with alias) come out with fraction 1 in their respective classes.

**Inference.** The reading "dbbi/faed = concatenated decimal codepoints of an EBCDIC text" is
excluded in the authentic direction too, for the 16/09 set. With that, the three decimal readings
of 16/09 are covered in both directions (the full-integer one was redone in §3.14).

**Limits.** The same as 16/09: other code widths, separators, skipped symbols,
transpositions, characters outside ASCII, three or more zeroable letters in the literal alphabet and two
with bijection. No password was tested in AES: with no readable text, there is no password candidate.

## Item 7: contents lost to `splitlines()`

**Bug.** `retro_dois_alvos.collect()` split each `.jsonl` with `str.splitlines()`, which also breaks
at `\x85`, U+2028 and U+2029. The logs are written with `ensure_ascii=False`, so those characters appear
raw inside the strings, and the fragment fell into the silent `except`. There are 7,279 lines in 32 files of the
main checkout, almost all logs of 02/09 (`b3x3_run_screen_only`, `symbol_map_variants`,
`zeroed_primes`) and of the 17/09 rounds. **Fix:** `collect()` now uses `split("\n")`
([retro_dois_alvos.py](../../solver/operador_ensinado_2026_09_17/retro_dois_alvos.py)).

**Sweep.** [`splitlines.py`](../../solver/lacunas_2026_09_18/splitlines.py) runs the old collection
(the code of commit `2a535c6`, via `git show`) and the fixed one over the main checkout: 837,728
against 839,451 contents, 1,723 only in the fixed one and none only in the old one. The swarm's reviewer counted
772 with the checkout state at the time of §3.11; today there are more files. Of the 1,723, 814 were in the
§3.12/§3.13 corpora and **909 had never been swept**. The 1,723 went through the `orfaos_temp`
front's sweep: raw32 BE and LE at every offset against both targets (1,441,760 windows) and the 7
views (original, reverse and direct cp273, UTF-16 LE/BE @0/@1), with hex64 at every nibble, WIF with
checksum, semantics, nested blob and ASCII ≥ 48 B. **0 hits** and no hex64 or WIF. The 11 signals
are 32 B materials with bytes between 0x0d and 0x63, which pass the 85 % printable threshold without
forming text; since they are 32 B, they were also tested as keys, with no hit.

**Controls.** A synthetic line with `\x85` and U+2028 vanishes in the old collection and appears in the fixed one;
the planted raw32 (24 cases) goes through the same `trabalhar()`; the two h160s are those of the addresses.

**Left out.** `familia4_codecs.py` and `critico_familia4_codecs.py` collect with the same pattern; their
campaigns are closed and were not redone, so those 1,723 contents also stayed outside the family 4
codecs. `scan.ler_retro` of the `lacuna_cp273_utf16` front keeps the bug on purpose,
because it is the faithful copy that reconciles the historical numbers.

## Item 8: N−k negation

**Hypothesis.** N−k of some scalar already generated by the 17 `retro_17ucy` sources is the key of one of the
targets. The `.cjs` families and `prime_host` compared only the x coordinate with `1GSMG`, which covered k and
N−k; `retro_17ucy` tested only k against `17ucy`.

**How it ran.** [`negacao.py`](../../solver/lacunas_2026_09_18/negacao.py) imports `retro.py` without
editing it and swaps only `varrer`. The pubkey of N−k is the negated point (x, p−y): swapped compressed prefix
and y → p−y, with no second curve multiplication. The 17 sources regenerated exactly the same streams
as `retro_17ucy` (the 17 `sha256_fluxo_ordenado` equal), and each of the 11,188,119 valid scalars
was tested as k and as N−k, in both pubkey forms, against both targets: 44,752,476 h160s,
**0 hits**, in 192 s with 4 processes.

**Controls.** The negation formula matches `coincurve(N−k)` on 2,000 random scalars. In each
source, inside the child process, the h160 of N−k of a scalar of the stream itself is planted and must be
found by the N−k side in both forms; each child returns the proof that the patch was active. The two
k plantings and the `python-ecdsa` sample of `retro.py` passed. The `brainwallet_inline` source already
stores k and N−k; for it the k plantings only count on the k side.

## Item 9: layers C and D of the orphan corpus

The sources are in the scratchpad of session `bd1a3ae7`, in `%TEMP%`. The `orfaos_temp` front of the swarm
swept layers A and B and left C and D out, because their premises (other ciphers, blocks
out of order) are refuted in §4-D. At the time, C and D had only been seen against `1GSMG`, in BE
and the uncompressed pubkey. [`orfaos_cd.py`](../../solver/lacunas_2026_09_18/orfaos_cd.py) closes both against both targets, in BE and LE, in both pubkey forms.

**Layer D: block montages.** The 17/09 `montagem_ct` attack tested the corpus of 1,272,149
forms against all orders of the 5 blocks of SMALL and TAIL32. Each of the 797,172 padding survivors stores
`D_hex` (the 5 blocks decrypted in ECB) and `iv_hex`, and the 16 compatible montages are
rebuilt with XOR alone, with the functions copied from `montage_attack.py`. Every unique 32 B window of
each survivor was checked as key in BE and LE: 339,511,437 windows, 679,022,874
curve multiplications, **0 hits**, in 74 min with 10 processes.

Reconciliation with the historical `montage_summary.json`: 797,172 survivors, 12,754,752 montages and
339,511,437 unique windows, all three equal; and the `best` montage of each of the 797,172 survivors
was redone identical, byte for byte, to the `plain_hex` recorded at the time. Controls through the same functions as
the sweep: no hit before planting; with the h160 of one real window planted in BE (compressed pubkey)
and that of another in LE (uncompressed), only those two come back; 200 windows checked with `python-ecdsa`
with no divergence; the 10 children see exactly the two real targets. The semantic signals of the
montages (text, nested blob, hex64 and WIF) do not depend on the target and had already been measured on 17/09;
the cp273 and UTF-16 views were not applied to the montages.

**Layer C: other ciphers.** In the 20 files of `premissa_cifra`, the `orfaos_temp` front's extraction
(same `*hex*` fields, same exclusions) finds 330,613 fields outside `aes-256-cbc`: 329,495 from 11
ciphers with padding (aes-128/192-cbc, aes-256-ecb, camellia-256-cbc, sm4, idea, seed, des-ede3, bf,
cast5, rc2) and 1,118 from 4 stream modes (aes-256-cfb/ctr/ofb, chacha20). There are 330,037 unique contents
(163,093,826 B; 79 B of SMALL and 1,327 B of COSMIC). All went through the same `orfaos.trabalhar()`
of layers A+B: 305,725,358 raw32 windows BE+LE against both targets, **0 hits**; in the 7 views,
no hex64, no WIF and no signal (text, nested blob, EBCDIC signature or ASCII ≥ 48 B).
It took 22 min with 10 processes. Controls: raw32 planted in 24 cases through `trabalhar()` itself, the
two h160s checked by base58check and the 10 children with exactly the two real targets.

**Inference.** With C and D, the whole orphan corpus of 17/09 (layers A through D) is covered against both
targets, in both byte orders; A, B and C also in the cp273 and UTF-16 views.

## What remains open

- stream modes, with about 14.2 billion windows (§3.13);
- raw32 without unpad of the 1.27 M-form corpus on SMALL/TAIL32 (~499 M checks);
- the family 4 codecs over the 1,723 contents of item 7;
- the cp273 and UTF-16 views over the 12.75 M montages of layer D;
- what was already outside the 16/09 scope in item 6.

The orphan corpus sources remain only in `%TEMP%` (scratchpad of session `bd1a3ae7`, 1.2 GB).

## Reproduction

```text
node -r ./solver/lacunas_2026_09_18/ebcdic_inverso_patch.cjs solver/ebcdic_codepoints.cjs
node -r ./solver/lacunas_2026_09_18/ebcdic_inverso_patch.cjs solver/lacunas_2026_09_18/ebcdic_inverso_verifica.cjs
python solver/lacunas_2026_09_18/ebcdic_inverso_legivel.py
python solver/lacunas_2026_09_18/splitlines.py
python solver/lacunas_2026_09_18/negacao.py
python solver/lacunas_2026_09_18/orfaos_cd.py --camada D --workers 10
python solver/lacunas_2026_09_18/orfaos_cd.py --camada C --workers 10
```

The `summary_completo.json` of item 6 (122.6 MB, with the 985,288 enumerated texts) stays local; the
versioned `summary.json` carries its sha256. Kit `gsmg_common.py` with sha256 `3810cbaf…1e67`, HEAD
`2a535c6`. The script hashes are in each `summary`.
