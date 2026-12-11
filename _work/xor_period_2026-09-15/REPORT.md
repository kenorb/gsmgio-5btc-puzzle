# XOR repeated after the decimal conversion

15/09/2026, America/Sao_Paulo. **The final password was not recovered.**
The round excluded a short-period XOR layer over FAED in the model
declared below. DBBI required an additional check; its two
seven-bit candidates with the fixed keys are not printable text and do not open AES.

## Hypothesis and exact condition

Hypothesis: turn DBBI/FAED into a decimal integer with `a=1..i=9`, allowing
a symbol to also mean zero at each occurrence; convert the integer
into minimal big-endian bytes; apply XOR with a repeated key to obtain
text. The use of XOR is a classical-cipher hypothesis, not an instruction
confirmed by the creator. [Cryptopals challenge 6](https://cryptopals.com/sets/1/challenges/6)
documents the repeated-key XOR mechanism.

If `P[i] = C[i] XOR K[i mod p]` and all bytes of `P` are smaller than 128,
then the highest bit of `C[i]` equals that of `K[i mod p]`. Therefore:

```text
MSB(C[i]) = MSB(C[i+p])
```

The condition covers **any content of the key**, including non-ASCII bytes.
There is no need to guess words nor to enumerate all keys. Passing the
condition allows building some seven-bit output, but it does not identify
text, key or the author's intent.

The searcher chooses the zeros by prefixes. Each prefix defines a decimal interval
containing all continuations. The smallest integer from
the lower bound that has the periodic high-bit pattern is computed. If it exceeds
the upper bound, the whole branch is impossible. The length in bytes is the
minimum of each integer, without removing bytes or inventing padding.

## 1. All keys with periods of 1 to 32 bytes

The 32-byte bound was declared to cover, among other sizes, a
14-byte list and a raw SHA256 digest. It is not a bound provided by the puzzle.
The complete fields were examined, in the original order and with all their
symbols reversed.

| Field | Symbol that may be zero | Cases | Result |
|---|---|---:|---|
| FAED | Any one of `a..i`, individually | 576 | All excluded |
| DBBI | `g` | 62 for periods 1–31 | All excluded |
| DBBI | `g` | 2 for period 32 | 32 direct and 16 reversed compatible masks |

**All 640 cases finished.** There were 2,361,112 nodes and 1,180,828 certificates.
It is not claimed that all possible XOR keys were physically executed:
the exclusion follows from the necessary condition on the high bits.

Restricted consequence: **FAED, in this representation, produces no ASCII through XOR
with any repeated key of up to 32 bytes**, whatever the single
zeroable symbol. In particular, a raw repeated SHA256 digest does not work.
Since the period-1 case is also impossible, an entirely
ASCII XOR sequence, even with different bytes and without repetition, does not solve FAED: its
high bits would all be zero and would not change the high bits of the ciphertext.

The verifier does not import the search algorithm. It directly counts how many
integers up to `N` have periodic high bits, treating each
minimum length in bytes separately. It confirmed all the intervals, the coverage without
overlap and all the candidates. For DBBI, it also directly enumerated
the 1,024 masks in the 64 cases: 65,536 agreeing checks.

Controls: the searcher checked 262,144 successors by simple enumeration,
32 small sets by brute force and recovered three planted ciphertexts.
The verifier passed 262,144 small counts, 400 enumerated intervals
and 1,500 checks of larger lengths.

Files: [specification](spec.json), [summary](summary.json),
[verification](verification.json), [48 compatible masks](witnesses.json).
The certificates are in the 20 `dbbi-*.json` and `faed-*.json` files of this folder.

## 2. What survives in DBBI is not a message

For each of the 48 compatible ciphertexts, the sets
of key bytes that could produce specific alphabets were computed, column by
column of the period 32.

| Allowed alphabet in the plaintext | Compatible ciphertexts |
|---|---:|
| Only `a..z` | 0 |
| `a..z`, digits, space, TAB/LF/CR | 0 |
| Upper/lowercase letters, digits and those spaces | 48 |
| Printable ASCII and TAB/LF/CR | 48 |

Therefore, an output with only lowercase letters and digits, like the neighboring
labels of the page, is also impossible in this model. Compatibility with a
wider alphabet still provides neither the key nor a phrase.

**14,042 distinct pre-images derived from the matrices and
their already recorded concatenations** were reused, applying SHA256 and using their 32 raw bytes
as the XOR key. Sources: the candidates of the `prime_geometry` round, the
passwords of `carry_color` and serializations of the 43 preserved lists. No new
password vocabulary was created. **674,016 key/ciphertext pairs** did not
produce complete seven-bit output.

An independent check rebuilt all the keys from the sources,
computed each XOR body directly, without the high-bit filter, and redid the
192 alphabet tests by set intersection.
See [results](dbbi_followup.json) and [check](dbbi_followup_verification.json).

## 3. DBBI with any zeroable symbol and the same keys

The previous test restricted DBBI to `g=0/7`. It was then widened to **any
one of the nine symbols**, individually, with the same 14,042 SHA256 keys, in
both directions. The program uses the high bits now fixed by the key to
cover all the zero choices.

**252,756 complete cases, 588,584 nodes, 420,668 certificates, no partial case.** Only two seven-bit plaintexts appeared, both with `b=0/2`,
in the original order and with the same key. Neither is fully printable.
The results differ only at the end and contain several ASCII controls.

The key's pre-image is `OCSILOTAKOUTEZ`, coming from an old extraction
through the last words of the README's editorial lines. The fragility of that
formatting was documented before; reusing the input for this
test does not authenticate its origin as an instruction of the puzzle. The two XOR bodies
are not evidence of an intentional message.

The bodies were tested directly and as hexadecimal SHA256: **four
passwords, 24 AES attempts against the three blobs and the two KDFs, zero valid padding**.
A separate verifier rebuilt all the intervals, the two candidates
and the AES decisions, disabling automatic padding and checking PKCS#7
manually. Hashes and 32-byte windows of the plaintexts provided ten
distinct valid scalars; none matches the x coordinate of the prize's
public key, including its negation.

Controls: 327,680 successors, nine planted ciphertexts, 327,680 independent counts,
1,500 larger lengths and the known phase 3.2 as the positive
AES control. The `g` case of this widening overlaps the previous check;
its counts must not be added as disjoint searches.

Files: [specification](known_keys/spec.json),
[summary](known_keys/summary.json), [certificates](known_keys/cases.jsonl),
[complete candidates](known_keys/candidates.json),
[AES](known_keys/aes.json), [independent verification](known_keys/verification.json).

## Reproduction and limits

```powershell
node solver/xor_period_constraints.cjs run
node solver/verify_xor_period.cjs
node solver/xor_dbbi_followup.cjs
node solver/verify_xor_dbbi_followup.cjs
node solver/xor_knownkey_constraints.cjs
node solver/verify_xor_knownkeys.cjs
```

There was no opening of SMALL, TAIL32 or COSMIC nor private-key recovery.
The conclusion does not cover multiple symbols zeroable simultaneously, other
numeric alphabets, other bases, additional transposition, binary data or
general XOR keys with period larger than 32. For DBBI with a symbol other
than `g`, the 14,042 declared keys were tested; not all possible keys.
The fixed keys start at the first byte; not all offsets are claimed
nor the reading of the bytes in reverse order.

This round closes the use of the lists and of their hashes as the XOR keys
described. It does not justify widening the word dictionary nor treating a
seven-bit output or a compatible alphabet as a solution.
