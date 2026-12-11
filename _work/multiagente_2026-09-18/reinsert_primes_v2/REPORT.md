# Reinsertion of the primes into L83/L84

## Hypothesis

Placing the prime p itself into the logical b/be markers of DBBI, keeping a1z26 on the non-primes, summing all exact rectangular grids and testing the lists as numeric passwords composed with the two internal clauses already decoded.

## Difference from the previous coverage

The structural matrixsumlist round tested residues, sequences with markers zeroed/as bits and matrix fillings. This test uses p as the numeric value of the marker before the sums.

## Sources of the clauses

1. `lastwordsbeforearchichoice` - README.md: z segment #1 of the final page, a-i,o -> decimal -> hex -> ASCII.
2. `thispassword` - README.md: z segment #2 of the final page, a-i,o -> decimal -> hex -> ASCII.

These clauses were used as literal labels already decoded from the final
page. They are not "last words" extracted from real statements by the Architect, nor
do they depend on the editorial layout of the monologue in the README.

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
    "runs": 100,
    "materials_per_run": 2016,
    "aes_decisions_per_run": 24192,
    "padding_hits": {
      "min": 80,
      "max": 125,
      "mean": 97.48,
      "real": 98,
      "expected_per_run": 94.5
    },
    "semantic_hits_total": 0,
    "key_hits_total": 0,
    "max_printable": 0.5822784810126582
  },
  "hard_hits": 0,
  "elapsed_seconds": 283.75
}
```

The field `materials=2016` counts surface occurrences: grid/list/
serialization/composition. Of those occurrences, `unique_material_sha256=1620`
are distinct textual materials; duplicates arise from degenerate grids and
symmetric lists that generate the same string.

### Post-round statistical correction

The preserved v2 execution in `summary.json` reported `expected_per_run=94.5`,
that is, `24192 / 256`. The historically correct expectation for valid PKCS#7
padding is the geometric sum:

```text
24192 * sum(256^-k for k=1..16) = 94.87058823529412
```

That correction changes only the expected statistic. The 2,016 materials, the
24,192 real AES decisions, the 98 real paddings, the 100 nulls and the 9,846
plaintexts with preserved padding do not change. The traceability stays in
`post_run_correction.json`: the executed script was
`8463ed68c6f952ebf83229ff743d4055963eeb91c112439e484b3fc9f4469a8b`; the final
script, with the corrected expectation formula and `--out` guards, is
`c335e1aea6df75b8efbf9e3ce5e11831760075c4175c38057bdc69eab4b4aa9b`.

### Independent review

`campaign_review` independently reproduced the 98 real paddings using
`raw` and `sha256hex`, confirmed 24,192 AES decisions, 100 nulls and 9,748 paddings
on the nulls, and verified that the 9,846 records of `paddings.jsonl` match the
summary. It also confirmed that the final script resolves `--out` under `_work`,
requires a new destination and does not delete old evidence. The delta between the
executed hash and the final hash was reproduced as only the statistical
correction `/256` -> PKCS#7.

`oracle_review` also reviewed by inspection, without altering or re-running. It
found no failure that invalidates the negative, but recorded four limits:

- Incomplete provenance: `gsmg_common.py` imports `oracles.py` by a fixed path
  from the main checkout; that module and the README it reads are not
  in `spec.source_hashes`.
- `--nulls` is not validated before the search; v2 was not affected because it used
  exactly 100 nulls.
- If any key hit existed, `semantic_hits` and `key_hits` could
  double-count in `hard_hits`; v2 has both at zero.
- The null shuffles L83 and L84 separately. It preserves each segmentation, but
  does not preserve the joint relation `residue84 = residue83 + "e"`.

All plaintexts with valid padding were preserved in `paddings.jsonl`,
with the full body in hexadecimal. Semantic or key hits stay in
`hard_hits.jsonl`. The null shuffles only the residues, preserving the positions and
types of the logical markers and the letter counts of the residue.

Conclusion: no material of this finite coverage produced a semantic plaintext,
a nested blob or a key for the targets of the dual oracle. This refutes only the
family specified above; it does not prove the total family of `matrixsumlist` or of
`yellowblueprimes`.
