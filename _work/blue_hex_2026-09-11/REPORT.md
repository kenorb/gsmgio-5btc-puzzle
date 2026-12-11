# Continuation of X's recipe — 11/09/2026

**Result: no validated opening of SMALL, TAIL32 or COSMIC.** 5,346 distinct
passwords were tested, with 32,076 AES attempts. The cross-check
reproduced all the padding successes and failures. The 129 results
with padding yielded no coherent text, prize key or validated binary
format in the verifiers employed.

This round starts from X's original script, recovered from the Telegram export:
[original_dbbi_sum_faed.py](../endgame_review_2026-09-11/original_dbbi_sum_faed.py),
message #63518, 22/05/2026. Its three fragments are reproducible; the reading
`SEND THE BLUE TO SET HEX` is a participant's interpretation, with no demonstrated
endorsement from the creator. `NET` is a later community extension.

## Two hexadecimal alphabet constructions

The blue positions in row-major reading, counting the first cell as 1, are:

```text
6,17,25,36,47,58,88,99,118,126,129,163,170,185,193
```

In hexadecimal bytes:

```text
061119242f3a5863767e81a3aab9c1
```

**Construction A:** the first-occurrence order of the digits is
`061924f3a587ebc`; only `d` is missing. Appending it gives the alphabet
`061924f3a587ebcd`. The greedy tokenization of `dbbi`, using `b/g` as prefixes
of two-character tokens, produces 64 tokens of 16 types. Mapping those
types to the blue alphabet gives a concrete hypothesis of 64 hexadecimal digits.

The canonical candidate, with types ordered by first occurrence, was:

```text
0619244f31a5ff1af87ef6eaa72abc90afbb406b4443bf7874f04199bd37775f
```

144 combinations were examined: cell order by row, column or the
URL's known spiral; forward or reversed traversal; row
indices with base 0 or 1; missing digits appended before or after; three orders
of token types; token sequence forward or reversed. The three type
orders are first occurrence, lexicographic and single symbols before
the pairs in lexicographic order. There was no search over the 16! substitutions.

**Construction B:** the primes of that blue list are `17,47,163,193`. The reduction
used by X himself, `(p-1)%9+1`, gives **`8,2,1,4`**. They correspond
to the letters `h,b,a,d` on the `a=1..i=9` scale, and they are exactly the four binary
weights that allow obtaining all the numbers from 0 to 15 by subset sums.

Enumerating the binary masks from 0 to 15 and assigning the first weight to the least
significant bit, the alphabet `082a193b4c6e5d7f` emerges. Its canonical candidate is:

```text
082a1993b24c332436e538544e14d7a043dd908d999bd3e6e93092aadfbeeec3
```

All 24 permutations of those four weights were tested, the same three
type orders and the two directions of the sequence: 144 more mappings.
The equality with the binary weights is an arithmetic fact. Interpreting it as
an instruction for that substitution remains a hypothesis.

Do not confuse the blue index `163` **by rows, base 1**, with the index `163`
**of the spiral, base 0**, previously associated with the pixel `FEFEFE`: they are
distinct conventions and cells.

In both constructions, each candidate was tested as password in lowercase
hex, uppercase hex and raw 32 bytes; also as hexadecimal SHA256
of each of those three forms. The bytes, their reversal and derived hashes
were checked against the prize's public key and its negation. None matched.

## Values discarded by mod 26

X's recipe sums the weights of `dbbi` and the 15-symbol rows of `faed`,
applies XOR and turns each result into a letter with `value % 26`.

17 numeric lists were preserved: two keys of 14 sums, two lists
of 38 sums of `faed`, their removed contributions, raw/remainder/quotient XOR
of the three outputs and two concatenations of the three outputs. Each list was
serialized as bytes, lowercase/uppercase hex, concatenated decimal and comma-separated
decimal. After deduplication: 81 materials and 162 passwords, including SHA256.
The test was negative on the declared forms. No search was made
over cuts or permutations of these lists.

