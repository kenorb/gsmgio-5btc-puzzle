# Public recheck — 16/09/2026

**No new solution or confirmed new operation was located in the sources
consulted.** This conclusion is restricted to the queries below, not to the
whole internet or to private groups.

## Original repository

Via API, the 15 most recently updated issues/PRs, open or closed, were
retrieved, along with the comments updated since 11/09/2026 00:00 UTC.
The comments query returned one item and no next-page link.
The most recent item is still from 11/09/2026 01:43:37 UTC, already recorded
in the previous query. The promise to send a signature is not proof of
possession of the key; the retrieved reply does not contain that signature.
[Discussion #99](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/99#issuecomment-5628153255).

Local files: `issues.json`, `comments.json`. The enumeration of 15 issues
does not constitute a complete inventory of the repository; it served to check
the most recently updated items.

The recheck found a discrepancy in the hash annotated in the compact summary
of the previous query. The current body was then compared with the full file
`session_2026-09-11/github_99_comments.json`: the 2.362 characters are identical,
with SHA256 `0d8d8f3764ce7b67a8d26ac2f224c48071940d0d2b629899c905e7ff6f22b6a7`.
The conclusion of no new comment uses that full file and the
API IDs/dates; it does not depend on the discrepant hash of the old summary.

## Naddiseo's fork

The [fork indicated by the contributor](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/105)
has only the `master` branch in the API response. The old reference
`notebook-solutions` returns 404. The complete tree of `master`, without truncation,
was pinned at commit `81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac`.
The most recent reported push is from 05/09/2026.

The [SalPhaseIon notebook](https://github.com/Naddiseo/gsmgio-5btc-puzzle/blob/81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac/salphaseion.ipynb)
documents the known conversions but ends leaving DBBI and FAED without
decoding. The cells were read as data; no code obtained from the
network was executed.

Three notes marked as unverified were also examined:

- The counts of 9 yellow cells and 15 blue ones and their relation to the final
  bits of the URL are the same ones already checked locally.
- The FEFEFE note distinguishes the parity interpretation from the incorrect
  claim that the cell would occupy spiral index 104.
- The 1141 note presents an extraction of the speech and reports a negative result.
  It provides no password or validated derivation for the final step.

A logical limitation deserves record: the colored bits being determined
by the URL **does not prevent** their counts from being reused as a parameter
of another step. The observation provides no information beyond the URL, but
that is not enough to exclude a rule that uses 9 and 15.

This point motivated the bounded hypothesis **counts → primes of indices
9/15 → weights 23/47 → matrix sums**, examined in the
[execution report](../count_prime_matrix_2026-09-16/REPORT.md).
It was not presented by the fork as a solution, and the local tests were negative.

Sources consulted: [counts note](https://github.com/Naddiseo/gsmgio-5btc-puzzle/blob/81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac/unverified/phase0_yellow_blue_counts.md),
[FEFEFE note](https://github.com/Naddiseo/gsmgio-5btc-puzzle/blob/81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac/unverified/phase0_fefefe_parity.md) and
[1141 note](https://github.com/Naddiseo/gsmgio-5btc-puzzle/blob/81f68e5073a7ad0a002acd2a2db0b6bcfa0570ac/unverified/phase3.2_1141.md).
