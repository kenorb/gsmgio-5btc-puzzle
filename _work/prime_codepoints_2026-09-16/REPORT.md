# Primes as character codes — 16/09/2026

**No final password or key found.** This is an explicit hypothesis for the
primes clue, without confirmation that it is the puzzle's cipher.

## Model and results

Each character would be replaced by a prime and the decimal codes
concatenated. Ten tables were tested: `A=p1,...,Z=p26`, with space
absent/0/1/p27, and primes indexed by ASCII, ASCII+1 or ASCII−31, with
letter/space and ASCII repertoires. For each table: DBBI/FAED in full, in
both directions, minimal codes or zero-padded to three digits, and three
maps: a=1,...,i=9 with g zeroable, the same map with up to two zeroable
letters, or any bijection 1,...,9 with up to two zeroable letters. Each
occurrence may use the positive digit or zero; there are no removals.

The **240 models** ended in **238 exclusions and two compatibilities**.
The two initial bounds were resolved in the follow-up; no case remains
inconclusive. A second program regenerated the tables with a sieve,
verified 80 cases by suffix DP, 36 by another parser with an unknown map,
60 by length, 60 by the capacity of the last decimal column and four by
the exact enumeration below.

For three-digit codes, DBBI has an incompatible length. FAED uses nine
symbols in the last column; no table admits nine distinct final digits,
even granting up to two zeroable letters. That contradiction makes a
password search unnecessary.

## Exception A=2, B=3, ... and space=0

Only DBBI with an unknown map admits that reading, in both directions.
**9! bijections × 36 pairs of zeroable letters × four fields/directions =
52,254,720 configurations** were enumerated. Pairs of capacities also
cover cases that actually use zero in none or only one letter.

| Field | Direction | Compatible configurations | Sum of the path counts |
|---|---|---:|---:|
| DBBI | original | 498 | 289,471,080 |
| DBBI | inverted | 42 | 189,780,804 |
| FAED | original | 0 | 0 |
| FAED | inverted | 0 | 0 |

The sum of 479,251,884 paths **is not a count of distinct texts**:
configurations may share outputs. The prefix automaton represents
simultaneously all character boundaries and zero choices. Another program
reverted codes and sources, used another automaton and another order of
permutations and reproduced all 52,254,720 decisions. It also recounted
the paths and re-encoded the 540 witnesses.

An exact word filter of the Norvig corpus was applied to all paths of
those configurations. Each segment between actually decoded spaces had to
be a word of the 333,296-entry vocabulary; one-letter words only A/I,
maximum length 32, repeated spaces and spaces at the ends allowed. **No
configuration contains a sentence under that filter.** Two distinct DP
algorithms agreed. This does not exclude unknown names, other languages,
text without spaces or another encrypted layer. The filter has three
planted control sentences.

## Cryptographic test of the sample

One witness per configuration, plus the two from the initial parser, gave
**530 distinct texts**. Upper/lowercase and with/without-space forms
generated 2,120 materials and 4,240 direct-password/SHA256-hex cases. On
the three blobs, with EVP-SHA256 and EVP-MD5: **25,440 AES decisions**,
106 padding acceptances and no authenticated result. The highest textual
fraction was 50.63%.

**234,488 distinct scalars** were compared against the prize public key
and its negation: no hit. They include the SHA256 of each password,
32-byte windows of the materials and SHA256/windows of the padded bodies,
in both byte directions. PyCryptodome and coincurve reproduced all
decisions, bodies and comparisons, with controls of phase 3.2 and
secp256k1. **The remaining paths were not tested as passwords.**

## Reproduction and evidence

The producers refuse to overwrite existing results. The order used:

```powershell
node solver/prime_codepoints.cjs
# followup.jsonl records the completion of the two initially bounded cases.
node solver/prime_space_dfa.cjs
node solver/verify_prime_space_dfa.cjs
node solver/prime_space_words.cjs
node solver/verify_prime_codepoints.cjs
node solver/prime_codepoint_oracles.cjs
```

- [Specification](spec.json), [240 decisions](cases.jsonl), [follow-up](followup.jsonl),
  [independent verification](verification.json).
- [Automaton specification](space_dfa_spec.json), [enumeration](space_dfa_summary.json),
  [check](space_dfa_verification.json), [witnesses](space_dfa_results.jsonl).
- [Word filter](word_filter_summary.json), [cryptographic tests](candidate_auth.json),
  [PyCryptodome/coincurve check](candidate_auth_verification.json).

SHA256 of the results: `cases.jsonl`
`c49b85b13654c63a23845a37659507e71fd715188f8e301f37d385f4048e19c2`;
automaton flags
`fde4d638fd6f29c66b5c0514e6cc0830d633a0009258a69d0f15ae3e8b23cc84`;
sample authentication
`fdb8e4f0170d17bdb294683e1cf27a471f17157872438b8b65f8cdf708075750`.
