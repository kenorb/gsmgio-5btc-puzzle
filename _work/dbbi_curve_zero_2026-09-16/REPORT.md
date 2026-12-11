# DBBI as a secp256k1 scalar with hidden zeros

**16/09/2026 — no final password or key found.** The hypothesis below
was exhausted and checked by a second implementation. No combination
produced the prize public key or its negation. This result does not
decrypt SMALL, COSMIC, or TAIL32.

## Hypothesis examined

The clues mention primes and characters to zero out. They do not specify
secp256k1 nor demonstrate that DBBI represents a key. This round tests
that additional interpretation, without language classifiers or AES padding:

1. Use the full DBBI, with `a=1,...,i=9`, as a decimal integer.
2. Choose a pair among the nine letters. Each occurrence of these letters may
   be zero or its original digit, independently. The others stay fixed.
3. Read the field in the original order or in the reverse order.
4. Reduce the integer by the group order `n` or by the field prime
   `p` of secp256k1. Require a valid scalar: `1 <= k < n`.
5. Compare `kG` with the known prize public key and with its negation.

The 36 pairs include all choices with no letter or only one
letter zeroed: it suffices to keep the digits of the other letters. The intersections between
pairs are intentional. The digit map was not altered and no
hash, truncation, byte reversal, or additional cipher was applied.

The constants used are those of [SEC 2, section 2.4.1](https://www.secg.org/sec2-v2.pdf).
The uncompressed public key matches the HASH160
`a9553269572a317e39f0f518cb87c1a0ee1dbae4`, of address
`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`.

## Coverage and result

| Measure | Result |
|---|---:|
| Models: pair × direction × modulus | 144 |
| Binary choices in the largest model | 43 |
| Largest single-half table | 4,194,304 |
| Left-table records, summed | 20,499,712 |
| Point queries, summed | 31,374,048 |
| Valid matches | **0** |

The sum of the binary spaces of the models is **35,538,237,967,872**.
That number includes overlaps and is not a count of distinct keys,
of AES passwords tested, or of curve multiplications performed.

## Why the split search covers the choices

Writing each zeroable decimal position as a weight, the list is split into
two halves. For the modulus `m`, let:

- `L = sum of the weights chosen on the left (mod m)`;
- `R = fixed base + sum of the weights chosen on the right (mod m)`;
- `k = (L + R) mod m`.

For `m=n`, one searches for `LG = ±P - RG`. For `m=p`, one searches for
`LG = ±P - RG + c*pG`, with `c=0` or `c=1`.
Upon finding a match, the reconstruction must confirm the carry
`c=floor((L+R)/p)`, the valid range of the scalar, and the resulting point.
Residues between `n` and `p-1` are not accepted as valid keys.

The point at infinity has an explicit representation. If several subsets
produce the same table point, all masks are preserved.
The search does not lose alternatives by using points as dictionary keys.

## Checks

The producer walks each half by Gray code, updating residues and
points. The verifier walks a binary tree with zero/one branches.
It reconstructed the 144 models from the source and fully repeated the searches.

For each half, counts and commutative fingerprints
of the full records were compared: mask, residue, branch identifier,
and compressed point. Each record gets a SHA256; the digests sum these
digests modulo `2^256`. The masks are part of the digest to preserve
the distinction between paths. All matches were also compared.

Both full implementations use coincurve/libsecp256k1 for the
curve arithmetic. The independence here lies in the model reconstruction
and in the enumeration algorithm; they are not two distinct curve libraries.

An additional check, in Node/OpenSSL and affine addition in JavaScript,
reproduced **all 7,452 samples** saved by the producer. It also
reconstructed the specifications and checked the hashes of the 144 files.
128 point-arithmetic controls passed in that implementation.

The search controls include 17 planted problems, compared with
full enumeration of **16,392 assignments**: small modulus with collisions,
reductions in `n` and `p`, invalid scalar above the order, zero, and four
positive cases derived from DBBI itself with `g` zeroable.

## Artifacts and limits

- [Specification](./spec.json), built by
  [dbbi_curve_zero_spec.cjs](../../solver/dbbi_curve_zero_spec.cjs).
- [Producer controls](./controls.json) and
  [summary of the 144 cases](./producer_summary.json); individual cases in `cases/`.
- [Full check by binary tree](./verification.json).
- [Sample check](./sample_verification.json), reproducible by
  [dbbi_curve_zero_samples.cjs](../../solver/dbbi_curve_zero_samples.cjs).
- [Final manifest](./final_qa.json), with hashes of the artifacts.

The two full passes were run as Python commands in this
session; their results and controls are preserved. No persistent
Python executable was created for these passes.

The conclusion holds for this direct representation of DBBI and up to two
zeroable letters. It does not rule out three or more letters, FAED, another digit map,
preprocessing, hash, AES passwords, or different operations suggested by
`matrixsumlist`. No process of this round is running.
