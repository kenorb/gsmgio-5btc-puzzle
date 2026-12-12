# Telegram record review — 2019 (retrospective)

Retrospective review of the launch year, compiled 2026-12-12 from the
2026-07-26 baseline export's transcript-aligned record (the early pages carry
no timestamps of their own; every date here is transcript-aligned). Authors
are named as the chat knew them; creator-voice attributions are probable, not
certain. This review adds no new oracle runs — it fixes the year's record and
its fates.

## Scope

The group opened 2019-04-20, minutes after the puzzle went live, and the
launch-era conversation runs to early May 2019; the chat then goes quiet
until late September. High signal, low noise — the canonical origin record.

## What the creator said

- Launch day, minutes after the first solve: **"Ok.. somebody has cracked the
  first code."**
- The 2020 policy, stated in 2019: **"In case the private key hasn't been
  found in 2019 we'll release a tiny hint at the start of 2020… Can the
  private key be retrieved without that hint? Yes."**
- The typo hint (May 2019): **"Here's the hint in order to bypass the
  mistake: giveit = givetit"** — the phase-3 riddle's `giveitjustonesecond`
  entry depends on it.
- He confirms a team **"made an unbelievable amount of progress in just one
  day"**.
- The creator posts as **SoWut** as well as Jrk/Jrk Bgrt (the `@SoWut` tag
  and later "SoWut's reply" references fix the account).

## What the solvers established (all later verified)

- **EwoutM** (admin) hosts; **numzmt, silver_anth, RKT, Pixel75, Trin,
  nieods** work the mechanics live: the 14×14 square spiral — **"Blue is 1,
  yellow is 0. and go around as you did"**, **"Start top left"**, the colored
  dots as path-control markers ("each 8 must be coloured for checking a right
  path of spiral") → `gsmg.io/theseedisplanted`.
- The **stage-1 password-check hash is shared for offline verification**:
  `5ac407837447fba24ba2802e4d1e9aecb4580aa29fef1088cc387c180b746f75`.
- The **hidden HTML form** is found ("press F12… remove the css that makes it
  hidden").
- **Logic's *The Warning*** is identified as the phase-1 source.
- The **openssl AES-256-CBC `-md sha256` workflow** is established — the
  convention every later stage reuses.
- Phase naming settles ("Phase 0 = Rabbit Phase 1 = Images Phase 2 = AES +
  riddle Phase 3 = AES"); the **seven parts** and the **227-character
  phase-3 password** are first mentioned this year.
- Decentraland: **"Only -41,-17 matters"** — the coordinates were solved in
  2019 (the creator later confirms they "won't help with finding the private
  key").

## Claims and their fates

- **FA** — banned social engineer; the year's only troll entry.
- No false-solve arcs; the 1/256 padding false-positive problem is not yet
  discovered (it enters the chat in 2024).

## Disposition

The year is the puzzle's canonical origin record: spiral direction, color
bits, the stage-1 hash, the typo hint, the creator's hint policy, and the
AES workflow — all first-hand and later confirmed by the research page's
replay. Nothing in this window was ever contradicted.
