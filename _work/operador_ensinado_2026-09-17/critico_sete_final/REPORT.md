# Adversarial critic — "sete_entrelacados" family (interweaving of the 7 password-level operands)

**Date:** 2026-09-17 · **Target of the critique:** the `familia3_entrelacamento` campaign (attacker) and the
partial critic `critico_familia3_entrelacamento` (died halfway; what was ready was reused and
rechecked). **Verdict: CONFIRMADO_NEGATIVO** (with a counting correction and an oracle
correction that hold for the whole repository).

Scripts: `solver/operador_ensinado_2026_09_17/critico_sete_final.py` (stages `verif`, `dedup`,
`retro`, `o5up`), `critico_sete_extra.py` (stages `cosmic`, `extra`),
`critico_sete_estatistica.py` (closed audit of the z), `critico_sete_analise_log.py`,
`critico_sete_janelas/` (Go scanner of 32 B windows on the TWO prize keys).

## Adversarial hypotheses (written before coding)

- **H1** — the "9.1 M materials" coverage is *distinct per task*, not global: the real number is smaller.
- **H2** — the z=+2.71 is a denominator artifact (the `G.unpad` rule accepts padding 1..16, so
  p = Σ 256⁻ʲ = 1/255, not 1/256); material duplicates only change the variance.
- **H3** — the attacker's oracle (`G.priv_hit`) tests **only** 1GSMG; the second prize address
  (17ucy, h160 `4bc46844…`) was never tested, neither by him nor by the kit.
- **H4** — with the declared gaps closed and all logged plaintexts re-scanned with the full
  oracle and both keys, the result remains 0.

All four were confirmed. H1 and H3 require correcting what he wrote; H2 and H4 confirm his
negative.

## Controls

- **Positive (at every step):** phase 2 opens with `sha256hex("causality")` under EVP-SHA256 →
  `The ironic 2name of the keymakers trying to protect`. EVP and unpad **reimplemented** here with
  pure `hashlib` — a kit bug does not pass at either end.
- **Interweaving reimplemented** (third independent implementation: the attacker used block
  slices, the previous critic `zip`, this one uses `zip_longest`), with self-test of `tranca`, of
  the inversion masks and of the known collisions (4320/2520/5040).
- **Oracle:** 32 B privkey → `1GSMG` (pubkey `04f4d1bb…`) **or** `17ucy` (h160 `4bc46844…`,
  compressed and uncompressed); plaintext with ≥85 % ASCII, plausible WIF/hex64, nested `Salted__`
  blob or EBCDIC cp273 signature ≥ 0.75. **Valid padding alone is noise** and does not count
  anywhere. Self-test with synthetic positives in both branches (known key placed as target) and
  rejection of 0 and of scalars ≥ n.
- **Go ↔ Python:** the Go scanner validates against coincurve values (`sha256("teste")`, key 1),
  checks that `h160(pubkey of the prize) == a9553269…` (the h160 of 1GSMG) and finds an embedded
  key in a direct and an inverted window in a synthetic buffer.

## 1. Reproduction by sample — and by a whole third of the campaign

| what | result |
|---|---|
| 10 sampled tasks (S0 k1 pad/trunc, k2 rev127 lo, rev45, rev100, S_todos_hash k3, S_p3_partes k4, S_joins_hash k2, S_url_hash k3, S_lastword_3 k4) | `n_pw` **and the set of `pt_sha`** identical to his log's — not only the counts (557,280 AES) |
| the 1,904 tasks, material count | 9,108,000, **zero** divergent tasks |
| **all 143,225 COSMIC cells of the 1,904 tasks, regenerated** | 36,432,000 AES; 143,225 paddings — exactly his; **zero** tasks with a divergent `pt_sha` set |
| log integrity | of his 428,706 records, the **285,481 non-truncated** ones (SMALL 142,606 + TAIL32 142,875) have `len` and `pt_sha` checking against the `hex`: **0 failures** |

**Fraction actually reproduced: 33.3 % of the 109.3 M decryptions byte for byte** (the whole
COSMIC arm, regenerated from scratch with its own EVP/AES), plus 10 complete tasks of the
SMALL/TAIL32 arms, plus the material count of 100 % of the tasks. I did not reproduce byte for
byte the SMALL/TAIL32 arms of the remaining 1,894 tasks — but they are fully logged and were
re-scanned (§6).

## 2. The global z of +2.71 is a denominator artifact — closed account

The `G.unpad` rule accepts a padding length from 1 to 16, so

    p = Σ_{j=1..16} 256^-j = (1 - 256^-16)/255 = 1/255 = 0.00392156862…  (and not 1/256 = 0.00390625)

| | value |
|---|---|
| expected under 1/255 | 428,611.8 |
| observed | 428,706 |
| deviation | **+94.2** (σ = 653.4) |
| **correct z** | **+0.144** |
| z under 1/256 (his) | +2.712 — pure denominator bias: **+2.568** |

The **padding-length histogram of his log decides by itself**, without running anything:

| padding | observed | expected (geometric) |
|---|---|---|
| 1 byte | 427,022 | 426,937.5 |
| 2 bytes | 1,676 | 1,667.7 |
| 3 bytes | 8 | 6.5 |

χ² = 0.40. The "excess" of 1,768.5 over n/256 is 1,674.3 of tail j≥2 + 94 of noise. No signal
remains.

**Duplicates explain nothing, and he had reported them as coverage.** The 9,108,000
distinct-per-task materials are **8,835,840 globally distinct** (inflation 1.0308): 70,560 appear
in 2 tasks, 40,320 in 3 and 40,320 in 4 (already tiny sets collapse `lo`≡`as`; sets of
equal-length wires collapse `pad`≡`trunc`). The effect is only on the variance —
Var = 12·p(1−p)·Σmᵢ², inflation 1.0952 — and the z corrected for duplicates is **+0.138**, still
null.

**Dependence between KDFs:** there is none. The 12 cells (3 blobs × 2 KDF × 2 forms) give
χ² = 13.43 with 11 df (**p = 0.27**), with expected 35,717.6 per cell. SHA256 and MD5 over the
same password produce independent keys; `raw` and `sha256hex` are different passwords. No cell
pulls the total.

**`printable` ceiling (exact binomial tail, p = 95/256 per byte):** among the 142,606 SMALL
records of 79 B, the largest k with expectation ≥ 1 is 49/79 = **0.620**; the observed 0.646
(51/79) has expectation 0.099 (≈ 9 % chance of appearing). In TAIL32, 0.633 has expectation 0.30.
That is: the ceiling he proposed (0.62–0.65) is right in magnitude, and the 12 plaintexts with
printable ≥ 0.60 are expected tail. In COSMIC, the 143,225 **whole** plaintexts (1,327 B) that I
regenerated have maximum printable **0.428** and maximum EBCDIC signature 0.196 — below the 0.436
ceiling he cited.

## 3. Oracle audit — one real failure

1. **The second prize address was never tested.** `G.priv_hit` → `oracles.check_privkey` compares
   against `PRIZE_ADDR` (1GSMG) and `TARGET_H160` = `a9553269…`, which is the h160 **of 1GSMG
   itself**. 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa (h160 `4bc46844…`, 3.751 BTC) is **outside** the
   kit's oracle. His whole privkey arm (2.11 M keys) covered only one of the two keys. I redid
   **9,108,000** scalars testing both: 0 hits. (He also did not scan privkey in k∈{3,4} nor in
   phase B: that gap disappears, because I tested the scalar of **every** material of the 1,904
   tasks.)
2. **A privkey inside the plaintext was never searched for.** `G.semantic` does not scan 32 B
   windows; the previous round's `v3_interleave.py` did. Closed here: 84.56 M windows (two byte
   orders, two keys) over the 983,620 logged plaintexts.
3. **The COSMIC log is truncated at 64 B** (143,225/143,225 records) when printable < 0.50 —
   hence no retroactive sweep over his file can see the whole COSMIC plaintext. It only closes by
   regenerating, which is what the `cosmic` stage does.
4. **Correct in what he stated:** the KDF (EVP-SHA256 primary, MD5 secondary), the salts of the
   three blobs, the positive control of phase 2, the per-task dedup, the structural trap
   `O3[:9] == O2` (collapse 5040→2520 in truncated mode, →4320 in padded) and the integrity
   asserts of the operands. `printable` as triage was never used as proof.

## 4. Operand set vs. the previous round — what is new coverage

- **Previous round-robin interweaving**
  (`_work/frontier_2026-09-17/rodada1_scripts/critic/v3_interleave.py`):
  9 roadmap/page tokens (`yellowblueprimes, matrixsumlist, lastwordsbeforearchichoice, yinyang,
  thispassword, enter, sha256, anstoo, ourfirsthintisyourlastcommand`), k=1, permutations of size
  2,3,4,5,7, only `zip_longest`, no inversion and no case. **Intersection with the atlas's 7:
  empty.** The attacker's claim is **correct** — verified element by element.
