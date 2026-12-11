# FAED/base 127: search completed

**No final password found.** The search that was partial has been
completed: there are **exactly 188 outputs** in the declared repertoire, including
the 177 previous candidates. The eleven new candidates were also
tested, with no authenticated result. All processes exited with
code 0; there are no pending masks under this hypothesis.

## Preserved scope

The complete original FAED field is converted with `a=1,…,i=9`, but each
of its 107 `g` may be worth 0 or 7 independently. The decimal number
resulting is written in base 127, without leading zeros; each digit of that
base must be TAB, LF, CR or ASCII 32–126. This is a conversion hypothesis,
not a proven interpretation of the creator's statement about ASCII 127.

There are no header cuts, alphabet swaps, word selections or
code shifts. The 188 outputs have 271 characters and begin with
`9i` or `9j`, as predicted by the previous prefix analysis. Being ASCII
is the condition imposed by the search and does not demonstrate an intentional message.

## How the gap was closed

The old resume point corresponded to approximately 92,2853% of the
binary order of the masks. The previous implementation recomputed the
initial characters already fixed at every node.

The new implementation keeps the base-127 prefix that has already been verified
and removes it from the descending intervals. At the first digit that varies,
it decides whether an allowed chain exists in the interval using the smallest and
largest legal suffixes. This preserves exactness and reduces the work per node.

A proof of **the whole domain** was generated, in a separate file, without
overwriting the old partial record. The proof has 4.176.355 nodes and
2.087.990 rejected intervals. It covers the `2^107` masks:

```text
Total:     162259276829213363391578010288128
Rejeitadas:162259276829213363391578010287940
Candidatas:188
Pendentes: 0
```

These totals represent coverage by intervals, not the individual
enumeration of all masks. The producer took about 8,7 seconds.

## Independent verification

Another program counts exactly how many legal base-127
chains exist in each interval, by the difference of two per-digit counting
functions. It does not import the producer. It checked every node of the
tree, every rejected interval, the full coverage and each candidate.

Each candidate was reconstructed from ASCII to integer and compared against
FAED's decimal pattern. The 177 old candidates reappear with the same
bytes. The eleven new ones come after the old checkpoint. The hashes
confirm that the previous journal was not altered.

The producer passed 1.600 enumerated small intervals, eighteen
all-mask comparisons and three planted texts. The verifier has a thousand
additional control intervals. Its full verification took
about thirteen seconds.

- [Specification and controls](spec.json), [summary](summary.json).
- [Certificate tree](tree.bin), [all 188 outputs](hits.json).
- [Full verification](verification.json).
- [Searcher](../../solver/radix127_completion.cjs),
  [verifier](../../solver/verify_radix127_completion.cjs).

Hash of the tree:
`a9945db649ba377d822eace4466f041907915475728f19d7dd479ece810a0db5`.

## Testing the eleven new texts

The four forms declared in the previous round were kept: original
text, without whitespace, lowercase and uppercase. Each was tested
directly and as lowercase SHA256 hexadecimal.

- 44 materials and 88 new passwords, with no duplication against the old passwords;
- **528 AES decisions**, three blobs and EVP_BytesToKey SHA256/MD5;
- five paddings accepted, no validated result; the largest percentage
  in the extended printable repertoire was 40,51%;
- **16.276 distinct scalars in this round**, including hashes of the
  passwords and windows of the materials/bodies, in both byte orders;
  none matches the prize public key or its negation.

Python/PyCryptodome redid all the transformations, passwords, AES decisions and
bodies; coincurve/libsecp256k1 redid the scalar set and comparisons.
The known phase 3.2 and the HASH160 of the public key were the controls.
[Results](new_candidate_auth.json),
[independent verification](new_candidate_auth_verification.json).

Added to the previous round, the 188 outputs provided **1.504 distinct passwords
and 9.024 AES decisions**, with no authenticated opening. The scalar counts
of the two rounds are not summed as if they were globally
distinct. Padding alone still does not prove a password.

## Seven-bit reading / base 128

For the direct decimal conversion in base 128, the complete
intervals fix the first code at 1 for DBBI in both directions, 6 for FAED
original and 4 for inverse FAED. These controls do not belong to the
declared textual repertoire. The exclusion holds for all `g=0/7` masks
of those four cases, without cutting bits or initial characters.
[Exact bounds and prefixes](base128_prefixes.json).

This round closes the only previously pending search between the two original
fields and the 55 prime bases up to 257. The other 109 exclusions remain
documented in the [previous analysis](../shared_numeric_2026-09-11/REPORT.md).
It does not exclude other encodings, uses of primes, symbol maps or
operations that combine fields before the conversion.

To check the already saved tree:
`node solver/verify_radix127_completion.cjs`.
The producers refuse to overwrite their outputs. It is not necessary to resume
the old partial process for this same hypothesis.
