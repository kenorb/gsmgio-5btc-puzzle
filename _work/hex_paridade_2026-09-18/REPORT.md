# Odd hex: leading zero × CyberChef's From Hex — and two negative fronts

**State: real bug, narrow scope; negatives.** Result of an independent continuation. What the
coordinator verified is marked as such; the rest is accepted from the report (the ZIPs of those three deliverables
are not in the checkout).

## 1. The defect — verified

`solver/lacunas_2026_09_18/residuo_leituras.py` claimed to implement the page's method as
`Substitute → To_Base(16) → From_Hex` from CyberChef. With odd-length hex, the code prepends a
**leading zero**; CyberChef reads **pairs from the start** and interprets the last digit alone.

| hex | leading zero | CyberChef |
|---|---|---|
| `123` | `01 23` | `12 03` |

**Checked by the coordinator:**

- in the current CyberChef source (`src/core/lib/Hex.mjs`, `fromHex`: `substr(j, byteLen)` with
  `j += 2` from 0). The deliverable says it also checked the 09/07/2019 version; I did not redo that part;
- the **kit has the same pattern**: `G.z_method` (`gsmg_common.py`), and about 40 historical scripts (`.py`
  and `.cjs`) repeat `if len(h) % 2: h = "0" + h`. The deliverable said it had not verified whether the problem went
  beyond one script; it does;
- the deliverable's numbers, reproduced by `solver/lacunas_2026_09_18/hex_paridade.py`: L84 residue without
  zeroing → hex of **51** digits, `03 17 80…` against `31 78 07…`; across the 4,096 configurations (L83, L84,
  `dbbi`, `faed` × 2 directions × 512 zeroed subsets), **1,767** diverge.

The two controls of the script (`lastwordsbeforearchichoice`, `thispassword`) did not see the difference because
they have even-length hex. The docstrings were fixed (script, sibling `residuo_zerados.py` and kit) **without changing the
behavior**, so that the historical campaigns remain reproducible.

## 2. Why the scope is narrow — the parity

The verification script demonstrates (with asserts) a fact that bounds the defect:

1. **Printable text always yields even hex.** Every printable byte is in `0x20–0x7E`, so the first
   nibble is ≥ 2 and the integer loses no digit. In that case the two conventions return **the same** text.
2. **The 1,767 divergences are exactly the configurations with odd hex** (the 8 remaining odd-hex ones
   are `n = 0`, hex `"0"`, equal under both).
3. **If the creator encoded raw bytes** starting with `0x0N`, the hex comes out odd and **only the leading
   zero** returns the original bytes; CyberChef shuffles them.

Consequence: in the hypotheses where the creator **encoded** something (text or bytes) by the page's method,
the leading zero is the correct inverse and **no historical test lost coverage**. The CyberChef
reading only matters if the password is **defined** as CyberChef's output for a decimal the creator did not
obtain from bytes. It is a legitimate hypothesis within rule 4, but with low priority.

**Useful corollary:** under a hypothesis "this is text encoded by the page's method", odd hex already
**excludes** the configuration, under either convention. It serves as a filter before spending AES.

## 3. The CyberChef reading tested (accepted from the report)

On the 1,767 divergent configurations, the same letters kept at a=1…i=9: **3,296** passwords absent from the
previous set and from the other front of the same round, × 3 blobs × 2 KDF = **19,776** AES, **0**
openings. All decryptions checked byte for byte with OpenSSL's native EVP; the 4,096 conversions
reproduced in JavaScript, with 4,368 short-hex controls.

## 4. `faed` as 95 colors on the matrix (accepted from the report)

`570 = 95 × 6`, and the matrix has **95** zero cells (checked: 196 − 101). Six digits per cell
form an RGB color; the row or column sums become password material. Unlike the previous
construction (the 91 symbols of `dbbi` on the 91 zeros of the URL excerpt): here `faed` enters and the four central
zeros. The size equality allows the assembly, it does not prove intent, and `a–i` covers only 9 of the 16
hex digits, which weighs against "color" as a natural reading.

720 configurations (consecutive or per-channel grouping, 8 fill orders, 3 treatments of the
remaining cells, 10 letter maps with no zeroing or with one letter zeroed) → **109,440** passwords →
**656,640** AES, **0**. Check: independent reconstruction of the 720 matrices and 57,600 serializations;
second path of the EVP on a sample of 330.

## 5. The outputs of these two fronts without padding filter (accepted from the report)

The 676,416 AES outputs (SMALL, TAIL32, COSMIC; SHA256 and MD5) were regenerated **without discarding anything** and
swept at every 32-byte window, BE and LE, compressed and uncompressed pubkey, each target separately:
**629,066,880** checks, **0**. The real increment over the plaintext sweep is 626,718,736
(626,713,532 on the 673,822 outputs with invalid padding + 5,204 windows crossing the removed padding).
Hashes of the regenerated corpus identical to the previous round's; 16 planted keys recovered; 84 batches
reconciled. **Declared limit:** the audit checked the whole coverage, but did not redo the 629 M
curve operations on a second implementation.

## Totals

| Front | Passwords | AES | unfiltered raw32 | Result |
|---|---|---|---|---|
| CyberChef reading (odd hex) | 3,296 | 19,776 | 18,391,680 | 0 |
| `faed` as 95 colors | 109,440 | 656,640 | 610,675,200 | 0 |

## What stays out

Other letter→digit maps, zeroing by occurrence, different compositions; the raw32 was only over this
corpus. Nothing here chooses between L83 and L84 nor defines `matrixsumlist`.
