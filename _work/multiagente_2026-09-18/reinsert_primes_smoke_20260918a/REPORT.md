# Reinsertion of the primes into L83/L84

## Hypothesis

Placing the prime p itself into the logical b/be markers of DBBI, keeping a1z26 on the non-primes, summing all exact rectangular grids and testing the lists as numeric passwords composed with the two internal clauses already decoded.

## Difference from the previous coverage

The structural matrixsumlist round tested residues, sequences with markers zeroed/as bits and matrix fillings. This test uses p as the numeric value of the marker before the sums.

## Sources of the clauses

1. `lastwordsbeforearchichoice` - README.md: z segment #1 of the final page, a-i,o -> decimal -> hex -> ASCII.
2. `thispassword` - README.md: z segment #2 of the final page, a-i,o -> decimal -> hex -> ASCII.

## Scope

- Segmentations: L83 and L84.
- Marker modes: both (`b` and `be` receive the prime itself), only `b` with `be=0`, only `be` with `b=0`.
- Exact grids: all factorable rectangles of 83 and 84.
- Lists: row and column sums, direct and reversed.
- Serializations: concatenated decimal and decimal with commas.
- Compositions: isolated material; material before/after each clause; `lastwordsbeforearchichoice + material + thispassword`.
- Password forms per material: `raw` and lowercase `sha256hex`.

## Controls

```json
{
  "phase2_evp_sha256": true,
  "checkerboard_3_2_2": true,
  "planted_rectangular_sums": {
    "passed": true,
    "values": [
      2,
      3,
      5,
      7,
      11,
      13
    ],
    "expected": {
      "rows": [
        10,
        31
      ],
      "rows_rev": [
        31,
        10
      ],
      "cols": [
        9,
        14,
        18
      ],
      "cols_rev": [
        18,
        14,
        9
      ]
    }
  },
  "matched_null_conservation": {
    "passed": true,
    "checks": {
      "83": {
        "same_marker_bits": true,
        "same_residue_counts": true,
        "same_physical_length": true,
        "physical_length": 91
      },
      "84": {
        "same_marker_bits": true,
        "same_residue_counts": true,
        "same_physical_length": true,
        "physical_length": 91
      }
    }
  }
}
```

## Result

```json
{
  "status": "complete",
  "real": {
    "materials": 2016,
    "aes_decisions": 24192,
    "padding_hits": 98,
    "semantic_hits": 0,
    "key_hits": 0,
    "max_printable": 0.5063291139240507,
    "unique_material_sha256": 1620
  },
  "null": {
    "runs": 1,
    "materials_per_run": 2016,
    "aes_decisions_per_run": 24192,
    "padding_hits": {
      "min": 97,
      "max": 97,
      "mean": 97.0,
      "real": 98,
      "expected_per_run": 94.5
    },
    "semantic_hits_total": 0,
    "key_hits_total": 0,
    "max_printable": 0.4810126582278481
  },
  "hard_hits": 0,
  "elapsed_seconds": 5.047
}
```

All plaintexts with valid padding were preserved in `paddings.jsonl`,
with the full body in hexadecimal. Semantic or key hits stay in
`hard_hits.jsonl`. The null shuffles only the residues, preserving the positions and
types of the logical markers and the letter counts of the residue.
