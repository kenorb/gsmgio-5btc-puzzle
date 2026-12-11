# Rereading "half and better half": the pair of keys, not the password of a blob

**State: structural hypothesis, unresolved.** This is not a brute-force campaign — it is a rereading of
the target, with a cheap and conceptually new test (the pair), which came out negative. It is recorded here because it changes
the success criterion and the direction of any future attempt, and because part of the value is recognizing what
the creator's own evidence suggests.

## The reframe

The last line the community decoded from phase 3.2.2 (VIC, `README.md`) is literal:

> IN CASE YOU MANAGE TO CRACK THIS **THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF** AND THEY ALSO
> NEED FUNDS TO LIVE

Keys in the plural. And the prize has **two** addresses:

- `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` — 1.25 BTC, 126 transactions → the *half*;
- `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa` — 3.75 BTC, never spent, 3× larger → the *better half*.

**Hypothetical** consequence (and this is where this report erred in its first version): that SalPhaseIon
produces two keys at once, `dbbi` generating one and `faed` the other. Every campaign up to 18/09 treated the
two addresses as an output filter of loose scalars, and nobody assembled an operation that emits the
**pair** and validates it together — that remains true. But the bridge between the phrase and the format is **not
demonstrated**, and `ENDGAME.md` §3.11 itself already warned:

> that the key of the second address is in some envelope is **not** proven: the address is from 2020
> and the creator glossed "better half" as the wife.

That is, the phrase speaks of **belonging** — whose the keys are —, not of format. From it one cannot
deduce that the two observed addresses are the two required outputs, nor that `dbbi` and `faed`
correspond respectively to each one. That correspondence was **this model's assumption**, and is
marked as such in `summary.json`. It is exactly the kind of reading that converts a personal expression
into a technical specification without authorization from the text.

Two hints reinforce that `dbbi` and `faed` are the two sources:

1. `dbbi` (91 symbols) has **proven structure** — the `b`/`be` markers at the prime logical positions
   (ENDGAME §6, 0/20,000 in the null). It looks like data with information.
2. `faed` (570 symbols) is **indistinguishable from i.i.d.** (ENDGAME §3.3). A truly random block on the page only makes sense if it *is* key material (direct entropy) — which is exactly the appearance a private key has.

Natural reading: `dbbi` → one half, `faed` → the other.

## Why the pair is a better oracle

Requiring that **the same operation O** give `O(dbbi) → one target` and `O(faed) → the other` has a double-coincidence probability of order 2⁻³²⁰. This allows sweeping parametric or ambiguous operations that, against
a single target, would produce noise candidates — under the pair criterion, a spurious hit is impossible in
practice. It is not opening a new and expensive search space; it is a **stronger success criterion** over the
cheap structural readings the creator's roadmap names (`yellowblueprimes`, `matrixsumlist`,
`yinyang`).

## The test (negative)

[`solver/lacunas_2026_09_18/par_half_betterhalf.py`](../../solver/lacunas_2026_09_18/par_half_betterhalf.py):
sources of `dbbi` (original, inverted, L84/L83 residue) × sources of `faed` (original, inverted, the
two yin/yang halves) — 16 source pairs, 560 common operations. Each operation is a reduction
(base 9, base 10 with `o`=0, sha256 of the digits, sha256 of the raw, sha256²) composed with a roadmap step
(identity, negation N−k, offset and XOR by `matrixsumlist`), also tested crossed
(`dbbi`→17ucy, `faed`→1GSMG). Criterion: `{addr(O(dbbi)), addr(O(faed))} ⊇ {1GSMG, 17ucy}`.

**Result: 0.** The control plants the h160s of two synthetic secrets and confirms that the pair
detector fires. The isolated direct readings (101 variations of `dbbi`/`faed`/residue/salts as key of the
two targets) also gave 0.

This does **not** refute the reframe — it refutes only the small set of "first-order" operations tested
here. The wall remains the usual one (ENDGAME §6): which segmentation of `dbbi` is intended (L83 or
L84), what `zeroed out` zeroes, and how `matrixsumlist` consumes the residue. It is an **interpretation** node, and
i.i.d. compatibility over 61 symbols does not prove absence of information — only that no enumerated operation extracted it.

## The creator's evidence: what it really says (revised with the verbatim export)

**Correction.** An earlier version of this report read the lines of 12/07/2026 as hinting that the final
step would be *non-computational*, and cited `itsinfrontofyoureyesbutyourenotseeingit` as a line of his. Both things are wrong, and the verbatim check in the export undoes both.

`itsinfrontofyoureyes…` is a token of the **2023-02-23 roadmap**, not a 2026 line; there is no
creator occurrence with that phrase in the exports (the ~30 hits are solvers quoting the roadmap).

As for the three lines: they are from **a single bar night** (21:17–22:30, he declared himself drunk at
21:26), and the context disarms the easy reading — the detail is in the context note of §2 of
`ENDGAME.md`. In short:

1. **The laptop is about his memory.** It answers "you only show up when there is a hint", right after *"A
   day later I can hardly understand what I have done. And that is not a joke"*. It means *the answer key I lost is there*, not *the missing piece is there*.
