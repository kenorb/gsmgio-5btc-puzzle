---
type: summary
date: 2026-12-12
status: living
topics:
  - salphaseion
  - door
  - dbbi
  - faed
  - blobs
aliases:
  - SalPhaseIon challenge summary
---

# GSMG SalPhaseIon — challenge summary

One-page map of the SalPhaseIon challenge: what the door is, what the page
contains, what decodes, what still stands, and where the audits landed.
Sources: [`salphaseion.ipynb`](../notebooks/salphaseion.ipynb) (the original decode
walkthrough), [`salphaseion-decode-notes-hossein.md`](salphaseion-decode-notes-hossein.md)
(the segmentation reorganization), the three audits below,
[`VERIFICATION.md`](../VERIFICATION.md) §3–§4/§21, and the hosting workspace's
`ANALYSIS.md` §5/§12.

## 1. What SalPhaseIon is

The stage after phase 3.2 in the community's numbering — the last named phase
before the endgame blobs. The creator called it out directly: **"Salph is the
last phase"** (2021-03-14) and, later, **"salphaseion is 100% solveable?" —
"Yes"** (2026). The name itself is a reading of the page's stream: the
community parses it as *Sal-Phase-I-on* ("Phase I" inside "Sal Phase I on" is
a 2025 solver reading; the record's own reading is the stage name the page's
markup and chat use).

## 2. Getting there — the door

