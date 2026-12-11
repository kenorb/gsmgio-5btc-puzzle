# Multi-agent round — coverage recovery and finite hypotheses

**Status: completed; puzzle not solved.** Work restricted to the worktree
`gsmgio-5btc-puzzle-oraculo-duplo`, branch `codex/oraculo-duplo`. The main checkout
provides read-only sources only. No transaction was built.

## Method and result criterion

Six independent fronts confronted sources, code, corpus and negatives;
findings were shared before selecting the experiments. Independent reviewers
check controls and coverage. A full key match with one of the two addresses or a
semantically verifiable AES opening is required; padding, textual score and
predicted counts do not constitute a solve.
`17ucy...` is the destination of the halvings; its prize condition remains unconfirmed.

This round does not start from a new statement by the creator. It reopens only concrete
implementation gaps, recoverable material and two finite operations identified
by the critique of the previous reports. It does not conclude the puzzle is impossible.

## Reproduced corrections

1. **Reverse EBCDIC.** The isolated oracle covered `decode(cp273)`, but the authentic
   antecedent of phase 3.2 uses `ASCII.decode(cp273).encode(latin-1)`. All 1,539
   bytes of the Beaufort match at offset 447 of the authenticated plaintext. The new
   view inverts that transformation, preserves offsets and uses a delimiter for
   unrepresentable characters. Full-table controls, hex64/WIF,
   internal cuts and nulls passed. [Audit](codecs/REPORT.md).
2. **COSMIC with an interrupted scanner.** The complete binaries were available,
   but the Go log records out of memory and empty result files. The total
   number of windows in the old report was computed beforehand, not proof
   of completion. The two binaries were recovered, without repeating the AES searches.
3. **Bifid with discarded tails.** Two logs preserve password, length and
   `head48`; 49,232 AES records were reproduced with exact prefix and length.
   The tails enter the new corpus. One 17-byte orphan line was
   shown redundant, already contained in payload 191126.
4. **Stream-mode filter.** The historical code rejects barely-readable binary
   before scanning interior raw32. CTR/CFB/OFB/ChaCha20 controls reproduce
   false negatives. The broad campaign was not redone: covering all its outputs
   requires approximately 14.2 billion windows, not merely re-examining the logs.
   [Reproduction and cost](audit_stream/REPORT.md).
5. **Residue decoders.** The old pipeline sent only the top-20 per family
   to AES and identified markers by their `b`/`be` content, also altering non-prime `b`.
   The complement uses the logical position and tests all outputs, without
   a linguistic gate; it preserves the clean scorer when used for description.

## Recovered corpus and scans

The new corpus contains **225,854 complete plaintexts**, **260,180,711 bytes** and
**253,179,237 raw32 windows per orientation**, with no full equality with the three
banks of the first survey. The comparison is by SHA256 and exact bytes.
178,354 contents come from the COSMIC binaries and 47,500 additional ones from the Bifid logs.
There are 231,979 origins and 6,125 repetitions among the new contents.
Absence of equality between complete payloads does not mean absence of
repeated prefixes or 32-byte windows between corpora. The counts below
are attempts per window/orientation, not distinct keys.

SHA256 bank: `4637c0722090360376b20392234674689ebacc3417bc5c97f33fd6b3d433820f`.
[Collection summary](recovered/summary.json). Sources and snapshots stay local.

The new scanner records only batches actually completed, reconciles the
totals with the immutable SQLite and re-verifies code and corpus hashes
before declaring completion. Hits are confirmed with python-ecdsa and stay in
a local file; stdout contains only counts. Controls confirmed a planted key
BE, LE and hex64, identical resumption and rejection of a tampered corpus.

- Previous corpus: extended textual review completed on 592,339 unique contents;
  674 hex64 + 3 WIF already known; **no candidate under the new codec and
  no hit**. It did not repeat the 58 million raw32 windows already tested.
- Recovered corpus: **scan completed** on the 225,854 plaintexts. It
  verified 253,179,237 raw32 big-endian windows and the same number in
  little-endian, a total of **506,358,474 attempts**, with no key of either target.
  No additional hex64 or WIF appeared. The scanner finished with 2,506 batches; the
  independent audit reconciled batches, bytes, hashes, the SQLite bank and
  the empty `hits.jsonl` without repeating ECC. [Summary](scan_recovered/summary.json) and
  [final audit](scan_recovered/final_qa.json).
- The separate textual review of the 225,854 recovered contents is already finished:
  **no hex64/WIF candidate** in the implemented views. The semantic triage
  examined 677,562 views — original bytes and both directions of cp273 — and did not
  find candidates by `G.semantic`, ASCII runs of at least 48 bytes
  or headers of nested blobs. This does not decode arbitrary formats.
  [Triage report](recovered_semantic/REPORT.md).

