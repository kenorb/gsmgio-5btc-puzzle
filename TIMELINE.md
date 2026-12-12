---
source: GSMG.io-Puzzle.md
generated: 2026-12-11
---

# GSMG.IO 5 BTC Puzzle — timeline

> The frozen record is [`GSMG.io-Puzzle.md`](GSMG.io-Puzzle.md); the dated
> work log of this folder's effort is the parent folder's `CHANGELOG.md`.
> Phase numbering follows the community's README convention (Phase 0 = the
> image; SOLUTION.md's numbering is offset by one).

## The phase chain — dates and resolutions

| Phase | Date live / solved | Challenge | Resolution |
|---|---|---|---|
| **Phase 0 — the bunny image** | 2019-04-13 (launch); solved 2019 | the 14×14 image at `gsmg.io/puzzle`: white/yellow = 0, black/blue = 1; "follow the white rabbit" | counter-clockwise spiral unwrap, 8 squares per byte → **`gsmg.io/theseedisplanted`** |
| **Phase 1 — The Warning** | solved 2019; creator-confirmed on-chain 2020-03-24 ("are you sure?") | hidden password form on `/theseedisplanted` (POST `/phase1verification`) | the URL + pictures are Logic's *The Warning* lyrics; the line after "Phase two" → **`theflowerblossomsthroughwhatseemstobeaconcretesurface`** → redirects to the choiceisanillusion page |
| **Phase 2 — Mr Robot** | parts solved 2019–2020 (part 5 brute-forced; the reasoning undisclosed); creator-confirmed on-chain 2020-03-24 ("Right, this is causality") | matrix quotes → an AES blob whose password has 7 parts | **`causality`** + `Safenet` + `Luna` + `HSM` + **`11110`** (JFK EO) + the Genesis-block hex + the chess FEN `B5KR/1r5B/…` → `sha256` = `1a57c572…` opens phase 3 |
| **Phase 3 — Free Will** | solved 2020; creator-confirmed on-chain 2020-03-24 ("You are here because 227 chars were correct") | three riddles | The Venus Project → **`jacquefresco`**; Alice/White Rabbit → **`giveitjustonesecond`**; physics → **`heisenbergsuncertaintyprinciple`** → `sha256` = `250f3772…` opens phase 3.2 |
| **Phase 3.2 — the locks** | blob decoded 2020 (creator-confirmed on-chain 2020-03-24: "phase3.2 pass OK" + "part of the cipher"); the full chain reproduced 2026-12-10 | EBCDIC 1141 → Beaufort (key `THEMATRIXHASYOU`) → the Architect speech + a VIC cipher (digits 1, 4; alphabet `fubcdora/lethingkymvpszjqwx`) | the speech's instruction text; the VIC output = *"IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE"* |
| **Decentraland** | hint 2020-02-20 (the scene deployed 2020-02-20T15:12:16Z, CID-verified; the creator's screenshot #1743 19 min later); solved 2020 | a scene in Decentraland plays a sound | split L/R, invert one, remix → **`HASHTHETEXT`** (creator: the coordinates "won't help with finding the private key") |
| **SalPhaseIon** | the access-hash address funded 2020-03-24 ("do you beleive me you need it?"); mentioned 2020-06-07; entry instructions 2021-05-06; page archived 2023-06-01 | `gsmg.io/89727c598b…` (access = `sha256("GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe")`) | the letter stream decodes: `matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`; the Bifid step (square `DBIFHCEG`, period 570) → the 256-symbol object; the rest of the stream unsolved |
| **Cosmic Duality** | the blob on the SalPhaseIon page | the large AES blob ("Dualite" in the page's own markup) | opened 2026-12-10 by the reproduced MD5 chain (the cosmic password = the raw 32-byte XOR digest of the 7 tokens) — 1,327 B of key material; provenance solver-side, nothing in it reaches an address |
| **The two 80-byte locks** | opened 2026-12-10 | the small (SalPhaseIon) + the phase-3.2.2 blobs | **OPEN** — the #128 MD5 chain: Chain1 (pw = the five tokens raw) → Chain2 (pw = WIF(Chain1[:32])) → chain4 → cosmic; Chain1/Chain2 are 79-byte high-entropy plaintexts; **no chain value matches any puzzle-owned address** |
| **The "third door"** | address funded 2020-04-07 | `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` | **RETRACTED 2026-12-11** — the address is the vs-kangaroo-hybrid tool's tip address (source-verified `main.cpp:455`; the chat banner 2025-08-13); the 2020-04-07 funding = the creator tipping the tool author. No puzzle preimage exists. (was: the top open lead) |
| **The bunny-hunter page** | comments added ~2024-10; named "the next phase" 2025-04-28 | the live `/theseedisplanted` tiles + the choiceisanillusion comment | the eight tiles read "CAN YOU DIG IT" (a rebus, unconfirmed — `/canyoudigit` is the catch-all); the /n comment's signature verifies = the business wallet's contact block; **no new puzzle content since 2020** |

## The dated record

| Date | Event |
|---|---|
| 2019-01 | GSMG.io introduces the trading platform |
| 2019-04-13 | the escrow funded (5 BTC) — the puzzle live |
| 2019-04-20 | the Telegram solver group opens |
| 2019-06-07 | bitcointalk pointer (thread 5151725) |
| 2019-06-20 | the Logic *The Warning* connection (hint) |
| 2019-10-11 | the eight tile filenames attested (the 2026 live tiles are creator-era) |
| 2020-01-14 | official hint — the roses-are-red poem ("the rabbit's nest may contain a whole lot more") |
| 2020-02-20 | official hint — Decentraland (the scene deployed 15:12:16Z; the creator's screenshot #1743 at 15:31:58Z, 19 min later; recovered CID-verified 2026-09-12 with its source-map TypeScript) |
| 2020-03-24 | **the confirmation wave** — six planted addresses funded in one day, each keyed by `sha256(stage answer)` with the answer's OP_RETURN: `1AD2wfwX…` **"GSMG.io: are you sure?"** (the stage-1 password; block 622767, tx `bd1b5d81…`) · `1Jqq37Kk…` **"GSMG.io: Right, this is causality"** (block 622762, tx `117e2796…`) · `1M5ypvDbp…` **"GSMG.io: You are here because 227 chars were correct"** (the 227-char phase-3 answer; block 622774, tx `62dbb701…`) · `1K23RS1y…` **"GSMG.io: phase3.2 pass OK"** (block 622767, tx `2f64b875…`) · `18CchrjA…` **"GSMG.io: part of the cipher"** (the 149-digit string; block 622766, tx `496ab2c7…`) · `1GyT5Wr…` **"GSMG.io: do you beleive me you need it?"** (`sha256` of the prize address itself; block 622762, tx `3891dd14…`) |
| 2020-04-03 | the "Good job, Neo!" pair funded (block 624209): 1,000 sat each to `148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ` (key = `sha256("gsmg.io/theseedisplanted")` raw, tx `364de511…`) and `13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp` (the same string bit-reversed, tx `722fbf35…`) — the first door confirmed in both readings |
| 2020-04-07 | `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` funded by the vanity wallet (no message) — identified 2026-12-11 as the vs-kangaroo-hybrid tool's tip address (the creator tipping the tool author), not a puzzle door |
| 2020-05-11 | **first halving** — 2.5 BTC moves to the second address; the vanity wallet's OP_RETURN "Halving" (tx `a798905f…`) |
| 2020-06-07 | first SalPhaseIon mention |
| 2020-08-02 | first mention of another door |
| 2021-03-01 | spelling and primes |
| 2021-03-14 | "Salph is the last phase" |
| 2021-04-16 | the SalPhaseIon page leak (message-id-addressable) |
| 2021-05-06 | the SalPhaseIon entry instructions |
| 2021-07-18 | the vanity wallet's OP_RETURN **"GSMG.io neighbors, half and double"** — verified 2026-12-10: its four addresses include `1KHMK2C8uBptRz67FbrXy43yHzhZG16Hbm` = the point-doubling 2P of the prize pubkey (key custody demonstrated) |
| 2021-12-02 | official hint — another door |
| 2021-12-26 | Christmas hint — "zeroed out" |
| 2022-12-10 | the Cosmic Duality book cover |
| 2023-01-12 | semi-official hint — a prime number is a hint |
| 2023-02-23 | official hint — reverse the binary string |
| 2023-08-03 / 08-06 | hints — "are you really looking for the btc…?" / "the puzzle speaks for me" |
| 2024-04-19 | **second halving** — 1.25 BTC moves (2024-04-24) |
| 2024-10 | the bunny-hunter comments appear in the old pages' sources |
| 2025-04-25 | "there are two private keys to find — not one" |
| 2025-04-28 | dbbi/faed = "side quest"; the bunny-hunter page = "the next phase"; "when yingyang is reached, 2 hours max" |
| 2026-01-01 | New Year's hint (binary) |
| 2026-06/07 | the hidden-laptop disclosure; "the 5 btc was never the actual prize — only a tiny fraction" |
| 2026-07-16 | the creator's last message (silent since) |
| 2026-09-12 | the DEEP_RESEARCH_REPORT (GSMG-CLEAN): the Decentraland scene + MP3 recovered CID-verified from the Catalyst API, the source-map TypeScript recovered, the MP3 frames 4/15/131 anomaly quantified (a test lead, not a second message), the 843-URL census (831 Wayback + urlscan + three CT hosts: api/api-staging/openpgpkey.gsmg.io), only four puzzle-bearing routes |
| 2026-09-24 | the site rebuilt (Laravel → minimal; the comments carried over) |
| 2026-12-10 | the #128 MD5 chain reproduced — **both 80-byte locks OPEN**; the chain reaches no puzzle-owned address |
| 2026-12-11 | the verification campaign: the tiles = "CAN YOU DIG IT" (unconfirmed rebus), the /n signature verified (the business wallet), replay batches 1–5 (~9.1M candidates), EC point aggregation (7.8M), the web-door class (3,003), the voice notes (solver voices) — **all negative** |
| 2026-12-11 | the eight live tiles assembled — the bar-width order reads "CAN YOU DIG IT" (the day-one phrase); the URL test failed the negative control: every path serves the identical catch-all (the funds portal) — the rebus stays unconfirmed; the live distinct-page map recorded |
| 2026-12-11 | the GSMG-CLEAN corpus cross-analysis: the CommunityGroup export (52,913 msgs, 2018→2026) holds 5,421 creator messages — "Chaos pixels", the stage-1 hash + "256 gl" posted by the creator, the slack music-channel hint, "Surebutwewontgiveitaway" as creator-hex, "Only 4 chars", the 10-6-2017 platform origin; the creator's final sessions: "the 5 btc was never the actual prize — only a tiny fraction", "some already found it and understood not to risk it", the hidden-laptop hint, "solvable with a few stable qubits"; the full-CDX digest analysis (385/403 unique — no hidden-page duplicates) |
| 2026-12-11 | the SalPhaseIon material inventory (a community request): the page content survives via the 2021-04-16 leak (#7360/#7363); the disclosure screenshots are in hints/; the #5805 Discord-post photo is missing from the public export; the earliest archived page = 2023-06-01; three page variants md5-compared |
| 2026-12-11 | `achi_cleaned.txt` word-diffed against the canonical Architect speech — the systematic substitution map (matrix→puzzle, One→you, architect→me; the 23/16/7 = the Matrix's 23/16/7 re-keyed); the doublings = Neo-deletion artifacts → the deleted material is the dropped-letters pool; README + phase3.2.ipynb status updated in place |

## Where it stands

The chain to the final page replays end to end under the creator's convention
(password = lowercase hex SHA-256 of the answer), and all three endgame AES blobs
OPEN (the reproduced MD5 chain). What is left: the interpretation/route from the
opened plaintexts to a puzzle-owned address, the two-keys combine, and the
yin-yang/next-phase question — each needing a rule of the creator's from the 2020
window read on a non-textual object, or a fresh hint. (The "third door" lead was
RETRACTED 2026-12-11 — `1NULY7…` is a tool tip address; VERIFICATION §33a.)
