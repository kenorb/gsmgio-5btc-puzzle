# Lists with reinserted primes followed by clauses

**Negative in the finite complement; no authenticated opening or key.**

## Hypothesis and novelty

The order `matrixsumlist lastwordsbeforearchichoice` could call for a numeric
list followed by a clause. The lists come exclusively from the logical grids
L83/L84 with the prime p reinserted into the markers and a1z26 in the remaining
positions: the same three modes, exact rectangles, sums and serializations of
[reinsertion v2](../reinsert_primes_v2/REPORT.md).

The 336 records of isolated lists contain **270 unique bases**. The generator
reproduced that set byte for byte before composing the passwords. Only the two previously recorded clauses were used:

- `reinsertingtheprimebasicsafterwhichyouwillberequiredto`: authenticated text
  of phase 3.2; choosing the excerpt from REINSERTING up to before SELECT is interpretation.
- `sheisgoingtodieandthereisnothingyoucandotostopit`: sentence in the script of
  27/10/2001, page 122A/PDF 130, before Neo's movement to the door. The script
  predates the film and does not prove the final cut.

There is no separator between the list and the clause. The literal
and lowercase SHA256 hexadecimal forms were tested, without adding prefixes or other cuts.
The [overlap audit](../reinsert_architect_evidence/REPORT.md)
found zero coincidences among the 1,080 passwords against 14 corpora from 13 campaigns;
this does not demonstrate absence across the entire unpreserved history.

## Controls and execution

Phase 2/causality, the checkerboard of phase 3.2.2, planted rectangular
sums, conservation of the nulls and a synthetic composed password that opens AES in
both KDFs and reveals a planted key at offset 7 passed. The isolated oracle tests
both addresses, both P2PKH serializations and textual codecs. Real hits, if
there were any, would require confirmation by python-ecdsa before recording.

| Measure | Result |
|---|---:|
| Bases / materials / unique passwords | 270 / 540 / 1,080 |
| AES decisions: three blobs x SHA256/MD5 | **6,480** |
| Complete plaintexts with valid padding | 31 |
| Raw32 big-endian windows of those plaintexts | 16,464 |
| Semantic candidates / keys of the targets | **0 / 0** |
| Matched nulls | 100 |
| AES on the nulls | 647,808 |
| Paddings on the nulls / semantic candidates | 2,515 / 0 |

The nulls shuffle the non-prime residues of each segmentation, preserving
counts and the position/type of the markers. The number of unique passwords varies from
1,064 to 1,080 per replica; there is no global p-value. ECC was not run on the nulls.
The shuffling is independent per segmentation and does not preserve the joint
relation `residue84 = residue83 + e`.

All paddings, including the nulls, were preserved in `paddings.jsonl`.
`passwords.jsonl` contains the passwords and provenance. Those files stay local.
The summary does not disclose keys. [Specification](spec.json), [controls](controls.json)
and [result](summary.json) distinguish real data from nulls.

## Traceability and reproduction

This v2 execution is the reference. `reinsert_architect/` had identical numbers,
but v2 adds hashes of the dependencies actually imported in the original
checkout and a snapshot of the DBBI/blobs used. The two executions **are not summed**.
The old version is preserved as `reinsert_architect_v1.py`; the current version
is [reinsert_architect.py](../../../solver/multiagente_2026_09_18/reinsert_architect.py).
The nine dependency hashes checked before/after; the original checkout
was only read.
A reviewer independently reproduced the 31 plaintexts from the snapshot
of the blobs, checked the 1,080 passwords and recounted the 16,464 windows. The 2,546
real/null padding records are identical across the two executions; the repetition
added no candidates nor coverage.

```powershell
python -B solver/multiagente_2026_09_18/reinsert_architect.py --out _work/repro_reinsert_architect
```

Use the Python 3.12 indicated in AGENTS.md and a new directory. The negative covers
exactly the declared compositions. It does not cover raw32 little-endian, other
clauses, representations, KDFs or concatenation orders.