- **But** the frontier's "SEVEN INTERTWINED" campaign (`seven_intertwined.py`) used a pool of 16
  tokens that contains `causality` and `thematrixhasyou` — **2 of the 7** operands of the atlas.
  There the operation was concatenation / XOR of sha256 / chained sha256, **never interweaving**,
  and the other five operands (the 227 B and 62 B junctions, `theflowerblossoms…`, the URL,
  title+address) do not appear. So the line of `ENDGAME.md` §4-C ("seven intertwined …
  interwoven") did indeed block a family that had not been tested; the map correction he asked
  for proceeds, with this nuance.
- **Genuinely new coverage of this family:** interweaving of the *password-level* operands;
  blocks k = 2,3,4 (before only k=1); the 5040 complete orders of 7 (before subsets of a pool of
  9); truncate-at-shortest policy; inversion per operand; case; 28 set variants.

## 5. Declared gaps — what I completed

| declared gap | who closed | coverage | hits |
|---|---|---|---|
| (b) privkey arm only in k∈{1,2} of phase A | **this critic** | 9,108,000 scalars, **two keys** | 0 |
| (f) forms outside {raw, sha256hex} | previous critic (rechecked: log re-scanned here) | HEXUP, SHA2X2, RAW32 — 76.1 M AES, 298,283 pads | 0 |
| (c) k ≥ 5 | previous critic (idem) | k ∈ {5..9}, 65.4 M AES, 5.45 M privkeys, 256,631 pads | 0 |
| **(e) case outside {as is, lowercase}** | **this critic** | operand (5) **verbatim `THEMATRIXHASYOU`** (README l. 538 — the form the puzzle writes; his "as is" arm used lowercase, so this form never entered any material): phases A+B of S0, 520 tasks, 2,513,880 materials, **30.2 M AES**, 117,794 pads, privkey on both keys | 0 |
| full oracle on the whole COSMIC | **this critic** | 143,225 plaintexts of 1,327 B regenerated | 0 |

The piece chosen as most valuable was (e): the puzzle writes `THEMATRIXHASYOU` and
`GSMGIO5BTCPUZZLECHALLENGE…` in uppercase, and case is the only dimension in which the attacker
used an **edited** form of the operand instead of the verbatim one. It gave zero.

## 6. Re-scan of all paddings with the full oracle and both keys

| source | plaintexts | result |
|---|---|---|
| `familia3_entrelacamento/paddings.jsonl.gz` (attacker) | 428,706 | 0 |
| `critico_familia3.../pads_formas_novas.jsonl.gz` | 298,283 | 0 |
| `critico_familia3.../pads_k59.jsonl.gz` | 256,631 | 0 |
| **total** | **983,620** | **0 findings** |

84,562,790 windows of 32 B (two orders, two keys), plus hex64/WIF/`Salted__`/EBCDIC/ASCII≥85 %
on each plaintext; 0 integrity failures; maximum EBCDIC 0.48. 18 processes, 628 s.

The maximum `printable` of the re-scan, 0.672, **is an artifact of truncation**: the three maxima
per source (0.656 / 0.672 / 0.672) are all 64 B COSMIC prefixes, and the `printable` field of the
log itself shows that the corresponding **whole** plaintexts have 0.384 and 0.389 — common noise
of 1,327 B. As a 64 B prefix, 43/64 has tail 1.03·10⁻⁶ and expectation ≈ 0.44 over the ~430 k
COSMIC records of the three sources: exactly what chance delivers. No reading of "high printable"
survives when one looks at the whole plaintext.

Since COSMIC comes truncated in the log, the COSMIC arm was **regenerated** (143,225 whole
plaintexts) and swept separately, with the Go scanner (`critico_sete_janelas/`) over 371.5 M
windows.

## 7. What this negative does NOT close

The same as he declared, minus what fell above: non-round-robin interweaving (fixed schedule,
order by length, bit level); mixed-size blocks per wire; the 126 intermediate inversion masks
outside S0/k∈{1,2} (and, in S0, outside k∈{1,2}); sets of seven that depend on material not yet
decoded (`dbbi`, `faed`, the residue of 61 symbols); the reading in which "seven intertwined
passwords" describes the **structure** of the already-solved instead of an operation; the
interweaving as an intermediate step; anything outside
`openssl enc -aes-256-cbc -pass pass:` with EVP-SHA256/MD5. Nothing here touches the open lead of
`ENDGAME.md` §6.

## 8. Map recommendations (hold for every future campaign)

1. **Fix the padding expectation at Σ_{j=1..16} 256⁻ʲ = 1/255.** Against 1/256, every campaign
   with n ≳ 10⁸ is born with a fabricated z ≈ +2.6. (The attacker already pointed this out; here
   it is **proven** by the length histogram of his own log, not only by argument.)
2. **Fix `oracles.check_privkey` to test BOTH prize addresses.** While the kit only tests 1GSMG,
   every privkey arm of the repository covers half the target. (There is
   `solver/operador_ensinado_2026_09_17/oraculo_dois_alvos.py`, from another agent; the kit itself
   remains incomplete.)
3. **Report coverage globally distinct**, not distinct-per-task: here the difference was 3.1 %,
   but in families with more symmetry it can be large.
4. **Do not log truncated plaintext without storing how to regenerate it.** The 64 B of COSMIC
   cost a whole regeneration (36.4 M AES) to allow the retroactive sweep; the previous critic's
   logs (`pads_k59`) do not even record the set, so their COSMIC records are not regenerable.

## Final numbers

| | |
|---|---|
| verified materials (count) | 9,108,000 per task / **8,835,840 globally distinct** |
| AES reproduced byte for byte | **36,432,000** (the whole COSMIC) + 557,280 (10 tasks) |
| new AES of this critique | 30,166,560 (o5up verbatim) |
| privkeys tested on the **two** keys | 9,108,000 + 2,513,880 = **11,621,880** |
| windows of 32 B swept (two orders, two keys) | 84,562,790 (logs) + 371.5 M (regenerated COSMIC) |
| plaintexts re-scanned with the full oracle | 983,620 |
| **hard hits** | **0** |
