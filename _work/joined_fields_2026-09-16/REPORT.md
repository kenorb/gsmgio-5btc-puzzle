# DBBI and FAED as a single number

16/09/2026. **No final password found.** The direct concatenation of the
two fields does not produce seven-bit bytes in the model below. The broader
UTF-8 family was partially excluded and remains inconclusive
on 270 configurations.

## Hypothesis and coverage

The binary excerpt `matrixsumlist`, situated between DBBI and FAED, could be
an instruction inserted between two parts of the same decimal number.
We tested both orders of the fields and the independent inversion of each
one, keeping `a=1..i=9`. Each field independently chooses one or
two letters that may represent zero or its digit per occurrence.

There are 45 letter choices per field. With two orders of the fields, two
directions for each field and two orders of the bytes, that is **32,400 models**.
Leading zeros add no bytes to the minimal representation of the
integer. Erasing problematic characters or bytes is not allowed.

## Complete proof for seven-bit bytes

Writing the fields as `A` and `B`, the integer is `A × 10^L + B`, with `L`
equal to the decimal length of the second field. We can relax `B` to
any integer from `0` to `10^L−1`, instead of choosing its masks.
If that interval contains no integer made of bytes below
128, no interpretation of the second field can fix the first.

There were **180 complete trees**, covering the choices of the first field:
**1,274 nodes, 727 certificates, zero surviving intervals**. Since the
seven-bit property is independent of the byte order, the result covers
all 32,400 original models. In fact, it admits any numeric
content of the second field, a hypothesis more permissive than the original.

An independent program reconstructed the endpoints of each interval by
concatenating digits and counted the valid integers inside it. It also checked
that the certificates cover all masks, without overlap.
The controls recovered 24 planted messages; the counter was checked
on 65,536 small integers and 300 byte widths.

[ASCII specification](ascii_prefix_spec.json), [certificates](ascii_prefix_cases.json),
[summary](ascii_prefix_summary.json), [verification](ascii_prefix_verification.json).

## UTF-8: partial exclusion, with an explicit bound

We repeated the prefix analysis accepting strict UTF-8, including
control characters, in both byte orders. The **360 trees**
finished: 95,284 nodes and 34,966 certificates, verified by independent counting
based on the Unicode byte patterns.

Only three configurations of the first field leave possible intervals:

| First field | Direction | Zeroable letters | Byte order | Surviving assignments |
|---|---|---|---|---:|
| DBBI | Original | `b,d` | Big-endian | 5 |
| DBBI | Inverted | `b,e` | Big-endian | 11,050 |
| DBBI | Inverted | `b,e` | Little-endian | 1,801 |

Each configuration corresponds to 90 models of the second field. Hence,
the prefixes exclude **32,130 models** and leave **270** without exclusion
by this proof. Every model starting with FAED was excluded, even
allowing any second field of 91 digits.

The 12,856 surviving assignments allow some free numeric filling; they are **not decrypted messages**, and do not demonstrate
compatibility with the real letters of the second field.

The residual search examined real combinations, but was interrupted after
one configuration required too much processing. 9,837
complete records were preserved, with 178,563 second-field trees, 866,205 nodes,
522,384 certificates and no candidate recorded. Those residual records **did not go through the full independent verification** and do not
add to the authoritative exclusion count above. The interrupted original compressed file
was also preserved.

[UTF-8 prefix proof](prefixes.json.gz),
[summary](prefix_summary.json), [independent verification](prefix_verification.json),
[interruption record](partial_summary.json),
[preserved complete records](completed_cases.jsonl.gz).

## Limits and reproduction

The ASCII result does not automatically extend to Unicode text or
binary data. The hypothesis also does not cover other bases, substitution
of the nine digits, more than two zeroable letters in the first field,
interleaving, other page segments or additional operations.
There was no AES or private-key test: no candidate message
was produced by the recorded parts of this search.

```powershell
node solver/joined_ascii_prefix.cjs
node solver/verify_joined_ascii_prefix.cjs
node solver/verify_joined_decimal_fields.cjs prefixes
```

The [UTF-8 searcher](../../solver/joined_decimal_fields.cjs) runs the broader
family and can take a long time on the residual cases. It is not necessary
to re-run it to check the two preserved prefix proofs.
ASCII programs: [searcher](../../solver/joined_ascii_prefix.cjs) and
[verifier](../../solver/verify_joined_ascii_prefix.cjs).
UTF-8 verifier: [code](../../solver/verify_joined_decimal_fields.cjs).
