# Telegram record review — 2022 (retrospective)

Retrospective review compiled 2026-12-12 from the baseline export's
transcript-aligned record (the 2022-07-03 → 2023-08-05 window — the chat's
longest quiet stretch before it). Authors as the chat knew them.

## Scope

One sparse window. Low volume, high signal: the file that anchors the
seven-part password, the 80-byte payload arithmetic, and the x2sh dual
reading.

## What the creator said

- **2023-01-12** (date verified against the timestamped transcript): **"Just
  be clear. My apologies for this puzzle not to be too easy. I'm aware it
  might appear unsolvable, but it's not. If you find the answer now, the
  remaining 2.5 btc is well deserved... Or 5, who knows."**

## What the solvers established

- **barrystyle's AES forensics**: the base64 blob → 96 bytes → 88 after
  `Salted__` → the **80-byte payload**; and the caveat that **`-nopad`
  suppresses errors**, so "bad decrypt" is not a reliable password test —
  the 1/256 false-positive problem in embryonic form.
- **x2sh resolved — twice, independently.** **silver_anth** resolves it via
  Mr Robot eps3.4 (the ELK-server IP containing 32, 82, 51-reversed); others
  decode the same glyphs as coordinates: Q→QWERTYUIOP→82,
  B→((i5)−i)²→16, S→cha'+(vagh·jav)→32 (Klingon), H→−42 (Hitchhiker's),
  B→−16 → `X 2 32 42 4 Y 0 82 25 15`. Both readings survive; the war over
  which is "the" reading never settles.
- The **7-part password recapped** and **`SHA256(...) =
  1a57c572caf3cf722e41f5f9cf99ffacff06728a43032dd44c481c77d2ec30d5`**
  "opened Stage 3" — the canonical phase-3 hash.
- A **reversed binary blob decodes** to
  `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised`
  — the creator's hint string, first surfaced here.
- SalPhaseIon structure: dbbi/faed unsolved; **"abba" = "enter"**; the
  AES-with-z is 192 bytes (valid) vs 190 without (invalid) — the z's role
  debated from this point on.
- **The sole `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` mention in the whole
  export**: *"Does anyone know about this address?"* — never answered. The
  chat never worked its preimage.
- *"there is still one aes block not cracked in phase 3"*; *"x2sh is the key
  / understand that, and it's solved"*; *"itsinfrontofyoureyesbutyourenotseeingit…"*;
  "HEART THAT WHAT A WISEMAN ABOVE HINTED AT IS WORTH HUNDRED FOURTY" →
  100/40 = 2.5 BTC; the IBM EBCDIC 1141 decode; dbbib b-at-prime-positions
  odds argued; the Decentraland timeline recapped.

## Claims and their fates

- **Saber's `3MgmuRBtJCLtBtbpMAEcKmELJmG2LPVQwV`** — scam address (register).
- The unsolved 3.2.2 blob and the SalPhaseIon blob circulate verbatim
  (`U2FsdGVkX186tYU0hVJBXXUnBUO7…`); the Cosmic Duality book surfaces
  (`archive.org/details/cosmicdualitymys0000time`).

## Disposition

The quiet year that fixed the load-bearing facts: the 7-part hash, the
80-byte payload arithmetic, the x2sh dual reading, the giveaway hint string,
and the only third-door address mention on record.
