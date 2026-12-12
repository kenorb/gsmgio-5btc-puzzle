# GSMG First-Piece — the image record (`assets/phase0-assets/puzzle.png`)

The family root for the puzzle's main image: identity, structure, every
code it hides (with the verification status), the audit index, and the open
gaps. The per-experiment audits live in their own `GSMG_FIRST_PIECE_*.md`
pages — this file is the single entry point.

## 1. Identity and provenance

| Property | Value |
|---|---|
| Dimensions | 1048 × 1556 (the top 1048×1048 = the 14×14 grid; the bottom banner = logo + title + QR + address text) |
| Size | 29,931 bytes |
| SHA-256 | `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830` |
| PNG chunks | `IHDR, sRGB, gAMA, pHYs, IDAT, IEND` — no tEXt/EXIF, no palette (color type 6, RGBA), all CRCs valid, **0 bytes after IEND** |
| Canonical copies | the repo root `assets/phase0-assets/puzzle.png` (restored to the authenticated bytes 2026-12-11), the live `https://gsmg.io/puzzle` fetch (**byte-identical**, the site still serves the original), and the audit's authenticated Stage-0 copy |
| Derivatives (not canonical) | the ImgBot re-compression (22,774 B, git `e00d1f2`), the 2025-12-22 ImageMagick re-encode (carries `tEXt` date stamps) — both visually identical, neither is evidence |
| Companion asset | the 350×350 rabbit-grid asset, SHA-256 `5e8d84b8…` (used by the first-piece reconstruction) |

The live URL still serving the original image matters: the rest of the domain
is a catch-all funds portal, but `/puzzle` (lowercase) has kept the original
bytes.

## 2. Structure

