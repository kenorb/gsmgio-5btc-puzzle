# Binary labels 0/1/removal and Bacon alphabet — 15/09/2026

**No final password.** Hypothesis: each of the nine symbols of DBBI/FAED receives a fixed label
(0, 1 or removal); the retained sequence, in both directions and both bit orders, is read as
printable 7/8-bit ASCII (plus TAB/LF/CR) or as a 24/26-letter Bacon alphabet, with an optional
zero tail smaller than one unit.

| Item | Value |
|---|---|
| Label maps | 19,683 (3⁹) |
| Decodings | 629,856 |
| Accepted by the grammar | 32,474 → 23,350 distinct candidates |
| Passwords tested | 92,818 → 556,908 AES decisions (3 blobs × 2 KDF) |
| Valid paddings | 2,193 (expected ≈ 2,176) |
| Highest printable fraction | 0.58 (noise) |
| Controls | 8 (formats and homophones) |

Result: no authenticated opening and no key of the prize. Artifacts: `summary.json`,
`independent_verification.json`. This report was written on 17/09/2026 from the summary,
because the original round left no report.
