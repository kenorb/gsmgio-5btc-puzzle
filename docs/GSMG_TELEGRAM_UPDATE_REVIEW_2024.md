# Telegram record review — 2024 (retrospective)

Retrospective review compiled 2026-12-12 from the baseline export's
transcript-aligned record (windows: Jan – Dec 2024). Authors as the chat
knew them; creator-voice attributions probable, not certain.

## Scope

The year of the checkpoint discovery, the halving, the troll wars (kiber,
Conner, oxfordsons), and the structural insights that still bind any dbbi/
faed reading. Heavy troll bandwidth; the durable facts are the strongest of
the mid-era.

## What the creator said

- **2024-01-10** (Robbit, creator-voice — attribution uncertain; the group
  also knew a troll "Mr_Robbit"): **"Very good. You know enough now, so I
  won't remind you anymore. But there is indeed one door that has not been
  found."**
- **2024-01-26** (Jrk Bgrt): **"Regular Bitcoin Private key"** — the prize's
  format.
- **2024-04 (halving day)**: *"a private key, some 'obscure' intel… hold on
  to Bitcoin"*; the poem hint *"Beneath the gaze of yellow and blue…"*.
- **2024-11-29** (Jrk Bgrt): **"If you guys got 1 microstep further, the
  puzzle will likely be solved the same day."**
- **2024-12-01** (Jerry, creator-voice): **"Same software was used in every
  phase."** — the direct support for the single-tool lead.
- **The negative hints** (as valuable as the positive ones): the
  Decentraland coordinates were solved in 2019 and *"won't help with finding
  the private key"*; Norton's theorem is *"pointless"*; he wouldn't confirm
  or deny x2sh; *"there is another door hint is still a thing… prime
  numbers… some characters need to be 'zeroed out'"*; *"Everything is a
  hint"*; *"good puzzles don't need hints, hence this puzzle appears to be a
  tiny bit shitty sometimes."*

## What the solvers established

- **DaniyarK_12's checkpoint theory (Feb–Mar 2024)** — the year's discovery:
  **sha256 of each phase password is itself a private key whose address
  received funding from the creator's vanity wallet
  `3GSMG24TujqfMJG1kQoBX18DzJHQLeJYMK`** — worked examples:
  `sha256("gsmg.io/theseedisplanted")` → `148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ`;
  `sha256("causality")` → `1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ`; the phase-3
  concatenation → `1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN`; phase-3.2 →
  `1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq`. Corroborated by the "Halving"
  OP_RETURN tx in the same block as the prize-split tx. **The research
  page's `planted-addresses.csv` verifies all of these** — the chat
  independently discovered, a year late, what the CSV systematized. (The
  chat's later "blockchain spam" dismissal of some of these is wrong for the
  verified rows.)
- **Halving day (April)**: the 1.25 BTC move to `17ucy…` documented live
  (*"okey, he just sent 1.25 to 17ucy"*); an alleged phase-4 screenshot
  debunked as fake (16 ChatGPT-fabricated hashes); the OTP attempt
  dbbib ⊕ INCASEYOU… → "YOUWON" at offset 21 — immediately flagged:
  *"I had 'YOUWON' two year's ago too. It was a dead end for me."*
- **The raw halving-spend JSON**: txid
  `88cdb3cdca12b471551b1b26188508a14ca5fd8a415223ffb7c190381c9b9df3`, three
  inputs from `1GSMG1…`, output `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`.
- **The 0.005355 sender outs himself**: *"this tx was me 0.00535500 BTC
  sending to 1gsmg nothing to do with jrk"* — the 5355 numerology is noise.
- **The QR debunk**: *"if jrk wanted to hide something in the qr code i
  should NOT be able to regenerate it pixel for pixel"* — pixel-perfect
  regeneration from the plain URL; the raw bytes decode to the prize URL
  only.
