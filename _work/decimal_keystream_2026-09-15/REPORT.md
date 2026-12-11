# SalPhaseIon: lists, decimal keys, and nine-symbol alphabets

Date: 15/09/2026, America/Sao_Paulo.

**No final password or final decryption was validated in this round.** The
results below eliminate explicitly bounded models. They do not prove
that the puzzle is impossible nor that the clues are wrong.

## Material and confirmation criterion

The full DBBI (91 symbols) and FAED (570 symbols) fields were used, the
14×14 binary matrix, the original colored positions, and the three boundary
blobs: SMALL, TAIL32, and COSMIC. The preserved input is in
[`inputs.json`](../prime_geometry_2026-09-11/inputs.json).

SHA256 of the fields, without spaces:

- DBBI: `71fe46259e270c113529dfaded4b59c59a9dffd826a7202ab07fc498b6a2c5ca`.
- FAED: `066191b4aafc114fbca7f0d168382f40129c4ff18490375b689741081d5ef3c2`.

An AES opening must provide content coherent with a verifiable
consequence, or a key that matches the prize public key.
PKCS#7 padding, by itself, does not confirm a password. As a positive control,
the programs reopen the known phase 3.2 with EVP_BytesToKey/SHA256.
The plaintext of that control has SHA256
`b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34`.

## 1. Matrix lists as periodic decimal keys

Hypothesis: `a=1..i=9`, with each occurrence of `g` possibly 0 or 7;
apply a periodic decimal key; interpret the result as a single
decimal integer; convert it to minimal big-endian bytes, all smaller than
128. The fields were used in the original order and fully reversed.
The test allows ASCII controls, being broader than printable text.

The 27 initial lists include row/column sums, color counts,
assignments of the primes 2/3 to the colors in both orders, binary values of the
rows/columns, prime weights, and colored positions. Each list gets two
serializations (residues modulo 10 or decimal concatenation), both
directions, and all cyclic rotations. This generates 2,012 distinct keys.

The three digit-by-digit operations, modulo 10, are `C-K`, `C+K`, and `K-C`.
**24,144 complete cases; no seven-bit text possible.** 43,538 nodes were
visited and 33,841 exclusion certificates by intervals were emitted.

A second family allows the carries of integer arithmetic: the three
operations are done modulo `10^L`, with `L` equal to the field length.
It uses 43 lists and 3,326 keys, including 16 additional color lists.
**39,912 complete cases; no candidate.** 75,444 nodes were visited
and 57,678 certificates emitted.

