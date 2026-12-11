# L84 chosen: testing the consequences of 16/7

17/09/2026. At the user's request, the reading of **84 logical positions** was
adopted as a premise for executing the next steps. **The tests produced
no validated password and no prize key.**

## Fixed choice

DBBI is segmented into 84 tokens, with `b` or `be` at the 23 prime positions.
There are 16 `b`, seven `be` and 61 symbols outside those positions. In the figure,
FEFEFE counts as blue; events 22 and 25 are omitted, keeping one
representative of each byte 1–23. This is selection A of the community atlas.

It was not necessary to resolve the ambiguity with L83 to run this
round: L84/A was fixed explicitly. The justification of this choice
remains a hypothesis. The previous analysis is in the
[report of the new export](../prime_host_delta_2026-09-17/REPORT.md).

The seven yellow positions are:

| Counted unit, origin 1 | Positions |
| --- | --- |
| Among the 23 markers | 5, 9, 10, 15, 18, 19, 22 |
| Among the 84 logical tokens | 11, 23, 29, 47, 61, 67, 79 |

These two lists have distinct functions in the tests below.

## Tests executed

**1. Interleaving of the known phrase.** The ordinals among the 23
markers select these words from the already decrypted phase 3.2 message:

```text
TO PRIVATE KEYS BETTER THEY ALSO TO
```

The atlas reports that permuted concatenations have already been tried. Here the
operation was different: emit one letter of each word, successively,
skipping exhausted words. All 5.040 orders of the
seven places were covered, with all words normal or all reversed, in
lowercase and uppercase. The two occurrences of `TO` and other coincidences
reduce this to **10.080 distinct materials**.

**2. The seven Ds and the neighboring stretches in FAED.** The community
construction uses the square `dbifhcegaklmnopqrstuvwxyz` and Bifid with full period.
Among the 285 pairs of the output, 83 second letters belong to `a–g`.
The yellow logical positions select seven of these anchors, all `d`,
at the pairs **39, 91, 113, 164, 207, 224 and 269**.

The selection was reproduced and the whole transformation was recoded
back to the 570 original symbols. This checks the implementation; it does not prove
that the author used that square or Bifid.

The 83 anchors delimit 84 intervals. The intervals before and
after the seven Ds were tested, in the representations of input pairs, output pairs
and output second letters. Concatenating or interleaving the seven intervals,
in the 5.040 orders and two global orientations, in two cases, produced
**3.360 new distinct materials**. Empty intervals were preserved.
Serializations of the selected pairs, positions and letter values
added **99 materials**.

**3. The 7×12 grid of L84.** Two views were used: first character
of each token; or zero at the 23 prime places and the original symbol at the
remaining places. In each view, seven contiguous interleaved rows
and seven concatenated interspersed columns were tested, with all
permutations and two global orientations.

Each result was interpreted with `a=1 … i=9`, allowing each `g`
independently as 0 or 7, followed by conversion of the decimal integer
to minimal big-endian bytes. **All 40.320 models were completed;
none admits an output entirely of seven bits.** The independent
verification reconstructed each model and checked the exclusion of all the
masks by arithmetic intervals, over 123.556 nodes.

## Verification of the results

The **13.539 materials** do not coincide with the materials of the round
immediately preceding. This duplication control does not constitute an
audit of all the community's historical tests.

Each material was tested directly and as lowercase SHA256 hexadecimal:
**27.078 password cases, 162.468 AES decisions**, on the three
original blobs and with EVP-SHA256/EVP-MD5. There were 609 outputs with padding,
none with recognizable text or a nested container header. The largest
fraction of printable characters was 0,519; padding was not considered
a solution.

PyCryptodome reproduced all the decisions and the complete bodies. With
coincurve, **640.486 distinct scalars** were compared against the prize
public point and its negation, with no match. The scope includes
SHA256 and double SHA256 of the materials, passwords and outputs with padding;
32-byte/hex64 materials; and all the 32-byte windows of the outputs
with padding, in both byte orders.

Controls: recovery of the known phase 3.2; 5.040 unique permutations;
inversion of the interleaving of different lengths; recovery of
a planted text in the 84-digit decimal conversion; and full recoding
of the conditional Bifid.

[Specification](run1/spec.json) · [Summary](run1/summary.json) ·
[Controls](run1/controls.json) · [Independent verification](run1/independent_verification.json).

## Reproduction and limit

The script uses Node and the repository's public inputs. The duplication
comparison also requires the previous round's `materials.json`, generated
by `solver/prime_host_delta.cjs`. Use a new destination:

```powershell
node solver/prime_host_l84_followthrough.cjs _work/prime_host_l84_repro/run1
```

This round's independent checks were run via inline Python; the report and
the hashes were preserved, but no versioned
Python program was created. The bulky files of materials,
models and outputs remain local.

**Adopting L84/A allowed testing the branch, but did not make it a solution.**
The negatives cover only the selections, interleavings, conversions and
password derivations described here. They do not rule out other operations on
the 84 tokens nor demonstrate that the puzzle is unsolvable.