- **The grid**: 14×14 cells of ~74.86 px. Centre-sampled census:
  **BLACK 87 / WHITE 85 / BLUE 15 / YELLOW 9** (196 cells; matches the
  #106 audit's 87/85 with the rabbit-overlap cell resolved).
- **The rabbit**: drawn over the centre cells (white body, black outline) —
  the "follow the white rabbit" marker.
- **The banner**: the GSMG hex logo, "GSMG.IO 5 BTC PUZZLE CHALLENGE", the QR
  code, the prize address as text.

## 3. The codes in the image (all verified)

### 3.1 The spiral read — the phase-1 URL (the main code)

Read the 196 cells in a **down-first counterclockwise spiral** from top-left;
black/blue = 1, white/yellow = 0. The first 192 bits = 24 ASCII bytes:

> `gsmg.io/theseedisplanted`

The creator's own name for the mechanism: **"chaos pixels"** (2019-04-20).
Re-verified 2026-12-11 from the canonical bytes. The spiral-variant space
(other starts/directions/turns) is closed: `GSMG_FIRST_PIECE_SPIRAL_VARIANT_COMPARISON.md`,
`GSMG_FIRST_PIECE_ULAM_SPIRAL_AUDIT.md`, `GSMG_FIRST_PIECE_BORDER_RASTER_SCAN_AUDIT.md`
(no side-based reading rivals the spiral).

### 3.2 The coloured cells — the URL's LSB layer

All **24 coloured cells sit at spiral positions ≡ 7 (mod 8)** — the LSB
position of each of the 24 URL characters — and **blue = LSB 1, yellow =
LSB 0, 24/24** (re-verified 2026-12-11). Consequences:

- The colour layer carries **zero information beyond the URL**: the LSB of
  each character is already in the binary the grid spells.
- The numerology family built on the counts (blue 15 / yellow 9 → primes
  17/41 → Decentraland `(-41,-17)`; the 484/479 consecutive-prime balance;
  the zero-5; the `PRIVATEKEY` offset at 479) is **arithmetically exact and
  URL-determined** — closed as signal (`VERIFICATION.md` §11/§12).
- The colour reconstruction stands as the creator's own wordplay:
  `yellowblueprime` — blue=1 polarity spells `0xF73D92` = RGB(247,61,146)
  (rose-pink — "Roses are White but often Red"), yellow=1 spells 574061
  (**prime**). `GSMG_FIRST_PIECE_COLOR_RECONSTRUCTION.md`.

### 3.3 The 4-bit tail

The grid is 196 bits; the URL consumes 192. The **4-bit tail `0100`** sits at
the centre 2×2 cells (6,6), (6,7), (7,6), (7,7) — the cells under the rabbit.
No consumer found; the length-forced residual is exact
(`GSMG_FIRST_PIECE_BITPLANE_VERIFICATION.md`'s 21-byte-residual analysis).

### 3.4 The rabbit overlay

The rabbit drawing covers the spiral positions {172, 184, 187, 192–195};
verified **not** to change the grid's reading (the decode still yields the
URL). The overlay's own pixels carry no second image
(`GSMG_FIRST_PIECE_OVERLAY_DNA_RGB_GATE_AUDIT.md`). The rabbit is the puzzle's
pointer to the **bunny-hunter trail** — see `ANALYSIS.md` §11 (the hints
folder) for the trail's full state; Hint 1's "the rabbits nest may contain a
whole lot more" is the trail's anchor, not an image-stego claim.

**Measured (2026-12-11, diff against the clean grid reconstruction):** the
drawing spans **238 × 193 px** — bounding box x 452–689, y 452–644, i.e.
cell columns 6.04–9.22 × rows 6.04–8.62 (~3.2 × 2.6 cells of 74.86 px); 9,170
pixels differ from their cell's base colour, of which the black outline is
5,666 px (tight box 195 × 193). The off-color remainder is the outline's
anti-aliasing; no second layer (adjacency-tested, cf. the tiles' identical
closure in `ANALYSIS.md` §11).

**The rabbit's own block grid (2026-12-11):** the drawing is stroke-based
with a **15 px stroke = 15 px pitch**, and the stroke starts align to a
15 px grid anchored at the image origin (residue 0 dominates at k=15;
nothing at k=17/30 splits evenly). 15 px = the grid cell ÷ 5 (74.857/15 ≈
4.99) — the rabbit is drawn on the main grid at **5× resolution**: a 70×70
block grid over the full image (14 cells × 5 blocks). On that grid the
rabbit measures **~16 blocks wide × ~13 blocks tall** (the crisp stroke
skeleton 13 blocks; the anti-aliased bbox 238/17 = 14.0 if a 17 px block is
assumed, but 17 px shows no stroke alignment). The sprite reads cleanly at
the 15 px sampling: the two ears + head outline (rows 29–39), the solid body
mass (rows 40–43).

**The 16×16 block-grid reading — the current lead (2026-12-12):** a 16×16
block grid over the rabbit's bbox (block 14.875 px) = 256 bits — a candidate
key. Read at the image's pixel colors (the main grid's convention:
black/blue = 1, white/yellow = 0), with the rabbit's hidden underside behind
the black cells as **unknown (`?`)**: **195 known / 61 unknown** in the base
alignment. The `?`s apply **only to the bottom part** (the hidden underside,
rows 10–15); the top is fully known (strokes + white body + black cells).
Six alignments are defined (base; left 1 and 2 blocks; each shifted down 1
block with the vacated top row = 0s): spaces 2⁵⁵–2⁷³. Patterns + the exrex
forms: `wordlists/gsmg/rabbit_key_pattern_256.txt` (note `exrex -c` wraps
u64 at 2⁶⁴ — split-count for bigger spaces).

- **The scan** (ink-constrained enumeration — the hidden underside is mostly
  paper with few ink strokes, so only candidates with ≤ K set bits among the
  unknown positions are enumerated, via colex combinadic unranking): all
  sweeps to date are **negative, witnessed** (the base alignment's ink ≤ 12
  in both derivations — sha256(preimage) and the raw 32-byte scalar — against
  the known uncompressed target pubkey in `pubkeys.txt`; the corrected-space
  queue for the shifted alignments in progress). The full spaces (2⁵⁵–2⁷³)
  are infeasible; the ≤10-ink tier is minutes per alignment.