The additional values come from two external conventions: position in the visible
spectrum (yellow 3, blue 5) and resistor code (yellow 4, blue 6), with
variants that replace the values by the corresponding primes. Sources:
[NASA](https://cosmicopia.gsfc.nasa.gov/qa_gp_b.html) and
[Vishay](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf).
**The use of these conventions in the puzzle is our hypothesis, not a confirmed
instruction from the creator.**

Also tested were 1,600 SHA256-hex passwords derived from the color lists:
isolated lists and explicit concatenations with the fields and two readings of
`lastwordsbeforearchichoice`. The phrases are
`reinsertingtheprimebasicsafterwhichyouwillberequiredto` and
`sheisgoingtodieandthereisnothingyoucandotostopit`. The pre-images and separators
are in [`carry_color/passwords.json`](carry_color/passwords.json).
On the three blobs, with KDF SHA256 and MD5: **9,600 attempts, 31 paddings,
no validated decryption**. None of the 16,816 scalar checks
against the public key found the prize.

The independent verifier counts the admissible integers in each interval,
without importing the searcher. It confirms the **64,056 cases and 91,519 certificates**,
the full coverage of the choices of `g`, and the 9,600 AES attempts with
manual PKCS#7 removal. Controls: 65,536 small integers and 300 large intervals,
besides the planted controls of the searchers.
Results: [`summary.json`](summary.json),
[`carry_color/summary.json`](carry_color/summary.json) and
[`independent_verification.json`](independent_verification.json).

## 2. All decimal keys of one to six digits

For FAED, **all** decimal keys of lengths 1 to 6 were exhausted,
including leading zeros, in both directions of the field and in the operations
digit by digit `C-K` and `K-C`. Addition is redundant in this complete key space.
All choices of `g=0/7` are covered by intervals.

These are **4,444,440 key/direction/operation combinations**, not 4,444,440
distinct AES passwords. Result: 9,621,640 nodes, **zero candidates and zero
interrupted cases**. The 24 `.nodes` files store the count per key;
their hashes are in the [summary](short_keys/summary.json).
An [accounting check](short_keys/accounting_check.json) confirmed the
sizes, hashes, and sums of the counts of all 24 files.

Controls: 240 comparisons with the generic searcher and 12 recoveries of
planted messages of 237 bytes. This search did not receive a second
independent full enumeration. It does not cover larger periods, other bases,
transpositions, or encodings that require bytes above 127.

## 3. Morbit and Pollux

The alphabet `a..i` has exactly nine symbols, like the nine combinations of
pairs used by Morbit. Pollux allows several symbols to represent
dot, dash, or separator. The rules described by the
American Cryptogram Association were implemented:
[Morbit](https://www.cryptogram.org/downloads/aca.info/ciphers/Morbit.pdf) and
[Pollux](https://www.cryptogram.org/downloads/aca.info/ciphers/Pollux.pdf).
The published examples were reproduced as positive controls.

The `9! = 362,880` Morbit maps and the `3^9 = 19,683` Pollux maps
were exhausted for both fields, original and reversed: **1,530,252 decodings
tested, no pending maps**. The grammar accepts A–Z, 0–9, and the explicit punctuation
table preserved in the summary, with separators between letters/words.

Morbit produces no valid output in any of the four field/directions.
Pollux produces 12 syntactically valid outputs, all in original DBBI;
none opens the blobs. Their direct and SHA256-hex variants, with explicit
case/space adjustments, give 96 passwords: **576 AES attempts, five
paddings, no validated decryption**.

This rules out the declared direct readings. It does not rule out Morse with an
additional transposition layer, variable substitution, or another grammar.
Results: [`morse/summary.json`](../morse_2026-09-15/summary.json) and
[`morse/candidates.json`](../morse_2026-09-15/candidates.json).

## 4. Each symbol as 0, 1, or removal

The `3^9` fixed maps of `a..i` to `0`, `1`, or removal were exhausted,
both fields and their inversions, both bit orders per unit,
printable 7/8-bit ASCII (plus TAB/LF/CR), and 5-bit Bacon with
26- and 24-letter alphabets. The only allowed leftover is a suffix of zeros
smaller than one unit. Empty or degenerate outputs were also retained.

Of the **629,856 decodings**, 32,474 pass the grammar, generating 23,350
distinct outputs. Their direct forms, SHA256-hex, and lowercase produce
92,818 passwords: **556,908 AES attempts, 2,193 paddings, no coherent opening
identified**. The highest proportion of printable bytes in the outputs
accepted by padding is 58.23%; that score is not used as proof of a solution.
Results: [`binary/summary.json`](../binary_partition_2026-09-15/summary.json).

## Independent verification of Morse, binary, and prize keys

A second program re-enumerated all the maps. For Morse, it uses another
permutation generator and separates dot/dash chains, instead of the incremental
state of the searcher. For the binary readings, it uses bit chains and
textual conversion, instead of accumulating values numerically.

It confirmed the 1,530,252 Morse attempts and their 12 outputs, the 629,856
binary attempts and their 23,350 distinct outputs. It re-ran the **557,484
AES attempts** of those two families with manual PKCS#7 removal,
confirming all the successes and failures and the bytes of the 2,198 outputs with
valid padding. The separate decimal check covers the other 9,600
attempts and 31 outputs.

The pre-images of exactly 32 bytes were also verified, the candidate
SHA256 hashes, and all the consecutive 32-byte big-endian
windows of the 2,198 outputs, besides 64-character hexadecimal sequences. These are
**1,074,236 scalar checks; zero matches**. The comparison
uses the x coordinate of the prize public key, including the possibility of a
negated scalar. The total of checks does not claim uniqueness of the scalars.
Not all possible key derivations were tested.

Full result:
[`independent_verification.json`](../binary_partition_2026-09-15/independent_verification.json).
An additional inspection of the 2,229 outputs of the three families found at
most 14 consecutive printable ASCII bytes and none of the tested leading
headers: OpenSSL `Salted__`, gzip, ZIP, bzip2, XZ, Zstandard, PNG
or PDF. These tests do not rule out every possible binary format.

## Reproduction

In the repository root, with Node.js:

```powershell
node solver/decimal_keystream_constraints.cjs
node solver/decimal_carry_color.cjs
node solver/verify_decimal_keystream.cjs
node solver/decimal_short_key.cjs 6
node solver/morse_endgame.cjs
node solver/binary_partition_endgame.cjs
node solver/verify_morse_binary.cjs
```

The scripts write the results only to the local directories of this round.
They do not send candidates to external services nor move funds.

## Consequence for the investigation

**567,084 AES attempts** were run across the three families that produced
passwords. The password totals are distinct within each family, with no
claim of deduplication across families. The 2,229 padding acceptances
did not provide a validated decryption.

The operational link between `yellowblueprimes`, `matrixsumlist`, DBBI, and FAED
remains unknown. The results do not justify resuming the old community binary
chain as if it were authenticated. Still missing is a rule
derived from the clues that yields a verifiable opening of SMALL, TAIL32, or
COSMIC; this round does not provide the password nor the requested final result.
