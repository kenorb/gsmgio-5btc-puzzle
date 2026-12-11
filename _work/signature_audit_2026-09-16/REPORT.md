# Correction of the historical signature-recovery test

16/09/2026. **No final password or key validated.** The old negative
result of `solver/gsmg_sig_recover.py` was invalid. A corrected rerun
of the same 43 messages also did not find the sought addresses.

## Defects of the old test

The program passed `recid=` to `PublicKey.from_signature_and_message`.
In the installed API, that argument does not exist: the recovery
identifier must be the last byte of the 65-byte signature
`r || s || recid`. The error was caught and ignored, preventing the
recovery of any key.

In addition, the `GSMGJH` literal had only 64 bytes: the header
`0x20` was missing, which coincides with the ASCII code of space. The
raw transaction bytes preserve that byte. It cannot be concluded that a
trim operation happened historically; the cause of the omission was not
identified.

The old file was preserved, SHA256
`fe3e9b3c2c5b467d66b78ca6ac03f1104d7ae69b0fe8340bdb3212ded20753dd`.

## Sources and corrected rerun

The raw transactions and the Blockstream metadata were archived:

- [GSMGJH, transaction 808f812f…](https://blockstream.info/tx/808f812f13a3137e48a0c95a818ae661a80fafaf409237efbb4b62b8198a4c13).
- [GSMGBH, transaction 22381b60…](https://blockstream.info/tx/22381b6013973fedbe7821eb82e60d50ef61ee6e430896bd47f209b12157614b).

In both cases, the OP_RETURN contains six identification bytes and 65
signature bytes. The real headers are `0x20` and `0x1f`. The txids
were recomputed by double SHA256 of the serialized bytes; the scripts
were compared with the metadata by two independent parsers.

The **43 messages** were extracted from the AST of the old program,
without executing it. For each of the two signatures, we tested the
eight headers 27..34: **688 configurations**. There were 344
recoveries of public keys and 344 impossible branches because the
candidate coordinate `r+n` exceeds the field prime. Of the results
recovered, 86 use the original headers. Replacing the headers is only
an additional diagnostic test.

All 344 recovered signatures were verified with the Python `ecdsa`
library, in addition to the coincurve recovery. A control with a known
key validated the corrected call. A second verifier, Node/OpenSSL,
reconstructed the Bitcoin Signed Message hash, validated each signature
and recomputed all P2PKH addresses. It also verified the coverage of
the configurations and the impossibility of the `recid=2,3` branches.

**Zero matches** with the four addresses declared in the experiment:

```text
1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe
1GSMG9VDLTU6jyuG7bkNMdmnHBLtbbM51M
1GSMG1ABC95GES4k9UZCLtz6CYCUL8LUV2
3GSMG24TujqfMJG1kQoBX18DzJHQLeJYMK
```

Recovering a key that verifies a chosen message does not authenticate
the sender: recovery can produce a key for a different message.
This negative covers only the list of 43 messages. The Node/OpenSSL
verification validates signatures and addresses, without implementing a
second recovery independent of the parity of R.

## Authorship of the on-chain messages

The history attributed the address `3GSMG24…` to the creator based on
the appearance of the OP_RETURNs. That authorship was not authenticated
and the association was corrected. On 28/08/2023, ArchOptic wrote that
Jrk had declared that the messages on the blockchain were not his nor
part of the puzzle (#12580); Jrk replied "Correct" on 29/08/2023
(#12653). That confirmation refers to the 2023 conversation and neither
authenticates nor automatically excludes later posts.
The two messages are preserved in [creator_context.json](creator_context.json).

## Artifacts and check

```powershell
node solver/verify_signature_recovery.cjs
```

[Candidate messages](messages.json), [all cases](recovery_cases.json),
[rerun manifest](verification.json),
[Node/OpenSSL verification](openssl_verification.json),
[verifier program](../../solver/verify_signature_recovery.cjs).

The `.hex` and `.json` files named by the txids are in this folder.
SHA256 of the verifier: `e50f9d52f746e3b54ce45dd3c692b2e0f26c35039dbf84318ec645b4ab79bea5`.
SHA256 of the cases: `45810ce6fe3ca00bb9b7705fad53192b547a1d72e398ed4206471e1c5bd45709`.