- **The FEFE→103 chain** (the era's most substantive testable claim): FEFE
  square → position 103 → block #103 → prime nonce 1334001941 → decrypts
  the SalPh AES blob to a DC1 control char → Decentraland's reversed
  question mark U+2E2E → `shabef(u+2e2e)` = sha256
  `08f2d4bf9b355798419ad5786581891f6eeca4018347555030c7479b5bbde9e9`
  "successfuly decrypts phase 3.2 AES blob" — contested in-thread (others
  get "bad decrypt").
- **The 91=91 rosetta**: dbbi (91, a–i) and the INCASEYOU… plaintext (91)
  are equal length — *"it could be coincidence, or it could be rosetta
  stone."* The two 91-char strings confirmed equal length repeatedly.
- **The bunny-hunter HTML comments discovered** (~Oct 2024) and **dated**:
  the comment is *"no older than Tue Jan 30 19:43:33 UTC 2024"* (urlscan +
  version.json work).
- **"temet nosce" width-10**: *"temet nosce. that are 10 characters. the
  width or the stradding checkerboard in 3.2 is 10"* — the "sad board as
  wide as the first one seen" hint resolved.
- **The padding-length bound**: both blobs are 80 bytes ciphertext →
  plaintext 64–79 bytes; false positives when the last byte is 0x01
  (~1/256) — the CBC technical consensus forms.
- **The 2017 Sydney seed**: *"gsmg.io was created on 2017-07-03,"*
  Newtown/Edgeware Rd, Sydney — where The Matrix was filmed.
- **The reversed-binary hint fully decoded** (Dec):
  `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised`.
- **The statistics takedown**: P(exactly 7 b's on 24 prime positions of 91)
  = 0.2024 — *"thus the ones in prime positions are coincidental"*.
- **The r-value check**: distinct r values on the prize address's
  signatures — no nonce leak.
- **Brute-force telemetry**: ~1M attempts/12 h single-core; 8.4M → 19M
  attempts (~1530/s); sha256-hashed passwords make wordlist attacks target
  the preimage, not the digest.
- The **two-page `/puzzle` distinction** (lowercase served by the webserver,
  `PuZZle`/`PUZZLE` by VueJS); the **128-length blob pairing** ("half and
  better half"); the **multisig refutation** (the prize is legacy P2PKH —
  the halving tx proves it); the "girl-in-the-red-dress" epiphany that
  dbbi/faed may be a distraction; the X2SH −16-vs-25 war (B must be −16 by
  real math; 25 "works" for the reversed Safenet coordinates); the Scribd
  `696783482/puzzle-1` troll artifact identified; the door-hint chronology
  assembled (2020-01-14, 2020-05-11, 2020-08-02, 2020-10-01, 2021-12-03,
  2021-12-26) with the argument that "prime required to proceed" postdates
  SalPhaseIon's discovery, so the primes are for Salph, not a third door.

## Claims and their fates

- **kiber / cyb3rph4nt0m** — "custom ciphers" LARP; his proof script
  literally contains `print("THEKEYISTHEPATH")`; later KrebsOnSecurity-linked
  identity drama.
- **Conner** — claimed Cosmic Duality decrypted; posted the prize address as
  his "public key" and the known brainwallet `1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm`;
  banned.
- **oxfordsons / "Kaylee Adams"** — same person, fake-solution seller
  (*"beware of @oxfordsons and Kaylee they are the same person"*).
- The fake HD-wallet JSON and broken a1i9 encryptor (dismantled:
  *"thispassword encrypted by your script then decrypted by your script will
  become thispasswfrd"*); the "dbbi is decoded using pi" troll hint; the
  Naddiseo doxxing episode (walked back).
- The "yt" claims (277-char 3.2 solve; "congratulations" from blockchain
  spam, not the AES) — debunked.
- The in-chat "spam" dismissal of `148XH…`/`13HGhjkm…`/`3GSMG24…` — **wrong**
  (the CSV verifies them as creator-planted); the real spam is the separate
  OP_RETURN-twins pattern.

## Disposition

The year the chat found the checkpoint convention (verified a year later by
the CSV), watched the second halving, and set the structural constraints any
dbbi/faed reading must satisfy (91=91, 13×7/15×38, width-10, the padding
bound) — while the troll register consumed a large fraction of the
bandwidth. The creator's door confirmation ("one door that has not been
found") and the single-software statement are the year's primary-source
anchors.
