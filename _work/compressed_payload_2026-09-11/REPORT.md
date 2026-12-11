# DBBI/FAED as compressed data — 11/09/2026

**Implemented and executed. No valid compressed content was recovered
in the concluded models; no new password was derived.** The search accepts
binary output and verifies the end of the stream, without requiring ASCII text.

## Hypothesis and scope

The page represents other passages as whole decimal numbers. That
motivated investigating whether DBBI/FAED, instead of direct text, represent
compressed bytes. Compression is a working hypothesis, not a confirmed
hint from the creator.

The model fixes `a..i = 1..9`, allowing each `g` to independently
be 0 or 7. It converts the whole original field, in original order, from decimal
to its minimal big-endian byte representation. DBBI has 10 ambiguous
positions and results in 38 bytes; FAED has 107 and results in 237 bytes.
No prefixes, headers or apparently illegible bytes are removed.

## Full results

| Model | Coverage | Result |
|---|---|---|
| zlib, gzip, ZIP, bzip2, XZ and 7z headers | Six formats on each field; all the 0/7 masks | The 12 cases contradict the mandatory first byte |
| DBBI as headerless, dictionary-less DEFLATE | All 1,024 masks | Block length and complement incompatible |
| FAED as headerless, dictionary-less DEFLATE | All the `2^107` masks | Reference to non-existent earlier bytes |
| FAED as DEFLATE with any dictionary of up to 38 bytes | All the `2^107` masks | Reference beyond the available history |

The headers were ruled out before any candidate that needed
decompressing existed: DBBI always starts with `21` hexadecimal and FAED with `1B`.
Those bytes do not satisfy the declared formats. The references used
were the specifications of [zlib](https://www.rfc-editor.org/rfc/rfc1950.html),
[gzip](https://www.rfc-editor.org/rfc/rfc1952.html),
[ZIP](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT),
[bzip2](https://sourceware.org/bzip2/manual/manual.html),
[XZ](https://tukaani.org/xz/xz-file-format.txt) and
[7z](https://www.7-zip.org/recover.html).

### Why DEFLATE fails

In DBBI, the fixed prefix `21 38 0D 66 46` indicates an uncompressed
block with length 3,384 and complement field 18,022. They are not
16-bit complements, as this kind of block requires.

In FAED, the four combinations of the first two `g` suffice to obtain
the contradiction without a dictionary:

| First two `g` | Fixed prefix, hexadecimal | First copy: length | Distance back |
|---|---|---:|---:|
| 00 | `1bd4b0e6ea0007` | 157 | 2 |
| 07 | `1bd4c5a608bf06` | 157 | 1,335 |
| 70 | `1bd5805e1d75fa` | 258 | 49 |
| 77 | `1bd5951d3c34f9` | 258 | 54 |

At that point, no byte has been produced. Each copy asks for data earlier
than the start of the history. The rule and the interpretation of the codes come from the
[DEFLATE specification, RFC 1951](https://www.rfc-editor.org/rfc/rfc1951.html).

### Could DBBI be the dictionary?

That possibility was tested because DBBI appears alongside FAED. Its
decimal representation converted into bytes always measures 38 bytes.

With that history, the cases 07, 70 and 77 already fail at the first copy. In
case 00, the first copy passes; afterwards distances 319, 323, 363 or
369 arise, when only 197 bytes are available. Those four alternatives
depend on the next two `g`. Thus, seven branches cover all the masks.

That exclusion holds for **any dictionary content of up to 38 bytes**.
The copied values change the output, but not the lengths nor the distances
of the compressed stream. The program uses a dictionary of zeros only to
verify the structure. It does not present those zeros as plaintext.

## How the coverage was proven

Each branch fixes some 0/7 choices and computes an integer interval containing
all the remaining choices. Equal bytes at the start of the two extremes
are fixed over the whole interval. A structural error in that prefix eliminates
all the continuations of that branch.

1, 7 and 13 nodes were needed for the three complete DEFLATE models,
respectively. **This is not a physical enumeration of `2^107` files.**
The certificates record choices, decimal bounds, prefixes, error and
number of masks eliminated. The check verifies that the branches
do not overlap and cover exactly all the masks.

## Independent validation

The main program uses Node's full decompression, without partial
flush, and checks the consumption of all the bytes. Memory or time
limits produce incomplete state, never an exclusion. The options were
checked against the [documentation of version 24.13.0](https://raw.githubusercontent.com/nodejs/node/v24.13.0/docs/api/zlib.md)
and in controls run locally.

The following passed:

- Nine recoveries of known files, including binary content and
  the three DEFLATE block types: stored, fixed Huffman and dynamic.
- Nine searches with planted masks, compared with full enumeration
  of the limited space of those controls.
- Nine rejections of truncations and nine of excess bytes.
- Six zlib/gzip recoveries and six rejections of altered checksum.
- Controls with dictionary, structural candidate and resource limits.

The second program does not import the solver and reads the bits of
stored/fixed DEFLATE blocks directly. It confirmed the 12 certificates
of the complete searches, the 12 header blocks and a separate
enumeration of the 1,024 masks of DBBI. Its controls include five positive
cases and 1,109 truncated prefixes.

The independent reader does not implement dynamic blocks. No exclusion
certificate of this round depends on them; the main decompressor
accepts them and exercises them in the controls.

## Probes that remain partial

Dictionaries of **91 bytes** — the size of the DBBI literal — and of **32,768 bytes**
also received probes limited to 256 nodes each. No candidate was
found in that window, but both searches remained **incomplete**.
It is not claimed that those models are impossible.

The pending boundary was saved in
[larger_dictionary_probes.json](larger_dictionary_probes.json). The independent
verifier also checked the already eliminated branches of those probes and
their separation from the pending branches: 177 certificates in total, of which
12 belong to the three complete searches. The existence of that boundary is not
evidence that a solution lies in it.

## Reproduction and artifacts

```powershell
node solver/compressed_payload_constraints.cjs --probe-dictionaries
node solver/verify_compressed_payload.cjs
```

Without `--probe-dictionaries`, the first command runs only the main
models. The programs use native Node modules and the already validated
local input. They make no external requests and do not modify the ciphers.

- [Solver](../../solver/compressed_payload_constraints.cjs)
- [Independent verifier](../../solver/verify_compressed_payload.cjs)
- [Specification and hashes](spec.json)
- [Controls](controls.json)
- [Results and certificates](results.json)
- [Summary](summary.json)
- [Independent check](verification.json)

## Consequence for the puzzle

The proposed step was implemented and executed, but it recovered no
instruction or password component. Therefore, it generated no new AES attempts.

Only the declared representations and formats were ruled out.
Brotli, headerless LZMA, other maps/bases, additional transformations,
streams at other offsets and larger dictionaries were not ruled out.
Enlarging those possibilities requires an additional clue or prediction;
this round does not identify any of them as the correct one.