- **Prior art (2023–2026)** — the community built the same 16×16 rabbit-nest
  bitmap. **Where the art is:** the solver-group Telegram export — the
  hints clone's `_telegram/GSMG Puzzle Solvers (1166734859)/` text export,
  **`messages14.txt` line 268** (the 2023-09-20 post: the 16×16 grid + 15×15
  and 10×10 variants + "you have all the needed information") and
  **`messages53.txt` line 519** (the 2026-03-27 re-post); the dated JSON copy
  with message IDs is `_5BTC/GSMG-CLEAN/telegram/ChatExport_2026-09-13_result.json`.
  The community's 16×16 grid verbatim (2023-09-20):

  ```
  0000010100000001
  0000101010000001
  0000101010000001
  0000101010000001
  0001000010000001
  0010000001110000
  0010010000001011
  0010010000000101
  0010000000000111
  0001100000110001
  0000011111111111
  0000111111111111
  0000111111111111
  0000011111111111
  0000011111111111
  0000011111111111
  ```

  It equals our base alignment with two differences: **col 15 = 1 in rows
  0–4** (the sky — ours 0) and **rows 10–15 = 1s** (the black cells — ours
  `?`). The dated record:
  - **#15118, 2023-09-20** — the bitmap posted (above); the idea first
    appears **#9996, 2023-08-12** (Ice Land: "14x14 bits image is used as
    16x16 bits privatekey").
  - **#34022/#34029, 2024-12-13** — the offset/alignment analysis ("shifted
    to the right by 1 mini square … down by 3 squares"; "exactly 1/25 of the
    main squares").
  - **#23883, 2024-04-07** — the scale ("70 x 70 due to 14 * 5 = 70");
    **#23898** (Anton) — "16x16 grid with rabbit with simply 1/0 coded priv
    key".
  - **#48690, 2025-09-03** (k1ng) — the block census (169× 75×75, 27
    anomalies, 37 rabbit blocks 15×15; "each 75x75 block can be divided by
    25").
  - **#60991, 2026-03-27** (Cereal Killer) — the direct test: "i tried
    btckeygen for 16x16 rabbit matrix grid and analyse that hash, reverse,
    rotate etc … but no luck" — negative.
  The **hidden-region-as-unknown** treatment and the ink-constrained scan are
  the new part.
- **Transformation options** (not yet scanned): the hidden = the mirror of the
  visible (1 candidate/alignment), bit-reverse per byte (the creator's
  demonstrated convention), the underlying-cell read, and the
  reverse/mirror/XOR/invert/frame/scale families.

**The rabbit's visible shape is CLIPPED by the black cells** (2026-12-11): the
drawing's lower body ends abruptly at row ~8.6 where the black cell regions
begin — the belly/feet continue **behind** the black cells and are hidden in
every copy. Searched for a full-shape instance (2026-12-11): the 350×350
`assets/phase0-assets/follow_the_white_rabbit.png` asset (the clean grid — carries the SAME
clipped rabbit at 25 px scale, bbox x 150–229, y 150–214), the site's CDX
(no rabbit asset besides the clean grid), the 35 app.js builds (only the
emoji table + the `/img/follow_the_white_rabbit.png` reference — no embedded
sprite), the Telegram rabbit artifacts (spectrograms + banknote strips,
mirrored in-repo at `docs/img/rabbit_spec/`), the clones' derived bitmaps (`bunny_bitmap.png` — same clip), and
the Decentraland hint screenshot (grid thumbnail only). **No full-shape
rabbit exists in any corpus source.** The only full-body rendering is a
solver's reconstruction: `docs/img/gsmg_rabbit_hint_black_drawn_fit_audit.png`
(the pink fitted body — a hypothesis drawing, not creator art). The hidden
part's true extent is unknown; the visible clip line is the black cells at
row 8.6.

### 3.5 The QR code

