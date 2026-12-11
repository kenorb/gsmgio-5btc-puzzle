# Prize signatures: small, related or recurring nonces

**17/09/2026 — no key recovered.** This approach uses the public signatures
of the prize address itself. It does not depend on community interpretations of
DBBI, FAED, Bifid or prime markers.

## Source and validation

The transactions
[88cdb3…9df3](https://mempool.space/tx/88cdb3cdca12b471551b1b26188508a14ca5fd8a415223ffb7c190381c9b9df3)
and [2aa9a4…1b13](https://mempool.space/tx/2aa9a4a90be819d5122d70c993280785a0508f163521e7b38cebb4db0b071b13)
each have three inputs signed by the prize public key. The data
was obtained through the public mempool.space API; the endpoints'
contract is documented in the [Esplora API](https://github.com/Blockstream/esplora/blob/master/API.md).

The extractor checked the TXIDs from the raw bytes, version, inputs,
outputs, sequences, locktime, DER, SIGHASH_ALL type, public key and hash160.
It reconstructed the legacy pre-image of each signature and validated all six
with Node/OpenSSL. coincurve/libsecp256k1 repeated the validation. There was no
creation or transmission of a transaction.

The required public data is in the [compact fixture](inputs/spec.json).
The validated local pagination set contains 126 distinct transactions; the
cryptographic search uses only the two spendings above. The local drafts
`transactions_all.json` and `spending_transactions.json` are not validated
sources and were not used in the extractor.

## Small values and small differences/sums

For an ECDSA signature `(r,s)` of the message `z`, with public key `Q`, the
nonce point is computable without knowing the private key:

```text
R = s⁻¹ (zG + rQ) = kG
```

The six `R` and the 30 pairwise sums/differences were constructed. This includes
the sign possibilities introduced by the normalization of `s`. All
36 points were independently reconstructed with libsecp256k1 and
matched the Go implementation.

Baby-step/giant-step examined the signed interval
`−2^40 < k < 2^40` for each point: six small nonces, 15 differences and
15 small sums. **No match.** The preliminary test with
bound 2^32 was also negative. The larger bound uses 1.048.576 baby steps and
2.097.151 giant steps per target; it does not mean generating individually every
scalar of that interval.

In the search, every X coordinate is preserved. An X coincidence is only
a filter: both signs are checked as complete points before
accepting the logarithm. Controls recovered a key with a small nonce and
four cases of signs of large nonces whose difference was known.
Eleven controls cover zero, signs and edges; four out-of-bound
values were rejected.

**Verification limit:** the full 40-bit BSGS run was not
repeated in another library. Its 36 targets were checked independently and the
coverage/reconstruction controls above were used.

## Affine recurrence of large nonces

The hypothesis `k_next = A*k + B mod n` was also tested, where `n` is the secp256k1
order, with the unknown multiplier `A` shared by the two
transactions. Each transaction may start with different seed and increment `B`.
Each batch must contain three consecutive outputs of the generator.

Since each nonce is a linear function of the private key `d`,
`k(d) = z/s + (r/s)*d`, equating the ratios between consecutive differences
of the two batches produces a polynomial of degree at most two in `d`. It is
possible to solve all the roots in the finite field, without guessing `A`.

All orders of the three elements in each batch and all sign
normalizations were included: `3! × 3! × 2^6 = 2.304` cases. There were 1.200 cases
with roots, totaling **100 distinct key candidates**. None
generated the prize public key. There was no identically zero
polynomial that would leave an undetermined set of keys.

A control with a large unknown multiplier and distinct increments
recovered the chosen key. The independent Python verification checked
the coverage of the 2.304 cases, the coefficients by evaluation, the exact
number of roots using the discriminant and all the candidate public points.

This does not exclude non-linear generators, jumps between outputs,
different multipliers between batches or recurrences modulo another integer.

## Reproduction and checkpoints

At the repository root, extract the fixture into a new folder:

```powershell
@'
const fs = require('fs');
const data = JSON.parse(fs.readFileSync('_work/prize_nonce_2026-09-17/inputs/spec.json'));
const out = '_work/prize_nonce_repro';
fs.mkdirSync(out);
fs.writeFileSync(out + '/spending_verified.json', JSON.stringify(data.transactions.map(t => t.api)));
for (const t of data.transactions) fs.writeFileSync(out + '/' + t.txid + '.hex', t.rawHex);
'@ | node
node solver/prize_signature_inputs.cjs _work/prize_nonce_repro _work/prize_nonce_repro/inputs
node solver/prize_nonce_recurrence.cjs _work/prize_nonce_repro/inputs/signatures.json _work/prize_nonce_repro/recurrence
```

For BSGS, Go 1.26.3 and secp256k1/v4 4.4.1, already available in the environment:

```powershell
Set-Location solver/prize_nonce_bsgs
go run . -in ../../_work/prize_nonce_repro/inputs/signatures.json -out ../../_work/prize_nonce_repro/bsgs40.json -bits 40
go vet ./...
```

The [summary](summary.json) gathers the results and code hashes. The
[independent verification](independent_verification.json) precisely delimits
what was repeated by another implementation. `go vet` and the
build passed; the relevant controls run within the search.
No process of this campaign is still running.

The tests eliminate three specific nonce-generation failures within
the bounds above. They do not demonstrate that the key is unrecoverable and do not
solve the puzzle's final AES password.
