# Telegram record review — 2020 (retrospective)

Retrospective review compiled 2026-12-12 from the baseline export's
transcript-aligned record (the chat resumes 2019-09-26 and runs through the
2020 halving window). Authors as the chat knew them; creator-voice
attributions probable, not certain.

## Scope

Three windows: the pre-hint drama and part-mapping (Sep 2019 – Feb 2020),
the chain-stating stretch (Feb – Apr 2020), and the halving window (Apr –
Aug 2020). High signal throughout.

## What the creator said

- **2020-01-14 — the "Roses are White" hint** (Jrk Bgrt), verbatim: *"Roses
  are White but often Red. Yellow has a number and so does Blue. Go back to
  the first puzzle piece without further ado. It might have shown you only
  one door, beware that the rabbits nest may contain a whole lot more. Hush
  hush."* — the year's defining creator statement (re-posted verbatim in
  Dec 2023).
- **2020-05-09 — the SalPhaseIon plaintext posted in-chat** (Deleted Account,
  creator-voice): *"IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG
  TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE"* — the VIC
  message, in the group five years before the page leaked publicly.
- On-chain (not a statement, but the year's event): the creator withdraws
  **2.5 BTC at the halving** to the second address `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`.

## What the solvers established (all later verified)

- **numzmt, phacyh, ewout, rikta, Mahdi, AdamK22, nieods, SoWut** map the
  phase-2 structure: *"There are 5 binary codes + ? + chess game"*;
  **"1616, BTC source code line 1616"** (the genesis-hex part); the
  part-location map ("2 3 4 in this part / 5 in norton theorem part / 6 in
  chess / 7 where magic pieces of metal moving in strange directions"); the
  3.2 garbled text **"starts either with vtk or klm"**; the **227-char
  phase-3 password confirmed as a solver-derived hint**; the dessert URL
  identified as a Matrix Architect quote; *"half and better chocolate's
  half"*.
- **nieods, Legik, JrkBgrt, rdfbbx, Ajay Kumar, Hung Tran, Adam S, SoWut**
  state the **full 7-part chain** with `HEXDIGEST(SHA256(CONCAT(1...7)))`;
  the phase-2 AES key **`sha256('causality')` =
  `eb3efb5151e6255994711fe8f2264427ceeebf88109e1d7fad5b0a8b6d07e5bf`**; the
  genesis hex decodes to the reversed Times headline; part 7 is the chess
  FEN; the 3.2 riddle paragraph quoted in full (`# X 2 S H 4 Y 0 Q B 15 #`,
  `B -> ((BV80605001911AP)-(sqrt(-1)))^2`, `S -> cha' + (vagh * jav) = 32`);
  **"most people seem to get 2 and 7 wrong"**; *"there is link in aes for
  next stage"*; *"last 3 characters of the hashed password into phase3 is
  0d5"*.
- **SoWut, nieods, DOTS1, Legik, rdfbbx, EwoutM** pin the halving window:
  the **VIC-cipher identification** and the straddling-checkerboard alphabet
  (`f u b c d o r a / l e t h i n g k y / m v p s`); **Mr Robot eps3.4 →
  Safenet Luna HSM** (parts 2/3/4); the **80-byte blob verbatim**
  (`U2FsdGVkX1+0Wl49gnWT…C0NAv4`); the QR-artifact debate (non-pure colors
  `fefefe`/`151515`/`161616` reproduced by an online QR generator —
  artifacts, not signals); tooling (`bruteforce-salted-openssl`, john +
  `openssl2john`); *"you are the ONE CIAO BELLA O"* reversed.
- A solver claims 3.2 can yield **"DIFFERENT 80 character long strings"** —
  the two-locks idea, years before the creator's two-keys statement.

## Claims and their fates

- Unverified "I solved 3.2" claims circulate (~a third of the first window);
  none survives.
- Fake WIFs posted (troll) — dismissed.
- The vtk/klm observation stays open (it needs encoding-then-cipher).

## Disposition

The year the chain was stated in public by people who demonstrably passed
it — nearly the entire known stage chain, the halving event, the second
address, the VIC direction, and the INCASE plaintext itself. The research
page's replay confirms all of it.
