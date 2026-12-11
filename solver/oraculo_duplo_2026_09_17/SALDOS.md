# Balance query of found keys

`balances.py` derives Bitcoin mainnet addresses from any valid hex64
key or WIF, without requiring a match with the puzzle's addresses.
It queries the current balances reported by the API in BTC and satoshis; it does not convert
to BRL. Only the public addresses leave the computer.

## Input and execution

Use a local UTF-8 file with one key per line (hex64, optionally
with `0x`, or mainnet WIF). It also accepts JSONL with exactly one of the
fields `private_key`, `privkey` or `wif`; the other fields are ignored.
Empty lines and comments starting with `#` are ignored.
The oracle's JSONL is compatible, but your input file may contain
keys of any other address. The keys must stay in a local Git-ignored
file, such as `_work/chaves_descobertas/chaves.txt`.

At the root of the `gsmgio-5btc-puzzle-oraculo-duplo` worktree:

```powershell
$python = 'python'
& $python solver/oraculo_duplo_2026_09_17/balances.py --keys-file _work/chaves_descobertas/chaves.txt --out _work/chaves_descobertas/saldos.jsonl
```

The output file must be **new**. For a later query,
choose another name: each run fetches current values, without reusing
cached balances. You may repeat `--keys-file` to join files; the
derived addresses are deduplicated before the requests.

To derive and inspect the addresses without the network:

```powershell
& $python solver/oraculo_duplo_2026_09_17/balances.py --keys-file _work/chaves_descobertas/chaves.txt --dry-run --out _work/chaves_descobertas/enderecos.jsonl
```

It also accepts public addresses directly:

```powershell
& $python solver/oraculo_duplo_2026_09_17/balances.py --address 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe --provider blockstream --out _work/chaves_descobertas/controle_publico.jsonl
```

## Coverage and options

By default it derives five addresses per scalar:

- P2PKH with compressed and uncompressed pubkey;
- P2SH-P2WPKH (wrapped SegWit);
- P2WPKH (native SegWit);
- P2TR using the key as the BIP86 internal key, without a script tree.

WIF with or without the compression mark is accepted. The five types are tested
independently of that mark. Restrict, if needed, with
`--types p2pkh-compressed p2pkh-uncompressed` or the other types of `--help`.
It does not enumerate HD derivations, mnemonics, multisig, arbitrary scripts nor
Taproot trees; there is no universal balance associated with a scalar.

The default provider is `mempool`; `--provider blockstream` uses the other API.
The requests are GETs to fixed HTTPS hosts, with a default interval of one
second, a 15-second timeout and up to two retries for network
failures, HTTP 429 and HTTP 5xx. There are default limits of 1,000 unique addresses
and 10,000 input records. Adjust them explicitly with `--max-addresses`,
`--max-records`, `--interval`, `--timeout` and `--retries`.

The script validates all the input and the limits before querying the network.
It does not sweep plaintext windows nor generate candidates: it queries only
the provided keys and the explicit public addresses.

## How to read the result

Each output line corresponds to a public address, with its origins
identified only by the file index, line and type. It does not include
keys, WIFs, labels or other free-form fields of the input.

| Field | Meaning |
|---|---|
| `confirmed_sat` / `confirmed_btc` | Confirmed received minus confirmed spent |
| `mempool_delta_sat` / `mempool_delta_btc` | Pending inputs minus pending outputs; may be negative |
| `with_mempool_sat` / `with_mempool_btc` | Confirmed balance plus pending variation |
| `received_confirmed_sat` | Total received historically, not the balance |
| `has_history` | There are confirmed or pending transactions |
| `checked_at_utc`, `provider` | Moment and source of the query |
| `status: error` | The query failed; the balance fields are absent |

The exit code is 0 when all the queries finished, 2 when
some failed and 1 for input/file errors. Completed results
are written immediately to the JSONL. `--dry-run` uses `derived_only`,
without balance fields. Pending amounts may change and the queries do not form
an atomic snapshot of the network; a reported balance does not guarantee immediate
spendability.

The calculation follows the `chain_stats` and `mempool_stats` fields of the
[Esplora API](https://github.com/Blockstream/esplora/blob/master/API.md#addresses).
The P2TR type follows [BIP86](https://github.com/bitcoin/bips/blob/master/bip-0086.mediawiki).

## Controls

```powershell
& $python solver/oraculo_duplo_2026_09_17/balance_controls.py
```

Offline controls cover public address vectors, the official BIP86,
independent ECC check, invalid hex/WIF, negative pending
values, HTTP/network failures, input limit, absence of secrets
in the GET/output, deduplication and derivation without network access.

## Textual candidates of the corpus and batched query

`extract_balance_candidates.py --corpus caminho/corpus.sqlite --out _work/nova_extração`
captures hex64/WIF in the same textual views as the oracle, with provenance,
without requiring one of the puzzle's addresses. You may repeat `--corpus`. The output
folder must be new and stay under `_work/` of this worktree.
`keys.jsonl` holds the keys and stays Git-ignored; `extraction.jsonl`
holds only the derived addresses and the references to the occurrences.
The candidates include hashes, controls and examples; they are not evidence
of solving the puzzle. Arbitrary raw32 windows are not extracted.

`balances_batch.py --extraction _work/nova_extração/extraction.jsonl --out _work/nova_consulta`
queries the public addresses in batches of up to 50 through the
[`balance` endpoint of Blockchain.com](https://www.blockchain.com/explorer/api/blockchain_api).
It requires an answer for each address, without turning omissions into zeros.
It writes `balances.jsonl` and a summary with the addresses that have balance or history.
This endpoint reports `final_balance`; the output uses `balance_reported_sat`
and does not assume a split between confirmed and mempool. Use `balances.py`
for that split or to check the result on another provider.
