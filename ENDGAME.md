# GSMG.IO 5 BTC Endgame — single report

> **Status update (2026-12-12): the three endgame AES blobs are ALL OPEN** — the
> MD5 chain was reproduced end to end 2026-12-10 (`VERIFICATION.md` §3–§4/§15):
> Chain1 (the five tokens raw) → Chain2 (WIF of `Chain1[:32]`) → chain4 → cosmic
> (the seven-token XOR). The locks open; **no chain value reaches a puzzle-owned
> address** — the remaining surface is the interpretation/route, the two-keys
> combine and the yin-yang/next-phase question (the root `README.md`'s Summary
> carries the current state). The 2026-09-18 snapshot below is kept as the
> historical position; §3.2's "mirage" reading is superseded (see its note).

**Status as of 2026-09-18 (historical snapshot): the final phase is not solved.** None of the three AES blobs had been
opened in an authenticated way and the prize remains intact at
[`1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`](https://mempool.space/address/1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe)
(1.25635374 BTC, 126 transactions — the 2026-09-03 check; the 2026-11-04 independent check: 125,649,674 sat = 1.25649674 BTC). This document replaces the chronological notebook
(`docs/history/ENDGAME_chronological_2026.md`) as the source of truth: here is what is data,
what is proven, what has been refuted and with what coverage, and the only open lead. The report
of each experiment is in `_work/<experiment>/REPORT.md`, indexed in
[`docs/RESEARCH-INDEX.md`](docs/RESEARCH-INDEX.md). Working rules in [`AGENTS.md`](AGENTS.md).

## 1. The data (verbatim, checked byte by byte against the live site)

The page `gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32` (the SHA256 of
`GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`, the "hash the text" of phase 0) has
title `GSMG Puzzle`, two `<h1>` elements (`SalPhaseIon`, `Cosmic Duality`) and two `<textarea>`
elements. Nothing else: no script, comment or hidden attribute. In reading order:

| # | Content | Size | State |
|---|---|---|---|
| 1 | `dbbi` — symbols a–i | 91 = 7×13 | **not decoded** as plaintext (see §6; the Bifid route yields the 256-symbol object) |
| 2 | binary a/b (a=0, b=1, 8 bits) | 104 | = `matrixsumlist` |
| 3 | `faed` — symbols a–i | 570 = 15×38 | **not decoded** as plaintext (the full-period Bifid yields the `btcseed…` stream); statistically i.i.d. |
| 4 | `z` + a–i,o (a=1..i=9, o=0 → decimal → hex → ASCII) | | = `lastwordsbeforearchichoice` |
| 5 | `z` + same | | = `thispassword` |
| 6 | `z` + `shabef` (a1z26 = `sha256`) + text | | `our first hint is your last command` |
| 7 | blob **SMALL** (`Salted__`, salt `3ab585348552415d`) | 80 B of ciphertext | **OPEN** (2026-12-10 → Chain1); the a/b binary `enter` sits **inline** between the two halves of the base64 |
| 8 | `shabef ans too` | | `sha256 answer too` |
| 9 | blob **COSMIC** (salt `2d3f6fe06dc950e6`) | 1328 B | **OPEN** (2026-12-10 — the seven-token XOR) |

There is also the blob **TAIL32** (salt `b45a5e3d827593ca`, 80 B) at the end of the phase 3.2 plaintext, after
"Raising the stakes without extra chances of winning. A fubcd-king & oracle-queen, thingky mvps,
on a sad board but as wide as the first one seen." The creator confirmed (2023-06-10) that it is real. *(Superseded 2026-12-12: it
**opened** 2026-12-10 — Chain2 under the reproduced MD5 chain, `VERIFICATION.md` §3.)*

Strings (the full transcriptions are in `README.md`, section Salphaseion):

```
dbbi = dbbibfbhccbegbihabebeihbeggegebebbgehhebhhfbabfdhbeffcdbbfcccgbfbeeggecbedcibfbffgigbeeeabe
faed = faedggeedfcbdabhhggcadcfeddgfdgbgigaaedggiafaecghggcd… (570)
```

**Phase 0 matrix** (`assets/phase0-assets/follow_the_white_rabbit.png`, 14×14, 350 px; the `/puzzle` page is the PNG
1048×1556 with the matrix, a red band, the logo, the address QR and the banner text): 101 ones;
read in counterclockwise spiral from (0,0) it gives `gsmg.io/theseedisplanted`. Exactly five
colors: black, white, blue `#3F48CC` (15 cells), yellow `#FFF200` (9) and **one whole cell**
`#FEFEFE` at (row 7, column 4) = spiral index 163. The 24 blue/yellow cells are at the
spiral indices 7, 15, …, 191: the last bit of each byte of the URL (blue = 1, yellow = 0), a
verification frame drawn by the author. The center contains a white rabbit in pixel art
(decoration; the "matrix of 102 ones" was a sampling error). Row sums
`[6,10,8,7,6,6,5,4,9,9,7,8,7,9]`, column sums `[8,10,8,10,8,7,3,6,7,5,9,6,6,8]`.

### The canonical figures (2026-12-12)

The same quantities appear across the documents with different values — they
reconcile as **envelope vs payload** and **CRLF vs LF** counts. These are the
canonical numbers (the blobs from `tools/gsmg/data.py`; the plaintexts from
the `assets/` copies):

| Object | Envelope | Payload / plaintext | Notes |
|---|---|---|---|
| the small SalPhaseIon blob | 96 B (128 base64 chars) | 80-byte payload | salt `3ab585348552415d`; opens → Chain1 (79 B) |
| the phase-3.2.2 blob | 96 B (128 base64 chars) | 80-byte payload | salt `b45a5e3d827593ca`; opens → Chain2 (79 B) |
| the Cosmic Duality blob | 1,344 B (1,792 base64 chars) | 1,327-byte plaintext | the "Dualite" blob; the seven-token XOR |
| the URLBLOB (quarantined) | 112 B (152 base64 chars) | — | a community artifact, not a puzzle blob |
| the phase-2 plaintext | — | 648 B (CRLF) / 642 B (LF) | the chat's "1,312-char hexdump" = a 656-byte capture variant |
| the phase-3 plaintext | — | 4,090 B (CRLF) / 4,032 B (LF) | |
| the phase-3.2 plaintext | — | 2,422 B (CRLF) / 2,411 B (LF) | the record's "2,411 B" = the LF count |

