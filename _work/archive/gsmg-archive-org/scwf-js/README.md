# scwf-js/ — "Solve Crypto with Force!" (the §2 builder-tool candidate)

Mirror of the client-side JS of **"Solve Crypto with Force!"**
(`scwf.dima.ninja`), fetched 2026-12-10 for the builder-tool identification
(`VERIFICATION.md` §13). The site is a single-page cipher workbench; every
cipher is one JS module under `js/cipher/`.

## Why this tool matters (the identification)

The creator said (creator-voice, 2024-12-01) *"Same software was used in
every phase."* The leads file's fingerprint for that tool: a **Bifid with no
period parameter** (always the full message length) — the exact convention
verified on the puzzle's own Bifid step (period 570 on S570). Survey results:

| Tool | Bifid period param | Verdict |
|---|---|---|
| ciphertools.co.uk | `BifidPeriod` (user-settable) | ruled out |
| dcode.fr | `period` (default 5) | ruled out |
| boxentriq | `periodInput` | ruled out |
| rumkin.com | no Bifid tool | absent |
| cryptii.com | inconclusive (JS params) | unresolved |
| **scwf.dima.ninja** | **NONE — `Bifid.mangle()` processes the whole message in one pass** | **MATCH** |

The puzzle's other confirmed conventions map to the tool's own modules:

- **`keymaker.js`** — Tyler Akins' key-generator module; the phase-2 page
  asks *"are you looking for the private keymaker?"*
- **`ebcdic.js`** — the ASCII↔EBCDIC table (sourced from
  toptip.ca/2011/01/ascii-ebcdic-online-converter.html); the puzzle's
  phase 3.2.1 uses EBCDIC-1141 ("one for one, four for one")
- **`lsb.js`** — LSB decoding with 4 mask steps (1–4 bits/pixel)
- **`base58.js`**, **`maze.js`**, **`weirdcrypto.js`**, **`otp.js`**,
  **`baconian.js`** (the a/b binary reading!)

## Provenance

- The cipher core is **Tyler Akins' rumkin.com code, public domain**
  ("It would be nice if this header remained intact. http://rumkin.com") —
  the headers survive in `bifid.js`, `caesar.js`, `affine.js`, `coltrans.js`,
  `otp.js`, `keymaker.js`, `friedman.js`, `MAIN.js`, …
- The site itself ("Solve Crypto with Force!") is by **Dima** (`dima.ninja`);
  the homepage HTML carries a Dima-note referencing an mkyong.com article.
- Caveat: the menu (~31 cipher modules) exceeds the private research's
  "fewer than a dozen" bound — count core-vs-module differently, or the
  tool evolved past the note. The identification is fingerprint-based, not
  author-attested.

## Files

- `*.js` (77) — the full client: the cipher modules (`js_cipher_*.js` +
  the flat copies), the app framework (`js_MAIN.js`, `js_WorkSpace.js`,
  `js_ForceFlow.js`, `js_Guess.js`, `js_Analyze.js`, `js_TestCases*.js`),
  the Enigma simulator (`js_cipher_enigma_*.js`), and jQuery (vendored).
- `../index.html` — the site's own saved homepage (the app shell + the
  cipher documentation, incl. the Bifid explanation).
- `site_*.html` — the 404 stubs for about/help/instructions (the app is
  single-page).

## The menu-exhaustion runbook (the next step)

Every module runs against the three unexplained objects, default
conventions, through `verify_battery.py`'s extended readings → the 11
puzzle-owned addresses:

1. **The "Dualite"/cosmic blob's password** — each module's output on the
   known inputs (the Architect plaintext, the token set, the URL) as an
   OpenSSL password (both KDFs), both locks.
2. **The 256-symbol object's reduction** — each module applied to the
   object (and its reverse/lower forms) → 32-byte readings → the battery.
3. **The third door's preimage** — each module's output on the puzzle's
   vocabulary → sha256 → the planted-address comparison.

The modules with puzzle-vocabulary names go first: `keymaker.js`,
`ebcdic.js`, `lsb.js`, `base58.js`, `maze.js`, `weirdcrypto.js`, `otp.js`,
`baconian.js`. The Enigma simulator is last (its key space is its own).
