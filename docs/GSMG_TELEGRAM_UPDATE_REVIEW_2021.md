# Telegram record review — 2021 (retrospective)

Retrospective review compiled 2026-12-12 from the baseline export's
transcript-aligned record (windows: Aug 2020 – Jan 2021, ~Mar/Apr 2021, Apr
2021 – Apr 2022). Authors as the chat knew them; creator-voice attributions
probable, not certain.

## Scope

The Saber era, the Decentraland field trips, and the year SalPhaseIon went
public. Noisy but important.

## What the creator said

- Mid-2021: **"Fyi. Another person (or team) made it to salph."** and
  **"Breaking salphation, should be giving the feeling of the phase's
  name… probably before next halving."**
- The SalPhaseIon entry rule: **"You dont have to hash the text to get into
  salph you just have to decrypt the text."**
- Christmas 2021 hint: **primes are required** and **"some characters need to
  be 'zeroed out'"** — the hint that launches the zeroing hunt.
- He confirms ~3–4 people/teams are on "salph" and that he **doesn't check
  the website logs**.

## What the solvers established

- **Both prize pubkeys posted** (uncompressed
  `04f4d1bb…33559`, compressed `03f4d1bb…5a464`).
- **Two planted addresses named for testing** (Saber's list):
  `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` and
  `13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp` — with the advice *"check what you
  found against these two address instead of attacking server"*.
- **lelicopter** extracts **`HASHTHETEXT`** from the Decentraland parcel MP3
  (split stereo, invert one, mix, spectrogram) — deliberately uppercase; the
  recipe is a Telegram-dropped hint, not in the original puzzle.
- The **Decentraland coordinate map**: spawn (2,0), museum (32,82) playing
  "Clubbed to Death", the GSMG parcel (-42,-16), the ZION booth (4,15)/(15,4),
  the zion maze (-16,-42).
- **SalPhaseIon goes public (April 2021)** after a dispute: **Elliott567**
  posts the full `d b b i b f b h…` string plus
  `s h a b e f o u r f i r s t h i n t i s y o u r l a s t c o m m a n d` and
  a U2F blob; **RB** posts the complete SalPhaseIon AES blob. **Saber**
  decodes `lastwordsbeforearchichoice` / `thispassword` from the a-i-o runs.
- **Saber's durable hits** (amid the noise): the Decentraland audio recipe,
  *"aaa connected enf" = Baconian + IBM EBCDIC Italy 1144*, *"beautiful
  strategic position" = Beaufort, straddle and Transposition*, *"One for one,
  four for one cp1141"* — all later matched facts. His honeypot server
  (`176.9.51.94/~charkhpa/…`) is exposed the same era.
- **The departing player's critique**: the causality brainwallet
  `1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ` existed **uncompressed since 2013**;
  the creator's OP_RETURN was added on the compressed side; OP_RETURNs are
  searchable by parsing hex `47534d472e` ("GSMG.").
- dbbib prime-pattern analysis begins (b's at prime positions 1–11, "BE"
  separators, "ABE" end-stop); `app.js` **"LINE 21, GET RID OF DUST"**;
  *"there are at least 3 unsolved aes. one in phase3, two in salphaseion"*;
  **"Shabef = SHA256"**; the two `/puzzle` pages (image vs VueJS) noted;
  upside-down Animatrix text (B1-66ER); "11110 / 10 01".

## Claims and their fates

- **Saber's "swept key" claims** — all unverified; his sold "hints" and
  self-contradictions make him the register's defining case, yet several of
  his technique claims later matched facts. Treat everything else as noise.
- The `#fefefe` square as a second-door candidate; the counterclockwise
  spiral → `gsmg0io/vjeseefisrnapvef` (ASCII shifted by 2); Baudot/ITA2 —
  dead ends.
- Vanity-address consensus forms; `gsmg.io/Puzzle` vs `/puzzle` differ.

## Disposition

The year SalPhaseIon's contents became public knowledge, `HASHTHETEXT` got
its provenance, the pubkeys were disclosed, and the planted-address testing
began. The Saber saga is the era's cautionary tale: verify the claim, not
the claimant.
