# Decimal integer with any zeroable occurrence

**No final password recovered.** Twenty complete models leave only
42 distinct outputs, of up to 15 bytes. All require zeroing occurrences of the nine
letters, including long prefixes. Their declared compositions were tested
against the three blobs, with no validated result. Two wider alphabets received
partial probes; all candidates found in those probes were also
tested, but the remaining domains stay open.

## Gap examined

The creator's clue speaks of characters that need to be zeroed, without naming
a single letter. The previous rounds distinguished two operations:

- converting the whole field from decimal to bytes, with few zeroable letters;
- concatenating individual character codes, later allowing all the
  letters as zero.

This round widens **the first operation**. For each position of DBBI or
FAED, the digit is independently zero or the known value `a=1,...,i=9`.
The number of letters or zeroed occurrences is not limited. The whole field
becomes a decimal integer, and all of its minimal big-endian bytes must
belong to the declared repertoire.

Leading zeros are allowed and disappear in the integer conversion. This
makes the model more permissive; it does not turn letters into erased characters
in the middle of the number. There is no unknown map, transposition, additional cipher
or offset choice.

## Complete models

Five repertoires were used, in both fields and both symbol directions:

1. `a..z` with TAB/LF/CR, space and `! " ' ( ) , - . / : ; ?`.
2. `A..Z` with the same punctuation and the same spaces.
3. Digits with TAB/LF/CR, space and `( ) , - . : ; [ ]`, as a permissive filter
   for a textual numeric list.
4. Hexadecimal `0..9,a..f`.
5. Hexadecimal `0..9,A..F`.

The two prose repertoires **contain no digits** and do not allow mixing
upper and lower case. The filters do not require dictionary words.

| Field and direction | Lowercase/punctuation | Uppercase/punctuation | Numeric list | Lowercase hex | Uppercase hex | Largest output |
|---|---:|---:|---:|---:|---:|---:|
| DBBI original | 3 | 6 | 0 | 1 | 0 | 12 B |
| DBBI reversed | 3 | 2 | 0 | 0 | 0 | 7 B |
| FAED original | 3 | 11 | 1 | 0 | 0 | 12 B |
| FAED reversed | 4 | 10 | 1 | 0 | 0 | 15 B |

Columns may contain the same output. The union has **42 distinct texts**.
The only outputs in FAED's numeric filter are `]` and LF; they do not form a
list of sums. DBBI's only hexadecimal output is `d`, not a hash.

All candidates use the nine letters as zero in some position. Thus,
**any restriction to eight or fewer zeroable letters eliminates all outputs
of these twenty models**, without needing to repeat each letter subset.
DBBI's candidates have at least 62 leading decimal zeros; FAED's,
at least 534. Their compatibility results from preserving only a small
final part of the number, not from recovering a long instruction.

## Coverage and checking

Each DBBI model covers exactly `2^91` choices; each FAED model,
`2^570`. These are the logical sizes of the domains, not quantities of
AES passwords physically tested.

The searcher bounds each branch by two integers and computes the smallest allowed integer greater than or equal to the lower bound. If it exceeds the upper bound,
the whole branch is excluded. **18,215 terminal certificates** were preserved.

An independent Python implementation counted how many allowed integers
exist in each interval, without reusing the successor algorithm. It checked
the exclusions, the disjoint coverage of all mask patterns, each
candidate and the final union. It also confirmed the length bounds and the
necessity of all nine zeroable letters.

The producer's controls include 20 comparisons with enumeration of 3,200
assignments, 884 successor comparisons against an explicit set and five
planted messages recovered, including `matrixsumlist` and `[2,3,5,7]`.

## Authentication of the 42 candidates

Each output was used in normal or reversed byte order, alone or followed
by one of the two clauses already fixed in the investigation:

- `reinsertingtheprimebasicsafterwhichyouwillberequiredto`
- `sheisgoingtodieandthereisnothingyoucandotostopit`

The 234 distinct materials generated 468 direct/hexadecimal SHA256 passwords.
SMALL, TAIL32 and COSMIC, with EVP-SHA256/MD5, gave **2,808 AES decisions**,
seven paddings and no validated opening. The largest proportion of printable
ASCII/TAB/LF/CR was 43.04%. The 468 declared scalars did not reach
the prize's public key nor its negation. PyCryptodome and coincurve
reproduced the results and the known controls.

## Wide alphabets: partial probes

For FAED original, two widenings were also probed:

| Repertoire | Bound reached | Candidates found | Largest output | Full search? |
|---|---:|---:|---:|---|
| ASCII 32–126 and TAB/LF/CR | 100,000 nodes | 22,858 | 15 B | No |
| Lowercase/punctuation plus `0..9` | 200,000 nodes | 3,713 | 80 B | No |

An independent check verified the bounds, pending masks and
candidates of these two probes. They do not allow excluding their complete
domains. The candidates were not selected by linguistic quality;
they are the first found in the declared search order.

The union found contains **26,562 distinct outputs**. Their direct and
hexadecimal SHA256 forms generated **53,124 passwords**, without byte reversal or
additional clauses in this authentication. There were **318,744 AES decisions**,
1,236 paddings with no validated result and **53,124 scalars** with no hit.
PyCryptodome and coincurve reproduced all decisions. The largest proportion
of ASCII of the bodies with padding was 53.16%.

These tests exhaust the candidates **found**, not the masks still
pending nor other password forms. The counts of this section must not
be added to those of the previous one as if they were globally distinct sets.

## Artifacts and limits

- [Specification and controls](spec.json)
- [Summary of the twenty complete models](summary.json)
- [42 candidates, masks and provenance](candidates.json)
- [Check by integer counting](verification.json)
- [AES/secp256k1 tests](oracles.json) and [check](oracle_verification.json)
- [Check of the partial pilots](pilot_verification.json)
- [Authentication of the pilots' candidates](pilot_oracles.json) and [check](pilot_oracle_verification.json)

Programs:
[unbounded_zero_integer.cjs](../../solver/unbounded_zero_integer.cjs),
[main authentication](../../solver/unbounded_zero_integer_oracles.cjs) and
[the pilots' authentication](../../solver/unbounded_zero_integer_pilot_oracles.cjs).
The main trees are gzip JSON files referenced in the summary. The
probes and the Python checks were run inline; the masks and
the parameters of each probe were preserved in their respective artifacts.
The programs refuse to overwrite their existing results.

SHA256 of `summary.json`:
`e4dcc27f5575ea61fb0d5c06cc9118bb1ef6057e406c836ee19ae37a8a138f8c`.

SHA256 of the pilots' authentication:
`0fcc2b5a0c60a494d91cfea85c7dad7f0885c47c4f9a7308c73866232c1d8100`.

The complete conclusion holds only for the five listed repertoires, the map
`a..i=1..9` and the integer conversion. It does not exclude case mixing, prose with
digits, mixed-case hexadecimal, Unicode, binary data, other
ciphers or other functions of DBBI/FAED. The mechanism of `matrixsumlist` and the
final password remain unknown. There is no process of this round running.
