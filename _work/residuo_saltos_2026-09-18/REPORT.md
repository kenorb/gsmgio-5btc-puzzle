# The residue as a selection: jumps over `faed`

**Status: negative, with exhaustive coverage of the declared space.** No opening, no key,
no text.

## Why this hypothesis

The residue's **textual** readings are exhausted: `a1z26` under all 3.628.800 bijections and all
paths (PRs #15, #16), decimal ASCII under all bijections (PR #15), the `To_Base(16)` of the page
(PR #7), the residue as the list of the 28 sums, and the 512 "zeroed out" subsets (PR #8).

What remained was the hypothesis that never had a grammar to enumerate: **the residue may not
encode language**. If it is not text, the next natural reading is **selection** — and here there is
an algebraic cap nobody had used.

## The cap

The sum of the residue's values (`a=1…i=9`) is **341** in L84 and **336** in L83. Both **fit within the 570
symbols of `faed`**. So the residue can be read as a sequence of **jumps** that picks 61 (or
60) positions in `faed` *without wrapping around* — and the initial offset admits only **230** values in L84 and
**235** in L83.

This makes the space small and closed, instead of an open family.

## Coverage

4 residues (L84 and L83, each direct and reversed) × 2 anchors (the symbol **before** or **after**
each jump) × 2 directions (forward and backward) × **all** the offsets that keep the path within
`faed`: **3.712 selections**, all distinct.

Each selection returns ~60 symbols of `faed`, tested in three ways:

| test | coverage | result |
|---|---|---|
| Text (`clean_scorer`) | 3.712 materials | best **−6,516** (real English: −3,679) |
| Key (sha256 of the material, 2 targets, pubkey comp. and not) | 3.712 | **0 hits** |
| Password (`raw` and `sha256hex`, 3 blobs × 2 KDF) | 7.424 passwords, **44.544 AES** | **0 candidates** |

Paddings: 167 observed against 174,68 expected — **z = −0,58**, noise.

**Controls.** The jump rule is reproduced on a known case (jumps `[3,1,4]` over `faed` from
offset 0 return `dgd`); and phase 2 opens with `sha256hex("causality")` through the same code path
as the executor.

## Scope

It closes the reading of the residue as **additive jumps over `faed`**, across all anchors, directions and
offsets — by exhaustion of the space, not by sample.

It does not close: jumps with another symbol→value mapping (here `a=1…i=9` holds), jumps over another field
(`dbbi` has 91 symbols, so 341 would wrap around — that is another hypothesis, with wrap), selection by
mask instead of jump, nor the residue as a parameter instead of a selector.

The point that stands: the hypothesis "the residue is not language" remains alive, and this was its first
concrete instance to be tested and discarded.

## Continuations: wrap on `dbbi`, pairs on grids and bijection

The four continuations declared above were attacked
([`seletor_grades.json`](seletor_grades.json)). One died by the cap alone, two were closed by
exhaustion and the fourth enters as a declared sample.

### (A) `dbbi` as a pair grid: impossible, without running anything

Reading L83 as 30 pairs `(linha, coluna)` over `dbbi` (7×13): the residue has value **9** at **both**
position parities, and `dbbi` has only **7 rows**. Neither of the two orders works. Discarded
by pure algebraic cap.

### (B) and (C): closed by exhaustion

| instance | coverage |
|---|---|
| Jumps over `dbbi` (91) **with wrap** | 91 offsets × 4 residues × 2 anchors × 2 directions = **1.456** |
| Pairs `(linha, coluna)` on `faed` (15×38) and on the matrix (14×14) | orders `lc`/`cl`, bases 0 and 1, 4 residues |

Together: **1.480 distinct materials**.

| test | result |
|---|---|
| Text | best **−6,328** (real English −3,679) |
| Key (sha256, two targets) | **0 hits** |
| Password (`raw` + `sha256hex`, 3 blobs × 2 KDF) | 2.960 passwords, **17.760 AES**, **0 candidates** |

Paddings: 82 against 69,65 expected — **z = +1,48**, within noise.

### (D) Jumps with arbitrary bijection: declared sample

Here the cap works against closing: the sum of the jumps ranges from **233 to 377** depending on the
bijections, and therefore **always** fits within the 570 of `faed`. No bijection is eliminated by
length, and the space is `9! × offsets × 16` — too large to sweep with AES.

Sample of **199.951 materials**: best score **−6,014**, **0 key hits**. Declared as a
sample, **not** exhaustive.

### Where the "not language" hypothesis stands

| instance | status |
|---|---|
| additive jumps over `faed` (no wrap) | closed (previous section) |
| jumps over `dbbi` with wrap | **closed** |
| pairs on `faed` and on the matrix | **closed** |
| `dbbi` as a pair grid | **impossible by cap** |
| jumps with arbitrary bijection | **sampled** |
| residue as *parameter* (not selector) | **open** |

None of the tested selection readings produces text, key or opening. The best score of all of them
sits around −6, against −3,7 for real English — the same distance as the identity reading.
