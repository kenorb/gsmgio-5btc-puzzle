---
source: GSMG.io-Puzzle.md
generated: 2026-12-11 (last revised 2026-12-12)
---

# GSMG.IO 5 BTC Puzzle — timeline

> The frozen record is [`GSMG.io-Puzzle.md`](GSMG.io-Puzzle.md); the dated
> work log of this folder's effort lives outside this repository (the hosting workspace's changelog).
> Phase numbering follows the community's README convention (Phase 0 = the
> image; SOLUTION.md's numbering is offset by one).

## The phase chain — dates and resolutions

| Phase | Date live / solved | Challenge | Resolution |
|---|---|---|---|
| **Phase 0 — the bunny image** | 2019-04-13 (launch); solved 2019; image upgraded JPG→PNG 2019-06-05 ("for better hidden things quality") | the 14×14 image at `gsmg.io/puzzle`: white/yellow = 0, black/blue = 1; "follow the white rabbit" | counter-clockwise spiral unwrap, 8 squares per byte → **`gsmg.io/theseedisplanted`** |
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
| 2019-04-21 | the Reddit announcement repost (r/bitcoinpuzzles `bf7siz`, u/fecell) — "originally it was posted at telegram group: t.me/GSMG_bot" (04-22): the announcement chain Telegram → Reddit → bitcointalk; fecell already "at phase4" |
| 2019-06-05 | the puzzle image upgraded JPG→PNG "for better hidden things quality" (relayed by fecell; the Telegram copy was JPG) — the creator's own statement that the image carries hidden content |
| 2019-06-07 | bitcointalk pointer (thread 5151725) |
| 2019-06-20 | the Logic *The Warning* connection (hint) |
| 2019-10-10 | the main Reddit discussion opens (r/bitcoinpuzzles `dfwcqk`, 76 comments) — the OP names Logic's *The Warning* and the thread posts the full phase-labelled lyrics |
| 2019-10-11 | the eight tile filenames attested (the 2026 live tiles are creator-era) |
| 2020-01-14 | official hint — the roses-are-red poem ("the rabbit's nest may contain a whole lot more") |
| 2020-02-20 | official hint — Decentraland (the scene deployed 15:12:16Z; the creator's screenshot #1743 at 15:31:58Z, 19 min later; recovered CID-verified 2026-09-12 with its source-map TypeScript) |
| 2020-03-24 | **the confirmation wave** — six planted addresses funded in one day, each keyed by `sha256(stage answer)` with the answer's OP_RETURN: `1AD2wfwX…` **"GSMG.io: are you sure?"** (the stage-1 password; block 622767, tx `bd1b5d81…`) · `1Jqq37Kk…` **"GSMG.io: Right, this is causality"** (block 622762, tx `117e2796…`) · `1M5ypvDbp…` **"GSMG.io: You are here because 227 chars were correct"** (the 227-char phase-3 answer; block 622774, tx `62dbb701…`) · `1K23RS1y…` **"GSMG.io: phase3.2 pass OK"** (block 622767, tx `2f64b875…`) · `18CchrjA…` **"GSMG.io: part of the cipher"** (the 149-digit string; block 622766, tx `496ab2c7…`) · `1GyT5Wr…` **"GSMG.io: do you beleive me you need it?"** (`sha256` of the prize address itself; block 622762, tx `3891dd14…`) |
| 2020-04-03 | the "Good job, Neo!" pair funded (block 624209): 1,000 sat each to `148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ` (key = `sha256("gsmg.io/theseedisplanted")` raw, tx `364de511…`) and `13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp` (the same string bit-reversed, tx `722fbf35…`) — the first door confirmed in both readings |
| 2020-04-07 | `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` funded by the vanity wallet (no message) — identified 2026-12-11 as the vs-kangaroo-hybrid tool's tip address (the creator tipping the tool author), not a puzzle door |
| 2020-04-30 | the hints repo first publicly linked (r/bitcoinpuzzles `galkeh` → `github.com/puzzlehunt/gsmgio-5btc-puzzle`) — the repo's own earliest public attestation |
| 2020-05-09 | the phase-3.2.2 "key" `71e3af17…` claimed on Reddit (u/haiaune, countered in-thread "opens nothing") — the hash's earliest dated appearance; it resurfaces in the Telegram corpus 2024 ("part of the cipher - (1516)") |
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
| 2025-03→08 | the SalPhaseIon readings in the main Reddit thread: the N82BIV LSB claim (2025-03-29 — the source of the ledgered `web-n82biv-lsb-passphrase` attempt, negative), the "work-around for those stuck at 3.2" hypothesis + the unsourced "rabbit hole goes deeper" phrase (2025-08-14; oracle-negative) — the thread's 2025 activity heavily moderated (4/5 July comments removed) |
| 2026-01-01 | New Year's hint (binary) |
| 2026-06/07 | the hidden-laptop disclosure; "the 5 btc was never the actual prize — only a tiny fraction" |
| 2026-07-16 | the creator's last message before the November return (the earlier "silent since" note — superseded 2026-12-12: the Telegram record shows 19 direct creator posts on 2026-11-10 and 11-13, see `docs/GSMG_TELEGRAM_UPDATE_REVIEW_2026_11_17.md`) |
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

## Hint images — transcriptions

The raw hint screenshots live in `hints/`; each is transcribed below (the same
text is quoted beside the image in `README.md`, and the file-by-file index is
`hints/AGENTS.md`). Chat chrome (sender, timestamp) is kept where it is part of
the image.

| Date | Image | Transcription |
|---|---|---|
| 2020-01-14 | `2020-01-14-roses-are-red.png` | Telegram, `Jrk Bgrt` (admin), 03:38 AM: "Roses are White but often Red. / Yellow has a number and so does Blue. / Go back to the first puzzle piece without further ado. / It might have shown you only one door, beware that the rabbits nest may contain a whole lot more. / Hush hush." — then `Good luck 👍`. |
| 2020-02-20 | `decentraland-tg.png`, `2020-02-20-decentraland.jpg` | Decentraland screenshot, `February 20, 2020` (08:31 AM): floating text **"GSMG.IO 5 BTC PUZZLE CHALLENGE"**, a question-mark of white cubes, minimap **"GSMG.io Puzzle piece — -41,-17"**; "Decentraland: Type /help for info about controls" / "Press enter and start talking...". |
| 2020-04-08 | `2020-04-08.png` | Telegram, `Jrk Bgrt` (admin), 02:33 PM: "Humph. Hope, it is the quintessential human delusion, simultaneously the source of your greatest strength, and your greatest weakness." — then "(not a hint btw, just fooling around)". |
| 2020-05-11 | `2020-05-11.png` | Telegram, `Jrk Bgrt` (admin), 02:31 PM: "Let's see what bitcoin is worth the next halving and who knows what you'll find after opening the 2nd door. The price is in half, but what does it mean 🤔." |
| 2020-06-07 | `2020-06-07-salph-discord.png` | Discord `#Crypto_Puzzles`, `VrsN`, 07/06/2020 09:53: "SalPhaselon. Anybody there by now? We're stuck for over 2 months now. Just combine the last 2 hints and understand what the first door is, then you know what to look for." |
| 2020-08-02 | `2020-08-02.png` | Telegram: `senape` (10:46 AM): "I know, but they said that the second half will probably be used for another puzzle"; `Jrk Bgrt` (admin, 10:54 AM): "Or the same puzzle, or just not at all 🤷‍♀️."; (10:56 AM): "Really nobody managed to find the extra door, didn't expect that after the earlier pace of cracking things." |
| 2021-01-21 | `2021-01-21.png` | Telegram, `January 21, 2021`, `Jrk Bgrt` (admin), 04:35 AM: "Not to give any hints but a few might not require the internet anymore." |
| 2021-02-12 | `2021-02-12-salph-mention.png` | Telegram, `February 12, 2021`, `Deleted Account` (edited 09:43 PM): "summary: / #..# wasnt used. / 2nd way from start wasnt founded (shared). / blobs in mp3 didnt recovered. / \"salphaselon\" is unknown from where was taken and didnt confirmed. / more?" |
| 2021-03-01 | `2021-03-01-spelling-hint.png` | Telegram, `March 1, 2021`: a member posts a (partly redacted) image reading "…RED FO…" and writes "someone from england or america is here? this is old talk, now is FORTY but hundred FOUR = 104 is the fefefe square fefefe is 101 010" (03:15 AM), then "if you know how the array is indexed ofc" (03:16 AM). `Jrk Bgrt` (admin, 04:33 AM): "Ancient spelling 😄. One of the many many typos." |
| 2021-03-01 | `2021-03-01-primes.png` | Telegram, `Janusz Baran` (04:33 AM): "o thx you for answer :D" / "this is a hint !" / "just say which primes 2,3,5,7 we need use" / ":D" / "and will be fine :D". `Jrk Bgrt` (admin, 04:34 AM): "You are at the prime part already???". `Janusz Baran`: "there are too many combinations :(" / "yes". `Jrk Bgrt` (admin, 04:35 AM): "Oh wait, shouldn't have said that. That might have been a hint 😄." |
| 2021-03-14 | `2021-03-14.png` | Telegram, `Jrk Bgrt` (admin), 03:45 AM (replying to `Zil`): "I don't check the website logs. There aren't any tracking scripts either. People somehow now how to reach me on telegram and PM me, that's how I know :-). Although I can't prove it, we don't monitor the puzzlers progress in any way. I just read the chat and when I notice the address is empty I'll know how they did it. After the first stage was cracked within no-time I was afraid the entire puzzle would have been solved not too long after that. When people progress in salphation it might be cracked pretty soon. Breaking salphation, should be giving the feeling of the phase's name. Won't be easy but I've noticed how clever most of you are so I assume it will be cracked at some point, probably before next halving." |
| 2021-04-01 | `2021-04-01-april fool.png` | Telegram, `Jrk Bgrt` (admin), 07:29 AM: "R=18 / A=1 / B=2" — then "Could also be 21 or 1812 bit 🧐. Sometimes I'm glad I don't have to solve this puzzle myself." |
| 2021-04-16 | `2021-04-16-salph.png` | Telegram, 03:38 AM, a solver posts the SalPhaseIon page: "Hii / Nvm ive reched SalPhaselon! / This is the correct formatting if anyone wants to verify inthe future for the SalPhaselon part / You can even try a stab at it!" — followed by the long encoded stream (`dbbi…` letter block, `…shabefourfirsthintisyourlastcommand`, the `U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z…` AES blob, trailing `…shabefanstoo`). |
| 2021-05-06 | `2021-05-06-salph instructions.png` | Telegram, `Deleted Account`, 06:47 PM: "SHA-256(GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe)" |
| 2021-12-02 | `2021-12-02-another-door-hint.png` | Telegram, `December 2, 2021`, `Jrk Bgrt` (admin), 08:41 PM (replying to `Deleted Account`: "give a hint, pls, with the first day of winter 2021-2022 :) omikron colla…"): "There is / Another / D / O / O / R" |
| 2021-12-26 | `2021-12-25-hint.png` | Telegram, `Jrk Bgrt` (admin), 01:18 PM: "The previous \"there is another door hint\" is still a thing. We're not sure if anyone has found another door so far, and we can't check that... We've seen prime numbers being mentioned; well, that is definitely an aspect which is required to proceed. Furthermore, along the way, some characters need to be 'zeroed out'.. Best of luck and happy holidays! 🥂" |
| 2022-12-10 | `2022-12-10-cosmic.png`, `cosmic-duality-book.png` | Telegram, `December 10, 2022`, `barrystyle` (04:09 PM) posts `image_2022-12-11_07-09-14.png`; `December 11, 2022`, `Jrk Bgrt` (admin, 08:30 AM): "... That is very specific"; `barrystyle` (08:32 AM): "i googled a phrase which would be assumed to be part of a hint.. is about as vague as one can get given the pure amount of possibilities.." / "unless you've an awful tell" / "LOL"; `Jrk Bgrt` (admin, 08:33 AM): "If the puzzle is solved you'll see how scary specific that is 😂". Book cover: **"MYSTERIES OF THE UNKNOWN"** / **"Cosmic Duality"** over a yin-yang of two galaxies. |
| 2023-01-09 | `2023-01-09-prime-number.png` | Telegram, `January 9`, `Jrk Bgrt` (admin), 03:10 AM: "At least prime number is very important to get any further." |
| 2023-01-12 | `2023-01-12-theory of everything.png` | Telegram, 04:09 AM: "Focussing on the theory of everything is also still a valid path to reaching the private key." |
| 2023-02-23 | `2023-02-23.png` | Telegram, `February 23`, `Jrk Bgrt` (admin), 04:20 PM: a 33-line binary block (161 bytes), beginning `00100110 10100110 11000110 10010110 10110110`, ending `11110110 11110110 00110110 00110110 10100110 / 10011110`; byte order reversed + each byte bit-reversed → the "yellow blue primes matrix sumlist …" text. |
| 2023-08-03 | `2023-08-03-1.png`, `2023-08-03-2.png` | Telegram, `August 3`, `Jrk Bgrt` (admin), 01:50 PM (replying to `Zil`: "@SoWut please shine us some 'light'"): "Ok ok ok ok. I can't hold this one any longer." — then (01:51 PM) "Are you really looking for just the btc...?". (02:33 PM, replying to `Sid2408`: "But you can confirm if there is indeed a 3rd door that is yet to be foun..."): "I saw that you guys got really really far already." — then (02:34 PM) "Actually, the hardest part is done." |
| 2023-08-06 | `2023-08-06-1.png` … `-4.png` | Telegram, `Jrk Bgrt` (admin), 04:42 AM: "This may sound at little dramatic but if I suddenly can't answer you guys anymore, it was nice knowing you all ❤️." — (04:43 AM) "Oh, and be careful of what you get yourselves into. 😉"; `E` (04:44 AM): "???"; `Jrk Bgrt` (admin, 04:44 AM): "I'll not explain why." / "The puzzle talks for me."; `E` (04:44 AM): "???"; `Jrk Bgrt` (admin, 04:45 AM): "And don't worry, I'll just be here in the meanwhile 😉." — (06:05 AM, replying to `Sid2408`): "I wish only for that the puzzle provided some exciting pieces of information. That others have learned something new and that for some it is simply entertaining. I hope that the person who connects the last pieces for the 'main price' will thus get its hands on the private key and hold or spend it wisely, but mostly enjoy it. And lastly, I hope to witness the day that the last scene of mr. Robot becomes a reality." — (06:49 AM, replying to `Zil`): "Something was solved rather... remarkable."; `RdfBbx 🧑‍🚀` (06:51 AM): "Has anyone passed the salvation part?"; `Jrk Bgrt` (admin, 06:53 AM): "Partly."; `ArchOptic` (06:55 AM): "Don't give away too much. Especially if someone is close!"; `Jrk Bgrt` (admin, 06:56 AM): "I won't!"; (07:00 AM): "Ok, although I somehow feel the need to have my eyes at this chat all for sudden it's time for me to shut up again and see my little ones play in an obstacle parc here on France. Ciao!" — (06:12 AM): "Probably the last hint: / Once you hit a \"ying yang\", you'll be able to solve it the same day." |
| 2024-04-10 | `2024-04-10.png` | Telegram, `Jrk Bgrt` (admin), 12:21 PM: "1357 blocks to go" |
| 2024-04-19 | `2024-04-19-1.png`, `2024-04-19-2.png` | Telegram, `Jrk Bgrt` (admin), 06:10 PM: "Happy halving everyone!" — (06:15 PM) "For those that still haven't solved the puzzle. There are few prizes to win besides the banter in this chat. A private key, some 'obscure' intel, or what I hope most of you have discovered by now, the most obvious reason to make sure you hold on to Bitcoin 😉."; `gnomad` (06:29 PM): "you were right"; `Jrk Bgrt` (admin, 06:29 PM): "16$ fee. Damn." / "Well, anyway, see you in 4 years! Good luck you all."; (06:31 PM): "Me? No. Don't know that guy." |
| 2026-01-01 | `2026-01-01-new-year-hint.png` | Telegram, `Jrk Bgrt` (admin), 08:15–08:19 PM: five "…" messages, then a 33-line binary block beginning `01001000 01100001 01110000 01110000 01111001 00100000 01101110 01100101 01110111 …` and ending `… 01101100 01101001 01101110 01100101 00101110`; reactions ❤️ 10 · 🔥 2 · 👍 2 · 😂 2. Decodes to "Happy new year! Make the best of everything. Oh, and here's a 'tiny hint' <3." |
| 2026-07-12 | `2026-07-12-official-hint.png` | Telegram, `Jrk Bgrt` (Admin), 06:51 PM: "My close friends have the best chance of solving it (a few tried). But they don't have the skills some of you do." — then "NOTE: that is a hint." |
| 2026-07-12 | `2026-07-12-other-msg.png` | Telegram, `Jrk Bgrt` (Admin), 07:08 PM (replying to `Σ...`: "You know what. @SoWut this isn't a request for a hint but I don't thin..."): "Oh... and before I fall asleep. I want to assume it is quite clear I held quite a secret in my head which I seriously wanted to share with the planet... for those who can understand what I meant..." — then (07:10 PM) "The \"5\" btc was never the actual prize. That was only a tiny fraction." |