The full lists are in [rail_values/lists.json](rail_values/lists.json);
the recipe and the scope, in [rail_values/spec.json](rail_values/spec.json).

## Candidates as part of the password

The page also suggests an assembly of answers followed by SHA256. For
that reason, the 288 distinct hexadecimal values of the two constructions were
tested in the hypothetical order:

```text
SHA256(dbbi_mapeado + soma_da_matriz + faed + últimas_palavras)
```

The options were limited to three representations of the matrix (total 101,
concatenated row sums or concatenated column sums), two of
`faed` (literal and digits `a=1..i=9`) and two readings before `SELECT` in the
already decrypted text: `to` or
`reinsertingtheprimebasicsafterwhichyouwillberequiredto`.
All components were concatenated without separators, in lowercase
letters. The hexadecimal SHA256 was used as password.

This generated 3,456 additional passwords. **The test presupposes those readings of
`faed` and of the last words; it neither solves nor eliminates their other readings.**
The effective components and each pre-image are in
[composite/spec.json](composite/spec.json) and
[composite/passwords.jsonl](composite/passwords.jsonl).

## Results and controls

| Family | Distinct passwords in the family | AES attempts | Valid paddings |
|---|---:|---:|---:|
| Blue digits as alphabet | 864 | 5,184 | 16 |
| Binary weights of the blue primes | 864 | 5,184 | 32 |
| Sums, XOR, remainders and quotients of X | 162 | 972 | 6 |
| Concatenation with matrix, `faed` and last words | 3,456 | 20,736 | 75 |
| **Total, also deduplicated across families** | **5,346** | **32,076** | **129** |

Each password was tested on the **three original blobs**, with AES-256-CBC and
EVP_BytesToKey SHA256/MD5. The 35 blocks of the community chain were not used.
Under random output, approximately 125.8 padding events would be expected at
that volume; the 129 observed do not constitute evidence of an opening.
That comparison is only a counting reference, not a test of
independence between candidates.

The highest percentage of printable ASCII bytes, including TAB/LF/CR, was
50.63%. Beyond that triage, there was a search for the target key and its negation in
BE/LE binary windows, hexadecimal candidates and derivatives. The 129
full plaintexts were also examined for checksummed WIFs and
common binary formats. Two casual `1f8b` pairs were found,
but both failed as gzip due to an invalid compression method. There was no
complete zlib/gzip stream nor occurrence of the target public key.

Controls: original phase 3.2 opened with its known password; 12 AES
recoveries of binary messages of relevant lengths on both KDFs; known
public key of scalar 1. Python/PyCryptodome/coincurve and Node/OpenSSL
agreed on the cross-checks. The verifier reproduced **all
32,076 attempts**, including the failed ones, and the 129 full plaintexts.

Reproduce the two alphabet families and check all the saved passwords:

```powershell
node solver/blue_hex_constraints.cjs
node solver/blue_hex_constraints.cjs --prime-bits
node solver/verify_blue_hex.cjs
```

Audit files: [verification.json](verification.json),
[independent_checks.json](independent_checks.json),
[prime_bits/independent_checks.json](prime_bits/independent_checks.json) and
[binary_format_checks.json](binary_format_checks.json).

## Consequence for priority

**SalPhaseIon → SMALL remains the chosen front**, with TAIL32 and COSMIC
tested in parallel. X's original recipe remains reproducible, but
none of the cryptographic consequences examined in this round validated it.
The negatives do not rule out every use of colors/primes, every alphabet of
`dbbi`, nor a still unknown interpretation of `faed`.

Before enlarging the substitutions, it remains to explain the choice of the `b/g`
prefixes and a rule that fixes the value of each token from the clues. First
occurrence and alphabetical order are testing conventions, not answers already
deduced from the puzzle. The cases above are recorded so as not to repeat them.
