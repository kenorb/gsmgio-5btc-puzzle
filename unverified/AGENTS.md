# unverified/ — the upstream solution-PR convention

**The name stays.** This directory exists because the upstream
`puzzlehunt/gsmgio-5btc-puzzle` repository defines it: solution PRs land
here, at this path, with an entry linked in [`README.md`](README.md)'s
table. Renaming it would break the convention upstream contributors and the
fork-merge flow expect (`FORKS.md` records it as "unverified solutions, per
the upstream convention").

## What is here

Two tiers:

1. **Upstream material** — [`README.md`](README.md) (the upstream index:
   *"a list of currently unverified, or unverifiable, solutions… add a new
   file and link it in this readme"*) and
   [`sample_3.2_attempt_1.md`](sample_3.2_attempt_1.md) (the upstream's own
   sample placeholder).
2. **Merged/annotated entries** — each already carries its verdict in the
   README table:
   - [`11110.md`](11110.md) (Naddiseo) — the EO11110/5binary LSB reading;
   - [`phase3.2_1141.md`](phase3.2_1141.md) — the "YourLife" slice at index
     1141;
   - [`phase0_fefefe_parity.md`](phase0_fefefe_parity.md) — the fefefe
     parity reading (hex-digit parity gives 42; the "104 half" does not
     hold);
   - [`phase0_yellow_blue_counts.md`](phase0_yellow_blue_counts.md) — the
     9/15 counts restate the URL's low bits, so they are not a new input.

## Rules

- **Nothing here is a result.** The directory's contents are unverified or
  unverifiable by definition; the 1/256 padding rule applies to every
  "it decrypted" claim, and a length/count rhyme is not a selector. The
  README table's verdict column is the status of record — keep it current
  when adding or adjudicating an entry.
- **New solution PRs land here**, not in `docs/` — `docs/` is the audited
  record; this is the intake queue. A new entry: add the file, link it in
  the README table (name / phase / link / description), and state the
  verification status in the entry itself.
- **Promotion path:** an entry that verifies against the escrow or the
  certified oracle graduates into the audited record (`docs/` family +
  `VERIFICATION.md`), and its README row says so; everything else stays
  here with its verdict.
- **Do not delete upstream files** (the README, the sample) — they are the
  convention's anchors; annotate instead.
- The 2026-12-12 pass checked these entries against the record: the
  yellow/blue counts and the fefefe parity readings are absorbed into the
  colour-census work (see `docs/GSMG_SALPHASEION_COMPLETION_PLAN.md` and the
  root `ENDGAME.md`'s refuted table); none of the five entries is a route
  to the prize.
