# zlib streams after decimal substitution

**No final password was obtained.** The no-zeros reading was excluded by
two implementations. The extension with zeroable letters was interrupted
with pending states and remains inconclusive; no process of this search
is still active.

## No-zeros reading: concluded

DBBI and FAED, in both senses, represent complete decimal integers, with
any bijection between `a..i` and `1..9`. The minimal bytes are read from
the most significant to the least significant. The required format is
zlib with DEFLATE, without a preset dictionary, consuming all bytes.
Its structure comes from
[RFC 1950](https://www.rfc-editor.org/rfc/rfc1950.html) and
[RFC 1951](https://www.rfc-editor.org/rfc/rfc1951.html).

The [previous header test](../substituted_format_headers_2026-09-16/REPORT.md)
left nine intervals in this reading. The prefix search examined 1,391
nodes and rejected the nine. Eight planted integers, provided as exact
intervals, were recovered in the controls. Those controls verify the
search's consistency, not blind discovery of the puzzle's method.

A second implementation, in Python, directly enumerated the `9!`
bijections in each field/sense: **1,451,520 configurations**. It
recomputed each integer and its bytes, checked the header and called
zlib independently of the searcher.

| Field | Sense | Bijections | Compatible headers without FDICT | Valid streams |
|---|---|---:|---:|---:|
| DBBI | Original | 362,880 | 0 | 0 |
| DBBI | Reversed | 362,880 | 720 | 0 |
| FAED | Original | 362,880 | 600 | 0 |
| FAED | Reversed | 362,880 | 0 | 0 |

All 1,320 integers with compatible headers caused a data error on
decompression. There was no output-limit overflow nor inconclusive
classification in this enumeration. [Exhaustive check](pilot_independent.json).

## Zeroable letters: partial investigation

The extension allows each occurrence of up to two selected letters to be
zero or the assigned digit. There are **546 intervals** with compatible
headers without FDICT. Each interval received limits of 100,000 nodes,
fifteen seconds and 1 MiB of output. A hit limit does not mean
rejection.

The first twelve complete run records hit the node limit. They cover six
intervals of DBBI original with `b` zeroable and six with `a,b`
zeroable: **1,200,000 nodes**, 599,978 rejection certificates and
**502 pending states**. None of those twelve intervals was finished.
The other 534 intervals were not fully searched. An interval running at
interruption time does not enter the preserved counts.

The expansion was interrupted because the first cases already produced
large inconclusive trees. The records remain preserved. The progress
file is historical, not evidence of a live process. The searcher has no
automatic resume and refuses to overwrite its existing journal.

An independent check of the twelve records reconstructed all branches
and verified the 502 pending states. For the numeric extremes, it used
dynamic programming of digit assignment, instead of the weight ordering
used by the searcher. It validated all numeric certificates and
**599,846 decisions over zlib prefixes** with the Python interface. This
certifies the partial work; it does not close the missing states.
[Partial verification](partial_verification.json).

## Limits and files

Streams with a preset dictionary, raw DEFLATE, bytes in reversed order,
removed parts or added prefixes were not tested. The no-zeros negatives
do not extend to the with-zeros case. No decompressed material was
generated to test as an AES password or private key.

- [Pilot specification](pilot_spec.json), [results](pilot_summary.json).
- [Extension specification](spec.json).
- [Interruption state and journal hash](interrupted.json).
- [Prefix search](../../solver/substituted_zlib_search.cjs).
- [Interrupted extension program](../../solver/substituted_zlib_campaign.cjs).

The pilot was run by `node solver/substituted_zlib_search.cjs pilot`.
The extension was started by `node solver/substituted_zlib_campaign.cjs`
and interrupted with exit code 1. Do not rerun those commands over the
same files. The artifacts explicitly distinguish the concluded pilot
from the open extension.
