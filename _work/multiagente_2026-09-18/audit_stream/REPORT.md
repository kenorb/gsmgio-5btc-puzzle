# False negative in the historical triage of stream ciphers

## Hypothesis and result

Finite hypothesis, recorded in `spec.json`: the STREAM branch of the
multicipher campaign discards an interior binary key when the output has less
than 60% ASCII and does not trigger the other textual signals. The call to the
full privkey scanner and the persistence come after that filter.

**Confirmed on synthetic data:** 32 cases with an interior key were
discarded; the same formats at the ends passed in 32 controls.
The broad oracle found the key in all 64 cases. No real key
was found or searched for by this audit.

## Reproduction of the exact implementation

`audit_stream.py` imports `solver/premissas_2026_09_17/multicipher_attack.py`
and runs its original `_work_loop`, without calling `main`, `work` or the
historical controls that write files. The output uses `StringIO`.
The blob, KDF and target constants are replaced only in memory.
Each case configures the pubkey of its own synthetic target in the old code:
the false negative is not explained by the absence of the second address.

The file matches byte for byte the copy archived alongside the logs,
SHA256 `8955f85fa301d88d10e8e697916076a658fde2f46bdcc641d7c757d06075af48`.
The fields and bytes of the synthetic keys are not published in the JSONs;
these record synthetic addresses, counts and offsets.

## Coverage of the controls

- Four modes: AES-256-CFB, AES-256-OFB, AES-256-CTR and ChaCha20.
- EVP-SHA256 and EVP-MD5, each with an exact roundtrip of the cipher.
- Two independent synthetic targets, P2PKH compressed/uncompressed
  in the broad oracle.
- Plaintext of 80 bytes at offsets 0, 16 and 48; plaintext of 1,328 bytes
  at offset 512. The bytes outside the key are `ff`, avoiding high ASCII.
- Phase 2 and checkerboard 3.2.2 reproduced by the kit with `-B`.
- 100 shufflings of the byte multiset of the 80-byte fixture,
  encrypted again and tested by both pipelines: 4,900 raw32 attempts,
  zero hits.

The interior 80-byte control is directly analogous to the size of
SMALL/TAIL32; the 1,328-byte one exercises the size of COSMIC. That similarity
does not demonstrate that such blobs actually contain a binary key.

## How much stayed outside the persistence

The historical log records 1,272,149 forms, four STREAM modes, three blobs,
two KDFs, no error and no hit. Its 558 SOFT records split into
554 STREAM and four from ciphers with padding. Thus:

| Measure | Quantity |
|---|---:|
| STREAM decryptions | 30,531,576 |
| STREAM outputs emitted as complete records | 554 |
| Outputs without a complete STREAM record | 30,531,022 |
| All raw32 windows of those decryptions | 14,197,182,840 |
| Checks at the two ends already attempted | 61,063,152 |
| Interior windows | 14,136,119,688 |

"Without a complete record" does not mean a real key lost nor the absence of
every fragment: the history also kept some `best` prefixes.
The retrospective review of preserved plaintexts does not fully cover
the 30.5 million discarded outputs. The calculation above does not claim that
each window contains a different scalar.

## Cost measured before suggesting another campaign

The benchmark used 24 synthetic buffers of sizes 80/1,328, repeated
three times: 16,152 windows per repetition. The median was 0.3634 seconds,
approximately **44,445 windows/s per process**, with the current broad
oracle, two targets and two pubkey serializations.

The extrapolation is **88.7 hours of one process's work** for all
the windows, or 88.4 hours for interior ones only. It does not include corpus
reconstruction, generation, new decryption or I/O. The machine was under load from
other jobs; scalability with multiple processes was not measured.
The historical time of 1,462 seconds refers to the campaign with the old
filter and does not estimate the cost of removing that filter.

No new historical search was launched. Before proposing one, it is necessary
to locate/reconstruct exactly the corpus of forms and decide whether that
cost is justified. The correction of the criterion for future campaigns can
be done independently, with the scope of formats explicitly
recorded. This work did not alter the historical script.

## Evidence and reproduction

[`controls.json`](controls.json) records the 64 cases and the null;
[`summary.json`](summary.json) contains counts, hashes and measurements.
Run `solver/multiagente_2026_09_18/audit_stream.py` with `-B`,
`--source-root <checkout-with-logs>` and `--out <new-folder>`. The script
refuses to overwrite controls/summary and accesses the source read-only.
The only material encrypted or scanned in this execution was synthetic.