## 2. What the creator said (Jrk Bgrt / @SoWut, Telegram)

| Date | Quote | Use |
|---|---|---|
| 2020-01-14 | "Roses are White but often Red. Yellow has a number and so does Blue. Go back to the first puzzle piece without further ado. It might have shown you only one door, beware that the rabbits nest may contain a whole lot more." | led to the "hash the text" of phase 0 → endgame URL |
| 2020-05-21 | "First or zero" | answers the numbering of the piece/phase zero (#4105), not the indexing of the primes; the segmentation of §6 was found in base 1 |
| 2021-03-05 | "Infrared" (to "xor black/white/yellow/blue? or sum for red") | no operation yields a password (§5-F) |
| 2021-04-01 | "R=18 / A=1 / B=2. Could also be 21 or 1812 bit" | a1z26 |
| 2021-12-26 | "prime numbers … definitely required to proceed. … some characters need to be 'zeroed out'" | primes = §6; "zeroed out" still without an operation |
| 2023-01-09 | "At least prime number is very important to get any further." | same |
| 2023-02-23 | inverted binary: `yellowblueprimes matrixsumlist lastwordsbeforearchichoice yinyang wewontgiveawaythepassword itsinfrontofyoureyesbutyourenotseeingit verylaststepisatruegiveawaypromised` | the roadmap |
| 2023-06-10 | TAIL32 "Correct" (opened 2026-12-10 → Chain2), "No" (it is not the SalPhaseIon hint) | |
| 2023-08-06 / 2025-04-28 | "Once you hit a 'ying yang', you'll be able to solve it the same day"; "when yingyang is reached, 2 hours max" | yinyang is a step, not the password |
| 2024-01-26 | "Regular Bitcoin Private key" | target = Bitcoin private key; the quote does not determine a binary, textual or intermediate representation |
| 2022-12-11 | ".... That is very specific" about the **cover** of the book *Cosmic Duality* (yin-yang of star fields, one white star and one yellow) | the "page 39" was a community addition |
| 2026-07-12 | "My close friends have the best chance of solving it (a few tried). But they don't have the skills some of you do" + "NOTE: that is a hint"; "I have a hidden laptop which I haven't touched in years. On that thing… is the actual answer"; "The \"5\" btc was never the actual prize. That was only a tiny fraction"; "salphaseion 100% solvable: Yes" | **password class**, not impossibility — see the context note below |
| 2026-09-01 | "Couple hours, and no." — answer to "how long did it take? did you work alone?", i.e. **not** alone; to "two sloppy days" he answered "Same same". "Pfff. Coincidence." (YOUWON) | **complexity ceiling**: online tools, few layers |

**Context of the night of 2026-07-12 (checked verbatim in the export; it corrects the easy reading).** The four
quotes above come from a single bar session, 21:17–22:30, with him openly drunk ("I might me
drunk", 21:26). It is not a structured drop, and three points disarm the reading "the answer is locked
in a physical object":

1. **The laptop is about his memory, not about the puzzle.** The quote responds to complaints that he only
   shows up when there is a hint, and comes right after "I have these moment where I get into a frenzy … A day
   later I can hardly understand what I have done. And that is not a joke" (21:37) and after an "I don't know
   right now" (21:45) to a primes theory. The meaning is *the answer key I lost is there*, not *the piece
   missing from the puzzle is there*. On 16/07, to a participant who joked that he had gone looking for the laptop, he
   answered "Well, it's hidden in a room with a hidden door" — a joke, with no operational content.
2. **In the same thread he asserts solvability:** "Yes" to *salphaseion is 100% solveable?* (22:01) and "I've
   verified many times back then after some sad rushed mistakes, it's all still solvable with a few
   stable qubits" (22:03). If the solution depended on the physical object, the claim would be empty.
3. **Contradiction raised in the group and never answered** (17/07): if he has not touched the laptop in years, the
   2024 halving transactions imply he operates the keys by some other means.

The marked hint (`NOTE: that is a hint`) is about **close friends**, not about the laptop, and is
deliberately paradoxical: the friends have a better chance **despite not having the technical skill** of the
group. What they have is his **personal/cultural vocabulary**. Operational reading: the final step is a
word or expression of informal-personal register, from the same semantic universe as `causality` and
`thematrixhasyou` — a **password class**, not a new mechanism nor an inaccessible secret. This is
evidence *in favor* of continuing the cryptanalysis under the ceiling of rule 4, not against. "Some already found
it. And understood not to risk it… 🤐" and "Iykyk" (22:17–22:20) are unverifiable claims made in the
same session. Chasing identity, locations or the object is forbidden by rule 6 of `AGENTS.md` and has no
operational value. `itsinfrontofyoureyesbutyourenotseeingit` is **not** a quote of his: it is a token of the roadmap of
2023-02-23; there is no occurrence of the creator with that phrase in the exports.

Telegram exports up to 2026-09-17: no creator quote after 2026-09-01 (the export of
04/09 to 17/09, with 1,209 messages, has none of his).

## 3. Proven facts

1. **KDF.** The authenticated blobs of phases 2, 3 and 3.2 open with `openssl enc` EVP_BytesToKey
   **SHA256** (openssl ≥ 1.1.0), not with MD5 using the known passwords. The `Salted__` header
   is compatible with a password and a salt, but does not identify digest, iterations or padding use.
   The PBKDF2 tests, EVP digests and `-K` with 9 IVs came out negative on the parameters and the
   enumerated corpora; this does not prove the KDF of the three blobs — which have since opened under EVP-MD5 (2026-12-10, `VERIFICATION.md` §3).
2. **The "community chain" is a mirage.** *(Superseded 2026-12-12: the chain was
   **reproduced** 2026-12-10 — both 80-byte locks open under EVP-MD5 with the claimed
   hashes, end to end (`VERIFICATION.md` §3–§4); the "mirage" reading conflated two
   claims. What stands: the chain does not reach a puzzle-owned address, and the cosmic
   plaintext is high-entropy — the padding/entropy arguments apply to the plaintext's
   interpretation, not to the locks' opening.)* Chain1 (SMALL with the password of the five tokens), Chain2
   (TAIL32 with the resulting WIF), `cc` (COSMIC with the XOR passphrase `a795de11…`), Chain4, the "35
   blocks", `half`/`better_half` and `BTCSEED`: all open only under EVP-**MD5**, have `0x01` padding and
   high-entropy plaintext (the false-positive signature), the Chain4 mask is constructed
   (`cosmic[158:166] XOR "Salted__"`), and `BTCSEED` depends on only 8 of the 570 symbols of `faed`
   (keeping those 8 and changing the other 562, the prefix survives in 1,000/1,000 cases). The
   addresses `1JG648…`/`145ZQ9…` derived from it belong to a scam, not the prize.
3. **`faed` is i.i.d. material** (conditional entropy and mutual information at lag 285 within the
   null; 3,381 structured permutations without signal): it rules out a real Bifid-570 and a direct or permuted checkerboard over `faed`.
4. **Strong statistical evidence that `dbbi` was built with `b`/`be` markers at the prime logical positions**
   (§6): 0 in 20,000 shufflings and a single family in 2,925 rules. The author's intent is inference, not measurement.
5. **The `#FEFEFE` cell is a whole, uniform cell** (25×25 px, exactly 625 px in three
   identical captures), not antialiasing: the image has 25 marks, not 24. The exact origin of the RGB
   is not verifiable in the reference JPEG.
6. **Site revived on 2026-08-15**: the puzzle data (matrix, `dbbi`, `faed`, blobs) are
   identical to the Wayback captures; the HTML has cosmetic differences (a new comment in
   `/choiceisanillusion…`, `<H1>` back to `<h1>` in the endgame). The root is a farewell animation;
   404 = `Hello :-)`; 71 themed paths = 404.
7. **Oracle.** The authentic plaintext of phase 3.2 has only 58.9% ASCII (EBCDIC cp273 segment)
   and used to be discarded as noise by the historical oracle. `G.semantic` now recognizes a nested openssl
   blob (`Salted__`/`U2FsdGVk`, 0 false positives in 200 k) and the EBCDIC signature; 431 k
   plaintexts from 2026-09-17 and 9,967 from 2026-09-02 were re-scanned: 0.
8. **Scorer.** `solver/scorer.py` was trained on the Telegram export and learned the quadgrams of
   `dbbi` itself (DIFH = −5.13 vs THEQ = −4.06); the identity reading of the §6 residue scores z +6.9 with
   it and z 1.5 with the clean scorer. Every historical score over a–i-rich outputs is inflated.
9. **Calibrated noise** (720 k random passwords): padding z between −1.2 and +2.1 per sub-family and
   `printable` up to ~0.60 in 80 B are the normal behavior of chance. At scale ≥ 10⁷ the rate of
   reference is Σ_{j=1..16} 256⁻ʲ = 1/255 (the `unpad` accepts 1–16), not 1/256: against 1/256 a batch of
   10⁸ is born with z ≈ +2.6 (proven by the padding-length histogram of the round of
   2026-09-17). The `printable` ceiling rises with the number of paddings: 0.62–0.65 with ~143 k per blob of
   80 B. Largest deviation seen so far: z +3.75 in a sub-family of 151 k decryptions, reproduced, with no
   possible mechanism and p ≈ 0.03 after look-elsewhere — chance.
10. **Null ECC surface:** exposed pubkey, 6 signatures with distinct `r`, small or related nonces ruled out (BSGS), ECDLP intact.
11. **Two-address oracle.** The two spending transactions of `1GSMG…` (`2aa9a4a9…`, 2.5 BTC;
    `88cdb3cd…`, 1.25 BTC) sent the halvings to
    [`17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`](https://mempool.space/address/17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa),
    which holds 3.75055856 BTC, has never spent (pubkey not exposed) and is a **distinct** key (the compressed
    form of the `1GSMG` pubkey gives `1cc6xa…`; the community had already noted it, #69284). That the key of `17ucy`
    is in some envelope is **not** proven: the address is from 2020 and the creator glossed "better half"
    as his wife. But until 2026-09-17 `solver/oracles.py` and `G.fast_priv_scan` compared only against
    `1GSMG`: every privkey scan of the project was blind to 3/4 of the funds. The kit now tests both
    (`O.PRIZE_ADDRS`, `O.TARGET_H160S`; `fast_priv_scan` compares the h160 of both pubkey forms, with
    a planted control in the self-test). Retroactive re-scan of all stored hex content (plaintexts
    with padding and also decoder materials, §3.14):
    694,386 previous (81,862,702 checks) + 1,331,155 from the "taught operator" round
    (231,207,482): **0**. The 16! MITM (§4-B) requires the target's pubkey and **cannot** be redone for
    `17ucy`; the other historical privkey negatives hold only for `1GSMG`, except the families
    re-verified in §3.14.
12. **Parallel review of the stored bytes against both targets.** Separate implementation from that of
    §3.11 (`solver/oraculo_duplo_2026_09_17/oracle.py`), done in parallel on the branch
    `codex/oraculo-duplo` over a distinct corpus (`_work/` + `solver/`, with prefixes); the
    overlap with the §3.11 corpus was not measured. It also noted
    that `G.fast_priv_scan` scanned only raw32, although the docstring mentions hex/WIF. Result:
    **zero keys of both targets** in 592,339 unique contents (58,357,232 raw32 attempts, 674
    hex64 and 3 valid WIFs), with compressed/uncompressed pubkeys and independent controls.
    It is a finite snapshot of preserved plaintexts, prefixes and representations; it does not recover
    discarded candidates nor extend to the second target the old searches based on the exposed
    pubkey. Coverage and limits in the
    [double-oracle report](_work/oraculo_duplo_2026-09-17/REPORT.md).
13. **Multi-agent audit of 18/09: coverage widened, still no solution.** Phase 3.2
    uses the inverse cp273 direction relative to the textual decoder initially implemented.
    The fix reproduces the 1,539 authentic Beaufort bytes at offset 447; a new textual scan
    of the 592,339 previous contents: zero additional candidates and zero hits. **Declared
    gap:** the §3.11 corpus (694,386 plaintexts + 1,331,155 from the "taught
    operator" round) had not gone through the inverse cp273 view nor through UTF-16 (closed in §3.14).
    Also recovered were 225,854 full plaintexts of COSMIC binaries and Bifid tails
    that did not belong to the previous corpus. The completed scan verified all
    253,179,237 raw32 windows in each BE/LE orientation (**506,358,474 attempts**) against
    both targets, with no hit. The independent audit checked the 2,506 batches, the
    corpus/code hashes and the empty hits file. The old Go scanner ended for lack of memory,
    although a report cites the computed count as a run. Separately, the filter
    of the stream modes could discard interior binary keys before persistence:
    that large space remains open. [Scope and evidence](_work/multiagente_2026-09-18/REPORT.md).
14. **Swarm of 18/09: reproduced gaps closed, no solution.** Seven ideation lenses (six
    from Claude and the Codex Astra) proposed 17 hypotheses. The 13 from Claude fell at the adversarial
    gate with prior ≤ 2. The 4 from Codex and the 3 oracle gaps reproduced by the
    verifiers became test fronts, each with independent review. Result: zero
    candidates and zero hits in 6.58 M AES decisions and ~168 M privkey tests against both targets.
    - **cp273 and UTF-16 views over the §3.11 corpus** (1,894,673 contents, 6 views): 0. The
      §3.11 corpus is of hex contents, which include decoder materials; it is not only
      plaintexts.
    - **Decimal → bytes → EBCDIC in the repertoire of the authentic direction.** The 16/09 search pruned
      by the repertoire of the wrong direction, and the false negative was demonstrated. The full-integer
      reading was redone (33.8 M integers of `dbbi` and 13.1 M literal and bijection configurations):
      0 accepted texts.
    - **256-bit selections of `faed`** as password pre-image (1.15 M AES) and against `17ucy`: 0.
    - **Numeric list + quote before "choice"** (474 k passwords, 2.84 M AES): 0.
    - **CBC without padding.** COSMIC block by block over the 1.27 M forms of the historical corpus and
      SMALL/TAIL32 without unpad with the 7 operands, with raw32 BE/LE: 0.
    - **`17ucy` in the historical scalars** (11.19 M: full F6, brainwallets, corpus of 466,310
      bases, `.cjs` families, `prime_host`, `select256`): 0.
    - **Plaintexts of 17/09 left in `%TEMP%`**, which no re-scan had read (152,952
      contents, 150 M raw32 BE+LE windows): 0.
    - **Still open:** only the stream modes. The raw32 without unpad of the 1.27 M corpus in SMALL/TAIL32
      was closed (498,682,408 BE/LE windows against both targets, 0; padding z −0.87), and the other
      four open ones declared here were closed in §3.15.
      [Report](_work/lacunas_2026-09-18/REPORT_A1_A2.md).

    [Report, fronts and reviews](_work/enxame_2026-09-18/REPORT.md).
15. **Gaps of 18/09: the four cheap ones closed, no solution.**
    - **EBCDIC by decimal codes in the authentic direction of 3.2** (the 26,127,728 cases of 16/09, with
      the historical scripts intact): 45 segmentable cases and 58,232,392 paths, but none passes
      52% of letters and space nor 58% of letters and digits (exact maximum by DP over all the
      paths). The three decimal readings of 16/09 are covered in both directions.
    - **Corrected re-collection of §3.11:** `retro_dois_alvos.collect()` lost `.jsonl` lines to
      `splitlines()` (breaking at `\x85`/U+2028). Today there are 1,723 contents, 909 outside any
      corpus; raw32 BE/LE and 7 views: 0.
    - **N−k** of the 11,188,119 scalars of `retro_17ucy`, against both targets: 0.
    - **Orphan corpus, layers C and D** (15 other ciphers; 797,172 survivors and 12,754,752
      block assemblies, with the 17/09 counts reconciled): 0 in ~985 M BE/LE tests against
      both targets. The whole orphan corpus (A through D) is covered against both targets.

    [Report](_work/lacunas_2026-09-18/REPORT.md).

## 4. What was refuted, by family

Each line has declared coverage, a hard oracle and, when there is a score, a matched null; the exact
numbers and the scripts are in the reports linked in `docs/RESEARCH-INDEX.md` and in the scripts of
`solver/`. **Reopening any family is allowed; check the declared coverage before
coding.** New creator input or a reproduced coverage gap, as in §3.13, are
strong reasons to reopen; the negative of a finite enumeration does not exclude all functions
of the same family.
The historical privkey negatives hold for the address actually configured in each
experiment; the review of §3.12 only widens the coverage of the preserved bytes.

### A. Public claims
| Claim | Test | Result |
|---|---|---|
| Issue #108: "two typos in the SMALL blob" (2026-08) | the page **already** has `J`@18 and `s`@51 and the salt `3ab58534…` that the issue calls corrected | refuted with character precision |
| Issue #111: FirstHalf/BetterHalf of a 2432 B `gros` | 2432 is the size of the **ciphertext** of phase 3.2; no blob yields a plaintext of that size | irreproducible |
| Issues #110/#99: 12 addresses extracted from the cosmic | they operate on the reproduced chain (the plaintext is high-entropy) | no value |
| "YOUWON" (`(dbbi − M91) mod 26`) | look-elsewhere ≈ 3%; 216 AES + privkey | coincidence ("Pfff. Coincidence.") |
| Chain "23/16/7/&8/Hb_m!%D" (Codex, 2026) | ≥ 15 equivalent artifacts in the enumerated space | noise |
| *Looking Forward* (the "Bingo" of 2026-03-03) | password (5.77 M AES), running key (7.05 M), book cipher, 16 engravings, scan pages | 0 |

### B. Decoding of `dbbi` and `faed`
| Family | Coverage | Result |
|---|---|---|
| Decimal → hex → ASCII (the page's method) with zeros: each letter, up to two, **all** the occurrences, `g→0/7`, UTF-8, EBCDIC 1141, prime bases 11–257, base 127, bases 29/31/37 with alphabets, powers, Brotli/Zstd/zlib/gzip | full-coverage certificates (2^107 masks etc.); EBCDIC by full integer and by concatenated codes redone in the authentic direction of 3.2 (§3.14, §3.15) | 0 |
| Straddling checkerboard / VIC direct and permuted, Bifid 3×3 exhaustive (60,480 classes) and 5×5, Trifid, Bazeries, Nihilist, Polybius, MadHatter | 104 M decodes + GPU hill-climb with controls | 0 |
| Transpositions by `matrixsumlist`/`lastwords…`/`dbbi`, keystreams mod 9/10 (lists, tokens, colors, primes), running keys from the corpus and the book (6.4 M alignments) | | 0 |
| RSA per character with primes of the colors, `dbbi` as secp256k1 scalar, `dbbi` as SHA256 of lists (525 k pre-images), sums of rows/columns/rings/diagonals/rectangles in all dimensions, inner products, distances | | 0 |
| Zero-free encodings (bijective base 9, codes with erased zeros, trits) | 11.6 M models; **partial coverage**: DBBI admits 192,969 compatible models and only the best path of each was tested | 0 |
| L83/L84 residue as **direct scalar** of `1GSMG`, bases 2–19, global digit assignment with collisions, two signs | 72 configurations, 3.15 billion configuration/assignment pairs; two independent C implementations in the tree; 22 positive controls each + 80,780 assignments enumerated literally | 0 |
| `dbbi` (64 `b`/`g` tokens) as **hex private key** under **all** the 16! bijections | MITM on the curve, 4 orders × 2 signs = 1.67 × 10¹⁴ keys; planted control recovered exactly | 0 |

### C. Passwords
| Family | Coverage | Result |
|---|---|---|
| Historical corpus (page tokens, roadmap, Architect, Matrix, Mr. Robot, Venus Project, new site, Cosmic Duality OCR, phase 3.2) | 466,310 base passwords × 3 forms = 1.27 M, on the 3 blobs × 2 KDFs | 0 |
| "our first hint is your last command" as a composition grammar; "seven intertwined" (concatenation, XOR of sha256, chained; intertwined only over 9 tokens of the roadmap/page, k=1); roadmap tokens in 1–3 parts, with the §6 residue | ~7 M + 6.7 M + 60 k | 0 |
| `faed` as 95 RGB colors at the 95 zeros of the matrix (570 = 95 × 6); row/column sums as password; 720 configurations | 109,440 passwords, 656,640 AES; raw32 without padding filter on the outputs (610.7 M windows) | 0 |
| Unicode passwords (☯, trigrams, 陰陽/阴阳/太極/음양, emojis; UTF-8/16, NFC/NFD) | 754 k passwords | 0 |
| `matrixsumlist` as the operator the creator demonstrated (`R=18/A=1/B=2 → 21 \| 1812`): a1z26 ordinals → sum \| list over 152 named objects and the output of `yellowblueprimes` at L83 and L84 (bits as digits and as binary) | 230,506 passwords, 1.38 M AES, 253 k privkeys (both targets) | 0 |
| `lastwordsbeforearchichoice` literal: windows before the 5 occurrences of "choice" in the Architect transcript, quotes, cut blocks, with RAB and z codec | 70,340 passwords, 474 k AES, 211 k brainwallets | 0 |
| "seven intertwined" as character intertwining of the 7 password-level operands (phase 1, `causality`, 227 B and 62 B junctions, `thematrixhasyou`, URL, title+address): 28 sets × 7! orders × k 1–9 × inversions × case | ≈ 285 M AES (whole COSMIC), 11.6 M privkeys (both targets) | 0 |
| **Diff of the monologue against the *Matrix Reloaded* script** (two concordant transcriptions). Unique deviations: insertions YOU/ME/WELL/NOT/CODES/HOPEFULLY, "WE"→"I", SIXTH→LAST, ONE→YOU, MATRIX→PUZZLE, PROGRAM→BASICS, ZION→"YOUR WILL TO LIVE AND", "ENTIRE HUMAN RACE"→"ENTIRENESS OF YOURSELF SELF… CIAO BELLA O", + the GSMG plea (HUNDRED FOURTY, WISEMAN ABOVE). Tested: inserted/duplicated words as password; extra letters of the misspellings (24 permutations "UIHG"); ONE→YOU map applied to the Bifid; positions of the duplicated words as block indices; selections 7+16=23 blocks; slices of 140. **Consequence the map did not record: the numbers 23/16/7 are from the script** ("select from the matrix 23 individuals — 16 female, 7 male"), not the creator's choice — see §6. [History](docs/history/ENDGAME_chronological_2026.md) | ≈ 120 canonical phrases on the 35 blocks, SMALL and COSMIC (raw + sha256hex), plus the mechanical tests of the diff | 0 |
| "twenty-three ciphers" as a codec family: 65 single-byte and the multi-byte ones (UTF, CJK), in both directions, over stored plaintexts, page fields and passwords | 762 k AES, ≈ 100 M reinterpretations | 0 |
| Duality (`half / better half`, yin-yang): one blob as the other's password, halves of SMALL around `enter`, cuts at all points, XOR, matrix complement, cover stars (proxy) | 265 k passwords, 1.6 M AES | 0 |
| Personal reference by the grammar of the phases: 104 public items of the creator's world, arity 1–3 (4–6 on the short list), 7 materials, separators | ≈ 1.7 M candidates, 32.6 M AES | 0 (verbatim triples at 67.5%) |
| Extension of the previous with the informal-personal register of 12/07 and 16/07 that the inventory missed: 41 unpublished items (his typos included), disjunction guaranteed by construction | 19,913 candidates, 358 k AES, 19,913 brainwallets; matched null z +0.57 | 0 (z +1.16) |
| "our first hint is your last command" literal: the sha256 published on 22/04/2019 as the `-pass` argument; "second door" = `sha256(title + 17ucy…)` and variants | 217 passwords; 10 URLs (all 404) | 0 |
| Password as **file** (`-kfile`/`-pass file:` = 1st line; 89 artifacts, PNG chunks, digests of the bytes, 128 k lines of text) | 767 k decryptions | 0 |
| Texts of the revived site, cover/book, creator quotes, openssl command lines | | 0 |

### D. Tool premises
| Premise | Coverage | Result |
|---|---|---|
| The cipher is aes-256-cbc | 16 ciphers/modes of `openssl enc` × corpus 1.27 M × 3 blobs × 2 KDFs = 122 M, control per cipher with the real CLI | 0 recognized; the stream-mode filter does not cover interior raw32 binary (§3.13); CBC without padding: closed — COSMIC block by block, SMALL/TAIL32 with the 7 operands (§3.14) and the 1.27 M corpus in SMALL/TAIL32 without unpad (498.7 M BE/LE windows, 0) |
| The ciphertext blocks are published out of order (the `enter` as a mark) | 120 permutations × cross salt SMALL↔TAIL32 × 2 KDFs × 1.27 M = 1.22 billion logical; block oracle agnostic to IV/order/padding: 0/10.18 M pairs with ≥ 2 clean blocks | refuted; the negatives are of **password** |
| The page's method converts odd hex with a **leading zero** (`G.z_method` and ~40 scripts), unlike CyberChef's `From_Hex` (pairs from the start). It only diverges with odd hex, which printable text never produces, and for bytes encoded by the creator the leading zero is the exact inverse ([report](_work/hex_paridade_2026-09-18/REPORT.md)) | CyberChef reading on the 1,767 divergent configurations of L83/L84/`dbbi`/`faed` × 512 zeroings: 3,296 passwords, 19,776 AES, 18.4 M raw32 windows | 0 |
| Alternative KDF/IV, raw `-K`, key = passphrase XOR | | 0 |

### E. Direct key and selection
| Family | Coverage | Result |
|---|---|---|
| BIP39/BIP32 from lists, matrix, colored indices, BTCSEED | see the historical notebook | 0 |
| 256-bit selection of `faed` by principled indices (primes, colors, `g`/`i`, multiples, i/i+285) | 3.77 M privkeys; **partial**: the AES arm ended up ~200× thinner | 0 |
| Numbers of the colors (479/484 and derivatives) as parameter; cell 163 as pointer (symbols and bits); URL with the blue bits zeroed | 1.1 M | 0 |
| Color as selector over `dbbi` at primes; yin-yang inversion (**partial**); spectrum (a–i ↔ IR…UV, nm/THz) | 3.5 M + 0.9 M + 11.9 M | 0 |

### F. Media and forensics
PNGs (alpha, LSB, sub-pixel, chunks, QR = address URL, central rabbit), the Decentraland
MP3 (frames, metadata, unallocated areas; only `HASHTHETEXT`), HTMLs (byte by byte), authentic
plaintexts of the phases (nothing beyond CRLF and the EBCDIC segment, which is an exact cp273 bijection),
Wayback of the whole domain (no unpublished page): **nothing hidden**.

## 5. Ready work not executed

`dbbi` as **password** sha256-hex of SMALL under the 16! bijections has no linear structure and requires
brute-force AES. The OpenCL kernel is built and validated end to end
(`solver/gpu_aes16_dbbi_hex/`, exact controls, nested blob included), but it yields 44 M/s
sustained on the RTX 5060: **132 h per variant** (direct/lowercase/SMALL; reverse, uppercase, TAIL32
and COSMIC are only parameterization). It was not launched; `python launch.py` resumes from checkpoint.

## 6. The open lead: `yellowblueprimes` in `dbbi`

Rule (community atlas, 2026-09-15; reproduced and verified here): numbering the **logical** positions
of `dbbi` from 1, at a **prime** position one consumes `b` or `be` from the physical text,
at the others a symbol, and full consumption of the 91 symbols is required.

- There are exactly **two** segmentations (L83 and L84, they differ only in the final `e`); **0 in 20,000**
  shufflings preserving counts; **single family in 2,925 rules** (other letters, suffixes,
  0-based primes, counted from the end, physical, compound, squares, Fibonacci: none). `faed` admits
  no segmentation under 4,248 variants.
- L84: 23 primes, **16 `b` + 7 `be`** — the Architect's numbers ("twenty-three ciphers, sixteen
  encryptions and or seven intertwined passwords"). Types as bits (`b`=0, `be`=1):
  `00001000110000100110010` (in L83 the final `e` becomes the 23rd `be` and the last bit becomes 1: `…0110011`). They match position by position with the colors of the 25 events of the matrix in
  spiral order (`BBBBYBBBYYBBBBYBBYYBWYYBY`, `#FEFEFE` = blue) omitting two events — 22 and 25,
  or 23 and 25: a familiar p of 6.3 × 10⁻⁴. Only the spiral order fits. **But L83 also fits** (omitting
  22/24, 23/24 or 24/25): the colors confirm the segmentation and neither disambiguate it nor bring
  new information. There are 5 matches in total, not 4.
- L84 residue (61 symbols outside the primes):
  `difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeeae` (L83 = without the final `e`).
  **It is indistinguishable from i.i.d.** (χ² p 0.11, autocorrelation p 0.20, bigrams p 0.67).
- Exhausted over the residue and the 84/83 tokens (0 on everything): decimal/base 9 with all the choices of
  zero; checkerboard (all escapes, 27 alphabets), Polybius/Bifid 3×3, a1z26, bases, indices
  in texts; keystream `matrixsumlist` (mod 9/10); all grids vs the matrix sums (with a=1..i=9 the
  residue sums 341 in L84 and 336 in L83; the matrix sums 101); residue in the matrix cells; sums as reading order; 60/61 as
  parameters; markers as key/selection/XOR/number; omissions as parameter; 16/7/23
  as partitions and iterations; intertwining of the 7 words of 3.2.2; anchors in the Bifid of `faed`;
  7×12 grid; residue as key over `faed`; SHA256 grammar of phases 2–3.2 with 60,005
  concatenations; "column j = letter j of the label" (7×13, 15×38).

**The two bindings remain unknown: which segmentation is the intended one and how `matrixsumlist` consumes
the residue.** On the **first**, the 16/7 argument is the best available reason for L84, but it is weak and
it must be said why. In favor: of the two segmentations the rule admits, only L84 gives **23 = 16 `b` +
7 `be`** (L83 gives 15 + 8), and the quote that states those numbers is the plaintext of 3.2 itself. Against, and
decisive for the weight: **the numbers are from the movie script, not from the creator.** The Architect of *Matrix
Reloaded* says "reinserting the **prime program**. After which you will be required to select from the
matrix **23 individuals — 16 female, 7 male**"; the creator swapped only the nouns (`program→basics`,
`individuals→ciphers`, `female→encryptions`, `male→intertwined passwords`). Hence the adjacency between
"prime" and "16/7" — which looked like design — is structure of the copied text. Add that **23 does not discriminate**
(π(83) = π(84) = 23, an arithmetic consequence of the length) and that the two segmentations, differing by
one token, always have adjacent partitions. The argument is **conditional**: if the creator drew `dbbi`
to match the numbers he was going to quote, then L84. Nothing has changed in favor of L83, and L84 was already the premise in
use — most campaigns scan both, and `prime_host_l84_2026-09-17` fixed L84 by declared decision,
recording that "the justification of this choice remains a hypothesis". The gain is of priority, not of knowledge.
[Note](_work/l83_cosmic_2026-09-18/DISCRIMINANT.md). On the **first**: the coincidence that the COSMIC has 83 AES blocks and L83 has 83 tokens was
tested as a correspondence and **has no substance**. Partitioning the 83 blocks by the 23 prime positions,
the four statistics (mean, variance, bits per byte, entropy) give a lowest p = 0.433 against 20,000
random partitions — 1.0 after Bonferroni. The coincidence drops from "clue" to "number" and **does not
discriminate L83 from L84**. The test would only see structure in the ciphertext; if the markers say something about
the blocks that only makes sense after decrypting, no test over the CT would detect it. In the same round, the
segmentation was **rebuilt from scratch** by independent implementation: exactly the two come out, with
L84 at 16 `b` + 7 `be` and a residue identical byte by byte to the one published here, and L83 at 15 `b` + 8 `be`.
[Report](_work/l83_cosmic_2026-09-18/REPORT.md). On the second, an **inverse** reading was tested and closed on 18/09: that the residue **is**
the object the label names — the list of the 14 row sums and 14 column sums —, rather than being the target of the
operation. This covered the gap that `symbolic_color_sums_2026-09-16` left explicit ("combine rows and
columns into a list of 28 values"). The weight bounds come from the data, not from choice: blue appears in
22 of the 28 sums and yellow in 15, so a 3-digit blue would require ≥ 72 digits and a 4-digit yellow
would require ≥ 73, against the 60/61 symbols of the residue — hence blue ≤ 99 and yellow ≤ 999, with all pairs
of primes included. In L83 and L84, in both directions, with the 512 global choices of zeroable letters and
16 orders: 0 in 524,288 combinations, and 0 in a second method with 1,564,864 combinations of weights and profiles.
**Independently verified by the coordinator** with his own code (2,046 targets, 1,564,864
combinations and 240,928 constructions of compatible length — the three numbers identical, 0 reconstructions),
besides the color grid checked against `G.COLORED` and the raw32 scan of the same deliverable redone in full
(8,347,680 BE/LE windows, 0). It does not close other bases, arbitrary permutations of the 28 sums nor the sums
inside another transformation.
The same principle (the label names an object) was applied to the other labels, with an algebraic
ceiling even stronger: **the residue has no `o`, so its digit string has no zero**, and in a1z26 only
`j`(10) and `t`(20) generate zero — the source text cannot contain `j` or `t`, and `t` is the second most
common letter of English. This immediately kills `lastwordsbeforearchichoice`, `thispassword`, `matrixsumlist`,
`causality`, `thematrixhasyou` and `enter` as literals; `yellowblueprimes` and `yinyang` pass the filter
and die on length (27 and 11 digits against 60/61). About the object the label names: of the 200
windows before the 5 occurrences of "choice" in `MISC.txt`, only 13 (6.5%) survive the filter and none
has a compatible length. It closes "the residue is the **a1z26** encoding of an English text". The
**decimal ASCII** reading was also closed, by structural impossibility: the digit `2` cannot start
any printable code (21–29 < 32; 2xx > 126), and the residue contains `2` (the letter `b`) — the exhaustive
enumeration of the DAG gives **0 paths** on the four targets. With the page's `To_Base(16)` method (closed in
PR #7, exhaustive because it is bijective), the three natural decimal encodings of the residue are closed.
The **arbitrary bijection** was also scanned (3,628,800 assignments × 4 targets): in decimal
ASCII it gives **0 viable readings**, which makes that closure independent of convention; and **a1z26 is also closed by exhaustion**: the canonical path
(monoalphabetic substitution, 1,451,520 pairs) has best score −5.739 against −3.766 for English, and the paths
**with pairs** — previously only sampled — were closed by an exact threshold test (a path with mean ≥ L exists ⇔ max(sum − L·n_quadgrams) ≥ 0, one DP pass): in 1,501,920 viable bijection-target pairs,
**0 reach L = −4.5**, with best margin −59.21. With this the textual readings of the
residue are exhausted; only non-decimal bases and **objects that are not text** remain outside —
the latter is the living hypothesis, because the residue may simply not encode language.
Its **first concrete instance** was already tested and discarded: the residue as **selection by jumps**
over `faed`. The ceiling is its own — the sum of the jumps (341 in L84, 336 in L83) fits in the 570 of `faed` without
wrapping around, which limits the initial offset to 230 and 235 values. With the 3,712 selections scanned (4 residues ×
2 anchors × 2 directions × all offsets): best text score −6.516 against −3.679 for English,
0 key hits and 0 candidates in 44,544 AES (padding z −0.58).
Other selection instances followed: jumps over `dbbi` with wrap (1,456, exhaustive) and
pairs `(row, column)` in `faed` and in the matrix (exhaustive) — 1,480 materials, best score −6.328,
0 keys and 0 candidates in 17,760 AES; `dbbi` as a grid of pairs is **impossible by ceiling** (the residue
has value 9 at both parities and `dbbi` has only 7 rows); and jumps with arbitrary bijection remain
**sampled** (199,951 materials, best −6.014), because the sum varies from 233 to 377 and always fits in 570,
so no bijection is eliminated by length.
[Report](_work/residuo_saltos_2026-09-18/REPORT.md).
[Report](_work/residuo_como_somas_2026-09-18/REPORT.md).
The third item, **what "zeroed out" zeroes, is closed** as an enumerable space: the 2^9 =
512 subsets of zeroed symbols (not only the 1 and 2 of the history), in L84 and L83, in the published
order and reversed — 2,044 readings, 6,132 scalars — yield the key of neither target nor
a single text with ≥ 85% printables (best of the whole space: 0.72, zeroing `a` and `g`). Also
closed are the two readings the creator taught or pointed to for this kind of segment: a1z26 with
ambiguous segmentation (the hint "21 or 1812" yields only 16 readings in L84 and 8 in L83, the best being the
identity, clean score −6.9 against −3.7 for English) and the literal method of the page
(`Substitute`/`To_Base(16)`/`From_Hex`, with a control that reproduces `lastwordsbeforearchichoice` and
`thispassword`), which over the residue gives 31%/44% printables.
[Report](_work/half_betterhalf_2026-09-18/REPORT.md). Statistical compatibility with i.i.d. in
60/61 symbols does not exclude encoded information. The negatives support only the enumerated
operations; they do not demonstrate the need for external information. The audit of 18/09 found
real gaps (§3.13), and the author stated on 06/08/2023 (#9607) that the participants already had
the information. The exported version of 28/04/2025 (#39237) places yin-yang in the phase after the
AES opening; it does not confirm that token as part of the literal current password.

## 7. How to work

See `AGENTS.md`, which prevails. In short: hard oracle (privkey of one of the two targets, or
a certified AES opening); KDF SHA256; hypothesis in prose, finite, with positive control and matched
null (≥ 100 shufflings); clean scorer for text; plaintexts in hex; check this table
before coding; report in `_work/`, script in `solver/`, line in the index; entry here only if
it changes the map. **New campaigns remain welcome** — creator input, a reproduced gap
or a family absent from §4 are strong reasons; creative hypotheses and untested methods
too. The stop condition of each campaign is in its `spec.json`. "Five negative families in a row"
is a management heuristic, not a scientific conclusion.

## 8. Reproducible scripts (main ones)

| Script | What it proves |
|---|---|
| `solver/experiments/claude_endgame_2026_09_02/gsmg_common.py` | kit: data, oracles, decoders with self-test |
| `solver/verify_community_claims_2026_09.py` | issues #108/#111/#110/#99 |
| `solver/final_chain.py` | reproduction of the MD5 chain (for audit, not solution) |
| `solver/ct_montage_attack.py`, `ct_blockscan_oracle.py`, `ct_montage_corpus_collect.py` | ciphertext montage × corpus; block-by-block oracle |
| `solver/mitm16_dbbi_hex/` (Go) + `make_config.py` | 16! bijections of `dbbi` as privkey |
| `solver/gpu_aes16_dbbi_hex/` (OpenCL) | 16! bijections as password (ready, not run) |
| `solver/premissas_2026_09_17/` | ciphers/modes, `-kfile`, spectrum, Unicode, forensics, retro-EBCDIC |
| `solver/primos_2026_09_17/`, `solver/prime_host_*.cjs` | segmentation by primes, residue, `faed`, `matrixsumlist`, markers; clean scorer |
| `solver/zero_free_*.cjs`, `solver/diagonal_sum_*.cjs`, other `*.cjs` | encoding/sum families closed with independent verification |
| `solver/prize_nonce_bsgs/`, `solver/prize_*.cjs`, `solver/gsmg_sig_recover.py` | ECC surface of the prize |
| `solver/operador_ensinado_2026_09_17/` | RAB operator, last words, seven intertwined, codecs, duality, personal reference; two-target oracle and re-scans (`retro_dois_alvos.py`, `v4_rodada_dois_alvos.py`) |

Full taxonomy in `solver/README.md`; chronological history in
`docs/history/ENDGAME_chronological_2026.md`.

---

**2026-12-11 pointer:** the creator's 2026 statements have grown substantially since
§2 above (the CommunityGroup corpus, the July/September 2026 sessions: "the 5 btc was never
the actual prize — only a tiny fraction", the hidden-laptop hint, "some already found it and
understood not to risk it"). The current statement catalog lives in the Telegram export's
`ANALYSIS.md` §5 and `VERIFICATION.md` §29.
