# Final critic — `matrixsumlist_rab` family (RAB operator: a1z26 → SUM | LIST)

**Date:** 2026-09-17 · **Script:** `solver/operador_ensinado_2026_09_17/critico_rab_final.py`
(`--demo` = self-check) · **Verdict: CONFIRMADO_NEGATIVO** (with two coverage corrections).

Audits the attack (`rab_a1z26.py`, report `ataque_rab.json`) and the two previous critics
(`critico_rab.py`; `critico_rab_a1z26.py` + `critico_rab_l83.py`, which died before the null of the
extension). It does not repeat what was already reproduced and verifiable — it checks and completes.

## Critic's hypotheses (falsifiable)

The agent's negative does not stand through one of these routes: **H1** inflated coverage; **H2** incomplete
oracle (only 1GSMG, never 17ucy); **H3** operator gap — the marker bits read as a **binary** number (everyone
read the bit string as decimal digits); **H4** the largest padding z is real and not look-elsewhere; **H5** the
extension of 219,630 passwords was left without a matched null.
Falsification: any hard hit. No route brought down the negative.

## Controls

- Phase 2 opens with `sha256hex("causality")` under EVP-SHA256 (`assert`, aborts if it fails).
- The **planted** key inverted at offset 13 is found by the two-target oracle; noise does not fire.
- The fast padding counter (only the last CBC block) reproduces `G.aes_try` **exactly** on 1,500 passwords
  (and 300 in `--demo`) before being used in the null.
- `H160_A = a9553269…` (1GSMG), `H160_B = 4bc46844…` (17ucy) checked by base58.

## Results

| Step | Measure | Result |
|---|---|---|
| H1 recount | 9,722 unique passwords, 10,994 privkeys, 58,332 decryptions, padding {44,33,32,51,37,33} | **matches byte for byte** his report |
| H2a privkeys | **253,159** unique keys of the 4 rounds × 2 addresses × comp/uncomp | **0 hits** |
| H2b re-scan | 7,578 records → **5,306 unique plaintexts**, **5,032,084** windows of 32 B in both orders + hex64/WIF, against the **two** h160s | **0 hits**; semantic 0, nested 0, EBCDIC≥0.75 0; printable max **0.557** |
| H3 binary bits | L83/L84 × polarity × order as binary integer: 56 passwords, 336 decryptions, 64 privkeys | 0 hard hits, 2 paddings (expected 0.2), 0 in the oracle |
| H4 look-elsewhere | 30 sub-families; z against the exact binomial p₀ = Σ₁¹⁶256⁻ᵏ ≈ 1/255 | max \|z\| = 2.23 (expected ~2.5 in 30 tests), Šidák p = **0.54** → noise |
| H5 extension null | 100 replicas × ~272 k passwords, shape preserved | z ∈ [−2.24, +0.52]; padding recount **identical** to his log |

## Errors found (none changes the verdict)

1. **Oracle blind to half the prize.** The agent declared "privkeys tested against the prize pubkey" —
   `G.priv_hit`/`fast_priv_scan`/`O.check_privkey` only compare against 1GSMG (`TARGET_H160`
   is the h160 of 1GSMG itself). `critico_rab.py` says "h160 of BOTH addresses" and calls
   `O.check_privkey`, which also only tests 1GSMG: his claim is **false**. Moreover
   `fast_priv_scan` scans only the forward order. Corrected here (253 k keys + 5.03 M windows, 0).
2. **"184 named objects" is an inflated count.** They are 168 text entries + 16 numeric ones, but the
   operator ignores case and non-letters: **152** distinct text objects (157 counting the `split`).
   "10 number→password forms" are **8** distinct (`zmethod` ≡ `be_bytes`, and the same pair under sha256).
   The number of **unique passwords (9,722) and privkeys (10,994) is correct** — the dedup saves the count.
3. **`bitsL83 = bitsL84` is false** (`rab_a1z26.py` l. 107, with an `assert` that merely restates its
   own premise). `BITS[83] = …0011`, proven in `solver/primos_2026_09_17/matrixsumlist_struct__msl_struct.py`.
   Hence the `yellowblueprimes` step entered the operator **only in the L84 segmentation**, with 2 of the 5
   color selections compatible. Already closed by `critico_rab_l83.py` (7,172 passwords, 0 hits),
   re-scanned here against both targets.
4. **Bits never read as binary** (only as decimal digits). Closed here: 0.
5. The previous critic's `critico.jsonl` has NULs at the start (concurrent truncation): the
   `repro`/`revarredura` events were lost and the `nulo_extensao` never ran. Both were reconstructed (H1, H5).
   **The file was not touched** (mtime/size before and after in `mtime_antes.txt`).

## Sustained real coverage

Verified union of the four rounds: **230,506 unique passwords** (the agent's set is a proper subset of
the two extensions) = **1,383,036 AES-256-CBC decryptions** (3 blobs × 2 KDF), **253,159
privkeys** against **two** addresses in comp+uncomp, **5,306 plaintexts** with valid padding
re-scanned in **5.03 M** windows of 32 B in both orders. Plus 56 passwords/64 privkeys of the binary
reading. **0 hard hits in everything.** Padding indistinguishable from 1/255 in 30 sub-families (Šidák 0.54).

## Out of scope (declared)

RAB(RAB(x)) chaining beyond the already-tested `z_method`; the number as a **parameter** (index,
transposition key, shift) instead of password material; non-contiguous groupings of the 23
words; the `dbbi`/`faed` residue as input (collides with ENDGAME §4B/§6); KDF/cipher outside
EVP-MD5/SHA256 + aes-256-cbc (ENDGAME §4D).
