# Balances of the addresses derived from the preserved candidates

**Query on 17/09/2026, 21:21–21:23, Brasília time: all the
3,370 addresses queried returned a zero balance.** Twelve have
transaction history. The 18 addresses of the check by the second provider
also returned zero confirmed and zero including mempool.

## Scope

The extraction reused the textual views of the oracle over the three frozen
corpora of the campaign: 674 hex64 occurrences and three valid WIFs,
without raw32 windows. Deduplication by bytes produced 674 distinct candidates
and five distinct addresses for each: compressed/uncompressed P2PKH,
P2SH-P2WPKH, P2WPKH and P2TR with the BIP86 internal key without a script
tree.

Those contents are candidates: they include hashes, data of public phases
and results of historical campaigns. Their validity as a scalar or WIF
does not prove that they are an answer of the puzzle. None generated the two
targets of the prize/halving reductions in the previous campaign.

## Execution and check

- Primary API: the batch query endpoint
  [`balance` of Blockchain.com](https://www.blockchain.com/explorer/api/blockchain_api).
  There were 68 batches, with at most 50 addresses and a check of the exact
  set of addresses of each response. 3,370 successes, zero errors and zero
  positive balances; 3,358 addresses without history and 12 with history.
- That API reports `final_balance`, without separating confirmed/mempool.
  The output preserves that limit and calls the field `balance_reported_sat`.
- The Esplora API of mempool.space checked all 12 addresses with
  history, plus the other formats of the three WIF keys: a union of
  **18 addresses**. All returned zero confirmed and zero with mempool;
  the same 12 had history. None of those queries failed.
- No private keys were sent to the APIs. The candidates are only
  in the local ignored file `keys.jsonl`; the results contain public
  addresses and origin references. No transactions were created.

## Addresses with history

Dates and values of the latest transactions are in
[`Recent movements`](recent/MOVIMENTACOES.md).

All the addresses below had a balance of **0 BTC** on both providers
at the instant of the queries. The number of transactions comes from the
primary API.

| Public address | Transactions |
|---|---:|
| [1C7zdTfnkzmr13HfA2vNm5SJYRK6nEKyq8](https://mempool.space/address/1C7zdTfnkzmr13HfA2vNm5SJYRK6nEKyq8) | 221 |
| [1JwSSubhmg6iPtRjtyqhUYYH7bZg3Lfy1T](https://mempool.space/address/1JwSSubhmg6iPtRjtyqhUYYH7bZg3Lfy1T) | 4,163 |
| [3KToBU4ykTWfjnu4kAUV1q8QosnxT61sbf](https://mempool.space/address/3KToBU4ykTWfjnu4kAUV1q8QosnxT61sbf) | 2 |
| [bc1q08alc0e5ua69scxhvyma568nvguqccrv4cc9n4](https://mempool.space/address/bc1q08alc0e5ua69scxhvyma568nvguqccrv4cc9n4) | 4 |
| [151XjjaceJMiB1gBH7jZiuqx2ZVj9Usa6R](https://mempool.space/address/151XjjaceJMiB1gBH7jZiuqx2ZVj9Usa6R) | 2 |
| [1F3iEJXDbQ1sZi6sx3LKNi1QNk6CYWf4ti](https://mempool.space/address/1F3iEJXDbQ1sZi6sx3LKNi1QNk6CYWf4ti) | 2 |
| [1LoVGDgRs9hTfTNJNuXKSpywcbdvwRXpmK](https://mempool.space/address/1LoVGDgRs9hTfTNJNuXKSpywcbdvwRXpmK) | 8 |
| [1GAehh7TsJAHuUAeKZcXf5CnwuGuGgyX2S](https://mempool.space/address/1GAehh7TsJAHuUAeKZcXf5CnwuGuGgyX2S) | 51 |
| [bc1qmy63mjadtw8nhzl69ukdepwzsyvv4yex5qlmkd](https://mempool.space/address/bc1qmy63mjadtw8nhzl69ukdepwzsyvv4yex5qlmkd) | 2 |
| [1JX13G3cfWJgqpEfiTaksnN9RRAQKbH6et](https://mempool.space/address/1JX13G3cfWJgqpEfiTaksnN9RRAQKbH6et) | 2 |
| [19GuvDvMMUZ8vq84wT79fvnvhMd5MnfTkR](https://mempool.space/address/19GuvDvMMUZ8vq84wT79fvnvhMd5MnfTkR) | 2 |
| [1CC3X2gu58d6wXUWMffpuzN9JAfTUWu4Kj](https://mempool.space/address/1CC3X2gu58d6wXUWMffpuzN9JAfTUWu4Kj) | 288 |

## Provenance

Independent check of the 677 occurrences against the SQLite: zero
missing payloads, zero SHA256 divergences, 965 origin records.
All the candidates came from the main corpus; the supplements did not
add a textual candidate. Classification by origin:

- 101 exclusive to the campaign files of `frontier_2026-09-17`;
- 86 exclusive to the public plaintext of phase 3.2;
- 484 exclusive to the historical campaigns of 02/09;
- three present both in `frontier` and in the historical campaigns.

The three WIFs are `k00001` (logs `selection__select256`/`rerun_ext__select256`),
`k00191` (`ans_too_ct_text.jsonl`) and `k00674` (`tail32_history.jsonl`).
Their provenance points to public materials/already documented campaigns;
a historical balance does not authenticate a solution of the puzzle.

## Artifacts and limits

- [`spec.json`](spec.json): hashes of the corpora, counts and executed version of the extraction.
- [`live/summary.json`](live/summary.json): primary result and addresses with history.
- [`final_qa.json`](final_qa.json): exact union of the 3,370 addresses, selection of the
  18 checked ones and hashes of the outputs.
- `extraction.jsonl`, `live/balances.jsonl` and `verification.jsonl`: complete
  public records, kept locally.

The balances are the values reported by the providers at those instants,
without an atomic snapshot of the network. The query does not cover
non-preserved candidates, other scripts/HD derivations or arbitrary raw32
windows. The balance negative does not demonstrate how the author encoded
the solution.

Scripts and usage in
[`SALDOS.md`](../../../solver/oraculo_duplo_2026_09_17/SALDOS.md).
