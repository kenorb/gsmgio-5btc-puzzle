# Conclusion of the sixty inconclusive RSA cases — 16/09/2026

**The hypothesis was narrowed down; the final password remains unknown.**
This round concludes the sixty cases that hit search limits in the
[previous investigation](../rsa_substituted_digits_2026-09-16/REPORT.md).
The previous result files were preserved.

## Exact domain

One ASCII/TAB/LF/CR character per block `c=m^e mod n` is kept, with
`m<n`, minimal or padded decimal codes depending on the case, complete
DBBI/FAED in the declared senses, any bijection of the symbols a,...,i
to 1,...,9 and up to two letters allowed to be zero per occurrence. The
moduli and exponents remain those of the colors investigation. This is
not an exclusion of RSA in general, other moduli, other encodings or
larger blocks.

The sixty models have 26 distinct sets of decimal words and fifty
distinct set/field/sense combinations. For each one,
**9! × 36 = 13,063,680 configurations** were enumerated. A pair of
letters with zero capacity also covers cases that use none or only one
of them. Using the capacity is not required.

The total executed was **653,184,000 configuration decisions**, with
character boundaries and zero choices handled simultaneously by the
automaton. The program builds only the reachable subsets of prefix
states: between 8 and 134 states across the 26 automata. There were
181 controls per set, including a text that uses all the codes.

An independent program recomputed the codes with BigInt, reversed codes
and sources, represented states as sets, used Heap permutations and
compared the hash of **all** decisions in the original order. It
re-encrypted the witnesses and computed by suffix DP all the paths of
the 27 compatible configurations. The 653,184,000 decisions agreed.

## Result and consequence

**58 of the sixty models are incompatible; two are compatible:**

| Model | Field/sense | Compatible configurations | Paths |
|---|---|---:|---|
| n=362, e=133, minimal decimal | DBBI original | 3 | 144 + 24 + 192 = 360 |
| n=74, e=7, minimal decimal | FAED reversed | 24 | Too numerous; exact count per configuration in the artifacts |

With the previous round, the complete classification of the **423,568
models** is:

| Repertoire | Excluded and checked | Compatible | Inconclusive |
|---|---:|---:|---:|
| Letters and spaces | 211,784 | 0 | 0 |
| ASCII/TAB/LF/CR | 211,724 | 60 | 0 |

The 58 previously compatible models were all DBBI. Thus, the only FAED
compatibility of this entire family is the table row above.
An exact DP shows that each path of this case has **at least nine
TAB/LF/CR** and at least **363 characters**. Therefore, no FAED model
of this family produces only ASCII 32–126. The allowed controls are
whitespace; this finding does not prove that the output cannot be an
intermediate. Modulus 74 contains the factor 2, included as a relaxation
of the conventional RSA hypothesis with odd primes.

## Reproducible candidate selection

The three DBBI maps were enumerated in full: **360 paths and 360 distinct
texts**. For the 24 FAED configurations, the witnesses and outputs that
lexicographically minimize controls, non-letters/spaces and length were
saved, along with minimum and maximum lengths. The objectives and their
tie-breaks are in `rsa_pending_candidates.cjs`.

With the two producer witnesses, the selection contains **465 distinct
texts**. Another implementation, in Python, recomputed the powers,
counts, 108 optima and the whole DBBI enumeration, and re-encrypted the
candidates. The remaining FAED paths were not enumerated as passwords.

## Cryptographic tests

The original, lowercase, uppercase, whitespace-stripped and lowercase
without whitespace forms gave 2,220 materials and 4,440 direct or
hexadecimal-SHA256 passwords. They were tested against the three blobs
with EVP-SHA256 and EVP-MD5: **26,640 AES decisions**, 126 padding
acceptances, no authenticated result. The largest fraction of textual
bytes was 50.63%.

**391,340 distinct scalars** were compared with the prize public key and
its negative, with no hit. They include SHA256 of the passwords, windows
of 32 bytes of the materials and SHA256/windows of the padded bodies, in
both byte senses. PyCryptodome and coincurve reproduced all decisions,
bodies, scalar sets and multiplications, with phase 3.2 and curve
controls. These numbers are from this round; they do not claim global
uniqueness relative to previous rounds.

The [current consolidated state](final_status.json) replaces the sixty
pending items of the historical file. The grammar model space is
classified; the compatible FAED paths remain only sampled in
authentication.

## Evidence and reproduction

- [Specification and parameters](spec.json), [summary](summary.json),
  [classification per model](results.jsonl).
- [Independent check](verification.json),
  [check per set](verification_groups.jsonl),
  [27 compatible configurations and counts](positive_configurations.jsonl).
- [Candidates and optima](candidates.json), [Python check](candidate_verification.json).
- [Cryptographic tests](candidate_auth.json),
  [PyCryptodome/coincurve check](candidate_auth_verification.json).

```powershell
node solver/rsa_pending_dfa.cjs
node solver/verify_rsa_pending_dfa.cjs
node solver/rsa_pending_candidates.cjs
# candidate_verification.json records the independent Python implementation.
node solver/rsa_pending_oracles.cjs
```

The enumeration producers refuse to overwrite existing files.
SHA256 of the results:
`adbd8f09c35b3d2811a1c6ae09fbee7a02335a3afdfba7f40a3cb88361cab687`.
SHA256 of the 27 positive configurations:
`5d57a2087ad78b3f5a994d7bd9d9a586a701a5303e364fdb40d79d53692e5405`.
SHA256 of the authentication:
`dc1fe37601fa9989c19e82dcb83e0d19bb51caa8819894c85d6245ed8b98a749`.
