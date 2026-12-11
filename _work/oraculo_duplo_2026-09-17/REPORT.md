# Two-address oracle and review of the saved plaintexts

**Result on 17/09/2026: zero matches against the two targets.**
592,339 unique preserved contents were examined, through
58,357,232 raw32 attempts, 674 hex64 and 3 WIFs with a valid checksum.
All 58,357,909 occurrences of valid scalars were checked
against both public-key serializations. The final phase remains unsolved.

## Isolation of the investigation

This investigation was moved to the worktree
`.-oraculo-duplo`, on the branch
`codex/oraculo-duplo`, created from `15db4e1` on 17/09/2026.
The implemented module is in `solver/oraculo_duplo_2026_09_17/oracle.py`.
The two migrated files had their SHA256 hashes checked.

The historical corpus ignored by Git remains in
`.`; it was accessed only
for reading. New scripts, checkpoints and results of this investigation
were written in this worktree. The `operador_ensinado` folders at the
source belong to other work and were preserved.

## Hypothesis and scope, before the implementation

The historical oracle compares keys only against
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`. The finite hypothesis is that some
already-saved plaintext contains a 32-byte key, in raw bytes, hex64
or WIF, that generates that address or
`17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`, using P2PKH with a compressed or
uncompressed public key. Each match requires cryptographic derivation
and full comparison of the hash160/address, followed by an independent
check. Padding and legibility do not decide this test.

The textual coverage includes ASCII on the original bytes, EBCDIC cp273
(the relevant letters/digits are the same as cp1141's) and UTF-16 LE/BE
on both byte alignments. In those views only hex64/WIF are candidates;
the raw32 windows remain limited to the original bytes, without hashes
or new key transformations.

The second address received 250,000,000 satoshis in the transaction
`2aa9a4a90be819d5122d70c993280785a0508f163521e7b38cebb4db0b071b13`
and 125,000,000 in
`88cdb3cdca12b471551b1b26188508a14ca5fd8a415223ffb7c190381c9b9df3`,
both spending the published address of the puzzle. Initial query to the
mempool.space API: 375,055,856 satoshis received, zero spent, 45 transactions.
It is an additional target related to the halvings; the on-chain link and the
plural phrase of phase 3.2.2 **do not prove** that it is another prize.

### What the creator confirmed, and what he left open

Spot check on the local export (dates, authors and IDs preserved here;
the export is not part of Git):

- 11/05/2020: x7x7x7x6 wrote that half of the prize went to the "better
  half" (#3901); Jrk Bgrt replied "Well spotted" (#3902).
- 02/08/2020: Detective Froz published `17ucy…` as the destination of the half
  (#4587); in the same context, Jrk replied "Or the same puzzle, or just
  not at all" (#4589), with no explicit reply to a specific message.
- 12/01/2023: to the direct question of whether the solver may also receive the
  funds of `17ucy…` (#8365), Alex replied "Who knows..." (#8367) and Jrk
  replied to Alex with a pointing-up finger (#8368).

This grounds the choice of the second target for the test, but keeps
the prize condition uncertain. The plural expression of phase 3.2.2 does
not name the addresses. The statements #3923 and #8360 have later edits;
they are not used as chronological proof of their original wording.

This is a correction of the coverage of the oracle described in ENDGAME §3.7,
not a new decoding hypothesis of the already-refuted families.
The active kit and the files of other agents were preserved.

## Controls executed

- Reproduce phase 2 with SHA256(causality) and the checkerboard of phase 3.2.2.
- Plant two known keys as targets of separate tests: the first
  in uncompressed P2PKH and the second in compressed P2PKH, also swapping
  the serializations. Use an independent implementation.
- Cover leading/middle/trailing offsets, hex64 and WIF, checksum,
  length and secp256k1 range, including scalar zero and the curve order.
- Null with at least 100 shufflings of the same multiset of bytes.
- Manifest of the files, hashes of the data, origin of each plaintext,
  deduplication, exact count of windows/candidates and explicit limits.

## Result and exact coverage

The oracle controls, codecs and parallel scanner passed: two planted keys,
the Bitcoin vector of scalar 1, curve extremes, 16 scalars checked by
python-ecdsa, 100 shufflings preserving counts (4,900 candidates; zero hits),
resumption without double counting and refusal of a SQLite corpus with a
pending WAL. Phase 2 and the 3.2.2 checkerboard reproduced.

The inventory covered `_work/` and `solver/` of the source. The main
collection selected 1,834 of the 2,641 inventoried files and read snapshots of
2,256,590,344 bytes. It started at 20:49:10 and ended at 20:56:46 on
17/09/2026, Brasília time. Each file has its size limit and
SHA256; this does not constitute a simultaneous snapshot of the active
writers.

The main corpus contains 592,321 unique contents (76,680,140 bytes),
with 614,942 origins: 381,161 not marked as prefix and 233,781 prefixes.
Contents may have several origins and include controls and alternative
representations. They are not 592 thousand distinct keys nor necessarily
592 thousand complete plaintexts.

| Batch | Contents | raw32 windows | Hex64 | Valid WIF | Hits |
|---|---:|---:|---:|---:|---:|
| A | 26,306 | 12,052,379 | 0 | 0 | 0 |
| B | 460,322 | 37,885,761 | 189 | 1 | 0 |
| C | 105,693 | 8,418,011 | 485 | 2 | 0 |
| Supplement `telegram_miner.jsonl` | 19 | 323 | 0 | 0 | 0 |
| Prefix recovered from a cut JSONL | 1 | 758 | 0 | 0 | 0 |
| **Total attempts** | **592,341** | **58,357,232** | **674** | **3** | **0** |

The union A+B+C is exactly the main corpus, without overlap, with
comparison of the bytes and of the hashes. Two contents of the supplement
already existed in the main one: the final union has **592,339 unique contents
and 76,681,745 bytes**. The two repetitions add 34 raw32 attempts
to the run total. Distinct offsets/contents may repeat the same
scalar; the numbers above do not count distinct keys.

All batches reached `status: complete`. The finalizer checked
the totals against the checkpoints, the corpus/code hashes and the exact
union of the parts; the hash of the original kit remained
`e188b18f7b48ffa1dc89869f16e22877a95855a59a2798ee11de815b2ed9f43a`.
Publishable summary in [`summary.json`](summary.json) and controls/check
in [`final_qa.json`](final_qa.json). The SQLite, the origins and the bulky
checkpoints remain local and ignored by Git.

## Audit of the collection and corrections

An independent check verified the hashes of all 1,834
snapshots and found in the corpus the **49,849 fields explicitly
labeled as hexadecimal plaintext, with quoted value**, within the scope of
its regex. Zero missing fields and zero sources impossible to check. That
test alone does not validate the generic `hex` fields,
the textual representations nor unrecoverable gzip tails.

The separate review of the 219 `unparsed_plaintext_signal` occurrences and
of the four JSONL errors identified a recoverable gap:
`critico_familia5.jsonl:6215`, with 789 hex bytes before the line cut.
`recover_partial.py` checked the snapshot of 8,716,188 bytes and the hash
of the prefix, recovered it and the complementary batch tested its 758 windows.
The tail of 538 bytes of the declared 1,327-byte plaintext was not
preserved in that snapshot and remains outside the negative.

The other JSONL errors corresponded to binary search certificates,
a line of zeros of a rebuilt file and an orphan 20-byte fragment,
insufficient for the searched formats. The 219 occurrences were
classified into 143 Telegram conversations, 37 frequencies, 15
code/documentation excerpts, 9 research excerpts, 5 OCR and 10 logs. Of those logs,
only the recovered prefix added missing relevant bytes.

The collector also flagged 65 decoding errors (64 in OCR and one
in a UTF-16 password file), one incomplete gzip of a search enumeration,
eight incomplete log frames, one code example with invalid hex,
three final lines without a terminator and three sources modified during the
collection. These are recorded limits, not a claim that every local
file contains only known formats. The three active writers were
`critico_familia5`, `critico_rab_a1z26` and `familia4_codecs`.

`telegram_miner.jsonl` had been excluded by name as if it were an export:
it was collected separately, with 26 origins and 19 unique 48-byte prefixes,
without errors. The final collector v5 fixes that selection, accepts logs
`[123] {…}` and preserves the exclusions of password/material containers
during the parse. The frozen main corpus was created by v3 and the
supplement by v4; the review confirmed that the v5 exclusion adjustment does
not affect the real records of the supplement. The local manifests preserve
the executed versions. The preliminary collection `corpus_v1` was interrupted
and **does not serve as evidence**.

## What the negative excludes and what remains open

It excludes that the preserved and selected bytes contain a key of the
two targets as a raw32 window, hex64 or WIF in the declared encodings.
It does not exclude passwords, seeds, hash-derived keys, other permutations
or encodings, fragments whose tail was lost, data outside the inventory
or data written after the limit of each snapshot.

The old campaigns of hundreds of millions of candidates **were not
re-executed**. Candidates discarded without saving bytes are not recoverable
by this test; their privkey negatives remain restricted to the address
actually used. In particular, the 16! MITM search based on the exposed
pubkey of the first address does not come to cover the second, whose pubkey
is not provided by its P2PKH address.

The correction widens the coverage of the saved bytes and provides an isolated
oracle for future work. It does not establish a new decoding,
does not confirm a second prize and does not solve the puzzle.

## Reproduction

Commands and formats in
[`solver/oraculo_duplo_2026_09_17/README.md`](../../solver/oraculo_duplo_2026_09_17/README.md).
`finalize.py` reconciles the five local batches and writes the final summaries.
To repeat the campaign exactly, preserve the SQLite with the hashes of
`summary.json`; a new collection from the active source may have different content.
