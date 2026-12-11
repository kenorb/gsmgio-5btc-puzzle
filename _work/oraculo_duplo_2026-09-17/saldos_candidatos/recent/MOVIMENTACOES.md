# Recent movements of the 12 addresses with history

Query on 17/09/2026 via mempool.space. The most recent among these
addresses was confirmed on **09/07/2026**. No pending transaction
appeared in the queried pages. The balance had been checked as zero
in the balance queries immediately before.

The first pages of the 12 addresses were read: **224 movements per
address, corresponding to 223 distinct transactions**. One transaction
appears in two addresses. The API returned 50 confirmed transactions in
the four largest pages; the complete history of these addresses was not
collected. The raw JSONs are in `page_01.json` through `page_12.json`.

## Five most recent pairs among the last movements of each address

Dates and times are the timestamps of the blocks in **UTC**. The value is
the entry into the address and the consumption of that balance in the
outgoing transaction, including any share in fees; it is not the total of
the transaction nor necessarily the net value received by a recipient.

In the five pairs below, the review of the outpoints confirmed that the
output spends exactly the input's output, with the same hash and block
height. This proves receipt and spending in the same block, but does not
allow measuring the interval in seconds nor identifying authorship or
automation. In the output of `1JwSSub…` there are six inputs; only 4,750 sat
are from this address.

| UTC date | Address | Value received and later spent | Input | Output |
|---|---|---:|---|---|
| 09/07/2026 16:29:44 | `1GAehh7TsJAHuUAeKZcXf5CnwuGuGgyX2S` | 15,934 sat = 0.00015934 BTC | [tx](https://mempool.space/tx/f0ddb222bd2e2010fff8b3375ea93274a271e85ab9c0485f61ed2eca0e07f4df) | [tx](https://mempool.space/tx/4c52e643cd5b961ecd6f3164b8d1e19d8af372f2b2d9d6adaff3af4aa94ab1e1) |
| 01/07/2026 18:03:39 | `1JwSSubhmg6iPtRjtyqhUYYH7bZg3Lfy1T` | 4,750 sat = 0.00004750 BTC | [tx](https://mempool.space/tx/630bc4f1ae46315579996de11f2ff194039297f2b71d500bb7a2366da94b1da3) | [tx](https://mempool.space/tx/70ec4f69e3bcabdb832fcd4777ea4a7e6502757a3d522086606a3e81fbc7b1e4) |
| 09/05/2026 18:50:15 | `1C7zdTfnkzmr13HfA2vNm5SJYRK6nEKyq8` | 2,851 sat = 0.00002851 BTC | [tx](https://mempool.space/tx/982fc6dc3434b5dfb39b2a0e30ee6c399d6a4c0cb98ecae1ced6d00eb78e6a4e) | [tx](https://mempool.space/tx/fc97c58d9fbed05f09efce2e8cf4309363d38a12dee06fa0f9b53aa2dfb869f9) |
| 04/05/2026 13:14:44 | `bc1qmy63mjadtw8nhzl69ukdepwzsyvv4yex5qlmkd` | 1,000 sat = 0.00001000 BTC | [tx](https://mempool.space/tx/555b424791fe4fb7ba3fe5861992719b71f9a735bb57b6427d83ac1c99befe79) | [tx](https://mempool.space/tx/14214e84f00751c3d57ea4bf0683e0d3f577368ed2db4e17853618e8d490f03c) |
| 20/04/2026 23:57:03 | `1CC3X2gu58d6wXUWMffpuzN9JAfTUWu4Kj` | 3,568 sat = 0.00003568 BTC | [tx](https://mempool.space/tx/4ee94189c3cc468b5e14a42374df23f641a3d308a419fd9547455d1967e72ca2) | [tx](https://mempool.space/tx/854cc1e601f78dd5b29fabb67ac2db6c5402624bde7184bbd428740b897e2518) |

## Last confirmed movement of each address

| UTC date | Address | Net change |
|---|---|---:|
| 09/07/2026 | `1GAehh7TsJAHuUAeKZcXf5CnwuGuGgyX2S` | −0.00015934 BTC |
| 01/07/2026 | `1JwSSubhmg6iPtRjtyqhUYYH7bZg3Lfy1T` | −0.00004750 BTC |
| 09/05/2026 | `1C7zdTfnkzmr13HfA2vNm5SJYRK6nEKyq8` | −0.00002851 BTC |
| 04/05/2026 | `bc1qmy63mjadtw8nhzl69ukdepwzsyvv4yex5qlmkd` | −0.00001000 BTC |
| 20/04/2026 | `1CC3X2gu58d6wXUWMffpuzN9JAfTUWu4Kj` | −0.00003568 BTC |
| 01/04/2026 | `1F3iEJXDbQ1sZi6sx3LKNi1QNk6CYWf4ti` | −0.00010500 BTC |
| 27/02/2026 | `151XjjaceJMiB1gBH7jZiuqx2ZVj9Usa6R` | −0.00010500 BTC |
| 09/09/2025 | `1JX13G3cfWJgqpEfiTaksnN9RRAQKbH6et` | −0.00000892 BTC |
| 02/05/2025 | `bc1q08alc0e5ua69scxhvyma568nvguqccrv4cc9n4` | −0.00001031 BTC |
| 24/02/2022 | `1LoVGDgRs9hTfTNJNuXKSpywcbdvwRXpmK` | −0.00005737 BTC |
| 31/12/2019 | `3KToBU4ykTWfjnu4kAUV1q8QosnxT61sbf` | −0.00000546 BTC |
| 21/11/2018 | `19GuvDvMMUZ8vq84wT79fvnvhMd5MnfTkR` | −0.00044349 BTC |

The per-address computation sums the outputs to it and subtracts its own
prevouts consumed in the inputs. This treats change and transactions with
several inputs without attributing the whole global value of the
transaction to a single key. The values, dates and hashes of the pages
were checked by independent review; there is no inference about the
identity of the participants.

Metadata, txids and the 20 most recent confirmed movements are in
[`summary.json`](summary.json); the 224 movements are in the local file
`movements.jsonl`. Reproducible script:
[`recent_transactions.py`](../../../../solver/oraculo_duplo_2026_09_17/recent_transactions.py).