## Small hypotheses

- **Reinsertion of the primes:** inserting the prime itself into the logical markers
  L83/L84 before the sums of all exact rectangular grids. There are 2,016
  occurrences of material, 1,620 unique materials and **24,192 effective AES decisions**,
  including repetitions, in the raw and SHA256-hex forms. Result:
  98 paddings, no semantic candidate or key. The compositions use the literal texts
  `lastwordsbeforearchichoice` and `thispassword`, **not the Architect's
  statements**. The 100 complete nulls gave an average of 97.48 paddings and no
  candidate. [v2 execution scope](reinsert_primes_v2/REPORT.md).
- **Residue decoders:** 23,164 configurations, fixing the mask and
  removing the linguistic filter before AES. 9,068 outputs change; 71,599
  materials generate 143,198 unique passwords and **859,188 AES decisions**. No
  semantic opening or key in 3,420 complete paddings, 1,635,534 raw32 BE windows
  and 143,242 unique derived scalars. The null uses 100 replicas of
  a fixed sample of 64 stratified configurations, a total of 178,116 AES;
  it is not equivalent to a hundred complete campaigns, does not include ECC and does not provide
  a global p-value. An independent implementation reproduced the 46,328 outputs
  of the two generators and all 3,420 paddings.
  [Report and limits](residue/REPORT.md).
- Cover geometry: the file treated as missing already existed and has hash
  `3a9b0a6ecacef83e1ef9f688303105570b3dcae95fd82be75f1fcbd2f5fddd04`.
  The two centers are compatible with conventional yin-yang eyes. The small
  search uses four predefined thresholds, integer coordinates/two grids,
  sum/difference and 100 rigid rotations as null. It is a low-prior hypothesis,
  with no evidence that the author encrypted coordinates in that image. The final
  execution covered 192 materials, 384 passwords and **2,304 AES decisions**, producing
  14 paddings and no semantic candidate or key. It also checked
  384 brainwallets and 6,911 raw32 BE windows. The nulls rigidly preserve
  the measured geometry; they do not include ECC and may generate distinct
  password counts after deduplication. [Final report](cover_final/REPORT.md).

- **Lists followed by the Architect's clauses:** the critique of the reinsertion led
  to a restricted complement of 270 numeric bases + two fixed clauses.
  The 540 materials generate 1,080 passwords with no coincidences in 14 comparable
  corpora from 13 campaigns. The **6,480 AES decisions** produced 31 paddings, no
  semantic candidate or key in 16,464 raw32 BE windows. One hundred nulls, without ECC,
  gave 647,808 AES and 2,515 paddings with no semantic candidate. The first clause
  comes from phase 3.2 and carries an interpretive cut; the second is from a script
  predating the film. [Result and limits](reinsert_architect_v2/REPORT.md).

The four campaigns above total **892,164 real AES decisions**. The preliminary
reinsertion, composition and cover executions are not summed again. None of
these counts equals unique passwords across campaigns or includes the large scanner.

## Sources: context that corrects earlier inferences

The dates and IDs below refer to the version of the local export; earlier versions
of edited messages are not available. The exports are not published.

- Jrk Bgrt, 21/05/2020, #4105: "First or zero" answers the numbering of the first
  piece/phase zero. It does not specify a 0/1 origin for indexing primes.
- Jrk Bgrt, 26/12/2021, #8000: requires primes and characters to zero; it does not identify
  the characters nor state that the prime markers themselves must be zeroed.
- Jrk Bgrt, 28/04/2025, #39237: in response to the question about yin-yang after AES,
  describes it as the next phase. It favors seeking an opening before that step.
- Jrk Bgrt, 06/08/2023, #9607: states that participants already have the information.
  Negatives of finite families do not demonstrate the need for external input.
- `half/better half` is used by the author for himself and his partner. The plural of phase
  3.2 does not by itself establish two prize addresses.

## On-chain front

The two halving transactions were checked from the raw bytes and
respect BIP69 ordering, with no OP_RETURN of their own. The inversion of the position of the
outputs follows their values. 18 serializations corresponding
to Q, -Q, Q/2, 2Q, Q/4, 4Q, Q-G, Q+G and (2^256-1)G-Q were verified, in two libraries; none
produces `17ucy...`. This covers those relations only, not arbitrary relations.

## Limits

The gaps of stream modes and CBC without binary padding are not closed.
`Salted__` alone does not determine the KDF, the number of iterations or the use of padding.
The estimated cost of a campaign is not authorization to claim that it ran.
The scanner covers 32-byte windows already preserved, in both orientations; it does not
reconstruct plaintexts discarded by historical scripts, does not cover the large
gap of stream modes/CBC without padding, nor prove that no representation
or KDF outside the declared parameters is the solution.
