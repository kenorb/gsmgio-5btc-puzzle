# DBBI/FAED: common map, prime bases and the origin of ASCII 127

Date: 11/09/2026. Continuation of [X's original recipe](../blue_hex_2026-09-11/REPORT.md), after the [full reading of the ENDGAME](../endgame_review_2026-09-11/LEITURA_ENDGAME.md).

**Update of 16/09/2026:** the FAED/base127 search was
[fully concluded and checked](../radix127_completion_2026-09-16/REPORT.md),
with exactly 188 outputs and no pending case. The eleven additional texts
were also tested, with no authenticated password. The records below
preserve the historical state of 177 candidates; there is no need to
resume that search.

**No validated opening of SMALL, TAIL32 or COSMIC.** The research recovered the original remark about ASCII 127 and narrowed down specific numeric models. The FAED search in base 127 remains partial; the 177 candidates found were checked and tested as passwords, with no validated result. SalPhaseIon → SMALL remains the research priority, without assigning an unsupported numerical probability.

## 1. Primary source of "ASCII 127"

In `result.json`, message **#32613**, from **Jrk Bgrt**, dated **2024-11-29T07:47:19** in the export, says:

> I think I'll be going for ASCII 127 myself. But not overly dramatic.

It directly replies to **#32600**, from ArchOptic: "What character do I have to imagine myself as?". The nearby conversation mentions puzzle themes and characters. The attribution of the remark to the creator is documented; its cryptographic application is not made explicit in that reply.

X replied in **#32615**, on 29/11/2024, associating `ourfirsthintisyourlastcommand` with the last ASCII code, DEL, and with the prime 127. **The same interpretation already appears in #25419, from X, on 06/05/2024**, before Jrk's remark. No later reply from the creator directly endorsing #32615 was found in the examined stretch #32620–#32700.

The technical table confirms **127 = DEL**, but it does not turn that remark into an instruction to delete specific positions, replace `g` with zero or use a numeric base. [RFC 20](https://www.rfc-editor.org/rfc/rfc20.html).

Local sources: [occurrences and authorship](ascii127_provenance.json), [context and direct replies](ascii127_context.json), [examined follow-up](ascii127_followups.json). The times above are those of the export, without inferring a time zone. The public question about the origin of the remark also appears in [issue #104](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/104); the local recovery was not published externally.

## 2. A single bijective hexadecimal alphabet cannot serve both fields

The 36 pairs of symbols from `a..i` were examined as prefixes of two-character tokens. The reading is greedy, left to right, in the original order: a prefix symbol also consumes the following one; the others form single tokens.

Only the pair **`b/g`** produces **64 tokens of 16 types** for DBBI. The pair `b/c` also produces 64 tokens, but of 18 types; FAED ends with an incomplete prefix in that reading.

With the same `b/g` prefixes, FAED produces **451 tokens of 25 types**. The nine additional types are:

```text
bc bd bg bi ga gc gd gf gh
```

Therefore, the two fields cannot simultaneously be hexadecimal text under **the same bijective token → hexadecimal digit substitution**. This does not rule out different maps, homophonic substitution, a 25-letter alphabet, distinct functions for the fields or other tokenizations. It also does not authenticate DBBI as a hash merely for having 64 tokens/16 types. [Results of the 36 pairs](shared_prefix_constraints.json).

## 3. Limited arithmetic triage

Interpreting each whole field as decimal with `a=1..i=9`, two global maps were evaluated: all `g` as 7 or all as 0. DBBI has 302 bits and FAED 1,893 bits in both maps.

| Field / map | Prime factors found up to 100,000 | Remaining cofactor |
|---|---|---|
| DBBI, `g=7` | `5^3 × 109` | Composite, 288 bits |
| DBBI, `g=0` | `5^3 × 17 × 18043 × 75797` | Composite, 260 bits |
| FAED, `g=7` | None | Composite, 1,893 bits |
| FAED, `g=0` | None | Composite, 1,893 bits |

None of the four integers is a perfect power. This is only trial division by primes up to the indicated limit and a power test; **there was no complete factorization**, nor exclusion of general factorization/RSA models. [Values and cofactors](trial_division.json).

## 4. Prime bases: hypothesis and exact coverage

Hypothesis tested:

1. Keep the original order and convert `a..i` into digits `1..9`.
2. Allow **each occurrence of `g` to independently be 0 or 7**.
3. Interpret the whole field as a single decimal number.
4. Represent it in a prime base, with the most significant digit first and without leading zeros.
5. Interpret each digit of that representation directly as an ASCII code; accept only **32–126, TAB 9, LF 10 and CR 13**.

**All 55 primes up to 257** were tested. The motivation is to combine the numeric conversion already present on the page with the reference to primes. The choice of this mechanism is our hypothesis, not a proven instruction from the creator.

| Field | Mask space | Coverage | Result |
|---|---:|---|---|
| DBBI | `2^10 = 1,024` | All 55 bases, complete | No output entirely within the accepted ASCII set |
| FAED | `2^107` | 54 of the 55 bases, complete by constraints | No output entirely within the accepted ASCII set |
| FAED / base 127 | `2^107` | **Partial, time limit** | 177 outputs of 271 characters; no validated opening |

The exclusions do not require enumerating `2^107` masks. Each prefix of choices defines an integer interval containing all possible continuations. The algorithm computes the smallest integer in that interval that could have only digits allowed in the tested base. If it exceeds the interval's maximum, it eliminates the whole branch. The pruning is exact; the time limit is declared separately.

For example, in FAED the first digit is necessarily 3 in base 101, 18 in base 163, 4 in base 193 and 11 in base 257. Those codes already violate the accepted set. This **does not rule out binary data**, other ASCII controls, disposable headers, other orders, groupings or code shifts.

**109 of the 110 field/base searches** were concluded. An independent Python implementation reproduced all 109 exclusions, using 189 constraint nodes in total. For DBBI, an independent enumeration of the 56,320 mask/base combinations also agreed.

The partial FAED/127 search accumulated **3,932,596 nodes and 360,002 ms** in two limited runs. The resume point is saved in `resumeMinDecimal`. The 177 results are ASCII **by construction** and are therefore not evidence of intentional text. It is not assumed that they are all possible results. No run was left in the background.

Artifacts: [specification](prime_radix_spec.json), [results per field/base and resume point](prime_radix_results.json), [summary and candidates](prime_radix_summary.json), [independent enumeration of DBBI](dbbi_prime_radices.json), [independent check of the exclusions](independent_constraints.json).

## 5. DEL as removal and masks derived from the clues

The literal removal of each `g` from DBBI, independently, or its retention as 7 was also examined. The 1,024 masks generate **576 distinct integers**, because deleting equal adjacent symbols can give the same number. In the 55 prime bases and in base 256, there were 57,344 mask/base attempts, corresponding to 32,256 distinct integer/base cases: **no output entirely within the accepted ASCII set**. Arbitrary removal in FAED was not enumerated. [Result](dbbi_g_deletion.json).

For FAED/base127, 12 deterministic rules for choosing the zeroed `g` were checked: prime or non-prime positions, counted from 0 or from 1; prime or non-prime ordinals among the `g` themselves, also from 0 or 1; and bits of the original matrix by rows or in the URL spiral, repeated every 196 positions, with each polarity. All failed to produce complete ASCII; the best still has 45 digits outside the allowed set. [Twelve rules and counts](canonical_mask_checks.json).

## 6. Validation of the 177 available candidates

For each candidate, the original ASCII, the removal of all whitespace, the original in lowercase and the original in uppercase were used. Each material was tested directly as a password and as a lowercase hexadecimal SHA256.

- **708 distinct materials and 1,416 passwords** within this family.
- **8,496 AES attempts**: the three original blobs × EVP-SHA256 and EVP-MD5.
- **28 valid PKCS#7 paddings**, with the full plaintext preserved; no text validated. The largest ASCII proportion was 48.10%.
- **206,556 distinct scalars** checked against the target public key or its negation, with no match. They include SHA256 of the passwords, contiguous 32-byte windows in both orders, and hex/WIF candidates.
- No common format examined validated the 28 plaintexts: `Salted__` markers, ZIP, PNG, PDF, gzip and full zlib/gzip streams at the start. This does not cover all possible binary formats.

An independent Node verifier reconstructed the 177 integers, regenerated the 1,416 passwords and reproduced **all 8,496 AES decisions, including the failures**, comparing the 28 full plaintexts with the PyCryptodome run. The known phase 3.2 was the positive control. Padding alone does not authenticate a solution.

Artifacts: [candidate specification](candidate_checks/spec.json), [passwords in hex](candidate_checks/passwords.jsonl), [full plaintexts with padding](candidate_checks/padding_results.jsonl), [counts](candidate_checks/summary.json), [cross-check](candidate_checks/verification.json), [examined formats](candidate_checks/format_checks.json).

## 7. Reproduction and open point

Code: [constraint search](../../solver/prime_radix_constraints.cjs), [AES verifier and reconstruction](../../solver/verify_prime_radix.cjs). The former includes 53 successor controls, 25 mask comparisons with brute force, planted-text recovery in bases 101/163/257 and a comparison between a continuous run and an interrupted/resumed one.

To check the already saved candidates, at the repository root:

```powershell
node solver/verify_prime_radix.cjs
```

To continue the only incomplete search, using the saved point:

```powershell
node solver/prime_radix_constraints.cjs --resume
```

Each resume limits FAED/127 to 180 seconds or 20 million nodes. Running **without `--resume` restarts the results**. If new candidates appear, the materials/passwords and their AES tests must be regenerated according to section 6; the verifier rejects saved coverage that does not match the current list. The counts of this report describe the state of 177 candidates, before any future resume.

The most solid advance was recovering the source of ASCII 127 and ruling out explicitly delimited interpretations. Base 127 remains open in this model, but its current candidates do not provide a selection rule derived from the clues. The priority link remains **deducing a common transformation or distinct functions for DBBI/FAED that fully use the inputs and produce a verifiable password for SMALL**. There is no basis for declaring the puzzle solved, impossible or dependent on private information.