Decodes to `https://www.blockchain.com/btc/address/1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
— the prize address's explorer URL. No second payload, no error-correction
excess (the QR's capacity check closed clean).

### 3.6 The text on the image — the SalPhaseIon gate

Hint 3's "hash the text on the image":
`SHA256("GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe")` =
`89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32` — the
SalPhaseIon URL. Verified end to end; the stage chain replays from it.

### 3.7 The grid sums — the `matrixsumlist` object

Row sums `6,10,8,7,6,6,5,4,9,9,7,8,7,9`; column sums
`8,10,8,10,8,7,3,6,7,5,9,6,6,8`; total **101**; main diagonal **7**;
anti-diagonal **8**. Tested as passwords (concatenations, formats, ± the
decoded tokens) — negative. The dedicated audits:
`GSMG_FIRST_PIECE_SECOND_MATRIXSUMLIST_AUDIT.md` (`[43,25,18]` verified,
`KIT` semantic-only), `GSMG_FIRST_PIECE_MATRIX_PRODUCT_AUDIT.md`,
`GSMG_FIRST_PIECE_PRIME_SUM_VERIFICATION.md` (`400/401/73`).

### 3.8 The colour counts

BLUE 15 / YELLOW 9 — the numerology source; closed with §3.2 (URL-determined).

### 3.9 The bit-plane transpose

The 24-byte plaintext transposes to an 8×24 binary matrix (one 24-bit row per
bit position); bit 0 matches the image's coloured-cell extraction, and the
plaintext reconstructs losslessly from all eight planes — the strongest
formal statement that **the image's only embedded data is the URL**
(`GSMG_FIRST_PIECE_BITPLANE_VERIFICATION.md`).

## 4. The audit index (the family)

| Audit | Status (one line) |
|---|---|
| `GSMG_FIRST_PIECE_BITPLANE_VERIFICATION.md` | full 192-bit transpose verified; residual exact but length-forced |
| `GSMG_FIRST_PIECE_COLOR_RECONSTRUCTION.md` | `yellowblueprime` = the rose-pink RGB / the prime, exact |
| `GSMG_FIRST_PIECE_PNG_PALETTE_PROVENANCE_AUDIT.md` | no palette/alpha anomaly; #FEFEFE has no index trick |
| `GSMG_FIRST_PIECE_SPIRAL_VARIANT_COMPARISON.md` | the spiral convention is the reading |
| `GSMG_FIRST_PIECE_ULAM_SPIRAL_AUDIT.md` | Ulam-center variants closed negative |
| `GSMG_FIRST_PIECE_BORDER_RASTER_SCAN_AUDIT.md` | no side-based reading rivals the spiral |
| `GSMG_FIRST_PIECE_EVENT_RAIL_PRESERVATION_AUDIT.md` | `14/8/1` token inventory verified; one-blue-per-row rejected |
| `GSMG_FIRST_PIECE_EVEN_ODD_ALPHABET_GATE_AUDIT.md` | arithmetic verified; the recovery gate fails |
| `GSMG_FIRST_PIECE_GGN_DISTINCTIVENESS_AUDIT.md` | exact extraction; secp256k1 interpretation unforced |
| `GSMG_FIRST_PIECE_HAMMING_CONTROL_AUDIT.md` | structural facts exact; constructor-language interpretive |
| `GSMG_FIRST_PIECE_MATRIX_PRODUCT_AUDIT.md` | arithmetic verified; `FF67` consumer not selected |
| `GSMG_FIRST_PIECE_MISSED_POINTS_AUDIT.md` | Points 7/8/15 closed (the channel-byte registry) |
| `GSMG_FIRST_PIECE_OVERLAY_DNA_RGB_GATE_AUDIT.md` | the overlay's RGB gate closed |
| `GSMG_FIRST_PIECE_PIXEL_BRAINSTORM.md` | the brainstorm fully dispositioned through Phase 251 |
| `GSMG_FIRST_PIECE_PRIME_SUM_VERIFICATION.md` | `400/401/73` reconstructed; uniform FE composition |
| `GSMG_FIRST_PIECE_SECOND_MATRIXSUMLIST_AUDIT.md` | `[43,25,18]` verified; `KIT` semantic-only |
| `GSMG_FIRST_PIECE_SHADOW_COLUMN_RAIL_AUDIT.md` | column operations exhausted; no payload |
| `GSMG_FIRST_PIECE_BATCH_REBUS_GATE_AUDIT.md` | Point 14's construction vs its promotion gate |
| `GSMG_FIRST_PIECE_CEFE_CHECKERBOARD_GATE_AUDIT.md` | the CEFE checkerboard claims closed |
| `GSMG_PHASE1_ICON_SYMBOL_LAYER_AUDIT.md` | the icon/symbol layer audit (2026-08-13) |

## 5. The open micro-gaps

1. **"256 gl"** — the creator's day-one comment (2019-04-22), posted with the
   stage-1 hash `5ac40783…`; never resolved. If it refers to this image
   ("256 glyphs"?), it is the only creator statement about it that was never
   accounted for.
2. **The 4-bit tail's consumer** — `0100` has no found reader; length-forced
   residuals are exact, so this may simply be the padding the 196-cell grid
   forces. Re-open only with a creator statement that names it.
3. **The rabbit's nest "more"** — two live readings: (a) the **16×16
   bitmap key** (§3.4 — the nest's 256 bits, the active lead, scanned via the
   ink-constrained enumeration); (b) the **bunny-hunter trail** (the comments,
   the tiles, the Slack music-channel hint) — the trail's open end is the
   Slack recovery (`ANALYSIS.md` §11 in the hints folder, `HINTS.md` Hint 6).

## 6. What is NOT hidden (the closed forensics)

No LSB stego beyond the grid itself; no alpha anomalies; no palette-index
tricks; no appended data (0 bytes after IEND); no metadata beyond the
canonical chunk set; the QR has no second payload; the rabbit overlay changes
nothing; the banner's pixels are artwork. The image's entire evidentiary
content is §3.
