# The residue as a direct scalar, in bases 2–19

**Status: negative.** No validated key. Result of an independent continuation; what the
coordinator verified is marked as such.

## The hypothesis and how it differs from the history

The residue, read as a **positional integer**, would be the key scalar of `1GSMG…` itself. This is
different from what `source_prime_radix_2026-09-16` closed: that report required all bytes of the
conversion to fall in 0–127 (a **textual** hypothesis) and, for that reason, never got to trigger
private-key comparison. Its negative is about language, not about a key.

It is also a distinct object from the historical MITM over the 64 `b`/`g` tokens of `dbbi` (§4-B): there the material
is `dbbi` as a whole under 16! bijections, here it is the L83/L84 residues.

## Model

For each base `b` from 2 to 19: residue L83 (60) or L84 (61), in original order or with the symbols
reversed; each letter `a…i` receives a digit from `0…b−1`, **constant across all occurrences**;
**collisions allowed** (two letters may receive the same digit) and leading zeros free — which
makes the space broader than a bijective substitution. It is read as a positional integer, reduced
mod `n`, and **only exact point equality** is accepted: `kG = P` or `kG = −P`.

There are **72 configurations** (18 bases × 2 residues × 2 directions).

## The algebra that makes this feasible — verified by the coordinator

What avoids testing trillions of scalars one by one is the decomposition by positional weights. For each
symbol `c`, with `L` the length:

```
W[c] = Σ b^(L−1−i)  sobre as posições i onde s[i] = c     (mod n)
k    = Σ d[c] · W[c]                                       (mod n)
```

and therefore `kG = Σ d[c] · (W[c]·G)`, which allows splitting the nine symbols into two groups and matching
points (meet in the middle). Thus `b⁹` assignments cost `b⁴ + 2·b⁵` points.

**I checked this identity**: `k = Σ d[c]·W[c] mod n` matches pure Horner on **5000/5000** random
cases, in bases 2–19 and over the four residues.

*(My first test gave 1071/2000 due to my own bug: for base > 10 I built the string with `str(d[c])`, and a
digit 12 becomes two characters. Redone with Horner, which is unambiguous.)*

## Results (accepted from the report)

| Measure | Main | Verifier |
|---|---|---|
| Configurations completed | 72 | 72 |
| Configuration/assignment pairs covered | 3.148.621.119.756 | same set |
| Left-side points generated | 2.250.660 | 36.533.196 |
| Points queried (two signs) | 73.066.392 | 4.501.320 |
| Checks by scalar multiplication | 9.552 | 5.148 |
| **Matches** | **0** | **0** |

Two C implementations with different construction and search (carry increments and a hash table
versus Horner with a sorted vector and binary search); both use OpenSSL for the arithmetic, so the
independence is in the structure, not in the library. **Controls:** 22 positives in each program,
including repeated digits, leading zeros, both signs and integers larger than `n` (which exercise
the modular reduction); plus 80.780 assignments enumerated literally in eight small instances, with
comparison of the **complete set** of solutions, and two instances with a target outside the
admissible set, correctly rejected.

The count of 3,1 trillion is **combinatorial coverage**, not a number of scalar multiplications nor of
distinct keys — there are collisions and overlap between bases and variants. The report states this.

## Why only `1GSMG…` — correct caveat, checked here

The method requires the target's **complete public point**. `1GSMG…` has already spent, so its pubkey is
published and is in the kit. **`17ucy…` has never spent**, so its pubkey is unknown and the meet in the
middle simply does not apply to it. I checked: the report's caveat is correct and is not a scope omission.

## Scope

**Excludes:** the residue being *directly* the scalar of `1GSMG…`, in any base from 2 to 19, under any
global digit assignment (with collisions) and in both signs.

**Does not exclude:** bases above 19 (the 2–19 range is a chosen scope, not deduced from the clues); digits
varying per occurrence; SHA256 or another derivation from the residue; use as AES key, seed or
material of another layer; `matrixsumlist` as an operator; permutations of positions, cutouts or reversal
of **bytes** (reversing symbols is not reversing bytes); and the target `17ucy…`.

It also **does not decide L83 versus L84** — the argument grounding that choice is in
[`DISCRIMINANT.md`](../l83_cosmic_2026-09-18/DISCRIMINANT.md).
