# Cover: coordinates of the two stars

**Negative in the declared finite family; no authenticated advance on the puzzle.**

The recovered image was available and was erroneously treated as missing
in the `operador_ensinado` round. The creator's endorsement is a reply to the
cover attachment; it does not demonstrate cryptographic use of coordinates. Provenance: semaj #8310
and reply from Jrk Bgrt #8311, December 2022; later forward #48646.
There is no hash of the original 2022 file in the export, so the identity of that
original cannot be asserted by cryptographic comparison. The recovered copy
is 377x499 pixels and has SHA256
`3a9b0a6ecacef83e1ef9f688303105570b3dcae95fd82be75f1fcbd2f5fddd04`.

## Hypothesis fixed before AES

The centers of the white star and of the yellow one, in integer coordinates or on a
14x14 grid, could provide numbers for a password. Two reading directions of the
points/axes were tested, bases 0/1, decimal concatenation, comma and space, coordinates,
sums and differences. Materials enter as a literal password or SHA256 hexadecimal string.
No threshold was tuned against the cryptographic result.

The code measures the largest 8-connectivity components in a fixed region
that excludes the frame. It uses four predefined luminosity thresholds
(140/170/200/220) and the white/yellow masks declared in the script. The four
independent measurements were reproduced by the orchestrator.

| Threshold | White center (x,y) | Yellow center (x,y) |
|---:|---|---|
| 140 | 202.601881; 248.620690 | 203.006637; 349.347345 |
| 170 | 202.884259; 248.592593 | 202.873563; 349.183908 |
| 200 | 202.817460; 248.515873 | 203.024490; 349.746939 |
| 220 | 202.833333; 249.200000 | 202.864865; 349.805405 |

The alignment is nearly vertical and the separation is approximately the radius of the disk:
the expected geometry of yin-yang eyes. There is no privileged integer derived
independently. The yellow star's line rounds to 349 or 350 depending on the
threshold, and the extremes-based model may shift the white line between cells.
The discretizations are applied to the original centroids, before rounding
pixels; this avoids creating an artificial tie at 6.5.

## Effective coverage

- **192 unique materials**, **384 unique passwords**, **2,304 AES decisions**:
  SMALL, TAIL32 and COSMIC, EVP-SHA256 and EVP-MD5.
- 14 plaintexts with padding, all preserved in full; zero semantic
  signals. Largest printable fraction: 0.4430.
- 384 password hashes tested as scalars and 6,911 raw32 big-endian windows
  of the plaintexts, against both addresses and both P2PKH serializations: zero.
- 100 nulls by joint rigid rotation of the four pairs, preserving the measured
  geometry and applying the same generator. The number of distinct passwords varies after
  discretization; a p-value of artificially equal populations is not presented.
  Null without ECC, with padding plaintexts preserved in full.

Controls: phase 2/causality; the real checkerboard of 3.2.2; AES planted by the same
derivation of the coordinates; 14x14 cells measured with asserts; hashes of the sources
and of the code checked before and after. An independent Python reviewer examined the
generator, the null rotation and the ECC confirmation of the positives.

[Specification](spec.json) - [Controls](controls.json) - [Results](summary.json).

## Reproduction and limits

```
python solver/multiagente_2026_09_18/cover_geometry.py --image COVER_PATH --out _work/repro_cover
```

Use the Python and dependencies described in AGENTS.md, inside this worktree.
It requires a new directory. The cover file stays local. The previous round `cover/`
produced identical numbers; `cover_final/` adds full traceability
and is the reference execution. The two are not summed as new attempts.

This negative does not exclude other readings of the cover, star names or arbitrary
geometries. Without a hint of a specific operation, we will not widen this family
merely because other parameters are possible. Raw32 little-endian and the ECC of the nulls
are not part of this experiment.