2. **In the same thread he asserts solvability**: "Yes" to *salphaseion is 100% solveable?* and *"I've verified
   many times back then … it's all still solvable with a few stable qubits"*. If it depended on the physical
   object, it would be an empty statement.
3. **The 2024 halvings** imply that he operates the keys by another means — a contradiction raised in the
   group and never answered.

The marked hint (`NOTE: that is a hint`) sits on **close friends**, and is paradoxical on purpose: they
have a better chance **despite not having the technical skill** of the group. What they have is his **vocabulary**. That is, the hint announces a **password class** — a word or expression of personal-informal register, from the same universe as `causality` and `thematrixhasyou` — and **not** impossibility.

**Consequence for strategy:** this is evidence *in favor* of continuing the cryptanalysis, with the
budget split between mechanism and **semantic candidate lists** within the ceiling of rule 4
(online tools, few layers). The "personal reference" family was already attacked with 104 public items
(§4-C, 1.7 M candidates, 0), which reduces but does not exhaust that class. Chasing identity,
places or the object is forbidden by rule 6 and has no operational value.

## The ordered pipeline of the roadmap (negative)

Second step of the same idea: instead of testing the roadmap tokens in isolation (as the whole
history did), **chain them**, the output of one becoming the input of the next, ending in the merge with
`faed` that emits the pair.
[`solver/lacunas_2026_09_18/pipeline_roadmap.py`](../../solver/lacunas_2026_09_18/pipeline_roadmap.py):

1. `yellowblueprimes` → initial data: residue of `dbbi` (L84/L83, proven) or the whole `dbbi`;
2. `matrixsumlist` → operator: the 28 sums of the matrix over the list (add/subtract mod 10, concatenate,
   select);
3. `lastwordsbeforearchichoice` → keystream: that string (and `thispassword`, `matrixsumlist`) in a1z26,
   added to the list;
4. `yinyang` → merges the `dbbi` side with `faed` (halves, XOR of the halves, raw/sha) and reduces to 32 B each.

144 cascades: **0**. The last three tokens of the roadmap (`wewontgiveawaythepassword`,
`itsinfrontofyoureyesbutyourenotseeingit`, `verylaststep…`) are meta-commentary, not operations.

### Correction of 2026-09-18: oracle defect and reduced scope

An independent audit of the script found a **real defect**, confirmed in the code and fixed:
`par()` only returned the complete pair, so a hit of **one** of the targets by the `dbbi` side, without the
other side, would be silently discarded. This violates rule 1 of `AGENTS.md`, which orders the hard
oracle to declare any privkey matching one of the addresses. The same pattern was in
`par_half_betterhalf.py`.

Both were fixed: **every isolated hit is recorded** and the pair became an additional classification.
The two controls now include a **regression of the bug** (one side hits, the other does not: the isolated one must
appear). Re-run, both give `hits_isolados: []` and `hits_par: []` — **no hit was
masked**, the factual negative stands. But what the negative *allows concluding* is smaller than
the previous version of this report claimed. Limits now declared in `summary.json` itself:

- **the `faed` side is fixed**: the 10 readings are computed once, outside the loops, and do not go through the
  roadmap transformations — only the `dbbi` side is transformed;
- **`yinyang` here does not mix the bytes** of the two fields; it only gathers the recognized targets of each
  side. It is not a merge, it is a joint check;
- **`lastwords` enters as the letters of the label**, converted into numbers — not as the words the
  label *refers to*;
- **there is no AES opening test** of the pipelines' outputs, only the key oracle;
- **the correspondence `dbbi`→one target, `faed`→the other is an assumption**, not a demonstrated instruction.

Honest consequence: extending only the `dbbi` transformations, keeping those ten fixed `faed`
readings, is not an informative test. The negative holds for the defined chains, with literal
labels and fixed `faed` side — it does **not** close the assembly of an intermediate password nor authenticate the
interpretation of `yinyang`.

## The "unidentified transformation" of the residue, attacked head-on (negative)

The proven flow is `dbbi → segmentation by prime positions → L83/L84 → residue of 60/61 symbols
→ ???`. [`solver/lacunas_2026_09_18/residuo_leituras.py`](../../solver/lacunas_2026_09_18/residuo_leituras.py)
attacks the `???` with the two readings the **creator himself taught or pointed to**, with a validated control
and scoring by `clean_scorer` (the original scorer would inflate the identity reading, rich in a–i):

**(1) a1z26 with ambiguous segmentation.** The creator wrote *"R=18 / A=1 / B=2. Could also be 21 or
1812"* — that is, `1,8,1,2` or `18,12`: the boundary ambiguity. Applied to the residue (digits 1–9
read as numbers 1–26, enumerating all boundaries), the space is **tiny**: 16 segmentations in
L84, 8 in L83. Only the few `1` and `2` generate branching; the rest of the digits (3–9) is forced. Best
score: **−6.904** (L84) and **−6.925** (L83) — and the "best" is the identity reading itself. Real English
on the same scorer: **−3.748**. There is no text, and the "1812" hint does not open the residue.