- URL: `gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32`
- Access hash = `SHA256("GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe")`
  — the challenge string plus the prize address; the same relation the
  creator confirmed on-chain 2020-03-24 (1,000 sat to the address keyed by
  the prize address's own hash, OP_RETURN **"GSMG.io: do you beleive me you
  need it?"**).
- Dated trail: first mention 2020-06-07 · the page leak 2021-04-16
  (message-id-addressable) · the entry instructions 2021-05-06 ("hash the
  text on the image") · earliest archive capture 2023-05-31 (urlscan) /
  2023-06-01 (Wayback).

## 3. The page

Minimal markup (per the
[presentation-binding audit](GSMG_SALPHASEION_PRESENTATION_BINDING_AUDIT.md)):
two `H1`s and two textareas — SalPhaseIon and Cosmic Duality — both inline
`width: 100%; height: 200px`, no IDs/classes/rows/cols, body font Arial
only, Cloudflare beacon the sole external script.

- The **SalPhaseIon textarea** holds the whole challenge as one text node:
  **1,075 logical symbols**, each separated by exactly one ASCII space
  (2,149 source characters), **zero authored newlines**.
- The **Cosmic Duality textarea** is the control: 27 authored newlines, 28
  lines × 64 characters — the creator *did* author a fixed-column layout
  where one was intended. No such layout exists in SalPhaseIon.

## 4. The stream and its segments

The spaced stream segments into **thirteen authenticated segments** (twelve
known boundaries), all separated by the same single space — no
boundary-specific whitespace (presentation-binding audit). The community's
segmentation (hossein's notes §2):

| # | Segment | Status |
|---:|---|---|
| 1 | `dbbi…` (the DBBI head) | open — the creator-named "side quest" |
| 2 | `bihabebeih…` (78 symbols, a–i only) | open |
| 3 | binary `abba…` | ✅ `matrixsumlist` |
| 4 | `faed…` (the 570-symbol FAED body) | partial — `btcseed` prefix; odd/even substreams open |
| 5 | `z`-delimited a-i-o runs | ✅ `lastwordsbeforearchichoice` + `thispassword` |
| 6/9 | `shabef` (×2) | ✅ `sha256` |
| 7 | `ourfirsthintisyourlastcommand` | ✅ literal instruction |
| 8 | AES blob + binary `enter` | ✅ blob + `enter` |
| 10 | `anstoo` | ✅ high-confidence `secondanswer` |

## 5. What decodes (confirmed)

- **Binary (a=0, b=1, 8 per byte):** `matrixsumlist`, `enter`.
- **The a–i-o alphabet (a–i = 1–9, o = 0) → decimal → hex → ASCII:**
  `lastwordsbeforearchichoice`, `thispassword`.
- **`shabef` = sha256** (the literal prefix plus b=2, e=5, f=6) — the
  hashing instruction, repeated.
- **`our first hint is your last command`** — an instruction, not
  decoration: the stream's own last command is the password material.
- **`anstoo` → `ans too` → `secondanswer`** — the seventh token of the
  cosmic construction.

The notebook (`salphaseion.ipynb`) reproduces the binary and a-i-o decodes
cell by cell; hossein's notes add the segmentation discipline and the
`raw/` + `scripts/` + `results/` probe layout
(`scripts/salphaseion_unresolved_probe.py`).

## 6. What stands (open)

1. **DBBI** (the head segment) and **FAED** (the 570-symbol body) — the
   creator-named *"side quest"* (2025-04-28): still unread. The record's
   Bifid reading (keyed square `DBIFHCEG`, period 570) yields the
   256-symbol object; the full-period Bifid route yields the `btcseed…`
   stream (reproduced and pinned — see the
   [completion plan](GSMG_SALPHASEION_COMPLETION_PLAN.md), which also
   corrects hossein's odd/even split: **even = b/c/d-e only (281, IC 0.256 ≈
   uniform base-4), odd = broad (282)** — and resolves the "91-char block"
   naming: it is S01+S02, the 91-symbol a-i pair, length-matching the VIC
   message exactly).
2. **The 91-char block** — three decodes (base-10→hex, base-9+affine,
   direct hex pairs) give ≤72 % printable noise.
3. **The two AES blobs** — see §7.
4. **The route question** — whether SalPhaseIon is the main line or a
   branch. A 2025 solver hypothesis ("a work around for those that couldn't
   continue from phase3.2") frames it as a bypass; unverified, no creator
   attribution — adjacent to the open provenance question of whether any
   stage sits between 3.2 and SalPhaseIon.

## 7. The two blobs

- **The small SalPhaseIon blob** (80-byte lock #1): 96-byte base64
  `Salted__` block, salt `3ab585348552415d` — in-tree as
  [`salphaselon_aes.txt`](../assets/salphaseion-assets/salphaselon_aes.txt) (= `salphaselon_blob.txt`).
  **OPEN** under the reproduced MD5 chain: password = the five raw tokens
  (`matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist`,
  EVP-MD5) → **Chain1**, 79 bytes of high-entropy key material.
- **The large "Dualite" blob**: **OPEN** via the seven-token construction
  (the XOR of the SHA-256 digests of `matrixsumlist, enter,
  lastwordsbeforearchichoicethispassword, matrixsumlist, yourlastcommand,
  secondanswer`) → **1,327 bytes** — whose 103×103 matrix step yields the
  half/better-half checkpoint keys.
- **The catch** (VERIFICATION §3–§4): both locks open, the chain reproduces
  end to end — and **no chain value matches any puzzle-owned address**. The
  checkpoint addresses are solver-funded; the prize address never moved.
  The derivation class (EVP-MD5) is the one the certified oracle proves
  wrong on every blob with a known password — the recipe is recorded so the
  negative stays reproducible.

## 8. What the audits rule out

- **Presentation** ([binding audit](GSMG_SALPHASEION_PRESENTATION_BINDING_AUDIT.md)):
  no DBBI/FAED or FAED/`thispassword` binding from markup, grouping, color
  or source formatting — the page-order relation stays valid but cannot be
  upgraded into a decoder selector.
- **Responsive wrapping** ([wrap audit](GSMG_SALPHASEION_RESPONSIVE_WRAP_AUDIT.md)):
  the historical 45-column screenshot is real but community-viewport
  evidence; the complete 20–100 vertical/diagonal macro-vocabulary family
  is empty (p = 1.0). No decoder authorized.
- **Archives** ([urlscan history audit](GSMG_SALPHASEION_URLSCAN_HISTORY_AUDIT.md)):
  16 successful capture events (5 Wayback + 11 urlscan, 2023-05-31 →
  2026-04-05) carry exactly the five pinned page variants — no new content,
  no escape-pair selector; the gap stays parked.

## 9. Creator statements touching SalPhaseIon

- **"do you beleive me you need it?"** — the on-chain confirmation of the
  access-hash relation (2020-03-24).
- **"Salph is the last phase"** (2021-03-14); the entry instructions
  (2021-05-06): "hash the text on the image"; "spelling errors are not
  significant" (2021-03-01).
- **"salphaseion is 100% solveable?" — "Yes"**; and **"once we got to salph,
  the internet is no longer required"** (2023-11-24) — the endgame continues
  off-internet.
- The creator has been silent since 2026-07-16.

## 10. Public footprint (forums)

A 2026-12 case-insensitive survey for the token in every separator spelling:
**Bitcointalk — zero mentions**; **Reddit — five comments** (2023–2025, the
main r/bitcoinpuzzles thread and a r/codes help thread), quoting the door
hash and the blob (one transcription matches the authenticated reassembly
exactly) but adding no decode. Details in the hosting workspace's `ANALYSIS.md` (outside this repository)
§12.

## 11. File map

| File | What it is |
|---|---|
| [`salphaseion.ipynb`](../notebooks/salphaseion.ipynb) | the original decode walkthrough (binary + a-i-o cells, the page screenshot attachment) |
| [`assets/salphaseion-assets/salphaseion.png`](../assets/salphaseion-assets/salphaseion.png) / [`assets/salphaseion-assets/`](../assets/salphaseion-assets/) | the page image material |
| [`salphaselon_aes.txt`](../assets/salphaseion-assets/salphaselon_aes.txt) / [`salphaselon_blob.txt`](../assets/salphaseion-assets/salphaselon_blob.txt) | the small blob (identical copies) |
| [`salphaseion-decode-notes-hossein.md`](salphaseion-decode-notes-hossein.md) | the segmentation notes + the external-mentions survey |
| [`assets/salphaseion-assets/Salphaseion_decode_raw.txt`](../assets/salphaseion-assets/Salphaseion_decode_raw.txt) | the raw spaced stream (the community's annotated decode working file) |
| [`scripts/salphaseion_unresolved_probe.py`](../scripts/salphaseion_unresolved_probe.py) + `results/` | the unresolved-section probe and its outputs |
| the three audits (§8) | presentation / responsive-wrap / archive-capture verdicts |
| [`GSMG_SALPHASEION_COMPLETION_PLAN.md`](GSMG_SALPHASEION_COMPLETION_PLAN.md) | the open-parts map, the tree's clues, the probe scripts and the completion path |
| [`GSMG_SALPHASEION_CHAIN_ROUTE_2026_07_12.md`](GSMG_SALPHASEION_CHAIN_ROUTE_2026_07_12.md) | hossein2002426's reproducible dbbi/faed triangle route (AFFECTTHISB → HILLONE → ASKHSKEY → SPACE → COMPS → WITVEEN) with its bounded negatives — a route claim, not a key |