**(2) The page's literal method.** `Substitute(a–i,o → 1–9,0)` → `To_Base(16)` → `From_Hex`, which is
exactly what decoded `lastwordsbeforearchichoice` and `thispassword` (the control reproduces both
verbatim from the numbers documented in the README). On the residue: 26 bytes with **31 %**
printable in L84, 25 bytes with **44 %** in L83 — binary garbage. The residue has no `o`, so there are no
natural zeros; that is where *"some characters need to be zeroed out"* would enter, and that sweep
(choosing which symbols become 0) is already in the history as negative.

Residue composition, for the record: `e` 11, `f` 10, `g` 10, `c` 8, `h` 8, `i` 5, `d` 4, `a` 3, `b` 2
(L84); sum a1i9 = 341 (L84) and 336 (L83). The deviation from uniformity is not significant (χ² p 0.11, §6).

**What this says.** It is not "the right operation is missing": the two readings the creator *taught* for
this kind of segment produce garbage, and the space of the "1812" hint has 24 readings in total. The `???` is not an enumeration hole — it is an **interpretation** node.

## "Zeroed out": the last enumerable hole, closed

The creator said (2021-12-26) that *"prime numbers … definitely required to proceed"* and that *"some
characters need to be 'zeroed out'"*. The primes are already the `yellowblueprimes`, proven. What was missing was
the zeroing: the history swept zeroing **one** and **two** symbol types; three or more had never been
covered on the literal alphabet.

The whole space is small — 2⁹ = 512 subsets of `{a..i}` — and
[`residuo_zerados.py`](../../solver/lacunas_2026_09_18/residuo_zerados.py) runs **all** of them, including those
of size 0, 1 and 2 to reconcile with the history, on L84 and L83, in the published and inverted order.
There are 2,044 zeroing readings and 6,132 scalars, with three readings per case: the page's literal
method, the private key (decimal mod n, sha256 of the digits, sha256 of the bytes) against both targets in
both pubkey forms, and the pair criterion with the `faed` readings.

**Result: 0 keys, 0 pairs and 0 texts.** None of the 2,044 readings produces a single plaintext with
≥ 85 % printable; the best of the whole space is **0.72**, zeroing `a` and `g` in L83 — and it is not text.
Controls: the page reader recovers a planted ASCII and the key oracle finds a planted h160.
Time: 2.6 s.

This closes the item "what `zeroed out` zeroes" of the §6 *unknown link*, not by sampling, but
by exhaustion of the space.

## Order matters: `yinyang` may belong to the next stage

`ENDGAME.md` §6 records that the exported version of 28/04/2025 (#39237) **places yin-yang in the stage
after the AES opening**, and warns that this does not confirm the token as part of the current literal password. The two scripts of this directory do the opposite: they put `yinyang` **before** any
opening, as an operation that emits keys directly from the fields.

If the §6 reconstruction is right, the order to prioritize is

> obtain the material → **open an AES stage** → interpret yin-yang

and not

> interpret yin-yang over the current fields → emit two keys.

This is an **order** hypothesis, not a formula: the basis is documentary and was read in the repository, not in the original
export of the conversation. But it suffices to say that the negative of these scripts does not authenticate the
interpretation of `yinyang` that they themselves assume.

## Reference is not necessarily ingredient

A distinction the two scripts trample. The page gives labels — `matrixsumlist`,
`lastwordsbeforearchichoice`, `thispassword` — which are confirmed decodings. But that does not
determine that **their letters** are the cryptographic material. They may **name objects to obtain**: a list, a text excerpt, a password.

Using `lastwordsbeforearchichoice` as a numeric sequence is not the same as identifying *what the
last words before the choice are* and using that content. The scripts here implement the first
reading; their negative does not reach the second.

A caveat so as not to inflate this: other campaigns **already** tested real excerpts of the speeches, including
different boundaries for the Architect's choice (§4-C: 70,340 passwords, 474 k AES). So "using the speech
instead of the label" is neither a novel discovery nor a justification to repeat those excerpts. What remains
open is the **justified link** between the correct referent, the output of `matrixsumlist` and the
assembly of the next input — and, before the operation, knowing for each excerpt what is **instruction**, what is **data** and what is **reference to another object**. Turning everything into a number produces a computational chain
that may not be the intended chain.

## What this changes for whoever continues

- **Reorient the oracle to the pair**, not to scale-against-target. `par_half_betterhalf.py` is the
  framework: just extend `reducoes()`/`modificadores()` with structural readings, and the pair criterion
  holds the noise.
- **Compose the roadmap as an ordered pipeline** (`yellowblueprimes → matrixsumlist → lastwords → yinyang →
  …`), not token by token — which is how everything was tested so far.
- **Accept that the last step may be personal.** In that case the productive work is decoding the
  chain up to the message it reveals, not recovering the key by search.

Nothing here asks for an expensive campaign. The bottleneck is conceptual: the "unknown link" of §6.
